#!/usr/bin/env python3
"""side_falls.py LANDS_DIR CUT.npz : the elven valley's four side falls made of the same water as the middle pair (Quiet Screen, 1 January 2027).

The owner's words (1 January 2027): "Only the middle waterfalls look proper, the other ones look bare, plain and scarce but also really
fake." The middle pair is the Yosemite Upper Falls film (G. Edward Johnson, CC BY 4.0): a real fall that leaves its lip narrow and widens
as it falls, into spray. The four side falls were two narrower films (Bridalveil Fall, and Deer Creek Falls of the U.S. National Park
Service), falling straight down: thin, even threads. Now each side fall is the Yosemite film too, cut afresh from its rock by
land_falls.py's own cut (Wikimedia Commons' 720p copy of the film, the positions recorded for the original scaled by a third; CUT.npz),
kept at the side falls' size, so no row of it was ever blended; and, as the middle pair, each:
- leaves the cliff's own edge at its lip, narrow, and widens as it falls;
- leans the same way as the middle pair (the film turned round), as one wind would lean them all;
- fades into mist at its foot (its last two fifths), before the film's own floor;
- keeps the light of its own place (the colours its fall had);
- stands where a stream would leave the woods at the rock's edge; is hidden where trees stand in front of it (the mask's blue); and the
  rock under it is wet, a little darker by Day and by Night.
The sheet keeps the middle pair's film as it was (its first 2058 rows) and holds the new film below it, in place of the two old ones;
vale.json's cuts 2 to 5 are written again. Run once: it stops if the side falls are already this film.
    python3 side_falls.py thoughts/quiet_v3/lands CUT.npz"""
import json, os, sys
import numpy as np
from PIL import Image

D, CUT = sys.argv[1], sys.argv[2]
mp = os.path.join(D, "vale.json")
meta = json.load(open(mp, encoding="utf-8"))
cuts = meta["cuts"]
if len(cuts) != 6 or cuts[0]["t"][:4] != [0, 0, 173, 343]:
    sys.exit("side_falls.py: not the valley of six falls, its middle pair first")
Y0 = 2058                                    # the middle pair's film ends here in the sheet
if any(c["t"][1] == Y0 and c["t"][2] == 187 for c in cuts[2:]):
    sys.exit("side_falls.py: the side falls are already the Yosemite film; nothing done")
