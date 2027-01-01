#!/usr/bin/env python3
"""quiet_vale.py LANDS_DIR : the elven valley's houses and their lights quieter still (Quiet Screen, 1 January 2027).

The owner's words (1 January 2027): "The houses and their lights are way too bright on the elven valley, please fix it, it looks really
modern and fake" (dim_vale.py, live preview 17), and then, to "Are the valley's houses and lights quiet enough now?": "Make them quieter".
In preview 17 three things still read as modern: the walls stood pale, every arch and window was lit alike, and at the foot of every column
of the arcades a lamp threw its light up the column like a floodlight. So, in place of dim_vale.py, run once on the valley as approved
(before dim_vale.py), and nothing else:
- by Night, the pale walls (bright and with little colour) are brought down to stone in moonlight, lower than before; the rock and the
  roofs, which are darker, are untouched;
- the lights are parted into their lamps (small and sharp: windows, lanterns, the arches' lamps) and their spill (broad and soft: the light
  they throw on the walls and up the columns); the spill is almost all taken away, the lamps kept but dimmer and warmer, amber as candles;
- about half of the lamps are out, chosen by their place (the same every run), so the houses are lived in here and there, not lit alike;
- the glow the lake mirrors follows, fainter;
- by Day, the white walls are turned further toward old stone, softly;
- the small pictures the lake mirrors follow the same (vale_still.jpg by Night, vale_day_still.jpg by Day).
It stops if the valley was already dimmed (dim_vale.py or this)."""
import hashlib, json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

D = sys.argv[1]
meta_p = os.path.join(D, "vale.json"); meta = json.load(open(meta_p, encoding="utf-8"))
if meta.get("dimmed"):
    sys.exit("quiet_vale.py: the valley is already dimmed; nothing done (run it on the valley as approved)")
E = lambda k, d: float(os.environ.get(k, d))
Y = np.array([0.3, 0.59, 0.11], np.float32)


def load(n):
    return np.asarray(Image.open(os.path.join(D, n)).convert("RGB")).astype(np.float32) / 255.0


def save(n, a, q=92):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(D, n), quality=q, subsampling=0)


def knee(a, k, slope, satmax, tint, k2=1.0, slope2=None):
    """bright, little-coloured points (pale walls) brought down above the knee k, by the slope, and above a second knee k2 (where only
    the walls reach: the rock stays below it) by a lower slope; colourful or dark points kept"""
    y = a @ Y
    mx, mn = a.max(2), a.min(2); sat = (mx - mn) / (mx + 1e-4)
    s2 = slope if slope2 is None else slope2
    y2 = np.where(y > k, k + (np.minimum(y, k2) - k) * slope + np.maximum(y - k2, 0) * s2, y)
    w = np.clip((satmax - sat) / (satmax * 0.5), 0, 1) * np.clip((y - k) / 0.08, 0, 1)
    f = (1 - w) + w * (y2 / np.maximum(y, 1e-4))
    out = a * f[..., None]
    t = np.array(tint, np.float32)
    return out * (1 - w[..., None]) + out * t * w[..., None]


WARM = np.array([1.0, 0.72, 0.42], np.float32)
WARM = WARM / float(WARM @ Y)
# by Night the knee of preview 17 (0.20, 0.38) for the rock's brighter faces, and above 0.30, where only the walls reach, a lower slope;
# by Day the knee of preview 17 (0.70) with a lower slope: the rock in the sun stays as it was
NIGHT = dict(k=E("NK", "0.20"), slope=E("NSLOPE", "0.38"), k2=E("NK2", "0.30"), slope2=E("NSLOPE2", "0.18"), satmax=0.30, tint=(0.95, 0.97, 1.03))
DAY = dict(k=E("DK", "0.70"), slope=E("DSLOPE", "0.40"), satmax=0.22, tint=(0.985, 0.955, 0.895))

# by Night: the walls to stone in moonlight; and the walls alone, found where the Day picture shows bright, pale stone (the rock by Day
# is darker and browner), a step lower again, so the rock keeps its look
day0 = load("vale_day_land.jpg")
dy = day0 @ Y
dsat = (day0.max(2) - day0.min(2)) / (day0.max(2) + 1e-4)
wall = ndi.gaussian_filter(np.clip((dy - E("WALL_Y", "0.62")) / 0.10, 0, 1) * np.clip((0.40 - dsat) / 0.12, 0, 1), 1.2)
save("vale_land.jpg", knee(load("vale_land.jpg"), **NIGHT) * (1 - E("WALL_K", "0.28") * wall)[..., None])
# the lights: lamps and spill parted (the spill is what a soft blur keeps); the spill almost all taken away
li = load("vale_lights.jpg") @ Y
soft = ndi.gaussian_filter(li, E("SPILL_R", "6"))
lamp = np.clip(li - soft, 0, 1)
spill = li - lamp
# about half of the lamps out, each chosen by its place
lab, n = ndi.label(lamp > E("LAMP_T", "0.05"), structure=np.ones((3, 3)))
keep = np.ones(n + 1, np.float32)
cy = ndi.center_of_mass(np.ones_like(lamp), lab, range(1, n + 1)) if n else []
out_share = E("OUT", "0.5")
for i, (yy, xx) in enumerate(cy, start=1):
    h = int(hashlib.sha1(("%d,%d" % (round(yy / 4), round(xx / 4))).encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
    if h < out_share:
        keep[i] = E("OFF", "0.06")
# each point of a lamp takes its lamp's choice; a point just outside one, the choice of the lamp beside it; every other point stays lit
near = ndi.maximum_filter(np.where(lab > 0, keep[lab], 0), size=5)
lit = np.where(lab > 0, keep[lab], np.where(near > 0, near, 1.0)).astype(np.float32)
l2 = np.power(lamp, E("LPOW", "1.15")) * E("LK", "0.62") * lit + spill * E("SK", "0.10") * ndi.gaussian_filter(lit, 8)
save("vale_lights.jpg", l2[..., None] * WARM)
# the glow the lake mirrors: fainter, warm
g = load("vale_glow.jpg") @ Y
g2 = np.power(np.clip(g, 0, 1), 1.35) * E("GK", "0.33")
save("vale_glow.jpg", g2[..., None] * WARM)
# by Day: the white walls further toward old stone
save("vale_day_land.jpg", knee(load("vale_day_land.jpg"), **DAY))
# the lake's small pictures
save("vale_still.jpg", knee(load("vale_still.jpg"), **NIGHT), 90)
save("vale_day_still.jpg", knee(load("vale_day_still.jpg"), **DAY), 90)
meta["dimmed"] = "1 January 2027: the houses and their lights quieter still (quiet_vale.py): about half the lamps out, their spill taken away"
txt = open(meta_p, encoding="utf-8").read()
json.dump(meta, open(meta_p, "w", encoding="utf-8"), separators=(",", ":") if "\n" not in txt.strip() else None)
print("quiet_vale.py: %d lamps, about half out; the spill taken away; the walls lower by Night and softer by Day" % n)
