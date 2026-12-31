#!/usr/bin/env python3
"""upright_vale.py : the elven valley's middle waterfall falls straight down (Quiet Screen, 31 December 2026).

The owner's words (27 December 2026), of the elven valley's middle fall, the one seen above the bridge and through its arch: "The middle
waterfall reads really akwardly, please fix it. The direction of the waterfall and basically how it looks overall is really off putting a
little bit."

Why it read so: the fall is filmed water (Yosemite Upper Falls high flow, 2023, by G. Edward Johnson, CC BY 4.0; blender/land_falls.py
laid it in, with the film's own cliff behind the bridge). Seen from where that film was taken, the water leaves its lip and spreads away
sideways, so in the valley it ran down on a slant of about 19 degrees, beside the dark wet streak that runs straight down the cliff, and
its flow moved sideways too (0.7 points across for every 1.0 to 1.5 down). Water does not fall like that over a cliff.

What this does, to the valley's pictures as the page carries them (lands/), and to nothing else:
- every one of the fall's 138 frames is set upright: each row of the film is moved across so that the water's middle stands on the wet
  streak (the cliff's darkest line, at 0.13 degrees left of the middle), from its lip straight down; the water keeps its own spray, its
  own widening as it falls and its own movement;
- where the water passed behind the bridge's deck and arches before, the film had holes; they are filled from the water just above and
  just below them (now that the water falls straight, that is the same water); the bridge, the gorge's rocks and the plants at the
  fall's foot then hide it where they stand in front of its new place (the valley's mask tells them apart from the film's cliff: the
  cliff alone is at haze 38 in its green), softly edged, as before;
- the fall's place moves with it (vale.json: cuts[0].r, its left edge) and its flow goes straight down at the speed it had along its
  slant (cuts[0].v);
- the two small pictures of the land with its water at one moment (vale_still.jpg, vale_day_still.jpg, which the lake mirrors) show the
  water in its new place.

    python3 upright_vale.py LANDS_DIR [--preview OUT_DIR]      (LANDS_DIR: thoughts/quiet_v3/lands; it is changed in place)

Run once. A second run would find the water already upright and stop, so the pictures are never moved twice."""
import json
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

LANDS = sys.argv[1]
PREVIEW = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
STREAK_AZ = -0.13          # the cliff's wet streak, measured on vale_land.jpg and vale_day_land.jpg (their darkest column, rows 420 to 640)
COL_X = 86                 # where the water's middle stands in each frame (of 173 points, so the middle): room for its spray on both sides
WALL_HAZE = 38             # the film's cliff in the mask's green; the bridge, the rocks and the trees in front have other values

meta = json.load(open(os.path.join(LANDS, "vale.json"), encoding="utf-8"))
cut = meta["cuts"][0]
if abs(cut["v"][0]) < 1e-6 and abs(cut["v"][2]) < 1e-6:
    sys.exit("upright_vale.py: the middle fall already falls straight down (its flow has no sideways part); nothing done")
W_, H_ = meta["size"]
AZ0, AZ1 = meta["az"]
EL0, EL1 = meta["el"]
PX = W_ / (AZ1 - AZ0)                      # points to a degree across (45.5)
PY = H_ / (EL0 - EL1)                      # points to a degree up and down (45.51)
az0, el0, wdeg, hdeg = cut["r"]
x0, y0, tw, th, per = cut["t"]
n = cut["n"]
bx_old = (az0 - AZ0) * PX                  # where the frame's left edge stands in the land's picture
by = (EL0 - el0) * PY                      # and its top (unchanged)
streak_x = (STREAK_AZ - AZ0) * PX
bx_new = streak_x - COL_X
az0_new = AZ0 + bx_new / PX

atlas_img = Image.open(os.path.join(LANDS, "vale_falls.webp")).convert("L")
A = np.asarray(atlas_img).astype(np.float32)
mask = np.asarray(Image.open(os.path.join(LANDS, "vale_mask.png")).convert("RGB")).astype(np.float32)
day_land = np.asarray(Image.open(os.path.join(LANDS, "vale_day_land.jpg")).convert("RGB")).astype(np.float32)

# what stands in front of the film's cliff: anything of the land that is not the cliff (the bridge, the gorge, the rocks), softly edged
near = ((mask[..., 0] > 128) & (np.abs(mask[..., 1] - WALL_HAZE) > 6)).astype(np.float32)
near = np.clip(ndi.gaussian_filter(near, 0.7) * 1.15, 0.0, 1.0)
# the plants at the foot of the cliff (green, on the cliff's own picture): the water falls behind them
wall = (mask[..., 0] > 128) & (np.abs(mask[..., 1] - WALL_HAZE) <= 6)
plants = ((day_land[..., 1] - np.maximum(day_land[..., 0], day_land[..., 2]) > 10) & wall)


