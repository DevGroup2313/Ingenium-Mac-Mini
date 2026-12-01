<style id="r426-css">
/* ============ R426 · A NOTE'S TYPEFACE AND SIZE (Ingenium 8.20, 30 November 2026) ============
   Her words: "I want to be able to pick font and text sizes inside of the sticky notes or inside of its right click copy/paste menu. I want
   to be able to have a mini version of the essentials from Tabula's ribbons but I don't want you to change the look of the sticky notes, or
   its menu panel. I want that beautifully wired and added it to fit and support the existing design and layout."
   An "Aa" key in the note's own row of tools, beside B, I and U, made as they are; pressed, a small card rises above it with the note's
   typeface (Note, Book, Sans, Mono, each shown in itself) and its size (five steps). The right-click panel on a note offers the same card
   ("Font and size…"). The choice belongs to the note: it is kept with it and comes back with it. Nothing else of the note changes.
   8.21, her words (1 December 2026): "the new font and text size picker does not work. I tried to change the text size of a pasted paragraph
   on the sticky notes ... and it did not change it to make it smaller ... Please deepen and expand the feature so that it works properly";
   "The "Aa" is too far away from the bolded font "B" button, it looks off placed on the far left of the sticky notes' footer".
   Found: the size was laid on the note's text box, and words pasted from elsewhere carry sizes and typefaces of their own, written on each
   piece, which win over the box's. Now a size or a typeface chosen for a note holds for every word in it, pasted or typed, whatever it
   carried (the pasted words keep their bold, italics, links and colours; nothing is stripped). And the Aa key stands just before B: it had
   been put last in the row, where the note's footer keeps its Save key, and so it took Save's place at the far left. */
