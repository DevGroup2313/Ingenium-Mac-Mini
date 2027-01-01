"""The preview of Vocatio before Delphi, its compass in gold (31 December 2026): one page under 1 MB that opens by Day, with its own
Day and Night look. Nothing in it is in Ingenium yet.
    python3 build_preview_vocatio.py <shots dir> <land day> <land night> <out.html>
<shots dir> holds card_day.png and card_night.png (the head on the page, card_vocatio.js), and the compass alone before and after:
silver_day.png, gold_day.png, silver_night.png, gold_night.png."""
import base64, io, os, sys
from PIL import Image

shots, ld, ln, out = sys.argv[1:5]


def webp(path, width, q=70):
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


S = lambda n: os.path.join(shots, n)
CD, CN = webp(S("card_day.png"), 1060, 74), webp(S("card_night.png"), 1060, 74)
SD, GD, SN, GN = (webp(S(n), 300, 74) for n in ("silver_day.png", "gold_day.png", "silver_night.png", "gold_night.png"))
LD, LN = webp(ld, 1000, 66), webp(ln, 1000, 66)
page = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vocatio before Delphi (preview)</title>
<style>
:root{--bg:#f6f2fb;--ink:#241a33;--soft:#56486b;--card:#fffdfe;--line:#ded3ec;--key:#6b46c1;--keyink:#fff}
body.night{--bg:#120c1d;--ink:#efe8fa;--soft:#bcaed3;--card:#1d1430;--line:#3a2d52;--key:#9a7be0;--keyink:#120c1d}
html,body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1060px;margin:0 auto;padding:28px max(4vw,16px) 48px}
h1{font:600 30px/1.15 Georgia,"Times New Roman",serif;margin:0 0 6px}
h2{font:600 22px/1.3 Georgia,serif;margin:34px 0 8px}
p{max-width:74ch}
p.lead{margin:0 0 18px;color:var(--soft)}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}
.bar button{font:600 15px/1 inherit;font-family:inherit;padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.bar button[aria-pressed="true"]{background:var(--key);color:var(--keyink);border-color:var(--key)}
.bar button:focus-visible{outline:3px solid var(--key);outline-offset:2px}
figure{margin:0}
img{display:block;width:100%;height:auto;border-radius:16px;border:1px solid var(--line)}
.pair{display:grid;grid-template-columns:repeat(2,minmax(0,300px));gap:18px}
.pair figcaption{font-size:14px;color:var(--soft);text-align:center;margin-top:6px}
ul{margin:8px 0 0;padding-left:20px;color:var(--soft);max-width:80ch}
li{margin:4px 0}
.n{display:none}body.night .n{display:block}body.night .d{display:none}
body.night .pair.n{display:grid}
@media (max-width:640px){.pair{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style></head>
<body>
<main>
<h1>Vocatio before Delphi</h1>
<p class="lead">A preview only: nothing here is in Ingenium yet. Vocatio's head now stands before Delphi, and its compass is gold. Phaistos has no Vocatio page, so this change is for Ingenium alone.</p>
<div class="bar" role="group" aria-label="Look">
<button id="bDay" aria-pressed="true">By Day</button><button id="bNight" aria-pressed="false">By Night</button>
</div>
<h2>Vocatio's head</h2>
<figure class="d"><img alt="Vocatio's head by Day: Delphi behind the words, the gold compass on the right" src=\"""" + CD + """\"></figure>
<figure class="n"><img alt="Vocatio's head by Night: Delphi under the moon, the gold compass on the right" src=\"""" + CN + """\"></figure>
<ul>
<li>No veil and no panel behind the words. By Day each word is in the darkest ink with a white halo round its letters; by Night in a light ink with a dark halo.</li>
<li>The compass stands a little further right than today, so the temple is seen whole between the words and the compass.</li>
<li>The compass still turns, its stages are still pressed, and the picture follows the theme at once.</li>
</ul>
<h2>The compass, silver before and gold now</h2>
<div class="pair d"><figure><img alt="The compass in silver, by Day, as it is today" src=\"""" + SD + """\"><figcaption>Today, in silver</figcaption></figure>
<figure><img alt="The compass in gold, by Day" src=\"""" + GD + """\"><figcaption>Now, in gold</figcaption></figure></div>
<div class="pair n"><figure><img alt="The compass in silver, by Night, as it is today" src=\"""" + SN + """\"><figcaption>Today, in silver</figcaption></figure>
<figure><img alt="The compass in gold, by Night" src=\"""" + GN + """\"><figcaption>Now, in gold</figcaption></figure></div>
<ul>
<li>Every polished part is gold: the case, its twisted rope rim, the bezel, the bow and ring, the needle's arms and the rims of the stage medallions.</li>
<li>By Day the gold is bright and warm, and the dial's pearl is warmer to match it. By Night the gold is deeper, as gold looks by lamplight, and the dial keeps its deep violet.</li>
<li>The violet enamel ring, the stage names and the medallions' violet and pearl faces are kept as they are.</li>
</ul>
<h2>Delphi</h2>
<figure class="d"><img alt="Delphi by Day under a photographed sky" src=\"""" + LD + """\"></figure>
<figure class="n"><img alt="Delphi by Night under a photographed moonlit sky" src=\"""" + LN + """\"></figure>
<ul>
<li>The Temple of Apollo on its terrace, above the polygonal wall, with the Stoa of the Athenians below it and the Altar of the Chians before its east front.</li>
<li>The Athenian Treasury on the Sacred Way, the theatre above the temple, and behind them the Phaedriades, the two great cliffs of Mount Parnassus, streaked with ochre and rust.</li>
<li>Pines, cypresses and olives on the slopes. By Day pilgrims walk the Sacred Way; by Night the altar's fire, braziers and torches are lit.</li>
<li>By Day the sky is a real photographed sky of fair-weather clouds; by Night a real photographed moonlit sky with its own moon.</li>
</ul>
<p style="color:var(--soft);margin-top:24px">The buildings and their places are drawn from general descriptions of the sanctuary: their sizes and positions are approximate, and the hillside is simplified. The skies, the rock and the trees are photographs and scans from Poly Haven (CC0).</p>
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
