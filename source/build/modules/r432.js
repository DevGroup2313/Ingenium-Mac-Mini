<style id="r432-css">
/* ============ R432 · YOUR LEVEL, THREE ROUND MEDALLIONS (Ingenium 8.26, 2 December 2026) ============
   Her words (2 December 2026): "The "Your level" cards on the Guide page are all raised at rest, please redesign them on both the Phaistos
   app and Ingenium's and please make it look better than their current look popped out 3D look which is tirggering my sensory issues";
   of the preview: "For the "Your level" options I choose option C the three round medallions, please build them into the app"; "please make
   sure you reduce the buttons height". Wherever the levels are chosen (the Guide's tour card, Help and the guided tour in Settings, the
   tour's own question) they are now three small round medallions in a row, each with its mark (a sprout, a compass, a bolt) and its name
   beneath; the one chosen sits pressed in, its small gold jewel lit, and its line is written once under the three. The cards with a line
   inside each (r144's ih-lvk) keep their roles, keys and arrows: only their look changes. Each medallion wears the browser's matte lift
   (modules/r428.js): a plain face, a fine rim, a firm two-pixel lip and a soft shadow, rising two pixels under the pointer and seated when
   chosen (her words of the earlier look, 2 December 2026: "No they are still too glossy and flat"). */
