<style id="r424-css">
/* ============ R424 · SCHEDAE, ORGANISED (Ingenium 8.20, 30 November 2026; folded under one key in 8.21, 1 December 2026) ============
   Her words (30 November): "I want to be able to filter through the notes on Schedae's panel and not just have a plain search bar. I want
   that change applied to ALL of my apps where Schedae is present and in use. I want to be able to filter and search through my notes by
   dates and other identifiers."
   8.21, her words (1 December): "The new search filter system inside of Schedae makes the panel looks super crowded and cluttered ... I was
   very clear about wanting the original design of Schedae's panel to be kept intact. I want you to organise these new additions better and
   group them under a small toggle or button that contains everything without taking up so much space inside of the panel".
   So the panel is Schedae's own again (its title, New note, the search, the notes as they always were); a small filter key inside the
   search field opens a compact card with everything: when (any time, today, this week, this month, older), which (all, pinned, put away),
   the paper (a dot for each paper in use), the order (newest first, oldest first, A to Z), and two choices of what the list shows (the days
   as headings, the date on each note). The key wears a dot while a filter is on. The choices hold while the app is open; nothing about a
   note changes. */
#schedaePanel .sch-sw{position:relative;display:block}
#schedaePanel .sch-sw>.sch-search{padding-right:40px}
/* 8.21, her words (1 December): "I don't like how flat the new buttons and sections look on the Schedae panel. I also want you to redesign
   because it looks the same and I hate it. It triggers my AuDHD sensory issues". So the filter card is calm and in relief: four raised tiles,
   each showing its one choice (When, Which, Paper, Order); a tile opens its own few choices beneath, one tile at a time, the chosen one
   sunk with a ring and a dot; two switches; the count and Clear. Never a field of identical pills. */
