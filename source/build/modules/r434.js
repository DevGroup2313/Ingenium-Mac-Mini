<style id="r434-css">
/* ============ R434 · THE LANGUAGE CHOSEN (Ingenium 8.36, Phaistos 3.27, 5 December 2026) ============
   Her words (5 December 2026): "I want Ingenium and Phaistos to be translated to French, Haitian Creole, Spanish, Portuguese, Italian,
   Dutch and German. I want to add more languages down the line."
   lang/lingua.js shows the page in the language chosen; this module is where it is chosen, as Clavis offers it (the same choice in the
   menu and in Display): the first section of the Display panel, a card at the head of Settings' Everyday room, and a small chooser on the
   welcome door, so a person who reads French can choose it before anything else. Unless one is chosen, the app speaks the device's own
   language when it has it. Each language is named in its own words and never translated. The choice also reaches what Ingenium carries:
   the thoughts panel and the support module speak Carpe Diem's own French; Carpe Diem's apps on the Desk open in French; the models are
   asked to answer in the language chosen; and nothing the person writes, nor a model's reply, nor a file's name, is ever changed.
   8.39 (her words, 7 December 2026): "I want you to remove the language toggle at this ridiculous location from the home page of
   Ingenium and on the Display panel it makes no sense there and just ruins the aesthetic of the display. I made the same requests for
   Phaistos and still has not been done. I want you to use Clavis and Carpe Diem as inspiration to fix this mess." So the language is
   chosen where Clavis keeps it, in a card of its own in Settings (Everyday's first card here), and nowhere else: the welcome door and
   the Display panel no longer carry a chooser. Phaistos, made from this page, follows.
   8.40 (her words, 8 December 2026): "The language chooser for both Ingenium and Phaistos need to be moved to the top bar under the little
   flag emoji the same way it is done on Carpe Diem or some mixture of how it is done on Clavis but with room to grow". The chooser has
   moved to the top bar (modules/r441.js): Settings no longer carries its card. This module keeps the rest: the note on the licence and
   the terms, the models answering in the language chosen, and the parts carried from Carpe Diem speaking its French. */
