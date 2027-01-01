"""spec.py LANDS_DIR OUT.json : the two great arcades measured (their columns, their arches' springing and apex, the row they stand on),
by arches_vale.py's own finder, so a real gallery can be built behind exactly these columns."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.signal import find_peaks
D, OUT = sys.argv[1], sys.argv[2]
meta = json.load(open(os.path.join(D, 'vale.json'))); W, H = meta['size']
Yw = np.array([0.3, 0.59, 0.11], np.float32)
load = lambda n: np.asarray(Image.open(os.path.join(D, n)).convert('RGB')).astype(np.float32) / 255.0
day, night = load('vale_day_land.jpg'), load('vale_land.jpg')
ARCADES = [dict(x=(690, 1205), rows=(545, 630), top=470, base=652, ends=(702, 1197)),
           dict(x=(2300, 2625), rows=(590, 660), top=540, base=672, ends=(2304, 2621), arch=(583, 551))]
az0, pxd = meta['az'][0], W / (meta['az'][1] - meta['az'][0])
out = []
for A in ARCADES:
    x0, x1 = A['x']; ya, yb = A['rows']
    d, n = day[ya:yb, x0:x1], night[ya:yb, x0:x1]
    Yd, Yn = d @ Yw, n @ Yw
    warm = (d[..., 0] - d[..., 2]) / (d.max(2) + 1e-4)
    score = (Yd.mean(0) - Yd.std(0) * 1.5) + (warm > 0.2).mean(0) * 0.2 + (Yn.mean(0) - Yn.std(0)) * 0.8
    pk, _ = find_peaks(score, distance=25, prominence=0.04)
    cols = sorted(set([A['ends'][0]] + [int(p + x0) for p in pk] + [A['ends'][1]]))
    half = 4
    found = []
    for j in range(len(cols) - 1):
        xl, xr = cols[j] + half, cols[j + 1] - half
        if xr - xl < 12:
            continue
        tops = []
        for x in range(xl, xr):
            col = day[A['top']:A['base'], x]; yv = col @ Yw; wv = (col[:, 0] - col[:, 2]) / (col.max(1) + 1e-4)
            stone = (yv > 0.52) & (wv > 0.18); k = 0
            while k < len(stone) - 3 and (stone[k] or stone[k + 1] or stone[k + 2]):
                k += 1
            tops.append(A['top'] + k)
        found.append((xl, xr, np.array(tops, np.float32)))
    U = 64
    norm = np.array([np.interp(np.linspace(0, 1, U), np.linspace(0, 1, len(t)), t) for _, _, t in found])
    T = np.median(norm, axis=0); off = np.median(norm - T, axis=1); good = np.abs(norm - T - off[:, None]).mean(1) < 3.0
    mids = np.array([(xl + xr) / 2 for xl, xr, _ in found])
    line = np.polyfit(mids[good], off[good], 1) if good.sum() >= 2 else np.array([0.0, 0.0])
    Ts = ndi.median_filter(T, 9, mode='nearest')
    ys = float(np.median(np.concatenate([Ts[:6], Ts[-6:]]))); yap = float(Ts[U // 3: 2 * U // 3].min())
    if 'arch' in A:
        ys, yap = A['arch']; line = np.array([0.0, 0.0])
    bays = [[int(xl), int(xr), float(np.polyval(line, xm))] for (xl, xr, _), xm in zip(found, mids)]
    azc = az0 + (x0 + x1) / 2 / pxd
    out.append(dict(x=A['x'], top=A['top'], base=A['base'], cols=cols, half=half, ys=ys, yap=yap, bays=bays, az_c=azc))
    print('arcade %s: %d columns at %s; %d bays; springing %.1f apex %.1f base %d; facing az %.1f' % (A['x'], len(cols), cols, len(bays), ys, yap, A['base'], azc))
json.dump(dict(size=[W, H], el=meta['el'], az=meta['az'], arcades=out), open(OUT, 'w'), indent=1)
