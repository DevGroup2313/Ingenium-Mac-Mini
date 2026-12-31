#!/usr/bin/env python3
"""compose_day.py LANDS OUT : the dream places by Day, for a page head (held, not in the app; see README.md).

Each place's daylight picture from the Quiet Screen (LANDS: source/build/thoughts/quiet_v3/lands), laid by its mask's red channel under
Ingenium's pearl and lavender sky, its foot on the waterline, mirrored in still water: a picture 2160 by 996 points (one and a half times a
head of 1440 by 664). Nothing is softened here: the head's own drawing would soften the land very slightly behind its words."""
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

LANDS, OUT = sys.argv[1], sys.argv[2]
K = 1.5
W, H, HZ = int(1440 * K), int(664 * K), int(300 * K)
FOOT = {"citadelle": 42}            # rows of a land's foot that are not land (La Citadelle's: a pale strip, then nothing)


def sky():
    y = np.clip(np.linspace(0, 1, H)[:, None] * (H / HZ), 0, 1)
    top, hor = np.array([190, 180, 236]), np.array([248, 244, 253])
    g = top[None, None, :] * (1 - y[..., None] ** 0.9) + hor[None, None, :] * (y[..., None] ** 0.9)
    return np.repeat(g, W, axis=1)


os.makedirs(OUT, exist_ok=True)
for pre in ("city", "vale", "isle", "citadelle"):
    land = Image.open(os.path.join(LANDS, pre + "_day_land.jpg")).convert("RGB")
    mask = Image.open(os.path.join(LANDS, pre + "_mask.png")).convert("RGB").split()[0]
    cut = FOOT.get(pre, 0)
    if cut:
        land = land.crop((0, 0, land.size[0], land.size[1] - cut))
        mask = mask.crop((0, 0, mask.size[0], mask.size[1] - cut))
    k = W / land.size[0]
    lh = int(round(land.size[1] * k))
    L = np.asarray(land.resize((W, lh), Image.LANCZOS)).astype(float)
    M = np.asarray(mask.resize((W, lh), Image.LANCZOS)).astype(float)[..., None] / 255.0
    out = sky()
    top = HZ - lh
    y0 = max(0, top)
    seg = slice(y0 - top, lh)
    out[y0:HZ] = out[y0:HZ] * (1 - M[seg]) + L[seg] * M[seg]
    n = H - HZ
    water = np.array([132, 124, 196], float)
    src = out[:HZ][::-1]
    refl = np.empty((n, W, 3))
    m = min(n, HZ)
    refl[:m] = src[:m]
    refl[m:] = src[-1]
    f = np.linspace(0, 1, n)[:, None, None]
    out[HZ:] = (refl * 0.84 + water * 0.16) * (1 - 0.45 * f) + water * 0.45 * f
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    img.paste(img.crop((0, HZ, W, H)).filter(ImageFilter.GaussianBlur(2.0)), (0, HZ))
    img.save(os.path.join(OUT, "day_%s.jpg" % pre), quality=84, optimize=True, progressive=True)
    print("compose_day.py:", pre, img.size)
