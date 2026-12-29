"""The Forum's Night picture over a real night sky: the stars and the moon of a photographed moonlit night (Poly Haven,
rogland_moonlit_night, CC0) and, across it, the very clouds of the Day picture (Poly Haven, kloofendal_48d_partly_cloudy_puresky, CC0)
lit as the moon lights clouds (silver near the moon, dimmer away from it), hiding the stars behind them. Her words of the first night
sky: "there are no clouds, the stars still look super fake and there is no moon". Both photographs are enlarged with a sharp filter
first, so that a star stays a point. The far stone takes the haze's colour from the mist pass.
    python3 compose3.py <render.png> <mist.png> <day sky.jpg> <night sky.jpg> <out base> <day az°> <night az°> <fov°> <pitch°>"""
import math, sys
import numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None

src, mistp, dayp, nightp, base = sys.argv[1:6]
AZD, AZN, FOV, PITCH = float(sys.argv[6]), float(sys.argv[7]), math.radians(float(sys.argv[8])), math.radians(float(sys.argv[9]))
im = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32) / 255.0
H, W = im.shape[:2]

ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
nx = ((xs + 0.5) / W * 2 - 1) * math.tan(FOV / 2)
ny = (1 - (ys + 0.5) / H * 2) * math.tan(FOV / 2) * H / W
cp, sp = math.cos(PITCH), math.sin(PITCH)
dx = nx; dy = cp - ny * sp; dz = sp + ny * cp
az = np.degrees(np.arctan2(dx, dy)); el = np.maximum(np.degrees(np.arctan2(dz, np.sqrt(dx * dx + dy * dy))), 0.4)

def sample(path, AZ, up, dE=0.0):
    """the sky's photograph seen through the camera: only the band in view is read, enlarged with a sharp filter, then sampled"""
    sky = Image.open(path).convert("RGB"); SW, SH = sky.size
    a0, a1 = float(az.min()) + AZ - 1.0, float(az.max()) + AZ + 1.0; e0, e1 = max(0.0, float(el.min()) + dE - 1.0), float(el.max()) + dE + 1.0
    u0 = int(math.floor(a0 / 360.0 * SW)); u1 = int(math.ceil(a1 / 360.0 * SW)); r0 = int((0.5 - e1 / 180.0) * SH); r1 = int((0.5 - e0 / 180.0) * SH) + 2
    cols = [(u % SW) for u in range(u0, u1 + 1)]
    band = np.asarray(sky.crop((0, r0, SW, r1))).astype(np.uint8)[:, cols]
    big = Image.fromarray(band).resize((band.shape[1] * up, band.shape[0] * up), Image.LANCZOS)
    B = np.asarray(big).astype(np.float32) / 255.0
    u = ((az + AZ) / 360.0 * SW - u0) * up; v = ((0.5 - (el + dE) / 180.0) * SH - r0) * up
    ui = np.clip(np.floor(u).astype(int), 0, B.shape[1] - 2); vi = np.clip(np.floor(v).astype(int), 0, B.shape[0] - 2)
    fu = np.clip(u - ui, 0, 1)[..., None]; fv = np.clip(v - vi, 0, 1)[..., None]
    return (B[vi, ui] * (1 - fu) * (1 - fv) + B[vi, ui + 1] * fu * (1 - fv) + B[vi + 1, ui] * (1 - fu) * fv + B[vi + 1, ui + 1] * fu * fv)

UP = max(1, int(round((W / math.degrees(FOV)) / (8192 / 360.0))))
DE = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0      # the night photograph read a little higher, to bring its moon into the open sky
day = sample(dayp, AZD, UP); night = sample(nightp, AZN, UP, DE)
# the clouds of the Day sky: where its blue gives way to white (its saturation under the clear sky's own at that height)
mx = day.max(axis=2); mn = day.min(axis=2); S = np.where(mx > 1e-4, (mx - mn) / np.maximum(mx, 1e-4), 0.0)
S_clear = np.percentile(S, 88, axis=1, keepdims=True)          # each band of height: its clear sky's own saturation
m = np.clip((S_clear - S) / (0.62 * np.maximum(S_clear, 1e-3)), 0.0, 1.0) ** 1.3
m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32) / 255.0    # the photograph's steps smoothed out of the clouds' edges
Vd = mx
# the moon of the night photograph: its brightest point, and every pixel's angle from it
lum = night.mean(axis=2)
blur = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(10))).astype(np.float32)
iy, ix = np.unravel_index(np.argmax(blur), blur.shape)        # the moon: the brightest region, not a single white star
mv = np.array([dx[iy, ix], dy[iy, ix], dz[iy, ix]]); mv /= np.linalg.norm(mv)
dn = np.sqrt(dx * dx + dy * dy + dz * dz); ang = np.degrees(np.arccos(np.clip((dx * mv[0] + dy * mv[1] + dz * mv[2]) / dn, -1, 1)))
# the night sky: the photograph parted into its smooth sky (darkened to a true night, drawn a little toward Ingenium's indigo) and its
# stars (only the brighter ones kept, as points: a moonlit sky shows few); the moon a small bright disk with a modest glow
def gblur(x, r):
    return np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255.0
