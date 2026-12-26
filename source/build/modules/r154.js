<style id="r154-css">
/* ============ R154 · INGENIUM'S QUIET SCREEN, THE SHARED ONE ============
   The owner's words (22 October 2026): "I want full parity with Ingenium's Quiet screen." The Forge carries the quiet
   screen as the shared thoughts/quiet_screen.html, made from Ingenium's; Ingenium kept its older copy, which the same test
   found short in eight places: focus could leave the screen while it was open, it did not go back to the leaf when it closed,
   the circle kept breathing when the device asked for less motion, the back key was 34 pixels high (too small to touch), and a
   timed note could show over it. So Ingenium now opens the shared screen, as the Forge does: the same words, the same
   breathing circle and the same one way back (the key, or Esc), in Ingenium's own colours (the shared module's own, which are
   Ingenium's), its own serif and sans. The leaf, Focus's I need quiet, the support module and the tour open it. While it is
   open, reminders, the thoughts panel's nudges and timed notes wait, and come after.
   8.35 (5 December 2026): the screen of version 3.2, the one Carpe Diem and the Forge carry (thoughts/quiet_screen.html, from
   source/quiet_screen_v3 of Carpe Diem's design branch): a paper lantern afloat on the water, its light breathing, and across the
   water a city rendered in 3D in Blender, by night with its lamps lit. Her words (5 December 2026): "Ingenium, Phaistos and Clavis
   are all missing their new 3D landscapes cities for their Quiet Screens inside of the app. Please add it and make sure that the
   Starlit city (Velaris) has its purple hue, sparkles and purple northern lights". Ingenium shows Velaris first, under its
   starlit night (violet, with northern lights and sparkling stars); a raised key names the city and opens the list of the others
   (thoughts/quiet_v3/places.py, the pictures in thoughts/quiet_v3/lands); her choice is kept. */
#ingQuiet{--qsc-serif:var(--serif,Georgia,"Times New Roman",serif);--qsc-sans:var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif)}
/* the older screen is never shown again */
#quietScreen{display:none !important}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p75"]="started";}catch(_){}
/* R154 · Ingenium's quiet screen, the shared one: see the note at the top of its styles */
(function(){"use strict";
if(window.__r154||!window.QuietScreen)return;window.__r154=1;
function $(id){return document.getElementById(id);}
function seen(n){try{if(!n||!n.isConnected)return false;var r=n.getBoundingClientRect(),cs=getComputedStyle(n);
  return r.width>0&&r.height>0&&cs.visibility!=="hidden"&&cs.display!=="none"&&+cs.opacity>0.05&&cs.pointerEvents!=="none";}catch(e){return false;}}
function night(){return document.body.getAttribute("data-theme")==="night";}
/* the circle rests (and the words are shorter) with Minimal motion and with Calm, as Ingenium's always did */
function still(){try{if(window.state&&state.motion==="minimal")return true;}catch(e){}try{if(typeof sup==="function"&&sup("calm"))return true;}catch(e){}
  return document.body.getAttribute("data-motion")==="minimal";}
function inbox(){try{if(window.IngSupport&&!IngSupport.sc.on("inbox"))return null;}catch(e){}return window.IngInbox?IngInbox.tc:null;}
/* the cities for the far shore (thoughts/quiet_v3/places.py writes this part at each build, and the cities' pictures after this
   module, each read only when it is shown) */
/*ING_QUIET_PLACES*/
/* 8.37: the screen's own words in the language chosen (8.90: any of the app's eight; until then English, French or Haitian Creole;
   thoughts/quiet_v3/places.py and words_more.py write them at each build): the breathing words, the last words and the city key's, set each time it opens, so a language chosen meanwhile is
   followed; the cities' names and lines follow it too (places above) */
var QW=/*ING_QUIET_WORDS*/{};
function qlang(){try{var c=window.IngLang&&IngLang.lang();return c&&QW.hasOwnProperty(c)?c:"en";}catch(e){return "en";}}
function qwords(){try{var c=qlang(),w=QW[c]||QW.en;if(!w||!QS||!QS.words)return;for(var k in w)if(w.hasOwnProperty(k))QS.words[k]=w[k];
  /* once built, its keys keep the words they were made with: they are given the language chosen since */
  var r=$("ingQuiet");if(!r||r.__qlang===c)return;r.__qlang=c;r.setAttribute("aria-label",w.name);
  var big=r.querySelector(".qsc-big");if(big)big.textContent=w.big;var bk=$("ingQuiet-back");if(bk)bk.textContent=w.back;
  var ct=$("ingQuiet-catch");if(ct)ct.textContent=w.thought;var sk=$("ingQuiet-sound");
  if(sk){var tn=null;for(var i=sk.childNodes.length-1;i>=0;i--)if(sk.childNodes[i].nodeType===3){tn=sk.childNodes[i];break;}
    var st=String(w.sound).replace(/^\S+\s+/,"");if(tn)tn.nodeValue=st;}}catch(e){}}
var QS=QuietScreen.create({id:"ingQuiet",night:night,still:still,tc:inbox,world:"starlit",places:places,place:"city",
  hold:{toast:function(){return $("sc-toast");},replay:function(h){try{IngSupport.sc.toast(h,9000,true);}catch(e){}},
    after:function(){try{var t=inbox();if(t&&t.tick)t.tick();}catch(e){}}},
  onOpen:function(){try{if(typeof refreshLayerState==="function")refreshLayerState();}catch(e){}},
  onClose:function(){try{if(typeof refreshLayerState==="function")refreshLayerState();}catch(e){}},
  returnTo:function(){var k=$("fabQuiet");if(seen(k))return k;var w=document.querySelector("#fxCalmCard .fx-quiet");return seen(w)?w:null;}});
window.IngQuiet={open:function(){qwords();QS.open();},close:function(){QS.close();},isOpen:function(){return QS.isOpen();},screen:QS};
/* every way in (the leaf, Focus, the support module, the tour) calls quietOpen by name; the leaf was bound to the older one */
window.quietOpen=function(){qwords();QS.open();};window.quietClose=function(){QS.close();};
try{quietOpen=window.quietOpen;quietClose=window.quietClose;}catch(e){}
function bind(){var k=$("fabQuiet");if(k&&k.__r154!==1){k.onclick=function(e){if(e){e.preventDefault();e.stopPropagation();}qwords();QS.open();};k.__r154=1;}}
bind();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",bind);[600,2500].forEach(function(ms){setTimeout(bind,ms);});
})();
;try{window.__ingParts["p75"]="running";}catch(_){}
</script>
