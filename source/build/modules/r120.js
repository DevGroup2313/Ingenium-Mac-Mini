<script>try{(window.__ingParts=window.__ingParts||{})["p51"]="started";}catch(_){}
/* R120 · THE FORGE AND INKWELL, CARRIED INSIDE INGENIUM
   Her request (17 October 2026): "update its copies of the Forge and Inkwell since they have been updated recently."
   Ingenium now carries The Forge and Inkwell inside its own page, compressed, with each page's size and SHA-256
   fingerprint (source/build/apps/builtin, written by apps/update_builtin.py from the apps' own repositories).
   Soon after the app opens, when the app library holds no copy of one, or an older one, the built-in page is unpacked,
   checked against its size and fingerprint, and kept on this device; the copy before it stays one step back. A copy
   she added herself that is newer, or that Ingenium cannot place in order, is never replaced without her say: the
   card offers the built-in copy instead. Lector reads them, Fabrica opens them and the chat attaches them, as before.
   The Forge is named by its pass (630) as its BUILD_INFO names it; its stamp (9s62) is kept as the build.
   R122 (18 October 2026), at the owner's word, "add Carpe Diem into Ingenium as well to finish the Offline Project":
   Carpe Diem (the committee demo's standalone page, 1052) is carried and kept the same way, named by its pass.
   And the same day: "I want for Ingenium to also have an updated copy of itself to ready and work on to complete the
   Offline Project apps." A page cannot carry itself inside itself, so each new version keeps its own page instead:
   on first start it reads the page it was opened from, checks that the page names the version that is running, and
   keeps it in the app library beside the others, where Lector reads it and Fabrica opens it. A newer Ingenium added
   by hand is never replaced. Where the page was opened as a file and cannot read itself, the card says so. */
