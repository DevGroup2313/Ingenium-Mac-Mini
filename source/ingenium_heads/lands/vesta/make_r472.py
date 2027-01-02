"""make_r472.py GOLD_DIR SILVER_DIR FLAME_DIR OUT.js [HOURGLASS_DIR] : Vesta's instruments beside the pool: the lamp with a real flame,
the abacus, and the hourglass (Ingenium 9.18, 1 January 2027).

Her words (1 January 2027): "The Vesta page is far too plain and must also be included" (31 December); of the options: "The instruments are
all in silver for the Vesta page and are moving way too fast"; "The fire for the Vesta flame does not look right. I want it to look like real
fire"; "The flame still looks fake and synthetic, it does not look realistic in the slightest"; and of live previews 32 and 34: "I approve of
all of the previews, please build them into the app". And: "I want all of the 3D instruments to be interactive and clickable everywhere and
animated and responsive to clicks and hovers."
GOLD_DIR and SILVER_DIR: the renders of vesta_gold.py (flame_warm_<look>/ and abacus_<look>/, each with meta.json), in the one gold and in
silver. FLAME_DIR: flame_a.png and flame_b.png from cut_flame.py (two photographs of a real candle flame by NASA's Glenn Research Center,
GRC-1998-C-00485 and -00486; NASA's pictures are in the public domain).
HOURGLASS_DIR: the renders of hourglass_real.py (see README.md): base_gold_<look>/ and base_silverR_<look>/ (the whole instrument, the
glass empty), <look>_purple/ and <look>/ (the sand's moments through the glass, purple and natural, each with meta_states.json). Her words:
"The sand from the hourglass and the hourglass 3D instrument itself looks fake and not realistic at all"; then "I want you to make the sand
inside of the hourglass purple, and make it the default look but keep the natural sand colour look as an alternate option for me to choose
from. The hourglass only looks good in gold, it looks too pale and faded in silver"; and of live previews 37 and 37b: "I approve of the
Vesta hourglass previews, please build them all into the app". Without HOURGLASS_DIR the module is made as before, lamp and abacus only.
The choice is kept with the app's choices (state.vestaInst) and on the device (localStorage "ing-vesta-inst"); the pool stays the first
choice. The Gold and Silver choice is the app's one (window.IngMetal, the event "ing-metal")."""
import base64, io, json, os, sys
import numpy as np
from PIL import Image
G, SV, FL, OUT = sys.argv[1:5]
HGD = sys.argv[5] if len(sys.argv) > 5 else None
IMS, Q = float(os.environ.get('IMS', '0.8')), int(os.environ.get('VQ', '84'))
def uri(im, q=Q):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6, alpha_quality=90); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
def trim(im, pad=4):
    a = np.asarray(im)[..., 3]; ys, xs = np.nonzero(a > 2)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(im.size[0], xs.max() + pad + 1), min(im.size[1], ys.max() + pad + 1)
    return im.crop((x0, y0, x1, y1)), [int(x0), int(y0)]
def layer(d, tag, m, pad=3):
    im = Image.open(os.path.join(d, tag + '.png')).convert('RGBA'); b = m['layers'][tag]; t, (ox, oy) = trim(im, pad)
    sm = t.resize((max(1, round(t.size[0] * IMS)), max(1, round(t.size[1] * IMS))), Image.LANCZOS)
    return {'src': uri(sm), 'x': b[0] + ox, 'y': b[1] + oy, 'w': t.size[0], 'h': t.size[1]}
D = {'img': {}, 'meta': {}}
for metal, d0 in (('gold', G), ('silver', SV)):
    D['img'][metal] = {}
    for look in ('day', 'night'):
        o = D['img'][metal][look] = {}
        d = os.path.join(d0, 'flame_warm_%s' % look); m = json.load(open(os.path.join(d, 'meta.json')))
        o['lamp'] = layer(d, 'base', m); D['meta']['lamp'] = {'wick': m['wick'], 'tip': m['tip']}
        d = os.path.join(d0, 'abacus_%s' % look); m = json.load(open(os.path.join(d, 'meta.json')))
        for t in ('base', 'b0', 'b1', 's0', 's1'): o['abacus_' + t] = layer(d, t, m, 2)
        D['meta']['abacus'] = {k: m[k] for k in ('bead0', 'bead1', 'stone0', 'stone1')}
fa, fb = Image.open(os.path.join(FL, 'flame_a.png')).convert('RGB'), Image.open(os.path.join(FL, 'flame_b.png')).convert('RGB')
FW, FH = fa.size; k = FW / 128.0; ROOT = [70 * k, 396 * k]; TIPY = 20 * k
D['fl'] = {'a': uri(fa, 92), 'b': uri(fb, 92), 'w': FW, 'h': FH, 'root': ROOT, 'tip': TIPY}
wk, tp = D['meta']['lamp']['wick'], D['meta']['lamp']['tip']; LEN = (wk[1] - tp[1]) * 1.22; D['len'] = LEN; D['drop'] = 9.0
sc = LEN / (ROOT[1] - TIPY)
def view(boxes):
    x0, y0, x1, y1 = min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes); side = max(x1 - x0, y1 - y0) * 1.06
    return [round((x0 + x1) / 2 - side / 2, 1), round(y1 + 0.03 * side - side, 1), round(side, 1)]
