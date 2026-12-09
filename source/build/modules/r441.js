<style id="r441-css">
/* ============ R441 · THE LANGUAGE IN THE TOP BAR, UNDER ITS FLAG (Ingenium 8.40, Phaistos 3.32, 8 December 2026) ============
   Her words (8 December 2026): "I want you to add it to the top bar of both Ingenium and Phaistos with the flat emoji or some combination
   of the way it done on Clavis' menu panel since Ingenium's and Phaistos' languages are set to expand to at least 7 languages and
   counting"; and, the same day: "The language chooser for both Ingenium and Phaistos need to be moved to the top bar under the little flag
   emoji the same way it is done on Carpe Diem or some mixture of how it is done on Clavis but with room to grow since I am expecting both
   apps to be translated to at least 7 languages."
   So the language is chosen in the top bar, as Carpe Diem chooses it: a small key, last on the bar, carrying the flag of the language in
   use. Pressed, it opens a panel in the top bar's own dress (the Who answers panel's, .wa-pop), as Clavis's menu lists its languages: the
   globe and the word Language, then every language the app carries, each a raised key with its flag and its name in its own words (and,
   under it, its name in the language in use). The list grows by itself as languages are added (lang/languages.json): one column for up to
   four, two from five, three from ten. The flags are flat drawings carried in the page, not the system's emoji, so they look the same on a
   Mac, on Windows (which draws no flags of its own) and on a tablet. The chosen language is the seated key, filled as a chosen key is
   (Ingenium's amethyst, Phaistos's gold), with a tick. The Settings card that held the chooser since 8.39 (modules/r434.js) is gone.
   8.45: the flags are lent to the door's own flag key (modules/r444.js), so a language looks the same at the door and in the app. */
#topTools .cl-key.ing-lk{padding:0 7px;gap:0;min-width:0}
#topTools .cl-key.ing-lk .ing-flag{width:19px;height:13px;border-radius:2.5px}
.ing-flag{display:inline-block;flex:0 0 auto;width:22px;height:15px;border-radius:3px;overflow:hidden;vertical-align:middle;
  box-shadow:0 0 0 .6px rgba(20,24,40,.24),0 1px 1.5px rgba(20,24,40,.16)}
.ing-flag img{display:block;width:100%;height:100%;margin:0;border:0;pointer-events:none;-webkit-user-drag:none;user-select:none}
.ing-flag.ing-flag-globe{box-shadow:none;border-radius:0;color:var(--ink-2,currentColor)}
.ing-flag.ing-flag-globe svg{display:block;width:100%;height:100%}
body[data-theme="night"] .ing-flag{box-shadow:0 0 0 .6px rgba(255,255,255,.22),0 1px 2px rgba(0,0,0,.4)}

/* the panel: the top bar's own (.wa-pop, modules/r244.js), sized to its list */
#ingLangPop.wa-pop{width:calc(var(--cols,1) * 226px + 26px);min-width:0;max-width:calc(100vw - 16px);max-height:min(560px,80vh);padding:8px 8px 10px;
  overflow:auto;scrollbar-width:none;transform-origin:top right;animation:r441In .26s cubic-bezier(.2,.8,.2,1) both}
#ingLangPop.wa-pop::-webkit-scrollbar{display:none}
#ingLangPop .ing-lp-head{display:flex;align-items:center;gap:7px;padding:6px 8px 2px}
#ingLangPop .ing-lp-head .wa-pop-h{padding:0}
#ingLangPop .ing-lp-globe{width:15px;height:15px;flex:0 0 auto;color:var(--ink-3)}
#ingLangPop .ing-lp-say{margin:2px 8px 8px;font:500 11.5px/1.35 var(--sans);color:var(--ink-3)}
#ingLangPop .ing-lp-grid{display:grid;grid-template-columns:repeat(var(--cols,1),minmax(0,1fr));gap:8px;padding:2px 4px 4px}
#ingLangPop .ing-lp-foot{margin:8px 8px 0;padding-top:8px;border-top:.5px solid var(--hairline);font:500 10.5px/1.4 var(--sans);color:var(--ink-3)}

/* each language a raised key: a plain face, a fine rim, a firm lip; it rises under the pointer and is seated when pressed */
#ingLangPop{--lp-face:#ffffff;--lp-rim:rgba(34,26,46,.12);--lp-lip:rgba(40,22,68,.22);--lp-soft:rgba(40,22,68,.13);
  --lp-on:#6d45b8;--lp-on-rim:#4b2a86;--lp-on-lip:#3a1f6b;--lp-on-ink:#ffffff}
