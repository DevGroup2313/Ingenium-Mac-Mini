"""patch_r291_vesta.py FILE [FILE...] : Vesta's head is called Vesta, and its water lies calm behind its words (Ingenium 9.15, 31 December 2026).

Her words (31 December 2026): "The Vesta page not only has now the wrong title, it shows "Focus" instead of "Vesta" but the text on the
card are still ineligible on Day mode. I want this finally fixed properly at the root because this is getting tedious."
- The title: the page has been Vesta in the side bar and in its own heading since it was renamed, but the pool (modules/r291.js) still
  built its card as "Focus". The card is built as "Vesta" now (its title, the line above it, its name for the screen reader).
- The root of the hard reading: the words stood on the pool's moving water, its ripples drawing bright and dark streaks of the sky's
  reflection behind every line. The water now lies calm behind the words (its ripples at a quarter of their height there, rising to their
  full height where the words end, by the pool camera's own direction, so it holds at any width of card): the words read on smooth,
  light water by Day and dark water by Night; the stones and their rings, on the right, are as before.
Applies to r291.js and to a page that carries it; left alone if already there."""
import sys
PIECES = [
    ('HD=K.hero({title:"Focus",eyebrow:"Focus \\u00b7 one step at a time",lede:lede,',
     'HD=K.hero({title:"Vesta",eyebrow:"Vesta \\u00b7 one step at a time",lede:lede,   /* 9.15: called Vesta, as the side bar and the page call it */'),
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
    print("patch_r291_vesta.py: %s, called Vesta, its water calm behind the words" % path)
