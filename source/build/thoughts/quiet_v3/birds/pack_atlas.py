"""The rendered bird cells packed for the Quiet Screen (4.4).
Each cell is cut to the bird (plus a pixel) and the cells are laid in rows. Two pictures are written, both grey, so that no pixel
of either can be read as a colour, let alone purple (Phaistos's guard, of which quiet_v3/no_purple.py is Ingenium's own copy, checks every picture):
  <kind>_c.webp   the bird's own lightness (its colours as grey) and how much of each pixel it covers
  <kind>_n.webp   four grey planes, one under another, at half the size: which way each pixel faces (across, then up, as seen),
                  how much of the sky reaches it, and how much of the bill's colour it has (the one colour of a white bird:
                  kept in <kind>.json as "bill", so the screen puts it back)
and <kind>.json (the cells and the measures).
usage: pack_atlas.py <atlas_dir> <out_dir> <kind> [quality_c quality_n] [scale: 0.625 or 1] [data_scale: 0.5]"""
import sys, os, io, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))   # quiet_v3/no_purple.py, Ingenium's own copy
import no_purple
d, out, kind = sys.argv[1:4]
qc, qn = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (80, 76)
scale = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
ds = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
os.makedirs(out, exist_ok=True)
M = json.load(open(d + "/meta.json")); A = np.load(d + "/alb.npy").astype(np.float32); N = np.load(d + "/nrm.npy").astype(np.float32)
CW, CH, NF = M["cw"], M["ch"], M["frames"]; NV = len(M["az"]) * len(M["el"])
def rs(a, w, h):
    return np.stack([np.asarray(Image.fromarray(np.ascontiguousarray(a[..., i], dtype=np.float32), "F").resize((w, h), Image.LANCZOS)) for i in range(a.shape[-1])], -1)
if scale != 1.0:
    cw, ch = CW * scale, CH * scale
    if abs(cw - round(cw)) > 1e-6 or abs(ch - round(ch)) > 1e-6: raise SystemExit("scale must make whole cells")
    cw, ch = int(round(cw)), int(round(ch))
    pre = np.concatenate([A[..., :3] * A[..., 3:4], A[..., 3:4]], -1)            # colour weighted by coverage, so edges do not darken
    pre = rs(pre, NF * cw, NV * ch); a2 = np.clip(pre[..., 3:4], 0, 1)
    A = np.concatenate([np.where(a2 > 1e-4, pre[..., :3] / np.maximum(a2, 1e-4), 0), a2], -1)
    N = rs(N * np.concatenate([np.ones(2), [1]])[None, None], NF * cw, NV * ch)
    CW, CH = cw, ch
a = A[..., 3]; on = a > 0.9
irr_ref = float(np.percentile(N[..., 2][on], 95)); print("sky reaching, 95th percentile", round(irr_ref, 3))
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= 0.0031308, 12.92 * x, 1.055 * np.power(x, 1 / 2.4) - 0.055)
# the bill's colour, and how much of it each pixel has (a white bird's one colour: hue between orange and yellow, clearly tinted)
rgb = A[..., :3]; mx, mn = rgb.max(-1), rgb.min(-1); sat = np.where(mx > 1e-4, (mx - mn) / np.maximum(mx, 1e-4), 0)
r_, g_, b_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]; c_ = mx - mn; sf = np.where(c_ > 1e-9, c_, 1)
hue = np.where(mx == r_, ((g_ - b_) / sf) % 6, np.where(mx == g_, (b_ - r_) / sf + 2, (r_ - g_) / sf + 4)) * 60
yel = np.clip((sat - 0.18) / 0.35, 0, 1) * ((hue > 15) & (hue < 75)) * (a > 0.02)
pick = (yel > 0.8) & (a > 0.9)
bill = (np.median(rgb[pick], 0) if pick.sum() > 20 else np.array([0.8, 0.55, 0.1])); bl = float(bill @ np.array([0.2126, 0.7152, 0.0722]))
bill_tint = bill / max(bl, 1e-4)                                                 # the colour at the lightness of grey 1
lum = rgb @ np.array([0.2126, 0.7152, 0.0722])
print("bill (linear)", bill.round(3), "pixels with some of it", int((yel > 0.1).sum()))
cells = []
for vi in range(NV):
    for fi in range(NF):
        r0, c0 = vi * CH, fi * CW; al = a[r0:r0 + CH, c0:c0 + CW]
        ys, xs = np.nonzero(al > 0.5 / 255)
        if len(ys) == 0: cells.append(None); continue
        y0, y1, x0, x1 = max(0, ys.min() - 1), min(CH, ys.max() + 2), max(0, xs.min() - 1), min(CW, xs.max() + 2)
        cells.append((vi, fi, r0 + y0, c0 + x0, y1 - y0, x1 - x0, x0 - CW / 2, y0 - CH / 2))