#ingLangCard .lg-sel{min-width:180px;max-width:260px}
#ingLangCard .lg-row{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:8px 0 4px}
#ingLangCard .lg-note{margin-top:8px}
.lg-legal{margin:2px 0 10px;font-style:italic}
</style>
<script>
(function r434(){"use strict";
var W=window,D=document,L=W.IngLang;if(!L)return;
function $(id){return D.getElementById(id);}
function mk(tag,cls,txt){var e=D.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
var GLOBE='<svg class="lg-globe" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.6 3.6 5.4 3.6 8.5S14.4 17.9 12 20.5M12 3.5C9.6 6.1 8.4 8.9 8.4 12s1.2 5.9 3.6 8.5"/></svg>';

/* the person's own words, a model's reply, a file's name: never translated */
L.skip(".msg.me,.msg .md,.msg .think-body,.msg-sources ol,.msg-file,.chat-img,.sticky-body,.note-body,[data-user-text]");

/* ---------- the chooser: each language in its own words ---------- */
var ALL=[];
function sel(id){
  var s=D.createElement("select");s.id=id;s.className="lg-sel";s.setAttribute("translate","no");s.setAttribute("aria-label","Language");
  L.langs().forEach(function(o){var op=D.createElement("option");op.value=o.c;op.textContent=o.n;op.setAttribute("lang",o.h||o.c);s.appendChild(op);});
  s.value=L.code?L.code():L.lang();
  s.addEventListener("change",function(){var v=s.value;if(v===(L.code?L.code():L.lang()))return;L.set(v);try{if(W.IngSound&&IngSound.play)IngSound.play("confirm",{});}catch(e){}});
  ALL.push(s);return s;}
function sync(){var cc=L.code?L.code():L.lang();ALL.forEach(function(s){if(s.value!==cc){s.value=cc;try{if(W.IngSelect)IngSelect.refresh(s);}catch(e){}}
  try{var o=W.IngSelect&&IngSelect.of(s);if(o)[o.field,o.list,o.box,o.el].forEach(function(e){if(e&&e.setAttribute)e.setAttribute("translate","no");});}catch(e){}});}

/* a card of its own at the head of Settings' Everyday room (modules/r173.js places it by its id) */
function ensureCard(){var pg=$("page-settings");if(!pg||$("ingLangCard"))return;
  var card=mk("div","card");card.id="ingLangCard";
  var h=mk("h2","sec","Language");h.id="ingLangH";card.appendChild(h);
  card.appendChild(mk("p","small muted","Ingenium's words in the language you choose: its pages, keys, help, the tour and the Guide. What you write, your files and your notes stay as you wrote them, and the models are asked to answer you in the language you choose."));
  var row=mk("div","lg-row");row.insertAdjacentHTML("beforeend",GLOBE);row.appendChild(sel("setLangSel"));card.appendChild(row);
  /* 8.80: the same line on native speakers is gone from this card too (her 24 December words on the language panel: "it is not necessary") */
  card.appendChild(mk("p","small muted lg-note","Unless you choose one, Ingenium speaks this device's own language when it has it."));
  var first=pg.querySelector(".card");if(first&&first.parentNode)first.parentNode.insertBefore(card,first);else pg.appendChild(card);
  sync();}

/* the licence and the terms, read in another language: a note at their head says the English text is the one that applies (the
   translation only helps the reader); in English the note is hidden */
var LEGAL=["ingPermitCard","termsCard"];
function ensureLegal(){var other=L.lang()!=="en";LEGAL.forEach(function(id){var c=$(id);if(!c)return;var n=c.querySelector(".lg-legal");
  if(!n){n=mk("p","small muted lg-legal","This translation is here to help you read it. The English text is the one that applies.");
    var h=c.querySelector("h2,h3");if(h&&h.parentNode===c)c.insertBefore(n,h.nextSibling);else c.insertBefore(n,c.firstChild);}
  n.hidden=!other;});}
function ensureAll(){try{var c=$("ingLangCard");if(c&&c.parentNode)c.parentNode.removeChild(c);}catch(e){}try{ensureLegal();}catch(e){}}   /* 8.40: no card (modules/r441.js) */
/* the licence and the terms are drawn after this module starts, and drawn again now and then (each tab of the terms, the permissions), so
   the note is put back whenever one of them stands without it */
(function(){var pg=$("page-settings"),due=0;if(!pg)return;
  try{new MutationObserver(function(){if(due)return;due=1;setTimeout(function(){due=0;try{if(LEGAL.some(function(id){var c=$(id);return c&&!c.querySelector(".lg-legal");}))ensureLegal();}catch(e){}},0);})
    .observe(pg,{childList:true,subtree:true});}catch(e){}})();
ensureAll();
W.addEventListener("ing-lang",function(){sync();try{ensureLegal();}catch(e){}});
var tries=0,iv=setInterval(function(){ensureAll();if(++tries>=20)clearInterval(iv);},500);

/* ---------- the models answer in the language chosen ---------- */
try{var rl=W.ingRulesLayer;if(typeof rl==="function"&&!rl.__r434){var wrapped=function(){var s=rl.apply(this,arguments),c=L.lang(),o=L.info(c);
    if(c!=="en"&&o&&o.e)s+="\n\nLanguage: the person reads this app in "+o.e+". Write every reply in "+o.e+", unless they write to you in another language; then reply in theirs.";
    return s;};wrapped.__r434=1;W.ingRulesLayer=wrapped;}}catch(e){}

/* ---------- the parts carried whole from Carpe Diem speak their own French ---------- */
W.IngLangCD=function(){var c=L.lang();return c==="fr"?"fr":"en";};
})();
</script>
