<style id="r431-css">
/* ============ R431 · THE SIDE BAR'S MAKE, LEARN AND YOUR MODELS FOLD AWAY AS APPS DOES (Ingenium 8.25, 1 December 2026) ============
   Her words (1 December 2026): "I want you to make the "Make" section on the side navigation bar on Ingenium that shows the Adamas and
   Fabrica page foldable from view in the same way that the "Apps" that contains Tabula, Abacus, Imago, Scriba and Fontes. I want you to
   also give the "Learn" section that contains the Guide, Custodia, and Settings" pages. I actually think that the Custodia page should move
   on top and switch places with the Guide page in the middle and have the Settings page be last. I also want you to make the local models
   list on the side navigation bar foldable from view too in the same manner, please apply this last request for both Ingenium and Phaistos".
   Apps folds since 6.0 (r137: its label a key with a chevron, its keys hidden, the choice kept; r193: the folded label wears a dot for each
   app). Make, Learn and Your models now fold the same way, each kept on its own: the label is a key with its chevron turned, a small gilt
   dot standing for each page folded away; going to a page in a folded group opens the group. Learn reads Custodia, the Guide, Settings.
   In Phaistos (which names its groups Talk, Minds and Help, and keeps its own) only Your models folds. A class of its own (ing-fold2), so
   r193, which dresses the first .ing-fold label with the apps' colours, never takes one of these for Apps. */
