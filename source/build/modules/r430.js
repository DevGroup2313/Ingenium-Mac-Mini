<style id="r430-css">
/* ============ R430 · CLAVIS, HER SEARCH ENGINE, INSIDE THE BROWSER (Ingenium 8.24 and Phaistos 3.14, 1 December 2026) ============
   Her words (1 December 2026): "I also want for Clavis' search engine to be wired into both apps and their web browsers so that Clavis
   becomes truly embedded in their ecosystems and really function as the app's search engine to keep everything within the Offline Project
   family." The browser (modules/r428.js) keeps a place for a search engine of the family's own: a tab at the head of its strip, the words
   typed in its address, a door on its Home. This module brings Clavis into that place, where Clavis is carried: the master edition (its copy,
   ing-builtin-clavis, kept and checked by modules/r120.js), the full edition at her word ("feel free to add Clavis to Ingenium's full
   edition": its own copy, wb-clavis-page, with its size and SHA-256 fingerprint, build_page.py) and Phaistos, its full edition at her
   word ("You can add Clavis to the Phaistos' full edition, you can exempt my rule": the same, phaistos/make_phaistos.py). The Gift and
   Demo editions carry neither this module nor Clavis (editions.py). Its tab opens only when it is used (r428, 8.24): words typed in the
   address, the door on Home, or More, then Clavis, in the list; it never stands at the head of the strip, which is the app's own.
   - Clavis's own page is unpacked and checked against its size and fingerprint, then opened in a frame inside the view the first time its
     tab is shown, on this app's own origin. Nothing is written into Clavis's page: once it has opened, the browser lends it what Clavis's
     own apps lend it (its bridge, window.CarpeNative, Clavis src/core.js): a link it opens comes to a tab of the browser, its tracking marks
     taken off; and it is told whether the app is in its Day or its Night. Its own side keys stand aside: the app's own stand beside it.
   - The frame may not move the app itself to another address (it is not allowed top navigation).
   - Light on the device (her rule of 25 November): Clavis is opened only when its tab is first shown, rests while its tab is not in view,
     and is closed again five minutes after the browser is left, so it costs the device nothing while unused.
   - What Clavis keeps here (its library and its searches, in its own store, "clavis") stays on this device, as the browser's history does:
     never in a backup or in Ingenium Cloud (r143's NEVER). */
