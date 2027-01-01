"""vesta_recrisp.py RENDER MIST LAKE OLD_SKY NEW_SKY OUT.png : Vesta's approved picture with a crisp sky, the land untouched (Ingenium 9.18,
1 January 2027).

Her words (1 January 2027): "The Vesta page has the weird blurry clouds that I dislike, please fix it." The approved picture (9.14, kept:
vesta.py's render "v4", composed by vesta_compose.py) was rendered under an 8K photograph of the sky, read about 1.7 times enlarged across the
card, and by Night under a long exposure, its clouds smeared. The scene script has changed since, so it is not rendered again: the render
itself is kept and only its sky is taken anew. Each pixel's direction is worked out from the pool's eye (its frame of tangents, from -1.25 to
0.60 across and -0.32 to 0.29 up, and its pitch, from the far horizon at 0.664 of the height); the turn of the photograph the render used is
found by matching (OLD_SKY against the render's own sky); the render's colours are matched to the photograph's (a table from one to the
other, channel by channel, learned where the sky is open); then the sky is read from NEW_SKY (the 16K photograph of the same sky by Day; by
Night a crisp moonlit sky, vesta_night_sky16.py) through the same turn and the same colours. The still lake's mirror of the sky is taken the
same way (the sky at the mirrored height, with the lake's own darkening, measured on the render); the mirror of the land, the temple and the
trees is kept as it was. Then vesta_compose.py, as before."""
import math, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
rp, mp, lp, oldp, newp, outp = sys.argv[1:7]
X0, X1, Y0, Y1 = -1.25, 0.60, -0.32, 0.29; HZV = float(os.environ.get("HZV", "0.6640"))
# SKYK: the new sky read wider than the eye, its clouds smaller and never enlarged (as ../forum/compose2.py and compose_dfn.py, 1.7 there);
# DTH: a turn of the new sky, to bring well-formed clouds into the card (the old sky's own turn is found by matching, below)
SKYK, DTH = float(os.environ.get("SKYK", "1.0")), float(os.environ.get("DTH", "0"))
ABSTH = os.environ.get("ABSTH")   # (or the new sky's own turn given outright: the same clouds by Day and by Night)
im = np.asarray(Image.open(rp).convert("RGB")).astype(np.float32) / 255.0; H, W = im.shape[:2]
land = np.asarray(Image.open(mp).convert("LA")).astype(np.float32)[..., 1] / 255.0
lk = np.asarray(Image.open(lp).convert("RGB")).astype(np.float32) / 255.0
lake = np.clip((lk[..., 1] - np.maximum(lk[..., 0], lk[..., 2]) - 0.1) / 0.6, 0.0, 1.0)
tyh = Y0 + HZV * (Y1 - Y0); P = -math.atan(tyh)                          # the eye's pitch: the far horizon where the tangent is tan(-P)
def dirs(tx, ty):
    cp, sp = math.cos(P), math.sin(P)
    dx, dy, dz = tx, cp - ty * sp, ty * cp + sp
    return np.degrees(np.arctan2(dx, dy)), np.degrees(np.arctan2(dz, np.sqrt(dx * dx + dy * dy)))
def tan_of(az, el):   # a direction back to the frame's tangents
    a, e = np.radians(az), np.radians(el); dx, dy, dz = np.sin(a) * np.cos(e), np.cos(a) * np.cos(e), np.sin(e)
    cp, sp = math.cos(P), math.sin(P); fwd = dy * cp + dz * sp; up = -dy * sp + dz * cp
    return dx / fwd, up / fwd
ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
tx = X0 + (xs + 0.5) / W * (X1 - X0); ty = Y1 - (ys + 0.5) / H * (Y1 - Y0)
AZ, EL = dirs(tx, ty)
sky = (land < 0.01) & (lake < 0.01) & (EL > 0.15)
sky = ndi.binary_erosion(sky, iterations=2)
def sample(path, az, el, scale=1):
    pic = Image.open(path).convert("RGB"); SW, SH = pic.size
    r0 = max(0, int((0.5 - (float(el.max()) + 1.5) / 180.0) * SH)); r1 = min(SH, int((0.5 - (float(el.min()) - 1.5) / 180.0) * SH) + 2)
    band = np.asarray(pic.crop((0, r0, SW, r1))).astype(np.float32) / 255.0
    u = ((az / 360.0) % 1.0) * SW; v = (0.5 - el / 180.0) * SH - r0
    u0 = np.floor(u).astype(int); v0 = np.clip(np.floor(v).astype(int), 0, band.shape[0] - 2)
    fu = (u - u0)[..., None]; fv = np.clip(v - v0, 0, 1)[..., None]; u1 = (u0 + 1) % SW; u0 = u0 % SW
    return band[v0, u0] * (1 - fu) * (1 - fv) + band[v0, u1] * fu * (1 - fv) + band[v0 + 1, u0] * (1 - fu) * fv + band[v0 + 1, u1] * fu * fv
