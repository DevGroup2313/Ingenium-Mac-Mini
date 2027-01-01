"""The Forum's picture for the head, over a real photographed sky (Poly Haven, CC0): for every pixel, the sky the camera saw there (its
direction and height, from the camera's own angle of view and tilt), so the sky stands behind the stone as it would. The far stone
takes the haze's colour (the sky's own, at the horizon) from the mist pass. By Night the moonlit sky is darkened and drawn a little
toward Ingenium's indigo: its stars stay the photograph's own (few, of every brightness), never a scatter of dots.
    python3 compose2.py <render.png> <mist.png> <sky.jpg> <out base> <look> [azimuth°] [fov°] [pitch°]
looks: ing_day, ing_night"""
import math, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

src, mistp, skyp, base, look = sys.argv[1:6]
AZ = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
FOV = math.radians(float(sys.argv[7]) if len(sys.argv) > 7 else 54.0)
PITCH = math.radians(float(sys.argv[8]) if len(sys.argv) > 8 else 4.0)

im = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32) / 255.0
H, W = im.shape[:2]
sky_im = Image.open(skyp).convert("RGB")
SW, SH = sky_im.size
# 9.16: SKYK draws the sky wider than the land, its clouds smaller, so that the photograph is never enlarged and its clouds stay crisp.
# Her words (1 January 2027), of Vocatio's road: "the clouds look like crap, they are just a blurred mess". 1 (the default) as before.
SKYK = float(__import__("os").environ.get("SKYK", "1.0"))
# only the band the camera can see, read at full size (the photograph is 8192 wide)
top_e = (math.degrees(PITCH) + math.degrees(math.atan(math.tan(FOV / 2) * H / W))) * SKYK + 2.0
row0 = max(0, int((0.5 - top_e / 180.0) * SH)); row1 = int(0.5 * SH) + 8
band = np.asarray(sky_im.crop((0, row0, SW, row1))).astype(np.float32) / 255.0

ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
nx = ((xs + 0.5) / W * 2 - 1) * math.tan(FOV / 2)
ny = (1 - (ys + 0.5) / H * 2) * math.tan(FOV / 2) * H / W
cp, sp = math.cos(PITCH), math.sin(PITCH)
dx = nx; dy = cp - ny * sp; dz = sp + ny * cp
az = np.degrees(np.arctan2(dx, dy)) + AZ
el = np.degrees(np.arctan2(dz, np.sqrt(dx * dx + dy * dy)))
az = AZ + (az - AZ) * SKYK; el = el * SKYK
el = np.maximum(el, 0.4)               # under the horizon (never seen past the stone) the horizon's own sky
u = ((az / 360.0) % 1.0) * SW
v = (0.5 - el / 180.0) * SH - row0
u0 = np.floor(u).astype(int); v0 = np.clip(np.floor(v).astype(int), 0, band.shape[0] - 2)
fu = (u - u0)[..., None]; fv = np.clip(v - v0, 0, 1)[..., None]
u1 = (u0 + 1) % SW; u0 = u0 % SW
sky = (band[v0, u0] * (1 - fu) * (1 - fv) + band[v0, u1] * fu * (1 - fv) + band[v0 + 1, u0] * (1 - fu) * fv + band[v0 + 1, u1] * fu * fv)

if look == "ing_night":
    lum = sky.mean(axis=2, keepdims=True)
    sky = sky * 0.42 + lum * 0.0
    sky = sky * 0.85 + np.array([0.105, 0.075, 0.2]) * 0.15 * (0.4 + 0.6 * (1 - ys[..., None] / H))
    k0, hz_k = 0.42, 0.9
else:
    sky = np.clip(sky * 0.96 + 0.035, 0, 1)
    PAS = float(__import__("os").environ.get("DAYPASTEL", "0.26"))   # 9.16: how far toward lilac white (0.26 as before)
    sky = sky * (1 - PAS) + np.array([0.86, 0.85, 0.96]) * PAS      # Ingenium's pastel by Day: the photograph's sky softened toward lilac white
    k0, hz_k = float(__import__("os").environ.get("DAYHAZEK", "0.4")), 1.0
# the haze: the sky's own colour at the horizon, column by column
hz_row = np.clip(((0.5 - 0.8 / 180.0) * SH - row0), 0, band.shape[0] - 1)
haze = sky[np.clip(int(H * 0.72), 0, H - 1)][None, :, :] * hz_k
mist = np.asarray(Image.open(mistp)).astype(np.float32)
mist = mist / (65535.0 if mist.max() > 255 else 255.0)
if mist.ndim == 3:
    mist = mist[..., 0]
k = np.clip(mist, 0, 1)[..., None] ** 1.2 * k0
rgb = im[..., :3] * (1 - k) + haze * k
a = im[..., 3:4]
res = rgb * a + sky * (1 - a)
out = Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8))
out.save(base + ".png"); out.save(base + ".jpg", quality=91)
print("composed", base, W, H, "sky rows", row0, row1)
