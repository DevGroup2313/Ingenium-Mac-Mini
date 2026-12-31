"""make_r471.py DAY.png NIGHT.png LAND.png OUT.js : Vesta's head, a round temple across its lake (Ingenium 9.14, 31 December 2026).

Her words (31 December 2026): "The Vesta page is far too plain and must also be included"; then "Give Vesta one"; of the kinds offered,
both ("a dream place on Vesta's pool's far shore" and "a scene of its own, for example the round Temple of Vesta by its water"); and of
the first preview, a far shore laid on the pool with its left end fading into the water: "I hate everything about the Vesta preview, it is
just plain ugly and crappy. I HAVE TOLD YOU THAT I HATE THE HALF FADED 3D CARD LOOK! I HATE IT!", and "I truly hate the half shading of
the 3D header cards, I want you to stop applying them to the 3D header cards when you are redesigning them."

So Vesta's head is one whole scene, clear across the card, as Concordia's, Mentes's, Lector's and Vocatio's are: a round temple in the
manner of the Temple of Vesta at Tivoli on its quay across a still lake, its steps going down into the water, stone pines and cypresses
round it, wooded hills and far mountains in the haze; by Day under a real photographed sky of fair-weather clouds (Poly Haven, CC0), by
Night under a real photographed moonlit sky (Poly Haven, CC0), the moon behind the eye, the hearth's fire glowing in the temple's door and
torches on the quay. The lake is the pool's own live water (modules/r291.js, patch_r291.py): it mirrors the temple, the trees and the sky,
rippling as before, and the day's steps are its stones, as before. No veil, no fade and no shading anywhere: the words are read through a
halo round their letters, as on Lector's card (the darkest ink with a white halo by Day, a light ink with a dark halo by Night).

Writes OUT.js: the two pictures (vesta.py, then vesta_compose.py; 3134 by 1033, the pool's eye, wider than any card, read by direction) as
WebP, the land's outline beside the lake as PNG, the frame they cover (in the pool camera's tangents), and the words' rules."""
import base64, io, sys
from PIL import Image

day, night, land, out = sys.argv[1:5]
RECT = [-1.25, 0.60, -0.32, 0.29]          # the frame: across from X0 to X1, up from Y0 to Y1 (vesta.py PX0, PX1, PY0, PY1)
def data(p, fmt, q=int(__import__("os").environ.get("WEBPQ", "80"))):   # WEBPQ: the pictures' quality (80; a preview may ask less)
    im = Image.open(p)
    im = im.convert("L") if fmt == "PNG" else im.convert("RGB")
    if im.size != (3134, 1033): sys.exit("make_r471.py: %s is %dx%d, not 3134x1033" % (p, im.size[0], im.size[1]))
    b = io.BytesIO()
    if fmt == "PNG": im.save(b, "PNG", optimize=True)
    else: im.save(b, "WEBP", quality=q, method=6)
    return "data:image/%s;base64,%s" % (fmt.lower(), base64.b64encode(b.getvalue()).decode())

D = "html body #page-focus#page-focus section.skh"
N = 'html body[data-theme="night"] #page-focus#page-focus section.skh'
def sel(base, parts): return ",".join(base + " " + p for p in parts)
WORDS = [".skh-eyebrow", ".skh-eyebrow *", ".skh-title", ".skh-title *", ".skh-lede", ".skh-lede *", ".skh-says", ".skh-says *",
         ".skh-hint", ".skh-hint *", ".skh-label", ".skh-label *", ".fc-label", ".fc-label *"]
INK = [w for w in WORDS if "eyebrow" not in w]
EYE = [".skh-eyebrow", ".skh-eyebrow *"]
# her words (31 December 2026): "The text on the 3D header card looks hard to read on Day mode and the text looks really intense and harsh
# in an unpleasant way": so by Day the halo is soft and light (it was seven white layers), and the words keep their usual weight
HALO_D = "0 0 1px rgba(255,255,255,.85),0 0 3px rgba(255,255,255,.6),0 0 8px rgba(255,255,255,.42),0 0 16px rgba(255,255,255,.26)"
HALO_N = "0 0 1px rgb(10,6,22),0 0 2px rgb(10,6,22),0 0 4px rgb(10,6,22),0 0 8px rgba(10,6,22,.95),0 0 14px rgba(10,6,22,.85),0 0 22px rgba(10,6,22,.55)"
head = "/* ============ R471 · VESTA BEFORE A ROUND TEMPLE ACROSS ITS LAKE (Ingenium 9.14, 31 December 2026) ============\n" + \
    "\n".join("   " + l for l in __doc__.split("\n")[2:14]) + "\n*/\n"
css = (head
       + D + "::before," + D + "::after{background:none !important;box-shadow:none !important}\n"
       + sel(D, WORDS) + "{text-shadow:" + HALO_D + " !important}\n"
       + sel(D, INK) + "{color:rgb(30,22,44) !important}\n"
       + sel(D, EYE) + "{color:rgb(48,38,64) !important}\n"
       + sel(N, WORDS) + "{text-shadow:" + HALO_N + " !important}\n"
       + sel(N, [".skh-title", ".skh-title *"]) + "{color:rgb(244,238,252) !important}\n"
       + sel(N, [w for w in INK if "title" not in w]) + "{color:rgb(228,220,242) !important}\n"
       + sel(N, EYE) + "{color:rgb(198,188,220) !important}\n")
js = ("(function(){try{window.__ingVestaPic={day:%r,night:%r,land:%r,rect:%s};window.__ingParts=window.__ingParts||{};window.__ingParts[\"p471\"]=\"running\";}"
      "catch(e){}})();\n") % (data(day, "WEBP"), data(night, "WEBP"), data(land, "PNG"), RECT)
js = js.replace("'", '"')
for t in (css, js):
    if "</" in t: sys.exit("make_r471.py: a closing tag in the module")
open(out, "w", encoding="utf-8").write('<style id="r471-css">\n' + css + "</style>\n<script>\n" + js + "</script>\n")
print("make_r471.py: %s, %d bytes" % (out, len(css) + len(js)))
