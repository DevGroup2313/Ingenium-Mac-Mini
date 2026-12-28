# INGENIUM  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
#
# Ingenium 8.29, the look probe's measure of the browser over a site on a Mac (run.sh with PROBE_CLEAR=1 and setup_browser829.js).
# The page lies over a magenta ground with the web view's own background off, as the Mac app lays it over a site's view. Every point
# of the site's place that is not one of the app's own parts (the side keys, the note, with room for their soft shadows) should show
# magenta in the photograph: there the site itself would show. In 8.22 the page's own ground stood there and hid the sites.
#   python3 clear829.py <photograph.png> <probe.log> <out folder>
import json
import os
import sys

from PIL import Image

shot, log, out = sys.argv[1:4]
lines = open(log, encoding="utf-8", errors="replace").read().splitlines()
scr = [ln for ln in lines if ln.startswith("SCREEN ")]
st = None
for ln in reversed(lines):
    if ln.startswith("STATE {"):
        try:
            st = json.loads(ln[6:])
        except ValueError:
            continue
        if st.get("ready"):
            break
rep = []
ok = True


def say(c, m):
    global ok
    rep.append(("PASS " if c else "FAIL ") + m)
    ok = ok and c


if not scr or not st:
    print("no screen or no state in the log")
    sys.exit(1)
p = scr[-1].split()
sw, sh = float(p[1]), float(p[2])
cx, cy, cw, ch = (float(v) for v in p[4:8])
im = Image.open(shot).convert("RGB")
W, H = im.size
k = W / sw                    # the photograph's pixels for one of the screen's points
f = cw / float(st["iw"])      # the screen's points for one of the page's pixels
px = im.load()
# the screen's visible part (clear of the menu bar and the Dock), in the screen's points from its top left; a point of the page outside it
# is not measured (in the first run the Dock covered the window's foot, and its icons were read as the page)
vis = [ln for ln in lines if ln.startswith("VISIBLE ")]
VX, VY, VW, VH = (float(v) for v in vis[-1].split()[1:5]) if vis else (0.0, 0.0, sw, sh)
hid = [0]


def at(x, y):
    sx, sy = cx + x * f, cy + y * f
    if not (VX <= sx < VX + VW and VY <= sy < VY + VH):
        hid[0] += 1
        return None
    X, Y = int(sx * k), int(sy * k)
    if 0 <= X < W and 0 <= Y < H:
        return px[X, Y]
    return None


def magenta(c):
    return c is not None and c[0] >= 200 and c[1] <= 90 and c[2] >= 200


say(st.get("view") == "site" and bool(st.get("site")), "the browser shows a site (%s)" % (st.get("site"),))
say(bool(st.get("clear")), "the page is made clear over the site (html.wb-clear)")
say(st.get("lowered") == 0, "nothing set the site aside under a still picture (%s)" % st.get("lowered"))
hole = st.get("hole") or {}
parts = (st.get("keys") or []) + (st.get("notes") or [])


def near(x, y, m):
    return any(q["x"] - m <= x <= q["x"] + q["w"] + m and q["y"] - m <= y <= q["y"] + q["h"] + m for q in parts)


tot = mag = 0
odd = []
if hole:
    y = hole["y"] + 20             # below the bar's own soft shadow
    while y < hole["y"] + hole["h"] - 4:
        x = hole["x"] + 4
        while x < hole["x"] + hole["w"] - 4:
            if not near(x, y, 30):
                c = at(x, y)
                if c is not None:
                    tot += 1
                    if magenta(c):
                        mag += 1
                    elif len(odd) < 8 and (not odd or abs(odd[-1][0] - x) + abs(odd[-1][1] - y) > 60):
                        odd.append((int(x), int(y), c))
            x += 12
        y += 12
say(tot > 2000 and mag >= tot * 0.995, "the site's place shows through the page: %d of %d points magenta%s%s" % (
    mag, tot, (", the others " + ", ".join("%d,%d %s" % o for o in odd)) if odd else "",
    (" (%d points under the menu bar or the Dock not measured)" % hid[0]) if hid[0] else ""))
def drawn(q):
    """how much of a part's inner box is drawn by the page (a bare emoji key has no ground of its own, so its glyph alone counts)"""
    n = d = 0
    for i in range(1, 8):
        for j in range(1, 8):
            c = at(q["x"] + q["w"] * (0.15 + 0.7 * i / 8), q["y"] + q["h"] * (0.15 + 0.7 * j / 8))
            if c is not None:
                n += 1
                d += 0 if magenta(c) else 1
    return d / n if n else 0.0


keys = st.get("keys") or []
on_keys = [drawn(q) for q in keys]
say(len(keys) >= 4 and all(v >= 0.15 for v in on_keys), "each side key is drawn over the site (its glyph covers %s of its box)" % ", ".join("%d%%" % (v * 100) for v in on_keys))
notes = st.get("notes") or []
on_note = [drawn(q) for q in notes]
say(len(notes) >= 1 and all(v >= 0.9 for v in on_note), "the note is drawn over the site (%s of it)" % ", ".join("%d%%" % (v * 100) for v in on_note))
fl = st.get("flip") or {}
say(bool(fl.get("g1")) and fl.get("g1") == fl.get("w1") and fl.get("g2") == fl.get("w2") and fl.get("g1") != fl.get("g2"),
    "the page's ground round the site follows day and night (%s to %s: the ground %s, the look's own %s; and back: %s, %s)" % (
        fl.get("from") or "day", fl.get("to"), fl.get("g1"), fl.get("w1"), fl.get("g2"), fl.get("w2")))
if hole:
    box = (int((cx + hole["x"] * f) * k), int((cy + hole["y"] * f) * k), int((cx + (hole["x"] + hole["w"]) * f) * k), int((cy + (hole["y"] + hole["h"]) * f) * k))
    try:
        im.crop(box).convert("RGB").save(os.path.join(out, "site829.jpg"), quality=70)
    except Exception:
        pass
rep.insert(0, "Ingenium 8.29 on a Mac's web view: the browser over a site (%s)" % st.get("ua", ""))
rep.append("BROWSER-829: " + ("PASS" if ok else "FAIL"))
open(os.path.join(out, "report.txt"), "w").write("\n".join(rep) + "\n")
print("\n".join(rep))
sys.exit(0 if ok else 1)
