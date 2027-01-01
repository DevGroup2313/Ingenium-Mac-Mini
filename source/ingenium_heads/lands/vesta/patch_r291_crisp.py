"""patch_r291_crisp.py FILE [FILE...] : Vesta's pool drawn at the screen's full sharpness (Ingenium 9.15, 31 December 2026).

Her words (31 December 2026), of Vesta's head: "The landscape background still needs to have more texture, more definition and depth, it
needs to look polished, refined, sharpened and crisp." The pool (modules/r291.js) drew at most 900,000 points: on a sharp (two to one)
screen a card of 1127 by 470 was drawn at 1465 by 611 and stretched to 2254 by 940, soft. Its budget is now 2,200,000 points, so such a
card is drawn point for point; the pool still lowers its own quality when its frames come slowly, as before (q, down to 0.7).
Applies to r291.js and to a page that carries it; left alone if already there."""
import sys
OLD = "Math.sqrt(900000/(W0*H0)))*q;"
NEW = "Math.sqrt(2200000/(W0*H0)))*q;"
for path in sys.argv[1:]:
    s = open(path, encoding="utf-8").read()
    if NEW in s:
        print("patch_r291_crisp.py: %s already there" % path); continue
    if s.count(OLD) != 1:
        sys.exit("patch_r291_crisp.py: %s: the pool's budget not found once" % path)
    open(path, "w", encoding="utf-8").write(s.replace(OLD, NEW))
    print("patch_r291_crisp.py: %s, the pool at full sharpness (2,200,000 points)" % path)