#schedaePanel .sch-fkey{position:absolute;right:5px;top:50%;margin-top:-12px;width:28px;height:24px;display:grid;place-items:center;padding:0;cursor:pointer;
  border-radius:8px;color:var(--ink-2,#3b3550);background:linear-gradient(180deg,#fff,#f1edf7);border:1px solid rgba(80,60,120,.16);
  box-shadow:inset 0 1px 0 #fff,0 2px 0 rgba(80,60,120,.14),0 3px 7px rgba(80,60,120,.12);transition:transform .16s ease,box-shadow .16s ease,color .16s ease}
#schedaePanel .sch-fkey svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
#schedaePanel .sch-fkey:hover{transform:translateY(-1.5px);box-shadow:inset 0 1px 0 #fff,0 3px 0 rgba(80,60,120,.15),0 6px 12px rgba(80,60,120,.16);color:var(--accent,#6a3fb5)}
#schedaePanel .sch-fkey:active,#schedaePanel .sch-fkey[aria-expanded="true"]{transform:translateY(1px);color:var(--accent,#6a3fb5);
  box-shadow:inset 0 2px 4px rgba(80,60,120,.2),0 0 0 2px var(--accent,#6a3fb5)}
#schedaePanel .sch-fkey .sch-fdot{position:absolute;right:-3px;top:-3px;width:8px;height:8px;border-radius:50%;background:var(--accent,#6a3fb5);
  box-shadow:0 0 0 2px var(--card-hi,#fff);display:none}
#schedaePanel .sch-fkey.on .sch-fdot{display:block}
#schedaePanel .sch-pop{position:absolute;left:-3px;right:-3px;top:calc(100% + 6px);z-index:5;display:none;flex-direction:column;gap:8px;padding:9px 10px 9px;
  border-radius:15px;background:linear-gradient(180deg,var(--card-hi,#fff),#f7f4fb);border:1px solid rgba(80,60,120,.13);
  box-shadow:inset 0 1px 0 #fff,0 3px 0 rgba(80,60,120,.1),0 18px 36px rgba(80,60,120,.22)}
#schedaePanel .sch-pop.open{display:flex;animation:schIn .18s ease-out}
@keyframes schIn{from{opacity:0;transform:translateY(-5px)}to{opacity:1;transform:none}}
#schedaePanel .sch-phead{display:flex;align-items:center;justify-content:space-between;padding:0 2px 0 3px}
#schedaePanel .sch-ptitle{font:600 12.5px/1.2 var(--sans,system-ui);color:var(--ink-1,#231a31);letter-spacing:.01em}
#schedaePanel .sch-tiles{display:grid;grid-template-columns:1fr 1fr;gap:8px}
#schedaePanel .sch-tile{position:relative;display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-rows:auto auto;column-gap:7px;row-gap:4px;
  align-items:center;text-align:left;min-width:0;padding:6px 10px 7px 7px;border-radius:12px;cursor:pointer;color:var(--ink-1,#231a31);
  background:linear-gradient(180deg,#fff,#f3eff9);border:1px solid rgba(80,60,120,.14);
  box-shadow:inset 0 1px 0 #fff,0 2px 0 rgba(80,60,120,.13),0 6px 12px rgba(80,60,120,.1);transition:transform .16s ease,box-shadow .16s ease,background .16s ease}
#schedaePanel .sch-tile:hover{transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff,0 3px 0 rgba(80,60,120,.14),0 10px 18px rgba(80,60,120,.16)}
#schedaePanel .sch-tile:active{transform:translateY(1px);box-shadow:inset 0 2px 4px rgba(80,60,120,.18),0 1px 0 rgba(80,60,120,.1)}
#schedaePanel .sch-tile[aria-expanded="true"]{transform:translateY(1px);background:linear-gradient(180deg,#efe9f8,#faf8fd);
  box-shadow:inset 0 2px 5px rgba(80,60,120,.16),0 0 0 2px var(--accent,#6a3fb5)}
#schedaePanel .sch-ti{grid-row:1;grid-column:1;width:22px;height:22px;border-radius:7px;display:grid;place-items:center;color:var(--accent,#6a3fb5);
  background:linear-gradient(180deg,rgba(106,63,181,.13),rgba(106,63,181,.05));box-shadow:inset 0 1px 0 rgba(255,255,255,.8),0 1px 0 rgba(80,60,120,.12)}
#schedaePanel .sch-ti svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
#schedaePanel .sch-tl{grid-row:1;grid-column:2;font:600 9px/1 var(--sans,system-ui);letter-spacing:.15em;text-transform:uppercase;color:var(--ink-3,#6b6577)}
#schedaePanel .sch-tv{grid-row:2;grid-column:1/span 2;padding-left:2px;font:600 12.5px/1.15 var(--sans,system-ui);color:var(--ink-1,#231a31);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#schedaePanel .sch-tile.chg .sch-tv{color:var(--accent,#6a3fb5)}
#schedaePanel .sch-tray{display:grid;grid-template-columns:1fr 1fr;gap:7px;padding:8px;border-radius:12px;
  background:rgba(80,60,120,.055);box-shadow:inset 0 1px 3px rgba(80,60,120,.14),inset 0 -1px 0 rgba(255,255,255,.7)}
#schedaePanel .sch-tray[hidden],#schedaePanel .sch-tiles[hidden],#schedaePanel .sch-tgs[hidden],#schedaePanel .sch-pfoot[hidden],#schedaePanel .sch-px[hidden]{display:none}
#schedaePanel .sch-phead{gap:8px}#schedaePanel .sch-ptitle{flex:1 1 auto}
#schedaePanel .sch-back{font-size:18px;line-height:1;padding-bottom:2px}
#schedaePanel .sch-opt{display:flex;align-items:center;gap:7px;min-width:0;padding:7px 9px 7px 8px;border-radius:10px;cursor:pointer;text-align:left;
  font:600 11.5px/1.15 var(--sans,system-ui);color:var(--ink-2,#3b3550);background:linear-gradient(180deg,#fff,#f5f2f9);border:1px solid rgba(80,60,120,.13);
  box-shadow:inset 0 1px 0 #fff,0 2px 0 rgba(80,60,120,.12),0 4px 8px rgba(80,60,120,.08);transition:transform .15s ease,box-shadow .15s ease}
#schedaePanel .sch-opt>span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#schedaePanel .sch-opt:hover{transform:translateY(-1.5px);box-shadow:inset 0 1px 0 #fff,0 3px 0 rgba(80,60,120,.13),0 7px 12px rgba(80,60,120,.13)}
#schedaePanel .sch-opt:active{transform:translateY(1px);box-shadow:inset 0 2px 4px rgba(80,60,120,.18)}
#schedaePanel .sch-opt[aria-checked="true"]{transform:translateY(1px);color:var(--ink-1,#231a31);background:linear-gradient(180deg,#f0eaf9,#faf8fd);
  box-shadow:inset 0 2px 4px rgba(80,60,120,.15),0 0 0 2px var(--accent,#6a3fb5)}
#schedaePanel .sch-ck{width:14px;height:14px;border-radius:50%;flex:none;border:1.5px solid rgba(80,60,120,.32);background:#fff;box-shadow:inset 0 1px 2px rgba(80,60,120,.18)}
#schedaePanel .sch-opt[aria-checked="true"] .sch-ck{border-color:var(--accent,#6a3fb5);background:var(--accent,#6a3fb5);box-shadow:inset 0 0 0 2.5px #fff}
#schedaePanel .sch-sws{width:14px;height:14px;border-radius:50%;flex:none;border:1px solid rgba(0,0,0,.2);box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 1px 2px rgba(0,0,0,.15)}
#schedaePanel .sch-tgs{display:flex;flex-direction:column;gap:5px;padding:0 3px}
#schedaePanel .sch-tg{display:flex;align-items:center;justify-content:space-between;gap:10px;font:500 12px/1.25 var(--sans,system-ui);color:var(--ink-2,#3b3550);cursor:pointer}
#schedaePanel .sch-tog{position:relative;width:36px;height:20px;border-radius:999px;flex:none;padding:0;cursor:pointer;border:1px solid rgba(80,60,120,.2);
  background:linear-gradient(180deg,#e6e0ef,#f5f2f9);box-shadow:inset 0 1px 3px rgba(80,60,120,.24);transition:background .18s ease}
#schedaePanel .sch-tog i{position:absolute;top:1.5px;left:2px;width:15px;height:15px;border-radius:50%;background:linear-gradient(180deg,#fff,#eee9f5);
  box-shadow:0 1px 0 rgba(80,60,120,.2),0 2px 5px rgba(80,60,120,.28);transition:left .18s ease}
#schedaePanel .sch-tog:hover i{box-shadow:0 1px 0 rgba(80,60,120,.2),0 3px 7px rgba(80,60,120,.34)}
#schedaePanel .sch-tog[aria-checked="true"]{background:linear-gradient(180deg,var(--accent,#6a3fb5),var(--accent,#6a3fb5));border-color:transparent;box-shadow:inset 0 1px 3px rgba(0,0,0,.25)}
#schedaePanel .sch-tog[aria-checked="true"] i{left:17px}
#schedaePanel .sch-pfoot{display:flex;align-items:center;gap:8px;padding:7px 2px 0 3px;border-top:1px solid rgba(80,60,120,.1)}
#schedaePanel .sch-count{font-size:11.5px;color:var(--ink-3,#6b6577)}
#schedaePanel .sch-clear,#schedaePanel .sch-px{cursor:pointer;color:var(--ink-2,#3b3550);background:linear-gradient(180deg,#fff,#f2eef8);border:1px solid rgba(80,60,120,.15);
  box-shadow:inset 0 1px 0 #fff,0 2px 0 rgba(80,60,120,.13),0 4px 8px rgba(80,60,120,.1);transition:transform .15s ease,box-shadow .15s ease}
#schedaePanel .sch-clear{margin-left:auto;font:600 11.5px/1 var(--sans,system-ui);padding:6px 12px;border-radius:9px}
#schedaePanel .sch-px{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;padding:0;font:400 15px/1 var(--sans,system-ui)}
#schedaePanel .sch-clear:hover,#schedaePanel .sch-px:hover{transform:translateY(-1.5px);box-shadow:inset 0 1px 0 #fff,0 3px 0 rgba(80,60,120,.14),0 7px 12px rgba(80,60,120,.15)}
#schedaePanel .sch-clear:active,#schedaePanel .sch-px:active{transform:translateY(1px);box-shadow:inset 0 2px 4px rgba(80,60,120,.2)}
#schedaePanel .sch-clear[disabled]{opacity:.5;cursor:default;transform:none}
#schedaePanel .sch-sec{font:600 9.5px/1 var(--sans,system-ui);letter-spacing:.16em;text-transform:uppercase;color:var(--ink-3,#6b6577);margin:10px 4px 5px}
#schedaePanel .sch-sec:first-child{margin-top:2px}
#schedaePanel .sch-when{font-size:10.5px;line-height:1.3;color:var(--ink-3,#6b6577);margin:1px 0 0 0}
#schedaePanel .sch-none{font-size:12.5px;color:var(--ink-3,#6b6577);padding:10px 4px}
/* by night: the same relief, in the night's own colours */
body[data-theme="night"] #schedaePanel .sch-pop{background:linear-gradient(180deg,#2b2338,#211a2c);border-color:rgba(255,255,255,.09);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 3px 0 rgba(0,0,0,.45),0 18px 38px rgba(0,0,0,.55)}
body[data-theme="night"] #schedaePanel .sch-fkey,body[data-theme="night"] #schedaePanel .sch-tile,body[data-theme="night"] #schedaePanel .sch-opt,
body[data-theme="night"] #schedaePanel .sch-clear,body[data-theme="night"] #schedaePanel .sch-px{color:var(--ink-1,#ece8f2);
  background:linear-gradient(180deg,rgba(255,255,255,.11),rgba(255,255,255,.045));border-color:rgba(255,255,255,.11);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.1),0 2px 0 rgba(0,0,0,.5),0 6px 12px rgba(0,0,0,.32)}
body[data-theme="night"] #schedaePanel .sch-tile:hover,body[data-theme="night"] #schedaePanel .sch-opt:hover,body[data-theme="night"] #schedaePanel .sch-clear:hover,
body[data-theme="night"] #schedaePanel .sch-px:hover,body[data-theme="night"] #schedaePanel .sch-fkey:hover{box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 3px 0 rgba(0,0,0,.5),0 10px 18px rgba(0,0,0,.4)}
body[data-theme="night"] #schedaePanel .sch-tile[aria-expanded="true"],body[data-theme="night"] #schedaePanel .sch-opt[aria-checked="true"],
body[data-theme="night"] #schedaePanel .sch-fkey[aria-expanded="true"]{background:linear-gradient(180deg,rgba(0,0,0,.22),rgba(255,255,255,.04));
  box-shadow:inset 0 2px 5px rgba(0,0,0,.45),0 0 0 2px var(--accent,#9a7be0)}
body[data-theme="night"] #schedaePanel .sch-tv,body[data-theme="night"] #schedaePanel .sch-ptitle{color:var(--ink-1,#ece8f2)}
body[data-theme="night"] #schedaePanel .sch-ti{background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,.04));box-shadow:inset 0 1px 0 rgba(255,255,255,.1),0 1px 0 rgba(0,0,0,.4)}
body[data-theme="night"] #schedaePanel .sch-tray{background:rgba(0,0,0,.2);box-shadow:inset 0 1px 4px rgba(0,0,0,.45),inset 0 -1px 0 rgba(255,255,255,.05)}
body[data-theme="night"] #schedaePanel .sch-ck{background:rgba(0,0,0,.25);border-color:rgba(255,255,255,.3)}
body[data-theme="night"] #schedaePanel .sch-opt[aria-checked="true"] .sch-ck{box-shadow:inset 0 0 0 2.5px #2b2338}
body[data-theme="night"] #schedaePanel .sch-tog{background:rgba(0,0,0,.3);border-color:rgba(255,255,255,.13);box-shadow:inset 0 1px 3px rgba(0,0,0,.5)}
body[data-theme="night"] #schedaePanel .sch-tog i{background:linear-gradient(180deg,#f4f1f8,#d9d3e2)}
body[data-theme="night"] #schedaePanel .sch-tg{color:var(--ink-2,#d4cfdc)}
body[data-theme="night"] #schedaePanel .sch-pfoot{border-top-color:rgba(255,255,255,.08)}
body[data-theme="night"] #schedaePanel .sch-fkey .sch-fdot{box-shadow:0 0 0 2px #241b30}
@media (prefers-reduced-motion:reduce){#schedaePanel .sch-tile,#schedaePanel .sch-opt,#schedaePanel .sch-fkey,#schedaePanel .sch-clear,#schedaePanel .sch-px,
  #schedaePanel .sch-tog,#schedaePanel .sch-tog i{transition:none}#schedaePanel .sch-pop.open{animation:none}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p424"]="started";}catch(_){}
(function(){"use strict";
if(window.__r424)return;window.__r424=1;
var F={when:"all",which:"all",col:"",sort:"new",group:false,dates:false};
var DEF={when:"all",which:"all",col:"",sort:"new"};
var SEC=[["today","Today"],["yesterday","Yesterday"],["week","Earlier this week"],["month","Earlier this month"],["older","Older"]];
var FUNNEL='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5h16l-6.2 7.3v5.4l-3.6 1.8v-7.2z"/></svg>';
function day0(t){var d=new Date(t);d.setHours(0,0,0,0);return d.getTime();}
function whenOf(ts){var now=Date.now(),t0=day0(now);ts=+ts||0;
  if(ts>=t0)return "today";if(ts>=t0-864e5)return "yesterday";if(ts>=t0-6*864e5)return "week";
  var a=new Date(ts),b=new Date(now);if(a.getMonth()===b.getMonth()&&a.getFullYear()===b.getFullYear())return "month";return "older";}
function fmt(ts){ts=+ts||0;if(!ts)return "";var d=new Date(ts),k=whenOf(ts),hm="";
  try{hm=d.toLocaleTimeString([],{hour:"numeric",minute:"2-digit"});}catch(e){hm=d.getHours()+":"+("0"+d.getMinutes()).slice(-2);}
  if(k==="today")return "Today, "+hm;if(k==="yesterday")return "Yesterday, "+hm;
  try{return d.toLocaleDateString([],k==="older"?{day:"numeric",month:"long",year:"numeric"}:{weekday:"long",day:"numeric",month:"long"})+", "+hm;}catch(e){return d.toDateString();}}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function paperName(id){try{return typeof stickyName==="function"?stickyName(id):id;}catch(e){return id;}}
function paperBg(id){try{return typeof stickyColorBg==="function"?stickyColorBg(id):"";}catch(e){return "";}}
function filtered(){return F.when!==DEF.when||F.which!==DEF.which||F.col!==DEF.col||F.sort!==DEF.sort;}
function enhance(panel){
  if(!panel||panel.__r424)return;
  var list=panel.querySelector(".schedae-list");if(!list)return;
  var notes=(window.state&&state.notes)||[],rows=[].slice.call(list.querySelectorAll(".sch-row"));
  if(!rows.length||rows.length!==notes.length)return;
  panel.__r424=1;
  /* each note knows when it was written: its row says so when asked, and always in its tip */
  rows.forEach(function(r,i){var n=notes[i]||{};r.__n=n;var when=fmt(n.ts);if(when&&!r.title)r.title=when;
    var pv=r.querySelector(".sch-pv"),w=el("div","sch-when",when);w.hidden=!F.dates;r.__when=w;
    if(pv&&pv.parentNode)pv.parentNode.insertBefore(w,pv.nextSibling);else r.appendChild(w);});
  var search=panel.querySelector(".sch-search");if(!search)return;
  /* the search keeps its place; the filter key stands inside it, at its right end */
  var sw=el("span","sch-sw");search.parentNode.insertBefore(sw,search);sw.appendChild(search);
  var key=el("button","sch-fkey");key.type="button";key.innerHTML=FUNNEL+'<i class="sch-fdot"></i>';
  key.setAttribute("aria-label","Filter the notes");key.title="Filter the notes: when, which, paper, order";key.setAttribute("aria-expanded","false");
  sw.appendChild(key);
  var pop=el("div","sch-pop");pop.setAttribute("role","group");pop.setAttribute("aria-label","Filter the notes");sw.appendChild(pop);
  var head=el("div","sch-phead"),px=el("button","sch-px","×"),back=el("button","sch-px sch-back","‹"),ttl=el("span","sch-ptitle","Filter notes");
  px.type="button";px.setAttribute("aria-label","Close the filters");back.type="button";back.setAttribute("aria-label","Back to the filters");back.hidden=true;
  head.appendChild(back);head.appendChild(ttl);head.appendChild(px);pop.appendChild(head);
  /* the papers in use, each a choice of its own */
  var used=[];notes.forEach(function(n){var c=n.color||"";if(c&&used.indexOf(c)<0)used.push(c);});
  var KINDS=[
    {k:"when",lab:"When",icon:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12.5" r="7.8"/><path d="M12 8.4v4.3l2.9 1.8"/></svg>',
      opts:[["all","Any time"],["today","Today"],["week","This week"],["month","This month"],["older","Older"]]},
    {k:"which",lab:"Which",icon:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.2 4.5h5.6l-.9 4.6 2.8 2.9H7.3l2.8-2.9z"/><path d="M12 12v7.5"/></svg>',
      opts:[["all","All notes"],["pinned","Pinned"],["away","Put away"]]},
    {k:"col",lab:"Paper",icon:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 4.5h8l3 3v12h-11z"/><path d="M14.5 4.5v3h3"/></svg>',
      opts:[["","Every paper"]].concat(used.map(function(c){return [c,paperName(c),paperBg(c)];}))},
    {k:"sort",lab:"Order",icon:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 18.5v-13M5 8.5l3-3 3 3M16 5.5v13M13 15.5l3 3 3-3"/></svg>',
      opts:[["new","Newest first"],["old","Oldest first"],["az","A to Z"]]}];
  var tgs=el("div","sch-tgs"),foot=el("div","sch-pfoot");
  var tiles=el("div","sch-tiles"),tray=el("div","sch-tray"),openK="";tray.hidden=true;tray.setAttribute("role","radiogroup");pop.appendChild(tiles);pop.appendChild(tray);
  function label(K){for(var i=0;i<K.opts.length;i++)if(K.opts[i][0]===F[K.k])return K.opts[i][1];return K.opts[0][1];}
  KINDS.forEach(function(K){var t=el("button","sch-tile");t.type="button";t.setAttribute("aria-expanded","false");t.setAttribute("data-k",K.k);
    t.innerHTML='<i class="sch-ti">'+K.icon+'</i>';t.appendChild(el("span","sch-tl",K.lab));var v=el("b","sch-tv");t.appendChild(v);
    K.tile=t;K.val=v;t.onclick=function(e){show(openK===K.k?"":K.k,e&&e.detail===0);};tiles.appendChild(t);});
  function tilesNow(){KINDS.forEach(function(K){K.val.textContent=label(K);K.tile.classList.toggle("chg",F[K.k]!==DEF[K.k]);
    K.tile.setAttribute("aria-label",K.lab+": "+label(K));});}
  /* one thing at a time: a tile pressed, its few choices stand where the tiles were, under its own name with a back key; a choice made,
     the tiles come back, the tile showing it */
  function show(k,keyed){var was=openK;openK=k;KINDS.forEach(function(K){K.tile.setAttribute("aria-expanded",K.k===k?"true":"false");});
    while(tray.firstChild)tray.removeChild(tray.firstChild);tray.hidden=!k;tiles.hidden=!!k;tgs.hidden=!!k;foot.hidden=!!k;back.hidden=!k;
    if(!k){ttl.textContent="Filter notes";if(was&&keyed){var t0=pop.querySelector('.sch-tile[data-k="'+was+'"]');try{t0&&t0.focus({preventScroll:true});}catch(e){}}return;}
    var K=KINDS.filter(function(x){return x.k===k;})[0];tray.setAttribute("aria-label",K.lab);ttl.textContent=K.lab;
    K.opts.forEach(function(o){var b=el("button","sch-opt");b.type="button";b.setAttribute("role","radio");b.setAttribute("aria-checked",F[k]===o[0]?"true":"false");
      if(k==="col"&&o[0]){var d=el("i","sch-sws");d.style.background=o[2]||"";d.setAttribute("data-paper-dot",o[0]);b.appendChild(d);}else b.appendChild(el("i","sch-ck"));
      b.appendChild(el("span","",o[1]));b.onclick=function(e){F[k]=o[0];[].forEach.call(tray.querySelectorAll(".sch-opt"),function(x){x.setAttribute("aria-checked",x===b?"true":"false");});render();
        var keyed=e&&e.detail===0;setTimeout(function(){if(openK===k)show("",keyed);},170);};
      tray.appendChild(b);});
    if(keyed){var f=tray.querySelector('.sch-opt[aria-checked="true"]')||tray.querySelector(".sch-opt");try{f&&f.focus({preventScroll:true});}catch(e){}}}
  /* what the list shows: two switches */
  [["group","The days as headings"],["dates","The date on each note"]].forEach(function(o){var row=el("div","sch-tg"),sp=el("span","",o[1]),b=el("button","sch-tog");
    b.type="button";b.setAttribute("role","switch");b.setAttribute("aria-label",o[1]);b.setAttribute("aria-checked",F[o[0]]?"true":"false");b.appendChild(el("i"));
    b.onclick=function(e){e.preventDefault();F[o[0]]=!F[o[0]];b.setAttribute("aria-checked",F[o[0]]?"true":"false");render();};
    row.appendChild(sp);row.appendChild(b);row.addEventListener("click",function(e){if(e.target!==b&&!b.contains(e.target)){e.preventDefault();b.click();}});tgs.appendChild(row);});
  pop.appendChild(tgs);
  var count=el("span","sch-count"),clear=el("button","sch-clear","Clear");clear.type="button";
  clear.onclick=function(){F.when=DEF.when;F.which=DEF.which;F.sort=DEF.sort;F.col=DEF.col;render();};
  foot.appendChild(count);foot.appendChild(clear);pop.appendChild(foot);
  function open(on,keyed){pop.classList.toggle("open",on);key.setAttribute("aria-expanded",on?"true":"false");if(!on)show("");
    if(on&&keyed){var f=tiles.querySelector(".sch-tile");try{f&&f.focus({preventScroll:true});}catch(e){}}}
  px.onclick=function(){open(false);try{key.focus();}catch(e){}};
  back.onclick=function(e){show("",e&&e.detail===0);};
  key.onclick=function(e){e.stopPropagation();open(!pop.classList.contains("open"),e&&e.detail===0);};
  pop.addEventListener("click",function(e){e.stopPropagation();});
  panel.addEventListener("click",function(){if(pop.classList.contains("open"))open(false);});
  panel.addEventListener("keydown",function(e){if(e.key!=="Escape"||!pop.classList.contains("open"))return;e.stopPropagation();
    if(openK){show("",true);}else{open(false);try{key.focus();}catch(x){}}},true);
  search.oninput=render;search.setAttribute("placeholder","Search notes…");
  function render(){
    var q=String(search.value||"").toLowerCase().trim();
    var shown=rows.filter(function(r){var n=r.__n||{},k=whenOf(n.ts);
      if(q&&String(r.getAttribute("data-pv")||"").indexOf(q)<0&&String(n.text||"").toLowerCase().indexOf(q)<0)return false;
      if(F.when==="today"&&k!=="today")return false;
      if(F.when==="week"&&!(k==="today"||k==="yesterday"||k==="week"))return false;
      if(F.when==="month"&&k==="older")return false;
      if(F.when==="older"&&k!=="older")return false;
      if(F.which==="pinned"&&!n.pinned)return false;
      if(F.which==="away"&&n.pinned)return false;
      if(F.col&&n.color!==F.col)return false;
      return true;});
    var order=shown.slice().sort(function(a,b){var x=a.__n||{},y=b.__n||{};
      if(F.sort==="az")return String(a.getAttribute("data-pv")||"").localeCompare(String(b.getAttribute("data-pv")||""));
      return F.sort==="old"?(+x.ts||0)-(+y.ts||0):(+y.ts||0)-(+x.ts||0);});
    rows.forEach(function(r){if(r.__when)r.__when.hidden=!F.dates;});
    while(list.firstChild)list.removeChild(list.firstChild);
    if(!order.length){list.appendChild(el("div","sch-none","No note matches. Clear the search, or the filters under the filter key."));}
    else if(F.sort==="az"||!F.group){order.forEach(function(r){list.appendChild(r);});}
    else{var groups={};order.forEach(function(r){var k=whenOf((r.__n||{}).ts);(groups[k]=groups[k]||[]).push(r);});
      var secs=F.sort==="old"?SEC.slice().reverse():SEC;
      secs.forEach(function(s){var g=groups[s[0]];if(!g)return;list.appendChild(el("div","sch-sec",s[1]));g.forEach(function(r){list.appendChild(r);});});}
    count.textContent=order.length===rows.length?(rows.length+(rows.length===1?" note":" notes")):(order.length+" of "+rows.length+" notes");
    var on=filtered();key.classList.toggle("on",on);tilesNow();clear.disabled=!on;
    key.title=on?"Filters on: "+order.length+" of "+rows.length+" notes shown":"Filter the notes: when, which, paper, order";
  }
  render();
}
/* every time Schedae opens, however it is opened (its key, the side key, a note's Notes list) */
try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var a=ms[i].addedNodes;for(var j=0;j<a.length;j++){var n=a[j];if(n.nodeType!==1)continue;
  var p=n.id==="schedaePanel"?n:(n.querySelector&&n.querySelector("#schedaePanel"));if(p)try{enhance(p);}catch(e){}}}}).observe(document.body,{childList:true,subtree:false});}catch(e){}
window.IngSchedaeFilters={enhance:enhance,state:F};
})();
;try{window.__ingParts["p424"]="running";}catch(_){}
</script>
