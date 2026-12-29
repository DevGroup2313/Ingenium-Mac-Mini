"""The preview she sees before anything is built into an app: Concordia's head with the Forum behind its medallion, by Day and by
Night, and the whole picture alone. One file under 1 MB, opening by Day; the page has its own Day and Night look.
    python3 build_preview.py <head day.png> <head night.png> <forum day.png> <forum night.png> <out.html> [quality]"""
import base64, io, sys
from PIL import Image

hd, hn, fd, fn, out = sys.argv[1:6]
Q = int(sys.argv[6]) if len(sys.argv) > 6 else 72
def webp(path, width):
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=Q, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode(), im.width, im.height
H_D, H_N = webp(hd, 2276), webp(hn, 2276)
F_D, F_N = webp(fd, 1800), webp(fn, 1800)
page = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Concordia: the Roman Forum (preview)</title>
<style>
:root{--bg:#f6f2fb;--ink:#241a33;--soft:#5b4d70;--card:#fffdfe;--line:#ded3ec;--key:#6b46c1;--keyink:#fff}
body.night{--bg:#120c1d;--ink:#efe8fa;--soft:#b9abd0;--card:#1d1430;--line:#3a2d52;--key:#9a7be0;--keyink:#120c1d}
html,body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1180px;margin:0 auto;padding:28px max(4vw,16px) 48px}
h1{font:600 30px/1.15 Georgia,"Times New Roman",serif;margin:0 0 6px}
p.lead{margin:0 0 18px;color:var(--soft);max-width:70ch}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}
.bar button{font:600 15px/1 inherit;font-family:inherit;padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.bar button[aria-pressed="true"]{background:var(--key);color:var(--keyink);border-color:var(--key)}
.bar button:focus-visible{outline:3px solid var(--key);outline-offset:2px}
h2{font:600 19px/1.3 Georgia,serif;margin:26px 0 8px}
figure{margin:0}
img{display:block;width:100%;height:auto;border-radius:18px;border:1px solid var(--line)}
figcaption{color:var(--soft);font-size:14.5px;margin-top:8px;max-width:80ch}
ul{margin:8px 0 0;padding-left:20px;color:var(--soft);max-width:80ch}
li{margin:3px 0}
</style></head>
<body>
<main>
<h1>Concordia: the Roman Forum with the Temple of Concord</h1>
<p class="lead">A preview only. Nothing here is in Ingenium yet. The Forum is a real 3D model, built and lit in Blender, seen from the square as it may have looked about AD 200.</p>
<div class="bar" role="group" aria-label="Look">
<button id="bDay" aria-pressed="true">By Day</button><button id="bNight" aria-pressed="false">By Night</button>
</div>
<h2>In Concordia's head</h2>
<figure><img id="head" alt="Concordia's head in Ingenium with the Roman Forum behind its medallion" src="{{HD_SRC}}" width="{{HD_W}}" height="{{HD_H}}">
<figcaption id="headcap">By Day: morning sun on the marble under Ingenium's own lilac sky. A veil of the card's colour keeps every word readable.</figcaption></figure>
<h2>The whole picture</h2>
<figure><img id="forum" alt="The Roman Forum with the Temple of Concord" src="{{FD_SRC}}" width="{{FD_W}}" height="{{FD_H}}">
<figcaption>The medallion stands in front of part of the picture, so here it is whole.</figcaption></figure>
<ul>
<li>In the middle, the Temple of Concord: six Corinthian columns before a cella wider than it is deep, statues on its roof, its pediment painted as Roman temples were.</li>
<li>To its left, the Temple of Vespasian and Titus and the Temple of Saturn; in front, the Rostra with the prows of ships.</li>
<li>To its right, the Arch of Septimius Severus with its bronze chariot, then the arcades of the Basilica Aemilia.</li>
<li>Behind, the Tabularium and the Capitoline hill with the Temple of Jupiter, the Arx, cypresses and pines.</li>
<li>Sizes follow common reconstructions and are approximate.</li>
</ul>
</main>
<script>
var L={day:{head:document.getElementById("head").src,forum:document.getElementById("forum").src,cap:"By Day: morning sun on the marble under Ingenium's own lilac sky. A veil of the card's colour keeps every word readable."},
night:{head:"{{HN_SRC}}",forum:"{{FN_SRC}}",cap:"By Night: moonlit marble, bronze braziers burning on the temple stairs, Concord's door open on its lamps, under a violet sky with stars."}};
function show(k){document.body.classList.toggle("night",k==="night");document.getElementById("head").src=L[k].head;document.getElementById("forum").src=L[k].forum;
document.getElementById("headcap").textContent=L[k].cap;document.getElementById("bDay").setAttribute("aria-pressed",k==="day");document.getElementById("bNight").setAttribute("aria-pressed",k==="night");}
document.getElementById("bDay").onclick=function(){show("day")};document.getElementById("bNight").onclick=function(){show("night")};
</script>
</body></html>
"""
for key, (src, w, h) in (("HD", H_D), ("FD", F_D), ("HN", H_N), ("FN", F_N)):
    page = page.replace("{{%s_W}}" % key, str(w)).replace("{{%s_H}}" % key, str(h)).replace("{{%s_SRC}}" % key, src)
open(out, "w", encoding="utf-8").write(page)
print("preview", out, "%.0f KB" % (len(page.encode()) / 1024))