def sample(img, bx, rows, cols):
    """img at the land's points (bx + cols, by + rows), bilinear; 0 outside"""
    yy = by + rows[:, None] + 0.0 * cols[None, :]
    xx = bx + cols[None, :] + 0.0 * rows[:, None]
    return ndi.map_coordinates(img, [yy, xx], order=1, mode="constant", cval=0.0)


rows = np.arange(th, dtype=np.float32)
cols = np.arange(tw, dtype=np.float32)
hole_old = sample(near, bx_old, rows, cols)
front_new = sample(near, bx_new, rows, cols)

frames = []
for k in range(n):
    cx = x0 + (k % per) * tw
    cy = y0 + (k // per) * th
    frames.append(A[cy:cy + th, cx:cx + tw].copy())
frames = np.stack(frames)

# the water's middle, row by row, over the whole loop (where the film is not cut by what stands in front)
mean = frames.mean(axis=0)
wgt = mean * (1.0 - hole_old)
cent = (wgt * cols[None, :]).sum(axis=1) / np.maximum(wgt.sum(axis=1), 1e-3)
have = wgt.sum(axis=1) > 50.0
cent = np.interp(rows, rows[have], cent[have])
cent = ndi.gaussian_filter1d(cent, 9.0, mode="nearest")
lean = np.degrees(np.arctan2(cent[-20] - cent[10], (th - 30)))
shift = COL_X - cent                                  # how far each row moves across
print("upright_vale.py: the water leaned %.1f degrees; each row moves across by %.0f (top) to %.0f (foot) points" % (lean, shift[5], shift[-5]))


def move_rows(img, sh):
    out = np.zeros_like(img)
    for y in range(img.shape[0]):
        out[y] = ndi.shift(img[y], sh[y], order=1, mode="constant", cval=0.0)
    return out


hole = np.clip(move_rows(hole_old, shift), 0.0, 1.0)

# the foot: for each column, the first plant below the bridge in its new place; the water fades out over 10 points above it
foot = np.full(tw, th, dtype=np.float32)
for c in range(tw):
    bxc = int(round(bx_new + c))
    if 0 <= bxc < W_:
        col = plants[int(by) + 200:int(by) + th, bxc]
        ys = np.nonzero(col)[0]
        if len(ys):
            foot[c] = 200 + ys[0]
foot = ndi.gaussian_filter1d(ndi.minimum_filter1d(foot, 7), 4.0, mode="nearest")
fade = np.clip((foot[None, :] - rows[:, None]) / 14.0, 0.0, 1.0)
# and the spray thins out into the air over its last 22 rows, so that it never ends on a line
fade *= np.clip((th - 1 - rows[:, None]) / 22.0, 0.0, 1.0) ** 0.8
# where the film itself ended (its frame's old sides, now on a slant), the water thins out over 14 points rather than stopping
side = np.minimum(cols[None, :] - shift[:, None], (tw - 1) + shift[:, None] - cols[None, :])
fade *= np.clip(side / 14.0, 0.0, 1.0)
# and over 10 points at this frame's own sides
fade *= np.clip(np.minimum(cols, tw - 1 - cols)[None, :] / 10.0, 0.0, 1.0)

out_frames = []
for k in range(n):
    f = move_rows(frames[k], shift)
    # fill the old holes (where the bridge cut the slanted water) from the water straight above and below
    bad = hole > 0.3
    if bad.any():
        good = ~bad
        for c in range(tw):
            g = np.nonzero(good[:, c])[0]
            b = np.nonzero(bad[:, c])[0]
            if len(g) >= 2 and len(b):
                f[b, c] = np.interp(b, g, f[g, c])
    f = f * (1.0 - front_new) * fade
    out_frames.append(np.clip(f, 0, 255))
out_frames = np.stack(out_frames)

# the frames back into the film's sheet, the other two falls untouched
B = A.copy()
for k in range(n):
    cx = x0 + (k % per) * tw
    cy = y0 + (k // per) * th
    B[cy:cy + th, cx:cx + tw] = out_frames[k]
sheet = Image.fromarray(np.clip(B + 0.5, 0, 255).astype(np.uint8)).convert("RGB")
old_size = os.path.getsize(os.path.join(LANDS, "vale_falls.webp"))
for q in (80, 76, 72, 68):
    sheet.save(os.path.join(LANDS, "vale_falls.webp"), "WEBP", quality=q, method=6)
    if os.path.getsize(os.path.join(LANDS, "vale_falls.webp")) <= old_size * 1.06:
        break
print("upright_vale.py: vale_falls.webp %d bytes (it was %d), quality %d" % (os.path.getsize(os.path.join(LANDS, "vale_falls.webp")), old_size, q))

# its place and its flow
speed_top = float(np.hypot(cut["v"][0], cut["v"][1]))
speed_foot = float(np.hypot(cut["v"][2], cut["v"][3]))
cut["r"] = [round(az0_new, 4), el0, wdeg, hdeg]
cut["v"] = [0.0, round(speed_top, 3), 0.0, round(speed_foot, 3)]
txt = open(os.path.join(LANDS, "vale.json"), encoding="utf-8").read()
json.dump(meta, open(os.path.join(LANDS, "vale.json"), "w", encoding="utf-8"), separators=(",", ":") if "\n" not in txt.strip() else None)
print("upright_vale.py: vale.json cuts[0].r %s, v %s" % (cut["r"], cut["v"]))


# the small pictures of the land with its water at one moment: the water out of its old place, into its new one
def tint(look):
    u, w = cut[look]
    return np.array(u, np.float32), (sum(w) / sum(u))


def lay(land, water, look):
    """the screen's own way (quiet_screen.html, falls()): ld = sqrt(mix(ld^2, c^2, w)), w the film's water squared"""
    u, ratio = tint(look)
    q = rows / (th - 1)
    c = u[None, None, :] * (1.0 + (ratio - 1.0) * q[:, None, None])
    wv = (water / 255.0) ** 2
    lo = c * np.array([0.80, 0.87, 0.96], np.float32)
    hi = (c * 0.55 + 0.45 * (c * np.array([0.30, 0.50, 0.20], np.float32)).sum(axis=2, keepdims=True)) * 1.16
    s = np.clip((wv - 0.30) / 0.70, 0.0, 1.0)
    s = s * s * (3 - 2 * s)
    cc = np.clip(lo + (hi - lo) * s[..., None], 0.0, 1.0)
    ld = land / 255.0
    return np.sqrt(ld * ld * (1 - wv[..., None]) + cc * cc * wv[..., None]) * 255.0


for name, look, land_file in (("vale_still.jpg", "night", "vale_land.jpg"), ("vale_day_still.jpg", "day", "vale_day_land.jpg")):
    p = os.path.join(LANDS, name)
    small = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
    sw, sh_ = small.shape[1], small.shape[0]
    land = np.asarray(Image.open(os.path.join(LANDS, land_file)).convert("RGB")).astype(np.float32)
    big = np.asarray(Image.fromarray(small.astype(np.uint8)).resize((W_, H_), Image.BICUBIC)).astype(np.float32)
    x_lo, x_hi = int(min(bx_old, bx_new)) - 4, int(max(bx_old, bx_new) + tw) + 4
    y_lo, y_hi = int(by) - 4, int(by + th) + 4
    region = land[y_lo:y_hi, x_lo:x_hi].copy()
    ox, oy = int(round(bx_new)) - x_lo, int(round(by)) - y_lo
    water = out_frames[0]
    hh, ww = min(th, region.shape[0] - oy), min(tw, region.shape[1] - ox)
    region[oy:oy + hh, ox:ox + ww] = lay(region[oy:oy + hh, ox:ox + ww], water[:hh, :ww], look)
    big[y_lo:y_hi, x_lo:x_hi] = region
    fixed = Image.fromarray(np.clip(big, 0, 255).astype(np.uint8)).resize((sw, sh_), Image.LANCZOS)
    keep = np.asarray(fixed).astype(np.float32)
    # only the part round the fall changes in the small picture; the rest stays as it was, point for point
    sx0, sx1 = int(x_lo * sw / W_) - 1, int(x_hi * sw / W_) + 2
    sy0, sy1 = int(y_lo * sh_ / H_) - 1, int(y_hi * sh_ / H_) + 2
    res = small.copy()
    res[sy0:sy1, sx0:sx1] = keep[sy0:sy1, sx0:sx1]
    Image.fromarray(np.clip(res + 0.5, 0, 255).astype(np.uint8)).save(p, quality=90, subsampling=0)
    print("upright_vale.py: %s, its part %d..%d by %d..%d laid again" % (name, sx0, sx1, sy0, sy1))
    if PREVIEW:
        os.makedirs(PREVIEW, exist_ok=True)
        Image.fromarray(np.clip(big[180:744, 1560:2160], 0, 255).astype(np.uint8)).save(os.path.join(PREVIEW, "after_%s.png" % look))
