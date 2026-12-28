<style id="r444-css">
/* ============ R444 · THE FLAG AT THE DOOR (Ingenium 8.45, Phaistos 3.38, 9 December 2026) ============
   Her words (9 December 2026): "one of them being the language toggle added to both Ingenium and Phaistos' introduction door"; then:
   "Please redesign the language toggle/panel so that it fits better on the introduction and is a part of the design instead of just
   looking like a last minute addition"; then: "Why can't you just have the flag emoji button instead of the drop down design that I was
   very clear about not liking!"
   So the door has the flag button and nothing else, as Carpe Diem has it ("Last on the bar is the flag, which switches the whole app
   between English and French. Press it any time."): no list, no name, no arrow, no panel. The flag shows the language in use; each press
   turns the flag like a coin and the door, and the whole app, moves to the next language the app carries (English, Français, Kreyòl,
   and round again; the round grows as languages are added). It stands where the door keeps its own small keys: in the left corner of the
   door's card, in the same pill as the lock (across from the three lights). On a first opening the terms stand over that corner, so the
   flag stands in their head instead, dressed as their tabs, and the corner's flag waits until they are agreed. Both are the door's own
   keys in each look, by day and by night, in Ingenium and in Phaistos; the flag itself is the same drawing everywhere (the top bar's,
   modules/r441.js, whose own key and list are unchanged). The press sounds as the app's keys do, and the change is confirmed as the app
   confirms a choice.
   Also in 8.45 (found while this was made): a press on the door's empty sky no longer reaches the app hidden beneath it (a press at the
   sky's left opened Vesta behind the door): modules/r410.js lets the stage take those presses.
   ============ THE DOORS OPEN THE LIST (23 December 2026) ============
   Her words (23 December 2026): "I want the introduction doors for Ingenium and Phaistos to have the language drop down panel instead of
   just having the flags change when I click on it. It needs to become more seamless and not have non-English speakers taking ages to
   continously keep on clicking until they find their spoken language." So her words of 9 December give way: the flag stays where it was
   (beside the lock in the door card's corner, and in the head of the terms), and a press opens the top bar's own list (modules/r441.js),
   which rises from the door's corner, or drops from the terms' head, with every language at once in its own words. The flag no longer
   steps to the next language; it turns like a coin once a language is chosen. */
/* ---------- the flag in the door card's left corner, beside the lock ---------- */
#introDoor .intro-lockpill .ing-dl-seg{display:inline-flex;align-items:center;justify-content:center;padding:0 6px;perspective:120px}
#introDoor .intro-lockpill .ing-dl-seg .ing-flag{width:19px;height:13px;border-radius:2.5px}
body.dl-tg-up #introDoor .intro-lockpill .ing-dl-seg{display:none}

/* ---------- the flag in the head of the terms, dressed as their tabs ---------- */
.tg-veil .tg .ing-dl-tg{position:absolute;top:21px;right:21px;z-index:2;display:inline-flex;align-items:center;justify-content:center;
  margin:0;padding:8px 11px;line-height:0;perspective:140px}
.tg-veil .tg .ing-dl-tg .ing-flag{width:24px;height:16px;border-radius:3px}
@media (max-width:520px){.tg-veil .tg .ing-dl-tg{top:16px;right:16px}}
/* (the flag's lift, press and coin turn are every flag key's own: modules/r441.js) */
</style>
<script>
(function r444(){"use strict";
var W=window,D=document;if(W.__r444)return;W.__r444=1;
var L=W.IngLang;if(!L||typeof L.langs!=="function")return;
function T(s){try{return L.t(s);}catch(e){return s;}}
function snd(r,o){try{if(W.IngSound&&IngSound.play)IngSound.play(r,o||{});}catch(e){}}
function info(c){return L.info(c)||{c:c,n:c,e:c,h:c};}
var LK=function(){return W.IngLangKey&&typeof IngLangKey.key==="function"?IngLangKey:null;};

/* ---------- the two flags: beside the door's lock, and in the head of the terms; each opens the list ---------- */
var KEYS=[];
function dress(k){var o=info(L.code?L.code():L.lang()),said=T("Language")+": "+o.n;
  if(k.getAttribute("aria-label")!==said){k.setAttribute("aria-label",said);k.title=said;}}
function wire(k){k.type="button";k.classList.add("ing-dl-key");k.setAttribute("translate","no");k.setAttribute("data-snd-on","");
  k.addEventListener("pointerdown",function(e){if(e.button!=null&&e.button!==0)return;snd("keys",{event:e});});
  var lk=LK();if(lk)lk.key(k);                                 /* the click opens the list beside this flag (modules/r441.js) */
  KEYS.push(k);dress(k);return k;}
function segKey(){var pill=D.querySelector("#introDoor .intro-lockpill");if(!pill)return null;var k=pill.querySelector(".ing-dl-seg");if(k)return k;
  k=D.createElement("button");k.className="seg-btn ing-dl-seg";pill.appendChild(k);return wire(k);}
function tgKey(){var tg=D.querySelector(".tg-veil .tg");if(!tg)return null;var k=tg.querySelector(".ing-dl-tg");if(k)return k;
  try{if(getComputedStyle(tg).position==="static")tg.style.position="relative";}catch(e){}
  k=D.createElement("button");k.className="tg-tab ing-dl-tg";tg.appendChild(k);return wire(k);}
function seen(e){try{return !!(e&&e.isConnected&&e.getClientRects().length&&getComputedStyle(e).visibility!=="hidden");}catch(x){return false;}}
/* while the terms stand over the door, the flag is theirs; the door's corner flag waits beside the lock */
function keep(){try{segKey();}catch(e){}var up=seen(D.querySelector(".tg-veil"));if(up)try{tgKey();}catch(e){}
  var want=up&&!!D.querySelector(".tg-veil .ing-dl-tg");if(D.body.classList.contains("dl-tg-up")!==want)D.body.classList.toggle("dl-tg-up",want);
  KEYS=KEYS.filter(function(k){return k.isConnected;});KEYS.forEach(dress);}
W.addEventListener("ing-lang",function(){KEYS.forEach(dress);});

/* ---------- start: the flags are put in place while the door or the terms are up ---------- */
var iv=0;
function doorUp(){var b=D.body;return !!(b&&(b.classList.contains("intro-open")||b.classList.contains("sio-on")||seen(D.querySelector(".tg-veil"))));}
/* the body's classes are written only when they change: a class removed that was not there is still a change to the watcher below,
   which would call this again at once, for ever (found on 9 December 2026: the app stood frozen once the door had closed) */
function tick(){if(doorUp()){keep();if(!iv)iv=setInterval(tick,600);}else{if(iv){clearInterval(iv);iv=0;}if(D.body&&D.body.classList.contains("dl-tg-up"))D.body.classList.remove("dl-tg-up");
  var lk=LK(),f=lk&&lk.from();if(lk&&lk.isOpen()&&f&&KEYS.indexOf(f)>=0&&!seen(f))lk.close(false);}}
function start(){tick();try{new MutationObserver(tick).observe(D.body,{attributes:true,attributeFilter:["class"],childList:true});}catch(e){}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);else start();
/* open: the list beside the flag in sight (the terms' while they are up, else the door's) */
W.IngDoorLang={open:function(){var k=KEYS.filter(seen)[0];var lk=LK();if(k&&lk)lk.open(k);}};
})();
</script>
