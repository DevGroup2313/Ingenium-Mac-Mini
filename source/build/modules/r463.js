<style id="r463-css">
/* ============ R462 · OPES IN CHAT, AND A TOOLS KEY ON EVERY PAGE (Ingenium 9.03, Phaistos 3.97, 29 December 2026) ============
   Her approval (29 December 2026) of the recommendations for Opes: "I approve of all of your recommendations, please build them all into
   both Ingenium and Phaistos". Two of them are here:
   - Chat makes 3D in Blender. A model in Chat (or Code) may use one more tool, Opes's: it describes a scene as a recipe (shapes, materials,
     lights, the sky, the ground, the camera and the size), as data only; she is asked first (Allow once, Always allow it, Not now); then
     Opes's own fixed Blender script builds the scene and Blender draws a quick look by Day and by Night on this computer
     (desktop/app_opes_903.py). The model never runs code of its own inside Blender. The picture shows under the answer, with four keys:
     Open in Blender, Make it larger (the full picture), Save a copy, and See it in Opes, where it is kept in Made in Opes with its record.
     The tool is offered only in the Mac and PC apps, and only while Opes's Blender connector is on for Chat (or Code).
   - (Taken away on 30 December 2026, Ingenium 9.09 and Phaistos 4.07: a Tools key in the top bar, "Tools for this page (Opes)". Her words:
     "There is a weird Opes button interrupting the display of the top bar that I never requested to be placed there that I want removed
     because it looks ugly and does not have benefits for being placed there in the first place. I want it removed please." The key, its
     sheet and their styles are gone; what the sheet offered is all on the Opes page itself.)
   Opes in Chat wears the app's own colours (--ink-*, --hairline, the cards), so it has its Day look and its Night look. */
