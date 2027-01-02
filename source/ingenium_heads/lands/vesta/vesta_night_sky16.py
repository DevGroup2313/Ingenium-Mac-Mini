"""vesta_night_sky16.py DAY16.jpg STARS.jpg OUT.jpg : Vesta's night sky with crisp clouds (Ingenium 9.18, 1 January 2027).

Her words (1 January 2027): "The Vesta page has the weird blurry clouds that I dislike, please fix it." By Night Vesta was set under Poly
Haven's Solitude Night, a long exposure, its clouds smeared as they drift. Here the whole sky is made as Vocatio's and Concordia's approved
nights are (../forum/compose_dfn.py), but as the world itself, so that the still lake mirrors it too: a day's clouds, photographed in a fraction
of a second (Kloofendal 48d partly cloudy, Poly Haven, CC0, at 16K so that nothing is enlarged), brought to a moonlit night in the very
colours of the night it replaces (measured from solitude_night_sky.jpg, height by height: its open sky, its clouds' light), the stars of a
real clear night (Lakeside Night, CC0) few and faint, only where the sky is open. The moon stays behind the eye, as before. Below the
horizon, the horizon's own colour, darkened (the land and the lake cover it). Made in bands, to stay within memory."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
dayp, starp, outp = sys.argv[1:4]
day = Image.open(dayp).convert("RGB"); W, H = day.size
stars = Image.open(starp).convert("L"); SW, SH = stars.size
# the night it replaces, height by height (solitude_night_sky.jpg as the scene read it): its open sky (the 20th percentile) and its clouds' light (the 90th)
EL = np.array([0.0, 5.5, 11.5, 20.0, 32.5, 50.0, 90.0])
SKY = np.array([[0.337, 0.337, 0.471], [0.333, 0.337, 0.463], [0.373, 0.357, 0.463], [0.369, 0.345, 0.443], [0.322, 0.306, 0.400], [0.306, 0.294, 0.392], [0.285, 0.275, 0.372]])
def bg_at(el): return np.stack([np.interp(el, EL, SKY[:, c]) for c in range(3)], -1)
TINT = np.array([0.985, 0.955, 1.065])
out = np.zeros((H, W, 3), np.uint8)
hz = H // 2; BAND = 256
for r0 in range(0, hz, BAND):
    r1 = min(hz, r0 + BAND)
    a = np.asarray(day.crop((0, r0, W, r1))).astype(np.float32) / 255.0
    el = (0.5 - (np.arange(r0, r1, dtype=np.float32) + 0.5) / H) * 180.0
    lum = a @ np.array([0.3, 0.59, 0.11], np.float32); mx, mn = a.max(2), a.min(2); sat = (mx - mn) / (mx + 1e-4)
    cloud = np.clip((0.34 - sat) / 0.2, 0, 1) * np.clip((lum - 0.32) / 0.34, 0, 1); cloud = ndi.gaussian_filter(cloud, 1.0)
    bg = bg_at(el)[:, None, :]
    shade = np.clip(lum, 0, 1) ** 1.25
    cl = bg * 0.55 + shade[..., None] * 0.56 * TINT
    sky = bg * (1 - cloud[..., None]) + cl * cloud[..., None]
    # the stars: a real clear night's, as small points, the brightest only, where the sky is open
    sr0, sr1 = int(r0 * SH / H), max(int(r0 * SH / H) + 1, int(r1 * SH / H))
    st = np.asarray(stars.crop((0, sr0, SW, sr1)).resize((W, r1 - r0), Image.NEAREST)).astype(np.float32) / 255.0
    hp = st - ndi.uniform_filter(st, 9); pk = (hp == ndi.maximum_filter(hp, 9)) & (hp > 0.18)
    pts = ndi.gaussian_filter(np.where(pk, np.clip(hp * 1.6, 0, 1), 0.0), 0.7) * 5.0
    pts *= np.clip((el[:, None] - 6.0) / 10.0, 0, 1) * (1 - cloud) ** 3
    sky = sky + np.clip(pts, 0, 0.55)[..., None] * np.array([0.86, 0.90, 1.0])
    out[r0:r1] = (np.clip(sky, 0, 1) * 255 + 0.5).astype(np.uint8)
    print("band", r0, r1, flush=True)
out[hz:] = (out[hz - 3].astype(np.float32).mean(0) * 0.6).astype(np.uint8)
Image.fromarray(out).save(outp, quality=92)
print("vesta_night_sky16.py:", outp, W, H)