# 1. the photograph's turn: the one under which its sky best matches the render's sky (luminance, correlation), searched coarse then fine
sub = (slice(None, None, 6), slice(None, None, 6)); m = sky[sub]; az_s, el_s = AZ[sub][m], EL[sub][m]
ren = im[sub][m] @ np.array([0.2126, 0.7152, 0.0722], np.float32)
def score(th, sg):
    s = sample(oldp, sg * az_s + th, el_s) @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    return float(np.corrcoef(s, ren)[0, 1])
best = max(((score(th, sg), th, sg) for sg in (1, -1) for th in range(0, 360, 3)))
_, th0, sg = best
for step in (0.5, 0.1):
    best = max(((score(th0 + d, sg), th0 + d, sg) for d in np.arange(-3 * step * 2, 3 * step * 2 + 1e-9, step)))
    th0 = best[1]
print("vesta_recrisp.py: the photograph turned %.1f degrees (sign %d), its sky matching the render's at r=%.3f" % (th0, sg, best[0]))
NTH = float(ABSTH) if ABSTH is not None else th0 + DTH; print("vesta_recrisp.py: the new sky turned %.1f degrees, read %.2f times wider" % (NTH, SKYK))
# 2. the render's colours from the photograph's, channel by channel (a table learned where the sky is open)
old_full = sample(oldp, sg * AZ[sky] + th0, EL[sky]); ren_full = im[sky]
LUT = []
for c in range(3):
    o, r = old_full[:, c], ren_full[:, c]; edges = np.quantile(o, np.linspace(0, 1, 41)); xs_, ys_ = [], []
    for i in range(40):
        k = (o >= edges[i]) & (o <= edges[i + 1])
        if k.sum() > 30: xs_.append(float(np.median(o[k]))); ys_.append(float(np.median(r[k])))
    xs_, ys_ = np.array(xs_), np.maximum.accumulate(np.array(ys_)); LUT.append((xs_, ys_))
def mapc(v):
    out = np.empty_like(v)
    for c in range(3):
        xs_, ys_ = LUT[c]; x = v[..., c]; y = np.interp(x, xs_, ys_)
        s0 = (ys_[1] - ys_[0]) / max(1e-4, xs_[1] - xs_[0]); s1 = (ys_[-1] - ys_[-2]) / max(1e-4, xs_[-1] - xs_[-2])
        y = np.where(x < xs_[0], ys_[0] + (x - xs_[0]) * s0, y); y = np.where(x > xs_[-1], ys_[-1] + (x - xs_[-1]) * s1, y)   # (beyond the table: its end's slope)
        out[..., c] = y
    return np.clip(out, 0, 1)
err = float(np.abs(mapc(old_full) - ren_full).mean()); print("vesta_recrisp.py: the colour table's error on the old sky, %.4f" % err)
out = im.copy()
# 3. the sky itself, read anew (in full: where the land is partly over it, by the land's own cover). The mist pass holds each leaf card
# whole, so between the leaves at a canopy's edge the render shows the sky where the mist says land: a pixel there as the sky beside it
# is sky seen between the leaves, and takes the new sky too (else the old sky stays in those gaps, a light rim round the trees)
def local_mean(img, msk, sig):
    w = ndi.gaussian_filter(msk.astype(np.float32), sig); o = np.stack([ndi.gaussian_filter(img[..., c] * msk, sig) for c in range(3)], -1)
    return o / np.maximum(w, 1e-4)[..., None], w
pure = sky & (ndi.distance_transform_edt(~(land > 0.01)) > 3)
loc4, lw4 = local_mean(im, pure, 4.0); loc24, lw24 = local_mean(im, pure, 24.0)
LOC = np.where((lw4 > 0.02)[..., None], loc4, loc24); near = lw24 > 0.01
like = np.exp(-(np.sqrt(((im - LOC) ** 2).sum(-1)) / float(os.environ.get("LIKE", "0.05"))) ** 2) * near
land_eff = np.clip(land, 0, 1) * (1 - like * (land > 0.01) * (EL > 0.3))
# KEY=1 (by Night, where the trees are far darker than the sky): within a few pixels of the land's outline, how much of each pixel is sky
# is read from its own brightness, between the dark of the trees (TREEL) and the old sky beside it, and just that share is taken anew
KEY = os.environ.get("KEY") == "1"; LUMW = np.array([0.2126, 0.7152, 0.0722], np.float32); LT = float(os.environ.get("TREEL", "0.02"))
def keyed(cover, LOCAL, nearby, band_px=int(os.environ.get("KEYBAND", "12"))):
    din = ndi.distance_transform_edt(cover > 0.5); band = (cover > 0.01) & (din <= band_px) & nearby
    f = np.clip(((im @ LUMW) - LT) / np.maximum((LOCAL @ LUMW) - LT, 0.02), 0, 1)
    return np.where(band, np.minimum(cover, 1 - f), cover)
