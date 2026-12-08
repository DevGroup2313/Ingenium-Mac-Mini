<script>
/* ============ R440 · MAKE IN HER ORDER: OPES, ADAMAS, FABRICA (Ingenium 8.39, 7 December 2026) ============
   Her words (7 December 2026): "I want you to move the Opes page to the top of the "Make" section and move the Adamas page to the middle
   and have Fabrica as the third option, please reorganise the pages on the side navigation bar to fit that order."
   Found: the side bar's Make section was in the order its pages were added. Adamas (the page "build") stands in the page itself; Fabrica
   is put after Adamas when it is installed (modules/r112.js); Opes after Make's last page (modules/r433.js). Now the three stand in her
   order under the Make label, and keep it when an edition or a module adds a page later, as the pairs under Studio do (modules/r437.js).
   A page an edition does not carry is passed over. The fold of Make (modules/r431.js) is unchanged: it folds the same three pages. The
   top bar, which shows the same keys without their labels, follows the same order. Phaistos keeps its own groups (Talk, Minds, Help). ============ */
(function r440(){
"use strict";
var W=window,D=document;if(W.__r440)return;W.__r440=1;
function phx(){return !!D.getElementById("phaistos-run")||!!W.__phaistos;}
/* 8.40: Opes stands first in the Council (modules/r437.js); the Workshop keeps Adamas, then Fabrica */
var ORDER=["build","fabrica"];
function dock(){return D.querySelector(".dock");}
function makeLabel(d){var ls=d.querySelectorAll(".grp-label");
  for(var i=0;i<ls.length;i++){var t=(ls[i].getAttribute("data-r431")||ls[i].textContent||"").trim();if(/^make\b/i.test(t))return ls[i];}return null;}
var busy=false;
/* Opes, Adamas and Fabrica, one after another straight after the Make label; nothing is moved that is already in its place */
function arrange(){if(busy)return false;var d=dock();if(!d||phx())return false;var l=makeLabel(d);if(!l||!l.parentNode)return false;
  busy=true;try{var after=l;
    ORDER.forEach(function(p){var k=d.querySelector('.nav-btn[data-page="'+p+'"]');if(!k||k.parentNode!==l.parentNode)return;
      if(after.nextElementSibling!==k)l.parentNode.insertBefore(k,after.nextSibling);after=k;});}catch(e){}
  busy=false;return true;}
function start(){arrange();setTimeout(arrange,400);setTimeout(arrange,1500);setTimeout(arrange,4000);
  /* a page added to the side bar later keeps Make in her order */
  try{var d=dock();if(d){var due=false;new MutationObserver(function(){if(due||busy)return;due=true;setTimeout(function(){due=false;arrange();},80);})
    .observe(d,{childList:true});}}catch(e){}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(start,0);});else setTimeout(start,0);
W.IngMakeOrder={arrange:arrange,order:ORDER};
})();
</script>