WMAX, GAP = 1024, 2
order = sorted([c for c in cells if c], key=lambda c: -c[4])
x = y = rowh = 0; place = {}
for c in order:
    h, w = c[4], c[5]
    if x + w > WMAX: x = 0; y += rowh + GAP; rowh = 0
    place[(c[0], c[1])] = (x, y); x += w + GAP; rowh = max(rowh, h)
PW, PH = WMAX, y + rowh
PH += PH % 2
G = np.zeros((PH, PW)); AL = np.zeros((PH, PW)); NX = np.full((PH, PW), 0.5); NY = np.full((PH, PW), 0.5); IR = np.zeros((PH, PW)); YE = np.zeros((PH, PW))
meta_cells = []
for c in cells:
    if not c: meta_cells.append(None); continue
    vi, fi, sy, sx, h, w, ox, oy = c; px, py = place[(vi, fi)]
    sl = (slice(sy, sy + h), slice(sx, sx + w)); dl = (slice(py, py + h), slice(px, px + w))
    m = a[sl] > 0.5 / 255
    G[dl] = srgb(lum[sl]); AL[dl] = np.clip(a[sl], 0, 1)
    NX[dl] = np.where(m, N[sl][..., 0] * 0.5 + 0.5, 0.5); NY[dl] = np.where(m, N[sl][..., 1] * 0.5 + 0.5, 0.5)
    IR[dl] = np.where(m, np.clip(N[sl][..., 2] / irr_ref, 0, 1), 0); YE[dl] = yel[sl]
    meta_cells.append([int(px), int(py), int(w), int(h), round(float(ox), 2), round(float(oy), 2)])
# the planes grown a few pixels past the bird's edge (so squeezing the picture does not bleed the empty grey into the bird's rim)
cov = AL > 0.5 / 255; P = np.stack([NX, NY, IR, YE, G], -1)
for it in range(4):
    acc = np.zeros_like(P); cnt = np.zeros((PH, PW))
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        sh = np.roll(np.roll(cov, dy, 0), dx, 1); vals = np.roll(np.roll(P, dy, 0), dx, 1)
        add = sh & ~cov; acc[add] += vals[add]; cnt[add] += 1
    gq = cnt > 0; P[gq] = acc[gq] / cnt[gq][:, None]; cov = cov | gq
NX, NY, IR, YE, G = [P[..., i] for i in range(5)]
def enc(arr, mode, q, path, **kw):
    im = Image.fromarray(np.round(np.clip(arr, 0, 1) * 255).astype(np.uint8), mode); buf = io.BytesIO()
    im.save(buf, "WEBP", quality=q, method=6, **kw); raw = buf.getvalue(); open(path, "wb").write(raw)
    hits, seen = no_purple.purple_pixels(raw); return raw, hits
C4 = np.stack([G, G, G, AL], -1)
rc, hc = enc(C4, "RGBA", qc, os.path.join(out, kind + "_c.webp"), alpha_quality=int(os.environ.get("ALPHA_Q", "60")), exact=False)
dw, dh = int(round(PW * ds)), int(round(PH * ds))
planes = [np.asarray(Image.fromarray(p.astype(np.float32), "F").resize((dw, dh), Image.BOX)) for p in (NX, NY, IR, YE)]
D = np.concatenate(planes, 0)
rn, hn = enc(np.repeat(D[..., None], 3, -1), "RGB", qn, os.path.join(out, kind + "_n.webp"))
meta = {"kind": kind, "cw": CW, "ch": CH, "units": M["units"], "half_span": M["half_span"], "az": M["az"], "el": M["el"], "nb": M["nb"],
        "frames": NF, "w": int(PW), "h": int(PH), "dw": dw, "dh": dh, "ds": ds, "bill": [round(float(v), 4) for v in bill_tint], "cells": meta_cells}
json.dump(meta, open(os.path.join(out, kind + ".json"), "w"), separators=(",", ":"))
print("packed %dx%d (cells %dx%d); lightness and cover %d KB, purple %d; facing, sky, bill %dx%d x4 %d KB, purple %d; together %d KB" %
      (PW, PH, CW, CH, len(rc) // 1024, hc, dw, dh, len(rn) // 1024, hn, (len(rc) + len(rn)) // 1024))