if KEY: land_eff = np.minimum(land_eff, keyed(land, LOC, near))
skyw = np.clip(1 - land_eff, 0, 1) * (1 - lake) * (EL > 0.0)
k = skyw > 0.001
new_sky = mapc(sample(newp, sg * AZ[k] * SKYK + NTH, np.maximum(EL[k] * SKYK, 0.2)))
old_sky = mapc(sample(oldp, sg * AZ[k] + th0, EL[k]))
# at the land's edge the render's own sky, measured just beside it, is what is taken away (a long exposure glows brighter by the trees
# than the photograph read there; taking that glow away too leaves no light rim round the trees)
def local_mean(img, msk, sig):
    w = ndi.gaussian_filter(msk.astype(np.float32), sig); o = np.stack([ndi.gaussian_filter(img[..., c] * msk, sig) for c in range(3)], -1)
    return o / np.maximum(w, 1e-4)[..., None], w
rim = ((land > 0.01) | (ndi.distance_transform_edt(~(land > 0.01)) <= 3)) & near
rimk = rim[k]; old_sky[rimk] = LOC[k][rimk]
a_ = skyw[k][:, None]
out[k] = np.clip(im[k] + (new_sky - old_sky) * a_, 0, 1)      # the render's own pixel, its sky part replaced by the new sky (the land's edge kept)
# 4. the lake's mirror of the sky: the sky at the mirrored height, darkened as the render's lake darkens it; the mirror of the land kept
kl = (lake > 0.01) & (EL < 0)
mtx, mty = tan_of(AZ[kl], -EL[kl]); mpx = np.clip(((mtx - X0) / (X1 - X0) * W - 0.5).round().astype(int), 0, W - 1); mpy = np.clip(((Y1 - mty) / (Y1 - Y0) * H - 0.5).round().astype(int), 0, H - 1)
mland = ndi.grey_dilation(land, size=(5, 5))[mpy, mpx]                 # what the mirror shows there: land (kept) or open sky (taken anew)
o_m = mapc(sample(oldp, sg * AZ[kl] + th0, -EL[kl])); n_m = mapc(sample(newp, sg * AZ[kl] * SKYK + NTH, np.maximum(-EL[kl] * SKYK, 0.2)))
ratio = np.ones((H, W, 3), np.float32); rk = im[kl] / np.maximum(o_m, 0.02); ratio[kl] = np.clip(rk, 0, 2.5)
for c in range(3): ratio[..., c] = ndi.gaussian_filter(ratio[..., c], 6)
wsky = np.clip(1 - mland * 1.5, 0, 1)[:, None] * lake[kl][:, None]
# the same at the mirrored land's edge: the render's own mirrored sky beside it is what is taken away
mfull = np.zeros((H, W), np.float32); mfull[kl] = land[mpy, mpx]
mpure = np.zeros((H, W), bool); mpure[kl] = ndi.grey_dilation(land, size=(5, 5))[mpy, mpx] < 0.005
ml4, mw4 = local_mean(im, mpure, 4.0); ml24, mw24 = local_mean(im, mpure, 24.0)
MLOC = np.where((mw4 > 0.02)[..., None], ml4, ml24); mnear = mw24 > 0.01
mlike = np.exp(-(np.sqrt(((im - MLOC) ** 2).sum(-1)) / float(os.environ.get("LIKE", "0.05"))) ** 2) * mnear
mland_eff = mfull * (1 - mlike * (mfull > 0.01))
if KEY: mland_eff = np.minimum(mland_eff, keyed(mfull, MLOC, mnear))
wsky = (np.clip(1 - mland_eff[kl] * 1.15, 0, 1) * lake[kl])[:, None]
mrim = np.zeros((H, W), bool); mrim[kl] = (mfull[kl] >= 0.005) | (ndi.distance_transform_edt(~(mfull > 0.005))[kl] <= 3)
mr = mrim[kl] & mnear[kl]
o_eff = o_m * ratio[kl]; o_eff[mr] = MLOC[kl][mr]
out[kl] = np.clip(im[kl] + (n_m * ratio[kl] - o_eff) * wsky, 0, 1)
Image.fromarray((out * 255 + 0.5).astype(np.uint8)).save(outp)
print("vesta_recrisp.py:", outp, "(the sky %.1f%% of the frame, the lake %.1f%%)" % (100 * k.mean(), 100 * kl.mean()))