def box(L): return [L['x'], L['y'], L['x'] + L['w'], L['y'] + L['h']]
fb_ = [wk[0] - (ROOT[0] + 40 * k) * sc, wk[1] + D['drop'] - (ROOT[1] + 0.34 * FH) * sc, wk[0] + (FW - ROOT[0] + 40 * k) * sc, wk[1] + 10]
D['view'] = {'lamp': view([fb_] + [box(D['img'][m][l]['lamp']) for m in D['img'] for l in ('day', 'night')]),
             'abacus': view([box(D['img'][m][l]['abacus_base']) for m in D['img'] for l in ('day', 'night')])}
# ---------- the hourglass: its whole in gold and in silver, its sand's moments (purple and natural) laid over it, by Day and by Night
if HGD:
    HGN, HGT = int(os.environ.get('HG_N', '16')), float(os.environ.get('HGT', '0.035'))
    H = {'base': {}, 'sand': {'purple': {}, 'natural': {}}, 'meta': {}}
    def small(t): return t.resize((max(1, round(t.size[0] * IMS)), max(1, round(t.size[1] * IMS))), Image.LANCZOS)
    for metal, sub in (('gold', 'base_gold_%s'), ('silver', 'base_silverR_%s')):
        H['base'][metal] = {}
        for look in ('day', 'night'):
            t, (ox, oy) = trim(Image.open(os.path.join(HGD, sub % look, 'base.png')).convert('RGBA'), 3)
            H['base'][metal][look] = {'src': uri(small(t)), 'x': ox, 'y': oy, 'w': t.size[0], 'h': t.size[1]}
    for sandcol, suffix in (('purple', '_purple'), ('natural', '')):
        for look in ('day', 'night'):
            SD = os.path.join(HGD, look + suffix); m = json.load(open(os.path.join(SD, 'meta_states.json'))); gx, gy = m['glass'][0], m['glass'][1]
            emp = np.asarray(Image.open(os.path.join(SD, 'empty.png')).convert('RGBA')).astype(np.float32) / 255; pe = emp[..., :3] * emp[..., 3:]
            NS = len(m['states']); PICK = sorted(set(round(j * (NS - 1) / (HGN - 1)) for j in range(HGN))); L = []
            for i in PICK:        # the sand alone: where the moment differs from the empty glass, softly edged
                a = np.asarray(Image.open(os.path.join(SD, 's%02d.png' % i)).convert('RGBA')).astype(np.float32) / 255
                pa = a[..., :3] * a[..., 3:]; dif = np.maximum(np.abs(pa - pe).max(-1), np.abs(a[..., 3] - emp[..., 3]))
                k_ = np.clip((dif - HGT) / 0.04, 0, 1); k_ = k_ * k_ * (3 - 2 * k_)
                from PIL import ImageFilter
                km = Image.fromarray((k_ * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.7)); k_ = np.asarray(km).astype(np.float32) / 255
                o_ = a.copy(); o_[..., 3] = a[..., 3] * k_; im_ = Image.fromarray((o_ * 255).astype(np.uint8)); bb = im_.getbbox()
                if not bb: L.append(None); continue
                t = im_.crop((max(0, bb[0] - 2), max(0, bb[1] - 2), min(im_.size[0], bb[2] + 2), min(im_.size[1], bb[3] + 2)))
                L.append({'src': uri(small(t)), 'x': gx + max(0, bb[0] - 2), 'y': gy + max(0, bb[1] - 2), 'w': t.size[0], 'h': t.size[1]})
            H['sand'][sandcol][look] = L
            H['meta'][look] = {'neck': m['neck'], 'neck_top': m['neck_top'], 'floor': m['floor'], 'apex': [m['states'][i]['apex'] for i in PICK]}
    D['hg'] = H; D['view']['hourglass'] = view([box(B) for mm in H['base'].values() for B in mm.values()])
