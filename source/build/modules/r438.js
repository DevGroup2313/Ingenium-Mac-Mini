<script>
/* ============ R438 · EVERY KEY OF THE GUIDE IS HEARD (Ingenium 8.39, Phaistos 3.30, 7 December 2026) ============
   Her words (7 December 2026): "Most of the sections on the Guide cards and buttons do not have any sound, they simply lift upon hover, it
   makes the page too quiet and does not match the rest of the app, please fix it."
   Found: the app's sounds (modules/r176.js) are heard on the keys its list names. On the Guide the sixteen chapters, What's new, Show the
   whole guide at once and the cards' fold keys were not on it, so they rose under the pointer in silence (rig/t_839_guide_sound.js counts
   them). Now every key of the Guide is heard as the rest of the app's keys are: a faint tick as the pointer comes onto it and the key's
   sound as it goes down, by the same rules (the levels chosen in Sound, never twice in a row, nothing under Minimal sound). Nothing is drawn
   differently: a key is given the app's mark for a sounding key (.hd-key, which has no look of its own) the moment the pointer or the
   keyboard reaches it, so nothing watches the page while it is still. Phaistos, made from this page, is heard the same way. ============ */
(function r438(){
"use strict";
var W=window,D=document;if(W.__r438)return;W.__r438=1;
var KEYS='button,[role="button"],[role="tab"],summary,.gd-head,.tour-entry-chap,.gd-newkey,.rm-allkey,.tip-fold-btn';
function mark(t){try{if(!t||t.nodeType!==1||!t.closest)return;var k=t.closest(KEYS);
  if(!k||k.classList.contains("hd-key")||!k.closest("#page-guide"))return;
  if(k.disabled||k.getAttribute("aria-disabled")==="true")return;
  k.classList.add("hd-key");}catch(e){}}
/* on the window, so the mark is there before the sounds' own listeners (on the document) look for it */
W.addEventListener("pointerover",function(e){mark(e.target);},true);
W.addEventListener("pointerdown",function(e){mark(e.target);},true);
W.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" ")mark(e.target);},true);
W.IngGuideSound={mark:mark,keys:KEYS};
})();
</script>