.dock .grp-label.ing-fold2{display:flex;align-items:center;gap:6px;cursor:pointer;-webkit-user-select:none;user-select:none;border-radius:8px;transition:color .2s,background .2s}
.dock .grp-label.ing-fold2:hover{color:var(--accent,#6a3fb5)}
.dock .grp-label.ing-fold2:focus-visible{outline:2px solid var(--accent,#6a3fb5);outline-offset:2px}
.dock .grp-label.ing-fold2 .chev{display:inline-block;font-size:10px;transition:transform .3s cubic-bezier(.34,1.35,.64,1)}
.dock .grp-label.ing-fold2[aria-expanded="false"] .chev{transform:rotate(-90deg)}
.dock .grp-label.ing-fold2 .ing-f2-dots{display:none;align-items:center;gap:3px;margin-left:2px}
.dock .grp-label.ing-fold2[aria-expanded="false"] .ing-f2-dots{display:inline-flex}
/* 8.27: the dots in Ingenium's own amethyst, and each model's dot in that model's own colour (her words, 2 December 2026: "I want you to make the
   little dots next to the "Make" and "Learn" buttons on the side navigation bar lavender or amethyst inside of Ingenium to fit better with the
   app's colour palette ... for the "Your Models" button ... give them their own colours that they have inside of the app") */
.dock .grp-label.ing-fold2 .ing-f2-dots i{display:block;width:5px;height:5px;border-radius:50%;flex:none;background:radial-gradient(circle at 35% 30%,#e6dafb,#9b74dc 58%,#6a3fb5);
  box-shadow:0 0 0 .6px rgba(106,63,181,.85),0 1px 1.5px rgba(40,22,68,.25);transition:transform .16s ease}
.dock .grp-label.ing-fold2 .ing-f2-dots i.mc{background:var(--dc);box-shadow:0 0 0 .6px rgba(0,0,0,.16),0 1px 1.5px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.35)}
.dock .grp-label.ing-fold2:hover .ing-f2-dots i{transform:translateY(-1px)}
.dock .nav-btn.ing-folded2,.dock #dockModels.ing-folded2{display:none !important}
.dock .nav-btn.ing-unfold2,.dock #dockModels.ing-unfold2>*{animation:r431Unfold .32s cubic-bezier(.34,1.35,.64,1) backwards}
@keyframes r431Unfold{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.dock .nav-btn.ing-unfold2,.dock #dockModels.ing-unfold2>*{animation:none}.dock .grp-label.ing-fold2 .chev{transition:none}}
body[data-motion="minimal"] .dock .nav-btn.ing-unfold2,body[data-motion="minimal"] .dock #dockModels.ing-unfold2>*{animation:none}
</style>
<script>
/* R431 · the side bar's Make, Learn and Your models fold away as Apps does: see the note at the top of its styles */
(function r431(){
"use strict";
var W=window,D=document;
function S6(){try{if(!state.v6||typeof state.v6!=="object")state.v6={};return state.v6;}catch(e){W.__r431=W.__r431||{};return W.__r431;}}
function keep(){try{saveState();}catch(e){}}
function phx(){return !!D.getElementById("phaistos-run")||!!W.__phaistos;}
/* 8.40, her words (8 December 2026): "Please improve and change the "Keep, Minds, Work and Make" to better reflect the pages that they
   cover and better match the rest of Ingenium. Right now the titles as they stand are very plain and basic"; and, the same day, "While I
   like the new Latin names but I think that the new section names should be in English instead of Latin to make navigating the app
   easier." Each group keeps its key (data-r431, its fold kept under the same name) and shows the English of the Latin names she liked:
   Archive (Ingenia and Memoria: what is kept), Council (Opes, Mentes and Concordia: the minds consulted, their means and their
   agreement), Writing Room (Lector and Vocatio: where the papers are written) and Workshop (Adamas and Fabrica). They are read in the
   language chosen (lang/*.json). modules/r437.js makes the first three. */
/* 8.43, her words (8 December 2026): "Please provide me with different recommendations for the "Council" names for the section on both
   Ingenium's and Phaistos side navigation bar. The current one is a bit boring. I also want different recommendations for the "Writing
   Room" and "Workshop" sections as well." She chose The Observatory (Opes, Mentes and Concordia), The Study (Lector and Vocatio) and The
   Forge (Adamas and Fabrica). Phaistos shows the same names: its Minds group is The Observatory, and its Learn folds as Ingenium's does
   (her words: "I also want the "Guidance" section renamed and made foldable to match Ingenium"). */
var SHOWN={Keep:"Archive",Minds:"The Observatory",Work:"The Study",Make:"The Forge"};
var GROUPS=[{name:"Make",re:/^\s*make\s*$/i,key:"makeFolded",ing:true},
  {name:"Learn",re:/^\s*learn\s*$/i,key:"learnFolded"},
  {name:"Your models",re:/^\s*your models\s*$/i,key:"modelsFolded",box:"dockModels"},
  {name:"The web",re:/^\s*the web\s*$/i,key:"webFolded"}];   /* 8.93: Browser and Clavis (modules/r428.js); last, for order() reads Learn as GROUPS[1] */
function dock(){return D.querySelector(".dock");}
function labelOf(g){var d=dock();if(!d)return null;if(g.box){var l=D.getElementById("modelsGroupLabel");if(l)return l;}
  var ls=d.querySelectorAll(".grp-label");for(var i=0;i<ls.length;i++){var t=ls[i].getAttribute("data-r431")||ls[i].textContent;if(g.re.test(t))return ls[i];}return null;}
function items(lab,g){if(g.box){var b=D.getElementById(g.box);return b?[b]:[];}
  var out=[],n=lab?lab.nextElementSibling:null;while(n&&!n.classList.contains("grp-label")){if(n.classList.contains("nav-btn")&&n.style.display!=="none")out.push(n);n=n.nextElementSibling;}return out;}
function count(lab,g){if(!g.box)return items(lab,g).length;var b=D.getElementById(g.box);return b?b.querySelectorAll(".model-pill,[data-model],button").length:0;}
function paint(g,anim){var lab=labelOf(g);if(!lab||!lab.classList.contains("ing-fold2"))return;var folded=!!S6()[g.key];
  lab.setAttribute("aria-expanded",folded?"false":"true");
  var dots=lab.querySelector(".ing-f2-dots");if(dots){var n=Math.min(6,count(lab,g));if(dots.childElementCount!==n){dots.innerHTML="";for(var k=0;k<n;k++)dots.appendChild(D.createElement("i"));}
    if(g.box)tint(dots,g);}
  items(lab,g).forEach(function(b,i){b.classList.toggle("ing-folded2",folded);b.classList.remove("ing-unfold2");if(!folded&&anim){void b.offsetWidth;b.classList.add("ing-unfold2");b.style.animationDelay=(i*0.035)+"s";}});}
/* each model's dot takes that model's own colour: the colour its swatch wears in the list (its bubble, or its plain colour) */
function tint(dots,g){var b=D.getElementById(g.box);if(!b)return;var sws=b.querySelectorAll(".model-pill .swatch");
  [].forEach.call(dots.children,function(dt,k){var sw=sws[k];if(!sw){dt.classList.remove("mc");return;}var cs=getComputedStyle(sw);
    var c=cs.backgroundImage&&cs.backgroundImage!=="none"?cs.backgroundImage:cs.backgroundColor;if(!c||c==="rgba(0, 0, 0, 0)"){dt.classList.remove("mc");return;}
    if(dt.style.getPropertyValue("--dc")!==c)dt.style.setProperty("--dc",c);dt.classList.add("mc");});}
function wire(g){if(g.ing&&phx())return;var lab=labelOf(g);if(!lab||lab.classList.contains("ing-fold2"))return;
  var name=(lab.getAttribute("data-r431")||lab.textContent).trim(),shown=SHOWN[name]||name;lab.setAttribute("data-r431",name);lab.classList.add("ing-fold2");lab.setAttribute("role","button");lab.tabIndex=0;
  lab.title="Fold "+shown+" away, or show it again";
  lab.innerHTML="";var t=D.createElement("span");t.textContent=shown;lab.appendChild(t);var c=D.createElement("span");c.className="chev";c.textContent="▾";lab.appendChild(c);
  var dt=D.createElement("span");dt.className="ing-f2-dots";dt.setAttribute("aria-hidden","true");lab.appendChild(dt);
  function toggle(){S6()[g.key]=!S6()[g.key];keep();paint(g,true);}
  lab.addEventListener("click",toggle);lab.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();toggle();}});paint(g,false);}
/* Learn: Custodia first, the Guide in the middle, Settings last */
function order(){var lab=labelOf(GROUPS[1]);if(!lab)return;var d=dock(),after=lab;
  ["custodia","guide","settings"].forEach(function(p){var b=d.querySelector('.nav-btn[data-page="'+p+'"]');if(!b)return;
    if(after.nextElementSibling!==b)after.parentNode.insertBefore(b,after.nextSibling);after=b;});}
function all(){try{order();GROUPS.forEach(function(g){wire(g);paint(g,false);});}catch(e){}}
function start(){all();setTimeout(all,400);setTimeout(all,1500);setTimeout(all,4000);
  /* pages added later (Custodia, Adamas, Fabrica, the models) fold with their group, and Learn keeps its order */
  try{var d=dock();if(d){var busy=false;new MutationObserver(function(){if(busy)return;busy=true;setTimeout(function(){busy=false;all();},60);}).observe(d,{childList:true,subtree:true});}}catch(e){}
  /* the page in hand is never hidden: going to it opens its group */
  try{var og=W.go;if(typeof og==="function"&&!og.__r431){var ng=function(p){var r=og.apply(this,arguments);try{GROUPS.forEach(function(g){var lab=labelOf(g);
      if(lab&&S6()[g.key]&&!g.box&&items(lab,g).some(function(b){return b.getAttribute("data-page")===p;})){S6()[g.key]=false;keep();paint(g,true);}});}catch(e){}return r;};
    ng.__r431=true;W.go=ng;try{go=ng;}catch(e){}}}catch(e){}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(start,0);});else setTimeout(start,0);
W.IngFold2={all:all,groups:GROUPS,shown:SHOWN};
})();
</script>
