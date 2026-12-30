"""The preview of Lector made anew (30 December 2026): Ephesus rebuilt, and seven designs for its instrument to choose from (three new
ones, and the four shown before), each on the head by Day and by Night, gold by default with silver beside. One page under 1 MB that
opens by Day, with its own Day and Night look.
    python3 build_preview_lector4.py <cards dir> <v4 silver dir> <v3 silver dir> <land day> <land night> <out.html>"""
import base64, io, os, sys
from PIL import Image

cards, s4, s3, ld, ln, out = sys.argv[1:7]


def webp(path, width, q=66, bg=None):
    im = Image.open(path)
    if bg is not None:
        im = im.convert("RGBA"); b = Image.new("RGBA", im.size, bg); b.alpha_composite(im); im = b
    im = im.convert("RGB")
    if bg is not None:
        bb = Image.new("RGB", im.size, bg[:3]); bb.paste(im); im = bb
        # trim to the object, with a margin
        from PIL import ImageChops
        d = ImageChops.difference(im, Image.new("RGB", im.size, bg[:3])).getbbox()
        if d:
            m = 16; im = im.crop((max(0, d[0] - m), max(0, d[1] - m), min(im.width, d[2] + m), min(im.height, d[3] + m)))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


NEW = [("lens", "lec4", s4, "The reading glass",
        "A crystal lens in a gilt rim with a twisted rope round it, held on a jointed gilt arm over an open manuscript, so its letters and its gilt initial are seen larger through the glass. The book lies on a gilt stand with a violet enamel panel and a violet silk ribbon."),
       ("lectern", "lec4", s4, "The lectern",
        "A tall turned gilt stand on three scrolled feet, a rope at its waist, its sloping desk holding an open book under a gilt crest with the star engraved in violet enamel. A small Roman oil lamp burns at its side."),
       ("quill", "lec4", s4, "The inkwell and the quill",
        "A cut-crystal well of violet ink in a gilt stand beaded at its rim, its lid thrown back, a white quill standing in it. Beside it a gilt pen, and a letter folded and sealed in violet wax with the star.")]
OLD = [("cipher", "lec3", s3, "The cipher disc", "Alberti's reading wheel of 1467: a fixed ring of engraved capitals, an enamel ring that turns against it, the gilt index with its stone."),
       ("binding", "lec3", s3, "The treasure binding", "A codex closed in a jewelled gold cover: enamel plaques, cabochons, the star in a medallion with a rope round it, two clasps."),
       ("dial", "lec3", s3, "The reading dial", "Five leaves of vellum fanned round the star like the petals of a rose, each in a gilt frame with a jewel at its tip."),
       ("scroll", "lec3", s3, "The scroll movement", "A scroll wound between two gilt rollers, its seal pressed with the star, turned by enamel wheels from the great wheel below.")]


def section(items, wcard):
    out = []
    for key, pre, sdir, title, text in items:
        cd = webp(os.path.join(cards, "%s_%s_both_day_t_card.png" % (pre, key)), wcard)
        cn = webp(os.path.join(cards, "%s_%s_both_night_t_card.png" % (pre, key)), wcard)
        sd = webp(os.path.join(sdir, "%s_%s_both_day.png" % (pre, key)), 150, 70, (240, 236, 246, 255))
        sn = webp(os.path.join(sdir, "%s_%s_both_night.png" % (pre, key)), 150, 70, (24, 19, 36, 255))
        out.append("""<section class="opt"><h3>%s</h3>
<figure class="d"><img alt="%s on Lector's head before Ephesus, in gold, by Day" src="%s"></figure>
<figure class="n"><img alt="%s on Lector's head before Ephesus, in gold, by Night" src="%s"></figure>
<div class="row"><p>%s</p><figure class="sv d"><img alt="%s in silver, by Day" src="%s"><figcaption>In silver</figcaption></figure><figure class="sv n"><img alt="%s in silver, by Night" src="%s"><figcaption>In silver</figcaption></figure></div></section>"""
                   % (title, title, cd, title, cn, text, title, sd, title, sn))
    return "\n".join(out)


