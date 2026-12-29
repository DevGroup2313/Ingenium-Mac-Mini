<style id="r323-css">
/* ============ R323 · YOUR PLAN, IN VOCATIO (Ingenium 7.40, 18 November 2026; 9.00, 28 December 2026: its details on the owner's device alone) ============
   In Your counsellor, 4. Where you could go (the owner's own profile only): a small card (the days left, the lean, the next step) and Open
   the plan, which shows the plan in a sheet: the deadline counting down; three tabs (Two ways, The weeks, What was checked); the two ways
   on their deciding rows, the others behind a key; the next three steps, all of them behind a key. The steps are a goal in Goals and plan
   (one record: ticked here or there, it is the same tick). Each fact says where it came from.
   9.00. The owner's word (28 December 2026), asked whether to move her plan's details out of Ingenium's public code: "Move plan details".
   Ingenium's code carries no plan of anyone's: the title, the dates, the two ways, the steps and the facts are read from the owner's own
   plan file, opened once on each device (Open your plan file), checked field by field, kept as text, and stored in Vocatio's own record
   on that device (state.dphil.plan), as her lean and her ticks already were. With no plan there, the card and the sheet say how to bring
   it in. The lean and the goal kept before 9.00 stay as they were, and a plan file whose steps have the same words finds their ticks. */
.dp-card{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 14px;margin:0 0 14px;padding:13px 15px;border-radius:14px;border:1px solid var(--c-line,rgba(34,26,46,.12));
  background:linear-gradient(160deg,rgba(106,63,181,.09),rgba(106,63,181,.03));box-shadow:0 1px 0 rgba(40,22,68,.06),0 4px 12px rgba(40,22,68,.07);transition:transform .25s cubic-bezier(.2,.9,.25,1.2),box-shadow .2s}
