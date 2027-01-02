"""compose_dfn.py <render.png> <mist.png> <day sky.jpg> <star sky.jpg> <out base> <az°> <fov°> <pitch°> : a night of crisp moonlit
clouds over a rendered land (Ingenium 9.16, 1 January 2027).

Her words (1 January 2027), of Vocatio's night: "The night sky's clouds look really crappy." A photograph of a night sky is a long
exposure: its clouds smear as they drift, and no larger file mends it. So the clouds here are a day's, photographed in a fraction of a
second and crisp, brought to a moonlit night as films do: the blue between them made a deep night blue, the clouds silver in their own
light and shade, darker where they are thick; the stars, from a real photograph of a clear night, shine only where the sky is open; the
moon is a real photograph's (moon_disk.py), with its soft light round it and the clouds near it lit a little more. Nothing is drawn by
hand. The sky is read wider than the land (SKYK, as compose2.py), so the clouds are never enlarged.
    SKYK=1.7 MOONX=0.533 MOONY=0.30 python3 compose_dfn.py r.png r_mist.png day.jpg stars.jpg out 250 64 3.8"""
import math, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moon_disk

src, mistp, dayp, starp, base = sys.argv[1:6]
AZ, FOV, PITCH = float(sys.argv[6]), math.radians(float(sys.argv[7])), math.radians(float(sys.argv[8]))
E = lambda k, d: float(os.environ.get(k, d))
SKYK = E("SKYK", "1.7")
im = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32) / 255.0
H, W = im.shape[:2]
ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
nx = ((xs + 0.5) / W * 2 - 1) * math.tan(FOV / 2)
ny = (1 - (ys + 0.5) / H * 2) * math.tan(FOV / 2) * H / W
cp, sp = math.cos(PITCH), math.sin(PITCH)
dx = nx; dy = cp - ny * sp; dz = sp + ny * cp
az0 = np.degrees(np.arctan2(dx, dy)); el0 = np.degrees(np.arctan2(dz, np.sqrt(dx * dx + dy * dy)))


def sample(path, az, el):
    """the photograph at these directions, read bilinear from the band in view only"""
    pic = Image.open(path).convert("RGB"); SW, SH = pic.size
    r0 = max(0, int((0.5 - (float(el.max()) + 2) / 180.0) * SH)); r1 = min(SH, int((0.5 - (float(el.min()) - 2) / 180.0) * SH) + 2)
    band = np.asarray(pic.crop((0, r0, SW, r1))).astype(np.float32) / 255.0
    u = ((az / 360.0) % 1.0) * SW; v = (0.5 - el / 180.0) * SH - r0
    u0 = np.floor(u).astype(int); v0 = np.clip(np.floor(v).astype(int), 0, band.shape[0] - 2)
    fu = (u - u0)[..., None]; fv = np.clip(v - v0, 0, 1)[..., None]; u1 = (u0 + 1) % SW; u0 = u0 % SW
    return band[v0, u0] * (1 - fu) * (1 - fv) + band[v0, u1] * fu * (1 - fv) + band[v0 + 1, u0] * (1 - fu) * fv + band[v0 + 1, u1] * fu * fv


azs = AZ + az0 * SKYK; els = np.maximum(el0 * SKYK, 0.4)
day = sample(dayp, azs, els)
lum = day @ np.array([0.3, 0.59, 0.11], np.float32)
mx, mn = day.max(2), day.min(2); sat = (mx - mn) / (mx + 1e-4)
# the clouds: white and grey, little colour; the open sky: blue. A soft measure, no hard edge anywhere
cloud = np.clip((E("CSAT", "0.34") - sat) / 0.2, 0, 1) * np.clip((lum - 0.32) / 0.34, 0, 1)
cloud = ndi.gaussian_filter(cloud, 0.7)
vv = (ys / H)[..., None]
V3 = lambda k, d: np.array([float(x) for x in os.environ.get(k, d).split(",")], np.float32)
# the night's open sky, at the top and at the horizon (SKYTOP, SKYHOR; Vocatio's deep blue by default). Concordia keeps the colours
# of its own night, a moonlit violet grey, and only its clouds are made anew (her words, 1 January 2027: "The clouds are just a smeared
# haze on the Concordia page night sky")
top, hor = V3("SKYTOP", "0.016,0.024,0.066"), V3("SKYHOR", "0.050,0.060,0.118")
bg = top + (hor - top) * np.clip(vv / 0.62, 0, 1) ** 1.4
# the clouds by the moon's light: their own shading kept, silver, thick parts darker
shade = np.clip(lum, 0, 1) ** E("CGAM", "1.25")
cl = shade[..., None] * E("CLOUDK", "0.34") * V3("CLOUDTINT", "0.66,0.72,0.90") + bg * E("CLOUDBG", "0.55")
sky = bg * (1 - cloud[..., None]) + cl * cloud[..., None]
# the stars: a real clear night's, read higher in its sky where they are many, kept only as points, only where the sky is open
st = sample(starp, AZ + 40.0 + az0 * SKYK, np.maximum(el0 * SKYK, 0.4) + E("STAREL", "34"))
sl = st.mean(2)
hp = sl - ndi.gaussian_filter(sl, 2.2)
# each star kept as its own bright peak only (a full moon washes out the faint ones), drawn as a small round point
peak = (hp == ndi.maximum_filter(hp, 7)) & (hp > 0.05) & (el0 > 1.5)
vals = hp[peak]
n_keep = int(E("STARN", "60"))                               # her words: "There are still too many stars showing, they look really fake"
if vals.size > n_keep:
    peak &= hp >= np.sort(vals)[-n_keep]                      # the brightest few hundred only, as the moon leaves them