body[data-theme="night"] #ingLangPop{--lp-face:#2a2239;--lp-rim:rgba(205,184,240,.14);--lp-lip:rgba(0,0,0,.62);--lp-soft:rgba(0,0,0,.38);
  --lp-on:#6a4bb0;--lp-on-rim:#2c1956;--lp-on-lip:#1c0f38;--lp-on-ink:#ffffff}
#ingLangPop .ing-lp-row{position:relative;display:flex;align-items:center;gap:10px;width:100%;min-height:44px;margin:0;padding:7px 12px 7px 10px;text-align:left;
  border:1px solid var(--lp-rim);border-radius:12px;background:var(--lp-face);color:var(--ink-1);font:600 13px/1.25 var(--sans);cursor:pointer;
  -webkit-tap-highlight-color:transparent;box-shadow:0 2px 0 var(--lp-lip),0 4px 8px var(--lp-soft);transform:translateY(0);
  transition:transform .22s cubic-bezier(.34,1.35,.64,1),box-shadow .22s ease;
  animation:r441Row .34s cubic-bezier(.2,.8,.2,1) backwards;animation-delay:calc(var(--i,0) * 26ms + 50ms)}
#ingLangPop .ing-lp-row:hover{transform:translateY(-2px);box-shadow:0 4px 0 var(--lp-lip),0 8px 14px var(--lp-soft)}
#ingLangPop .ing-lp-row:active,#ingLangPop .ing-lp-row.ing-lp-down{transform:translateY(2px);box-shadow:0 0 0 var(--lp-lip),0 1px 2px var(--lp-soft);transition-duration:.07s}
#ingLangPop .ing-lp-row:focus{outline:none}
#ingLangPop .ing-lp-row:focus-visible{box-shadow:0 2px 0 var(--lp-lip),0 4px 8px var(--lp-soft),0 0 0 2px var(--accent)}
#ingLangPop .ing-lp-row[aria-selected="true"]{background:var(--lp-on);border-color:var(--lp-on-rim);color:var(--lp-on-ink);transform:translateY(1px);
  box-shadow:0 1px 0 var(--lp-on-lip),0 2px 4px var(--lp-soft)}