D['words'] = {
  'title': {'en': "Vesta's instrument", 'fr': "L\u2019instrument de Vesta", 'ht': "Enstriman Vesta", 'es': "El instrumento de Vesta", 'pt': "O instrumento de Vesta",
            'it': "Lo strumento di Vesta", 'nl': "Het instrument van Vesta", 'de': "Vestas Instrument"},
  'hint': {'en': "Press one to set it on this card. It is kept for next time.", 'fr': "Appuyez sur l\u2019un pour le placer sur cette carte. Il est gard\u00e9 pour la prochaine fois.",
           'ht': "Peze youn pou mete l sou kat sa a. Li rete pou pwochen fwa.", 'es': "Pulsa uno para ponerlo en esta tarjeta. Se guarda para la pr\u00f3xima vez.",
           'pt': "Toque em um para coloc\u00e1-lo neste cart\u00e3o. Fica guardado para a pr\u00f3xima vez.", 'it': "Premine uno per metterlo su questa scheda. Resta per la prossima volta.",
           'nl': "Druk op een om het op deze kaart te zetten. Het blijft bewaard voor de volgende keer.", 'de': "Dr\u00fcck eines, um es auf diese Karte zu setzen. Es bleibt f\u00fcr das n\u00e4chste Mal."},
  'pool': {'en': ["The pool of stones", "Stepping stones across still water: the day's steps, one at a time."],
           'fr': ["Le bassin de pierres", "Des pierres de gu\u00e9 sur l\u2019eau calme\u00a0: les \u00e9tapes du jour, une \u00e0 une."],
           'ht': ["Basen w\u00f2ch yo", "W\u00f2ch pou trav\u00e8se sou dlo kalm: etap jounen an, youn apre l\u00f2t."],
           'es': ["El estanque de piedras", "Piedras para cruzar el agua quieta: los pasos del d\u00eda, uno a uno."],
           'pt': ["O lago de pedras", "Pedras para atravessar a \u00e1gua parada: os passos do dia, um de cada vez."],
           'it': ["Lo stagno di pietre", "Pietre da guado sull\u2019acqua ferma: i passi del giorno, uno alla volta."],
           'nl': ["De vijver met stenen", "Stapstenen over stil water: de stappen van de dag, \u00e9\u00e9n voor \u00e9\u00e9n."],
           'de': ["Der Teich mit Steinen", "Trittsteine \u00fcber stillem Wasser: die Schritte des Tages, einer nach dem anderen."]},
  'lamp': {'en': ["Vesta's flame", "An oil lamp with a real flame; press it and a breath of air makes it leap."],
           'fr': ["La flamme de Vesta", "Une lampe \u00e0 huile avec une vraie flamme\u00a0; appuyez et un souffle d\u2019air la fait bondir."],
           'ht': ["Flanm Vesta", "Yon lanp lwil ak yon vr\u00e8 flanm; peze l epi yon ti van f\u00e8 l sote."],
           'es': ["La llama de Vesta", "Una l\u00e1mpara de aceite con una llama real; p\u00falsala y un soplo de aire la hace saltar."],
           'pt': ["A chama de Vesta", "Uma lamparina a \u00f3leo com uma chama real; toque e um sopro de ar a faz saltar."],
           'it': ["La fiamma di Vesta", "Una lucerna a olio con una fiamma vera; premila e un soffio d\u2019aria la fa guizzare."],
           'nl': ["De vlam van Vesta", "Een olielamp met een echte vlam; druk erop en een zuchtje wind laat haar opspringen."],
           'de': ["Vestas Flamme", "Eine \u00d6llampe mit einer echten Flamme; dr\u00fcck sie, und ein Lufthauch l\u00e4sst sie auflodern."]},
  'abacus': {'en': ["The abacus", "A step done: the bead in hand slides across, and the next is lit."],
             'fr': ["L\u2019abaque", "Une \u00e9tape faite\u00a0: la perle en main glisse, et la suivante s\u2019allume."],
             'ht': ["Abak la", "Yon etap fini: grenn ki nan men an glise, epi pwochen an limen."],
             'es': ["El \u00e1baco", "Un paso hecho: la cuenta en la mano se desliza y se enciende la siguiente."],
             'pt': ["O \u00e1baco", "Um passo feito: a conta na m\u00e3o desliza, e a pr\u00f3xima se acende."],
             'it': ["L\u2019abaco", "Un passo fatto: la perla in mano scivola, e la successiva si accende."],
             'nl': ["Het telraam", "Een stap gedaan: de kraal in de hand schuift op, en de volgende licht op."],
             'de': ["Der Abakus", "Ein Schritt getan: die Perle in der Hand gleitet hin\u00fcber, und die n\u00e4chste leuchtet auf."]},
  'hourglass': {'en': ["The hourglass", "Time you can see: the sand runs through the glass for about a minute; press it to turn it."],
                'fr': ["Le sablier", "Le temps qu\u2019on voit\u00a0: le sable coule dans le verre pendant une minute environ\u00a0; appuyez pour le retourner."],
                'ht': ["Sabliye a", "Tan ou ka w\u00e8: sab la koule nan v\u00e8 a pandan apeprè yon minit; peze l pou vire l."],
                'es': ["El reloj de arena", "El tiempo que se ve: la arena corre por el cristal durante un minuto; p\u00falsalo para darle la vuelta."],
                'pt': ["A ampulheta", "O tempo que se v\u00ea: a areia corre pelo vidro por cerca de um minuto; toque para vir\u00e1-la."],
                'it': ["La clessidra", "Il tempo che si vede: la sabbia scorre nel vetro per circa un minuto; premila per capovolgerla."],
                'nl': ["De zandloper", "Tijd die je ziet: het zand loopt ongeveer een minuut door het glas; druk erop om hem om te draaien."],
                'de': ["Die Sanduhr", "Zeit, die man sieht: der Sand rinnt etwa eine Minute durch das Glas; dr\u00fcck sie, um sie umzudrehen."]},
  'hourglassSay': {'en': "The hourglass: press it to turn it", 'fr': "Le sablier\u00a0: appuyez pour le retourner", 'ht': "Sabliye a: peze l pou vire l",
                   'es': "El reloj de arena: p\u00falsalo para darle la vuelta", 'pt': "A ampulheta: toque para vir\u00e1-la", 'it': "La clessidra: premila per capovolgerla",
                   'nl': "De zandloper: druk erop om hem om te draaien", 'de': "Die Sanduhr: dr\u00fcck sie, um sie umzudrehen"},
  'sand': {'en': ["The sand", "Purple", "Natural"], 'fr': ["Le sable", "Violet", "Naturel"], 'ht': ["Sab la", "Vyol\u00e8t", "Natir\u00e8l"],
           'es': ["La arena", "Morada", "Natural"], 'pt': ["A areia", "Roxa", "Natural"], 'it': ["La sabbia", "Viola", "Naturale"],
           'nl': ["Het zand", "Paars", "Natuurlijk"], 'de': ["Der Sand", "Violett", "Nat\u00fcrlich"]},
  'lampSay': {'en': "Vesta's flame: press it", 'fr': "La flamme de Vesta\u00a0: appuyez", 'ht': "Flanm Vesta: peze l", 'es': "La llama de Vesta: p\u00falsala",
              'pt': "A chama de Vesta: toque", 'it': "La fiamma di Vesta: premila", 'nl': "De vlam van Vesta: druk erop", 'de': "Vestas Flamme: dr\u00fcck sie"},
  'abacusSay': {'en': "The abacus: press it", 'fr': "L\u2019abaque\u00a0: appuyez", 'ht': "Abak la: peze l", 'es': "El \u00e1baco: p\u00falsalo", 'pt': "O \u00e1baco: toque",
                'it': "L\u2019abaco: premilo", 'nl': "Het telraam: druk erop", 'de': "Der Abakus: dr\u00fcck ihn"}}
