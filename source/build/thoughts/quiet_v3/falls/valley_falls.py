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
P, WIDEN_TO = 0.8, 0.3
# 1 January 2027: the lip widened less (it was 0.6): a strong widening bent the water's straight strands into arcs near the top
WIDEN = float(os.environ.get("WIDEN", "0.15"))
# 1 January 2027: her words of the pair poured from the skyline: "This shit looks clipped and pixalated". The water no longer begins
# whole at its first row: it comes in over its first TOPIN of the fall, as a sheet of water thickens over a lip
TOPIN = float(os.environ.get("TOPIN", "0.05"))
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
LIP, LIP_T = float(os.environ.get("LIP", "0.12")), float(os.environ.get("LIP_T", "0.08"))   # 1 January 2027: no dense white block at the lip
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
thMs = thM
if os.environ.get("ARR", "side") == "orig":
    # 1 January 2027, her words of the pair drawn from the film's middle: "This shit looks clipped and pixalated". The first film was cut
    # where the bridge, the rocks and the plants stood before it in its first place (from its first cut row down), and those parts were
    # filled by blending rows: drawn anywhere else they show as arcs and smears. So the nearer fall keeps its first place and size exactly
    # ("the curved or sideway waterfalls from the original design"), where all that was filled stays hidden behind what hid it; only its
    # clean top, the film above its first cut, is drawn longer, up to the notch in the skyline above it, its lip a little broader; its pair
    # is the same water at the same height, narrower and set back, beside it, so the bridge hides the pair's filled part too
    az0o, el0o, w0o, h0o = cm["r"]
    top0 = row(el0o); bpx = h0o * PY / thM
    rh = int(np.nonzero(hole0.any(1))[0].min())
    skyr = ndi.uniform_filter1d(np.where(land_cov.any(0), land_cov.argmax(0), H_).astype(np.float32), 5)
    xl1 = col(az0o) + float(centre[2] / twM) * w0o * PX
    T = float(skyr[int(round(xl1))]) - float(os.environ.get("RAISE_O", "0.1")) * PY
    split_band = top0 + rh * bpx; bottom = top0 + thM * bpx
    thN = int(round((bottom - T) / bpx))
    jj = np.arange(thN, dtype=np.float32); yb = T + (jj + 0.5) * bpx
    yfo = np.where(yb >= split_band, (yb - top0) / bpx - 0.5, rh * np.clip((yb - T) / (split_band - T), 0.0, 1.0) ** 0.95 - 0.5)
    yfo = np.clip(yfo, 0, thM - 1)
    qo = (jj + 0.5) / thN
    WO = float(os.environ.get("WIDEN_O", "0.4"))
    s_wo = 1.0 + WO * np.clip(1.0 - qo / 0.25, 0.0, 1.0) ** 2
    cyo = np.interp(yfo, rowsF, centre)
    XXo = cyo[:, None] + (cols[None, :] - cyo[:, None]) / s_wo[:, None]; YYo = np.repeat(yfo[:, None], twM, axis=1)
    topo = np.clip(qo / TOPIN, 0.0, 1.0) ** 0.7 if TOPIN > 0 else np.ones_like(qo)
    FMr = np.stack([ndi.map_coordinates(FMf[k], [YYo, XXo], order=1, mode="constant", cval=0.0) * topo[:, None] for k in range(nM)])
    thMs = thN
    v_m = [round(cm["v"][0], 3), round(cm["v"][1] * thM / thN, 3), round(cm["v"][2], 3), round(cm["v"][3] * thM / thN, 3)]
    LIP_X = float(cyo[2] / twM)
    ORIG_R = [round(float(az0o), 4), round(float(EL0 - T / PY), 4), round(float(w0o), 4), round(float(thN * bpx / PY), 4)]
    print("valley_falls.py: orig: the first fall in its first place, its clean top (film rows 0 to %d) drawn from row %.0f to %.0f, %d rows"
          " in all (it had %d); its lip at %.2f across, its flow %s" % (rh, T, split_band, thN, thM, LIP_X, v_m))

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
rowsM = int(np.ceil(nM / perM)) * thMs
rowsA = int(np.ceil(nA / perA)) * thA
rowsB = int(np.ceil(nB / perB)) * thB
S2 = np.zeros((rowsM + rowsA + 2 * rowsB, sheet.shape[1]), np.float32)