#page-browser .wb-eframe{position:absolute;inset:0;width:100%;height:100%;border:0;margin:0;padding:0;display:block;background:transparent}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p430"]="started";}catch(_){}
(function r430(){"use strict";
if(window.__ingClavisEngine)return;window.__ingClavisEngine=true;
var W=window,D=document;
var T={name:"Clavis",tip:"Clavis, your search engine",menu:"Clavis, your search engine",ph:"Search with Clavis, or type an address",door:["The search engine","Clavis, your own search engine, in a tab of its own."],
  wait:"Clavis is opening…",fail:"Clavis could not open here: ",retry:"Try again"};
function $(id){return D.getElementById(id);}
function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function empty(e){while(e&&e.firstChild)e.removeChild(e.firstChild);}
function B(){return W.IngBrowser||null;}
function night(){return D.body.getAttribute("data-theme")==="night";}

/* ---------- where Clavis is carried ---------- */
function el(){return $("wb-clavis-page")||$("ing-builtin-clavis");}
function ok(){try{if(W.__ingGuest)return false;}catch(e){}return !!el();}   /* a guest's profile carries none of her apps (r120, r331) */

/* ---------- its page, unpacked and checked ---------- */
function gunzip(gz){try{if(typeof DecompressionStream==="function")return new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()
    .then(function(b){return new Uint8Array(b);},function(){return inflate(gz);});}catch(e){}return inflate(gz);}
function inflate(gz){try{if(typeof W.ingInflateGzip==="function")return Promise.resolve(W.ingInflateGzip(gz));}catch(e){}return Promise.reject(new Error("this device cannot unpack it"));}
function hex(b){return [].map.call(new Uint8Array(b),function(x){return ("0"+x.toString(16)).slice(-2);}).join("");}
function bytes(){var e=el();if(!e)return Promise.reject(new Error("no copy of Clavis is carried here"));
  /* the master edition: the copy r120 keeps, checked by r120 against builtin.json */
  if(e.id==="ing-builtin-clavis"&&W.IngBuiltin&&typeof W.IngBuiltin.unpack==="function"&&W.IngBuiltin.meta&&W.IngBuiltin.meta.clavis)return W.IngBuiltin.unpack("clavis");
  var size=+e.getAttribute("data-size")||0,sha=String(e.getAttribute("data-sha256")||"").toLowerCase();
  if(!size||!/^[0-9a-f]{64}$/.test(sha))return Promise.reject(new Error("its copy carries no size and fingerprint to check it against"));
  return Promise.resolve(typeof W.ingFill==="function"?W.ingFill(e.id):null).then(function(){var s=atob(e.textContent.trim()),u=new Uint8Array(s.length);for(var i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return gunzip(u);})
    .then(function(u8){if(u8.length!==size)throw new Error("it did not unpack whole (its size differs)");
      if(!(W.crypto&&crypto.subtle&&crypto.subtle.digest))throw new Error("this device cannot check its fingerprint");
      return crypto.subtle.digest("SHA-256",u8).then(function(b){if(hex(b)!==sha)throw new Error("it did not unpack whole (its fingerprint differs)");return u8;});});}

/* ---------- its astrolabe on its tab: the master edition's seals (ing-seals-data) or the one Phaistos carries (wb-clavis-seal) ---------- */
var SEAL=null;
function isPic(v){return typeof v==="string"&&v.length<600000&&/^data:image\/(png|jpeg|webp);base64,[A-Za-z0-9+\/=]+$/.test(v);}
function sealSrc(){if(!SEAL){SEAL={day:"",night:""};try{var a=$("wb-clavis-seal");if(a){var o=JSON.parse(a.textContent);SEAL={day:o.day||"",night:o.night||o.day||""};}
    else{var sd=$("ing-seals-data");if(sd){var j=JSON.parse(sd.textContent),d=j.clavis,n=j.clavisN;SEAL={day:d&&d.b64?"data:image/png;base64,"+d.b64:"",night:n&&n.b64?"data:image/png;base64,"+n.b64:""};}}}catch(e){}}
  var v=night()?(SEAL.night||SEAL.day):SEAL.day;return isPic(v)?v:"";}
function face(){var s=sealSrc();if(!s)return null;var im=mk("img","wb-eseal");im.alt="";im.setAttribute("aria-hidden","true");im.draggable=false;im.src=s;return im;}

/* ---------- the frame ---------- */
var wrap=null,frame=null,state="",blob="",pend=null,wait=null,gone=0;
function note(text,retry){if(!wrap)return;if(!wait){wait=mk("div","wb-ewait");wrap.appendChild(wait);}empty(wait);var p=mk("div");p.appendChild(mk("div",null,text));
  if(retry){var k=mk("button","wb-k wb-wide",T.retry);k.type="button";k.addEventListener("click",function(){unload();open();});p.appendChild(k);}wait.appendChild(p);}
function open(){if(!ok()||!wrap)return;clearTimeout(gone);
  if(state==="ready"){if(frame&&frame.parentNode!==wrap)wrap.appendChild(frame);if(pend){var q=pend;pend=null;search(q);}return;}if(state==="loading"||state==="failed")return;
  state="loading";note(T.wait,false);
  bytes().then(function(u8){if(state!=="loading")return;
    try{sessionStorage.setItem("lv_door","1");}catch(e){}   /* Clavis's welcome door belongs to its own app; here it opens straight to its search */
    blob=URL.createObjectURL(new Blob([u8],{type:"text/html;charset=utf-8"}));
    frame=mk("iframe","wb-eframe");frame.title=T.tip;frame.setAttribute("referrerpolicy","no-referrer");
    frame.setAttribute("sandbox","allow-scripts allow-same-origin allow-forms allow-popups allow-popups-to-escape-sandbox allow-modals allow-downloads");
    frame.style.visibility="hidden";frame.addEventListener("load",onload);frame.src=blob+"#/home";wrap.appendChild(frame);})
  .catch(function(e){state="failed";note(T.fail+String(e&&e.message||e),true);});}
function onload(){if(!frame)return;var cw=null;try{cw=frame.contentWindow;if(!cw||!cw.document||String(cw.location.href).indexOf("blob:")!==0)cw=null;}catch(e){cw=null;}
  /* the frame is Clavis's alone: should anything ever carry it to another address, Clavis comes back */
  if(!cw&&state==="ready"&&blob){try{frame.src=blob+"#/home";}catch(e){}return;}
  state="ready";if(wait){wait.remove();wait=null;}frame.style.visibility="";if(cw)lend(cw);
  if(pend){var q=pend;pend=null;search(q);}}
/* what the browser lends Clavis: its links to a tab here, and the app's Day or Night (Clavis's own bridge, as on its tablet) */
function out(u){var b=B();return !!(b&&b.openFrom&&b.openFrom(u));}
/* Clavis 208 (23 December 2026): Travel opens fare sites, airlines and trains in private tabs, which keep nothing; here, in the
   browser's own private tabs, where its tab host has them. Clavis asks through its bridge (browsePrivate, canPrivate), as on its tablet. */
function canPriv(){var b=B();try{return !!(b&&typeof b.canPrivate==="function"&&b.canPrivate());}catch(e){return false;}}
function outP(u){var b=B();return canPriv()&&!!(b.openFrom&&b.openFrom(u,{private:true}));}
function lend(cw){
  /* the computer app's own bridge is the browser's alone: Clavis in its frame never greets the app's tab host itself (it would open a
     browser of its own inside this one); it lends its links to this one instead. Done as the frame's page finishes opening, before
     Clavis's own greeting runs (Clavis src/tabs.js waits for its load, then a moment) */
  try{delete cw.pywebview;}catch(e){}try{Object.defineProperty(cw,"pywebview",{configurable:false,get:function(){return undefined;},set:function(){}});}catch(e){}
  try{cw.CarpeNative={browse:function(u){return out(u);},browsePrivate:function(u){return outP(u);},canPrivate:function(){return canPriv();},openUrl:function(u){out(u);},isNight:function(){return night();}};}catch(e){}
  /* every link to another site, wherever Clavis draws it, comes to a tab of the browser, whatever Clavis's own build does with it (a copy
     older than Clavis 139 opened its links in place), and so does a page Clavis would open in a window of its own */
  try{cw.document.addEventListener("click",function(e){if(e.defaultPrevented||e.button!==0)return;var a=e.target&&e.target.closest?e.target.closest("a[href]"):null;if(!a||a.hasAttribute("download"))return;
      var href=a.getAttribute("href")||"";if(!/^https?:\/\//i.test(href))return;e.preventDefault();e.stopPropagation();if(a.getAttribute("data-private")==="1"&&outP(href))return;out(href);},true);}catch(e){}
  try{cw.open=function(u){if(u&&/^https?:\/\//i.test(String(u)))out(String(u));return null;};}catch(e){}
  /* after 8.84, her words (24 December 2026): "I just want them temporarily hidden when Clavis is opened inside of one of my other apps
     ... since they already have their own side emoji buttons ... I want them fully present inside of the Clavis app and all of its
     pages and browsers as long as there is no conflict. The hosting app's main side emoji buttons should always take precedence."
     Here the app's own side keys always stand beside Clavis's frame (8.27), so Clavis's are set aside, in this frame alone: its column
     (#fabs) and its float key (#fab-float, which Clavis adds once one of its apps is open on its desk), by one rule of style in the
     frame's own page, which holds for whatever Clavis draws later. Until now only the column was set aside, by its own style as it
     stood when the frame opened, so the float key still stood among the app's keys. Clavis's own apps keep all their keys. */
  try{var cd=cw.document;if(!cd.getElementById("ing-host-side")){var hs=cd.createElement("style");hs.id="ing-host-side";hs.textContent="#fabs,#fab-float{display:none!important}";(cd.head||cd.documentElement).appendChild(hs);}}catch(e){}
  own(cw);dress();}
/* Phaistos speaks of no other app (her words, 28 November 2026: "I don't want any mention of Ingenium"): inside Phaistos, the few places
   Clavis's own page names Ingenium (its About, its focus clock, its sealing) name Phaistos, which has each of them too */
function own(cw){if(W.ING_APP!=="phaistos")return;var d=cw.document,HAS=/\bIngenium\b/,RX=/\bIngenium\b/g;if(!d||!d.body)return;
  function fix(n){if(!n)return;if(n.nodeType===3){if(HAS.test(n.nodeValue))n.nodeValue=n.nodeValue.replace(RX,"Phaistos");return;}
    if(n.nodeType!==1||/^(SCRIPT|STYLE|TEXTAREA)$/.test(n.nodeName))return;
    ["title","aria-label","placeholder","alt"].forEach(function(a){var v=n.getAttribute(a);if(v&&HAS.test(v))n.setAttribute(a,v.replace(RX,"Phaistos"));});
    for(var c=n.firstChild;c;c=c.nextSibling)fix(c);}
  fix(d.body);if(HAS.test(d.title||""))d.title=d.title.replace(RX,"Phaistos");
  try{new cw.MutationObserver(function(ms){ms.forEach(function(m){if(m.type==="characterData")fix(m.target);else for(var i=0;i<m.addedNodes.length;i++)fix(m.addedNodes[i]);});})
    .observe(d.body,{childList:true,subtree:true,characterData:true});}catch(e){}}
function dress(){if(state!=="ready"||!frame)return;try{var L=frame.contentWindow.LV;if(!L||!L.S)return;if(typeof L.askDevice==="function")L.askDevice();
  /* held for this visit only, as Clavis's own Day and Night key holds it: Clavis opened on its own still follows its own setting */
  L.S.dress=night()?"night":"day";L.S.dressHold=1;if(typeof L.dress==="function")L.dress();if(typeof L.emit==="function")L.emit("settings","dress");
  /* 8.36: Clavis speaks the language the app is shown in (lang/lingua.js) when it knows it (English, French, Haitian Creole): given once
     to each frame and again when the app's language changes, so a theme change never undoes a language chosen in Clavis itself.
     8.69: in a language Clavis does not speak yet (Spanish, Portuguese, Italian, Dutch, German) it speaks English, so it never stays in
     the language the app was shown in before */
  var g="";try{g=W.IngLang&&IngLang.lang?IngLang.lang():"";}catch(_){}if(g&&g!=="en"&&g!=="fr"&&g!=="ht")g="en";if(g&&frame.__ingLang!==g){frame.__ingLang=g;if(typeof L.lang==="function"&&L.lang()!==g&&L.ui&&typeof L.ui.setLang==="function")L.ui.setLang(g);}}catch(e){}}
W.addEventListener("ing-lang",function(){dress();});
function search(q){if(!frame)return;try{var L=frame.contentWindow.LV;if(L&&L.ui&&typeof L.ui.submit==="function"){L.ui.submit(q);return;}
    if(L&&typeof L.go==="function"){L.go("search",{q:q,m:"everyday"});return;}}catch(e){}
  try{frame.contentWindow.location.hash="#/search?q="+encodeURIComponent(q)+"&m=everyday";}catch(e){}}
function unload(){pend=null;if(frame){try{frame.removeEventListener("load",onload);frame.src="about:blank";}catch(e){}frame.remove();frame=null;}
  if(blob){try{URL.revokeObjectURL(blob);}catch(e){}blob="";}if(wait){wait.remove();wait=null;}state="";}

/* ---------- given to the browser ---------- */
var ENGINE={name:T.name,tip:T.tip,menu:T.menu,ph:T.ph,door:T.door,ok:ok,face:face,
  show:function(w,q){wrap=w;if(q)pend=String(q);open();},
  away:function(){clearTimeout(gone);gone=setTimeout(unload,5*60e3);},
  close:function(){clearTimeout(gone);unload();},   /* its tab closed: Clavis goes at once */
  dress:dress};
var tries=0;(function give(){var b=B();if(b&&typeof b.engine==="function"){b.engine(ENGINE);return;}if(++tries<200)setTimeout(give,300);})();
/* 8.93, the owner's words (27 December 2026): "I really like the "the web" section that contains the Browser and Clavis pages in the
   Lakay app and I want it replicated and applied to Ingenium's and Phaistos's side navigation bar as well"; asked where: "Under Studio".
   Here, only where Clavis is carried: Clavis's own key, after the Browser's in The web (modules/r428.js keeps their order); it opens
   the browser with Clavis's tab in front, as Lakay's does */
var KEY_IC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="8" cy="12" r="3.6"/><path d="M11.6 12H21M18 12v3.2M15.2 12v2.2"/></svg>';
function sideKey(){var b=D.querySelector('.nav-btn[data-page="browser"]');if(!b||!ok())return false;var k=D.querySelector('.nav-btn[data-page="engine"]');
  if(!k){k=D.createElement("button");k.className="nav-btn";k.type="button";k.setAttribute("data-page","engine");k.title=T.name;k.innerHTML=KEY_IC;k.appendChild(D.createTextNode(T.name));
    k.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();var br=B();try{W.go("browser");}catch(x){}if(br&&br.engineShow)br.engineShow("");});}
  if(b.nextElementSibling!==k)b.parentNode.insertBefore(k,b.nextElementSibling);return true;}
(function seat(n){if(!sideKey()&&n<200)setTimeout(function(){seat(n+1);},300);})(0);
W.IngClavisEngine={state:function(){return state;},frame:function(){return frame;},unload:unload,ok:ok,search:function(q){var b=B();if(b&&b.engineShow)b.engineShow(q);}};
})();
;try{window.__ingParts["p430"]="running";}catch(_){}
</script>
