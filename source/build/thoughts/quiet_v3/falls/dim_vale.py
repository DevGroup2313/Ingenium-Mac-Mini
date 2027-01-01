#!/usr/bin/env python3
"""dim_vale.py LANDS_DIR : the elven valley's houses and their lights made old and quiet (Quiet Screen, 1 January 2027).

The owner's words (1 January 2027): "The houses and their lights are way too bright on the elven valley, please fix it, it looks really
modern and fake." In the Night picture the houses' walls stood nearly white, as if floodlit, and the lights laid over them burnt white
and yellow, the arcades lit as by electric light. So, and nothing else:
- by Night, the pale walls (bright and with little colour) are brought down to moonlit stone by a soft knee, the rock and the roofs, which
  are darker, untouched;
- the lights are dimmer and warmer, lamp and candle light, amber rather than white, their broad spill on the walls softened most;
- by Day, the stark white walls are turned a little toward old ivory stone, softly;
- the small pictures the lake mirrors follow the same (vale_still.jpg by Night, vale_day_still.jpg by Day); the glow the lake mirrors too.
Run once on the valley's lands (it stops if run twice)."""
import json, os, sys
import numpy as np
from PIL import Image

D = sys.argv[1]
meta_p = os.path.join(D, "vale.json"); meta = json.load(open(meta_p, encoding="utf-8"))
if meta.get("dimmed"):
    sys.exit("dim_vale.py: the valley is already dimmed; nothing done")
E = lambda k, d: float(os.environ.get(k, d))


def load(n):
    return np.asarray(Image.open(os.path.join(D, n)).convert("RGB")).astype(np.float32) / 255.0


def save(n, a, q=92):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(D, n), quality=q, subsampling=0)


def knee(a, k, slope, satmax, tint):
    """bright, little-coloured points (pale walls) brought down above the knee k, by the slope; colourful or dark points kept"""
    y = a @ np.array([0.3, 0.59, 0.11], np.float32)
    mx, mn = a.max(2), a.min(2); sat = (mx - mn) / (mx + 1e-4)
    y2 = np.where(y > k, k + (y - k) * slope, y)
    w = np.clip((satmax - sat) / (satmax * 0.5), 0, 1) * np.clip((y - k) / 0.08, 0, 1)
    f = (1 - w) + w * (y2 / np.maximum(y, 1e-4))
    out = a * f[..., None]
    t = np.array(tint, np.float32)
    return out * (1 - w[..., None]) + out * t * w[..., None]


# by Night: the walls to moonlit stone
n = load("vale_land.jpg")
n2 = knee(n, E("NK", "0.20"), E("NSLOPE", "0.38"), 0.30, (0.96, 0.97, 1.02))
save("vale_land.jpg", n2)
# the lights: dimmer, warmer, their broad spill softened most (a power pushes the dim spill down more than the window cores)
li = load("vale_lights.jpg")
warm = np.array([1.0, 0.74, 0.44], np.float32)
l2 = np.power(np.clip(li, 0, 1), E("LPOW", "1.35")) * E("LK", "0.55")
lum = l2 @ np.array([0.3, 0.59, 0.11], np.float32)
l2 = lum[..., None] * warm / float(warm @ np.array([0.3, 0.59, 0.11]))
save("vale_lights.jpg", l2)
# the glow the lake mirrors: the same
g = load("vale_glow.jpg")
g2 = np.power(np.clip(g, 0, 1), E("LPOW", "1.35")) * E("LK", "0.55")
gl = g2 @ np.array([0.3, 0.59, 0.11], np.float32)
g2 = gl[..., None] * warm / float(warm @ np.array([0.3, 0.59, 0.11]))
save("vale_glow.jpg", g2)
# by Day: the stark white toward old ivory stone
d = load("vale_day_land.jpg")
d2 = knee(d, E("DK", "0.70"), E("DSLOPE", "0.55"), 0.22, (1.0, 0.965, 0.90))
save("vale_day_land.jpg", d2)
# the lake's small pictures
sn = load("vale_still.jpg"); save("vale_still.jpg", knee(sn, E("NK", "0.20"), E("NSLOPE", "0.38"), 0.30, (0.96, 0.97, 1.02)), 90)
sd = load("vale_day_still.jpg"); save("vale_day_still.jpg", knee(sd, E("DK", "0.70"), E("DSLOPE", "0.55"), 0.22, (1.0, 0.965, 0.90)), 90)
meta["dimmed"] = "1 January 2027: the houses and their lights made old and quiet (dim_vale.py)"
txt = open(meta_p, encoding="utf-8").read()
json.dump(meta, open(meta_p, "w", encoding="utf-8"), separators=(",", ":") if "\n" not in txt.strip() else None)
print("dim_vale.py: the valley's walls and lights made old and quiet, by Night and by Day, and the lake's pictures with them")