def place(F, y0, per, tw, th):
    for k in range(F.shape[0]):
        S2[y0 + (k // per) * th:y0 + (k // per) * th + th, (k % per) * tw:(k % per) * tw + tw] = F[k]


place(FMr, 0, perM, twM, thMs)
place(FA, rowsM, perA, twA, thA)
place(FB, rowsM + rowsA, perB, twB, thB)
place(FBf, rowsM + rowsA + rowsB, perB, twB, thB)
tM = [0, 0, twM, thMs, perM]
tA = [0, rowsM, twA, thA, perA]
tBf = [0, rowsM + rowsA + rowsB, twB, thB, perB]
if S2.shape[0] > 4096:
    sys.exit("valley_falls.py: the sheet would be %d points tall, more than every device can hold (4096)" % S2.shape[0])

# --- the six cuts
# Her words (1 January 2027), of the pair crossing in a V behind the bridge: "This looks ridiculous"; then "I HAVE ALREADY TOLD YOU WHAT I
# WANT FOR THE DAMN WATERFALLS". What she told (31 December 2026): the angled, crosswise fall as first made, refined, not falling straight
# down; a pair, not "one odd one without a pair"; a broad start, not "the small, narrow and really slim start"; nothing "coming out of
# nowhere"; "I like the way the water looks and move". So the V is gone. Each of the pair starts at a notch of the middle cliff's own skyline
# (where water runs over a ridge), its window's top just above the edge, so that the skyline itself is its brink (the screen draws a fall
# only where there is land). ARR side (the default): the two side by side, both slanting as first made, the left one at the smaller notch a
# little smaller and set back. ARR cross: the second turned round, crossing the first above the bridge, smaller and set back. The one set
# back is drawn first, so the nearer passes in front of it; the screen starts each fall's film at its own moment, so the two never move
# in step.
ARR = os.environ.get("ARR", "side")
RAISE = float(os.environ.get("RAISE", "0.12"))          # how far above the skyline a window starts: its first rows are cut by the edge
S2_ = float(os.environ.get("BACK", "0.8"))               # the one set back: its size against the nearer one
sky_rows = ndi.uniform_filter1d(np.where(land_cov.any(0), land_cov.argmax(0), H_).astype(np.float32), 5)


def notch(x_px, span):
    xs = np.arange(int(x_px - span), int(x_px + span) + 1)
    return float(xs[int(np.argmax(sky_rows[xs]))])      # the skyline's lowest point near x (rows grow downward)


def az_of(x_px):
    return (x_px + 0.5) / PX + AZ0


wM, hM = cm["r"][2], cm["r"][3]
cfrac = cy / twM                                          # the water's middle, row by row, across the frame
lip1 = notch(col(cm["r"][0] + LIP_X * wM), 22)            # the nearer: its own place as first made, at the notch there
a1 = az_of(lip1)
near = {"r": [round(float(a1 - LIP_X * wM), 4), round(float(cliff_top(a1) + RAISE), 4), round(wM, 4), round(hM, 4)], "t": tM, "n": nM, "fps": cm["fps"],
        "v": v_m, "day": cm["day"], "night": cm["night"], "fade": 0.10}
w2, h2 = wM * S2_, hM * S2_
back_tone = lambda l: [[round(x * 0.9, 4) for x in l[0]], [round(x * 0.9, 4) for x in l[1]]]
if ARR == "orig":
    near = {"r": ORIG_R, "t": tM, "n": nM, "fps": cm["fps"], "v": v_m, "day": cm["day"], "night": cm["night"], "fade": 0.10}
    PW, PDX = float(os.environ.get("PAIRW", "0.78")), float(os.environ.get("PAIRDX", "56"))
    w2o = ORIG_R[2] * PW
    lipn = col(ORIG_R[0]) + LIP_X * ORIG_R[2] * PX
    lip1 = lipn; lip2 = notch(lipn - PDX, 10); a2 = az_of(lip2)
    back = {"r": [round(float(a2 - LIP_X * w2o), 4), ORIG_R[1], round(w2o, 4), ORIG_R[3]], "t": tM, "n": nM, "fps": cm["fps"], "v": v_m,
            "day": back_tone(cm["day"]), "night": back_tone(cm["night"]), "fade": 0.14}
elif ARR == "cross":
    # the second, turned round, from a point of the skyline to the right; its place chosen so the two water lines cross a third of the way
    # from the nearer one's lip to the bridge's deck, and snapped to the lowest point of the skyline close by
    x0n, t1 = near["r"][0], near["r"][1]
    js = np.arange(thM)
    line1_x = x0n + cfrac * wM
    line1_el = t1 - (js + 0.5) / thM * hM
    deck = next(y for y in range(int(row(t1)), H_) if (land_cov[y, int(col(a1)) - 30:int(col(a1)) + 60] & (haze[y, int(col(a1)) - 30:int(col(a1)) + 60] != WALL_HAZE)).mean() > 0.6)
    want_el = t1 - (deck - row(t1)) / 3.0 / PY
    best = None
    for xl in range(int(lip1) + 30, int(lip1) + 230):
        al = az_of(xl); t2 = cliff_top(al) + RAISE * S2_; x02 = al - (1.0 - cfrac[0]) * w2
        l2x = x02 + (1.0 - cfrac) * w2; l2e = t2 - (js + 0.5) / thM * h2
        d = np.interp(line1_el[::-1], l2e[::-1], l2x[::-1]) - line1_x[::-1]      # on the nearer one's rows, how far right the other is
        k = np.nonzero(np.diff(np.sign(d)))[0]
        if len(k):
            el_x = line1_el[::-1][k[0]]
            sc = abs(el_x - want_el)
            if best is None or sc < best[0]:
                best = (sc, xl)
    lip2 = notch(best[1], 6)
    a2 = az_of(lip2)
    back = {"r": [round(float(a2 - (1.0 - cfrac[0]) * w2), 4), round(float(cliff_top(a2) + RAISE * S2_), 4), round(w2, 4), round(h2, 4)], "t": tM,
            "n": nM, "fps": cm["fps"], "v": v_m, "day": back_tone(cm["day"]), "night": back_tone(cm["night"]), "fade": 0.14, "m": 1}
else:
    # the second, beside it at the smaller notch to its left, slanting the same way
    lip2 = notch(lip1 - 0.55 * wM * PX, 16)
    a2 = az_of(lip2)
    back = {"r": [round(float(a2 - LIP_X * w2), 4), round(float(cliff_top(a2) + RAISE * S2_), 4), round(w2, 4), round(h2, 4)], "t": tM, "n": nM,
            "fps": cm["fps"], "v": v_m, "day": back_tone(cm["day"]), "night": back_tone(cm["night"]), "fade": 0.14}
print("valley_falls.py: the pair %s: the nearer's lip at %.0f (skyline row %.0f), the one set back at %.0f (row %.0f)"
      % (ARR, lip1, sky_rows[int(lip1)], lip2, sky_rows[int(lip2)]))
cuts = [back, near]
cr2 = dict(cr); cr2["t"] = tA; cuts.append(cr2)
cl2 = dict(cl); cl2["t"] = tBf; cuts.append(cl2)       # the left fall from its filled film: its foot is hidden as before


def window(mid, turned, az_water, el_top, w, h):
    m = (1.0 - mid) if turned else mid
    return [round(az_water - m * w, 4), round(el_top, 4), round(w, 4), round(h, 4)]


wA, hA = cr["r"][2], cr["r"][3]
wB, hB = cl["r"][2], cl["r"][3]
cuts.append({"r": window(midA, True, 34.6, cliff_top(34.6) + 0.32, wA * 0.86, hA * 0.86), "t": tA, "n": cr["n"], "fps": cr["fps"],
             "v": cr["v"], "day": cr["day"], "night": cr["night"], "fade": 0.34, "m": 1})
cuts.append({"r": window(midB, True, -35.0, cliff_top(-35.0) + 0.32, wB, hB), "t": tBf, "n": cl["n"], "fps": cl["fps"],
             "v": cl["v"], "day": cl["day"], "night": cl["night"], "fade": 0.30, "m": 1})
for name, c in zip(("middle, set back", "middle, nearer", "right", "left", "right, further on", "left, further on"), cuts):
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
    # (no band along the ridge: it cut the tops flat below the skyline, and she saw it. The skyline itself is each fall's brink; what
    # stands in front of the cliff, a tree or a rock, is in "front" above)
# 1 January 2027: each fall's top, where the skyline crosses its window, is no longer cut hard by the land's edge (the mask's land is a
# hard line, and her words were "clipped and pixalated"): below the skyline the water comes in softly over FEATHER points, column by
# column, so it pours over the rock's own line
FEATHER = float(os.environ.get("FEATHER", "7"))
sky_first = np.where(land_cov.any(0), land_cov.argmax(0), H_)
for c in cuts:
    x0, x1 = max(0, int(col(c["r"][0])) - 2), min(W_, int(np.ceil(col(c["r"][0] + c["r"][2]))) + 2)
    y0, y1 = max(0, int(row(c["r"][1])) - 2), min(H_, int(np.ceil(row(c["r"][1] - c["r"][3]))) + 2)
    for x in range(x0, x1):
        sr = int(sky_first[x])
        if not (y0 <= sr < y1):
            continue
        ys_ = np.arange(sr, min(H_, sr + int(FEATHER) + 2))
        t = np.clip((ys_ - sr + 0.5) / FEATHER, 0.0, 1.0)
        blue[ys_, x] = np.maximum(blue[ys_, x], 1.0 - t * t * (3.0 - 2.0 * t))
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
