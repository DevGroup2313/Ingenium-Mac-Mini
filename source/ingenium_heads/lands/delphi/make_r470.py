"""make_r470.py DAY.jpg|png NIGHT.jpg|png OUT.js : Vocatio's head before Delphi, its compass in gold (Ingenium 9.14, 31 December 2026).

Writes source/build/modules/r470.js: the two pictures of Delphi (2254 by 940, made in Blender by delphi.py and composed by
../forum/compose2.py by Day and compose3.py by Night, see README.md) as WebP, laid behind Vocatio's head (modules/r290.js, whose
compass is gilt since this build), the words' colours and halos, and the compass set a little further right so the temple stands
clear between the words and the compass. No veil and no panel behind the words, at her word; each letter is read through a halo.
The session that began this head stopped before it was released; its pictures were made again here from delphi.py, and, at her word
of its preview ("The gold for Vocatio's compass and overall colour shading and palette looks really odd and poorly. Also, the 3D
header card's text and colour scheme also looks bad"), the slope behind the words is kept open (no near tree stands there, as at
Ephesus for Lector) and the Day sky is turned (azimuth 150) so that open sky stands behind the title."""
import base64, io, sys
from PIL import Image

day, night, out = sys.argv[1:4]
def webp(p, q=80):
    im = Image.open(p).convert("RGB")
    if im.size != (2254, 940): sys.exit("make_r470.py: %s is %dx%d, not 2254x940" % (p, im.size[0], im.size[1]))
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6); return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()

D = "html body #page-career#page-career section.skh.skv-head"
N = 'html body[data-theme="night"] #page-career#page-career section.skh.skv-head'
def sel(base, parts): return ",".join(base + " " + p for p in parts)
WORDS = [".skh-eyebrow", ".skh-eyebrow *", ".skh-title", ".skh-title *", ".skh-lede", ".skh-lede *", ".skh-says", ".skh-says *",
         ".skh-hint", ".skh-hint *", ".skh-label", ".skh-label *"]
INK = [".skh-title", ".skh-title *", ".skh-lede", ".skh-lede *", ".skh-says", ".skh-says *", ".skh-hint", ".skh-hint *", ".skh-label", ".skh-label *"]
EYE = [".skh-eyebrow", ".skh-eyebrow *"]
# her words (31 December 2026): "The text on the 3D header card looks hard to read on Day mode and the text looks really intense and harsh
# in an unpleasant way": so by Day the halo is soft and light (it was seven white layers), and the words keep their usual weight
HALO_D = "0 0 1px rgba(255,255,255,.85),0 0 3px rgba(255,255,255,.6),0 0 8px rgba(255,255,255,.42),0 0 16px rgba(255,255,255,.26)"
HALO_N = "0 0 1px rgb(10,6,22),0 0 2px rgb(10,6,22),0 0 4px rgb(10,6,22),0 0 8px rgba(10,6,22,.95),0 0 14px rgba(10,6,22,.85),0 0 22px rgba(10,6,22,.55)"

head = """/* ============ R470 · VOCATIO BEFORE DELPHI, ITS COMPASS IN GOLD (Ingenium 9.14, 31 December 2026) ============
   Her words (31 December 2026): "The Vocatio 3D instrument needs to be made gold and it needs its own 3D landscape"; of the places
   shown to her: "Approve these places (Recommended)", Delphi for Vocatio, the oracle where people came to ask which way to go.
   So Vocatio's head stands before Delphi (Blender, Cycles; source/ingenium_heads/lands/delphi): the Temple of Apollo on its terrace
   above the polygonal wall, the Stoa of the Athenians, the Altar of the Chians, the Athenian Treasury on the Sacred Way, the theatre
   above, and the Phaedriades, the two great cliffs of Parnassus, behind them, the Castalian cleft between; pines, cypresses and
   olives; by Day under a real photographed sky of fair-weather clouds (Poly Haven, CC0), by Night under a real photographed moonlit
   sky (Poly Haven, CC0), the altar's fire, braziers and torches lit. The compass is gilt (modules/r290.js: its polished parts
   reflect the room in gold, its dial's pearl warmer by Day, its rims and walls gold; the violet enamel kept). No veil and no
   shading of any kind behind the words: by Day each is in the darkest ink with a full white halo round its letters, by Night in a
   light ink with a dark halo. The compass stands a little further right, so the temple is seen between the words and the compass.
   The theme chooses the picture at once.
   Her words of the first preview (31 December 2026): "The gold for Vocatio's compass and overall colour shading and palette looks
   really odd and poorly. Also, the 3D header card's text and colour scheme also looks bad. Please fix it and make it look cohesive
   and complementary to the rest of the app." So the compass is gilt as Lector's lectern is (a full yellow gold with warm shadows and
   pale lights, lamplit by Night, not bronze); the words are read as on Lector's card, and no near tree stands behind them (they read
   on the open slope, under open sky: the Day sky is turned so its clouds stand to the right). */
"""
css = (head
       + D + "{background:url(" + webp(day) + ") center/cover no-repeat !important}\n"
       + N + "{background:url(" + webp(night) + ") center/cover no-repeat !important}\n"
       + D + "::before," + D + "::after{background:none !important;box-shadow:none !important}\n"
       + "@media (min-width:1181px){" + D + " .skh-obj{right:0 !important}}\n"
       + sel(D, WORDS) + "{text-shadow:" + HALO_D + " !important}\n"
       + sel(D, INK) + "{color:rgb(30,22,44) !important}\n"
       + sel(D, EYE) + "{color:rgb(48,38,64) !important}\n"
       + sel(N, WORDS) + "{text-shadow:" + HALO_N + " !important}\n"
       + sel(N, [".skh-title", ".skh-title *"]) + "{color:rgb(244,238,252) !important}\n"
       + sel(N, [".skh-lede", ".skh-lede *", ".skh-says", ".skh-says *", ".skh-hint", ".skh-hint *", ".skh-label", ".skh-label *"]) + "{color:rgb(228,220,242) !important}\n"
       + sel(N, EYE) + "{color:rgb(198,188,220) !important}\n")
if "</" in css.replace("</style>", ""): sys.exit("make_r470.py: a closing tag in the rules")
open(out, "w", encoding="utf-8").write('<style id="r470-css">\n' + css + "</style>\n")
print("make_r470.py: %s, %d bytes" % (out, len(css)))