.sticky-note[data-sn-fsize] .sn-body *{font-size:inherit !important;line-height:inherit !important}
.sticky-note[data-sn-font] .sn-body *:not(code):not(pre):not(kbd){font-family:inherit !important}
.sticky-note[data-sn-font="mono"] .sn-body *{font-family:inherit !important}
.sn-aa{font:600 12px/1 Georgia,"Iowan Old Style",serif !important;letter-spacing:-.02em}
.sn-style-card{position:fixed;z-index:2147483100;min-width:214px;padding:10px 10px 9px;border-radius:12px;background:var(--card-hi,#fff);color:var(--ink-1,#222);
  border:1px solid var(--hairline,rgba(0,0,0,.12));box-shadow:0 2px 0 rgba(0,0,0,.06),0 12px 26px rgba(0,0,0,.14),0 26px 44px rgba(0,0,0,.08);font:13px/1.3 var(--sans,system-ui)}
.sn-style-card .sns-lab{font:600 10px/1 var(--sans,system-ui);letter-spacing:.16em;text-transform:uppercase;color:var(--ink-3,#777);margin:2px 2px 6px}
.sn-style-card .sns-row{display:flex;gap:5px;flex-wrap:wrap;margin-bottom:9px}
.sn-style-card .sns-row:last-child{margin-bottom:0}
.sn-style-card button{border:1px solid var(--hairline,rgba(0,0,0,.12));background:transparent;color:inherit;border-radius:8px;padding:6px 9px;cursor:pointer;font-size:13px;
  transition:transform .14s ease,box-shadow .14s ease,background .14s ease}
.sn-style-card button:hover{transform:translateY(-2px);box-shadow:0 2px 0 var(--hairline,rgba(0,0,0,.12)),0 6px 12px rgba(0,0,0,.1)}
.sn-style-card button:active{transform:translateY(1px);box-shadow:inset 0 1px 3px rgba(0,0,0,.15)}
.sn-style-card button[aria-pressed="true"]{border-color:var(--accent,#6a3fb5);box-shadow:inset 0 0 0 1px var(--accent,#6a3fb5)}
body[data-theme="night"] .sn-style-card{background:#211d2b;color:#eee8f6;border-color:rgba(255,255,255,.12)}
@media (prefers-reduced-motion:reduce){.sn-style-card button{transition:none}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p426"]="started";}catch(_){}
(function(){"use strict";
if(window.__r426)return;window.__r426=1;
var FONTS=[["note","Note",'Georgia,"Iowan Old Style","Times New Roman",serif'],["book","Book",'"Cormorant Garamond","Iowan Old Style",Georgia,serif'],
  ["sans","Sans",'-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif'],["mono","Mono",'ui-monospace,"SF Mono",Menlo,Consolas,monospace']];
var SIZES=[["s","S",12],["m","M",13],["l","L",15],["xl","XL",18],["xxl","XXL",22]];
function noteOf(card){var id=card&&card.getAttribute("data-sn-id");try{return (state.notes||[]).filter(function(n){return n.id===id;})[0]||null;}catch(e){return null;}}
function apply(card){var n=noteOf(card),b=card&&card.querySelector(".sn-body");if(!n||!b)return;
  var f=FONTS.filter(function(x){return x[0]===n.font;})[0],z=SIZES.filter(function(x){return x[0]===n.fsize;})[0];
  /* 8.21: once chosen (the usual ones too), the choice holds for every word in the note, pasted ones with it */
  b.style.fontFamily=f?f[2]:"";b.style.fontSize=z?z[2]+"px":"";b.style.lineHeight=z?(z[2]>=18?"1.35":"1.45"):"";
  if(f&&f[0]==="book"&&!z)b.style.fontSize="15px";
  if(f)card.setAttribute("data-sn-font",f[0]);else card.removeAttribute("data-sn-font");
  if(z||(f&&f[0]==="book"))card.setAttribute("data-sn-fsize",z?z[0]:"l");else card.removeAttribute("data-sn-fsize");}
var open=null;
function close(){if(open){try{open.remove();}catch(e){}open=null;document.removeEventListener("pointerdown",away,true);document.removeEventListener("keydown",esc,true);}}
function away(e){if(open&&!open.contains(e.target)&&!(e.target.closest&&e.target.closest(".sn-aa")))close();}
function esc(e){if(e.key==="Escape")close();}
function card(cardEl,at){
  close();var n=noteOf(cardEl);if(!n)return;
  var c=document.createElement("div");c.className="sn-style-card";c.setAttribute("role","dialog");c.setAttribute("aria-label","The note's typeface and size");
  function row(label,list,key,show){c.appendChild(Object.assign(document.createElement("div"),{className:"sns-lab",textContent:label}));
    var r=document.createElement("div");r.className="sns-row";
    list.forEach(function(o){var b=document.createElement("button");b.type="button";b.textContent=o[1];show(b,o);
      b.setAttribute("aria-pressed",(n[key]||(key==="font"?"note":"m"))===o[0]?"true":"false");
      b.onmousedown=function(ev){ev.preventDefault();};
      b.onclick=function(){n[key]=o[0];try{saveState();}catch(e){}apply(cardEl);[].forEach.call(r.querySelectorAll("button"),function(x){x.setAttribute("aria-pressed","false");});b.setAttribute("aria-pressed","true");};
      r.appendChild(b);});c.appendChild(r);}
  row("Typeface",FONTS,"font",function(b,o){b.style.fontFamily=o[2];});
  row("Size",SIZES,"fsize",function(b,o){b.title=o[2]+" points";});
  document.body.appendChild(c);open=c;
  var w=c.offsetWidth,h=c.offsetHeight,x=Math.max(8,Math.min(at.left,(window.innerWidth||800)-w-8)),y=at.top-h-8;if(y<8)y=Math.min((window.innerHeight||600)-h-8,at.bottom+8);
  c.style.left=x+"px";c.style.top=y+"px";
  setTimeout(function(){document.addEventListener("pointerdown",away,true);document.addEventListener("keydown",esc,true);},0);}
function arm(cardEl){
  if(!cardEl||cardEl.__r426)return;cardEl.__r426=1;apply(cardEl);
  var tools=cardEl.querySelector(".sn-tools");if(!tools)return;
  var ref=tools.querySelector(".sn-tool");if(!ref)return;
  var k=document.createElement("button");k.type="button";k.className=ref.className+" sn-aa";k.textContent="Aa";k.title="Typeface and size";k.setAttribute("aria-label","Typeface and size");
  k.onmousedown=function(ev){ev.preventDefault();};
  k.onclick=function(e){e.stopPropagation();if(open){close();return;}card(cardEl,k.getBoundingClientRect());};
  /* 8.21: just before B (the row's first tool), never last: the last key of the row is the note's Save, kept where it always stood */
  tools.insertBefore(k,ref);
}
function scan(root){if(!root||root.nodeType!==1)return;if(root.classList&&root.classList.contains("sticky-note"))arm(root);
  if(root.querySelectorAll)[].forEach.call(root.querySelectorAll(".sticky-note"),arm);}
try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var a=ms[i].addedNodes;for(var j=0;j<a.length;j++)scan(a[j]);}}).observe(document.body,{childList:true,subtree:true});}catch(e){}
scan(document.body);
/* the right-click panel on a note offers the same card */
var lastCtx=null;document.addEventListener("contextmenu",function(e){lastCtx=e.target;},true);
try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var a=ms[i].addedNodes;for(var j=0;j<a.length;j++){var m=a[j];if(m.nodeType!==1||m.id!=="cd-em-menu")continue;
  var note=lastCtx&&lastCtx.closest&&lastCtx.closest(".sticky-note");if(!note)continue;
  var ref=m.querySelector(".cd-em-row");if(!ref)continue;
  var sep=document.createElement("div");sep.className="cd-em-sep";
  var b=document.createElement("button");b.type="button";b.className=ref.className;b.textContent="Font and size…";
  b.onmousedown=function(ev){ev.preventDefault();};
  (function(nt,menu){b.onclick=function(){var r=nt.querySelector(".sn-tools")||nt;var rr=r.getBoundingClientRect();try{menu.remove();}catch(e){}card(nt,rr);};})(note,m);
  var foot=m.querySelector(".cd-em-note");if(foot){m.insertBefore(sep,foot);m.insertBefore(b,foot);}else{m.appendChild(sep);m.appendChild(b);}}}}).observe(document.body,{childList:true});}catch(e){}
window.IngNoteStyle={apply:apply,open:card,fonts:FONTS,sizes:SIZES};
})();
;try{window.__ingParts["p426"]="running";}catch(_){}
</script>
