"""The Forum's Night picture over a real photographed moonlit sky: Poly Haven's solitude_night (CC0), a long exposure of a night with
the moon high among fair clouds that the moon itself lights. Her words of the first night sky: "there are no clouds, the stars still
look super fake and there is no moon"; of the second, made by drawing a moon over the Day's clouds: its clouds had a drawn edge. So
nothing is drawn here: the photograph's own moon, clouds and stars, only darkened to a true night and drawn a little toward Ingenium's
indigo. The photograph is read a few degrees higher than the camera looks (DE), so its moon stands in the open sky above the temples,
and its buildings and trees, far below, never show. The far stone takes the haze's colour from the mist pass.
    python3 compose3.py <render.png> <mist.png> <night sky.jpg> <out base> <az°> <fov°> <pitch°> <DE°>"""
import math, sys
import numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None

src, mistp, nightp, base = sys.argv[1:5]
AZN, FOV, PITCH, DE = float(sys.argv[5]), math.radians(float(sys.argv[6])), math.radians(float(sys.argv[7])), float(sys.argv[8])
im = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32) / 255.0
H, W = im.shape[:2]

ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
nx = ((xs + 0.5) / W * 2 - 1) * math.tan(FOV / 2)
ny = (1 - (ys + 0.5) / H * 2) * math.tan(FOV / 2) * H / W
cp, sp = math.cos(PITCH), math.sin(PITCH)
dx = nx; dy = cp - ny * sp; dz = sp + ny * cp
# 9.16: SKYK draws the sky wider than the land, its clouds smaller and crisp (see compose2.py); 1 (the default) as before
SKYK = float(__import__("os").environ.get("SKYK", "1.0"))
az = np.degrees(np.arctan2(dx, dy)) * SKYK; el = np.maximum(np.degrees(np.arctan2(dz, np.sqrt(dx * dx + dy * dy))) * SKYK, 0.4)

def sample(path, AZ, up, dE):
    """the photograph seen through the camera: only the band in view is read, enlarged with a sharp filter, then sampled"""
    sky = Image.open(path).convert("RGB"); SW, SH = sky.size
    if MIRROR:
        sky = sky.transpose(Image.FLIP_LEFT_RIGHT)              # the photograph turned round: its moonlit streaks come beside the moon
    a0, a1 = float(az.min()) + AZ - 1.0, float(az.max()) + AZ + 1.0; e0, e1 = max(0.0, float(el.min()) + dE - 1.0), float(el.max()) + dE + 1.0
    u0 = int(math.floor(a0 / 360.0 * SW)); u1 = int(math.ceil(a1 / 360.0 * SW)); r0 = int((0.5 - e1 / 180.0) * SH); r1 = int((0.5 - e0 / 180.0) * SH) + 2
    cols = [(u % SW) for u in range(u0, u1 + 1)]
    band = Image.fromarray(np.asarray(sky.crop((0, r0, SW, r1))).astype(np.uint8)[:, cols])
    band = band.filter(ImageFilter.MedianFilter(3))            # the long exposure's grain, not the clouds' detail
    big = band.resize((band.size[0] * up, band.size[1] * up), Image.LANCZOS)
    B = np.asarray(big).astype(np.float32) / 255.0
    u = ((az + AZ) / 360.0 * SW - u0) * up; v = ((0.5 - (el + dE) / 180.0) * SH - r0) * up
    ui = np.clip(np.floor(u).astype(int), 0, B.shape[1] - 2); vi = np.clip(np.floor(v).astype(int), 0, B.shape[0] - 2)
    fu = np.clip(u - ui, 0, 1)[..., None]; fv = np.clip(v - vi, 0, 1)[..., None]
    return (B[vi, ui] * (1 - fu) * (1 - fv) + B[vi, ui + 1] * fu * (1 - fv) + B[vi + 1, ui] * (1 - fu) * fv + B[vi + 1, ui + 1] * fu * fv)