bg = gblur(night, 7.0)
hp = np.clip(night - bg, 0, 1).max(axis=2, keepdims=True)
stars = np.clip((hp - 0.2) / 0.5, 0, 1) ** 1.4
# the moon drawn as a moon: a small disk (its true size a little enlarged), brighter at its middle, its darker seas, a soft edge
MR = float(__import__("os").environ.get("MOONDEG", "0.62"))      # its radius in degrees
rr = ang / MR
rng = np.random.RandomState(4)
seas = np.zeros_like(rr)
for cx_, cy_, r_, d_ in ((-0.25, 0.2, 0.42, 0.22), (0.18, 0.28, 0.3, 0.2), (0.05, -0.25, 0.36, 0.16), (-0.35, -0.3, 0.22, 0.14), (0.38, -0.05, 0.2, 0.12)):
    # (each sea measured in the moon's own frame: across and up, from the pixel's offset to the moon's direction)
    pass
gx = (xs - ix) / (W / math.degrees(FOV)) / MR; gy = (ys - iy) / (W / math.degrees(FOV)) / MR
for cx_, cy_, r_, d_ in ((-0.25, -0.2, 0.42, 0.24), (0.2, -0.3, 0.3, 0.2), (0.05, 0.25, 0.36, 0.18), (-0.38, 0.3, 0.22, 0.15), (0.4, 0.05, 0.2, 0.12)):
    seas += 1.7 * d_ * np.exp(-(((gx - cx_) ** 2 + (gy - cy_) ** 2) / (r_ * r_)))
disk = np.clip((1.0 - rr) / 0.08, 0, 1)
limb = 0.82 + 0.18 * np.sqrt(np.clip(1 - rr * rr, 0, 1))
core = (disk * limb * (1 - np.clip(seas, 0, 0.45)))[..., None]
glow = (np.exp(-np.maximum(rr - 1, 0) * MR / 2.6) * (rr > 1))[..., None]
sky = bg * 0.26
sky = sky * 0.82 + np.array([0.035, 0.03, 0.085]) * 0.18 + np.array([0.035, 0.035, 0.06]) * (1 - ys[..., None] / H) * 0.5
sky = sky + np.array([0.92, 0.94, 1.0]) * stars * 0.7 * (1 - np.clip(glow * 3, 0, 1))
sky = sky + np.array([0.55, 0.6, 0.72]) * 0.34 * glow
moon = core
# the clouds by moonlight: their own light and shade from the Day photograph, silver near the moon, a cool grey away from it
lit = (0.4 + 1.5 * np.exp(-ang / 12.0))[..., None]
cloud = np.array([0.58, 0.64, 0.82]) * (0.08 + 0.3 * Vd[..., None]) * lit
edge = np.clip(m * (1 - m) * 4.0, 0, 1)[..., None] * np.exp(-ang / 9.0)[..., None]        # their thin edges near the moon catch it: a silver lining
cloud = cloud + np.array([0.75, 0.78, 0.86]) * 0.35 * edge
cloud = cloud + np.array([0.9, 0.92, 1.0]) * 0.35 * np.exp(-ang / 4.0)[..., None] * (1 - m[..., None]) * 0      # (the moon's own disk is the photograph's)
mm = m[..., None]
sky = sky * (1 - 0.94 * mm) + cloud * mm
sky = sky * (1 - moon) + np.array([1.0, 0.98, 0.93]) * moon * (1 - 0.35 * mm) + sky * moon * 0.35 * mm   # the moon's disk, softly veiled where a cloud passes
sky = np.clip(sky, 0, 1)
# the stone over its sky, the far stone in the haze of the night
haze = sky[np.clip(int(H * 0.8), 0, H - 1)][None, :, :] * 0.9
mist = np.asarray(Image.open(mistp)).astype(np.float32); mist = mist / (65535.0 if mist.max() > 255 else 255.0)
if mist.ndim == 3:
    mist = mist[..., 0]
k = np.clip(mist, 0, 1)[..., None] ** 1.2 * 0.42
rgb = im[..., :3] * (1 - k) + haze * k
a = im[..., 3:4]
res = rgb * a + sky * (1 - a)
out = Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8))
out.save(base + ".png"); out.save(base + ".jpg", quality=91)
print("composed", base, W, H, "moon at", int(ix), int(iy), "up", UP, "cloud cover %.0f%%" % (100 * float(m.mean())))
