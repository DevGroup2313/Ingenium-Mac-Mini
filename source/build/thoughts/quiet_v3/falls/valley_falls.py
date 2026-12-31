#!/usr/bin/env python3
"""valley_falls.py : the elven valley's falls, angled as first made, in pairs (Quiet Screen, 31 December 2026).

The owner's words (31 December 2026), of the middle fall set upright by upright_vale.py (Ingenium 9.14): "what makes it look fake is the
small, narrow and really slim start of the waterfall and then its just thick and wider and luscious and it looks like a weird transition
and very fake and synthetic. I also think that the waterfall just being one odd one without a pair looks really weird placed in the middle
like that and also the bridge seems to be glitching where the waterfall seems to show in the background"; "I want more waterfalls added to
really give the beautiful ethereal elven valley feel and animation"; and then: "I want the curved or sideway waterfalls from the original
design, they never needed to be removed, just refined and improved. I think that the angled look or cross waterfall looks way better when
done right than just falling straight down."

So this starts again from the valley as first made (9.13's vale.json, vale_falls.webp and the two still pictures: restore them before a
run; the land pictures and the mask were never changed) and, to the valley's pictures as the page carries them (lands/), and to nothing else:
- the middle fall keeps its own film and its slant, refined: its narrow lip no longer stays narrow down to the bridge and then widens behind
  it; each frame is drawn again so that the water widens from its lip continuously above the bridge (the film's top read faster, its first
  rows a little wider about the water's own line), and below the bridge it is the full, wide fall it was;
- it has a twin, the same film turned round, slanting toward it from the right, so the two angled falls cross behind the bridge;
- beside each side fall, a second one, turned round (the right side fall's film; the left side fall's film, its foot, cut for what once
  stood before it, filled from the water above it), standing on bare rock and fading into mist at its foot;
- what stands in front of the middle pair (the bridge, its railing, the gorge's rocks and plants) is written in the valley's mask (its blue,
  unused until now), so the screen hides the falls there; along the railing the whole band is hidden and the water seen between its
  balusters is laid into the land's own picture, still: nothing flickers through the bridge;
- under each new fall the rock is wet (darkened a little, cooled), and the old straight streak in the middle is dried (it took the colour
  and light of the rock either side, keeping its grain);
- vale.json has the six cuts (each its window, its film, whether turned round, its fade), the sheet holds the three films and the filled
  one, and the two small pictures the lake mirrors are laid again.
The screen draws up to six falls, turns a fall round when its cut says so, fades its foot, and reads the mask's blue (quiet_screen.html).

    python3 valley_falls.py LANDS_DIR [--preview OUT_DIR]      (LANDS_DIR: thoughts/quiet_v3/lands; it is changed in place)

Run once, on the valley as first made: a run on the upright fall, or on six falls, stops."""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

LANDS = sys.argv[1]
PREVIEW = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
meta = json.load(open(os.path.join(LANDS, "vale.json"), encoding="utf-8"))
if len(meta["cuts"]) != 3:
    sys.exit("valley_falls.py: the valley has %d falls, not the three it was made with; nothing done" % len(meta["cuts"]))
cm, cr, cl = meta["cuts"]                 # the middle (its film, slanting), the right side fall (film A), the left side fall (film B)
if abs(cm["v"][0]) < 1e-6:
    sys.exit("valley_falls.py: the middle fall is the upright one; restore the valley as first made (9.13's files) and run again")
W_, H_ = meta["size"]
AZ0, AZ1 = meta["az"]
EL0, EL1 = meta["el"]
PX = W_ / (AZ1 - AZ0)
PY = H_ / (EL0 - EL1)
sheet = np.asarray(Image.open(os.path.join(LANDS, "vale_falls.webp")).convert("L")).astype(np.float32)
mask = np.asarray(Image.open(os.path.join(LANDS, "vale_mask.png")).convert("RGB")).copy()
lands = {"night": np.asarray(Image.open(os.path.join(LANDS, "vale_land.jpg")).convert("RGB")).astype(np.float32),
         "day": np.asarray(Image.open(os.path.join(LANDS, "vale_day_land.jpg")).convert("RGB")).astype(np.float32)}