#ingLangPop .ing-lp-row[aria-selected="true"]:hover{transform:translateY(1px)}
#ingLangPop .ing-lp-row .ing-flag{transition:transform .3s cubic-bezier(.34,1.35,.64,1)}
#ingLangPop .ing-lp-row:hover .ing-flag{transform:translateY(-1px) scale(1.06)}
#ingLangPop .ing-lp-txt{display:flex;flex-direction:column;min-width:0;flex:1 1 auto}
#ingLangPop .ing-lp-n{white-space:nowrap}
#ingLangPop .ing-lp-e{font-weight:500;font-size:11px;color:var(--ink-3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#ingLangPop .ing-lp-row[aria-selected="true"] .ing-lp-e{color:inherit;opacity:.85}
#ingLangPop .ing-lp-tick{flex:0 0 auto;width:15px;height:15px;margin-left:auto}
#ingLangPop .ing-lp-tick svg{display:block;width:100%;height:100%}
@keyframes r441In{from{opacity:0;transform:translateY(-6px) scale(.97)}to{opacity:1;transform:none}}
@keyframes r441Row{from{opacity:0;translate:0 6px}to{opacity:1;translate:0 0}}
@media (prefers-reduced-motion:reduce){#ingLangPop.wa-pop,#ingLangPop .ing-lp-row{animation:none}#ingLangPop .ing-lp-row{transition:none}}
body[data-motion="minimal"] #ingLangPop.wa-pop,body[data-motion="minimal"] #ingLangPop .ing-lp-row{animation:none}
body[data-motion="minimal"] #ingLangPop .ing-lp-row{transition:none}

/* Phaistos: the chosen language in its gold, by day and by night, in each of its four looks */
html[data-phx-metal] #ingLangPop{--lp-on:linear-gradient(180deg,var(--px-au-hi,#f6da8c) 0%,var(--px-au,#cfa03c) 58%,var(--px-au-mid,#b5872b) 100%);
  --lp-on-rim:var(--px-au-deep,#9c6f1e);--lp-on-lip:var(--px-au-deep,#9c6f1e);--lp-on-ink:var(--px-au-ink,#59390a);
  --lp-rim:rgba(40,80,130,.14);--lp-lip:rgba(36,50,70,.2);--lp-soft:rgba(36,50,70,.12)}
html[data-phx-pal="blush"][data-phx-metal] #ingLangPop{--lp-rim:rgba(120,50,62,.14);--lp-lip:rgba(83,35,43,.2);--lp-soft:rgba(83,35,43,.12)}
html[data-phx-metal] body[data-theme="night"] #ingLangPop{--lp-face:rgba(255,255,255,.05);--lp-rim:rgba(156,195,230,.18);--lp-lip:rgba(0,0,0,.6);--lp-soft:rgba(0,0,0,.36)}
html[data-phx-pal="blush"][data-phx-metal] body[data-theme="night"] #ingLangPop{--lp-rim:rgba(234,182,195,.16)}
html[data-phx-metal] #ingLangPop .ing-lp-row[aria-selected="true"]{background:var(--lp-on);text-shadow:none}
</style>
<script>
(function r441(){"use strict";
var W=window,D=document;if(W.__r441)return;W.__r441=1;
var L=W.IngLang;if(!L||typeof L.langs!=="function")return;
function phx(){return !!D.getElementById("phaistos-run")||!!W.__phaistos;}
function T(s){try{return L.t(s);}catch(e){return s;}}
function snd(r,o){try{if(W.IngSound&&IngSound.play)IngSound.play(r,o||{});}catch(e){}}

/* ---------- the flags, flat, each its own small drawing (a country's flag for each language, as Carpe Diem shows them) ---------- */
var F={
  en:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40"><clipPath id="c"><path d="M30,20h30v20zv20h-30zh-30v-20zv-20h30z"/></clipPath><rect width="60" height="40" fill="#012169"/><path d="M0,0L60,40M60,0L0,40" stroke="#fff" stroke-width="8"/><path d="M0,0L60,40M60,0L0,40" clip-path="url(#c)" stroke="#C8102E" stroke-width="5.4"/><path d="M30,0v40M0,20h60" stroke="#fff" stroke-width="13.3"/><path d="M30,0v40M0,20h60" stroke="#C8102E" stroke-width="8"/></svg>',
  fr:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="10" height="20" fill="#0055A4"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#EF4135"/></svg>',
  ht:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="10" fill="#00209F"/><rect y="10" width="30" height="10" fill="#D21034"/><rect x="10.4" y="6.3" width="9.2" height="7.4" fill="#fff"/><path d="M15 8c-1.7 0-2.8.8-3.1 1.6 1.1-.5 2.1-.6 3.1-.3 1-.3 2-.2 3.1.3C17.8 8.8 16.7 8 15 8z" fill="#016A16"/><rect x="14.7" y="9.1" width=".6" height="2.9" fill="#016A16"/><rect x="11.6" y="10.6" width="1.7" height="1.3" fill="#00209F"/><rect x="16.7" y="10.6" width="1.7" height="1.3" fill="#D21034"/><rect x="11.4" y="12" width="7.2" height="1.1" fill="#016A16"/></svg>',
  es:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/><rect x="7.3" y="6.6" width="5" height="1" rx=".4" fill="#AD1519"/><path d="M7.6 7.9h4.4v2.6c0 1.3-1 2.1-2.2 2.1s-2.2-.8-2.2-2.1z" fill="#AD1519"/><path d="M9.8 7.9h2.2v2.6c0 1.3-1 2.1-2.2 2.1z" fill="#C8B100"/></svg>',
  pt:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="20" fill="#009C3B"/><path d="M15 2.4 27.4 10 15 17.6 2.6 10z" fill="#FFDF00"/><circle cx="15" cy="10" r="4.5" fill="#002776"/><path d="M10.7 9.1c3-.6 6.2-.1 8.8 1.6l-.3.8c-2.5-1.6-5.6-2.1-8.4-1.5z" fill="#fff"/></svg>',
  it:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="10" height="20" fill="#009246"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE2B37"/></svg>',
  nl:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="6.67" fill="#AE1C28"/><rect y="6.67" width="30" height="6.66" fill="#fff"/><rect y="13.33" width="30" height="6.67" fill="#21468B"/></svg>',
  de:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="6.67" fill="#000"/><rect y="6.67" width="30" height="6.66" fill="#DD0000"/><rect y="13.33" width="30" height="6.67" fill="#FFCE00"/></svg>'};
var GLOBE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.6 2.4 3.9 5.2 3.9 8.5s-1.3 6.1-3.9 8.5c-2.6-2.4-3.9-5.2-3.9-8.5s1.3-6.1 3.9-8.5z"/></svg>';
var TICK='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 8.4l3 3 6-6.6"/></svg>';
function flag(c){var s=D.createElement("span");s.className="ing-flag";s.setAttribute("aria-hidden","true");var svg=F[c];
  if(svg){var im=new Image();im.alt="";im.draggable=false;try{im.decoding="async";}catch(e){}im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(svg);s.appendChild(im);}
  else{s.classList.add("ing-flag-globe");s.innerHTML=GLOBE;}return s;}
function info(c){return L.info(c)||{c:c,n:c,e:c,h:c};}

/* ---------- the key, last on the top bar ---------- */
function key(){var k=D.getElementById("ingLangKey");if(k)return k;var bar=D.getElementById("topTools");if(!bar)return null;
  k=D.createElement("button");k.type="button";k.className="cl-key ing-lk";k.id="ingLangKey";k.setAttribute("translate","no");
  k.setAttribute("aria-haspopup","dialog");k.setAttribute("aria-expanded","false");k.setAttribute("aria-controls","ingLangPop");
  bar.appendChild(k);dress(k);
  k.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();if(isOpen())close(true);else open();});
  k.addEventListener("keydown",function(e){if(e.key==="ArrowDown"&&!isOpen()){e.preventDefault();open();}});
  return k;}
function dress(k){k=k||D.getElementById("ingLangKey");if(!k)return;var c=L.lang(),o=info(c),said=T("Language")+": "+o.n;
  if(k.__c!==c){k.__c=c;k.textContent="";k.appendChild(flag(c));}
  if(k.getAttribute("aria-label")!==said){k.setAttribute("aria-label",said);k.title=said;}}
/* the bar is drawn again now and then: the key is put back at its end */
function keep(){var k=key();if(!k)return;var bar=k.parentNode;if(bar&&bar.lastElementChild!==k)bar.appendChild(k);dress(k);}

/* ---------- the panel ---------- */
var pop=null,grid=null,say=null,foot=null,openedAt=0;
function isOpen(){return !!(pop&&!pop.hidden);}
function app(){return phx()?"Phaistos":"Ingenium";}
function build(){if(pop&&pop.isConnected)return pop;
  pop=D.createElement("div");pop.id="ingLangPop";pop.className="wa-pop";pop.setAttribute("role","dialog");pop.setAttribute("aria-labelledby","ingLangPopT");pop.hidden=true;
  var head=D.createElement("div");head.className="ing-lp-head";head.insertAdjacentHTML("beforeend",GLOBE.replace("<svg ",'<svg class="ing-lp-globe" '));
  var t=D.createElement("div");t.className="wa-pop-h";t.id="ingLangPopT";t.textContent="Language";head.appendChild(t);pop.appendChild(head);
  say=D.createElement("p");say.className="ing-lp-say";say.textContent=app()+"'s words in the language you choose";pop.appendChild(say);
  grid=D.createElement("div");grid.className="ing-lp-grid";grid.setAttribute("role","listbox");grid.setAttribute("aria-labelledby","ingLangPopT");pop.appendChild(grid);
  foot=D.createElement("p");foot.className="ing-lp-foot";foot.textContent="Unless you choose one, "+app()+" speaks this device's own language when it has it. The translations other than English have not yet been read by a native speaker.";
  pop.appendChild(foot);
  grid.addEventListener("keydown",nav);
  grid.addEventListener("pointerover",function(e){var r=e.target.closest&&e.target.closest(".ing-lp-row");if(!r||r===grid.__over||e.pointerType==="touch")return;grid.__over=r;snd("hover");});
  grid.addEventListener("pointerleave",function(){grid.__over=null;});
  grid.addEventListener("pointerdown",function(e){var r=e.target.closest&&e.target.closest(".ing-lp-row");if(!r||(e.button!=null&&e.button!==0))return;r.classList.add("ing-lp-down");snd("keys",{event:e});});
  ["pointerup","pointercancel","pointerleave"].forEach(function(n){grid.addEventListener(n,function(){[].forEach.call(grid.querySelectorAll(".ing-lp-down"),function(r){r.classList.remove("ing-lp-down");});});});
  D.body.appendChild(pop);return pop;}
/* the name under each: the language's name in the language in use, where the app knows it (in English, always) */
function second(o,cur){if(o.c===cur)return "";var e=o.e||"";if(!e)return "";if(cur==="en")return e===o.n?"":e;
  try{if(L.has(e)){var t=L.t(e);return t&&t!==o.n?t:"";}}catch(x){}return "";}
function rows(){var cur=L.lang(),list=L.langs(),cols=String(list.length>9?3:list.length>4?2:1);grid.textContent="";
  grid.style.setProperty("--cols",cols);pop.style.setProperty("--cols",cols);
  list.forEach(function(o,i){var b=D.createElement("button");b.type="button";b.className="ing-lp-row";b.setAttribute("role","option");b.setAttribute("data-lang",o.c);
    b.setAttribute("lang",o.h||o.c);b.setAttribute("translate","no");b.setAttribute("aria-selected",o.c===cur?"true":"false");b.tabIndex=o.c===cur?0:-1;b.style.setProperty("--i",String(i));
    b.appendChild(flag(o.c));var tx=D.createElement("span");tx.className="ing-lp-txt";var n=D.createElement("span");n.className="ing-lp-n";n.textContent=o.n;tx.appendChild(n);
    var sub=second(o,cur);if(sub){var e=D.createElement("span");e.className="ing-lp-e";e.textContent=sub;var ci=info(cur);e.setAttribute("lang",ci.h||cur);tx.appendChild(e);}
    b.appendChild(tx);
    if(o.c===cur){var tk=D.createElement("span");tk.className="ing-lp-tick";tk.innerHTML=TICK;b.appendChild(tk);}
    b.addEventListener("click",function(){choose(o.c);});
    grid.appendChild(b);});}
function place(){var k=D.getElementById("ingLangKey");if(!k||!pop)return;var r=k.getBoundingClientRect(),vw=W.innerWidth||D.documentElement.clientWidth;
  pop.style.top=Math.round(r.bottom+8)+"px";pop.style.right=Math.max(8,Math.round(vw-r.right))+"px";pop.style.left="auto";}
function open(){build();rows();place();pop.hidden=false;openedAt=Date.now();
  var k=D.getElementById("ingLangKey");if(k)k.setAttribute("aria-expanded","true");
  snd("cards");
  setTimeout(function(){var on=grid.querySelector('[aria-selected="true"]')||grid.querySelector(".ing-lp-row");if(on&&isOpen())try{on.focus({preventScroll:true});}catch(e){on.focus();}},30);}
function close(back){if(!pop||pop.hidden)return;pop.hidden=true;var k=D.getElementById("ingLangKey");if(k){k.setAttribute("aria-expanded","false");if(back)try{k.focus({preventScroll:true});}catch(e){}}}
function choose(c){var was=L.lang();if(c!==was){try{L.set(c);}catch(e){}snd("confirm");}
  dress();if(isOpen()){rows();var on=grid.querySelector('[aria-selected="true"]');if(on)try{on.focus({preventScroll:true});}catch(e){}}
  setTimeout(function(){close(true);},c!==was?260:0);}
function nav(e){var rs=[].slice.call(grid.querySelectorAll(".ing-lp-row"));if(!rs.length)return;var i=rs.indexOf(D.activeElement),cols=parseInt(grid.style.getPropertyValue("--cols"),10)||1,j=-1;
  if(e.key==="ArrowDown")j=i<0?0:Math.min(rs.length-1,i+cols);else if(e.key==="ArrowUp")j=i<0?0:Math.max(0,i-cols);
  else if(e.key==="ArrowRight")j=i<0?0:Math.min(rs.length-1,i+1);else if(e.key==="ArrowLeft")j=i<0?0:Math.max(0,i-1);
  else if(e.key==="Home")j=0;else if(e.key==="End")j=rs.length-1;
  if(j>=0){e.preventDefault();rs.forEach(function(r,n){r.tabIndex=n===j?0:-1;});rs[j].focus();}}
D.addEventListener("keydown",function(e){if(e.key==="Escape"&&isOpen()){e.stopPropagation();close(true);}},true);
D.addEventListener("pointerdown",function(e){if(!isOpen())return;var t=e.target;if(t&&t.closest&&(t.closest("#ingLangPop")||t.closest("#ingLangKey")))return;close(false);},true);
W.addEventListener("resize",function(){if(isOpen())place();});
W.addEventListener("ing-lang",function(){dress();if(isOpen())rows();});

/* ---------- start, and keep the key on the bar ---------- */
function start(){keep();var n=0,iv=setInterval(function(){keep();if(++n>=24)clearInterval(iv);},500);
  try{var bar=D.getElementById("topTools");if(bar)new MutationObserver(function(){var k=D.getElementById("ingLangKey");if(!k||k.parentNode!==bar||bar.lastElementChild!==k)keep();}).observe(bar,{childList:true});}catch(e){}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);else start();
W.IngLangKey={open:open,close:close,choose:choose,flags:function(){return Object.keys(F);},flag:flag};
})();
</script>