import os
MIRROR = os.environ.get("MIRROR") == "1"
UP = max(1, int(round((W / math.degrees(FOV)) / (8192 / 360.0))))
night = sample(nightp, AZN, UP, DE)
# the photograph's moon, over-exposed by the long exposure into a wide white blot, drawn in toward its centre (the photograph's own
# moon and glow, only narrowed): its bright core about the size the eye sees, its glow tighter; nothing painted
L0 = night.mean(axis=2)
my, mx_ = np.unravel_index(np.argmax(np.asarray(Image.fromarray((L0 * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(8)))), L0.shape)
MOONDISK = float(os.environ.get("MOONDISK", "0"))       # the diameter (px) of a real photographed moon set in place of the blur
R, PINCH = (0.0 if MOONDISK else float(os.environ.get("MOONR", "300"))), float(os.environ.get("PINCH", "0.55"))
if MOONDISK:
    # Her words (30 December 2026): "The moon is still wrong and looks smudged". The long exposure blew its moon out to a blur, and
    # narrowing it only smudged it; so the blur is taken away (the hole filled from the sky round it) and the moon itself is set there,
    # made from NASA's photographic map of the Moon (moon_disk.py), its seas and craters crisp, with a soft glow round it.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import moon_disk
    dd = np.sqrt((xs - mx_) ** 2 + (ys - my) ** 2)
    blown = (L0 > 0.97) & (dd < MOONDISK * 4)
    r_blown = math.sqrt(max(1.0, float(blown.sum())) / math.pi)
    # 30 December, her words: "There is still this weird circle effect around the moon". The first try cut a hole in the glare and
    # filled it with dim sky, so the brightest place became a dark disc and the clouds outside kept their glare as an arc. Now the
    # glare is taken away evenly, ring by ring outward (moon_disk.flatten_glare): no hole, no disc, no edge.
    night, GSHAPE, _gbase = moon_disk.flatten_glare(night, float(mx_), float(my), max(r_blown * 1.1, MOONDISK * 0.6))
    print("moon: the blown core's radius %.1f px, the disk %.0f px" % (r_blown, MOONDISK))
ddx, ddy = xs - mx_, ys - my; d = np.sqrt(ddx * ddx + ddy * ddy); inn = d < R
s = np.where(inn, max(R, 1e-6) * np.power(np.clip(d / max(R, 1e-6), 1e-6, 1.0), PINCH), d)
f = np.where(d > 1e-6, s / np.maximum(d, 1e-6), 0.0)
sx = np.clip(mx_ + ddx * f, 0, W - 1.001); sy = np.clip(my + ddy * f, 0, H - 1.001)
x0 = np.floor(sx).astype(int); y0 = np.floor(sy).astype(int); fx = (sx - x0)[..., None]; fy = (sy - y0)[..., None]
pin = night[y0, x0] * (1 - fx) * (1 - fy) + night[y0, x0 + 1] * fx * (1 - fy) + night[y0 + 1, x0] * (1 - fx) * fy + night[y0 + 1, x0 + 1] * fx * fy
night = np.where(inn[..., None], pin, night)
# the clouds a little crisper: the enlargement's softness taken back at a small radius
night = np.asarray(Image.fromarray((np.clip(night, 0, 1) * 255 + 0.5).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=2.2, percent=int(os.environ.get("SKYSHARP", "70")), threshold=1))).astype(np.float32) / 255.0
# the grade: the long exposure brought down to a true night, its darks deepened more than its lights, so the moonlit clouds keep
# their silver; a little of Ingenium's indigo; the moon and the clouds beside it keep their light
lum = night.mean(axis=2, keepdims=True)
# the clouds' own shapes made clearer (a long exposure flattens them): their light over the sky's, at a broad radius, raised
CL = float(os.environ.get("CLARITY", "1.8"))
base_l = np.asarray(Image.fromarray((np.clip(lum[..., 0], 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(45))).astype(np.float32)[..., None] / 255.0
night = np.clip(night + (lum - base_l) * (CL - 1.0), 0, 1)
lum = night.mean(axis=2, keepdims=True)
EXP = float(os.environ.get("NEXP", "0.42"))
g = EXP * np.power(np.clip(night, 0, 1), 1.18)
g = g * 0.85 + np.array([0.05, 0.06, 0.16]) * lum * 0.5 + np.array([0.01, 0.012, 0.03])
NHI = float(os.environ.get("NHI", "0.8"))                      # 9.16: from how bright the sky keeps its own light (0.8 as before)
hi = np.clip((lum - NHI) / (1.0 - NHI + 1e-6), 0, 1)
sky = np.clip(g * (1 - hi) + night * hi * 0.95, 0, 1)
iy, ix = np.unravel_index(np.argmax(np.asarray(Image.fromarray((lum[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(8)))), lum.shape[:2])
if MOONDISK:
    # the moon set in its place: the disk over the sky (it hides what lies behind it), a soft aureole round it in the night's haze
    Dm = moon_disk.moon(int(round(MOONDISK)), float(os.environ.get("MOONTURN", "-18")), float(os.environ.get("MOONWARM", "0.03")))
    n_ = Dm.shape[0]; y0_ = int(round(my - n_ / 2)); x0_ = int(round(mx_ - n_ / 2))
    rr_ = MOONDISK / 2.0
    # the light round the moon: a narrow soft bloom and a faint wide aureole, both fading smoothly to nothing, and the clouds near the
    # moon a little brighter, as moonlit clouds are (each a smooth curve of the distance: no ring, no edge)
    t_ = np.maximum(dd - rr_, 0.0)
    au = float(os.environ.get("MOONGLOW", "0.10")) * np.exp(-t_ / (rr_ * 0.7)) + float(os.environ.get("MOONAUR", "0.035")) * np.exp(-t_ / (rr_ * 3.5)) \
        + float(os.environ.get("MOONWIDE", "0.09")) * GSHAPE        # the photograph's own glare, laid back faint and smooth
    lift = 1.0 + float(os.environ.get("MOONLIFT", "0.30")) * np.exp(-t_ / (rr_ * 5.0))
    sky = np.clip(sky * lift[..., None] + np.array([0.80, 0.84, 0.97]) * au[..., None], 0, 1)
    ya, yb = max(0, y0_), min(H, y0_ + n_); xa, xb = max(0, x0_), min(W, x0_ + n_)
    sub = Dm[ya - y0_:yb - y0_, xa - x0_:xb - x0_]
    al_ = sub[..., 3:4]
    sky[ya:yb, xa:xb] = sky[ya:yb, xa:xb] * (1 - al_) + sub[..., :3] * al_
    ix, iy = mx_, my
# the stone over its sky, the far stone in the haze of the night
haze = sky[np.clip(int(H * 0.8), 0, H - 1)][None, :, :] * 0.9
mist = np.asarray(Image.open(mistp)).astype(np.float32); mist = mist / (65535.0 if mist.max() > 255 else 255.0)
if mist.ndim == 3:
    mist = mist[..., 0]
k = np.clip(mist, 0, 1)[..., None] ** 1.2 * float(os.environ.get("HAZEK", "0.42"))     # the haze's strength (HAZEK; 0.42 as before)
rgb = im[..., :3] * (1 - k) + haze * k
a = im[..., 3:4]
res = rgb * a + sky * (1 - a)
out = Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8))
out.save(base + ".png"); out.save(base + ".jpg", quality=91)
print("composed", base, W, H, "moon at", int(ix), int(iy), "up", UP)