land_cov = mask[..., 0] > 128
haze = mask[..., 1].astype(int)
WALL_HAZE = 38                            # the middle cliff (a film's cliff) in the mask's green; what stands before it has other values


def col(az):
    return (az - AZ0) * PX


def row(el):
    return (EL0 - el) * PY


def cliff_top(az):
    return EL0 - int(np.argmax(land_cov[:, int(round(col(az)))])) / PY


def frames_of(c):
    x0, y0, tw, th, per = c["t"]
    return np.stack([sheet[y0 + (k // per) * th:y0 + (k // per) * th + th, x0 + (k % per) * tw:x0 + (k % per) * tw + tw] for k in range(c["n"])])


FM, FA, FB = frames_of(cm), frames_of(cr), frames_of(cl)
nM, thM, twM = FM.shape
nA, thA, twA = FA.shape
nB, thB, twB = FB.shape

# --- the middle fall refined. Its film still carries the holes cut where the bridge crossed it in its first place; they are filled first,
# along the water's own slant (each row moved so the water stands upright, the holes filled from the water just above and below them,
# each row moved back). Then each frame is drawn again: row q of the new frame (0 its lip, 1 its foot) shows row q ** P of the film, so the
# film's narrow top is seen in the first part, above the bridge, widening there as it falls; and its first rows wider about the water's
# own line (WIDEN at the lip, back to the film's own width three tenths of the way down), as a stream arriving over the brink
P, WIDEN, WIDEN_TO, TOPIN = 0.8, 0.6, 0.3, 0.0
cols = np.arange(twM, dtype=np.float32)
rowsF = np.arange(thM, dtype=np.float32)
bx0, by0 = col(cm["r"][0]), row(cm["r"][1])                                     # the film's first place in the land's picture
bw0, bh0 = cm["r"][2] * PX, cm["r"][3] * PY
front0 = (land_cov & (haze != WALL_HAZE)).astype(np.float32)
YY0 = by0 + (rowsF[:, None] + 0.5) * bh0 / thM + 0.0 * cols[None, :]
XX0 = bx0 + (cols[None, :] + 0.5) * bw0 / twM + 0.0 * rowsF[:, None]
hole0 = ndi.map_coordinates(front0, [YY0, XX0], order=1, mode="constant", cval=0.0) > 0.3
mean0 = FM.mean(0) * (~hole0)
cent = (mean0 * cols[None, :]).sum(1) / np.maximum(mean0.sum(1), 1e-3)
have = mean0.sum(1) > 50.0
cent = ndi.gaussian_filter1d(np.interp(rowsF, rowsF[have], cent[have]), 9.0, mode="nearest")
shift = twM / 2.0 - cent


def move_rows(img, sh):
    out = np.zeros_like(img)
    for y in range(img.shape[0]):
        out[y] = ndi.shift(img[y], sh[y], order=1, mode="constant", cval=0.0)
    return out


hole_up = move_rows(hole0.astype(np.float32), shift) > 0.3
FMf = np.empty_like(FM)
for k in range(nM):
    f = move_rows(FM[k], shift)
    for c in range(twM):
        g = np.nonzero(~hole_up[:, c])[0]; bad = np.nonzero(hole_up[:, c])[0]
        if len(g) >= 2 and len(bad):
            f[bad, c] = np.interp(bad, g, f[g, c])
    FMf[k] = move_rows(f, -shift)
print("valley_falls.py: the middle film's old holes filled along its slant (%d points a frame)" % int(hole0.sum()))
mean = ((FMf / 255.0) ** 2).mean(0)
centre = ndi.uniform_filter1d((mean * cols[None, :]).sum(1) / np.maximum(mean.sum(1), 1e-6), 15)
q = (rowsF + 0.5) / thM
# her words (31 December 2026), of the pair's tops: "they look really fake like they are just coming out of nowhere". The film's first rows
# are its narrowest and thinnest; the fall here begins Q0 of the way down its film, where the water is already broad and streaked, and the
# cliff's edge cuts it there: the water arrives over the brink whole
Q0 = float(os.environ.get("Q0", "0.24"))
yf = np.clip((Q0 + (1.0 - Q0) * q ** P) * thM - 0.5, 0, thM - 1)
s_w = 1.0 + WIDEN * np.clip(1.0 - q / WIDEN_TO, 0.0, 1.0) ** 2
# her words (31 December 2026), of the fall before: "the small, narrow and really slim start of the waterfall and then its just thick and
# wider and luscious ... a weird transition"; and of this pair's tops: "they look really fake like they are just coming out of nowhere".
# So the fall's width is measured row by row in its film, and its first part is drawn wider, from LIPW of its body's width at the lip to
# its own width LIPQ of the way down: the water arrives over the brink as a broad ribbon, then falls and spreads as filmed
LIPW, LIPQ = float(os.environ.get("LIPW", "0")), float(os.environ.get("LIPQ", "0.38"))
if LIPW > 0:
    wsum = np.maximum(mean.sum(1), 1e-6)
    wid = 2.0 * np.sqrt(np.maximum((mean * (cols[None, :] - centre[:, None]) ** 2).sum(1) / wsum, 1.0))
    wid = ndi.gaussian_filter1d(wid, 6.0, mode="nearest")
    w_at = np.interp(yf, rowsF, wid)                                              # the film's width at each new row
    body = float(np.median(w_at[(q > LIPQ) & (q < 0.7)]))
    t_ = np.clip(q / LIPQ, 0.0, 1.0); t_ = t_ * t_ * (3.0 - 2.0 * t_)
    tgt = (LIPW * body) * (1.0 - t_) + w_at[np.argmin(np.abs(q - LIPQ))] * t_
    s_w = np.maximum(s_w, np.clip(tgt / np.maximum(w_at, 1.0), 1.0, 5.0) * (q < LIPQ) + 1.0 * (q >= LIPQ))
    print("valley_falls.py: the fall's lip as wide as %.0f%% of its body (it was %.0f%%), back to its own width %.0f%% of the way down"
          % (LIPW * 100, 100.0 * w_at[1] / max(body, 1.0), LIPQ * 100))
cy = np.interp(yf, rowsF, centre)
XX = cy[:, None] + (cols[None, :] - cy[:, None]) / s_w[:, None]
YY = np.repeat(yf[:, None], twM, axis=1)
topin = np.clip(q / TOPIN, 0.0, 1.0) ** 0.7 if TOPIN > 0 else np.ones_like(q)
FMr = np.stack([ndi.map_coordinates(FMf[k], [YY, XX], order=1, mode="constant", cval=0.0) * topin[:, None] for k in range(nM)])
# the brink. Her words (31 December 2026), of the pair pouring from the cliff's edge: "they look really fake like they are just coming out of
# nowhere ... I like the way the water looks and move but the top looks bad". Water at a lip is a dense ribbon before it breaks into spray:
# over the fall's first part (LIP_T of its height) its core is made denser, toward whole at the lip; its soft edges are left as they are
LIP, LIP_T = float(os.environ.get("LIP", "0.3")), float(os.environ.get("LIP_T", "0.12"))
if LIP > 0:
    wl = LIP * np.clip(1.0 - q / LIP_T, 0.0, 1.0) ** 1.5
    a_ = FMr / 255.0
    core = np.clip((a_ - 0.12) / 0.38, 0.0, 1.0)
    FMr = np.clip((a_ + wl[None, :, None] * core * (1.0 - a_)) * 255.0, 0.0, 255.0)
    print("valley_falls.py: the brink made dense, %.0f%% toward whole at the lip, over its first %.0f%%" % (LIP * 100, LIP_T * 100))
dq0 = (1.0 - Q0) * P * (0.02 ** (P - 1.0))
v_m = [round(cm["v"][0] * (1.0 + WIDEN), 3), round(cm["v"][1] / min(dq0, 4.0), 3), round(cm["v"][2], 3), round(cm["v"][3] / P, 3)]
LIP_X = float(cy[2] / twM)                                                       # where the water leaves its lip, across the frame
print("valley_falls.py: the middle fall's frames drawn again (rows ** %.2f, its lip %.0f%% wider), its flow %s (it was %s); its lip at %.2f across" % (P, WIDEN * 100, v_m, cm["v"], LIP_X))

# --- film B's foot: the hole cut for what stood before it at its first place, filled from the water just above it, row by row downward
mx = FB.max(0)
span_cols = mx[int(thB * 0.62):int(thB * 0.72)].max(0) > 60
hole = np.zeros_like(mx, bool)
hole[int(thB * 0.72):, :] = (mx[int(thB * 0.72):, :] < 25) & span_cols[None, :]
FBf = FB.copy()
for y in range(int(thB * 0.72), thB):
    if hole[y].any():
        FBf[:, y, hole[y]] = np.maximum(FBf[:, y, hole[y]], FBf[:, y - 12, hole[y]] * 0.93)
print("valley_falls.py: film B's foot filled at %d points" % int(hole.sum()))


def water_mid(F):
    prof = ((F / 255.0) ** 2).mean(axis=(0, 1))
    return float((prof * np.arange(F.shape[2])).sum() / prof.sum() / F.shape[2])


midA, midB = water_mid(FA), water_mid(FB)


# --- the sheet: the middle's film (drawn again), film A, film B, film B filled
perM, perA, perB = cm["t"][4], cr["t"][4], cl["t"][4]
rowsM = int(np.ceil(nM / perM)) * thM
rowsA = int(np.ceil(nA / perA)) * thA
rowsB = int(np.ceil(nB / perB)) * thB
S2 = np.zeros((rowsM + rowsA + 2 * rowsB, sheet.shape[1]), np.float32)


def place(F, y0, per, tw, th):
    for k in range(F.shape[0]):
        S2[y0 + (k // per) * th:y0 + (k // per) * th + th, (k % per) * tw:(k % per) * tw + tw] = F[k]


place(FMr, 0, perM, twM, thM)
place(FA, rowsM, perA, twA, thA)
place(FB, rowsM + rowsA, perB, twB, thB)
place(FBf, rowsM + rowsA + rowsB, perB, twB, thB)
tM = [0, 0, twM, thM, perM]
tA = [0, rowsM, twA, thA, perA]
tBf = [0, rowsM + rowsA + rowsB, twB, thB, perB]
if S2.shape[0] > 4096:
    sys.exit("valley_falls.py: the sheet would be %d points tall, more than every device can hold (4096)" % S2.shape[0])

# --- the six cuts
MID = -0.02                                   # the bridge's middle: the pair slant toward it, the left as filmed, the right turned round
az0, el0, wM, hM = cm["r"]
SHIFT = float(os.environ.get("PAIR_SHIFT", "2.65"))   # how far left the filmed fall moves, so it slants toward the middle
left_x = az0 - SHIFT
right_x = 2 * MID - (left_x + wM)                                           # its mirror image about the middle
lip_l, lip_r = left_x + LIP_X * wM, right_x + (1.0 - LIP_X) * wM            # where each leaves its lip
# her words of the first try: "they look really fake like they are just coming out of nowhere ... I like the way the water looks and move
# but the top looks bad": a fall comes over the brink from behind it. So each window starts above the cliff's own edge (RAISE): the screen
# draws a fall only where there is land, so the skyline itself cuts the water, and the fall pours over the edge, broad from its first row
RAISE = float(os.environ.get("RAISE", "0.4"))
left_r = [round(left_x, 4), round(cliff_top(lip_l) + RAISE, 4), wM, hM]
right_r = [round(right_x, 4), round(cliff_top(lip_r) + RAISE, 4), wM, hM]
cuts = [
    {"r": left_r, "t": tM, "n": nM, "fps": cm["fps"], "v": v_m, "day": cm["day"], "night": cm["night"], "fade": 0.10},
    {"r": right_r, "t": tM, "n": nM, "fps": cm["fps"], "v": v_m, "day": cm["day"], "night": cm["night"], "fade": 0.10, "m": 1},
]
cr2 = dict(cr); cr2["t"] = tA; cuts.append(cr2)
cl2 = dict(cl); cl2["t"] = tBf; cuts.append(cl2)       # the left fall from its filled film: its foot is hidden as before


def window(mid, turned, az_water, el_top, w, h):
    m = (1.0 - mid) if turned else mid
    return [round(az_water - m * w, 4), round(el_top, 4), round(w, 4), round(h, 4)]


wA, hA = cr["r"][2], cr["r"][3]
wB, hB = cl["r"][2], cl["r"][3]
cuts.append({"r": window(midA, True, 34.6, cliff_top(34.6) + RAISE * 0.8, wA * 0.86, hA * 0.86), "t": tA, "n": cr["n"], "fps": cr["fps"],
             "v": cr["v"], "day": cr["day"], "night": cr["night"], "fade": 0.34, "m": 1})
cuts.append({"r": window(midB, True, -35.0, cliff_top(-35.0) + RAISE * 0.8, wB, hB), "t": tBf, "n": cl["n"], "fps": cl["fps"],
             "v": cl["v"], "day": cl["day"], "night": cl["night"], "fade": 0.30, "m": 1})
for name, c in zip(("middle, left (as filmed)", "middle, right (turned)", "right", "left", "right, beside it", "left, beside it"), cuts):
    print("valley_falls.py: %-26s window %s%s, fade %.2f" % (name, c["r"], " turned round" if c.get("m") else "", c.get("fade", 0)))
FILMS = {tuple(tM): FMr, tuple(tA): FA, tuple(tBf): FBf}


def lay_window(c, F2):
    """the window's points in the land's picture, with the film value F2 (a frame or the mean) read as the screen reads it"""
    x0, x1 = col(c["r"][0]), col(c["r"][0] + c["r"][2])
    y0, y1 = row(c["r"][1]), row(c["r"][1] - c["r"][3])
    ys, xs = np.mgrid[max(0, int(y0)):min(H_, int(np.ceil(y1))), max(0, int(x0)):min(W_, int(np.ceil(x1)))]
    qx = (xs + 0.5 - x0) / (x1 - x0)
    qy = (ys + 0.5 - y0) / (y1 - y0)
    if c.get("m"):
        qx = 1.0 - qx
    ok = (qx >= 0) & (qx <= 1) & (qy >= 0) & (qy <= 1)
    fx = np.clip((qx * F2.shape[1]).astype(int), 0, F2.shape[1] - 1)
    fy = np.clip((qy * F2.shape[0]).astype(int), 0, F2.shape[0] - 1)
    w = F2[fy, fx] * ok
    if c.get("fade"):
        f = c["fade"]; t = np.clip((qy - (1 - f)) / f, 0, 1); w = w * (1.0 - t * t * (3 - 2 * t))
    return ys, xs, w, qy


def mean_water(c):
    F = FILMS[tuple(c["t"])]
    return lay_window(c, ((F / 255.0) ** 2).mean(0))


# --- what stands in front of the middle pair: the mask's blue (the bridge and its railing's band, the gorge's rocks and plants)
blue = np.zeros((H_, W_), np.float32)
rail_gaps = np.zeros((H_, W_), bool)
for c in cuts[:2]:
    x0, x1 = int(col(c["r"][0])) - 2, int(np.ceil(col(c["r"][0] + c["r"][2]))) + 2
    y0, y1 = int(row(c["r"][1])) - 2, int(np.ceil(row(c["r"][1] - c["r"][3]))) + 2
    front = land_cov[y0:y1, x0:x1] & (haze[y0:y1, x0:x1] != WALL_HAZE)
    up = np.zeros_like(front)
    for k in range(1, 9):
        up[:-k] |= front[k:]
    band = up & ~front
    rows_br = front.mean(1) > 0.6
    band &= np.repeat(np.convolve(rows_br, np.ones(17), "same")[:, None] > 0, band.shape[1], axis=1)
    rail_gaps[y0:y1, x0:x1] |= band
    blue[y0:y1, x0:x1] = np.maximum(blue[y0:y1, x0:x1], (front | band).astype(np.float32))
    # what stands up from the cliff's edge over a fall's top (a tree, a rock): drawn in front of the water, so the water starts at the edge
    # itself and is never laid over a tree on the skyline
    lc = land_cov[y0:y1, x0:x1]
    sky_row = np.where(lc.any(0), lc.argmax(0), lc.shape[0]).astype(np.float32)
    ridge = ndi.minimum_filter1d(ndi.maximum_filter1d(sky_row, 17), 17)
    tops = lc & (np.arange(lc.shape[0])[:, None] < ridge[None, :] - 1)
    blue[y0:y1, x0:x1] = np.maximum(blue[y0:y1, x0:x1], tops.astype(np.float32))
blue = np.asarray(Image.fromarray((blue * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32) / 255.0
mask[..., 2] = np.clip(blue * 255 + 0.5, 0, 255).astype(np.uint8)
print("valley_falls.py: the mask's blue marks %d points in front of the middle pair (%d of them the railing's band)" % (int((blue > 0.5).sum()), int(rail_gaps.sum())))


def lay_colour(look, c, qy):
    u, w = c[look]
    u = np.array(u, np.float32); ratio = sum(w) / sum(u)
    return u[None, :] * (1.0 + (ratio - 1.0) * qy[:, None])


def lay(px, wv, cc):
    """the screen's own way (falls()): ld = sqrt(mix(ld^2, c^2, w)) with its two tones of the water"""
    lo = cc * np.array([0.80, 0.87, 0.96], np.float32)
    hi = (cc * 0.55 + 0.45 * (cc * np.array([0.30, 0.50, 0.20], np.float32)).sum(axis=1, keepdims=True)) * 1.16
    s_ = np.clip((wv - 0.30) / 0.70, 0.0, 1.0); s_ = s_ * s_ * (3 - 2 * s_)
    c2 = np.clip(lo + (hi - lo) * s_[:, None], 0.0, 1.0)
    ld = px / 255.0
    return np.sqrt(ld * ld * (1 - wv[:, None]) + c2 * c2 * wv[:, None]) * 255.0


for look, L in lands.items():
    lum = L.mean(2)
    # the old straight streak in the middle, dried: across it (x 1798 to 1855, measured on both pictures) each row takes the light and
    # colour of the rock either side, drawn straight across, and keeps its own grain (a little stronger, as dry rock shows it)
    a0, a1 = 1798, 1855
    xs_ = np.arange(a0, a1)
    taper = np.clip(np.minimum(xs_ - a0, a1 - 1 - xs_) / 8.0, 0.0, 1.0)
    for y in range(int(row(cliff_top(-0.13))) + 2, int(row(0.2))):
        okm = haze[y, a0:a1] == WALL_HAZE
        if okm.mean() < 0.5:
            continue
        own = lum[y, a0:a1]
        own_s = np.convolve(np.pad(own, 4, mode="edge"), np.ones(9) / 9, "valid")
        left, right = L[y, a0 - 32:a0 - 4].mean(0), L[y, a1 + 3:a1 + 31].mean(0)
        f = ((xs_ - a0) / float(a1 - a0))[:, None]
        new = left[None, :] * (1 - f) + right[None, :] * f + ((own - own_s) * 1.3)[:, None]
        t = (taper * okm)[:, None]
        L[y, a0:a1] = L[y, a0:a1] * (1 - t) + np.clip(new, 0, 255) * t
    # the rock wet under each new fall and under the middle pair (along the water's own slanting line), fading toward the foot
    for c in [cuts[0], cuts[1], cuts[4], cuts[5]]:
        ys, xs, w, qy = mean_water(c)
        wet = np.asarray(Image.fromarray(np.clip(w * 255 * 3, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3.0))).astype(np.float32) / 255.0
        wet *= np.clip(1.0 - (qy - 0.6) / 0.4, 0.0, 1.0)
        rock = land_cov[ys, xs] & ((haze[ys, xs] == WALL_HAZE) if c in cuts[:2] else True)
        k = (1.0 - 0.22 * wet * rock)[..., None]
        tint = np.array([0.97, 0.99, 1.04], np.float32)
        L[ys, xs] = L[ys, xs] * k * (1.0 + (tint - 1.0) * (1.0 - k) / 0.22)
    # the water seen between the railing's balusters, laid still into the land
    for c in cuts[:2]:
        ys, xs, w, qy = mean_water(c)
        g = rail_gaps[ys, xs] & (haze[ys, xs] == WALL_HAZE)
        if g.any():
            L[ys[g], xs[g]] = lay(L[ys[g], xs[g]], w[g], lay_colour(look, c, qy[g]))
    lands[look] = np.clip(L, 0, 255)


# --- the small pictures the lake mirrors: the land with its six falls at one moment, laid again whole
def one_moment(look):
    big = lands[look].copy()
    for ci, c in enumerate(cuts):
        F = FILMS[tuple(c["t"])]
        fr = (F[int((ci * 0.37 % 1.0) * F.shape[0])] / 255.0) ** 2
        ys, xs, w, qy = lay_window(c, fr)
        w = w * (1.0 - blue[ys, xs])
        sel = w > 0.003
        big[ys[sel], xs[sel]] = lay(big[ys[sel], xs[sel]], w[sel], lay_colour(look, c, qy[sel]))
    return big


for name, look in (("vale_still.jpg", "night"), ("vale_day_still.jpg", "day")):
    p = os.path.join(LANDS, name)
    small = Image.open(p)
    sw, sh_ = small.size
    big = one_moment(look)
    keep_sky = np.asarray(small.convert("RGB")).astype(np.float32)
    new = np.asarray(Image.fromarray(np.clip(big, 0, 255).astype(np.uint8)).resize((sw, sh_), Image.LANCZOS)).astype(np.float32)
    cov = np.asarray(Image.fromarray((land_cov * 255).astype(np.uint8)).resize((sw, sh_), Image.BILINEAR)).astype(np.float32)[..., None] / 255.0
    res = new * cov + keep_sky * (1 - cov)
    Image.fromarray(np.clip(res + 0.5, 0, 255).astype(np.uint8)).save(p, quality=90, subsampling=0)
    if PREVIEW:
        os.makedirs(PREVIEW, exist_ok=True)
        Image.fromarray(np.clip(big, 0, 255).astype(np.uint8)).save(os.path.join(PREVIEW, "moment_%s.png" % look))
    print("valley_falls.py: %s laid again" % name)

# --- written
Image.fromarray(lands["night"].astype(np.uint8)).save(os.path.join(LANDS, "vale_land.jpg"), quality=92, subsampling=0)
Image.fromarray(lands["day"].astype(np.uint8)).save(os.path.join(LANDS, "vale_day_land.jpg"), quality=92, subsampling=0)
Image.fromarray(mask).save(os.path.join(LANDS, "vale_mask.png"), optimize=True)
Image.fromarray(np.clip(S2 + 0.5, 0, 255).astype(np.uint8)).convert("RGB").save(os.path.join(LANDS, "vale_falls.webp"), "WEBP", quality=78, method=6)
meta["cuts"] = cuts
meta["sheet"] = [int(S2.shape[1]), int(S2.shape[0])]
txt = open(os.path.join(LANDS, "vale.json"), encoding="utf-8").read()
json.dump(meta, open(os.path.join(LANDS, "vale.json"), "w", encoding="utf-8"), separators=(",", ":") if "\n" not in txt.strip() else None)
print("valley_falls.py: vale.json six cuts, the sheet %dx%d, vale_falls.webp %d bytes" % (S2.shape[1], S2.shape[0], os.path.getsize(os.path.join(LANDS, "vale_falls.webp"))))