bri = np.where(peak, np.clip(hp / max(1e-3, float(hp[peak].max())), 0, 1) ** 0.9, 0.0).astype(np.float32)
pts = ndi.gaussian_filter(bri, 0.55) * 6.0                  # a small point each, no halo
pts *= np.clip((el0 - 4.0) / 10.0, 0, 1)                    # none low down, where the night's haze hides them
stars = np.clip(pts, 0, 1)[..., None] * np.array([0.86, 0.90, 1.0]) * E("STARK", "0.6") * (1 - cloud[..., None]) ** 3
print("compose_dfn.py: %d stars" % int(peak.sum()))
# the moon: a real photograph's disk, its light round it, the clouds near it brighter
MX, MY, MD = E("MOONX", "0.533") * W, E("MOONY", "0.30") * H, E("MOONDISK", "54")
dd = np.sqrt((xs - MX) ** 2 + (ys - MY) ** 2); rr = MD / 2.0; t_ = np.maximum(dd - rr, 0)
au = E("MOONGLOW", "0.10") * np.exp(-t_ / (rr * 0.8)) + E("MOONAUR", "0.045") * np.exp(-t_ / (rr * 4.0))
lift = 1.0 + E("MOONLIFT", "0.9") * np.exp(-t_ / (rr * 4.5)) * cloud
sky = sky * lift[..., None] + np.array([0.80, 0.84, 0.97]) * au[..., None] + stars * np.clip((t_ - rr * 5.0) / (rr * 9.0), 0, 1)[..., None]
Dm = moon_disk.moon(int(round(MD)), E("MOONTURN", "-18"), E("MOONWARM", "0.03"))
n_ = Dm.shape[0]; y0_ = int(round(MY - n_ / 2)); x0_ = int(round(MX - n_ / 2))
ya, yb = max(0, y0_), min(H, y0_ + n_); xa, xb = max(0, x0_), min(W, x0_ + n_)
sub = Dm[ya - y0_:yb - y0_, xa - x0_:xb - x0_]; al_ = sub[..., 3:4]
sky[ya:yb, xa:xb] = sky[ya:yb, xa:xb] * (1 - al_) + sub[..., :3] * al_
sky = np.clip(sky, 0, 1)
# the land over its sky, the far land in the night's haze
haze = sky[np.clip(int(H * 0.8), 0, H - 1)][None, :, :] * 0.9
mist = np.asarray(Image.open(mistp)).astype(np.float32); mist = mist / (65535.0 if mist.max() > 255 else 255.0)
if mist.ndim == 3:
    mist = mist[..., 0]
k = np.clip(mist, 0, 1)[..., None] ** 1.2 * E("HAZEK", "0.22")
rgb = im[..., :3] * (1 - k) + haze * k
a = im[..., 3:4]
res = rgb * a + sky * (1 - a)
out = Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8))
out.save(base + ".png"); out.save(base + ".jpg", quality=91)
print("compose_dfn.py: composed", base, W, H, "moon at", int(MX), int(MY), "clouds over %.0f%% of the sky" % (100 * float((cloud * (1 - a[..., 0])).sum() / max(1.0, (1 - a[..., 0]).sum()))))
