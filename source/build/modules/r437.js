<script>
/* ============ R437 · KEEP, MINDS AND WORK: THE SIDE BAR'S PAGES IN PAIRS THAT FOLD AWAY (Ingenium 8.39, 7 December 2026) ============
   Her words (7 December 2026): "I also want the Mentes and Concordia pages to be grouped together on the side navigation bar in Ingenium
   and be made foldable from view to match the "Make, Apps, Learn, and Your Models" sections. I want you to also group the Ingenia and
   Memoria pages together as well group the Lector and Vocatio pages together and also make them foldable so that the side navigation bar
   does not look so long in Ingenium."
   Three groups under Studio, each under a label that folds as Make and Learn do (modules/r431.js: its chevron, a gilt dot for each page
   folded away, the choice kept, the page in hand never hidden): Keep (Ingenia, Memoria), Minds (Mentes, Concordia: the name Phaistos
   gives the same pair) and Work (Lector, Vocatio). Vesta, which stood between them, stays in Studio, after the Browser. A group whose
   pages an edition does not carry shows no label. Phaistos keeps its own groups (Talk, Minds, Help). ============ */
(function r437(){
"use strict";
var W=window,D=document;if(W.__r437)return;W.__r437=1;
function phx(){return !!D.getElementById("phaistos-run")||!!W.__phaistos;}
/* 8.40 (her words, 8 December 2026): the groups' new names, in English (modules/r431.js, SHOWN), each kept under its key; and "move the
   Opes page on top of the "Minds" section in Ingenium and place Mentes in the second place and keep Concordia in the third place": Opes
   leaves the Workshop (Make) for the Council (Minds), first, before Mentes and Concordia (modules/r440.js no longer places it). */
var SETS=[{name:"Keep",shown:"Archive",key:"keepFolded",pages:["folders","memoria"]},
  {name:"Minds",shown:"The Observatory",key:"mindsFolded",pages:["instrumenta","models","blend"]},
  {name:"Work",shown:"The Study",key:"workFolded",pages:["lector","career"]}];
function dock(){return D.querySelector(".dock");}
function key(d,p){return d.querySelector('.nav-btn[data-page="'+p+'"]');}
function shown(b){return !!b&&b.style.display!=="none"&&!b.hidden;}
function studio(d){var ls=d.querySelectorAll(".grp-label");for(var i=0;i<ls.length;i++){var t=ls[i].getAttribute("data-r431")||ls[i].textContent;
  if(/^\s*studio\s*$/i.test(t)||ls[i].getAttribute("data-r437-studio")==="1")return ls[i];}return null;}
function label(d,s){var l=d.querySelector('.grp-label[data-r437="'+s.name+'"]');if(l)return l;
  l=D.createElement("div");l.className="grp-label";l.setAttribute("data-r437",s.name);l.setAttribute("data-r431",s.name);l.textContent=s.shown||s.name;return l;}
function put(x,after){if(after.nextElementSibling!==x)after.parentNode.insertBefore(x,after.nextSibling);return x;}
/* Studio's own pages first (Vesta after the Browser), then each pair under its label */
function arrange(){var d=dock();if(!d||phx())return false;var st=studio(d);if(!st)return false;st.setAttribute("data-r437-studio","1");
  /* 8.94: The web (modules/r428.js, her words: "Under Studio") stands just under Studio's keys: Vesta stays in Studio, after Code; then
     The web, the Browser and Clavis's key (modules/r430.js); the pairs after them. Without The web's label, the Browser as before */
  var br=key(d,"browser"),ve=key(d,"focus"),cd=key(d,"code")||key(d,"chat"),web=d.querySelector('.grp-label[data-web]'),en=key(d,"engine"),after=null;
  if(ve&&cd)put(ve,cd);after=ve||cd||br;
  if(web&&br){after=put(web,after);after=put(br,after);if(en)after=put(en,after);}else if(br&&after!==br)after=put(br,after);if(!after||after.parentNode!==st.parentNode)return false;
  SETS.forEach(function(s){var ks=s.pages.map(function(p){return key(d,p);}).filter(Boolean);var l=label(d,s);
    if(!ks.length){if(l.parentNode)l.parentNode.removeChild(l);return;}
    after=put(l,after);ks.forEach(function(k){after=put(k,after);});
    l.hidden=!ks.some(shown);});
  return true;}
function groups(){var F=W.IngFold2;if(!F||!F.groups)return;
  SETS.forEach(function(s){if(F.groups.some(function(g){return g.key===s.key;}))return;
    F.groups.push({name:s.name,re:new RegExp("^\\s*"+s.name.toLowerCase()+"\\s*$","i"),key:s.key,ing:true});});}
var busy=false;
function all(){if(busy)return;busy=true;try{if(arrange()){groups();if(W.IngFold2&&W.IngFold2.all)W.IngFold2.all();}}catch(e){}busy=false;}
function start(){all();setTimeout(all,400);setTimeout(all,1500);setTimeout(all,4000);
  /* pages added later (an edition's own, a module's) keep the pairs and their labels in place */
  try{var d=dock();if(d){var due=false;new MutationObserver(function(){if(due||busy)return;due=true;setTimeout(function(){due=false;all();},80);})
    .observe(d,{childList:true});}}catch(e){}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(start,0);});else setTimeout(start,0);
W.IngPairs={all:all,sets:SETS};
})();
</script>