LD, LN = webp(ld, 1000, 68), webp(ln, 1000, 68)
page = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lector made anew (preview)</title>
<style>
:root{--bg:#f6f2fb;--ink:#241a33;--soft:#56486b;--card:#fffdfe;--line:#ded3ec;--key:#6b46c1;--keyink:#fff}
body.night{--bg:#120c1d;--ink:#efe8fa;--soft:#bcaed3;--card:#1d1430;--line:#3a2d52;--key:#9a7be0;--keyink:#120c1d}
html,body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1060px;margin:0 auto;padding:28px max(4vw,16px) 48px}
h1{font:600 30px/1.15 Georgia,"Times New Roman",serif;margin:0 0 6px}
h2{font:600 22px/1.3 Georgia,serif;margin:34px 0 6px}
h3{font:600 19px/1.3 Georgia,serif;margin:24px 0 8px}
p{max-width:74ch}
p.lead{margin:0 0 18px;color:var(--soft)}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}
.bar button{font:600 15px/1 inherit;font-family:inherit;padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.bar button[aria-pressed="true"]{background:var(--key);color:var(--keyink);border-color:var(--key)}
.bar button:focus-visible{outline:3px solid var(--key);outline-offset:2px}
figure{margin:0}
img{display:block;width:100%;height:auto;border-radius:16px;border:1px solid var(--line)}
.row{display:grid;grid-template-columns:1fr 130px;gap:18px;align-items:start;margin-top:10px}
.row>*{min-width:0}
.row p{margin:0;color:var(--soft)}
.sv img{border-radius:12px}
.sv figcaption{font-size:13px;color:var(--soft);text-align:center;margin-top:4px}
ul{margin:8px 0 0;padding-left:20px;color:var(--soft);max-width:80ch}
li{margin:4px 0}
.n{display:none}body.night .n{display:block}body.night .d{display:none}
@media (max-width:640px){.row{grid-template-columns:1fr}}
</style></head>
<body>
<main>
<h1>Lector made anew</h1>
<p class="lead">A preview only: nothing here is in Ingenium yet. Ephesus is rebuilt, and Lector's instrument now has seven designs to choose from: three new ones that are not dials, and the four you saw before, all set on the new Ephesus. Each is shown in gold, the default, with silver beside it.</p>
<div class="bar" role="group" aria-label="Look">
<button id="bDay" aria-pressed="true">By Day</button><button id="bNight" aria-pressed="false">By Night</button>
</div>
<h2>Ephesus, rebuilt</h2>
<figure class="d"><img alt="Curetes Street running down to the Library of Celsus by Day, rebuilt" src=\"""" + LD + """\"></figure>
<figure class="n"><img alt="Curetes Street and the Library of Celsus by Night, rebuilt" src=\"""" + LN + """\"></figure>
<ul>
<li>The Library is nearer, so its front is the picture's subject: two storeys of columns, the four virtues in their niches, bronze doors, the three pediments.</li>
<li>The crude drawn figures are gone. Every statue is a scanned marble statue of a robed figure holding a book. People stand only far off, on the square and the steps.</li>
<li>New on the street: the Temple of Hadrian on the right, with its arch, and the Octagon on the left by the square. Pines and cypresses stand behind the colonnades.</li>
<li>The pavement is laid in slabs of real scanned marble. The near left is open, a low terrace wall and the hillside, so the words read clearly by Day.</li>
<li>By Night the Library is lit from below by lamps at its steps; its windows are only faintly lit.</li>
</ul>
<h2>Three new designs</h2>
""" + section(NEW, 860) + """
<h2>The four shown before, on the new Ephesus</h2>
""" + section(OLD, 700) + """
<p style="color:var(--soft);margin-top:24px">The Library of Celsus as reconstructed after V. M. Strocka, who re-erected it, and the Kunsthistorisches Museum in Vienna. The street is drawn straight and shorter than it runs. The text on the pages is Lector's own description, put into Latin.</p>
</main>
<script>
(function(){var d=document.getElementById("bDay"),n=document.getElementById("bNight");
function set(night){document.body.classList.toggle("night",night);d.setAttribute("aria-pressed",String(!night));n.setAttribute("aria-pressed",String(night));}
d.addEventListener("click",function(){set(false)});n.addEventListener("click",function(){set(true)});})();
</script>
</body></html>
"""
open(out, "w", encoding="utf-8").write(page)
print("preview", out, "%.0f KB" % (len(page.encode()) / 1024))
