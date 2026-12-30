"""The preview of Mentes before Alexandria: one file under 1 MB, opening by Day, the page itself with its own Day and Night look.
    python3 build_preview_mentes.py <card day> <card night> <gold card day> <gold card night> <land day> <land night> <out.html> [quality] [concordia night]"""
import base64, io, sys
from PIL import Image

cd, cn, gd, gn, ld, ln, out = sys.argv[1:8]
Q = int(sys.argv[8]) if len(sys.argv) > 8 else 72
CON = sys.argv[9] if len(sys.argv) > 9 else None
def webp(path, width):
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=Q, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode(), im.width, im.height
IM = {"CD": webp(cd, 1180), "CN": webp(cn, 1180), "GD": webp(gd, 1180), "GN": webp(gn, 1180), "LD": webp(ld, 1180), "LN": webp(ln, 1180)}
if CON:
    IM["KN"] = webp(CON, 1180)
page = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mentes before Alexandria (preview)</title>
<style>
:root{--bg:#f6f2fb;--ink:#241a33;--soft:#56486b;--card:#fffdfe;--line:#ded3ec;--key:#6b46c1;--keyink:#fff}
body.night{--bg:#120c1d;--ink:#efe8fa;--soft:#bcaed3;--card:#1d1430;--line:#3a2d52;--key:#9a7be0;--keyink:#120c1d}
html,body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1180px;margin:0 auto;padding:28px max(4vw,16px) 48px}
h1{font:600 30px/1.15 Georgia,"Times New Roman",serif;margin:0 0 6px}
p.lead{margin:0 0 18px;color:var(--soft);max-width:72ch}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}
.bar button{font:600 15px/1 inherit;font-family:inherit;padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.bar button[aria-pressed="true"]{background:var(--key);color:var(--keyink);border-color:var(--key)}
.bar button:focus-visible{outline:3px solid var(--key);outline-offset:2px}
h2{font:600 19px/1.3 Georgia,serif;margin:26px 0 8px}
figure{margin:0}
img{display:block;width:100%;height:auto;border-radius:18px;border:1px solid var(--line)}
figcaption{color:var(--soft);font-size:14.5px;margin-top:8px;max-width:82ch}
ul{margin:8px 0 0;padding-left:20px;color:var(--soft);max-width:82ch}
li{margin:4px 0}
b{color:var(--ink)}
</style></head>
<body>
<main>
<h1>Mentes before Alexandria</h1>
<p class="lead">A preview only: nothing here is in Ingenium yet. The Library of Alexandria and its lighthouse, built in Blender, stand behind Mentes's head. The turret is shown twice: in its silver as it is now, and in gold, as Concordia's movement now is.</p>
<div class="bar" role="group" aria-label="Look">
<button id="bDay" aria-pressed="true">By Day</button><button id="bNight" aria-pressed="false">By Night</button>
</div>
<h2>Mentes's head, the turret in silver (as it is now)</h2>
<figure><img id="cs" alt="Mentes's head in Ingenium: the Library's temple front and the Pharos between the words and the silver turret" src="{{CD_SRC}}" width="{{CD_W}}" height="{{CD_H}}">
<figcaption id="cap">By Day: the Library's temple front on its quay and the Pharos across the harbour, under a real photographed sky softened to Ingenium's pastel. The words stand on the open sky with a soft halo round the letters. No veil, no shading.</figcaption></figure>
<h2>The same head, the turret in gold</h2>
<figure><img id="cg" alt="Mentes's head with the turret in gold" src="{{GD_SRC}}" width="{{GD_W}}" height="{{GD_H}}"></figure>
<h2>Alexandria, seen whole</h2>
<figure><img id="land" alt="The Great Harbour of Alexandria: the city and the Serapeum on the left, the Library on its quay, the Pharos on its island, ships on the water" src="{{LD_SRC}}" width="{{LD_W}}" height="{{LD_H}}">
<figcaption>The whole picture behind the card. On the card, the words, the engine's panel and the turret cover its left and right; the Library and the Pharos stand in the open part between them.</figcaption></figure>
{{CONCORDIA}}<h2>What it shows</h2>
<ul>
<li><b>The Pharos.</b> Its three stages: square and strongly battered, eight-sided, round with its lantern and fire, a gilt god on top. The stone is laid in great blocks, broken by moulded bands, with few windows. Bronze Tritons stand at its corners, on a walled court with towers at the island's tip.</li>
<li><b>The Library.</b> The Museion's Ionic temple front on its quay, between two-storey colonnades, with statues on their bases and two red granite obelisks. Palms and people stand on the quay.</li>
<li><b>The harbour.</b> Merchant ships at anchor and at the quays, one coming in under sail, a galley with its oars out, rowing boats. Each hull is shaped, with its painted band, mast, yard and stays. The water mirrors the real sky.</li>
<li><b>The city.</b> Whitewashed houses with flat roofs and tiled ones, the Serapeum on its height, cypresses and palms, the island's shore of tumbled stone.</li>
<li><b>The skies.</b> By Day a real photographed sky of fair-weather clouds, softened to Ingenium's pastel. By Night a real photographed moonlit sky with its clouds. The lighthouse's fire, the Library's porch, the windows and the quays' torches are laid on the water.</li>
<li><b>The moon.</b> The night photograph's own moon was blown out by its long exposure into a white blur, which made it look smudged. It is taken away, and the Moon itself stands in its place: a full moon made from NASA's photographic map of the Moon (the Lunar Reconnaissance Orbiter's camera), its dark seas and bright craters crisp, with a soft glow round it.</li>
<li><b>The card.</b> No veil and no shading of any kind. The turret stands a little smaller and further right, so the Pharos is seen clear. The engine's panel stays as it is.</li>
<li><b>Honest note.</b> This is a reconstruction. The places are drawn closer together than they stood, and the shapes follow common reconstructions; little of this city survives.</li>
</ul>
</main>
<script>
var L={day:{cs:"{{CD_SRC}}",cg:"{{GD_SRC}}",land:"{{LD_SRC}}",
cap:"By Day: the Library's temple front on its quay and the Pharos across the harbour, under a real photographed sky softened to Ingenium's pastel. The words stand on the open sky with a soft halo round the letters. No veil, no shading."},
night:{cs:"{{CN_SRC}}",cg:"{{GN_SRC}}",land:"{{LN_SRC}}",
cap:"By Night: a real photographed moonlit sky with its clouds and the moon. The lighthouse's fire burns, the Library's porch and the windows are lit, and their lights lie on the water. A dark halo round the letters keeps every line clear."}};
function show(k){document.body.classList.toggle("night",k==="night");["cs","cg","land"].forEach(function(i){document.getElementById(i).src=L[k][i];});
document.getElementById("cap").textContent=L[k].cap;document.getElementById("bDay").setAttribute("aria-pressed",k==="day");document.getElementById("bNight").setAttribute("aria-pressed",k==="night");}
document.getElementById("bDay").onclick=function(){show("day")};document.getElementById("bNight").onclick=function(){show("night")};
</script>
</body></html>
"""
CONH = ""
if CON:
    CONH = ('<h2>Concordia by Night, its moon set right the same way</h2><figure><img alt="Concordia\'s head by Night with a crisp full moon over the Roman Forum" src="{{KN_SRC}}" width="{{KN_W}}" height="{{KN_H}}">'
            '<figcaption>Concordia\'s Night as it is in the app had the same smudged moon. This is its correction, ready for the next release of Ingenium.</figcaption></figure>')
page = page.replace("{{CONCORDIA}}", CONH)
for key, (src, w, h) in IM.items():
    page = page.replace("{{%s_W}}" % key, str(w)).replace("{{%s_H}}" % key, str(h)).replace("{{%s_SRC}}" % key, src)
open(out, "w", encoding="utf-8").write(page)
print("preview", out, "%.0f KB" % (len(page.encode()) / 1024))