JS = r"""<style id="r472-css">
/* ============ R472 · VESTA'S INSTRUMENTS: THE LAMP WITH A REAL FLAME AND THE ABACUS, BESIDE THE POOL (Ingenium 9.18, 1 January 2027) ============
   Her words (1 January 2027): "The flame still looks fake and synthetic, it does not look realistic in the slightest"; and of live previews
   32 and 34: "I approve of all of the previews, please build them into the app"; and "I want all of the 3D instruments to be interactive and
   clickable everywhere and animated and responsive to clicks and hovers." Vesta's customising panel (modules/r459.js, IngHeadOpts) lists the
   pool of stones (the first choice, as before), Vesta's flame and the abacus. The flame is a real flame: two photographs of a real candle
   flame by NASA's Glenn Research Center (public domain), laid on by light, moving only as a flame moves (its tip sways slowly, it breathes,
   its light flickers faintly), leaning toward the pointer, leaping when pressed. The abacus slides its bead when pressed (and about every
   twelve seconds, a step done). Each lifts a little under the pointer and presses in when pressed; each rests when the app rests. In the
   one gold or in silver, as every instrument of the app (IngMetal). When one of them is chosen, the pool's stones go under the water.
   The hourglass (her words: "I want you to make the sand inside of the hourglass purple, and make it the default look but keep the natural
   sand colour look as an alternate option for me to choose from. The hourglass only looks good in gold, it looks too pale and faded in
   silver"; and of live previews 37 and 37b: "I approve of the Vesta hourglass previews, please build them all into the app"): a real
   hourglass, its glass one blown double bulb, its sand's shape at each moment worked out from its volume and rendered through the glass,
   each moment passing into the next so the sand runs for about a minute, the falling stream drawn live, grain by grain; a press turns it.
   Its sand is purple (the first choice) or natural, a row of Vesta's panel (modules/r459.js, IngHeadOpts extra); its silver is polished
   and deep, with dark bands beside every bright edge. */
html body .ihx-ic-mt.is-now.vx-sand-purple:not(#ihx-z){background:linear-gradient(180deg,#8f6ae6,#5a36c4);border-color:transparent;color:#fff;box-shadow:0 0 0 1.5px rgba(120,80,220,.45)}
html body .ihx-ic-mt.is-now.vx-sand-natural:not(#ihx-z){background:linear-gradient(180deg,#eadbb8,#c9ad78);border-color:transparent;color:#2a1f0c;box-shadow:0 0 0 1.5px rgba(190,160,110,.5)}
#page-focus .vx-inst{position:absolute;right:2%;bottom:2.1%;height:70.2%;aspect-ratio:1/1;z-index:4;cursor:pointer;display:none;touch-action:manipulation;outline:0;
  transition:translate .35s cubic-bezier(.2,.9,.25,1.1),scale .18s ease,filter .35s ease;-webkit-tap-highlight-color:transparent}
#page-focus .vx-inst.vx-on{display:block}
#page-focus .vx-inst:hover{translate:0 -3px;filter:drop-shadow(0 10px 14px rgba(40,22,68,.22))}
body[data-theme="night"] #page-focus .vx-inst:hover{filter:drop-shadow(0 10px 16px rgba(0,0,0,.45))}
#page-focus .vx-inst.vx-press{scale:.985}
#page-focus .vx-inst:focus-visible{outline:2px solid #8f6ad0;outline-offset:4px;border-radius:14px}
body[data-motion="minimal"] #page-focus .vx-inst{transition:none}
@media (prefers-reduced-motion:reduce){#page-focus .vx-inst{transition:none}}
</style>
<script>
(function r472(){"use strict";if(window.__r472)return;window.__r472=1;
var D=document,W=window,DATA=__DATA__,KEEP="ing-vesta-inst",KEEPS="ing-vesta-sand",WORDS=DATA.words,IDS=DATA.hg?["pool","lamp","abacus","hourglass"]:["pool","lamp","abacus"];
function lang(){try{return (W.IngLang&&IngLang.lang&&IngLang.lang())||"en";}catch(e){return "en";}}
function say(o){return o[lang()]||o.en;}
function night(){try{return D.body.getAttribute("data-theme")==="night";}catch(e){return false;}}
function metal(){try{if(W.IngMetal&&IngMetal.get)return IngMetal.get()==="silver"?"silver":"gold";}catch(e){}return D.documentElement.getAttribute("data-ing-metal")==="silver"?"silver":"gold";}
function still(){var m="calm";try{m=D.body.getAttribute("data-motion")||"calm";}catch(e){}try{if(W.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)return true;}catch(e){}return m==="minimal";}
function chosen(){var v=null;try{if(W.state&&W.state.vestaInst)v=W.state.vestaInst;}catch(e){}if(!v){try{v=localStorage.getItem(KEEP);}catch(e){}}return IDS.indexOf(v)>0?v:"pool";}
function choose(id){id=IDS.indexOf(id)>0?id:"pool";try{localStorage.setItem(KEEP,id);}catch(e){}try{if(W.state){W.state.vestaInst=id;if(typeof W.saveState==="function")W.saveState();}}catch(e){}apply();}
function sandc(){var v=null;try{if(W.state&&W.state.vestaSand)v=W.state.vestaSand;}catch(e){}if(!v){try{v=localStorage.getItem(KEEPS);}catch(e){}}return v==="natural"?"natural":"purple";}
function setSand(v){v=v==="natural"?"natural":"purple";try{localStorage.setItem(KEEPS,v);}catch(e){}try{if(W.state){W.state.vestaSand=v;if(typeof W.saveState==="function")W.saveState();}}catch(e){}kick();}
W.IngHeadOpts=W.IngHeadOpts||{};
W.IngHeadOpts.focus={title:function(){return say(WORDS.title);},hint:function(){return say(WORDS.hint);},chosen:chosen,choose:choose,
  list:function(){return IDS.map(function(id){var w=say(WORDS[id]);return {id:id,name:w[0],desc:w[1]};});},
  /* the hourglass's sand, a row of its own under the choices while the hourglass is chosen: purple (the first choice) or natural */
  extraKey:function(){return chosen()+":"+sandc();},
  extra:function(repaint){if(!DATA.hg||chosen()!=="hourglass")return null;var w=say(WORDS.sand),row=D.createElement("div");row.className="ihx-ic-metal vx-sand-row";
    row.setAttribute("role","group");row.setAttribute("aria-label",w[0]);var b0=D.createElement("b");b0.textContent=w[0];row.appendChild(b0);
    ["purple","natural"].forEach(function(v,i){var on=sandc()===v,b=D.createElement("button");b.type="button";b.className="ihx-ic-mt vx-sand-"+v+(on?" is-now":"");b.textContent=w[i+1];
      b.setAttribute("aria-pressed",on?"true":"false");b.addEventListener("click",function(e){e.stopPropagation();if(sandc()!==v){setSand(v);repaint();}});row.appendChild(b);});return row;}};
/* the pictures, each read the first time it is wanted */
var IM={};function pic(L){if(!L)return null;var k=L.src;if(!IM[k]){var im=new Image();im.onload=function(){kick();};im.src=k;IM[k]=im;}var i=IM[k];return i.complete&&i.naturalWidth?i:null;}
function put(g,L,dx,dy,a){var i=pic(L);if(!i||a<=0)return;g.globalAlpha=Math.min(1,a);g.drawImage(i,L.x+(dx||0),L.y+(dy||0),L.w,L.h);g.globalAlpha=1;}
function set_(){return DATA.img[metal()][night()?"night":"day"];}
/* ---------- the real flame: the two photographs, laid on by light, stretched from the wick and swayed from the tip ---------- */
var FL=DATA.fl,FW=FL.w,FH=FL.h,RX=FL.root[0],RY=FL.root[1],LP=RY-FL.tip,MX=Math.round(FW*0.23),MT=Math.round(FH*0.34),CW=FW+2*MX,CH=FH+MT,FA=null,FB=null;
var FG=null;function fg(){if(FG!==null)return FG;FG=false;var cv=D.createElement("canvas");cv.width=CW;cv.height=CH;var g=null;
  try{g=cv.getContext("webgl",{premultipliedAlpha:true,alpha:true,antialias:false,preserveDrawingBuffer:true});}catch(e){}if(!g)return FG;
  function f(n){return n.toFixed(2);}
  var VS="attribute vec2 a;varying vec2 v;void main(){v=a*0.5+0.5;gl_Position=vec4(a,0.,1.);}";
  var FS="precision mediump float;uniform sampler2D A;uniform sampler2D B;uniform float T;uniform float F;uniform float M;uniform float K;uniform float P;varying vec2 v;"+
    "void main(){vec2 p=v*vec2("+f(CW)+","+f(CH)+");float ry="+f(FH-RY)+",L="+f(LP)+";"+
    "float h=1.+.035*sin(T*4.4)+.02*sin(T*11.9+1.)+.012*sin(T*33.3+2.)+.24*F;"+
    "float sy=p.y>ry?ry+(p.y-ry)/h:p.y;float yy=clamp((sy-ry)/L,0.,1.3);"+
    "float sw=(.012*sin(T*2.2)+.007*sin(T*5.84+.7)+.003*sin(T*19.5+1.2))*(1.+2.2*F)+P;"+
    "float sx=p.x-sw*L*pow(yy,1.7);vec2 uv=vec2((sx-"+f(MX)+")/"+f(FW)+",1.-sy/"+f(FH)+");"+
    "vec3 c=mix(texture2D(A,uv).rgb,texture2D(B,uv).rgb,M)*K*smoothstep(0.,.1,uv.x)*smoothstep(1.,.9,uv.x)*smoothstep(0.,.04,uv.y);if(uv.x<0.||uv.x>1.||uv.y<0.||uv.y>1.)c=vec3(0.);"+
    "float al=clamp(max(max(c.r,c.g),c.b),0.,1.);gl_FragColor=vec4(min(c,vec3(1.)),al);}";
  function sh(ty,s){var x=g.createShader(ty);g.shaderSource(x,s);g.compileShader(x);return g.getShaderParameter(x,g.COMPILE_STATUS)?x:null;}
  var vs=sh(g.VERTEX_SHADER,VS),fs=sh(g.FRAGMENT_SHADER,FS);if(!vs||!fs)return FG;var pr=g.createProgram();g.attachShader(pr,vs);g.attachShader(pr,fs);g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return FG;g.useProgram(pr);
  var b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);var lo=g.getAttribLocation(pr,"a");g.enableVertexAttribArray(lo);g.vertexAttribPointer(lo,2,g.FLOAT,false,0,0);
  var U={};["T","F","M","K","P","A","B"].forEach(function(n){U[n]=g.getUniformLocation(pr,n);});
  FG={cv:cv,g:g,U:U,ok:false,tex:function(unit,img){var t=g.createTexture();g.activeTexture(g.TEXTURE0+unit);g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
    g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);
    g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,img);}};return FG;}
function flamePics(){if(FA&&FB)return true;if(!FA){var a=new Image();a.onload=function(){FA=a;kick();};a.src=FL.a;FA=0;}if(!FB){var b=new Image();b.onload=function(){FB=b;kick();};b.src=FL.b;FB=0;}return false;}
var flareAt=-9,T=0,LEAN=0,LEANT=0,HOV=false;
function boost(){var a=T-flareAt;return a<0||a>2.6?0:(a<.22?a/.22:Math.exp(-(a-.22)*1.9));}
function bright(t){return 1+.02*Math.sin(t*14.5)+.015*Math.sin(t*44.6+1)+.15*boost()+(HOV?.04:0);}
function fire(t,calm){var G=fg();if(!G||!FA||!FB)return null;if(!G.ok){G.tex(0,FA);G.tex(1,FB);G.g.uniform1i(G.U.A,0);G.g.uniform1i(G.U.B,1);G.ok=true;}var g=G.g;
  g.viewport(0,0,CW,CH);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.uniform1f(G.U.T,calm?0:t);g.uniform1f(G.U.F,calm?0:boost());g.uniform1f(G.U.M,calm?0:.5+.5*Math.sin(t*.8));
  g.uniform1f(G.U.K,calm?1:bright(t));g.uniform1f(G.U.P,calm?0:LEAN);g.drawArrays(g.TRIANGLE_STRIP,0,4);return G.cv;}
function glow(g,x,y,r,a){var gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,"rgba(255,176,82,"+a.toFixed(3)+")");gr.addColorStop(.5,"rgba(255,160,70,"+(a*.3).toFixed(3)+")");gr.addColorStop(1,"rgba(255,150,60,0)");
  g.globalCompositeOperation="lighter";g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r);g.globalCompositeOperation="source-over";}
function lamp(g,t,calm){var S=set_(),w=DATA.meta.lamp.wick,L=DATA.len,s=L/LP,K=calm?1:bright(t),nt=night();flamePics();
  glow(g,w[0],w[1]-L*.45,L*.9,(nt?.16:.05)*K);var cv=fire(t,calm);
  if(cv)g.drawImage(cv,w[0]-(RX+MX)*s,w[1]+DATA.drop-(RY+MT)*s,CW*s,CH*s);else if(FA){g.globalCompositeOperation="lighter";g.drawImage(FA,w[0]-RX*s,w[1]+DATA.drop-RY*s,FW*s,FH*s);g.globalCompositeOperation="source-over";}
  put(g,S.lamp);glow(g,w[0],w[1]-L*.08,L*.34,(nt?.10:.03)*K);}
/* ---------- the abacus: the bead in hand slides across and the next stone is lit (a press, or a step done about every twelve seconds) ---------- */
var AB={t0:0};function ease(u){u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);}
function abacus(g,t,calm){var S=set_(),A=DATA.meta.abacus,tc=calm?0:((t-AB.t0)%12+12)%12;put(g,S.abacus_base);
  var u=ease((tc-6.5)/1.8),v=ease((tc-6.9)/1.6),wv=tc>10.8?ease((tc-10.8)/1.2):0;
  function st(uu,vv,al){var bx=A.bead0[0]+(A.bead1[0]-A.bead0[0])*uu,by=A.bead0[1]+(A.bead1[1]-A.bead0[1])*uu;
    put(g,S.abacus_b0,bx-A.bead0[0],by-A.bead0[1],al*(1-uu));put(g,S.abacus_b1,bx-A.bead1[0],by-A.bead1[1],al*uu);
    var sx=A.stone0[0]+(A.stone1[0]-A.stone0[0])*vv,sy=A.stone0[1]+(A.stone1[1]-A.stone0[1])*vv;
    put(g,S.abacus_s0,sx-A.stone0[0],sy-A.stone0[1],al*(1-vv));put(g,S.abacus_s1,sx-A.stone1[0],sy-A.stone1[1],al*vv);
    var tw=(calm?0:0.22*(0.5+0.5*Math.sin(6.2832*t/3.4)))+(HOV?0.14:0);if(tw>0){g.globalCompositeOperation="lighter";put(g,vv<0.5?S.abacus_s0:S.abacus_s1,sx-(vv<0.5?A.stone0[0]:A.stone1[0]),sy-(vv<0.5?A.stone0[1]:A.stone1[1]),al*tw);g.globalCompositeOperation="source-over";}}
  if(wv>0){st(1,1,1-wv);st(0,0,wv);}else st(u,v,1);}
/* ---------- the hourglass: its whole, the sand's moments passing one into the next (added by light on a canvas of its own, so a moment and the
   next never darken each other), the falling stream drawn grain by grain; a press turns it, and the sand runs again from the top ---------- */
var HG=DATA.hg,HS={t0:0,turnAt:-99,last:0},RUN=58,REST=4,TURN=1.6,OFF=null,og=null;
function hgN(){return HG.sand[sandc()].day.length;}
function hgPhase(){var N=hgN(),c=T-HS.t0;if(HS.turnAt>0){var q=(T-HS.turnAt)/TURN;if(q<1)return {fade:q,from:HS.last,s:0,run:false};HS.turnAt=-99;HS.t0=T;c=0;}
  if(c>RUN+REST){HS.turnAt=T;HS.last=N-1;return {fade:0,from:N-1,s:0,run:false};}var f=Math.min(1,c/RUN);return {fade:-1,s:f*(N-1),run:f>0.002&&f<0.999};}
function hgPut(L,a){var i=pic(L);if(!i||a<=0)return;og.globalAlpha=Math.min(1,a);og.drawImage(i,L.x,L.y,L.w,L.h);og.globalAlpha=1;}
function hgSand(S_,a){var L=HG.sand[sandc()][night()?"night":"day"],i=Math.floor(S_),fr=S_-i;og.globalCompositeOperation="lighter";if(L[i])hgPut(L[i],a*(1-fr));if(fr>0.001&&L[i+1])hgPut(L[i+1],a*fr);og.globalCompositeOperation="source-over";}
function hash(n){var x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x);}
function hgStream(g,S_,t){var M=HG.meta[night()?"night":"day"],N=M.apex.length,i=Math.min(N-2,Math.floor(S_)),fr=S_-i,ap=M.apex[i]+(M.apex[i+1]-M.apex[i])*fr,x0=M.neck[0],y0=M.neck_top[1]+5,y1=ap-1.5,Ln=Math.max(0,y1-y0);if(Ln<2)return;
  var nt=night(),col=sandc()==="purple"?(nt?"150,118,240":"112,72,214"):(nt?"206,196,226":"226,204,160");g.save();g.strokeStyle="rgba("+col+",0.32)";g.lineWidth=1.1;g.beginPath();g.moveTo(x0,y0);g.lineTo(x0,y1);g.stroke();
  for(var k=0;k<90;k++){var sp=90+40*hash(k),yy=y0+((t*sp+hash(k+7)*Ln*3)%Ln),jx=(hash(k+3)-0.5)*1.6*(0.35+0.65*(yy-y0)/Ln),r=0.55+0.5*hash(k+11);
    g.fillStyle="rgba("+col+","+(0.55+0.4*hash(k+5)).toFixed(2)+")";g.beginPath();g.arc(x0+jx,yy,r,0,6.2832);g.fill();}
  for(var j=0;j<7;j++){var ph=(t*2.3+hash(j))%1,ang=(hash(j+20)-0.5)*2.6,dist=ph*5,hh=Math.sin(ph*3.1416)*3;g.fillStyle="rgba("+col+","+(0.6*(1-ph)).toFixed(2)+")";g.beginPath();g.arc(x0+Math.sin(ang)*dist,ap-1-hh,0.6,0,6.2832);g.fill();}
  g.restore();}
function hourglass(g,t,calm,k,v){var S=DATA.hg.base[metal()][night()?"night":"day"];put(g,S);var Wd=g.canvas.width;
  if(!OFF){OFF=D.createElement("canvas");og=OFF.getContext("2d");}if(OFF.width!==Wd){OFF.width=Wd;OFF.height=Wd;}
  og.setTransform(1,0,0,1,0,0);og.clearRect(0,0,Wd,Wd);og.setTransform(k,0,0,k,-v[0]*k,-v[1]*k);og.imageSmoothingQuality="high";
  var p=calm?{fade:-1,s:0.42*(hgN()-1),run:false}:hgPhase();if(p.fade>=0){hgSand(p.from,1-p.fade);hgSand(0,p.fade);}else hgSand(p.s,1);
  g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(OFF,0,0);g.restore();if(p.run)hgStream(g,p.s,t);
  if(HOV&&!calm){g.save();g.globalCompositeOperation="lighter";g.globalAlpha=0.05;put(g,S);g.restore();}}
/* ---------- the canvas in the pool's place ---------- */
var cv=null,host=null,raf=0,last=0,vis=true,shown=false,pres=0;
function visible(){var pg=D.getElementById("page-focus");return !!(cv&&cv.classList.contains("vx-on")&&pg&&pg.offsetParent!==null&&!D.hidden&&vis);}
function draw(){if(!cv)return;var id=chosen();if(id==="pool")return;var r=cv.getBoundingClientRect(),dp=Math.min(2,W.devicePixelRatio||1),S=Math.max(2,Math.round(r.width*dp));if(!r.width)return;
  if(cv.width!==S){cv.width=S;cv.height=S;}var v=DATA.view[id],k=S/v[2],g=cv.getContext("2d");g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,S,S);g.setTransform(k,0,0,k,-v[0]*k,-v[1]*k);g.imageSmoothingQuality="high";
  var calm=still();if(id==="lamp")lamp(g,T,calm);else if(id==="hourglass"&&HG)hourglass(g,T,calm,k,v);else abacus(g,T,calm);}
function frame(ts){raf=0;if(!visible())return;if(W.IngStill&&IngStill.on&&IngStill.on()){draw();try{IngStill.wake(kick);}catch(e){}return;}
  var dt=Math.min(0.05,((ts||0)-(last||ts||0))/1000);last=ts;if(!still())T+=dt;LEAN+=(LEANT-LEAN)*0.08;
  if(ts-pres>30){pres=ts;draw();}if(!still())raf=requestAnimationFrame(frame);}
function kick(){if(!raf&&visible()){last=0;raf=requestAnimationFrame(frame);}else if(!raf)draw();}
function press(){var id=chosen();cv.classList.add("vx-press");setTimeout(function(){cv.classList.remove("vx-press");},180);
  if(id==="lamp")flareAt=T;else if(id==="hourglass"&&HG){var hp=hgPhase();if(hp.fade<0){HS.last=hp.s;HS.turnAt=T;}}else if(id==="abacus"){var tc=((T-AB.t0)%12+12)%12;if(tc<6.5||tc>10.8)AB.t0=T-6.5;}kick();}
function label(){if(!cv)return;var id=chosen(),w=say(WORDS[id==="lamp"?"lampSay":id==="hourglass"?"hourglassSay":"abacusSay"]);cv.setAttribute("aria-label",w);cv.title=w;}
function mount(){var pg=D.getElementById("page-focus");host=pg&&pg.querySelector(".skh-obj.fc-pool");if(!host||cv&&cv.isConnected)return!!cv;
  cv=D.createElement("canvas");cv.className="vx-inst";cv.tabIndex=0;cv.setAttribute("role","button");host.appendChild(cv);
  cv.addEventListener("pointerenter",function(){HOV=true;kick();});
  cv.addEventListener("pointermove",function(e){var r=cv.getBoundingClientRect();if(chosen()==="lamp"){var v=DATA.view.lamp,x=v[0]+(e.clientX-r.left)/r.width*v[2],w=DATA.meta.lamp.wick;LEANT=Math.max(-1,Math.min(1,(x-w[0])/(DATA.len*1.2)))*0.016;}HOV=true;kick();});
  cv.addEventListener("pointerleave",function(){HOV=false;LEANT=0;kick();});
  cv.addEventListener("click",function(e){e.stopPropagation();press();});
  cv.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();press();}});
  try{new IntersectionObserver(function(es){vis=es[0].isIntersecting;kick();}).observe(cv);}catch(e){}
  apply();return true;}
function apply(){var off=chosen()!=="pool";W.__ingVestaOff=off;if(cv){cv.classList.toggle("vx-on",off);label();}try{if(W.IngStones&&IngStones.wake)IngStones.wake();}catch(e){}
  try{if(W.IngHeadPanels&&IngHeadPanels.repaint)IngHeadPanels.repaint();}catch(e){}kick();}
D.addEventListener("visibilitychange",kick);W.addEventListener("ing-metal",kick);W.addEventListener("ing-lang",function(){label();});
try{new MutationObserver(function(){kick();}).observe(D.body,{attributes:true,attributeFilter:["data-theme","data-motion"]});}catch(e){}
var vestaGoWas=W.go;if(typeof vestaGoWas==="function")W.go=function(p){var r=vestaGoWas.apply(this,arguments);try{if(p==="focus")setTimeout(function(){mount();kick();},0);}catch(e){}return r;};
W.__ingVestaOff=chosen()!=="pool";
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(mount,0);});else setTimeout(mount,0);
W.IngVestaInst={chosen:chosen,choose:choose,sand:sandc,setSand:setSand,hourglass:function(){return HG?{turning:HS.turnAt>0,t0:HS.t0,T:T}:null;},mount:mount,press:function(){if(cv)press();},state:function(){return {chosen:chosen(),mounted:!!(cv&&cv.isConnected),on:!!(cv&&cv.classList.contains("vx-on")),off:!!W.__ingVestaOff,metal:metal(),flame:!!(FG&&FG.ok),T:T};}};
try{window.__ingParts=window.__ingParts||{};window.__ingParts["p472"]="running";}catch(_){}
})();
</script>
"""
out = JS.replace('__DATA__', json.dumps(D, separators=(',', ':')))
assert '</script' not in json.dumps(D)
open(OUT, 'w', encoding='utf-8').write(out); print('r472:', len(out), 'bytes')
