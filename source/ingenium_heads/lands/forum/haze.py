"""Lays a Forum render (RGBA PNG and its mist pass) over a sky, the far stone taking the haze's colour.
    python3 haze.py <render.png> <mist.png> <out.png> <sky top r,g,b> <sky horizon r,g,b> <haze r,g,b> [strength]"""
import sys
import numpy as np
from PIL import Image
src, mistp, out = sys.argv[1:4]
top, hor, haze = [np.array([float(v) for v in a.split(",")]) for a in sys.argv[4:7]]
k0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0.55
im = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32) / 255.0
mist = np.asarray(Image.open(mistp)).astype(np.float32)
mist = mist / (65535.0 if mist.max() > 255 else 255.0)
if mist.ndim == 3:
    mist = mist[..., 0]
h, w = im.shape[:2]; t = np.linspace(0, 1, h)[:, None, None] ** 0.8
sky = (1 - t) * top + t * hor
k = np.clip(mist, 0, 1)[..., None] ** 1.25 * k0
rgb = im[..., :3] * (1 - k) + haze * k; a = im[..., 3:4]
res = rgb * a + sky * (1 - a)
Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8)).save(out)
print("hazed", out)
