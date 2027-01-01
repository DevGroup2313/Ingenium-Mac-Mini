"""make_r470.py DAY.jpg|png NIGHT.jpg|png OUT.js : Vocatio's head on the road ahead (Ingenium 9.16, 1 January 2027).

Made from ../delphi/make_r470.py (Ingenium 9.14), its words' colours, halos and the compass's place kept; the pictures and this note are the road's.
The 9.14 note follows.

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

head = """/* ============ R470 · VOCATIO: THE ROAD AHEAD, A CROSSROADS AND A TOWN OF LEARNING (Ingenium 9.16, 1 January 2027) ============
   Her approval of its live preview (1 January 2027): "I do approve of the Vocatio landscape and instrument and want that built into
   the app"; then: "the clouds look like crap, they are just a blurred mess and the city and road look basic and need further
   definition, texture, depth and refinements." So the town has tower houses above its roofs, a thick wall with battlements and roofed
   towers, weathered plaster and chimneys; the hill its terraces and olives; the road its wheel tracks, stones and low plants at its
   edges; the far hills woods and fields; the sky is drawn wider than the land, its clouds never enlarged, so they stay crisp. Of the
   night that followed (a long exposure's broken clouds): "The night sky's clouds look really crappy." A night photograph's clouds
   always smear as they drift, so by Night the clouds are the Day's own, crisp, brought to a moonlit night as films do
   (lands/forum/compose_dfn.py): silver in their own light and shade on a deep night blue, a few of the brightest stars of a real clear night
   (Poly Haven's Lakeside Night, CC0) only where the sky is open, the moon a real photograph's, above the town. Her words (31
   December 2026), of Vocatio's head before Delphi: "the landscape background looks lackluster and very basic. It does
   not really match the page or the theme of the Vocatio page and its meaning and function in the app. It all looks like a very poor
   match. Please redesign the 3D landscape for the Vocation page." Vocatio is the compass of your path, so its head shows a path, a
   choice and where it leads (Blender, Cycles; source/ingenium_heads/lands/vocatio/road.py): you stand on a gravel road at a
   crossroads, a wooden signpost with its arms pointing three ways and a milestone at its foot, low dry stone walls along the verges;
   the road runs on between cypresses, through fields and olive groves, past farmhouses, to a town of learning on its hill, its domed
   hall, its bell tower and its walls; by Day under a real photographed sky of fair-weather clouds (Poly Haven, CC0), by Night under a
   real photographed moonlit sky (Poly Haven, CC0), the town's windows, the road's lanterns and the hall's lantern lit. An original
   place. The town stands between the words and the compass at the horizon, the signpost below it; no tall tree behind the words.
   No veil and no shading of any kind behind the words: by Day each is in the darkest ink with a soft light halo round its letters, by
   Night in a light ink with a dark halo. The compass stands at the card's right. The theme chooses the picture at once. */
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
