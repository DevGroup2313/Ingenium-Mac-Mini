<style id="r447-css">
/* ============ R447 · BABYLON, LIVE, FROM THE QUIET SCREEN (8.54, 17 December 2026) ============
   Her words (14 December 2026): "Please continue working on my list of requests and finally push the live interactive 3D rendition of
   Babylon and everything else from your latest previews into the app, I am tired of waiting and want it built into the app as you
   continue to work and refine it for my apps." Before that (8 to 13 December): the Quiet Screen as an open world, cities to walk in
   with their people and cards; everything real and beautiful, like a well made video game, by Day and by Night.
   The street is the live preview of 13 December: a street of private houses after Koldewey's digging in the Merkes quarter (mud walls
   and doors, and no windows, of which he wrote "None have ever been found"; the pale wash on the walls was chosen for the picture),
   built in Blender, its light worked out by Cycles by Day
   and by Night and stored in pictures, drawn live (three.js). It can be walked and looked round in; birds and smoke move; the two men,
   Nebuchadnezzar II and Berossus, stand in it, and a press on either opens his card. Its notes say what is known and what was made
   for the picture.
   The key: on the Quiet Screen, in its row of keys beside the sound key, the screen's own raised key (its lift under the pointer, its
   seat when pressed, its Day look and its Night look): Walk in Babylon. It opens the street over the whole screen in the look the app
   shows, and the street follows the app's look at once, Auto included; the street's own Day and Night keys stay. Its back key, and
   Esc, give the Quiet Screen back, and closing the Quiet Screen closes the street too; once closed, nothing of it is drawn.
   It is carried beside the page (carried-ing-scene-babylon.txt, carried.py), read only the first time it is wanted, its length and
   fingerprint checked as every carried file is, then unpacked and checked again against the size and SHA-256 this block names
   (apps/builtin/scene_babylon.json) before it is shown. Only where it is carried (the master edition) is the key there.
   While it is fetched and unpacked, the screen says so on a cover of its own: parchment by Day, the night's deep blue by Night; the
   words read at more than 7 to 1 on each.
   8.60 (18 December 2026): Babylon made anew as a whole city (Urbs), at the owner's words ("its really hard to navigate the city of
   Babylon, it is super glitchy and keeps on freezinf and is very slow. Also, the city looks super basic and plain"): the Ishtar Gate,
   the Processional Way, Etemenanki, the walls, the river and the gardens, walked by Day and by Night under a real photographed sky whose
   clouds drift, change and break up from their edges, with moonlit clouds by Night. It has places to go to and no men's cards, so the
   key's words say so. It is opened the same way (its look in STREET_EMBED, its look changed by message, its back key and Esc hand the
   screen back), and where 3D cannot be drawn it shows its own still of Day or of Night. */
#ingWalk{position:fixed;inset:0;z-index:2147483000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;
  background:#efe6d3;color:#3a2e20;font-family:var(--serif,Georgia,"Times New Roman",serif)}