.ih-lv.r432:not(#r432-z):not(#r432-y){display:flex !important;flex-direction:row !important;flex-wrap:nowrap !important;justify-content:center !important;align-items:flex-start !important;gap:clamp(12px,4vw,34px) !important;margin:8px 0 2px;grid-template-columns:none !important}
.ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z){flex:0 1 92px !important;display:flex !important;flex-direction:column !important;align-items:center;gap:6px;width:auto !important;max-width:92px;min-width:0;min-height:0;height:auto;padding:2px 2px 4px;margin:0;
  border:0 !important;background:none !important;box-shadow:none !important;transform:none !important;color:var(--ink-2,#4a4358);text-align:center;cursor:pointer;
  font:600 12px/1.25 var(--sans,system-ui,sans-serif)}
.ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z)::after,.ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z)::before{display:none !important}
.ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z) .ih-lvi{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:50%;margin:0;font-size:0;
  color:var(--r432-acc,var(--accent,#6a3fb5));background:var(--r432-a,var(--card-hi,#ffffff)) !important;
  box-shadow:inset 0 -1.5px 0 rgba(var(--fam-rgb,40,22,68),.14),0 0 0 1px var(--hairline,rgba(34,26,46,.1)),0 2px 0 rgba(var(--fam-rgb,40,22,68),var(--r432-l,.22)),0 5px 8px -3px rgba(var(--fam-rgb,40,22,68),var(--r432-d,.2)),0 10px 16px -10px rgba(var(--fam-rgb,40,22,68),var(--r432-d7,.14)) !important;
  transform:none !important;transition:transform .25s cubic-bezier(.34,1.35,.64,1),box-shadow .25s ease !important;animation:none !important}
.ih-lv.r432 .ih-lvk .ih-lvi svg{width:16px;height:16px;display:block}
.ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z):hover .ih-lvi{transform:translateY(-2px) !important;box-shadow:inset 0 -1.5px 0 rgba(var(--fam-rgb,40,22,68),.14),0 0 0 1px var(--hairline,rgba(34,26,46,.1)),0 4px 0 rgba(var(--fam-rgb,40,22,68),var(--r432-l,.22)),0 9px 12px -4px rgba(var(--fam-rgb,40,22,68),var(--r432-d,.2)),0 16px 24px -12px rgba(var(--fam-rgb,40,22,68),var(--r432-d7,.14)) !important}
.ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z):active .ih-lvi,.ih-lv.r432 .ih-lvk[aria-checked="true"]:not(#ih-z):not(#r432-z) .ih-lvi{transform:translateY(1px) !important;
  background:var(--r432-tint,var(--accent-softer,#f1ebfa)) !important;box-shadow:inset 0 2px 5px rgba(var(--fam-rgb,40,22,68),var(--r432-d12,.24)),0 0 0 1px var(--hairline,rgba(34,26,46,.1)) !important}
.ih-lv.r432 .ih-lvk[aria-checked="true"]:not(#ih-z):not(#r432-z){color:var(--ink-1,#221a2e)}
.ih-lv.r432 .ih-lvk .ih-lvt:not(#r432-z){display:flex !important;flex-direction:column;align-items:center !important;gap:0;width:100%;min-height:2.5em;text-align:center !important}  /* two lines kept for every name, so the three jewels stand in one line */
.ih-lv.r432 .ih-lvk .ih-lvn:not(#r432-z){display:block;color:inherit !important;font:inherit;text-align:center !important}
.ih-lv.r432 .ih-lvk .ih-lvd{display:none !important}
.ih-lv.r432 .r432-jewel{flex:none;width:7px;height:7px;border-radius:50%;box-shadow:inset 0 0 0 1.25px var(--ink-3,#6c6579);transition:background .2s,box-shadow .2s}
.ih-lv.r432 .ih-lvk[aria-checked="true"] .r432-jewel{background:radial-gradient(circle at 35% 30%,#ffffff,var(--r432-gold,#caa24a) 60%);box-shadow:0 0 0 1px rgba(0,0,0,.08),0 1px 2px rgba(0,0,0,.25)}
.ih-lv.r432 .ih-lvk:focus-visible{outline:none}
.ih-lv.r432 .ih-lvk:focus-visible .ih-lvi{outline:2px solid var(--r432-acc,var(--accent,#6a3fb5));outline-offset:3px}
.r432-line{margin:8px 4px 0;text-align:center;font-size:12.5px;line-height:1.45;color:var(--ink-3,#6c6579);min-height:18px}
body[data-theme="night"] .ih-lv.r432{--r432-l:.75;--r432-d:.55;--r432-d7:.385;--r432-d12:.66}
body[data-theme="night"] .ih-lv.r432 .ih-lvk .ih-lvi{--fam-rgb:0,0,0}
body[data-theme="night"] .ih-lv.r432 .r432-jewel{box-shadow:inset 0 0 0 1.25px rgba(255,255,255,.4)}
@media (prefers-reduced-motion:reduce){.ih-lv.r432 .ih-lvk .ih-lvi{transition:none !important}.ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z):hover .ih-lvi{transform:none !important}}
body[data-motion="minimal"] .ih-lv.r432 .ih-lvk:not(#ih-z):not(#r432-z):hover .ih-lvi{transform:none !important}
</style>
<script>
/* R432 · Your level, three round medallions: see the note at the top of its styles */
(function r432(){
"use strict";
var W=window,D=document;
var ICON={"new":'<path d="M12 20v-8"/><path d="M12 12c0-3.3-2.7-6-6-6 0 3.3 2.7 6 6 6z"/><path d="M12 14c0-3.3 2.7-6 6-6 0 3.3-2.7 6-6 6z"/>',
  some:'<circle cx="12" cy="12" r="8"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',expert:'<path d="M13 3L5.5 13H11l-1 8 7.5-10H12z"/>'};
var LINE={"new":"Every step explained in plain words, and new words made clear.",some:"The main things, without the basics.",expert:"The short version: the essentials and the shortcuts."};
function svg(d){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+d+'</svg>';}
function dress(g){if(!g||g.__r432)return;g.__r432=1;g.classList.add("r432");
  [].forEach.call(g.querySelectorAll(".ih-lvk"),function(b){var k=b.getAttribute("data-lv"),i=b.querySelector(".ih-lvi");
    if(i&&ICON[k])i.innerHTML=svg(ICON[k]);
    if(!b.querySelector(".r432-jewel")){var j=D.createElement("span");j.className="r432-jewel";j.setAttribute("aria-hidden","true");b.appendChild(j);}
    var d=b.querySelector(".ih-lvd");if(d&&!b.title)b.title=d.textContent;});
  /* the chosen level's line, once, under the three (unless the card already writes it: r144's ih-lvcap) */
  var host=g.parentNode;if(host&&!host.querySelector(".ih-lvcap")&&!(g.nextElementSibling&&g.nextElementSibling.classList.contains("r432-line"))){
    var ln=D.createElement("p");ln.className="r432-line";ln.setAttribute("aria-live","polite");g.parentNode.insertBefore(ln,g.nextSibling);}
  line(g);}
function line(g){var ln=g.nextElementSibling;if(!ln||!ln.classList.contains("r432-line"))return;var on=g.querySelector('.ih-lvk[aria-checked="true"]');
  var k=on?on.getAttribute("data-lv"):null;ln.textContent=k&&LINE[k]?LINE[k]:"Choose a level: until you do, help speaks as for some experience.";}
function all(){[].forEach.call(D.querySelectorAll(".ih-lv[role=radiogroup]"),function(g){dress(g);line(g);});}
function start(){all();
  /* a level chosen, or a card with the levels shown: dressed again, at most every 150 ms (never on each word of a reply being written) */
  var busy=0;function soon(){if(busy)return;busy=setTimeout(function(){busy=0;all();},150);}
  try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var m=ms[i];if(m.type==="attributes"){soon();return;}
      for(var j=0;j<m.addedNodes.length;j++){var n=m.addedNodes[j];if(n.nodeType===1&&(n.matches&&n.matches(".ih-lv,.ih-lvk")||n.querySelector&&n.querySelector(".ih-lv"))){soon();return;}}}})
    .observe(D.body,{childList:true,subtree:true,attributes:true,attributeFilter:["aria-checked"]});}catch(e){}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(start,0);});else setTimeout(start,0);
W.IngLevels3={all:all};
})();
</script>
