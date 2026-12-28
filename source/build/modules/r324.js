<style id="r324-css">
/* ============ R324 · AT REST, STILL: NOTHING MOVES WHEN NOTHING IS BEING DONE (Ingenium 7.40, 18 November 2026) ============
   Her words (18 November 2026): "Ingenium still heats up my phone, its not as hot as before but it does get warmer"; "Ingenium is running
   really slow on my HP laptops". And her standing rule: parts keep their look at rest and only move when she uses them.
   Measured on 7.39 (rig/t_740_rest.js does it again), a phone's screen, nothing touched for eight seconds, the share of one processor core
   the page kept busy: Adamas 138 per cent, Vesta 98, Home 35, Fabrica 22, Vocatio 15, Lector 7, Chat 3 (in a browser that draws on the
   processor, so a phone's own numbers are lower; the work is the same). Home alone kept 121 animations running for ever: the turret's
   twinkles, sways and turns, the breathing seal, the engine's turn, the bell, and others; most are drawings (SVG), repainted at every
   frame. The scenes (Adamas's diamond, Vesta's water, Vocatio's compass, Fabrica's tree) drew on, more slowly, while nothing was done.
   Now, after a short while with nothing touched, scrolled or typed (12 seconds on a phone or tablet, 30 on a computer), or at once when
   Ingenium is not the window in use: every running animation holds where it is, and the scenes stop drawing. The first touch, key, scroll
   or pointer movement brings everything back where it was. Never while a model writes, a file comes down, or Fabrica works: those keep
   their moving signs. Minimal motion is unchanged (still always). */
/* 7.72 (her words, 24 November 2026: "Sometimes the pages all blank out of view and leave an empty background on Ingenium's pages ... It
   mostly happens when the screen is left inactive for a while and my mouse movement always bring the page back ... please find the issue
   and fix it at the root"). The cause, as far as can be told here: rest paused every animation, the finished ones too, and each page
   comes in with an animation from nothing (.section.active, ingPageIn, from opacity 0); Safari's engine, which runs the Mac app, can
   start a finished animation again when its play state changes, held at its first frame: the whole page at opacity 0 until the pointer
   moves and rest ends (Chromium, where the tests run, does not, so it could not be seen there). Now rest pauses only the animations
   still running: an element whose animation has ended is marked (.ing-done; its ::before and ::after apart) and is never paused; a mark
   is taken away when an animation starts on it again. And when the window comes back into view the page is painted once more. */
body.ing-rest *:not(.ing-done),body.ing-rest *:not(.ing-done-b)::before,body.ing-rest *:not(.ing-done-a)::after{animation-play-state:paused!important}
/* 8.30 (heat, at its root): a style that sets its animation as important, under a stronger selector, won over the rule above, and
   its animation ran on at rest (found in Tabula: the keys' glitter, set as important under selectors that name an element). The same
   rule, in a layer of its own, wins over any such style (an important rule in a layer comes before every important rule outside one);
   a browser too old for layers keeps the rule above, as before. */
