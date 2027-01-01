#!/usr/bin/env python3
"""arches_vale.py LANDS_DIR : the elven valley's two great arcades made galleries, not screens before the cliff (Quiet Screen, 1 January 2027).

The owner's words (1 January 2027): "The city looks fake, there are windows filled with rocks, they look like fake and play house, there
are literal walls featuring rocks showing lighting which makes absolutely no sense, please fix that." Through the tall lower arches of the
two great arcades (the one below the left town, the one below the right town) the bare cliff showed, and by Night lamps at the columns'
feet lit that rock. So each arch's opening is found (the arcade's columns by their even spacing and smooth stone; each arch's inner curve
where its stone ends going down) and filled with what a real gallery shows there: its inside in deep shade, by Day a dark warm stone,
darkest under the vault; by Night dark; no lamp falls on rock any more (the lights inside the openings taken away). The columns, the arches and everything else are left as they are. The small pictures
the lake mirrors follow. Run once: it stops if the arcades are already galleries."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.signal import find_peaks

D = sys.argv[1]
mp = os.path.join(D, "vale.json"); meta = json.load(open(mp, encoding="utf-8"))
if meta.get("galleries"):
    sys.exit("arches_vale.py: the arcades are already galleries; nothing done")
W, H = meta["size"]
Yw = np.array([0.3, 0.59, 0.11], np.float32)


def load(n):
    return np.asarray(Image.open(os.path.join(D, n)).convert("RGB")).astype(np.float32) / 255.0


def save(n, a, q=92):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(D, n), quality=q, subsampling=0)


day, night, lights = load("vale_day_land.jpg"), load("vale_land.jpg"), load("vale_lights.jpg")
# each arcade: the band it spans (x0, x1), the rows its columns are measured in, the row its arches' stone begins above (top), the row its
# columns stand on (base), the ends of its first and last bays
ARCADES = [dict(x=(690, 1205), rows=(545, 630), top=470, base=652, ends=(702, 1197)),
           dict(x=(2300, 2625), rows=(590, 660), top=540, base=672, ends=(2304, 2621), arch=(583, 551))]
# (arch: where its arches spring from the columns and where their apex stands, given where too few of its arches show their own curve
# clearly: the right arcade's, read at each arch's middle, where the stone ends at 551, and six points from a column, where it ends at 562)
opening = np.zeros((H, W), np.float32)
for A in ARCADES:
    x0, x1 = A["x"]; ya, yb = A["rows"]
    d, n = day[ya:yb, x0:x1], night[ya:yb, x0:x1]
    Yd, Yn = d @ Yw, n @ Yw
    warm = (d[..., 0] - d[..., 2]) / (d.max(2) + 1e-4)
    score = (Yd.mean(0) - Yd.std(0) * 1.5) + (warm > 0.2).mean(0) * 0.2 + (Yn.mean(0) - Yn.std(0)) * 0.8
    pk, _ = find_peaks(score, distance=25, prominence=0.04)
    cols = [A["ends"][0]] + [int(p + x0) for p in pk] + [A["ends"][1]]
    cols = sorted(set(cols))
    half = 4                                  # half a column's shaft (points)
    found = []
    for j in range(len(cols) - 1):
        xl, xr = cols[j] + half, cols[j + 1] - half
        if xr - xl < 12:
            continue
        # the arch's inner curve as each point's column shows it: going down from the arcade's stone, where the smooth warm stone ends
        tops = []
        for x in range(xl, xr):
            col = day[A["top"]:A["base"], x]
            yv = col @ Yw
            wv = (col[:, 0] - col[:, 2]) / (col.max(1) + 1e-4)
            stone = (yv > 0.52) & (wv > 0.18)
            k = 0
            while k < len(stone) - 3 and (stone[k] or stone[k + 1] or stone[k + 2]):
                k += 1
            tops.append(A["top"] + k)
        found.append((xl, xr, np.array(tops, np.float32)))
    # all the arches of an arcade have one shape: their common curve is the middle of what each shows (where a shadow hid an arch's
    # stone, its own curve was found too high; the others outvote it), set at each arch's own height, which follows a straight line
    U = 64
    norm = np.array([np.interp(np.linspace(0, 1, U), np.linspace(0, 1, len(t)), t) for _, _, t in found])
    T = np.median(norm, axis=0)
    off = np.median(norm - T, axis=1)
    fit = np.abs(norm - T - off[:, None]).mean(1)
    good = fit < 3.0
    mids = np.array([(xl + xr) / 2 for xl, xr, _ in found])
    line = np.polyfit(mids[good], off[good], 1) if good.sum() >= 2 else np.array([0.0, 0.0])
    # and drawn as a true pointed arch: two arcs of one circle's size, springing at the columns, meeting at the apex (so no narrow spike
    # of the measured curve runs up into the stone); its springing and its apex read from the common curve
    Ts = ndi.median_filter(T, 9, mode="nearest")
    ys = float(np.median(np.concatenate([Ts[:6], Ts[-6:]])))
    yap = float(Ts[U // 3: 2 * U // 3].min())
    if "arch" in A:
        ys, yap = A["arch"]
        line = np.array([0.0, 0.0])
    for (xl, xr, _), xm in zip(found, mids):
        a_ = (xr - xl) / 2.0
        h_ = max(ys - yap, 2.0)
        R = (h_ * h_ + a_ * a_) / (2 * a_)
        xx = np.arange(xl, xr) + 0.5 - (xl + xr) / 2.0
        # (the arc under the left half is centred on the springing line at the middle plus R - a; the right half the same, turned round)
        u = np.abs(xx)                         # 0 at the apex, a at the columns
        curve = ys - np.sqrt(np.clip(R * R - (u + R - a_) ** 2, 0, None))
        curve = curve + np.polyval(line, xm)
        for i, x in enumerate(range(xl, xr)):
            opening[int(round(curve[i])) + 1:A["base"], x] = 1.0
    print("  arcade at %d to %d: %d arches, %d showed their curve clearly; springing at %.0f, apex at %.0f (%.0f points above)"
          % (x0, x1, len(found), int(good.sum()), ys, yap, ys - yap))
opening = ndi.gaussian_filter(opening, 0.7)   # its edges soft as the picture's own
oy = np.arange(H, dtype=np.float32)[:, None]
# the inside in deep shade: darkest under the vault, a little lighter toward the floor; the stone's own faint grain kept
grain = ndi.gaussian_filter(np.random.default_rng(7).standard_normal((H, W)).astype(np.float32), 0.9) * 0.012
rows = np.where(opening.sum(1) > 0)[0]
t = np.zeros((H, 1), np.float32)
for A in ARCADES:
    t[A["top"]:A["base"], 0] = np.linspace(0, 1, A["base"] - A["top"])
day_in = (np.array([0.125, 0.116, 0.106], np.float32) + t[..., None] * np.array([0.075, 0.068, 0.060], np.float32)) + grain[..., None]
night_in = (np.array([0.020, 0.022, 0.032], np.float32) + t[..., None] * np.array([0.012, 0.012, 0.014], np.float32)) + grain[..., None] * 0.4
o = opening[..., None]
day = day * (1 - o) + day_in * o
night = night * (1 - o) + night_in * o
# no lamp on rock: the lights inside the openings taken away (a little beyond their edges, where the columns' foot lamps stood)
away = np.clip(ndi.maximum_filter(opening, size=5), 0, 1)[..., None]
lights = lights * (1 - away)
save("vale_day_land.jpg", day); save("vale_land.jpg", night); save("vale_lights.jpg", lights)
# the lake's small pictures (the same size as the land, or smaller: the openings scaled to them)
for name, inside in (("vale_still.jpg", night_in), ("vale_day_still.jpg", day_in)):
    s = load(name)
    if s.shape[:2] != (H, W):
        oo = np.asarray(Image.fromarray((opening * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.BILINEAR)).astype(np.float32)[..., None] / 255.0
        ins = np.asarray(Image.fromarray((np.clip(inside, 0, 1) * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.BILINEAR)).astype(np.float32) / 255.0
    else:
        oo, ins = o, inside
    save(name, s * (1 - oo) + ins * oo, 90)
meta["galleries"] = "1 January 2027: the two great arcades' openings galleries in shade, no lamp on rock (arches_vale.py)"
txt = open(mp, encoding="utf-8").read()
json.dump(meta, open(mp, "w", encoding="utf-8"), separators=(",", ":") if "\n" not in txt.strip() else None)
print("arches_vale.py: %d points of the two arcades' openings made galleries in shade, no lamp left on rock" % int((opening > 0.5).sum()))