z = np.load(CUT)
b = z["b"]                                   # the water of each loop frame (the square root of its share), 8 bits
T, th, tw = b.shape
per = 4096 // tw
rows = -(-T // per)
sheet = Image.open(os.path.join(D, "vale_falls.webp")).convert("L")
SW, SH = sheet.size
if Y0 + rows * th > SH:
    sys.exit("side_falls.py: the new film does not fit in the sheet")
sh = np.asarray(sheet).copy()
sh[Y0:, :] = 0
# the spray a little fuller: its faint veils raised (the square root the sheet keeps, to the power 0.85), so that, drawn smaller than the
# middle pair, the fall keeps its mist and does not thin to a thread
bs = (np.power(b.astype(np.float32) / 255.0, 0.85) * 255 + 0.5).astype(np.uint8)
for k in range(T):
    x, y = (k % per) * tw, Y0 + (k // per) * th
    sh[y:y + th, x:x + tw] = bs[k]
LIP = (tw - 170, 13)                         # the lip in the film turned round (points of the film)
V = [-0.38, 0.61, -0.40, 0.96]               # its water's movement from one frame to the next, at its lip and at its foot (points of the film)
W, H = meta["size"]
px = W / (meta["az"][1] - meta["az"][0]); py = H / (meta["el"][0] - meta["el"][1])
# each side fall: which cut, its lip in the picture's points, its size (points of the picture a point of the film), its speed. Each lip
# stands on the rock's own edge where the woods above it come down to the rock (her words of the first try: "The water seems like its
# random coming out of nowhere"): the seam between the dark and the pale rock of the left cliff; the wooded dip at the head of the dark
# wall; the deep notch at the right cliff's left end, where the old wet streak runs down; the wooded dip further right
# (cw: its width a little more than its height, so it is a broad veil of water, not a thread)
PLACES = [(5, 300, 52, 0.95, 1.22, 22), (3, 518, 62, 0.95, 1.12, 22), (2, 3010, 112, 1.15, 1.40, 21), (4, 3390, 92, 0.95, 1.20, 22)]
mk = np.asarray(Image.open(os.path.join(D, "vale_mask.png")).convert("RGB")).copy()
day = np.asarray(Image.open(os.path.join(D, "vale_day_land.jpg")).convert("RGB")).astype(np.float32) / 255.0
night = np.asarray(Image.open(os.path.join(D, "vale_land.jpg")).convert("RGB")).astype(np.float32) / 255.0
mean = (b.astype(np.float32) / 255.0) ** 2
mean = mean.mean(0)[:, ::-1]                 # the film's water on average, turned round as it is drawn
from scipy import ndimage as ndi
for i, lx, ly, c, cw, fps in PLACES:
    old = cuts[i]
    x0, y0 = lx - LIP[0] * cw, ly - LIP[1] * c
    az, el = meta["az"][0] + x0 / px, meta["el"][0] - y0 / py
    cuts[i] = {"r": [round(az, 4), round(el, 4), round(tw * cw / px, 4), round(th * c / py, 4)], "t": [0, Y0, tw, th, per], "n": int(T),
               "fps": fps, "v": V, "day": old["day"], "night": old["night"], "fade": 0.4, "m": 1}
    # where the fall's window lies in the picture
    X0, Y0w, X1, Y1 = int(round(x0)), int(round(y0)), int(round(x0 + tw * cw)), int(round(y0 + th * c))
    X0c, Y0c, X1c, Y1c = max(0, X0), max(0, Y0w), min(W, X1), min(H, Y1)
    dd = day[Y0c:Y1c, X0c:X1c]
    r_, g_, b_ = dd[..., 0], dd[..., 1], dd[..., 2]
    mx, mn = dd.max(2), dd.min(2); sat = (mx - mn) / (mx + 1e-4)
    # what stands in front of the fall: the trees (green, or the autumn leaves, warm and strongly coloured); the rock, grey or brown and
    # little coloured, stays behind it. Written in the mask's blue, so the screen hides the water there
    tree = ((g_ > r_ * 1.04) & (g_ > b_ * 1.08)) | ((r_ > g_) & (g_ > b_) & (sat > 0.45))
    tree = ndi.binary_opening(tree, iterations=1)
    tree = ndi.gaussian_filter(tree.astype(np.float32), 0.8)
    # the trees above the lip are behind the stream that comes out of them, not in front of its fall: only those below the lip count
    rows = np.arange(Y0c, Y1c)[:, None]
    tree = tree * np.clip((rows - (ly + 6)) / 6.0, 0, 1)
    blue = mk[Y0c:Y1c, X0c:X1c, 2].astype(np.float32) / 255.0
    mk[Y0c:Y1c, X0c:X1c, 2] = (np.maximum(blue, tree) * 255 + 0.5).astype(np.uint8)
    # the rock under the fall wet: a little darker and cooler where its water passes, on average, by Day and by Night
    mm = np.asarray(Image.fromarray((mean * 255).astype(np.uint8)).resize((X1 - X0, Y1 - Y0w), Image.BILINEAR)).astype(np.float32) / 255.0
    mm = mm[Y0c - Y0w:Y1c - Y0w, X0c - X0:X1c - X0]
    wet = ndi.gaussian_filter(mm, 2.0) * (1 - tree) * np.clip(1 - 2.5 * np.maximum(sat - 0.3, 0), 0, 1)
    wet = np.clip(wet * 1.6, 0, 1)[..., None]
    day[Y0c:Y1c, X0c:X1c] = dd * (1 - 0.16 * wet) * (1 - 0.05 * wet * np.array([1.0, 0.6, 0.0], np.float32))
    nn = night[Y0c:Y1c, X0c:X1c]
    night[Y0c:Y1c, X0c:X1c] = nn * (1 - 0.14 * wet)
Image.fromarray(mk).save(os.path.join(D, "vale_mask.png"), optimize=True)
Image.fromarray((np.clip(day, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(D, "vale_day_land.jpg"), quality=92, subsampling=0)
Image.fromarray((np.clip(night, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(D, "vale_land.jpg"), quality=92, subsampling=0)
# (grey kept as red, green and blue alike, as valley_falls.py keeps it; a little finer than its 78, so the middle pair's film loses
# nothing that shows in being written again)
Image.fromarray(sh).convert("RGB").save(os.path.join(D, "vale_falls.webp"), "WEBP", quality=86, method=6)
meta["cuts"] = cuts
meta["side_falls"] = "1 January 2027: the four side falls the Yosemite film, as the middle pair (side_falls.py)"
txt = open(mp, encoding="utf-8").read()
json.dump(meta, open(mp, "w", encoding="utf-8"), separators=(",", ":") if "\n" not in txt.strip() else None)
print("side_falls.py: the four side falls are the Yosemite film (%d frames, %dx%d, %d a row), each leaning as the middle pair" % (T, tw, th, per))