body[data-theme="night"] #ingWalk{background:#0c121d;color:#e9dec7}
#ingWalk[hidden]{display:none!important}
#ingWalk .iw-say{font-size:17px;line-height:1.5;max-width:min(560px,86vw);text-align:center;margin:0}
#ingWalk .iw-bar{width:min(240px,60vw);height:3px;border-radius:3px;background:rgba(58,46,32,.16);overflow:hidden}
body[data-theme="night"] #ingWalk .iw-bar{background:rgba(233,222,199,.16)}
#ingWalk .iw-bar i{display:block;height:100%;width:38%;border-radius:3px;background:#9a7432;animation:iwRun 1.6s ease-in-out infinite}
body[data-theme="night"] #ingWalk .iw-bar i{background:#d5b26a}
@keyframes iwRun{0%{transform:translateX(-110%)}100%{transform:translateX(290%)}}
#ingWalk.iw-failed .iw-bar{display:none}
#ingWalk .iw-frame{position:absolute;inset:0;width:100%;height:100%;border:0;display:block;background:transparent}
#ingWalk.iw-ready .iw-say,#ingWalk.iw-ready .iw-bar,#ingWalk.iw-ready .iw-back{display:none}
@media (prefers-reduced-motion:reduce){#ingWalk .iw-bar i{animation:none;width:100%;opacity:.5}}
body[data-motion="minimal"] #ingWalk .iw-bar i{animation:none;width:100%;opacity:.5}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p447"]="started";}catch(_){}
/* R447 · Babylon, live, from the Quiet Screen: see the note at the top of its styles */
(function(){"use strict";
var W=window,D=document;
if(W.__r447)return;W.__r447=1;
function $(id){return D.getElementById(id);}
function block(){return $("ing-scene-babylon");}
if(!block())return;
function night(){return D.body.getAttribute("data-theme")==="night";}
/* 8.79: the key, its back key, its cover and its tip in each of the seven languages (Spanish, Portuguese, Italian, Dutch and German read
   them in English until now) */
function lang(){try{var c=W.IngLang&&IngLang.lang();return c&&T.hasOwnProperty(c)?c:"en";}catch(e){return "en";}}
var T={en:{key:"Walk in Babylon",back:"Back to the Quiet screen",wait:"Opening Babylon\u2026",
           fail:"Babylon could not open here: ",tip:"Babylon, live: walk through it by Day or by Night, look round, or go to one of its places"},
       fr:{key:"Marcher dans Babylone",back:"Retour \u00e0 l\u2019\u00e9cran calme",wait:"Babylone s\u2019ouvre\u2026",
           fail:"Babylone n\u2019a pas pu s\u2019ouvrir ici\u00a0: ",tip:"Babylone, en direct\u00a0: parcourez-la de jour ou de nuit, regardez autour de vous, ou rendez-vous en l\u2019un de ses lieux"},
       ht:{key:"Mache nan Babil\u00f2n",back:"Retounen nan ekran kalm",wait:"Babil\u00f2n ap louvri\u2026",
           fail:"Babil\u00f2n pa t ka louvri isit la: ",tip:"Babil\u00f2n, an dir\u00e8k: mache ladan l lajounen oswa lannwit, gade toupatou, oswa ale nan youn nan kote li yo"},
       es:{key:"Pasear por Babilonia",back:"Volver a la pantalla tranquila",wait:"Abriendo Babilonia\u2026",
           fail:"Babilonia no se pudo abrir aqu\u00ed: ",tip:"Babilonia, en directo: rec\u00f3rrela de d\u00eda o de noche, mira a tu alrededor o ve a uno de sus lugares"},
       pt:{key:"Passear pela Babil\u00f4nia",back:"Voltar \u00e0 tela calma",wait:"Abrindo a Babil\u00f4nia\u2026",
           fail:"N\u00e3o foi poss\u00edvel abrir a Babil\u00f4nia aqui: ",tip:"Babil\u00f4nia, ao vivo: percorra-a de dia ou de noite, olhe ao redor ou v\u00e1 a um de seus lugares"},
       it:{key:"Passeggia per Babilonia",back:"Torna allo schermo calmo",wait:"Apertura di Babilonia\u2026",
           fail:"Non \u00e8 stato possibile aprire Babilonia qui: ",tip:"Babilonia, dal vivo: percorrila di giorno o di notte, guardati intorno o vai in uno dei suoi luoghi"},
       nl:{key:"Door Babylon wandelen",back:"Terug naar het rustige scherm",wait:"Babylon wordt geopend\u2026",
           fail:"Babylon kon hier niet openen: ",tip:"Babylon, live: wandel erdoorheen bij dag of bij nacht, kijk om je heen of ga naar een van zijn plekken"},
       de:{key:"Durch Babylon spazieren",back:"Zur\u00fcck zum ruhigen Bildschirm",wait:"Babylon wird ge\u00f6ffnet \u2026",
           fail:"Babylon konnte hier nicht ge\u00f6ffnet werden: ",tip:"Babylon, live: Durchstreife es bei Tag oder bei Nacht, schau dich um oder geh an einen seiner Orte"}};
function t(k){var w=T[lang()]||T.en;return w[k]||T.en[k];}

/* ---------- the street's page, unpacked once and kept for the session ---------- */
var text=null,pending=null;
function inflate(gz){try{if(typeof W.ingInflateGzip==="function")return Promise.resolve(W.ingInflateGzip(gz));}catch(e){}
  return Promise.reject(new Error("this device cannot unpack it"));}
function gunzip(gz){try{if(typeof DecompressionStream==="function")return new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()
    .then(function(b){return new Uint8Array(b);},function(){return inflate(gz);});}catch(e){}return inflate(gz);}
function hex(b){return [].map.call(new Uint8Array(b),function(x){return ("0"+x.toString(16)).slice(-2);}).join("");}
function page(){if(text)return Promise.resolve(text);if(pending)return pending;
  var e=block(),size=+e.getAttribute("data-size")||0,sha=String(e.getAttribute("data-sha256")||"").toLowerCase();
  if(!size||!/^[0-9a-f]{64}$/.test(sha))return Promise.reject(new Error("its copy carries no size and fingerprint to check it against"));
  pending=Promise.resolve(typeof W.ingFill==="function"?W.ingFill(e.id):null)
    .then(function(){var s=atob(block().textContent.trim()),u=new Uint8Array(s.length);for(var i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return gunzip(u);})
    .then(function(u8){if(u8.length!==size)throw new Error("it did not unpack whole (its size differs)");
      if(!(W.crypto&&crypto.subtle&&crypto.subtle.digest))throw new Error("this device cannot check its fingerprint");
      return crypto.subtle.digest("SHA-256",u8).then(function(b){if(hex(b)!==sha)throw new Error("it did not unpack whole (its fingerprint differs)");return u8;});})
    .then(function(u8){text=new TextDecoder("utf-8").decode(u8);return text;})
    .then(function(h){pending=null;return h;},function(err){pending=null;throw err;});
  return pending;}
/* the street's page with the app's look and the words of its back key put first in its head (it reads them from STREET_EMBED as it
   starts), so it opens in the look the app shows and in the app's language */
/* 8.91: the app's language goes with them (lang), so the city's own words (its veil, keys, hints, places and the lines under them)
   read in the language the app shows, not in the browser's */
function dressed(html){var cfg="<script>window.STREET_EMBED="+JSON.stringify({look:look(),back:t("back"),lang:lang()}).replace(/</g,"\\u003c")+";<\/script>";
  var at=html.indexOf("<head>");
  if(at>=0&&at<4000)return html.slice(0,at+6)+cfg+html.slice(at+6);
  return "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">"+cfg+"</head><body>"+html;}

/* ---------- the cover and the street over the whole screen ---------- */
var layer=null,frame=null,opener=null,watch=null;
function isOpen(){return !!(layer&&layer.isConnected);}
function look(){return night()?"night":"day";}
function tell(){try{if(frame&&frame.contentWindow)frame.contentWindow.postMessage({street:"look",look:look()},"*");}catch(e){}}
function close(){if(!isOpen())return;
  try{if(watch)watch.disconnect();}catch(e){}watch=null;
  if(frame){try{frame.src="about:blank";}catch(e){}frame=null;}
  layer.parentNode.removeChild(layer);layer=null;
  var k=opener&&opener.isConnected?opener:$("ingQuiet-walk");opener=null;
  try{if(k)k.focus({preventScroll:true});}catch(e){}}
function open(from){if(isOpen())return;
  var root=$("ingQuiet");if(!root)return;opener=from||null;
  layer=D.createElement("div");layer.id="ingWalk";layer.setAttribute("role","dialog");layer.setAttribute("aria-modal","true");layer.setAttribute("aria-label",t("key"));
  var say=D.createElement("p");say.className="iw-say";say.setAttribute("role","status");say.textContent=t("wait");
  var bar=D.createElement("div");bar.className="iw-bar";bar.setAttribute("aria-hidden","true");bar.appendChild(D.createElement("i"));
  var back=D.createElement("button");back.type="button";back.className="qsc-key iw-back";back.textContent=t("back");back.addEventListener("click",close);
  layer.appendChild(say);layer.appendChild(bar);layer.appendChild(back);root.appendChild(layer);
  try{back.focus({preventScroll:true});}catch(e){}
  /* the app's look, followed at once: a change of theme by hand, by Auto, or by Night falling while she is in the street */
  try{watch=new MutationObserver(tell);watch.observe(D.body,{attributes:true,attributeFilter:["data-theme"]});}catch(e){}
  page().then(function(html){if(!isOpen())return;
      var src=URL.createObjectURL(new Blob([dressed(html)],{type:"text/html;charset=utf-8"}));
      frame=D.createElement("iframe");frame.className="iw-frame";frame.title=t("tip");frame.setAttribute("referrerpolicy","no-referrer");
      frame.setAttribute("sandbox","allow-scripts allow-same-origin");
      frame.addEventListener("load",function(){if(!layer||!frame)return;layer.classList.add("iw-ready");tell();
        try{frame.focus();}catch(e){}setTimeout(function(){try{URL.revokeObjectURL(src);}catch(e){}},4000);});
      frame.src=src;layer.appendChild(frame);})
    .catch(function(err){if(!layer)return;layer.classList.add("iw-failed");say.textContent=t("fail")+String(err&&err.message||err);});}
/* the street hands the screen back (its back key, or Esc inside it) */
W.addEventListener("message",function(ev){var d=ev.data;if(!d||d.street!=="close"||!frame||ev.source!==frame.contentWindow)return;close();});
/* Esc while the cover is up closes the street only, not the Quiet Screen under it */
W.addEventListener("keydown",function(ev){if(ev.key!=="Escape"||!isOpen())return;ev.preventDefault();ev.stopPropagation();
  if(ev.stopImmediatePropagation)ev.stopImmediatePropagation();close();},true);

/* ---------- its key on the Quiet Screen, beside the sound key ---------- */
function addKey(){var root=$("ingQuiet");if(!root)return;var row=root.querySelector(".qsc-keys");if(!row)return;
  var k=$("ingQuiet-walk");
  if(!k){k=D.createElement("button");k.type="button";k.id="ingQuiet-walk";k.className="qsc-key qsc-walk";
    k.addEventListener("click",function(e){if(e){e.preventDefault();e.stopPropagation();}open(k);});
    var snd=$("ingQuiet-sound");if(snd&&snd.parentNode===row)row.insertBefore(k,snd.nextSibling);else row.appendChild(k);}
  if(k.textContent!==t("key"))k.textContent=t("key");k.title=t("tip");}
function hook(){var Q=W.IngQuiet&&W.IngQuiet.screen;if(!Q||Q.__r447)return !!Q;Q.__r447=1;
  var o=Q.open,c=Q.close;
  if(typeof o==="function")Q.open=function(){var r=o.apply(this,arguments);try{addKey();}catch(e){}return r;};
  if(typeof c==="function")Q.close=function(){try{close();}catch(e){}return c.apply(this,arguments);};
  return true;}
function start(){hook();try{addKey();}catch(e){}}
start();if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);[800,3000].forEach(function(ms){setTimeout(start,ms);});
W.IngWalk={open:function(){open(null);},close:close,isOpen:isOpen};
})();
;try{window.__ingParts["p447"]="running";}catch(_){}
</script>