.op9-card{margin:10px 0 4px;padding:10px;border-radius:16px;border:1px solid var(--hairline,rgba(34,26,46,.12));background:var(--card,rgba(255,255,255,.7));max-width:640px}
.op9-card .op9-h{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--ink-2);margin:0 2px 8px}
.op9-card .op9-h b{color:var(--ink-1);font-weight:650;overflow-wrap:anywhere}
.op9-card .op9-h svg{width:16px;height:16px;flex:0 0 auto;color:var(--accent,#6a3fb5)}
.op9-card .op9-pair{display:grid;grid-template-columns:1fr 1fr;gap:4px;border-radius:12px;overflow:hidden;background:var(--hairline,rgba(0,0,0,.06))}
.op9-card .op9-pair.one{grid-template-columns:1fr}
.op9-card .op9-pair figure{margin:0;position:relative}
.op9-card .op9-pair img{display:block;width:100%;height:auto}
.op9-card .op9-pair figcaption{position:absolute;left:6px;bottom:6px;font-size:11px;padding:2px 7px;border-radius:999px;background:rgba(0,0,0,.45);color:#fff}
.op9-card .op9-wait{padding:18px 10px;text-align:center;font-size:12.5px;color:var(--ink-3)}
.op9-card .op9-line{font-size:12.5px;color:var(--ink-3);margin:8px 2px 0}
.op9-card .op9-keys{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.op9-card .op9-keys button{font:600 12.5px/1 var(--sans,-apple-system,sans-serif);padding:8px 12px;border-radius:10px;border:1px solid var(--hairline,rgba(34,26,46,.14));background:var(--card,#fff);color:var(--ink-1);cursor:pointer}
.op9-card .op9-keys button:hover{border-color:var(--accent,#6a3fb5)}
.op9-card .op9-keys button:disabled{opacity:.5;cursor:default}
</style>
<script>
(function r463(){"use strict";var W=window,D=document;
function $(id){return D.getElementById(id);}
function mk(tag,cls,txt){var e=D.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
function api(){try{return W.pywebview&&W.pywebview.api||null;}catch(e){return null;}}
function canDraw(){var a=api();return !!(a&&typeof a.tools_scene==="function");}
function call(name){var a=api(),args=[].slice.call(arguments,1);if(!a||typeof a[name]!=="function")return Promise.resolve(null);try{return Promise.resolve(a[name].apply(a,args)).catch(function(){return null;});}catch(e){return Promise.resolve(null);}}
function toast(t){try{if(typeof W.ingToast==="function"){W.ingToast(t);return;}if(typeof W.toast==="function")W.toast(t);}catch(e){}}
function phx(){return !!D.getElementById("phaistos-run")||!!W.__phaistos||W.ING_APP==="phaistos";}
var GLYPH='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/></svg>';

/* ================= 1. Opes's tool, lent to the working loop (modules/r190.js) ================= */
var SHAPES=["cube","sphere","cylinder","cone","pyramid","torus","plane","disc","ico","monkey","text","column","arch","tree","rock"];
var PRESETS=["plain","marble","gold","silver","bronze","copper","glass","stone","wood","water","grass","sand","terracotta","lapis","porcelain","velvet","mirror","emerald","ruby","sapphire","ivory","obsidian","light"];
var V3={type:"array",items:{type:"number"},minItems:3,maxItems:3};
var MAT={description:"A material: one of the presets by name, or {preset, color (#rrggbb), metal 0-1, rough 0-1, glass 0-1, glow (light it gives, 0-40), glowColor}",
  anyOf:[{type:"string",enum:PRESETS},{type:"object",properties:{preset:{type:"string",enum:PRESETS},color:{type:"string"},metal:{type:"number"},rough:{type:"number"},glass:{type:"number"},glow:{type:"number"},glowColor:{type:"string"}}}]};
var DEF={name:"opes_make_scene",
  description:"Make a 3D picture in Blender, on this computer, through Opes. Use it when the person asks for a 3D scene, a 3D picture, a render or a page head picture. "+
    "Describe the scene only as data (this recipe): Opes's own Blender script builds it, and Blender draws a quick look by Day and by Night (about a minute); the person is asked first, and sees the pictures under your answer. "+
    "Metres; z is up; the ground is at z=0; an object stands on the ground when its 'at' z is 0 (a cube or sphere sits centred, so lift it by half its size). "+
    "Shapes: "+SHAPES.join(", ")+" ('column' and 'tree' take their height from size z; 'arch' takes [width, thickness, height]; 'text' shows its 'text'). "+
    "The camera looks from 'at' to 'aim'; keep everything inside its view. At most 80 shapes and 12 lights.",
  input_schema:{type:"object",required:["title","objects"],properties:{
    title:{type:"string",description:"A short name for the picture"},
    size:{type:"string",enum:["head","wide","square","phone","ring"],description:"head: a page head (wide); wide: 16:9; square; phone: upright; ring: a view all round"},
    look:{type:"string",enum:["both","day","night"],description:"both (the default): by Day and by Night"},
    ground:{type:"object",properties:{kind:{type:"string",enum:["none","floor","water","hills","sand","grass","stone","marble"]},color:{type:"string"}}},
    sky:{type:"object",properties:{kind:{type:"string",enum:["sky","color","studio"]},color:{type:"string"},sun:{type:"object",properties:{height:{type:"number",description:"degrees above the horizon"},turn:{type:"number",description:"degrees around"}}}}},
    objects:{type:"array",maxItems:80,items:{type:"object",required:["shape"],properties:{shape:{type:"string",enum:SHAPES},at:V3,size:{description:"a number, or [x, y, z]",anyOf:[{type:"number"},V3]},turn:V3,material:MAT,text:{type:"string"},name:{type:"string"}}}},
    lights:{type:"array",maxItems:12,items:{type:"object",properties:{kind:{type:"string",enum:["sun","point","spot","area"]},at:V3,aim:V3,power:{type:"number",description:"watts (a sun: 1-10)"},color:{type:"string"},size:{type:"number"},angle:{type:"number"}}}},
    camera:{type:"object",properties:{at:V3,aim:V3,lens:{type:"number",description:"millimetres, 12-200 (35 is natural)"},blur:{type:"number",description:"0-1: depth of field"}}}}}};
/* Opes's Blender connector (the Opes page's Connectors, "c-blender"): on unless she turned it off; on the pages she chose */
function connWhere(){try{var st=JSON.parse(localStorage.getItem("ing_instrumenta_v1")||"{}"),c=st&&st.conn&&st.conn["c-blender"];
    var code=false;try{code=typeof W.ccIsCode==="function"&&W.ccIsCode(W.curChat&&W.curChat());}catch(e){}
    if(c&&c.on===false)return false;if(c&&Array.isArray(c.pages)&&c.pages.indexOf(code?"Code":"Chat")<0)return false;return true;}catch(e){return true;}}
var ALLOW="ing_opes_chat_allow";
function permit(a){try{if(localStorage.getItem(ALLOW)==="1")return Promise.resolve(true);}catch(e){}
  var n=(a.objects||[]).length,l=(a.lights||[]).length;
  var o={title:"Let the model make a 3D picture in Blender?",text:"“"+String(a.title||"A scene").slice(0,80)+"”: "+n+(n===1?" shape":" shapes")+", "+l+(l===1?" light":" lights")+". Blender draws a quick look by Day and by Night on this computer, about a minute of its work. The model sends only this recipe, never code.",
    choices:[{label:"Always allow it",value:"always"},{label:"Allow once",value:"once",primary:true}],cancel:"Not now"};
  var ask=typeof W.ingChoose==="function"?W.ingChoose(o):Promise.resolve(W.confirm(o.title+"\n\n"+o.text)?"once":null);
  return Promise.resolve(ask).then(function(v){if(v==="always"){try{localStorage.setItem(ALLOW,"1");}catch(e){}}return !!v;});}
function waitJobs(ids,ms){var t0=Date.now();return new Promise(function(res){(function tick(){Promise.all(ids.map(function(id){return call("tools_queue_job",id);})).then(function(L){
    L=L.map(function(x){return x||{state:"gone"};});var fin=L.every(function(x){return /^(done|failed|stopped|gone)$/.test(x.state);});
    if(fin||Date.now()-t0>ms)return res(L);setTimeout(tick,1500);});})();});}
function handler(ws,a){a=a||{};var title=String(a.title||"A scene").slice(0,80);
  if(!canDraw())return {text:"Opes draws in Blender only in the "+(phx()?"Phaistos":"Ingenium")+" app on a Mac or PC, where Blender is kept on Opes. Tell her so, and describe the scene in words instead.",err:true,
    step:{i:"◈",t:"Could not make a 3D picture here: it needs the Mac or PC app",bad:true}};
  var bot=W.liveBot||null;
  return permit(a).then(function(ok){if(!ok)return {text:"She did not allow the 3D picture now. Answer without it, or ask her.",step:{i:"◈",t:"She kept the 3D picture for later",you:true}};
    return call("tools_scene",a,{look:a.look||"both",quality:"look",src:"chat",title:title}).then(function(r){
      if(!r||!r.ok){var why=r&&r.why||"no answer from the app";return {text:"Opes could not begin the picture: "+why+(r&&r.need==="blender"?". Blender must be kept on Opes first (Opes, Programs, Blender, Get it).":"."),err:true,step:{i:"◈",t:"Could not make a 3D picture: "+why.slice(0,90),bad:true}};}
      if(bot){(bot.opes=bot.opes||[]).push(r.work);try{if(typeof W.saveState==="function")W.saveState();}catch(e){}paintAll();}
      return waitJobs(r.jobs||[],360000).then(function(L){var done=L.filter(function(x){return x.state==="done";}).length,bad=L.filter(function(x){return x.state==="failed";})[0];
        CACHE[r.work]=null;paintAll();
        if(done===L.length)return {text:"Made: “"+title+"”. Blender drew a quick look by Day and by Night. It shows under your answer with keys to open it in Blender, make the full picture or save a copy, and it is kept in Made in Opes on this computer.",
          step:{i:"◈",t:"Made a 3D picture in Blender: "+title}};
        if(bad)return {text:"Blender could not draw it: "+(bad.why||"it stopped")+". Say so, and offer to try a simpler recipe.",err:true,step:{i:"◈",t:"Blender could not draw “"+title+"”",bad:true}};
        return {text:"It waits its turn in Opes's queue (another render is at work, or it waits for its hour). It will show under your answer once drawn.",step:{i:"◈",t:"Asked Blender for a 3D picture: "+title}};});});});}
function reg(){var A=W.IngAgent;if(!A||typeof A.addTool!=="function")return false;
  A.addTool(DEF,handler,{ro:false,when:function(){return canDraw()&&connWhere();}});return true;}

/* ================= 2. the picture under the answer ================= */
var CACHE={},BUSY={};
function load(wid){if(CACHE[wid]!==undefined&&CACHE[wid]!==null)return;if(BUSY[wid])return;BUSY[wid]=true;
  call("tools_work",wid).then(function(r){BUSY[wid]=false;CACHE[wid]=r&&r.ok?r:{gone:true};if(r&&r.ok&&r.busy)setTimeout(function(){CACHE[wid]=null;load(wid);},2500);fillCards(wid);});}
function fillCards(wid){[].forEach.call(D.querySelectorAll('.op9-card[data-wid="'+wid+'"]'),function(c){paintCard(c,wid);});}
function key(box,txt,fn,dis){var b=mk("button","",txt);b.type="button";b.onclick=function(e){e.stopPropagation();fn(b);};if(dis)b.disabled=true;box.appendChild(b);return b;}
function paintCard(c,wid){var r=CACHE[wid];c.innerHTML="";var h=mk("div","op9-h");h.innerHTML=GLYPH;h.appendChild(D.createTextNode(" Made in Opes: "));
  var b=mk("b","",r&&r.work?r.work.title:"A scene");h.appendChild(b);c.appendChild(h);
  if(!canDraw()){c.appendChild(mk("div","op9-wait","This picture is kept on the computer that made it, in Made in Opes."));return;}
  if(!r){c.appendChild(mk("div","op9-wait","Blender is drawing it…"));load(wid);return;}
  if(r.gone){c.appendChild(mk("div","op9-wait","This picture is no longer kept here: it was removed, or it was made on another computer."));return;}
  var v=r.views||{},pair=mk("div","op9-pair"+(v.day&&v.night?"":" one"));
  [["day","By Day"],["night","By Night"]].forEach(function(x){if(!v[x[0]])return;var f=mk("figure");var im=D.createElement("img");im.src=v[x[0]].src;im.alt=x[1];im.loading="lazy";f.appendChild(im);f.appendChild(mk("figcaption","",x[1]));pair.appendChild(f);});
  if(!pair.children.length)pair.appendChild(mk("div","op9-wait",r.busy?"Blender is drawing it…":"No picture yet"));c.appendChild(pair);
  if(r.busy)c.appendChild(mk("div","op9-line","Blender is still drawing: its pictures come here as they are done."));
  var k=mk("div","op9-keys");var w=r.work||{},lk=v.day?"day":"night";
  key(k,"Open in Blender",function(){call("tools_work_open",wid,lk).then(function(x){toast(x&&x.ok?"Blender opens its scene.":"It could not be opened"+(x&&x.why?": "+x.why:"."));});});
  var fin=w.pictures&&(w.pictures.day_final||w.pictures.night_final);
  if(!fin)key(k,"Make it larger",function(bt){bt.disabled=true;call("tools_work_larger",wid).then(function(x){toast(x&&x.ok?"The full picture waits its turn in Opes's queue.":"It could not begin"+(x&&x.why?": "+x.why:"."));if(x&&x.ok)setTimeout(function(){CACHE[wid]=null;load(wid);},2500);});},r.busy);
  key(k,"Save a copy",function(){call("tools_work_save",wid,lk+"_"+(v[lk]?v[lk].q:"look")).then(function(x){if(x&&x.ok)toast("Saved: "+x.where);else if(!(x&&x.why==="cancelled"))toast("It was not saved"+(x&&x.why?": "+x.why:"."));});},!v[lk]);
  key(k,"See it in Opes",function(){try{if(W.IngInstrumenta){W.IngInstrumenta.open();setTimeout(function(){try{W.IngInstrumenta.work(wid);}catch(e){}},250);}}catch(e){}});
  c.appendChild(k);}
function cardsFor(mm){var box=mk("div","op9-cards");(mm.opes||[]).slice(-6).forEach(function(wid){if(!/^w\d{10,16}$/.test(String(wid)))return;var c=mk("div","op9-card");c.setAttribute("data-wid",wid);paintCard(c,wid);box.appendChild(c);});return box;}
function hookFill(){if(typeof W.fillMsg!=="function"||W.fillMsg.__r463)return typeof W.fillMsg==="function";var of=W.fillMsg;
  W.fillMsg=function(d,mm,keep){var r=of.apply(this,arguments);try{if(!d||!mm||mm.role!=="bot")return r;var old=d.querySelector(":scope > .op9-cards");if(old)old.remove();
      if(mm.opes&&mm.opes.length)d.appendChild(cardsFor(mm));}catch(e){}return r;};W.fillMsg.__r463=1;try{fillMsg=W.fillMsg;}catch(e){}return true;}
function paintAll(){try{if(typeof W.renderChatLive==="function"&&W.liveBot)W.renderChatLive(W.liveBot);else if(typeof W.renderChat==="function")W.renderChat();}catch(e){}}

/* ================= 4. start ================= */
function start(){var a=reg(),b=hookFill();if(!(a&&b)){if((start.n=(start.n||0)+1)<60)setTimeout(start,500);}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);else start();
W.IngOpesChat={def:DEF,handler:handler,cards:cardsFor,registered:function(){var A=W.IngAgent;return !!(A&&A.tools&&A.tools.some(function(t){return t.name===DEF.name;}));},
  allowAgain:function(){try{localStorage.removeItem(ALLOW);}catch(e){}}};
})();
</script>
