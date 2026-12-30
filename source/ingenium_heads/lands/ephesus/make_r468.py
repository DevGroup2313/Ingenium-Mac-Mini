"""make_r468.py DAY.png NIGHT.png OUT.js : Lector's head before Ephesus, its words readable by Day and by Night (Ingenium 9.11, 30 December 2026).

Writes source/build/modules/r468.js: the two pictures of Ephesus (2254 by 940, composed by ../forum/compose2.py by Day and compose3.py
by Night, see README.md) as WebP, laid behind Lector's head once its instrument stands in it (modules/r459.js, instruments/port_inst_img.py),
and the words' colours and halos. No veil and no panel behind the words, at her word; each letter is read through a halo round it."""
import base64, io, sys
from PIL import Image

day, night, out = sys.argv[1:4]
def webp(p, q=80):
    im = Image.open(p).convert("RGB")
    if im.size != (2254, 940): sys.exit("make_r468.py: %s is %dx%d, not 2254x940" % (p, im.size[0], im.size[1]))
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6); return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()

D = "html body #page-lector#page-lector section.skh.ihx-has-i3"
N = 'html body[data-theme="night"] #page-lector#page-lector section.skh.ihx-has-i3'
def sel(base, parts): return ",".join(base + " " + p for p in parts)
WORDS = [".skh-eyebrow", ".skh-eyebrow *", ".skh-title", ".skh-title *", ".skh-lede", ".skh-lede *", ".skh-says", ".skh-says *", ".skh-hint", ".skh-hint *", ".ihx-i3-say"]
INK = [".skh-title", ".skh-title *", ".skh-lede", ".skh-lede *", ".skh-says", ".skh-says *", ".skh-hint", ".skh-hint *"]
EYE = [".skh-eyebrow", ".skh-eyebrow *"]
HALO_D = "0 0 1px #fff,0 0 2px #fff,0 0 3px #fff,0 0 5px #fff,0 0 9px rgba(255,255,255,.95),0 0 16px rgba(255,255,255,.8),0 0 24px rgba(255,255,255,.5)"
HALO_N = "0 0 1px rgb(10,6,22),0 0 2px rgb(10,6,22),0 0 4px rgb(10,6,22),0 0 8px rgba(10,6,22,.95),0 0 14px rgba(10,6,22,.85),0 0 22px rgba(10,6,22,.55)"

head = """/* ============ R468 · LECTOR BEFORE EPHESUS, ITS INSTRUMENTS IN GOLD, ITS WORDS READABLE (Ingenium 9.11, 30 December 2026) ============
   Her words (30 December 2026), of Lector's head: "The design of the lector page 3D instrument is basic and the colour palette reads
   harshly against the rest of the landscape. Please redesign it and provide me with different options and looks"; of the city: "the city
   landscape looks bad and not up to standards at all"; of the seven designs made anew in a fuller gold: "The gold however, looks much
   improved and I approve of them, please build them into the app"; and of the card she was shown: "The text is ineligible on the Lector
   page, especially on Day mode, please fix it".
   So Lector's head stands before Ephesus (Blender, Cycles; source/ingenium_heads/lands/ephesus): the Library of Celsus at the foot of
   Curetes Street, the Temple of Hadrian and the Octagon, scanned marble statues, people far off, pines and cypresses; by Day under a
   real photographed sky of fair-weather clouds (Poly Haven, CC0), by Night under a real photographed moonlit sky (Poly Haven, CC0), the
   Library lit from below and its doors closed. The trees that stood near on the left are gone, so the words stand on the open sky and
   the far hillside. No veil and no shading of any kind behind the words: by Day each is in the darkest ink with a full white halo round
   its letters, the lede and the four steps a little bolder; by Night each is in a light ink with a dark halo. The instrument (one of
   the seven, chosen in the head's corner, the reading glass first; modules/r459.js) stands at the right in place of the fan of
   documents. The theme chooses the picture at once. */
"""
css = (head
       + D + "{background:url(" + webp(day) + ") center/cover no-repeat !important}\n"
       + N + "{background:url(" + webp(night) + ") center/cover no-repeat !important}\n"
       + D + "::before," + D + "::after{background:none !important;box-shadow:none !important}\n"
       + sel(D, WORDS) + "{text-shadow:" + HALO_D + " !important}\n"
       + sel(D, INK) + "{color:rgb(28,20,40) !important}\n"
       + sel(D, EYE) + "{color:rgb(48,38,64) !important}\n"
       + sel(D, [".ihx-i3-say"]) + "{color:rgb(52,30,96) !important}\n"
       + sel(D, [".skh-lede", ".skh-says"]) + "{font-weight:500 !important}\n"
       + sel(N, WORDS) + "{text-shadow:" + HALO_N + " !important}\n"
       + sel(N, [".skh-title", ".skh-title *"]) + "{color:rgb(244,238,252) !important}\n"
       + sel(N, [".skh-lede", ".skh-lede *", ".skh-says", ".skh-says *", ".skh-hint", ".skh-hint *"]) + "{color:rgb(228,220,242) !important}\n"
       + sel(N, EYE) + "{color:rgb(198,188,220) !important}\n"
       + sel(N, [".ihx-i3-say"]) + "{color:rgb(214,196,246) !important}\n")
if "</" in css.replace("</style>", ""): sys.exit("make_r468.py: a closing tag in the rules")
open(out, "w", encoding="utf-8").write('<style id="r468-css">\n' + css + "</style>\n")
print("make_r468.py: %s, %d bytes" % (out, len(css)))
