"""patch_r291_vesta.py FILE [FILE...] : Vesta's water lies calm behind its words (Ingenium 9.15, 31 December 2026).

Her words (31 December 2026): "The Vesta page not only has now the wrong title, it shows "Focus" instead of "Vesta" but the text on the
card are still ineligible on Day mode. I want this finally fixed properly at the root because this is getting tedious."
- The title: the app's build renames the pool's card from "Focus" to "Vesta" (source/build/names.py, line 138, with every other place the
  page is named), so the app has shown "Vesta" since the page was renamed; "Focus" showed only in a preview made from the module's source
  without that step (vesta_card_live.py now applies it). The source keeps "Focus" for names.py to find, and this patch leaves it.
- The root of the hard reading: the words stood on the pool's moving water, its ripples drawing bright and dark streaks of the sky's
  reflection behind every line. The water now lies calm behind the words (its ripples at a quarter of their height there, rising to their
  full height where the words end, by the pool camera's own direction, so it holds at any width of card): the words read on smooth,
  light water by Day and dark water by Night; the stones and their rings, on the right, are as before.
Applies to r291.js and to a page that carries it; left alone if already there."""
import sys
PIECES = [
    ('    vec3 wn=normalize(vec3(-hx/(2.0*e),1.0,-hz/(2.0*e)));vec3 r=reflect(rd,wn);',
     '    float cz=mix(0.25,1.0,smoothstep(-0.46,-0.27,dot(rd,uCM[0])/max(dot(rd,-uCM[2]),1e-3)));hx*=cz;hz*=cz;   /* 9.15: calm behind the words */",\n  "    vec3 wn=normalize(vec3(-hx/(2.0*e),1.0,-hz/(2.0*e)));vec3 r=reflect(rd,wn);'),
]
MARK = "calm behind the words"
for path in sys.argv[1:]:
    s = open(path, encoding="utf-8").read()
    if MARK in s:
        print("patch_r291_vesta.py: %s already there" % path); continue
    for a, b in PIECES:
        if s.count(a) != 1:
            sys.exit("patch_r291_vesta.py: %s: a piece not found once: %s" % (path, a[:60]))
        s = s.replace(a, b)
    open(path, "w", encoding="utf-8").write(s)
    print("patch_r291_vesta.py: %s, its water calm behind the words" % path)
