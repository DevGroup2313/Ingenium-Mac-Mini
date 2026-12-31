"""vocatio_live.py OUT.html [LAND.js] : Vocatio's head card, live and interactive, in one file (a preview, 31 December 2026).

Her rule (31 December 2026): "I want to see the live interactive previews of them both. I am sick of you just sending still images of
something that I need to properly see live in action." So the card here runs the app's own compass: modules/r290.js whole (its painting,
its sway, its lean toward the pointer, its turn when a stage is pressed), on the app's own landscape module (modules/r470.js, or LAND.js),
with Day and Night and the compass's finishes as switches. Around them, only what the page would give: Home's seal at the heart (a picture
of it, taken from the page), the Career Studio's stages (an invented person: Rosalind Okafor), the page's own Cormorant. One file, under
1 MB, opened in any browser. Nothing of the owner's is in it.
    python3 vocatio_live.py OUT.html [LAND.js]     (run from this folder; the seal pictures in SEALS, default the scratch folder)"""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "..", "..", "build", "modules")
OUT = sys.argv[1]
LAND = sys.argv[2] if len(sys.argv) > 2 else os.path.join(MOD, "r470.js")
SEALS = os.environ.get("SEALS", "/tmp/claude-0/-home-user-Carpe-Diem-Gift/f64f15f9-a17b-5c43-ba45-c59f8db15518/scratchpad/vlive")
PAGE = os.environ.get("PAGE", os.path.join(HERE, "..", "..", "..", "ingenium.html"))

r290 = open(os.path.join(MOD, "r290.js"), encoding="utf-8").read()
css290 = r290[r290.index(">") + 1:r290.index("</style>")]
# the page's narrow-window rules scale the compass down and hide it below 760 points: the card here is always drawn at the desk's size
# and scaled as a whole to the window, so those rules are left out
css290 = re.sub(r"@media \(max-width:(1180|980|760)px\)\{[^\n]*\n", "", css290)
js290 = r290[r290.index("<script>") + 8:r290.rindex("</script>")]
land = open(LAND, encoding="utf-8").read()
css_land = land[land.index(">") + 1:land.index("</style>")] if "<style" in land else ""
# the module's rule for wide windows (the compass at the card's right) holds at every size here: the card is drawn at the desk's size
css_land = re.sub(r"@media \(min-width:1181px\)\{(.*?\})\}", r"\1", css_land, flags=re.S)

# the page's own Cormorant (its subsets, as the page carries them)
pg = open(PAGE, encoding="utf-8", errors="replace").read()
i = pg.index("LX7_FONTS={")
fonts = {}
for key in ("cormorant-500-normal", "cormorant-600-normal", "cormorant-700-normal", "cormorant-500-italic"):
    j = pg.index('"%s":"' % key, i) + len(key) + 4
    fonts[key] = pg[j:pg.index('"', j)]
del pg
ff = "".join('@font-face{font-family:"Home Cormorant";font-style:%s;font-weight:%s;font-display:block;src:url(%s) format("woff2")}\n'
             % (k.split("-")[2], k.split("-")[1], v) for k, v in fonts.items())


def b64(p, kind="png"):
    return "data:image/%s;base64,%s" % (kind, base64.b64encode(open(p, "rb").read()).decode())


SEAL_D, SEAL_N = b64(os.path.join(SEALS, "seal_day.png")), b64(os.path.join(SEALS, "seal_night.png"))

html = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vocatio's head card: the road ahead and the compass in the instruments' gold, live (a preview)</title>
<script>(function(){var h=location.hash,f=(h.match(/finish=(\w+)/)||[])[1],t=(h.match(/theme=(\w+)/)||[])[1];window.ING_VC_FINISH=f||"ivory";window.__pvTheme=t==="night"?"night":"day";})();</script>
<style>
""" + ff + r"""
:root{--sans:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0}
body{background:#efeaf6;color:#2a2140;font-family:var(--sans);transition:background .4s ease,color .4s ease}
body[data-theme="night"]{background:#100b1c;color:#ebe5f7}
button,select{font:inherit;color:inherit}
.wrap{max-width:1167px;margin:22px auto 40px;padding:0 20px}
.top h1{margin:0 0 4px;font:600 28px/1.2 "Home Cormorant","Cormorant Garamond",Georgia,serif}
.top p{margin:0 0 16px;font-size:13.5px;line-height:1.55;opacity:.84;max-width:1000px}
.stagebox{position:relative;width:100%}
.stage{position:absolute;left:0;top:0;width:1127px;height:478px;transform-origin:0 0}
#page-career{position:relative;width:1127px}
#cs{display:none}
.skh-keys .c-who select{appearance:none;-webkit-appearance:none;height:36px;padding:0 34px 0 13px;border-radius:10px;border:1px solid rgba(110,80,180,.16);
  background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%236a3fb5' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E") no-repeat right 11px center/13px;
  font:500 14px/1 var(--sans);color:#221a2e;box-shadow:0 1px 0 #fff inset,0 2px 7px rgba(60,40,110,.16);cursor:pointer}
body[data-theme="night"] .skh-keys .c-who select{background-color:#2a2238;color:#ebe5f7;border-color:rgba(205,184,246,.22);box-shadow:0 2px 8px rgba(0,0,0,.5)}
.skv-key .isl{position:absolute;left:0;top:0;width:var(--S,54px);height:var(--S,54px);display:block;pointer-events:none}
.skv-key .isl img{position:absolute;left:-1px;top:-1px;width:calc(100% + 2px);height:calc(100% + 2px)}
body[data-theme="night"] .skv-key .isl .sd,body:not([data-theme="night"]) .skv-key .isl .sn{display:none}
.panel{margin-top:16px;display:grid;grid-template-columns:auto 1fr;gap:12px 16px;align-items:center;font-size:13.5px}
.panel .lab{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:10.5px;opacity:.7}
.keys{display:flex;flex-wrap:wrap;gap:8px}
.keys button{appearance:none;-webkit-appearance:none;border:1px solid rgba(110,80,180,.28);background:#fff;color:#2a2140;border-radius:999px;padding:8px 15px;
  font:600 13px/1 var(--sans);cursor:pointer;box-shadow:0 1px 0 #fff inset,0 2px 5px rgba(60,40,110,.12)}
.keys button[aria-pressed="true"]{background:linear-gradient(180deg,#7a52d0,#5f39b4);color:#fff;border-color:transparent}
body[data-theme="night"] .keys button{background:#231c33;color:#ebe5f7;border-color:rgba(205,184,246,.25)}
body[data-theme="night"] .keys button[aria-pressed="true"]{background:linear-gradient(180deg,#7a52d0,#5f39b4);color:#fff}
.keys small{font-weight:500;opacity:.8}
.foot{margin:14px 0 0;font-size:12.5px;line-height:1.55;opacity:.78;max-width:1000px}
</style>
<style id="r290-css">""" + css290 + r"""</style>
<style id="land-css">""" + css_land + r"""</style>
</head>
<body data-theme="day">
<script>document.body.setAttribute("data-theme",window.__pvTheme);</script>
<div class="wrap">
  <div class="top"><h1>Vocatio's head card, live: the road ahead, and the compass in the instruments' own gold</h1>
  <p>A new landscape for Vocatio, the compass of your path: you stand on a gravel road at a crossroads, a wooden signpost pointing three ways,
  and the road runs on between cypresses, through fields and olive groves, past farmhouses, to a town of learning on its hill, its domed hall
  and bell tower inside its walls. By Day under a real photographed sky; by Night under the moon, the town's windows and the road's lanterns
  lit. The compass is the app's own, running as in Ingenium (it sways, leans toward your pointer, and turns when you press a stage), in the
  gold you chose; the switches show where that gold can go. The profile shows an invented person.</p></div>
  <div class="stagebox" id="stagebox"><div class="stage" id="stage">
    <main id="main">
      <div id="page-career" class="section active"><div id="cs"><div class="c-head"><p>Your profile, the posts, programmes and grants you are weighing, and what you send. Everything stays on this device.</p></div>
        <div class="c-who"><span>Profile</span><select aria-label="Profile"><option>Rosalind Okafor</option></select></div></div></div>
      <div id="page-lector" class="section"></div>
    </main>
  </div></div>
  <div class="panel">
    <span class="lab">Light</span><div class="keys" id="kTheme"><button data-v="day">Day</button><button data-v="night">Night</button></div>
    <span class="lab">The gold</span><div class="keys" id="kFin">
      <button data-v="ivory">Ivory chapter ring <small>(recommended)</small></button>
      <button data-v="violet">Violet bezel</button>
      <button data-v="both">Violet bezel and ivory ring</button>
      <button data-v="gold">Gold everywhere <small>(as you saw it)</small></button></div>
    <span class="lab">Stage</span><div class="keys" id="kStage"></div>
  </div>
  <p class="foot">Press a medallion on the compass, or a stage above, and the compass turns to it. Point at the compass and it leans toward you.
  My recommendation is the ivory chapter ring: the broad ring with the ticks and the medallions takes the dial's own pearl (by Night, the dial's
  deep violet), so the gold stays on the case, the twisted rope, the beads, the bow, the collar and the rose's points: about half the gold
  there was, and lighter. The violet bezel alternates gold and violet from the rim inwards instead; both together leaves the gold as a fine trim.
  Changing the gold reloads the card for a moment.</p>
</div>
<div id="introSeal" hidden><div class="isl"><img class="sd" alt="" src='""" + SEAL_D + r"""'><img class="sn" alt="" src='""" + SEAL_N + r"""'></div></div>
<script>
(function(){
  var MS={step:"want"},S={profile:{name:"Rosalind Okafor"},ui:{room:"mentor",show:"work"}};
  var STEPS=[["have","What you have"],["record","Your record"],["want","What you want"],["where","Where you could go"],["week","This week"]];
  window.ING_COMPASS=true;
  window.saveState=function(){};
  window.IngCareer={state:function(){return S;},render:function(){},
    mentor:{steps:STEPS,next:function(){return "want";},done:function(k){return k==="have"||k==="record";},state:function(){return MS;}}};
  window.__pvMS=MS;window.__pvSteps=STEPS;
})();
</script>
<script>
""" + js290 + r"""
</script>
<script>
(function(){
  var W=window,D=document,box=D.getElementById("stagebox"),st=D.getElementById("stage");
  function fit(){var w=box.clientWidth,k=Math.min(1,w/1127);st.style.transform="scale("+k+")";box.style.height=Math.ceil(478*k)+"px";}
  W.addEventListener("resize",fit);fit();
  function mark(id,v){[].forEach.call(D.querySelectorAll("#"+id+" button"),function(b){b.setAttribute("aria-pressed",b.getAttribute("data-v")===v?"true":"false");});}
  function hash(){location.hash="finish="+W.ING_VC_FINISH+"&theme="+D.body.getAttribute("data-theme");}
  mark("kTheme",D.body.getAttribute("data-theme"));mark("kFin",W.ING_VC_FINISH);
  D.getElementById("kTheme").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;D.body.setAttribute("data-theme",b.getAttribute("data-v"));mark("kTheme",b.getAttribute("data-v"));
    try{history.replaceState(null,"","#finish="+W.ING_VC_FINISH+"&theme="+b.getAttribute("data-v"));}catch(x){}});
  D.getElementById("kFin").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var v=b.getAttribute("data-v");if(v===W.ING_VC_FINISH)return;
    location.hash="finish="+v+"&theme="+D.body.getAttribute("data-theme");location.reload();});
  var ks=D.getElementById("kStage");
  W.__pvSteps.forEach(function(s,i){var b=D.createElement("button");b.setAttribute("data-v",s[0]);b.textContent=["I","II","III","IV","V"][i]+" \u00b7 "+s[1];ks.appendChild(b);});
  function markStage(){mark("kStage",W.__pvMS.step);}
  markStage();
  ks.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;W.__pvMS.step=b.getAttribute("data-v");try{W.IngCareer.render();}catch(x){}markStage();});
  var r0=W.IngCareer.render;W.IngCareer.render=function(){var r=r0.apply(this,arguments);markStage();return r;};
  try{W.IngStudios.compassOn();}catch(x){}
  /* the medallions' numerals are drawn in the page's Cormorant: once it is in, the compass is drawn again */
  try{if(D.fonts&&D.fonts.load)Promise.all([D.fonts.load('700 40px "Home Cormorant"'),D.fonts.load('600 48px "Home Cormorant"'),D.fonts.load('italic 500 15px "Home Cormorant"')]).then(function(){try{W.IngStudios.repaint();}catch(x){}});}catch(x){}
})();
</script>
</body></html>
"""
open(OUT, "w", encoding="utf-8").write(html)
print("vocatio_live.py:", OUT, round(len(html.encode("utf-8")) / 1e6, 3), "MB")
