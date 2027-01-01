"""vesta_compose.py RENDER MIST LAKE OUT_BASE day|night : Vesta's head picture and its lake's outline (31 December 2026).

RENDER is vesta.py's picture: the photographed sky as the eye sees it, the land, the temple, and the still lake mirroring them all (3134 by
1033, the pool's eye, wider than any card). MIST is each point's distance as grey (the land alone). LAKE is the lake made to shine pure green.
Writes OUT_BASE.png, the picture: the far land in its haze (from the mist, toward the sky's own colour near the horizon), the sky drawn a
little toward Ingenium's pastel by Day as the other heads' skies are (../forum/compose2.py), and the lake's reflection of each treated the
same way; and OUT_BASE_lake.png, white where the card draws its own water (modules/r291.js, patch_r291.py). Nothing fades, veils or shades
any part of it: the haze lies only on what is far."""
import sys
import numpy as np
from PIL import Image, ImageFilter

rp, mp, lp, base, look = sys.argv[1:6]
HZV = float(sys.argv[6]) if len(sys.argv) > 6 else 0.6640          # the far horizon, from the bottom (vesta.py prints it)
night = look == "night"
im = np.asarray(Image.open(rp).convert("RGB")).astype(np.float32) / 255.0
H, W = im.shape[:2]
mi = np.asarray(Image.open(mp).convert("LA")).astype(np.float32) / 255.0
mist, land = mi[..., 0], mi[..., 1]
lk = np.asarray(Image.open(lp).convert("RGB")).astype(np.float32) / 255.0
lake = np.clip((lk[..., 1] - np.maximum(lk[..., 0], lk[..., 2]) - 0.1) / 0.6, 0.0, 1.0)
lake = np.asarray(Image.fromarray((lake * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255.0
row_h = (1.0 - HZV) * H
rows = np.arange(H)[:, None].astype(np.float32)

def soften(s):
    """the sky toward Ingenium's pastel by Day (as compose2.py), a little toward indigo by Night"""
    if night:
        return s * 0.86 + np.array([0.105, 0.075, 0.2]) * 0.14
    return np.clip(s * 0.96 + 0.035, 0, 1) * 0.74 + np.array([0.86, 0.85, 0.96]) * 0.26

sky_top = soften(im[: int(H * 0.08)].reshape(-1, 3)).mean(0)
haze = sky_top * 0.85 if night else sky_top * 0.75 + np.array([0.80, 0.84, 0.95]) * 0.25      # the far blue of the sky near the horizon
HK = 0.45 if night else 0.5
# what the eye sees directly: the land in its haze, the sky softened
k = (np.clip(mist, 0, 1) ** 1.2 * HK * land)[..., None]
direct = im * (1 - k) + haze * k
ws = ((1.0 - land) * (rows < row_h + 2))[..., None]
direct = direct * (1 - ws) + soften(direct) * ws
# what the lake mirrors: the land and sky at the mirrored height, treated the same way
rm = np.clip((2 * row_h - rows).round().astype(int), 0, H - 1)[:, 0]
land_m, mist_m = land[rm], mist[rm]
km = (np.clip(mist_m, 0, 1) ** 1.2 * HK * land_m)[..., None]
water = im * (1 - km) + haze * km
wm = (1.0 - land_m)[..., None]
water = water * (1 - wm) + soften(water) * wm
# crisp: the land (not the sky) sharpened a little, as the other heads' pictures are, so its grain reads at the card's size
sharp = np.asarray(Image.fromarray((np.clip(direct, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=1.3, percent=70, threshold=2))).astype(np.float32) / 255.0
lm = np.asarray(Image.fromarray((land * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)[..., None] / 255.0
direct = direct * (1 - lm) + sharp * lm
L = lake[..., None]
out = direct * (1 - L) + water * L
Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)).save(base + ".png")
Image.fromarray(((1.0 - lake) * 255 + 0.5).astype(np.uint8), "L").save(base + "_land.png")
print("vesta_compose.py: %s (%dx%d), the lake %.1f%% of the frame, the haze %s" % (base, W, H, 100 * lake.mean(), np.round(haze, 3)))