(function r120(){
var BI=/*R120_BUILTIN*/null;
/* 7.44 (r331): another person's profile carries none of her built-in apps, as the full edition carries none */
if(window.__ingGuest)BI=null;
/* 7.46, her words (19 November 2026): "Ingenium is still built into the app library for the full edition, this is unacceptable. I do
   not want any of my apps built-in any editions outside of the master edition. Ingenium itself is not exempt from that ... They should
   be starting the app fresh as a new user and none of my apps (Ingenium included) should be coming up on there unless I upload them on
   there." So no edition but the master keeps anything in the app library on first start, not even a copy of itself: the library of
   the full edition holds only the pages the person adds. */
if(typeof ING_EDITION==="string"&&ING_EDITION!=="master")BI=null;
if(!BI||typeof libKeep!=="function"||typeof libState!=="function")return;
var KEYS=["inkwell","forge","cd","lakay","clavis"].filter(function(k){return BI[k];}),DONE={},RUN=null;  /* 6.55: and Lakay; 7.65: and Clavis, her search engine, named by its pass */
/* 8.34: and any other app builtin.json names, after these, so a new app needs no change here */
Object.keys(BI).forEach(function(k){if(KEYS.indexOf(k)<0&&BI[k]&&BI[k].sha256)KEYS.push(k);});

/* 8.34: an app named by the page, or, for one added to builtin.json since, by its own title */
function nameOf(k){try{if(typeof LIB_NAMES==="object"&&LIB_NAMES[k])return LIB_NAMES[k];}catch(e){}return (BI[k]&&BI[k].title)||String(k);}
/* ---------- versions: a pass (630), a dotted version (7.42) or a Forge stamp (9s62); unlike kinds are not compared ---------- */
function parts(v){v=String(v||"").trim();var m;
  if((m=/^(\d+)s(\d+)$/.exec(v)))return {t:"stamp",n:[+m[1],+m[2]]};
  if(/^\d+(\.\d+)*$/.test(v))return {t:"num",n:v.split(".").map(Number)};
  return null;}
function cmp(a,b){var x=parts(a),y=parts(b);if(!x||!y||x.t!==y.t)return null;
  for(var i=0;i<Math.max(x.n.length,y.n.length);i++){var p=x.n[i]||0,q=y.n[i]||0;if(p!==q)return p>q?1:-1;}return 0;}
/* how the kept copy stands against the built-in one */
function standing(k){var b=BI[k],m=libState().apps[k];if(!b)return "absent";if(!m||!m.ref)return "none";
  if(String(m.sha256||"").toLowerCase()===b.sha256)return "same";
  var pairs=[[b.version,m.version],[b.build,m.version],[b.version,m.build],[b.build,m.build]];
  /* 6.7.2: a copy of the same version that Ingenium itself kept from an earlier build (the owner's words: "only the demo
     version ... should have the Demo edition of Carpe Diem loaded on it"; 6.7.1 carried the committee demo of Carpe Diem 1058,
     6.7.2 its full edition, also 1058) gives way to the one this build carries, and stays one step back; a copy of the same
     version that she added herself stays as it is */
  for(var i=0;i<pairs.length;i++){var c=cmp(pairs[i][0],pairs[i][1]);if(c!==null){if(c===0&&m.source==="built in")return "older";return c>0?"older":(c<0?"newer":"other");}}
  return "other";}

/* ---------- the built-in page: decoded, inflated, and checked before it is kept ---------- */
/* 8.39 (7 December 2026): the heavy part off the page's own thread. Her words: "As soon as I opened Ingenium, it started lagging and
   freezing inside of the app even when I am typing and my macbook's fan is just on full blast ... fix it at the root". The first
   opening of each version kept every app the page carries (some 170 MB of text with Phaistos) on the page's own thread: each file
   read whole into the page, checked, turned from base64 into bytes one character at a time, unpacked and checked again, and each
   app's whole text sent through the computer app's bridge as well. Now a worker does the reading, the check of the file beside the
   page (its length and SHA-256, as ingFill checks it), the base64 and the unpacking, and hands the bytes back without a copy; the page
   checks them against the app's size and fingerprint as before. Where a device has no worker, no unpacking stream or no fingerprints
   for a worker, the page does it as before. */
var KW=["self.onmessage=function(ev){var d=ev.data||{};",
  "function hex(b){var x=new Uint8Array(b),s='';for(var i=0;i<x.length;i++)s+=(x[i]<16?'0':'')+x[i].toString(16);return s;}",
  "function b64(t){if(typeof Uint8Array.fromBase64==='function'){try{return Uint8Array.fromBase64(t);}catch(e){}}var s=atob(t),u=new Uint8Array(s.length);for(var i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u;}",
  "var p=typeof d.text==='string'?Promise.resolve(d.text):Promise.all(d.urls.map(function(u){return fetch(u,{cache:'no-store'}).then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);return r.text();});})).then(function(a){return a.join('');});",
  "p.then(function(t){if(d.n&&t.length!==d.n)throw new Error('the file beside the page is not whole (its length differs)');",
  "  return d.sha?crypto.subtle.digest('SHA-256',new TextEncoder().encode(t)).then(function(h){if(hex(h)!==d.sha)throw new Error('the file beside the page is not whole (its fingerprint differs)');return t;}):t;})",
  ".then(function(t){var gz=b64(t.trim());t=null;return new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();})",
  ".then(function(b){self.postMessage({ok:true,out:b},[b]);},function(e){self.postMessage({ok:false,err:String(e&&e.message||e)});});};"].join("\n");
var KWURL=null;
function inWorker(el){if(typeof Worker!=="function"||typeof DecompressionStream!=="function"||typeof Blob!=="function"||!(window.crypto&&crypto.subtle))return null;
  var d={},src=el.getAttribute("data-defer");
  if(src){if(src.charAt(0)==="#")return null;
    try{d.urls=src.split(/\s+/).filter(Boolean).map(function(u){return new URL(u,document.baseURI).href;});}catch(e){return null;}
    d.n=+el.getAttribute("data-defer-bytes")||0;d.sha=el.getAttribute("data-side-sha256")||"";}
  else{var t=el.textContent;if(!t||t.length<100)return null;d.text=t;}
  return new Promise(function(res,rej){var w=null;
    try{if(!KWURL)KWURL=URL.createObjectURL(new Blob([KW],{type:"text/javascript"}));w=new Worker(KWURL);}catch(e){rej(e);return;}
    w.onmessage=function(ev){try{w.terminate();}catch(e){}var r=ev.data||{};if(r.ok&&r.out){res(new Uint8Array(r.out));return;}
      var x=new Error(r.err||"it could not be unpacked");x.inWork=true;rej(x);};
    w.onerror=function(ev){try{ev.preventDefault();}catch(e){}try{w.terminate();}catch(e){}rej(new Error("the worker could not run"));};
    w.postMessage(d);});}
function bytesOf(k){var el=document.getElementById("ing-builtin-"+k);if(!el)return Promise.reject(new Error("this page carries no copy of "+nameOf(k)));
  var off=null;try{off=inWorker(el);}catch(e){off=null;}
  if(off)return off.then(function(u8){return typeof window.ingBuiltinWhole==="function"?window.ingBuiltinWhole("ing-builtin-"+k,u8):u8;},
    function(e){if(e&&e.inWork)throw new Error(nameOf(k)+": "+e.message);return bytesHere(k,el);});
  return bytesHere(k,el);}
function bytesHere(k,el){
  /* 8.34: a copy of the page written without the files beside it (a test build: build_page.py names the app, carried.py makes its file) */
  if(el.getAttribute("data-carried-from")&&!el.getAttribute("data-defer")&&!el.textContent.trim())return Promise.reject(new Error("this copy of the page was made without the file "+nameOf(k)+" is kept in"));
  /* 6.2 (R161): on a computer the copy may still be with the app, fetched the first time it is wanted */
  return (typeof ingFill==="function"?ingFill("ing-builtin-"+k):Promise.resolve())
    .then(function(){return new Promise(function(res){var s=atob(el.textContent.trim()),u=new Uint8Array(s.length);for(var i=0;i<s.length;i++)u[i]=s.charCodeAt(i);res(u);});})
    .then(function(gz){try{if(typeof DecompressionStream==="function")
        return new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer().then(function(b){return new Uint8Array(b);},function(){return ingInflateGzip(gz);});}catch(e){}
      return ingInflateGzip(gz);})
    /* 6.82: an app carried without its own copy of itself (Carpe Diem) has it put back first (modules/r275.js) */
    .then(function(u8){return typeof window.ingBuiltinWhole==="function"?window.ingBuiltinWhole("ing-builtin-"+k,u8):u8;});}
function unpack(k){var b=BI[k];
  return bytesOf(k).then(function(u8){if(u8.length!==b.size)throw new Error(nameOf(k)+" did not unpack whole (its size differs)");
    return libSha(u8).then(function(h){if(h!==b.sha256)throw new Error(nameOf(k)+" did not unpack whole (its fingerprint differs)");return u8;});});}
function keep(k){var b=BI[k];
  /* 8.39: an app the page carries is written to the page's store; its text goes through the computer app's bridge to the disk only when
     that store would not keep it (libPut), since the page can always keep it again */
  return unpack(k).then(function(u8){var text=function(){return new TextDecoder().decode(u8);};
    return libKeep(k,Object.assign({title:b.title,version:b.version,build:b.build||"",date:b.date||"",size:b.size,sha256:b.sha256,name:b.name,source:"built in"},b.color?{color:b.color}:{}),u8,text);})
    .then(function(r){letGo(k);return r;},function(e){letGo(k);throw e;});}
/* 8.34: an app kept beside the page (carried.py: its block names its file in data-side) is let go once it is kept, or once it failed its
   check: the block is emptied and names its file again, so the page holds none of the apps in memory, however many it carries. Anything
   that wants one later fetches it again (ingFill). */
function letGo(k){try{var id="ing-builtin-"+k,el=document.getElementById(id),side=el&&el.getAttribute("data-side");
  if(!side||el.getAttribute("data-defer"))return;el.textContent="";el.setAttribute("data-defer",side);
  try{if(typeof ING_FILL==="object"&&ING_FILL)delete ING_FILL[id];}catch(e){}}catch(e){}}
/* a kept copy whose bytes are gone from this device is kept again */
function present(m){if(!m||!m.ref)return Promise.resolve(false);
  return libTx("readonly",function(s){return s.count(m.ref);}).then(function(n){if(n>0)return true;
    /* 8.39: a copy of an app the page carries is not read back whole through the computer app's bridge only to learn that it is there
       (Phaistos alone is 62 MB): missing from the page's store, it is kept again from the page */
    if(m.source==="built in"||m.source==="this copy")return false;
    return libText(m.key||"").then(function(t){return !!t;},function(){return false;});},function(){return true;});}

/* ---------- the quiet first start: once per opening, when nothing else is busy ---------- */
function seed(opts){opts=opts||{};if(RUN)return RUN;if(typeof libOn==="function"&&!libOn())return Promise.resolve({});
  var out={},kept=[],t0=Date.now();
  RUN=KEYS.reduce(function(p,k){return p.then(function(){var st=standing(k);if(st==="absent"){out[k]="absent";return;}
      var m=libState().apps[k];
      var check=st==="same"?present(Object.assign({key:k},m)).then(function(ok){return ok?"same":"lost";}):Promise.resolve(st);
      return check.then(function(s){out[k]=s;if(s!=="none"&&s!=="older"&&s!=="lost")return;
        return keep(k).then(function(r){out[k]=s==="lost"?"kept again":"kept";kept.push(nameOf(k)+" "+BI[k].version);},function(e){out[k]="failed: "+(e&&e.message||e);});});});},Promise.resolve())
  .then(function(){return selfSeed().then(function(st){out.ingenium=st;if(st==="kept"||st==="kept again")kept.push("Ingenium "+selfVersion()+" (this copy)");});})
  .then(function(){DONE=out;window.__ingBuiltin={states:out,ms:Date.now()-t0};
    if(kept.length&&!LIB.busy){LIB.warn=false;var carried=kept.filter(function(x){return !/\(this copy\)$/.test(x);}),me=kept.length>carried.length;
      LIB.note="Kept on this device from inside Ingenium: "+kept.join(", ")+"."+(carried.length?" Each app it carries was checked against its fingerprint.":"")+(me?" This copy of Ingenium was checked for the version it names.":"");}
    repaint();RUN=null;return out;});
  return RUN;}
function useBuiltin(k,btn){if(LIB.busy)return;if(btn){btn.disabled=true;btn.textContent="Keeping…";}LIB.busy="Keeping the built-in "+nameOf(k)+" "+BI[k].version+"…";libPaint();
  keep(k).then(function(r){LIB.busy=null;LIB.warn=false;DONE[k]="kept";
      LIB.note=(r==="same"?"Already kept, unchanged: ":"Kept on this device: ")+nameOf(k)+" "+BI[k].version+" (built in). The copy before it stays one step back.";},
    function(e){LIB.busy=null;LIB.warn=true;LIB.note=String(e&&e.message||e);})
  .then(repaint);}
function repaint(){try{libPaint();}catch(e){}
  try{if(typeof lxRender==="function"&&document.getElementById("l7Bf"))lxRender();}catch(e){}
  try{var c=$("libCard");if(c){var n=document.createElement("div");n.innerHTML=libCardHtml();if(n.firstChild){c.replaceWith(n.firstChild);libWire();}}}catch(e){}}

/* ---------- the Your apps card says what Ingenium carries, and offers it where her copy differs ---------- */
/* R134: the apps it carries are named by version alone, with no date (the owner's words: "keep only the build number") */
function also(a){return a.length<2?a.join(""):a.slice(0,-1).join(", ")+" and "+a[a.length-1];}
function line(){var names=KEYS.slice().reverse().filter(function(k){return BI[k];}).map(function(k){var b=BI[k];return esc(nameOf(k)+" "+b.version);});
  var keys=KEYS.slice().reverse().filter(function(k){var s=standing(k);return BI[k]&&(s==="newer"||s==="other");}).map(function(k){var s=standing(k);
    return '<button class="btn small ghost" type="button" data-bi-use="'+k+'" title="'+(s==="newer"?"Your kept copy is newer; this goes back to the built-in one, and yours stays one step back":"Your kept copy is a different build; yours stays one step back")+'">Use the built-in '+esc(nameOf(k)+" "+BI[k].version)+'</button>';});
  return '<p class="small muted lib-builtin" id="libBuiltin">Built into this Ingenium: '+also(names)+'. They are kept here on first start, checked against their fingerprints. A newer copy you add yourself always stays.'+selfLine()+'</p>'
    +(keys.length?'<div class="lx-row lib-builtin-keys">'+keys.join("")+'</div>':"");}
/* the same, in the Your apps section of Lector's page */
function lectorLine(busy){var wrap=document.createElement("div");wrap.className="lib-builtin-wrap";wrap.id="libBuiltin";
  var tmp=document.createElement("div");tmp.innerHTML=line();var p=tmp.querySelector("p");if(p){p.className="l-hint lib-builtin";p.removeAttribute("id");wrap.appendChild(p);}
  var ks=tmp.querySelectorAll("[data-bi-use]");if(ks.length){var row=document.createElement("div");row.className="l-keys";
    [].forEach.call(ks,function(b){var k=b.getAttribute("data-bi-use"),x=document.createElement("button");x.type="button";x.className="l-btn quiet";x.textContent=b.textContent;x.title=b.title;x.setAttribute("data-bi-use",k);
      x.onclick=function(){if(busy){ingToast("Lector is at work on a set. Pause it first.");return;}useBuiltin(k,x);};row.appendChild(x);});wrap.appendChild(row);}
  return wrap;}
(function wrapCard(){var oh=libCardHtml;libCardHtml=function(){var h=oh.apply(this,arguments);if(!h)return h;
    var i=h.indexOf('<div class="lx-row">');return i>=0?h.slice(0,i)+line()+h.slice(i):h;};
  var ow=libWire;libWire=function(){var r=ow.apply(this,arguments);
    document.querySelectorAll("[data-bi-use]").forEach(function(b){b.onclick=function(){useBuiltin(b.getAttribute("data-bi-use"),b);};});return r;};})();

/* ---------- the Forge named by its pass, as its own BUILD_INFO names it ---------- */
(function(){var o=libVersionOf;libVersionOf=function(key,text){var m;
  if(key==="forge"&&(m=/window\.CD_BUILD=\{date:"[^"]*",pass:"(\d+)"/.exec(String(text||""))))return m[1];
  return o.apply(this,arguments);};})();

/* ---------- Ingenium's own copy of itself, as it is now ---------- */
var SELF={state:null};
function selfVersion(){try{return String(typeof ING_VERSION!=="undefined"?ING_VERSION:"");}catch(e){return "";}}
function selfStanding(){var v=selfVersion(),m=libState().apps.ingenium;if(!v)return "absent";if(!m||!m.ref)return "none";
  var c=cmp(v,m.version);if(c===null)return "other";return c>0?"older":(c<0?"newer":"same");}
/* the page this copy was opened from: fetched, or read the older way where a fetch is refused */
function selfBytes(){var url=location.href.split("#")[0];
  /* R131: a page written into a frame (about:srcdoc, as a website shows Ingenium in a room) has no address to read back */
  if(!/^(https?|file):/i.test(location.protocol))return Promise.reject(new Error("this copy has no address of its own to read back"));
  return fetch(url,{cache:"no-store"}).then(function(r){if(!r.ok)throw new Error("no");return r.arrayBuffer();})
    .catch(function(){return new Promise(function(res,rej){try{var x=new XMLHttpRequest();x.open("GET",url,true);x.responseType="arraybuffer";
      x.onload=function(){if((x.status===200||x.status===0)&&x.response&&x.response.byteLength)res(x.response);else rej(new Error("no"));};x.onerror=function(){rej(new Error("no"));};x.send();}catch(e){rej(e);}});})
    .then(function(b){return new Uint8Array(b);});}
/* the version the page names, read from its bytes without turning the whole page into text */
function namedVersion(u8){var pat='ING_VERSION="',p=[];for(var i=0;i<pat.length;i++)p.push(pat.charCodeAt(i));
  for(var k=0,n=u8.length-p.length;k<n;k++){if(u8[k]!==p[0])continue;var j=1;while(j<p.length&&u8[k+j]===p[j])j++;
    if(j===p.length){var e=k+j,v="";while(e<u8.length&&u8[e]!==34&&v.length<20)v+=String.fromCharCode(u8[e++]);return v;}}
  return "";}
function keepSelf(){var v=selfVersion();
  return selfBytes().then(function(u8){var head=new TextDecoder().decode(u8.subarray(0,Math.min(u8.length,400000)));
      if(libDetect(head)!=="ingenium")throw new Error("the page read back is not Ingenium's");
      var nv=namedVersion(u8);if(nv!==v)throw new Error("the page read back names "+(nv||"no version")+", not "+v);
      /* 8.39: its text is made, and sent through the computer app's bridge, only if the page's store would not keep it (libPut) */
      return libSha(u8).then(function(h){var text=function(){return libShell()?new TextDecoder().decode(u8):"";};
        return libKeep("ingenium",{title:"Ingenium",version:v,build:"",date:"",size:u8.length,sha256:h,name:"ingenium.html",source:"this copy"},u8,text);});});}
function selfSeed(){var st=selfStanding();if(st==="absent"||st==="newer"||st==="other"){SELF.state=st;return Promise.resolve(st);}
  var m=libState().apps.ingenium,check=st==="same"?present(Object.assign({key:"ingenium"},m)).then(function(ok){return ok?"same":"lost";}):Promise.resolve(st);
  return check.then(function(s){if(s==="same"){SELF.state="same";return "same";}
    return keepSelf().then(function(r){SELF.state=s==="lost"?"kept again":"kept";return SELF.state;},
      function(e){SELF.state="unread";SELF.why=String(e&&e.message||e);return "unread";});});}
function selfLine(){var v=selfVersion();if(!v)return "";var st=SELF.state,m=libState().apps.ingenium;
  if(st==="unread")return ' This copy, Ingenium '+esc(v)+', could not read its own page here ('+(/^(https?|file):/i.test(location.protocol)?'it was opened as a file':'it was written into a frame')+'), so it is not kept beside them: add Ingenium’s page with Add your apps.';
  if(m&&m.ref&&cmp(v,m.version)===0)return ' Ingenium '+esc(v)+' keeps a copy of itself beside them, ready for Lector and Fabrica.';
  if(m&&m.ref&&cmp(v,m.version)<0)return ' A newer Ingenium ('+esc(m.version)+') that you added stays as it is.';
  return ' Ingenium '+esc(v)+' keeps a copy of itself beside them on first start.';}

/* ---------- when: after the app is ready and the page is idle ---------- */
function later(){var go=function(){if(LIB.busy){setTimeout(later,15000);return;}seed();};
  if(typeof requestIdleCallback==="function")requestIdleCallback(go,{timeout:20000});else setTimeout(go,500);}
(function start(){if(/[#&]ingapp=/.test(location.hash||""))return;/* R123: a window of its own keeps nothing */var tries=0;(function wait(){if(window.__ingReady===true){setTimeout(later,9000);return;}if(++tries<240)setTimeout(wait,500);})();})();
/* R125 (18 October 2026), the owner's word: "update the tours for all of the apps ... so that everything is cohesive and
   describe the latest versions of the apps". The tour names the apps Ingenium carries, where Lector keeps them. */
(function tourCard(){try{if(!BI||!Object.keys(BI).length||!Array.isArray(ING_TOUR)||ING_TOUR.some(function(s){return s.r125;}))return;  /* 6.2: only where the apps are carried */var at=-1;
  ING_TOUR.forEach(function(s,i){if(s.chap==="Lector"&&s.sub==="The brief")at=i;});if(at<0)return;
  function names(){var o=["forge","inkwell","cd"],k=Object.keys(BI).sort(function(a,b){var i=o.indexOf(a),j=o.indexOf(b);return (i<0?9:i)-(j<0?9:j);}),n=k.map(function(x){return BI[x].title||x;});
    return n.length>1?n.slice(0,-1).join(", ")+" and "+n[n.length-1]+" travel":n[0]+" travels";}
  ING_TOUR.splice(at+1,0,{r125:1,chap:"Lector",sub:"Your apps",go:function(){go("lector");},ring:[".l-apps"],
    t:"📦 Your apps, carried inside",b:"Your apps, on Lector's page, holds the family's apps. "+names()+" inside Ingenium and are kept on this device on its first start, each checked against its fingerprint, beside a copy of this Ingenium itself. Lector reads any of them from end to end, and Fabrica opens them as repositories. A newer copy you add yourself always stays.",
    tip:"Nothing needs downloading: each version of Ingenium brings the builds of its sister apps that it was made with."});}catch(e){}})();
window.IngBuiltin={lectorLine:lectorLine,meta:BI,standing:standing,seed:seed,keep:keep,unpack:unpack,use:useBuiltin,cmp:cmp,states:function(){return DONE;},
  self:{version:selfVersion,standing:selfStanding,keep:keepSelf,seed:selfSeed,state:function(){return SELF;},namedVersion:namedVersion}};
})();
;try{window.__ingParts["p51"]="running";}catch(_){}
</script>
