"""The Forum's picture for a head: the render (RGBA) laid over the app's own sky, the far stone taking the haze's colour from the mist pass,
and by Night a scatter of stars where no stone stands. Writes PNG and a JPEG (for the head's background).
    python3 compose.py <render.png> <mist.png> <out base> <look>
looks: ing_day, ing_night (Ingenium's lilac Day and violet Night)"""
import sys, random
import numpy as np
from PIL import Image

LOOKS = {
    # sky at the top, sky at the horizon, haze, haze strength, stars
    "ing_day": ((0.80, 0.78, 0.94), (0.97, 0.94, 0.98), (0.93, 0.90, 0.97), 0.45, 0),
    "ing_night": ((0.055, 0.040, 0.115), (0.175, 0.125, 0.265), (0.16, 0.12, 0.25), 0.5, 1),
}
src, mistp, base, look = sys.argv[1:5]
top, hor, haze, k0, stars = LOOKS[look]
im = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32) / 255.0
mist = np.asarray(Image.open(mistp)).astype(np.float32)
mist = mist / (65535.0 if mist.max() > 255 else 255.0)
if mist.ndim == 3:
    mist = mist[..., 0]
h, w = im.shape[:2]
t = np.linspace(0, 1, h)[:, None, None] ** 0.8
sky = (1 - t) * np.array(top) + t * np.array(hor)
sky = np.broadcast_to(sky, (h, w, 3)).copy()
if stars:
    rng = random.Random(7); n = int(w * h / 900)
    for _ in range(n):
        y = int(h * rng.random() ** 1.6 * 0.7); x = rng.randrange(w); b = rng.uniform(0.25, 1.0) ** 2
        tint = np.array(rng.choice(((1.0, 0.97, 0.9), (0.9, 0.92, 1.0), (1.0, 1.0, 1.0))))
        r = 1 if b < 0.6 else 2
        y0, y1, x0, x1 = max(0, y - r + 1), min(h, y + r), max(0, x - r + 1), min(w, x + r)
        sky[y0:y1, x0:x1] = np.maximum(sky[y0:y1, x0:x1], sky[y0:y1, x0:x1] * (1 - b) + tint * b * 0.95)
k = np.clip(mist, 0, 1)[..., None] ** 1.25 * k0
rgb = im[..., :3] * (1 - k) + np.array(haze) * k
a = im[..., 3:4]
res = rgb * a + sky * (1 - a)
out = Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8))
out.save(base + ".png"); out.save(base + ".jpg", quality=90)
print("composed", base, w, h)
