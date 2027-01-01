"""vesta_card_live.py OUT.html [PIC.js] : Vesta's head card, live and interactive, in one file (a preview, 31 December 2026).

Her rule (31 December 2026): "I want to see the live interactive previews of them both. I am sick of you just sending still images of
something that I need to properly see live in action." So the card here runs the app's own pool: modules/r291.js whole (its water, its
stones that answer a press, its mist), on the heads' kit (modules/r290.js, whose hero draws the card) and the picture module
(modules/r471.js, or PIC.js: the whole-card scene, by Day and by Night), with Day and Night as switches. Around them, only what the page
would give: the page's own Cormorant. One file, under about 1 MB, opened in any browser. Nothing of the owner's is in it.
    python3 vesta_card_live.py OUT.html [PIC.js]"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "..", "..", "..", "build", "modules")
OUT = sys.argv[1]
PIC = sys.argv[2] if len(sys.argv) > 2 else os.path.join(MOD, "r471.js")
PAGE = os.environ.get("PAGE", os.path.join(HERE, "..", "..", "..", "..", "ingenium.html"))


def parts(path):
    s = open(path, encoding="utf-8").read()
    css = s[s.index(">", s.index("<style")) + 1:s.index("</style>")] if "<style" in s else ""
    js = s[s.index("<script>") + 8:s.rindex("</script>")] if "<script>" in s else ""
    return css, js


css290, js290 = parts(os.path.join(MOD, "r290.js"))
css290 = re.sub(r"@media \(max-width:(1180|980|760)px\)\{[^\n]*\n", "", css290)   # the card is drawn at the desk's size and scaled whole
css291, js291 = parts(os.path.join(MOD, "r291.js"))
# the app's build names the page Vesta (source/build/names.py renames the card's "Focus"): the preview does as the build does
js291 = js291.replace('K.hero({title:"Focus",eyebrow:"Focus \\u00b7 one step at a time"', 'K.hero({title:"Vesta",eyebrow:"Vesta \\u00b7 one step at a time"')
css291 = re.sub(r"@media \(max-width:(1180|980|760)px\)\{[^\n]*\n", "", css291)
cssP, jsP = parts(PIC)
pg = open(PAGE, encoding="utf-8", errors="replace").read()
i = pg.index("LX7_FONTS={")
ff = ""
for key in ("cormorant-500-normal", "cormorant-600-normal", "cormorant-700-normal", "cormorant-500-italic"):
    j = pg.index('"%s":"' % key, i) + len(key) + 4
    _, w, st = key.split("-")
    ff += '@font-face{font-family:"Home Cormorant";font-style:%s;font-weight:%s;font-display:block;src:url(%s) format("woff2")}\n' % (st, w, pg[j:pg.index('"', j)])
del pg

html = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vesta's head card, live (a preview)</title>
<style>
""" + ff + r"""
:root{--sans:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0}
body{background:#efeaf6;color:#2a2140;font-family:var(--sans);transition:background .4s ease,color .4s ease}
body[data-theme="night"]{background:#100b1c;color:#ebe5f7}
button{font:inherit;color:inherit}
.wrap{max-width:1167px;margin:22px auto 40px;padding:0 20px}
.top h1{margin:0 0 4px;font:600 28px/1.2 "Home Cormorant","Cormorant Garamond",Georgia,serif}
.top p{margin:0 0 16px;font-size:13.5px;line-height:1.55;opacity:.84;max-width:1000px}
.stagebox{position:relative;width:100%}
.stage{position:absolute;left:0;top:0;width:1127px;height:478px;transform-origin:0 0}
#page-focus{position:relative;width:1127px}
#page-focus > .lede{display:none}
.panel{margin-top:16px;display:grid;grid-template-columns:auto 1fr;gap:12px 16px;align-items:center;font-size:13.5px}
.panel .lab{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:10.5px;opacity:.7}
.keys{display:flex;flex-wrap:wrap;gap:8px}
.keys button{appearance:none;-webkit-appearance:none;border:1px solid rgba(110,80,180,.28);background:#fff;color:#2a2140;border-radius:999px;padding:8px 15px;
  font:600 13px/1 var(--sans);cursor:pointer;box-shadow:0 1px 0 #fff inset,0 2px 5px rgba(60,40,110,.12)}
.keys button[aria-pressed="true"]{background:linear-gradient(180deg,#7a52d0,#5f39b4);color:#fff;border-color:transparent}
body[data-theme="night"] .keys button{background:#231c33;color:#ebe5f7;border-color:rgba(205,184,246,.25)}
body[data-theme="night"] .keys button[aria-pressed="true"]{background:linear-gradient(180deg,#7a52d0,#5f39b4);color:#fff}
.foot{margin:14px 0 0;font-size:12.5px;line-height:1.55;opacity:.78;max-width:1000px}
</style>
<style id="r290-css">""" + css290 + r"""</style>
<style id="r291-css">""" + css291 + r"""</style>
<style id="r471-css">""" + cssP + r"""</style>
</head>
<body data-theme="day">
<script>(function(){var t=(location.hash.match(/theme=(\w+)/)||[])[1];document.body.setAttribute("data-theme",t==="night"?"night":"day");})();</script>
<div class="wrap">
  <div class="top"><h1>Vesta's head card, live: the temple across its still lake</h1>
  <p>The app's own pool, running as it does in Ingenium: the water ripples and mirrors the scene, the five stepping stones stand in it, and a
  stone answers when you press it. The scene runs clear across the whole card, with no fade or shading behind the words.</p></div>
  <div class="stagebox" id="stagebox"><div class="stage" id="stage">
    <main id="main"><div id="page-focus" class="section active"><p class="lede">Support that fits how you work: one step at a time, time you can see, a calm screen when you need it, and clear words. Change any of it, or switch it off, here or in Settings, under Support.</p></div>
      <div id="page-career" class="section"></div><div id="page-lector" class="section"></div></main>
  </div></div>
  <div class="panel"><span class="lab">Light</span><div class="keys" id="kTheme"><button data-v="day">Day</button><button data-v="night">Night</button></div></div>
  <p class="foot">Press a stone in the water and the water answers, a little differently each time. Switch between Day and Night above.</p>
</div>
<script>window.saveState=function(){};</script>
<script>
""" + js290 + r"""
</script>
<script>
""" + js291 + r"""
</script>
<script>
""" + jsP + r"""
</script>
<script>
(function(){
  var W=window,D=document,box=D.getElementById("stagebox"),st=D.getElementById("stage");
  function fit(){var w=box.clientWidth,k=Math.min(1,w/1127);st.style.transform="scale("+k+")";box.style.height=Math.ceil(478*k)+"px";try{if(W.IngStones&&IngStones.kick)IngStones.kick();}catch(x){}}
  W.addEventListener("resize",fit);fit();
  function mark(v){[].forEach.call(D.querySelectorAll("#kTheme button"),function(b){b.setAttribute("aria-pressed",b.getAttribute("data-v")===v?"true":"false");});}
  mark(D.body.getAttribute("data-theme"));
  D.getElementById("kTheme").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var v=b.getAttribute("data-v");D.body.setAttribute("data-theme",v);mark(v);
    try{history.replaceState(null,"","#theme="+v);}catch(x){}});
  setTimeout(function(){try{if(W.IngStones)IngStones.on();}catch(x){}},60);
})();
</script>
</body></html>
"""
open(OUT, "w", encoding="utf-8").write(html)
print("vesta_card_live.py:", OUT, round(len(html.encode("utf-8")) / 1e6, 3), "MB")
