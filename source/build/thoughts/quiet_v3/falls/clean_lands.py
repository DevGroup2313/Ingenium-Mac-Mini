"""4.4: takes the old waterfalls' still light out of the elven valley's pictures, now that the screen draws each fall from film
(her words, 14 December 2026: "The white shading is still there for the waterfalls"). Two things, only round the falls:
  - the lights picture (vale_lights.jpg) held each fall as a glowing shape, with a halo of spray round it; round each fall
    (not on it: the screen takes its own water's light by night from there, and leaves the rest of it out), the falls' light
    (grey and cool) is taken out, down to the cliff's own faint light, and the town's lamps (warm) are kept as they were;
  - the land picture (vale_land.jpg) held a still mist beside and below the lower half of each fall; it is lifted off:
    where the land's broad light (blurred over eighteen points) stands above a line drawn across the region, row by row,
    from its two sides, that excess is the mist, and most of it is taken off.
Everything else in the pictures is as it was; they are saved again with their own quantisation tables (the same quality).
    python3 -I clean_lands.py LANDS_IN LANDS_OUT     (reads vale.json and the two pictures from LANDS_IN; the pictures as
                                                     they were before this are in the repository's history)"""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter, JpegImagePlugin
src, dst = sys.argv[1], sys.argv[2]
M = json.load(open(os.path.join(src, "vale.json")))
land0 = Image.open(os.path.join(src, "vale_land.jpg")); lights0 = Image.open(os.path.join(src, "vale_lights.jpg"))
W, H = land0.size; (az0, az1), (e0, e1) = M["az"], M["el"]; kx = W / (az1 - az0); ky = H / (e0 - e1)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
glowR = np.zeros((H, W), np.float32); mistR = np.zeros((H, W), np.float32)
for f in M["falls"]:
    xf = (f["az"] - az0) * kx; yt = (e0 - f["top"]) * ky; yb = (e0 - f["foot"]) * ky; dn = (yy - yt) / (yb - yt)
    hw = (f["w"][0] * 0.5 + (f["w"][1] - f["w"][0]) * 0.5 * np.clip(dn, 0, 1) ** 0.7) * kx; ac = np.abs(xx - xf) / hw
    body = np.clip((1.35 - ac) / 0.20, 0, 1) * np.clip((dn + 0.02) / 0.04, 0, 1) * np.clip((0.97 - dn) / 0.04, 0, 1)
    glowR = np.maximum(glowR, np.clip((3.4 - ac) / 1.2, 0, 1) * np.clip((dn + 0.10) / 0.05, 0, 1) * np.clip((1.50 - dn) / 0.15, 0, 1) * (1 - body))
    acf = np.abs(xx - xf) / (f["w"][1] * 0.5 * kx)
    mistR = np.maximum(mistR, np.clip((4.6 - acf) / 0.8, 0, 1) * np.clip((dn - 0.35) / 0.12, 0, 1) * np.clip((1.60 - dn) / 0.20, 0, 1))
# the lights: within the glow's reach, the falls' light (grey and cool: the water, its halo and its spray) is taken out and the
# town's lamps (warm) are kept: what is kept is how warm each point is
L = np.asarray(lights0, np.float32)
warm = (L[..., 0] - L[..., 2]) / np.maximum(L[..., 0], 8.0)
keep = np.clip((warm - 0.06) / 0.12, 0, 1)
floor = np.asarray(lights0.filter(ImageFilter.MinFilter(41)).filter(ImageFilter.GaussianBlur(20)), np.float32)   # the cliff's faint fill
L2 = L - glowR[..., None] * (1 - keep[..., None]) * np.clip(L - floor, 0, None)
# the land: the mist beside and below each fall's foot is smooth and pale; what of the land's broad light (blurred over
# eighteen points) lies above a line drawn across the region, row by row, from its two sides, is that mist, and is taken off
I = np.asarray(land0, np.float32) / 255
B = np.asarray(Image.fromarray((I * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18)), np.float32) / 255
I2 = I.copy()
for f in M["falls"]:
    xf = (f["az"] - az0) * kx; yt = (e0 - f["top"]) * ky; yb = (e0 - f["foot"]) * ky; hp = yb - yt
    half = 4.6 * f["w"][1] * 0.5 * kx; x0, x1 = int(max(0, xf - half)), int(min(W - 1, xf + half))
    for y in range(int(max(0, yt + 0.35 * hp)), int(min(H, yb + 0.60 * hp))):
        w = mistR[y, x0:x1 + 1]
        if w.max() <= 0: continue
        xs = np.arange(x0, x1 + 1); t = (xs - x0) / max(1, x1 - x0)
        base = B[y, x0][None] * (1 - t[:, None]) + B[y, x1][None] * t[:, None]
        ex = np.clip(B[y, x0:x1 + 1] - base, 0, None)
        ex = ex.mean(1, keepdims=True)                                 # the same for each colour: a grey veil
        I2[y, x0:x1 + 1] = np.clip(I[y, x0:x1 + 1] - 0.85 * ex * w[:, None], 0, 1)
os.makedirs(dst, exist_ok=True)
def save(arr, name, like):
    Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(os.path.join(dst, name), "JPEG", qtables=like.quantization,
                                                                       subsampling=JpegImagePlugin.get_sampling(like))
save(L2, "vale_lights.jpg", lights0); save(I2 * 255, "vale_land.jpg", land0)
print("lights changed in %d points, land in %d" % (int((np.abs(L2 - L).max(2) > 2).sum()), int((np.abs(I2 - I).max(2) > 2 / 255).sum())))