@layer ing-rest{body.ing-rest *:not(.ing-done),body.ing-rest *:not(.ing-done-b)::before,body.ing-rest *:not(.ing-done-a)::after{animation-play-state:paused!important}}
html.ing-repaint body{outline:1px solid transparent}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p324"]="started";}catch(_){}
/* R324 · at rest, still: see the note at the top of its styles. window.IngStill {on(), wake(fn), now()} */
(function r324(){
"use strict";
if(window.IngStill)return;
var W=window,D=document;
var touch=false;try{touch=!!(W.matchMedia&&matchMedia("(pointer: coarse)").matches)||(navigator.maxTouchPoints>0&&Math.min(screen.width,screen.height)<900);}catch(e){}
var AFTER=touch?12000:30000,LAST=performance.now(),ON=false,WAKE=[],T=0;
/* work that keeps its moving signs: a model writing, a download, Fabrica at work, a lesson playing */
function busy(){try{if(typeof Engine!=="undefined"&&Engine&&(Engine.status==="busy"||Engine.status==="loading"))return true;}catch(e){}
  try{if(W.liveBot)return true;}catch(e){}
  try{if(D.querySelector('[aria-busy="true"]'))return true;}catch(e){}
  return false;}
function away(){return D.hidden||!(D.hasFocus?D.hasFocus():true);}
/* finished animations are marked, and never paused at rest (see the note at the top) */
function cls(e){return e&&e.pseudoElement==="::before"?"ing-done-b":e&&e.pseudoElement==="::after"?"ing-done-a":"ing-done";}
D.addEventListener("animationend",function(e){var t=e.target;if(t&&t.classList)t.classList.add(cls(e));},true);
D.addEventListener("animationstart",function(e){var t=e.target;if(t&&t.classList)t.classList.remove(cls(e));},true);
function markEnded(doc){doc=doc||D;try{if(!doc.getAnimations)return;doc.getAnimations().forEach(function(a){var ef=a.effect,t=ef&&ef.target;if(!t||!t.classList||!a.animationName)return;
  if(a.playState==="finished")t.classList.add(ef.pseudoElement==="::before"?"ing-done-b":ef.pseudoElement==="::after"?"ing-done-a":"ing-done");});}catch(e){}}
/* the page painted once more when the window comes back into view (a second safeguard) */
function repaint(){var h=D.documentElement;if(!h||h.classList.contains("ing-repaint"))return;h.classList.add("ing-repaint");
  requestAnimationFrame(function(){requestAnimationFrame(function(){h.classList.remove("ing-repaint");});});}
/* 8.30 (heat, at its root): animations made by a script (the Web Animations interface, such as the Blend page's slow sway) are not
   held by the rule in the styles, which reaches only animations set in styles; measured on 8.29, the Blend page's sway alone kept the
   drawing busy for two thirds of a processor core at rest. Now those still running are paused at rest, each where it is, and played
   again at the first touch. Animations that have ended are never touched (see 7.72 above) */
var HELD=[];
function holdScripted(doc){doc=doc||D;try{if(!doc.getAnimations)return;doc.getAnimations().forEach(function(a){if(a.animationName!==undefined||a.transitionProperty!==undefined)return;
  if(a.playState==="running"){a.pause();HELD.push(a);}});}catch(e){}}
function freeScripted(){var h=HELD;HELD=[];h.forEach(function(a){try{if(a.playState==="paused")a.play();}catch(e){}});}
/* 8.30 (heat, at its root): the apps Ingenium carries (Tabula, Abacus and the others) and its previews each live in a frame of their
   own, which the rest never reached. Their animations ran on at rest (measured on Tabula with nothing touched: eight glows on its
   keys, 63 style passes a second), and a touch inside one never reached the rest. Now a touch in such a frame counts as hers, and at
   rest the animations still running in it are paused as the page's own are (the finished ones never, see 7.72), then played again at
   the first touch. Nothing of the app's own is left changed: the rule that pauses is a sheet the frame holds only while it rests (not
   an element of its page), and the marks on its finished animations are set at rest and taken away at the first touch, so a page
   saved or copied from a frame never carries them. A frame that shows another site cannot be reached, and is left as it is. */
var FRULE='@layer ing-rest{*:not(.ing-done),*:not(.ing-done-b)::before,*:not(.ing-done-a)::after{animation-play-state:paused!important}}'+
  /* for a browser too old for layers: the same rule, stronger than most selectors an app's styles use */
  '*:not(#ing-rest-1):not(#ing-rest-2):not(#ing-rest-3):not(.ing-done),*:not(#ing-rest-1):not(#ing-rest-2):not(#ing-rest-3):not(.ing-done-b)::before,*:not(#ing-rest-1):not(#ing-rest-2):not(#ing-rest-3):not(.ing-done-a)::after{animation-play-state:paused!important}';
function eachFrame(doc,fn,depth){depth=depth|0;if(depth>3)return;var l;try{l=doc.querySelectorAll("iframe,frame");}catch(e){return;}
  for(var i=0;i<l.length;i++){var d=null;try{d=l[i].contentDocument;}catch(e){}if(d&&d.documentElement){try{fn(d);}catch(e){}eachFrame(d,fn,depth+1);}}}
function dressFrame(d){if(d.__ingStill)return;d.__ingStill={on:0,marks:[],sheet:null,el:null};
  ["pointerdown","pointermove","keydown","wheel","touchstart","input","focusin","scroll","click"].forEach(function(k){d.addEventListener(k,touched,{capture:true,passive:true});});
  d.addEventListener("load",loaded,true);}
function restFrame(d,on){var s=d.__ingStill;if(!s||!!s.on===on)return;s.on=on?1:0;
  if(on){try{d.getAnimations().forEach(function(a){var ef=a.effect,t=ef&&ef.target;if(!t||!t.classList||!a.animationName||a.playState!=="finished")return;
      var c=ef.pseudoElement==="::before"?"ing-done-b":ef.pseudoElement==="::after"?"ing-done-a":"ing-done";if(!t.classList.contains(c)){t.classList.add(c);s.marks.push([t,c]);}});}catch(e){}
    holdScripted(d);
    try{var C=d.defaultView&&d.defaultView.CSSStyleSheet;
      if(d.adoptedStyleSheets&&C&&C.prototype.replaceSync){if(!s.sheet){s.sheet=new C();s.sheet.replaceSync(FRULE);}d.adoptedStyleSheets=[].slice.call(d.adoptedStyleSheets).concat([s.sheet]);}
      else{s.el=d.createElement("style");s.el.textContent=FRULE;(d.head||d.documentElement).appendChild(s.el);}}catch(e){}
    return;}
  try{if(s.sheet&&d.adoptedStyleSheets)d.adoptedStyleSheets=[].filter.call(d.adoptedStyleSheets,function(x){return x!==s.sheet;});}catch(e){}
  try{if(s.el){s.el.remove();s.el=null;}}catch(e){}
  var m=s.marks;s.marks=[];m.forEach(function(x){try{x[0].classList.remove(x[1]);}catch(e){}});}
/* a frame that comes in (or shows a new page) is dressed at once, and rests with the rest if it comes in at rest */
function loaded(e){var f=e.target;if(!f||(f.tagName!=="IFRAME"&&f.tagName!=="FRAME"))return;var d=null;try{d=f.contentDocument;}catch(x){}if(!d||!d.documentElement)return;
  try{dressFrame(d);eachFrame(d,dressFrame);if(ON){restFrame(d,true);eachFrame(d,function(n){restFrame(n,true);});}}catch(x){}}
D.addEventListener("load",loaded,true);
function frames(on){eachFrame(D,function(d){dressFrame(d);restFrame(d,on);});}
function set(on){if(on===ON)return;ON=on;if(on){markEnded();holdScripted();}try{D.body.classList.toggle("ing-rest",on);}catch(e){}
  /* 8.88 (heat, at its root): the timers rest with the page (IngGate, boot/gate.js, the page's first script): while it rests, every
     repeating timer under a minute not kept runs once every 30 seconds, all together; at the first touch each is back on its own clock
     before anything else wakes */
  try{if(W.IngGate)W.IngGate.rest(on);}catch(e){}
  try{frames(on);}catch(e){}
  if(!on){freeScripted();repaint();}
  if(!on){var w=WAKE;WAKE=[];w.forEach(function(f){try{f();}catch(e){}});try{W.dispatchEvent(new CustomEvent("ing-wake"));}catch(e){}}}
function check(){T=0;if(ON)return;try{eachFrame(D,dressFrame);}catch(e){}var idle=performance.now()-LAST;
  if(away()||idle>=AFTER){if(busy()){T=setTimeout(check,2000);return;}set(true);return;}
  T=setTimeout(check,Math.max(500,AFTER-idle+50));}
function touched(){LAST=performance.now();if(ON)set(false);if(!T)T=setTimeout(check,AFTER+50);}
/* 8.81: a click wakes the page as a touch does. A click can come alone, with no touch, key or movement of the pointer before it (a
   screen reader or Switch Control activating a key sends only the click); the page it opened entered while rest still held its
   entrance (a fade from nothing) at the first frame, and stayed blank until the pointer moved. The click is heard before it reaches
   its key (capture), so the page that opens enters as it should. Phaistos has woken on a click since its 3.76. */
["pointerdown","pointermove","keydown","wheel","touchstart","input","focusin","click"].forEach(function(k){D.addEventListener(k,touched,{capture:true,passive:true});});
D.addEventListener("scroll",touched,{capture:true,passive:true});
D.addEventListener("visibilitychange",function(){if(D.hidden){clearTimeout(T);T=0;check();}else{touched();repaint();}});
W.addEventListener("pageshow",repaint);
W.addEventListener("blur",function(){clearTimeout(T);T=setTimeout(check,1500);});
W.addEventListener("focus",touched);
/* the page sets a busy sign later: rest waits for it to end */
T=setTimeout(check,AFTER);
W.IngStill={version:1,
  on:function(){return ON;},
  /* a scene that stops drawing at rest asks to be woken; each asks once per rest */
  wake:function(fn){if(typeof fn==="function"&&WAKE.indexOf(fn)<0)WAKE.push(fn);},
  now:function(){set(true);},touched:touched,after:AFTER,repaint:repaint,marked:function(){return D.querySelectorAll(".ing-done").length;}};
})();
;try{window.__ingParts["p324"]="running";}catch(_){}
</script>
