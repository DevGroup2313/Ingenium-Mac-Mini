<style id="r427-css">
/* ============ R427 · MEMORIES, FOLDED INTO A KEY (Ingenium 8.20, 30 November 2026) ============
   Her words: "I don't like the long raised bar for the Memories in the chat panels inside of Ingenium, it obscures the chat panel and just
   looks really ugly and distracting in this current look. I want it to be redesigned and kept out of view and be foldable and hidden inside
   of the chat panels as one of their buttons and functions."
   The tray that lay across the top of the conversation (R271) no longer stands there. In its place, a Memories key in the chat's own top
   row, beside Controls, made as they are, its small count saying how many memories went with the newest answer. Pressed, the same tray
   rises under it as a card of its own (what went with the answer, Not for this chat, See all in Memory), and folds away with a press
   elsewhere, Escape, or the key again. Nothing about memory itself changes. */
#memTray:not(.mt-float){display:none !important}
#memTray.mt-float{position:fixed !important;z-index:2147482400;width:min(420px,calc(100vw - 24px));margin:0 !important;max-height:min(70vh,520px);overflow-y:auto;scrollbar-width:none;
  border-radius:18px;background:var(--card-hi,#fff);box-shadow:inset 0 0 0 1px var(--hairline,rgba(0,0,0,.1)),0 2px 0 rgba(0,0,0,.06),0 14px 30px rgba(0,0,0,.16),0 30px 54px rgba(0,0,0,.1) !important;
  animation:r427in .32s cubic-bezier(.22,.8,.3,1) both}
#memTray.mt-float::-webkit-scrollbar{display:none}
@keyframes r427in{from{opacity:0;transform:translateY(-6px) scale(.98)}to{opacity:1;transform:none}}
body[data-theme="night"] #memTray.mt-float{background:#1f1b29;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 2px 0 #0b0812,0 14px 30px rgba(0,0,0,.5) !important}
#chatMemBtn .mem-count{display:inline-grid;place-items:center;min-width:17px;height:17px;padding:0 4px;margin-left:5px;border-radius:999px;font:700 10.5px/1 var(--sans,system-ui);
  background:var(--accent,#6a3fb5);color:#fff;box-sizing:border-box}
#chatMemBtn .mem-count:empty{display:none}
#chatMemBtn[aria-expanded="true"]{box-shadow:inset 0 2px 5px rgba(0,0,0,.18) !important;transform:translateY(1px)}
@media (prefers-reduced-motion:reduce){#memTray.mt-float{animation:none}}
body[data-motion="minimal"] #memTray.mt-float{animation:none}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p427"]="started";}catch(_){}
(function(){"use strict";
if(window.__r427)return;window.__r427=1;
var D=document,key=null;
function tray(){return D.getElementById("memTray");}
function count(){var t=tray(),c=t&&t.querySelector(".mt-coin");var n=c?parseInt((c.textContent||"").replace(/\D+/g,""),10):0;return isNaN(n)?0:n;}
function place(){var t=tray();if(!t||!key||!t.classList.contains("mt-float"))return;var r=key.getBoundingClientRect(),w=t.offsetWidth||380,W=window.innerWidth||800;
  t.style.left=Math.max(12,Math.min(r.right-w,W-w-12))+"px";t.style.top=Math.round(r.bottom+8)+"px";}
function fold(){var t=tray();if(t)t.classList.remove("mt-float");if(key)key.setAttribute("aria-expanded","false");D.removeEventListener("pointerdown",away,true);D.removeEventListener("keydown",esc,true);}
function away(e){var t=tray();if(t&&t.contains(e.target))return;if(key&&key.contains(e.target))return;fold();}
function esc(e){if(e.key==="Escape")fold();}
function unfold(){var t=tray();if(!t)return;t.hidden=false;t.classList.add("mt-float","mt-open");
  var h=t.querySelector(".mt-head");if(h)h.setAttribute("aria-expanded","true");key.setAttribute("aria-expanded","true");place();
  setTimeout(function(){D.addEventListener("pointerdown",away,true);D.addEventListener("keydown",esc,true);},0);}
function make(){
  if(key&&key.isConnected)return;var ctl=D.getElementById("chatCtlBtn");if(!ctl||!ctl.parentNode)return;
  key=D.createElement("button");key.type="button";key.className="chat-top-key mem-key";key.id="chatMemBtn";key.setAttribute("aria-expanded","false");
  key.setAttribute("aria-controls","memTray");key.title="Memories: what went with this answer";
  key.innerHTML='<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+
    '<path d="M12 4.5c-3.6 0-6.5 2.6-6.5 5.9 0 1.9 1 3.6 2.6 4.7V19l2.6-1.6c.4.1.9.1 1.3.1 3.6 0 6.5-2.6 6.5-5.9S15.6 4.5 12 4.5z"/><path d="M9.2 10.6h5.6M9.2 13.2h3.6"/></svg>'+
    '<span class="nm">Memories</span><span class="mem-count" aria-hidden="true"></span>';
  key.onclick=function(e){e.stopPropagation();var t=tray();if(t&&t.classList.contains("mt-float"))fold();else unfold();};
  ctl.parentNode.insertBefore(key,ctl);}
function tick(){make();if(!key)return;var t=tray();
  /* the key stands only where memory is in use */
  var on=!!t;if(key.hidden===on)key.hidden=!on;
  var n=count(),b=key.querySelector(".mem-count"),v=n?String(n):"";if(b&&b.textContent!==v)b.textContent=v;
  /* 8.83: the label written only when it changes (written every 1.2 seconds, it made the browser work out the page's styles again) */
  var lab=n?"Memories: "+n+" went with this answer":"Memories";if(key.getAttribute("aria-label")!==lab)key.setAttribute("aria-label",lab);
  if(t&&t.classList.contains("mt-float"))place();}
setInterval(tick,1200);try{tick();}catch(e){}
window.addEventListener("resize",place);
window.IngMemoryKey={unfold:unfold,fold:fold};
})();
;try{window.__ingParts["p427"]="running";}catch(_){}
</script>