.dp-card:hover{transform:translateY(-2px);box-shadow:0 2px 0 rgba(40,22,68,.08),0 8px 18px rgba(40,22,68,.12)}
.dp-card .dp-t{min-width:0;flex:1 1 260px}
.dp-card b{display:block;font:600 17px/1.25 var(--c-serif-x,"Home Cormorant","Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif);color:var(--c-ink1,#221a2e)}
.dp-card small{display:block;margin-top:3px;font-size:12.6px;line-height:1.45;color:var(--c-ink2,#4a4358)}
.dp-days{display:inline-flex;align-items:baseline;gap:4px;font:600 12px/1 system-ui,sans-serif;color:#b4600f;background:rgba(232,144,42,.16);padding:5px 9px;border-radius:999px;white-space:nowrap}
.dp-days strong{font-size:14px}
/* the sheet */
.dp-veil{position:fixed;inset:0;z-index:8800;background:rgba(20,12,32,.38);display:flex;align-items:flex-start;justify-content:center;
  padding:max(16px,env(safe-area-inset-top,0px)) max(16px,env(safe-area-inset-right,0px)) 16px max(16px,env(safe-area-inset-left,0px));overflow:auto;scrollbar-width:none;animation:dpFade .2s ease both}
.dp-veil::-webkit-scrollbar{display:none}
@keyframes dpFade{from{opacity:0}}
@keyframes dpRise{from{opacity:.4;transform:translateY(10px)}}
.dp{--dp-sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;--dp-card:#fff;--dp-well:#faf8fc;--dp-ink1:#221a2e;--dp-ink2:#4a4358;--dp-ink3:#6c6579;--dp-line:rgba(34,26,46,.1);--dp-acc:#6a3fb5;
  --dp-head:linear-gradient(160deg,#ece5f7,#f7f3fc 55%,#efe8f9);--dp-key:linear-gradient(#fff,#f9f7fc);
  --dp-key-sh:inset 0 -1.5px 0 rgba(40,22,68,.13),0 2px 0 rgba(40,22,68,.25),0 4px 5px rgba(40,22,68,.16),0 9px 14px rgba(40,22,68,.1);
  --dp-key-hi:inset 0 -1.5px 0 rgba(40,22,68,.13),0 3px 0 rgba(40,22,68,.25),0 6px 8px rgba(40,22,68,.18),0 13px 20px rgba(40,22,68,.12);
  --dp-pri:linear-gradient(#7348be,#5d37a1);--dp-pri-line:#4b2a86;--dp-pri-sh:inset 0 1px 0 rgba(255,255,255,.24),0 1px 0 #3a2070,0 3px 6px rgba(52,24,100,.26);
  --dp-ok-t:rgba(31,157,99,.14);--dp-ok-c:#1a7f50;--dp-chk-t:rgba(232,144,42,.16);--dp-chk-c:#b4600f;--dp-no-t:rgba(200,20,60,.1);--dp-no-c:#b8433f;--dp-sky-t:rgba(74,160,240,.16);--dp-sky-c:#2f6fd0;--dp-lav-t:rgba(106,63,181,.12);--dp-lav-c:#6a3fb5;
  width:min(1040px,100%);background:var(--dp-card);color:var(--dp-ink2);border-radius:20px;border:1px solid var(--dp-line);box-shadow:0 2px 0 rgba(40,22,68,.08),0 18px 48px rgba(20,10,40,.28);
  padding:16px;display:flex;flex-direction:column;gap:14px;font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;animation:dpRise .34s cubic-bezier(.2,.9,.25,1.2) both;margin:auto 0}
body[data-theme="night"] .dp{--dp-card:#201a2b;--dp-well:#1c1626;--dp-ink1:#f6f1fd;--dp-ink2:#d3c9e3;--dp-ink3:#a99cc1;--dp-line:rgba(205,184,240,.11);--dp-acc:#b79ce6;
  --dp-head:linear-gradient(160deg,#241a33,#1b1526 55%,#221830);--dp-key:linear-gradient(#2a2239,#251e33);
  --dp-key-sh:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.75),0 4px 5px rgba(0,0,0,.5),0 9px 14px rgba(0,0,0,.36);
  --dp-key-hi:inset 0 1px 0 rgba(255,255,255,.1),inset 0 -2px 0 rgba(0,0,0,.4),0 3px 0 rgba(0,0,0,.7),0 7px 10px rgba(0,0,0,.5);
  --dp-pri:linear-gradient(#7a56c8,#5b3aa1);--dp-pri-line:#2c1956;--dp-pri-sh:inset 0 1px 0 rgba(255,255,255,.14),0 1px 0 #170b30,0 3px 6px rgba(0,0,0,.45);
  --dp-ok-t:rgba(64,192,128,.15);--dp-ok-c:#6fd8a2;--dp-chk-t:rgba(240,176,96,.15);--dp-chk-c:#f0b060;--dp-no-t:rgba(240,120,120,.14);--dp-no-c:#f08a86;--dp-sky-t:rgba(124,196,255,.15);--dp-sky-c:#7cc4ff;--dp-lav-t:rgba(183,156,230,.15);--dp-lav-c:#b79ce6}
body[data-theme="night"] .dp-card b{color:#f6f1fd}body[data-theme="night"] .dp-card small{color:#d3c9e3}body[data-theme="night"] .dp-days{color:#f0b060;background:rgba(240,176,96,.15)}
.dp button{font:inherit;color:inherit;cursor:pointer}
.dp-key{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:32px;padding:0 14px;border:1px solid var(--dp-line);border-radius:10px;background:var(--dp-key);box-shadow:var(--dp-key-sh);color:var(--dp-ink1);font:600 12.5px/1 var(--dp-sans);transition:transform .3s cubic-bezier(.34,1.35,.64,1),box-shadow .2s}
.dp-key:hover{transform:translateY(-2px);box-shadow:var(--dp-key-hi)}.dp-key:active{transform:translateY(1px)}
.dp-key[aria-pressed="true"],.dp-tab[aria-selected="true"]{background:var(--dp-pri);border-color:var(--dp-pri-line);box-shadow:var(--dp-pri-sh);color:#fff}
.dp-key:focus-visible,.dp-tab:focus-visible,.dp-step:focus-visible{outline:3px solid var(--dp-acc);outline-offset:2px}
.dp-chip{display:inline-flex;align-items:center;font:600 11.5px/1 var(--dp-sans);padding:5px 9px;border-radius:999px;white-space:nowrap}
.dp-chip.ok{background:var(--dp-ok-t);color:var(--dp-ok-c)}.dp-chip.chk{background:var(--dp-chk-t);color:var(--dp-chk-c)}.dp-chip.no{background:var(--dp-no-t);color:var(--dp-no-c)}.dp-chip.sky{background:var(--dp-sky-t);color:var(--dp-sky-c)}.dp-chip.lav{background:var(--dp-lav-t);color:var(--dp-lav-c)}
.dp-head{background:var(--dp-head);border:1px solid var(--dp-line);border-radius:18px;padding:18px 20px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:14px;align-items:center;transition:transform .26s cubic-bezier(.2,.9,.25,1.2)}
.dp-head:hover{transform:translateY(-1.5px)}
@media (max-width:720px){.dp-head{grid-template-columns:minmax(0,1fr)}}
.dp-eye{font:700 10.5px/1 var(--dp-sans);letter-spacing:.18em;text-transform:uppercase;color:var(--dp-ink3)}
.dp h1{font:600 32px/1.1 "Home Cormorant","Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif;color:var(--dp-ink1);margin:6px 0 4px}
.dp-lede{margin:0;max-width:62ch}
.dp-count{display:flex;gap:10px}
.dp-tile{min-width:80px;padding:10px 12px;border-radius:14px;background:var(--dp-card);border:1px solid var(--dp-line);box-shadow:var(--dp-key-sh);text-align:center;transition:transform .3s cubic-bezier(.34,1.35,.64,1)}
.dp-tile:hover{transform:translateY(-2px) rotate(-1deg)}
.dp-tile b{display:block;font:600 30px/1 "Home Cormorant","Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif;color:var(--dp-ink1);font-variant-numeric:lining-nums tabular-nums;margin-bottom:4px}
.dp-tile span{font:600 11px/1.2 var(--dp-sans);color:var(--dp-ink3);letter-spacing:.06em;text-transform:uppercase}
.dp-due{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:13px}
.dp-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between}
.dp-tabs{display:flex;flex-wrap:wrap;gap:8px}
.dp-tab{display:inline-flex;align-items:center;gap:7px;border:1px solid var(--dp-line);background:var(--dp-key);box-shadow:var(--dp-key-sh);color:var(--dp-ink2);font:600 13px/1.25 var(--dp-sans);padding:7px 14px;border-radius:11px;transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s}
.dp-tab:hover{transform:translateY(-2px);box-shadow:var(--dp-key-hi)}
.dp-tab .n{font:700 10.5px/1 var(--dp-sans);padding:3px 6px;border-radius:999px;background:var(--dp-lav-t);color:var(--dp-lav-c)}
.dp-tab[aria-selected="true"] .n{background:rgba(255,255,255,.22);color:#fff}
.dp-pane{border:1px solid var(--dp-line);border-radius:16px;padding:16px;transition:transform .2s cubic-bezier(.34,1.35,.64,1),box-shadow .2s}
.dp-pane:hover{transform:translateY(-1.5px);box-shadow:0 8px 18px rgba(40,22,68,.1)}
.dp-pane h2{font:600 22px/1.2 "Home Cormorant","Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif;color:var(--dp-ink1);margin:0}
.dp-sub{margin:4px 0 0;color:var(--dp-ink3);font-size:13px}
.dp-cmp{display:grid;grid-template-columns:150px minmax(0,1fr) minmax(0,1fr);margin-top:12px;border:1px solid var(--dp-line);border-radius:14px;overflow:hidden}
.dp-cmp > div{padding:11px 13px;border-top:1px solid var(--dp-line);min-width:0;transition:background .2s}
.dp-cmp > .hd{border-top:0;background:var(--dp-well);display:flex;flex-direction:column;gap:6px;align-items:flex-start}
.dp-cmp > .hd .nm{font:600 19px/1.15 "Home Cormorant","Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif;color:var(--dp-ink1)}
.dp-cmp > .hd.lean{box-shadow:inset 0 0 0 2px var(--dp-acc)}
.dp-cmp > .lab{font:600 12.5px/1.35 var(--dp-sans);background:var(--dp-well)}
.dp-cmp .v{font-size:13.2px;display:flex;flex-direction:column;gap:6px;align-items:flex-start}
.dp-cmp .v b{color:var(--dp-ink1);font-weight:650}
.dp-cmp [data-r]:hover{background:var(--dp-lav-t)}
.dp-cmp .folded{display:none}
@media (max-width:760px){.dp-cmp{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.dp-cmp > .lab{grid-column:1/-1}.dp-cmp > .hd.corner{display:none}}
.dp-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:12px}
.dp-row > span{font-size:13px;color:var(--dp-ink3)}
.dp-fine{margin:10px 0 0;color:var(--dp-ink3);font-size:12.3px;line-height:1.5}
.dp-prog{height:10px;border-radius:999px;background:var(--dp-well);box-shadow:inset 0 2px 3px rgba(40,22,68,.2);overflow:hidden;margin:12px 0 4px}
.dp-prog i{display:block;height:100%;background:var(--dp-pri);border-radius:999px;transition:width .5s cubic-bezier(.2,.9,.25,1.2)}
.dp-steps{display:flex;flex-direction:column;gap:9px;margin-top:10px}
.dp-step{display:grid;grid-template-columns:auto 96px minmax(0,1fr);gap:12px;align-items:start;text-align:left;width:100%;padding:11px 13px;border-radius:13px;border:1px solid var(--dp-line);background:var(--dp-well);transition:transform .3s cubic-bezier(.2,.9,.25,1.2),box-shadow .2s}
.dp-step:hover{transform:translateX(3px);box-shadow:var(--dp-key-sh)}
.dp-tick{width:22px;height:22px;border-radius:7px;border:1.5px solid var(--dp-line);background:var(--dp-key);box-shadow:var(--dp-key-sh);display:grid;place-items:center;color:#fff;font:700 13px/1 inherit}
.dp-step[aria-pressed="true"] .dp-tick{background:var(--dp-pri);border-color:var(--dp-pri-line)}
.dp-step[aria-pressed="true"] .dp-what{text-decoration:line-through;text-decoration-color:var(--dp-ink3)}
.dp-when{font:600 12px/1.35 var(--dp-sans);color:var(--dp-ink3);font-variant-numeric:tabular-nums}
.dp-when.now{color:var(--dp-chk-c)}
.dp-what{font:600 13.5px/1.4 var(--dp-sans);color:var(--dp-ink1)}
.dp-how{display:block;font-weight:400;font-size:12.6px;color:var(--dp-ink3);margin-top:3px}
@media (max-width:460px){.dp-step{grid-template-columns:auto minmax(0,1fr)}.dp-when{grid-column:2}}
.dp-src{display:flex;flex-direction:column;gap:9px;margin-top:10px}
.dp-s{padding:10px 12px;border-radius:12px;background:var(--dp-well);border:1px solid var(--dp-line);transition:transform .3s cubic-bezier(.2,.9,.25,1.2)}
.dp-s:hover{transform:translateX(3px)}
.dp-s summary{list-style:none;cursor:pointer;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.dp-s summary::-webkit-details-marker{display:none}
.dp-s summary b{flex:1 1 auto;color:var(--dp-ink1);font-size:13px}
.dp-s summary::after{content:"Show";font:600 11.5px/1 var(--dp-sans);color:var(--dp-acc)}
.dp-s[open] summary::after{content:"Hide"}
.dp-s small{display:block;margin-top:6px;color:var(--dp-ink3);font-size:12.2px;line-height:1.45}
@media (prefers-reduced-motion: reduce){.dp-card,.dp,.dp *,.dp-veil{transition:none!important;animation:none!important}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p323"]="started";}catch(_){}
/* R323 · your plan in Vocatio: see the note at the top of its styles. window.IngDPhil */
(function r323(){
"use strict";
if(window.IngDPhil)return;
var W=window,D=document;
var TONES={ok:1,chk:1,no:1,sky:1,lav:1};
function txt(x,n){return typeof x==="string"?x.slice(0,n||600):"";}
function tone(c){return TONES[c]?c:"";}
/* the plan file, read as data: every field checked, every text kept as text (it is only ever set with textContent) */
function clean(o){
  if(!o||typeof o!=="object"||o.format!=="ingenium-plan")return null;
  var due=Date.parse(o.due);if(!isFinite(due))return null;
  var steps=(Array.isArray(o.steps)?o.steps:[]).filter(function(x){return Array.isArray(x)&&/^\d{4}-\d{2}-\d{2}$/.test(x[0])&&typeof x[1]==="string"&&x[1];}).slice(0,40)
    .map(function(x){return [x[0],txt(x[1],200),txt(x[2],600)];});
  if(!steps.length)return null;
  var cell=function(c){c=Array.isArray(c)?c:[];return [txt(c[0],200),txt(c[1],600),tone(c[2]),txt(c[3],120)];};
  var rows=(Array.isArray(o.rows)?o.rows:[]).filter(Array.isArray).slice(0,30).map(function(r){return [txt(r[0],120),cell(r[1]),cell(r[2])];});
  var ways=[0,1].map(function(i){var w=(Array.isArray(o.ways)&&o.ways[i])||{},dflt=i?"The second way":"The first way";
    return {key:i?"pt":"ft",name:txt(w.name,120)||dflt,chip:txt(w.chip,60),tone:tone(w.tone),lean:txt(w.lean,80)||txt(w.name,80)||dflt};});
  var facts=(Array.isArray(o.facts)?o.facts:[]).filter(Array.isArray).slice(0,30).map(function(f){return [tone(f[0]),txt(f[1],80),txt(f[2],200),txt(f[3],900)];});
  return {format:"ingenium-plan",version:1,title:txt(o.title,120)||"Your plan",card:txt(o.card,160),lede:txt(o.lede,700),due:new Date(due).toISOString(),
    due_short:txt(o.due_short,60),due_text:txt(o.due_text,400),goal:txt(o.goal,300)||txt(o.title,120)||"Your plan",goal_by:txt(o.goal_by,80),
    ways:ways,ways_note:txt(o.ways_note,400),ways_fine:txt(o.ways_fine,400),rows:rows,steps:steps,facts_note:txt(o.facts_note,400),facts:facts};}
function C(){return W.IngCareer&&IngCareer.ui&&typeof IngCareer.state==="function"?IngCareer:null;}
function S(){var c=C();return c?c.state():null;}
function mine(){try{return !!(C()&&IngCareer.ui.isMe());}catch(e){return false;}}
function save(){try{IngCareer.ui.save();}catch(e){try{saveState();}catch(x){}}}
function say(m){try{IngCareer.ui.say(m);}catch(e){}}
function st(){var s=S();if(!s)return {lean:""};if(!s.dphil||typeof s.dphil!=="object")s.dphil={lean:"",goal:""};return s.dphil;}
function P(){var p=st().plan;return p&&p.format==="ingenium-plan"&&Array.isArray(p.steps)&&p.steps.length?p:null;}
function STEPS(){var p=P();return p?p.steps:[];}
function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function days(){var p=P();return p?Math.max(0,Math.ceil((Date.parse(p.due)-Date.now())/864e5)):0;}
function dayOf(s){var d=new Date(s+"T12:00:00Z");return d.toLocaleDateString("en-GB",{weekday:"short",day:"numeric",month:"short",timeZone:"UTC"});}
function longDay(s){var d=new Date(s+"T12:00:00Z");return d.toLocaleDateString("en-GB",{day:"numeric",month:"long",year:"numeric",timeZone:"UTC"});}
/* the steps are a goal in Goals and plan: one record (made when the plan is first opened, from the plan on this device) */
function goal(make){var s=S();if(!s)return null;if(!Array.isArray(s.goals))s.goals=[];var p=st(),pl=P(),g=null;
  if(p.goal)g=s.goals.filter(function(x){return x.id===p.goal;})[0]||null;
  if(!g)g=s.goals.filter(function(x){return x&&x.dphil;})[0]||null;
  if(!g&&make&&pl){var uid=function(pre){try{return IngCareer.ui.uid(pre);}catch(e){return pre+Date.now().toString(36)+Math.random().toString(36).slice(2,6);}};
    g={id:uid("g"),text:pl.goal,kind:"academic",by:pl.goal_by||longDay(pl.due.slice(0,10)),at:Date.now(),dphil:true,
      steps:pl.steps.map(function(x){return {id:uid("st"),text:x[1],by:"by "+longDay(x[0]),done:false};})};s.goals.unshift(g);p.goal=g.id;save();
    say("Your plan's "+pl.steps.length+" steps are in Cursus too.");}
  if(g&&p.goal!==g.id){p.goal=g.id;}
  return g;}
function doneOf(g,i){var T=STEPS()[i];var x=T&&g&&g.steps&&g.steps.filter(function(s){return s.text===T[1];})[0];return !!(x&&x.done);}
function setDone(g,i,v){var T=STEPS()[i];var x=T&&g&&g.steps&&g.steps.filter(function(s){return s.text===T[1];})[0];if(x){x.done=!!v;save();}}
function nextI(g){var T=STEPS();for(var i=0;i<T.length;i++)if(!doneOf(g,i))return i;return -1;}
function leanName(k){var p=P();if(!k||!p)return "Not decided";return p.ways[k==="pt"?1:0].lean;}
/* Open your plan file: the file stays the owner's; what it says is checked, then kept on this device alone */
function pick(cls,label){var b=mk("button",cls,label);b.type="button";
  b.addEventListener("click",function(e){e.preventDefault();var f=D.createElement("input");f.type="file";f.accept=".json,application/json";f.style.display="none";
    f.addEventListener("change",function(){var file=f.files&&f.files[0];if(f.parentNode)f.parentNode.removeChild(f);if(!file)return;var r=new FileReader();
      r.onload=function(){var o=null;try{o=clean(JSON.parse(String(r.result)));}catch(x){o=null;}
        if(!o){say("This file is not a plan for Ingenium.");return;}
        st().plan=o;save();say("Your plan is on this device now.");repaintCard();if(V){var pp=V.querySelector(".dp");if(pp)paint(pp,goal(true));}};
      r.readAsText(file);});
    D.body.appendChild(f);f.click();});
  return b;}

/* ---------- the card in 4. Where you could go ---------- */
function card(){var pl=P(),g=goal(false),c=mk("div","dp-card");c.id="dpCard";var t=mk("div","dp-t");
  if(!pl){t.appendChild(mk("b",null,"Your plan"));
    t.appendChild(mk("small",null,g?"Its steps are in Goals and plan. Its details now stay on this device alone: open your plan file to see the whole plan.":"A plan's details stay on this device alone. Open your plan file to bring it in."));
    c.appendChild(t);var o=pick("c-btn pri","Open your plan file");o.id="dpOpen";c.appendChild(o);return c;}
  var T=pl.steps,n=g?nextI(g):0;
  t.appendChild(mk("b",null,pl.title));
  t.appendChild(mk("small",null,(pl.card?pl.card+" · ":"")+"Leaning: "+leanName(st().lean||"")+" · "+(n<0?"All "+T.length+" steps done.":"Next: "+T[n][1]+" (by "+dayOf(T[n][0])+")")));
  c.appendChild(t);var d=mk("span","dp-days");d.appendChild(mk("strong",null,String(days())));d.appendChild(D.createTextNode(pl.due_short?" days to "+pl.due_short:" days left"));c.appendChild(d);
  var k=mk("button","c-btn pri","Open the plan");k.type="button";k.id="dpOpen";k.addEventListener("click",function(e){e.preventDefault();open();});c.appendChild(k);return c;}
function place(){try{if(!mine())return;var w=D.getElementById("csWork");if(!w)return;var h2=w.querySelector(".c-pn-h h2");if(!h2||!/^4\.\s*Where you could go/.test(h2.textContent))return;
  var b=w.querySelector(".c-pn-b");if(!b)return;var old=D.getElementById("dpCard");if(old&&old.parentNode===b)return;if(old)old.remove();b.insertBefore(card(),b.firstChild);}catch(e){}}
function repaintCard(){var old=D.getElementById("dpCard");if(old&&old.parentNode){old.parentNode.replaceChild(card(),old);}}

/* ---------- the plan, in a sheet ---------- */
var V=null,TAB="ways",ROWS_OPEN=false,ALL=false;
function close(){if(!V)return;V.remove();V=null;D.removeEventListener("keydown",esc,true);repaintCard();try{var k=D.getElementById("dpOpen");if(k)k.focus();}catch(e){}}
function esc(e){if(e.key==="Escape"&&V){e.stopPropagation();close();}}
function open(){close();var g=goal(true);V=mk("div","dp-veil");V.addEventListener("click",function(e){if(e.target===V)close();});
  var p=mk("div","dp");p.setAttribute("role","dialog");p.setAttribute("aria-modal","true");p.setAttribute("aria-label",(P()||{}).title||"Your plan");V.appendChild(p);D.body.appendChild(V);
  D.addEventListener("keydown",esc,true);paint(p,g);try{(p.querySelector(".dp-tab[aria-selected=true]")||p.querySelector("button")).focus({preventScroll:true});}catch(e){}}
function paint(p,g){p.innerHTML="";var pl=P();
  /* head */
  var hd=mk("section","dp-head"),l=mk("div");l.appendChild(mk("div","dp-eye","Vocatio · Dux · Where you could go"));
  if(!pl){l.appendChild(mk("h1",null,"Your plan"));
    l.appendChild(mk("p","dp-lede","A plan's details are yours alone: they stay on this device, and Ingenium's own code carries none of them. Open your plan file to bring it in. Your steps in Goals and plan stay as they are."));
    hd.appendChild(l);p.appendChild(hd);var row0=mk("div","dp-row");row0.appendChild(pick("c-btn pri","Open your plan file"));var cl0=mk("button","dp-key","Close");cl0.type="button";cl0.addEventListener("click",close);row0.appendChild(cl0);p.appendChild(row0);return;}
  var T=pl.steps,R=pl.rows;
  l.appendChild(mk("h1",null,pl.title));if(pl.lede)l.appendChild(mk("p","dp-lede",pl.lede));hd.appendChild(l);
  var ct=mk("div","dp-count");var w=Math.floor(days()/7);[[days(),"days"],[w,"weeks"]].forEach(function(x){var t=mk("div","dp-tile");t.appendChild(mk("b",null,String(x[0])));t.appendChild(mk("span",null,x[1]));ct.appendChild(t);});hd.appendChild(ct);
  if(pl.due_text){var du=mk("div","dp-due");du.appendChild(mk("span","dp-chip chk","Deadline"));du.appendChild(D.createTextNode(pl.due_text));hd.appendChild(du);}p.appendChild(hd);
  /* tabs, and Close */
  var bar=mk("div","dp-bar"),tabs=mk("div","dp-tabs");tabs.setAttribute("role","tablist");tabs.setAttribute("aria-label",pl.title);
  var nd=T.filter(function(x,i){return doneOf(g,i);}).length;
  [["ways","Two ways",""],["weeks","The weeks",nd+" of "+T.length],["facts","What was checked",""]].forEach(function(t){var b=mk("button","dp-tab");b.type="button";b.setAttribute("role","tab");b.setAttribute("aria-selected",String(TAB===t[0]));
    b.appendChild(D.createTextNode(t[1]));if(t[2])b.appendChild(mk("span","n",t[2]));b.addEventListener("click",function(){TAB=t[0];paint(p,g);try{p.querySelector(".dp-tab[aria-selected=true]").focus({preventScroll:true});}catch(e){}});tabs.appendChild(b);});
  bar.appendChild(tabs);var cl=mk("button","dp-key","Close");cl.type="button";cl.addEventListener("click",close);bar.appendChild(cl);p.appendChild(bar);
  var pane=mk("section","dp-pane");pane.setAttribute("role","tabpanel");p.appendChild(pane);
  if(TAB==="ways"){pane.appendChild(mk("h2",null,"Two ways, side by side"));if(pl.ways_note)pane.appendChild(mk("p","dp-sub",pl.ways_note));
    var cmp=mk("div","dp-cmp"),lean=st().lean||"";cmp.appendChild(mk("div","hd corner"));
    pl.ways.forEach(function(x){var h=mk("div","hd"+(lean===x.key?" lean":""));h.appendChild(mk("span","nm",x.name));if(x.chip)h.appendChild(mk("span","dp-chip "+x.tone,x.chip));cmp.appendChild(h);});
    R.forEach(function(r,i){var f=i>=3&&!ROWS_OPEN;var lb=mk("div","lab"+(f?" folded":""),r[0]);lb.setAttribute("data-r","");cmp.appendChild(lb);
      [r[1],r[2]].forEach(function(c){var v=mk("div","v"+(f?" folded":""));v.setAttribute("data-r","");v.appendChild(mk("b",null,c[0]));if(c[1])v.appendChild(mk("span",null,c[1]));if(c[3])v.appendChild(mk("span","dp-chip "+c[2],c[3]));cmp.appendChild(v);});});
    pane.appendChild(cmp);
    if(R.length>3){var row=mk("div","dp-row"),mr=mk("button","dp-key",ROWS_OPEN?"Fewer rows":(R.length-3)+" more row"+(R.length-3===1?"":"s"));mr.type="button";mr.setAttribute("aria-expanded",String(ROWS_OPEN));mr.addEventListener("click",function(){ROWS_OPEN=!ROWS_OPEN;paint(p,g);});row.appendChild(mr);pane.appendChild(row);}
    var lr=mk("div","dp-row");lr.appendChild(mk("span",null,"You lean toward:"));
    [["ft",pl.ways[0].lean],["pt",pl.ways[1].lean],["","Not decided"]].forEach(function(x){var b=mk("button","dp-key",x[1]);b.type="button";b.setAttribute("aria-pressed",String(lean===x[0]));
      b.addEventListener("click",function(){st().lean=x[0];save();paint(p,g);});lr.appendChild(b);});pane.appendChild(lr);
    pane.appendChild(mk("p","dp-fine",pl.ways_fine||"Leaning marks a way and changes nothing else."));}
  else if(TAB==="weeks"){pane.appendChild(mk("h2",null,pl.due_short?"The weeks to "+pl.due_short:"The weeks to the deadline"));pane.appendChild(mk("p","dp-sub","The next steps first. Tick a step when it is done: it is ticked in Cursus too."));
    var pg=mk("div","dp-prog"),pi=mk("i");pi.style.width=(nd/T.length*100)+"%";pg.appendChild(pi);pane.appendChild(pg);pane.appendChild(mk("div","dp-sub",nd+" of "+T.length+" done"));
    var n=nextI(g),start=n<0?Math.max(0,T.length-3):n,box=mk("div","dp-steps");
    T.forEach(function(s,i){if(!ALL&&(i<start||i>=start+3))return;var on=doneOf(g,i),b=mk("button","dp-step");b.type="button";b.setAttribute("aria-pressed",String(on));
      b.appendChild(mk("span","dp-tick",on?"✓":""));b.appendChild(mk("span","dp-when"+(i===n?" now":""),(i===n?"Next · ":"")+"By "+dayOf(s[0])));
      var wt=mk("span","dp-what",s[1]);if(s[2])wt.appendChild(mk("span","dp-how",s[2]));b.appendChild(wt);
      b.addEventListener("click",function(){setDone(g,i,!doneOf(g,i));paint(p,g);});box.appendChild(b);});
    pane.appendChild(box);if(T.length>3){var row2=mk("div","dp-row"),ms=mk("button","dp-key",ALL?"Fewer steps":"All "+T.length+" steps");ms.type="button";ms.setAttribute("aria-expanded",String(ALL));
    ms.addEventListener("click",function(){ALL=!ALL;paint(p,g);});row2.appendChild(ms);pane.appendChild(row2);}}
  else{pane.appendChild(mk("h2",null,"What was checked"));if(pl.facts_note)pane.appendChild(mk("p","dp-sub",pl.facts_note));
    var src=mk("div","dp-src");pl.facts.forEach(function(f){var d=mk("details","dp-s"),sm=mk("summary");if(f[1])sm.appendChild(mk("span","dp-chip "+f[0],f[1]));sm.appendChild(mk("b",null,f[2]));d.appendChild(sm);if(f[3])d.appendChild(mk("small",null,f[3]));src.appendChild(d);});pane.appendChild(src);
    /* the plan's own keys: another file in its place, or none on this device */
    var rr=mk("div","dp-row");rr.appendChild(pick("dp-key","Open another plan file"));var rm=mk("button","dp-key","Remove from this device");rm.type="button";rm.id="dpRemove";
    rm.addEventListener("click",function(){if(rm.getAttribute("data-sure")!=="1"){rm.setAttribute("data-sure","1");rm.textContent="Press again to remove it";return;}
      delete st().plan;save();say("The plan's details are gone from this device. Its steps stay in Goals and plan.");paint(p,g);});
    rr.appendChild(rm);pane.appendChild(rr);pane.appendChild(mk("p","dp-fine","This plan's details are kept on this device alone. Ingenium's own code carries none of them."));}}

/* ---------- kept in step with the studio ---------- */
var T0=0;function soon(){if(T0)return;T0=setTimeout(function(){T0=0;place();},60);}
(function wait(n){var cs=D.getElementById("cs");if(W.__ingReady===true&&C()&&cs){try{new MutationObserver(soon).observe(cs,{childList:true,subtree:true});}catch(e){}place();return;}
  if(n<480)setTimeout(function(){wait(n+1);},500);})(0);
W.IngDPhil={version:2,open:open,close:close,goal:goal,place:place,steps:STEPS,days:days,has:function(){return !!P();},clean:clean,
  load:function(o){var c=clean(o);if(!c)return false;st().plan=c;save();repaintCard();return true;}};
})();
;try{window.__ingParts["p323"]="running";}catch(_){}
</script>
