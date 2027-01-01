"""vesta_night_pano.py DAY.jpg NIGHT_SKY.jpg OUT.jpg [SKY_TURN] [DE] : the photographed lake by Night (Ingenium 9.15, 31 December 2026).

Vesta's picture by Day is a photographed lake (Poly Haven's Bell Park pier, CC0) with the temple laid on it (vesta.py, PHOTO). By Night the
same place: the photograph's sky is found (bright and blue above the land's skyline, column by column) and replaced by a photographed night
sky (Poly Haven's Solitude, CC0: solitude_night_sky.jpg, only sky above its horizon), turned by SKY_TURN degrees; the land is darkened to
moonlight, cool and soft, its colour mostly drawn out, as the eye sees it by a moon. The result is a panorama again, for vesta.py (PHOTO by
Night, the temple's hearth and torches lit)."""
import sys
import numpy as np
from PIL import Image, ImageFilter

day_p, sky_p, out = sys.argv[1:4]
TURN = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
D = np.asarray(Image.open(day_p).convert("RGB")).astype(np.float32) / 255.0
H, W = D.shape[:2]
lin = np.where(D <= 0.04045, D / 12.92, ((D + 0.055) / 1.055) ** 2.4)
Y = lin[..., 0] * 0.2126 + lin[..., 1] * 0.7152 + lin[..., 2] * 0.0722
# the land: the first long run of dark rows met coming down from the top of each column (the land is darker than 0.15 in this photograph,
# its sky, clouds and glow brighter than 0.32): a bright patch lower down, on the grass or the water, cuts no notch into the land
hz = H // 2 + int(0.004 * H)
dark = (Y[:hz] < 0.22).astype(np.int32)
K = max(8, H // 400)
c = np.vstack([np.zeros((1, W), np.int32), np.cumsum(dark, axis=0)])
full = (c[K:] - c[:-K]) == K                                                    # row y begins K dark rows in a row
first = np.where(full.any(axis=0), full.argmax(axis=0), hz).astype(np.float32)
# the skyline steadied (a stray pixel does not cut a notch)
rows = first
from scipy.ndimage import median_filter
rows = median_filter(rows, size=25, mode="wrap")
yy = np.arange(H, dtype=np.float32)[:, None]
m = np.clip((rows[None, :] - yy) / 2.0 + 0.5, 0.0, 1.0)                      # 1 in the sky, a two-point feather at the skyline
# the night sky, turned
S = Image.open(sky_p).convert("RGB")
if S.size != (W, H):
    S = S.resize((W, H), Image.LANCZOS)
S = np.asarray(S).astype(np.float32) / 255.0
S = np.roll(S, int(round(TURN / 360.0 * W)), axis=1)
# a real night's depth: the photograph is a long exposure, far brighter and greyer than the eye sees a night (its sky about 0.39 against 9.14's
# 0.24); drawn down to a deep blue, its stars kept, so the card's water, which mirrors it, lies dark under the light words
SL = np.where(S <= 0.04045, S / 12.92, ((S + 0.055) / 1.055) ** 2.4) * np.array([0.29, 0.31, 0.53])
S = np.where(SL <= 0.0031308, SL * 12.92, 1.055 * np.power(np.maximum(SL, 0.0), 1 / 2.4) - 0.055)
# lifted: the night sky is read from DE degrees up, so that only true sky stands above the land (no tree, shore or town glow of its own)
DE = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
if DE > 0:
    e = (H / 2.0 - (np.arange(H) + 0.5)) / H * 180.0
    es = np.where(e >= 0, DE + e * (90.0 - DE) / 90.0, e)
    src = np.clip(np.round(H / 2.0 - es / 180.0 * H - 0.5).astype(int), 0, H - 1)
    S = S[src]
# the land by moonlight: dark, cool, its colour mostly drawn out
g = Y[..., None]
nl = lin * np.array([0.050, 0.062, 0.100]) * 0.55 + g * np.array([0.052, 0.066, 0.112]) * 0.45
nl = np.where(nl <= 0.0031308, nl * 12.92, 1.055 * np.power(np.maximum(nl, 0.0), 1 / 2.4) - 0.055)
outp = S * m[..., None] + nl * (1.0 - m[..., None])
Image.fromarray((np.clip(outp, 0, 1) * 255 + 0.5).astype(np.uint8)).save(out, quality=93)
print("vesta_night_pano.py: %s (%dx%d), the sky %.1f%% of the upper half, turned %.0f degrees" % (out, W, H, 100.0 * m[:hz].mean(), TURN))
