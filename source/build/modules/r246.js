<style id="r246-css">
/* ============ R246 · THE OFFLINE PROJECT, MADE FROM HER APPS, IN FABRICA (Ingenium 6.48, 7 November 2026; the master edition alone) ============
   Her words, choosing how the Offline Project is built into her master edition (7 November 2026): in Fabrica she chooses all four apps
   or the variation without Inkwell, and Ingenium builds it fresh from her current apps, to try it and to package it; both variations
   are listed with her apps, each built fresh when opened. And (6 November 2026): "Yes, the app library stop keeping saved copies of the
   Offline Project's page": nothing of it is kept as a copy (6.45, modules/r240.js).
   Measured on 6.47: the Offline Project was made only by source/offline_project/master_demo/build_master_demo.py, a Python program run
   by hand on a computer with the four apps' demonstrations beside it; the master edition could show its crest (6.40) and the set of
   apps it gathers (Lector, 6.43), but not make it.
   Now Fabrica's list of apps opens with The Offline Project, wearing its live crest. Its work shows the two variations (all four apps;
   Carpe Diem, The Forge and Ingenium, without Inkwell), each room with the copy of its app the library holds now (the earlier copy can
   be chosen where one is kept, and what each is is said: Ingenium's room holds this copy, the master edition, unless another copy of
   Ingenium is kept), and Make it: the one-file app of build_master_demo.py's app mode, made here, in this window: the hall (site.html,
   carried in source/build/op_make.json with the devices' pictures and the icons drawn from the master seal), and each app's page with
   the three things that program adds at its top (its own corner of the storage, the key back to the hall, no scroll bars), compressed
   inside the page. Open tries it in a window of its own; Save keeps the file where she chooses. Only the window's memory holds it while
   she works: nothing is kept in the app library.
   6.51 (7 November 2026): both variations in Code's Your apps and the + menu's One of your apps, each made fresh when chosen and handed on
   as any of her apps is (a Code project of its page; the page with the next message); the hall's words edited in Code (a project of
   the hall alone, The Offline Project's hall, used by every making until she chooses the hall Ingenium carries again). Lector already
   gathers the set in her way (6.43: choosing all four apps, or the three, gives it the master seal or the shield of three).
   6.77 (10 November 2026): demonstrations only. Her words: "I want the Offline Project apps to only contain the apps demos and never the
   full version, I just installed the mac app after shipping it inside of Ingenium's Fabrica and it had the full versions of all 4 apps
   and not the demos, please make the fix." Measured on 6.71: each room took the copy of its app the library holds, and the library
   holds her full apps (Carpe Diem 1081 whole, the Forge that makes apps, and for Ingenium this very copy, the master edition with her
   Author Studio). Now no room is taken from the library. Each holds what her own site of The Offline Project holds (1 November 2026):
   Carpe Diem's Public sample, The Forge's demonstration, Ingenium's demo edition and Inkwell's own page, given whole and checked by
   window.IngDemos (modules/r268.js) from what this copy carries; a page that is not a demonstration is refused before anything is
   made. A version kept in Fabrica says so in its history: "Made from the demonstrations". */
/* its own row above her apps (not one of the repositories: their list stays theirs) */
#fb #fbOpRow{padding-bottom:0}
#fb .f-repo.op-tile{--app:#9a7a32}
#fb.op-on .f-views{display:none !important}
.op-work{display:flex;flex-direction:column;gap:12px;padding:4px 2px 10px}
.op-lede{font-size:13px;line-height:1.55;color:var(--ink-2);margin:0;max-width:72ch}
.op-seg{display:inline-flex;border:1px solid var(--hairline);border-radius:999px;padding:3px;gap:3px;background:var(--card-lo,transparent);align-self:flex-start;flex-wrap:wrap}
.op-seg button{border:0;background:transparent;border-radius:999px;padding:6px 14px;font:600 12.5px/1.2 var(--sans);color:var(--ink-2);cursor:pointer}
.op-seg button[aria-pressed="true"]{background:var(--accent-softer);color:var(--accent-deep,var(--accent));box-shadow:inset 0 0 0 1px rgba(var(--accent-line-rgb),.45)}
.op-rooms{display:flex;flex-direction:column;border:1px solid var(--hairline);border-radius:12px;overflow:hidden}
.op-room{display:flex;align-items:center;gap:12px;padding:10px 12px;border-top:.5px solid var(--hairline)}
.op-room:first-child{border-top:0}
.op-room img{width:34px;height:34px;object-fit:contain;flex:0 0 auto}
.op-room .t{flex:1 1 auto;min-width:0}
.op-room .t b{display:block;font-size:13px;color:var(--ink-1)}
.op-room .t span{display:block;font-size:12px;color:var(--ink-3);line-height:1.4}
.op-room .t span.warn{color:var(--warn,#a35a00)}
.op-room select{max-width:210px;font-size:12px !important;padding:5px 8px !important}
.op-keys{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.op-state{font-size:12.5px;color:var(--ink-2);line-height:1.5;min-height:1.5em}
.op-state.ok{color:var(--ok,#2f7a55)}
.op-state.bad{color:var(--danger,#b3261e)}
.op-bar{height:5px;border-radius:999px;background:rgba(var(--accent-line-rgb),.14);overflow:hidden;max-width:420px}
.op-bar i{display:block;height:100%;width:0;background:#9a7a32;transition:width .25s}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p246"]="started";}catch(_){}
(function(){"use strict";
if(window.IngOffline)return;
var W=window,D=document;
function $(id){return D.getElementById(id);}
function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function btn(c,t,fn,title){var b=mk("button",c,t);b.type="button";if(title)b.title=title;b.addEventListener("click",function(e){e.stopPropagation();fn(e,b);});return b;}
function toast(t){try{ingToast(t);}catch(e){}}
function warn(e){try{console.warn("Ingenium offline project:",e);}catch(_){}}
var DATA=null;
function data(){if(DATA)return DATA;var el=$("op-make-data");if(!el)return null;try{DATA=JSON.parse(el.textContent);}catch(e){DATA=null;}return DATA;}
var KEYS4=["cd","forge","ingenium","inkwell"],KEYS3=["cd","forge","ingenium"];
var SLUG={cd:"carpe-diem",forge:"the-forge",ingenium:"ingenium",inkwell:"inkwell",clavis:"clavis"};  /* 9.19: Clavis has its room in the new hall */
var NAME={cd:"Carpe Diem",forge:"The Forge",ingenium:"Ingenium",inkwell:"Inkwell",clavis:"Clavis"};

/* ---------- 1. bytes, compressed and written as text ---------- */
function b64bytes(b64){var bin=atob(b64),u=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);return u;}
function bytesb64(u8){var CH=0x8000,out=[];for(var i=0;i<u8.length;i+=CH*48){var bin="";var end=Math.min(u8.length,i+CH*48);for(var j=i;j<end;j+=CH)bin+=String.fromCharCode.apply(null,u8.subarray(j,Math.min(end,j+CH)));out.push(btoa(bin));}
  /* each piece is a whole number of three-byte groups (CH*48 is), so the pieces join as one text */return out.join("");}
function can(){return typeof CompressionStream!=="undefined"&&typeof DecompressionStream!=="undefined";}
function gz(text){var cs=new CompressionStream("gzip"),w=cs.writable.getWriter();w.write(new TextEncoder().encode(text));w.close();return new Response(cs.readable).arrayBuffer().then(function(b){return new Uint8Array(b);});}
function gunzip64(b64){var ds=new DecompressionStream("gzip"),w=ds.writable.getWriter();w.write(b64bytes(b64));w.close();return new Response(ds.readable).text();}

/* ---------- 2. what each room holds: its app's demonstration, never a copy of the app library (6.77; modules/r268.js) ---------- */
function DX(){return W.IngDemos||null;}
function plan(four){var d=DX();try{return d?d.plan(four):{};}catch(e){return {};}}
function whyNot(four){var d=DX();if(!d)return "This copy does not carry the demonstrations The Offline Project is made from.";try{return d.why(four)||"";}catch(e){return String(e&&e.message||e);}}
/* build_master_demo.py, section 3: the character set, the storage's own corner (op:<app>:), the key back to the hall (none: in the
   one-file app the hall opened it), no scroll bars, all at the top of the page */
function prepTags(k){var X=data();return '\n<meta charset="utf-8">'+X.tags.shim.replace("__APP__",k)+X.tags.home.replace("__HOME__","null")+X.tags.nobars;}
function prep(k,s){var d=/^\s*<!doctype html>/i.exec(s),at=d?d[0].length:0;
  /* a page taken out of an Offline Project already has the shim at its top (the master edition carries its words further down, in this part) */
  if(/^\s*(<!doctype html>)?\s*<meta charset="utf-8"><script id="op-shim">/i.test(s.slice(0,400)))throw new Error(NAME[k]+": this copy was taken out of an Offline Project (it already carries the shim at its top)");
  return s.slice(0,at)+prepTags(k)+s.slice(at);}
/* the same on a page's bytes (6.77: a demonstration is never read as text whole): what comes before the place, the three things, the rest */
function prepParts(k,u8){var head=new TextDecoder().decode(u8.subarray(0,400)),d=/^\s*<!doctype html>/i.exec(head),at=d?d[0].length:0;
  if(/^\s*(<!doctype html>)?\s*<meta charset="utf-8"><script id="op-shim">/i.test(head))throw new Error(NAME[k]+": this page was taken out of an Offline Project (it already carries the shim at its top)");
  return [u8.subarray(0,at),prepTags(k),u8.subarray(at)];}
function seals(){var S=W.ING_SEALS||{},o={};KEYS4.forEach(function(k){var x=S[k];if(x&&x.b64){var u=(/^iVBOR/.test(x.b64)?"data:image/png;base64,":/^UklG/.test(x.b64)?"data:image/webp;base64,":"data:image/jpeg;base64,")+x.b64;o[k]=u;o[k+"N"]=u;}});return o;}
function iconLinks(X){return '\n<link rel="icon" href="'+X.icons.day.ico+'" sizes="16x16 32x32 48x48" data-op-icon="ico">'+'\n<link rel="icon" type="image/png" sizes="32x32" href="'+X.icons.day["32"]+'" data-op-icon="32">'+
  '\n<link rel="icon" type="image/png" sizes="192x192" href="'+X.icons.day["192"]+'" data-op-icon="192">'+'\n<link rel="apple-touch-icon" href="'+X.touch+'">';}
/* 6.51: the hall's words, edited in Code: a project of the hall alone (marked opHall), used while its page keeps the places the build fills */
function ownHallProject(){try{return (state.projects||[]).filter(function(p){return p&&p.opHall;})[0]||null;}catch(e){return null;}}
function fits(t){return !!t&&t.indexOf("/*@@BUILD@@*/{}")>=0&&t.indexOf('/*@@LOADSEAL@@*/""')>=0&&t.indexOf("<title>The Offline Project</title>")>=0&&t.indexOf('<div id="app">')>=0
  &&t.indexOf("var LANG_ORDER")>=0;}  /* 9.19: a hall kept in Code before every language was in it is no longer used in place of the newest */
function hallFrom(){var pr=ownHallProject();if(!pr||opState().ownHall===false||typeof ccLoadAll!=="function")return Promise.resolve(null);
  return Promise.resolve(ccLoadAll(pr)).then(function(){var fs=pr.files||[],f=fs.filter(function(x){return /^index\.html?$/i.test(x.name);})[0]||fs[0];var t=f&&f.text;return fits(t)?t:null;},function(){return null;});}
function hall(){return hallFrom().then(function(t){return t||gunzip64(data().site);});}

/* ---------- 3. made: the one-file app (build_master_demo.py --mode app), in this window ---------- */
function make(opts){opts=opts||{};var four=opts.four!==false,X=data(),say=opts.say||function(){};
  if(!X)return Promise.reject(new Error("This copy does not carry what the Offline Project is made from."));
  if(!can())return Promise.reject(new Error("This window cannot compress pages (it lacks CompressionStream): open Ingenium in a newer browser or the computer app."));
  var dx=DX(),no=whyNot(four);if(no)return Promise.reject(new Error(no));
  var ks=four?KEYS4:KEYS3,build={preview:false,apps:{},app:true},versions={},inside=[],n=ks.length;
  if(!four)build.without=["inkwell"];
  var p=Promise.resolve();
  ks.forEach(function(k,i){p=p.then(function(){say("Getting "+NAME[k]+"'s demonstration ready…",0.9*i/n);
      /* given whole and checked, and refused unless it is a demonstration (IngDemos.page) */
      return dx.page(k,four,function(t){say(t,0.9*(i+0.35)/n);}).then(function(d){var no2=dx.check(k,d.u8);if(no2)throw new Error(no2);
        versions[k]=d.version;if(k==="cd")build.cdEdition=d.edition==="Committee demo"?"Committee demo":"Public sample";
        say("Packing "+NAME[k]+" into the page…",0.9*(i+0.7)/n);var len=d.u8.length;
        return dx.bytes.gzip(prepParts(k,d.u8)).then(function(z){var slug=SLUG[k];inside.push('<script type="op/gz64" id="op-app-'+slug+'">'+bytesb64(z)+"<\/script>");
          build.apps[slug]=[{file:"apps/"+slug+".html",mb:Math.round(len/1e5)/10,inside:"op-app-"+slug}];});});});});
  /* the demonstrations unpacked for this making are let go of, whether it ends well or not */
  p=p.then(function(){try{dx.release();}catch(e){}},function(e){try{dx.release();}catch(_){}throw e;});
  /* 9.19: Clavis's room (the new hall, December 2026), from the copy of Clavis the app library keeps (carried since 7.65); a copy that
     cannot be read leaves the hall as build_master_demo.py leaves it without --clavis: Clavis's seal leads to its card, with no room */
  p=p.then(function(){return clavisPage();}).then(function(cl){if(!cl)return;say("Packing Clavis into the page…",0.93);
    var u8=new TextEncoder().encode(cl.text);cl.text=null;
    return dx.bytes.gzip(prepParts("clavis",u8)).then(function(z){inside.push('<script type="op/gz64" id="op-app-clavis">'+bytesb64(z)+"<\/script>");
      build.apps.clavis=[{file:"apps/clavis.html",mb:Math.round(u8.length/1e5)/10,inside:"op-app-clavis"}];versions.clavis=cl.version;});});
  return p.then(function(){say("Putting the hall together…",0.97);
    build.versions=versions;build.line=lineOf(versions,four);
    build.img={seals:X.seals||seals(),devices:X.devices};build.icons={day:X.icons.day,night:X.icons.night};
    return (opts.hall?Promise.resolve(opts.hall):hall()).then(function(site){
      var parts=[fill(site,build,X,four,opts.author!==false),"\n"];inside.forEach(function(x){parts.push(x,"\n");});parts.push("</body>\n</html>\n");inside=null;
      var blob=new Blob(parts,{type:"text/html"});say("",1);
      return {blob:blob,name:four?"The Offline Project.html":"The Offline Project (without Inkwell).html",line:build.line,versions:versions,size:blob.size,four:four};});});}
/* 9.19: the carried line of versions, as build_master_demo.py writes it */
function lineOf(v,four){return "Carpe Diem "+v.cd+" · The Forge "+v.forge+" · Ingenium "+v.ingenium+(four&&v.inkwell?" · Inkwell "+v.inkwell:"")+(v.clavis?" · Clavis "+v.clavis:"");}
/* 9.19: Clavis's page, as the app library keeps it */
function clavisPage(){try{if(typeof libText!=="function"||!libState().apps.clavis)return Promise.resolve(null);}catch(e){return Promise.resolve(null);}
  return Promise.resolve(libText("clavis")).then(function(t){if(!t)return null;var m=/<meta name="version" content="(\d+)"/.exec(t.slice(0,60000));
    if(!m){warn("the library's Clavis is not a page of Clavis");return null;}return {text:t,version:m[1]};},function(e){warn(e);return null;});}
/* 9.19: the hall filled (build_master_demo.py, section 4): its build, the loading page's shield by Day and by Night, its icons, its head;
   the Author Studio stays in her own copy, opened for her (her answer H2: "Absent; only my own copies carry it"), and is taken out of a
   copy saved or kept to be given (between its markers, as build_master_demo.py takes it out without --author) */
function fill(site,build,X,four,author){
  if(site.indexOf("/*@@BUILD@@*/{}")<0||site.indexOf('/*@@LOADSEAL@@*/""')<0||site.indexOf("<title>The Offline Project</title>")<0||site.indexOf('<div id="app">')<0)
    throw new Error("The hall's page has lost one of the places the build fills.");
  /* the hall's older studio stays out of every copy: the Offline Project's own studio (its apps' own, Ingenium's copy in op_make.json) is
     laid in below, for her own copy, as the Offline Project's packer lays it into its apps (the-offline-project-app/pack_site.py) */
  [["/*@@AUTHOR-START@@*/","/*@@AUTHOR-END@@*/"],["/*@@AUTHOR-CSS-START@@*/","/*@@AUTHOR-CSS-END@@*/"]].forEach(function(m){var i0=site.indexOf(m[0]);if(i0<0)return;
    var i1=site.indexOf(m[1],i0);if(i1>i0)site=site.slice(0,i0)+site.slice(i1+m[1].length);});
  var studio=!!(author&&X.studio&&X.studio.js);build.author=studio;
  site=site.replace("/*@@BUILD@@*/{}",function(){return JSON.stringify(build).replace(/<\//g,"<\\/");});
  site=site.replace('/*@@LOADSEAL@@*/""',function(){return JSON.stringify(X.loadseal);});
  if(site.indexOf('/*@@LOADSEALN@@*/""')>=0)site=site.replace('/*@@LOADSEALN@@*/""',function(){return JSON.stringify(X.loadsealN||X.loadseal);});
  site=site.replace("<title>The Offline Project</title>",function(){return "<title>The Offline Project</title>"+iconLinks(X);});
  if(!four)site=site.replace('content="Carpe Diem, The Forge, Ingenium and Inkwell: four apps that live on your own device, each with its live demonstration."','content="Carpe Diem, The Forge and Ingenium: three apps that live on your own device, each with its live demonstration."');
  /* 9.19: her own copy carries the Offline Project's own Author Studio, laid in as its apps lay it in: the studio reads what the hall holds
     of the apps, their words and this version through the hall's window, and stands at the end of the hall, after its tabs */
  if(studio){var END="build: BUILD, knock: knock, toast: null\n};";
    if(site.indexOf(END)>=0)site=site.replace(END,function(){return "build: BUILD, knock: knock, toast: null,\n  state: function () { return { apps: APPS, words: W, hidden: HIDDEN_APPS, order: SEAL_ORDER, editionOf: EDITION_OF, editionOnly: EDITION_ONLY, meta: META }; } };";});
    if(X.studio.css.indexOf("</style")>=0||X.studio.js.indexOf("<\/script")>=0)throw new Error("The studio holds a closing tag.");
    site=site.replace(/\s*$/,"")+'\n<style id="ops-css">\n'+X.studio.css+'</style>\n<script id="ops-js">\n'+X.studio.js+"<\/script>\n";}
  var head='<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<meta name="theme-color" content="#f5f3f7" media="(prefers-color-scheme: light)">\n<meta name="theme-color" content="#110d18" media="(prefers-color-scheme: dark)">\n<meta name="application-name" content="The Offline Project">\n';
  return head+site.replace('<div id="app">',function(){return '</head>\n<body>\n<div id="app">';});}
/* 9.19: the hall alone, made fresh from the hall Ingenium carries, with no app packed inside it (each app is in the library on its own):
   what the app library, Lector, Code and the chat read as The Offline Project's own page (modules/r480.js). Quick: nothing is unpacked */
function versNow(){var M=(DX()&&DX().meta)||{},A={};try{A=libState().apps||{};}catch(e){}var v={};
  v.cd=(M.cd&&M.cd.version)||"";v.forge=(M.forge&&M.forge.version)||"";try{v.ingenium=String(ING_VERSION);}catch(e){v.ingenium="";}
  v.inkwell=(A.inkwell&&A.inkwell.version)||"";v.clavis=(A.clavis&&A.clavis.version)||"";return v;}
function makeHall(opts){opts=opts||{};var X=data();if(!X)return Promise.reject(new Error("This copy does not carry what the Offline Project is made from."));
  var four=opts.four!==false,v=versNow(),build={preview:false,apps:{},app:true,hallOnly:true,cdEdition:"Public sample"};if(!four)build.without=["inkwell"];
  (four?KEYS4:KEYS3).concat(["clavis"]).forEach(function(k){build.apps[SLUG[k]]=[{file:"apps/"+SLUG[k]+".html"}];});
  build.versions=v;build.line=lineOf(v,four);build.icons={day:X.icons.day,night:X.icons.night};
  /* lean: the hall's own code and words, without its pictures, for a reader (Lector, the chat) to whom they are only noise */
  build.img=opts.lean?{seals:{},devices:{}}:{seals:X.seals||seals(),devices:X.devices};
  return hall().then(function(site){return fill(site,build,X,four,opts.author===true)+"\n</body>\n</html>\n";});}

/* ---------- 4. Fabrica: The Offline Project at the head of her apps ---------- */
function opState(){if(!state.opMake||typeof state.opMake!=="object")state.opMake={four:true,use:{}};if(!state.opMake.use)state.opMake.use={};return state.opMake;}
function save(){try{saveState();}catch(e){}}
var LAST=null,BUSY=false,ON=false,STATE={text:"",cls:"",pc:0};
function sig(f){var o=opState(),four=f==null?o.four!==false:!!f,hp=ownHallProject(),M=(DX()&&DX().meta)||{},v="";try{v=String(ING_VERSION);}catch(e){}
  return (four?"4":"3")+"|hall:"+(hp&&o.ownHall!==false?hp.id+":"+(hp.updated||hp.made||0):"carried")+"|cd:"+((M.cd||{}).sha256||"none")+",forge:"+((M.forge||{}).sha256||"none")+",ingenium:demo "+v+(four?",inkwell:"+((M.inkwell||{}).sha256||"none"):"");}
function H(){return W.fbHubHost||null;}
function crest(four,size){try{if(W.IngSeal&&IngSeal.el){var set=four?KEYS4.slice():KEYS3.slice(),ar=IngSeal.aspect?IngSeal.aspect(set)||1.3333:1.3333;var ce=IngSeal.el(set,{live:true,quarters:true,size:Math.round(size/ar),alt:""});if(ce){ce.setAttribute("aria-hidden","true");return ce;}}}catch(e){}
  var im=mk("img");try{im.src="data:image/png;base64,"+W.ING_SEALS.master.b64;}catch(e){}im.alt="";im.style.cssText="width:"+size+"px;height:"+size+"px;object-fit:contain";return im;}
function tile(){var box=$("fbRepos");if(!box||!data())return;var row=$("fbOpRow");
  if(!row){row=mk("div","f-repos op-row");row.id="fbOpRow";box.parentNode.insertBefore(row,box);}
  if(row.querySelector(".op-tile"))return;
  var b=mk("button","f-repo wide op-tile");b.type="button";b.setAttribute("aria-pressed",ON?"true":"false");b.title="The Offline Project, made fresh from your apps' demonstrations";
  b.appendChild(crest(opState().four!==false,42));
  var tx=mk("span","tx");tx.appendChild(mk("span","nm","The Offline Project"));var st=mk("span","stl");st.appendChild(mk("span",null,"Made from your apps' demonstrations, fresh each time"));tx.appendChild(st);b.appendChild(tx);
  b.addEventListener("click",function(){openWork();});row.appendChild(b);}
function openWork(){ON=true;var h=H();try{if(h&&h.one&&h.one())h.setPanel("work");}catch(e){}paintWork();
  [].forEach.call(D.querySelectorAll("#fbRepos .f-repo"),function(x){x.setAttribute("aria-pressed","false");});}
function room(k,four){var r=mk("div","op-room");r.setAttribute("data-room",k);var im=mk("img");try{im.src="data:image/png;base64,"+W.ING_SEALS[k].b64;}catch(e){}im.alt="";r.appendChild(im);
  var t=mk("div","t"),says=plan(four)[k];t.appendChild(mk("b",null,NAME[k]));
  t.appendChild(mk("span",says?null:"warn",says||"This copy does not carry its demonstration."));r.appendChild(t);return r;}
function setState(text,cls,pc){STATE={text:text||"",cls:cls||"",pc:pc==null?STATE.pc:pc};var s=D.querySelector(".op-work .op-state"),b=D.querySelector(".op-work .op-bar i");
  if(s){s.textContent=STATE.text;s.className="op-state"+(STATE.cls?" "+STATE.cls:"");}if(b)b.style.width=Math.round(Math.max(0,Math.min(1,STATE.pc||0))*100)+"%";}
function views(show){var fb=$("fb");if(fb)fb.classList.toggle("op-on",!show);}
function paintWork(){if(!ON)return;var w=$("fbWorkBody"),f=$("fbWorkFoot");if(!w)return;w.innerHTML="";if(f)f.innerHTML="";views(false);  /* an app's views (Now, Story, Changes, Files) are not this one's */
  try{var nm=$("fbWhName");if(nm)nm.textContent="The Offline Project";var ws=$("fbWhSeal");if(ws){var ce=crest(opState().four!==false,34);ce.id="fbWhSeal";ws.replaceWith(ce);}
    ["fbBranch","fbRun"].forEach(function(id){var x=$(id);if(x)x.hidden=true;});var chip=$("fbWorkChip");if(chip){chip.className="f-chip";chip.textContent="Made fresh";}
    var vs=$("fbViews");if(vs)[].forEach.call(vs.querySelectorAll("button"),function(b){b.setAttribute("aria-selected","false");});}catch(e){}
  var o=opState(),four=o.four!==false,box=mk("div","op-work");box.setAttribute("data-op","work");
  box.appendChild(mk("p","op-lede","Made here, fresh each time, from your apps' demonstrations: the hall with its crest, and each app's demonstration inside it, in one file that opens on any device with no connection. It never holds a full version of an app, nor this master edition. Nothing of it is kept in the app library."));
  var seg=mk("div","op-seg");seg.setAttribute("role","group");seg.setAttribute("aria-label","The variation");
  [[true,"All four apps"],[false,"Without Inkwell"]].forEach(function(x){var b=btn("",x[1],function(){o.four=x[0];save();LAST=null;paintWork();});b.setAttribute("aria-pressed",String(four===x[0]));b.setAttribute("data-four",x[0]?"1":"0");seg.appendChild(b);});
  box.appendChild(seg);
  var rooms=mk("div","op-rooms");(four?KEYS4:KEYS3).forEach(function(k){rooms.appendChild(room(k,four));});box.appendChild(rooms);
  /* 6.51: the hall: as Ingenium carries it, or hers, edited in Code */
  var hp=ownHallProject(),own=!!hp&&o.ownHall!==false,hr=mk("div","op-room op-hall");var hi=crest(four,34);hr.appendChild(hi);
  var ht=mk("div","t");ht.appendChild(mk("b",null,"The hall"));ht.appendChild(mk("span",null,own?"Yours, as you edited it in Code (The Offline Project's hall)":"As Ingenium carries it: its words in English and French, its crest and its rooms"));hr.appendChild(ht);
  var hk=mk("div","op-keys");hk.appendChild(btn("btn small",hp?"Edit it in Code":"Edit its words in Code",function(){editHall();},"Opens the hall's page in Code: its words are in its table of words (W.en and W.fr)"));
  if(hp)hk.appendChild(btn("btn small ghost",own?"Use the hall Ingenium carries":"Use yours again",function(){o.ownHall=!own;save();LAST=null;paintWork();}));hr.appendChild(hk);rooms.appendChild(hr);
  var cannot=whyNot(four);
  var keys=mk("div","op-keys");
  var mkB=btn("btn primary",BUSY?"Making…":"Make and open",function(){run("open");},"Makes it now, then opens it in a window of its own");mkB.id="opMakeOpen";
  var svB=btn("btn",BUSY?"Making…":"Save the app",function(){run("save");},"Makes it now (or uses the one just made), then saves the file");svB.id="opSave";
  mkB.disabled=svB.disabled=BUSY||!!cannot||!can();keys.appendChild(mkB);keys.appendChild(svB);box.appendChild(keys);
  var st=mk("div","op-state");box.appendChild(st);var bar=mk("div","op-bar");bar.appendChild(mk("i"));box.appendChild(bar);
  if(!can())STATE={text:"This window cannot compress pages (it lacks CompressionStream): the computer app or a newer browser can make it.",cls:"bad",pc:0};
  else if(cannot&&!BUSY)STATE={text:cannot,cls:"bad",pc:0};
  else if(!BUSY&&LAST&&LAST.sig===sig())STATE={text:"Made: "+LAST.r.name+", "+(Math.round(LAST.r.size/1e5)/10)+" MB · "+LAST.r.line+". It lives only in this window until you save it.",cls:"ok",pc:1};
  else if(!BUSY)STATE={text:"",cls:"",pc:0};
  w.appendChild(box);setState(STATE.text,STATE.cls,STATE.pc);}
/* 9.19: opened for her, her copy carries its Author Studio; saved to be given, it does not (her answer H2) */
function made(author){var s=sig()+(author?"|studio":"");if(LAST&&LAST.sig===s)return Promise.resolve(LAST.r);var o=opState();
  return make({four:o.four!==false,author:!!author,say:function(t,pc){if(t)setState(t,"",pc);}}).then(function(r){LAST={sig:s,r:r};return r;});}
/* the window is opened at the press itself (a window opened after the making, which takes a while, is refused as a pop-up), says
   that it is being made, and is given the page when it is ready */
function run(what){if(BUSY)return;var win=null;
  if(what==="open"){try{win=W.open("","_blank");}catch(e){win=null;}
    if(win)try{win.document.write('<!doctype html><meta charset="utf-8"><title>The Offline Project</title><body style="margin:0;display:grid;place-items:center;height:100vh;font:15px/1.5 -apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;background:#f5f3f7;color:#221a2e">Making the Offline Project from your apps\u2019 demonstrations\u2026</body>');win.document.close();}catch(e){}}
  BUSY=true;paintWork();setState("Getting ready…","",0.02);
  made(what==="open").then(function(r){BUSY=false;paintWork();if(what==="open")openMade(r,win);else saveMade(r);return r;},
    function(e){BUSY=false;paintWork();setState(String(e&&e.message||e),"bad",0);warn(e);try{if(win&&!win.closed)win.close();}catch(_){}});}
function openMade(r,win){var u=URL.createObjectURL(r.blob);
  if(!win||win.closed){try{win=W.open(u,"_blank");}catch(e){win=null;}if(!win){toast("This window cannot open it here, so it is saved instead.");saveMade(r);return;}}
  else{try{win.location.href=u;}catch(e){toast("This window cannot open it here, so it is saved instead.");saveMade(r);return;}}
  setTimeout(function(){try{URL.revokeObjectURL(u);}catch(e){}},600000);
  toast("The Offline Project opens in a window of its own: "+r.line+".");}
function saveMade(r){var h=H();Promise.resolve(r.blob.arrayBuffer()).then(function(buf){var u8=new Uint8Array(buf);
    if(h&&typeof h.saveBytes==="function")return h.saveBytes(r.name,"text/html",u8);
    try{if(typeof saveFileNative==="function")return saveFileNative(r.name,"text/html",u8);}catch(e){}
    var u=URL.createObjectURL(r.blob),a=mk("a");a.href=u;a.download=r.name;D.body.appendChild(a);a.click();setTimeout(function(){a.remove();URL.revokeObjectURL(u);},4000);})
    .then(function(){toast(r.name+" is saved ("+(Math.round(r.size/1e5)/10)+" MB).");},function(e){toast("It could not be saved: "+String(e&&e.message||e));});}
/* 6.51: the hall's page opened in Code (a project of its own, made once from the hall Ingenium carries) */
function editHall(){var pr=ownHallProject();try{go("code");}catch(e){}
  if(pr){setTimeout(function(){var s=(state.chats||[]).filter(function(c){return typeof ccIsCode==="function"&&ccIsCode(c)&&c.projectId===pr.id;})[0];
      if(s){state.activeChat=s.id;try{ccState().activeCode=s.id;ccState().project=pr.id;}catch(e){}save();try{renderChat();ccPaintSide();ccPaintHead();}catch(e){}try{ccLoadAll(pr).then(function(){ccShowPreview(pr);});}catch(e){}}else ccNewSession(pr);},120);return;}
  gunzip64(data().site).then(function(t){return ccMakeProject("The Offline Project's hall",[{name:"index.html",text:t}],"index.html");}).then(function(p){p.opHall=true;opState().ownHall=true;save();LAST=null;setTimeout(function(){ccNewSession(p);},120);
    toast("The hall's page is open in Code. Its words are in its table of words (W) and, for every language, in the table of the hall's blocks (TR). Make it again in Fabrica to see them in place.");},function(e){toast("The hall could not be opened: "+String(e&&e.message||e));});}
/* 6.51: made fresh for Code's Your apps and the + menu's One of your apps */
var FRESH=null;
function fresh(four){if(FRESH)return FRESH;toast("Making the Offline Project"+(four?"":" without Inkwell")+" from your apps' demonstrations. It takes a little while.");
  var o=opState(),s=sig(four);
  FRESH=(LAST&&LAST.sig===s?Promise.resolve(LAST.r):make({four:four,author:false}).then(function(r){LAST={sig:s,r:r};return r;}))
    .then(function(r){return r.blob.text().then(function(t){FRESH=null;return {r:r,text:t};});},function(e){FRESH=null;throw e;});return FRESH;}
function listRows(){return [{four:true,name:"The Offline Project",sub:"All four apps' demonstrations, made fresh"},{four:false,name:"The Offline Project, without Inkwell",sub:"The demonstrations of Carpe Diem, The Forge and Ingenium, made fresh"}];}
function wrapApps(){var A=W.IngApps;if(!A||A.__r246||typeof A.choose!=="function")return;var oc=A.choose;A.__r246=1;
  A.choose=function(){var r=oc.apply(this,arguments);try{var host=$("appsPick");if(host&&!host.querySelector(".op-row")){var cap=mk("div","cc-group op-row","The Offline Project, made from their demonstrations");cap.style.marginTop="10px";host.appendChild(cap);
      listRows().forEach(function(x){var b=mk("button","cc-prow op-row");b.type="button";b.setAttribute("data-op",x.four?"4":"3");b.appendChild(mk("b",null,x.name));b.appendChild(mk("span","small muted",x.sub));
        b.addEventListener("click",function(){b.disabled=true;fresh(x.four).then(function(f){closeModal();return ccMakeProject(f.r.four?"The Offline Project":"The Offline Project (without Inkwell)",[{name:f.r.name,text:f.text}],f.r.name).then(function(pr){ccNewSession(pr);toast("Opened "+pr.name+", made fresh ("+(Math.round(f.r.size/1e5)/10)+" MB): "+f.r.line+".");});})
          .catch(function(e){b.disabled=false;toast(x.name+": "+String(e&&e.message||e));});});host.appendChild(b);});}}catch(e){warn(e);}return r;};}
function wrapPlus(){var o=W.paintPlus;if(typeof o!=="function"||o.__r246)return;
  var f=function(view){var r=o.apply(this,arguments);try{if(view==="apps"){var m=$("chatPlusMenu");if(m&&!m.querySelector(".op-pm")&&typeof pmItem==="function"){var holder=mk("div"),sep=m.querySelector(".pm-sep");
        listRows().forEach(function(x){var it=pmItem(holder,"file",x.name,x.sub,function(b){if(b)b.disabled=true;fresh(x.four).then(function(fr){stageText(fr.r.name,fr.text,false);try{closePlus();}catch(e){}
            toast(fr.r.name+", made fresh ("+(Math.round(fr.r.size/1e5)/10)+" MB), goes with your next message.");},function(e){if(b)b.disabled=false;toast(x.name+": "+String(e&&e.message||e));});});it.classList.add("op-pm");
          if(sep)m.insertBefore(it,sep);else m.appendChild(it);});}}}catch(e){warn(e);}return r;};
  try{Object.keys(o).forEach(function(k){if(!(k in f))f[k]=o[k];});}catch(e){}f.__r246=1;W.paintPlus=f;try{paintPlus=f;}catch(e){}}
/* Fabrica paints its list and its work afresh: The Offline Project keeps its place at the head, and its work while it is chosen */
function watch(){var box=$("fbRepos"),wb=$("fbWorkBody");if(!box||box.__op)return;box.__op=1;
  box.addEventListener("click",function(e){var b=e.target&&e.target.closest&&e.target.closest(".f-repo");if(b){ON=false;views(true);}},true);
  if(wb)try{new MutationObserver(function(){if(ON&&!wb.querySelector(".op-work"))setTimeout(function(){if(ON&&!wb.querySelector(".op-work"))paintWork();},0);}).observe(wb,{childList:true});}catch(e){}
  /* 6.53: no tile pinned above Your apps (her words, 7 November 2026: "I don't want it awkwardly placed at the top of the "Your apps"
     section ... It should only be there only if I was working on it inside of Fabrica and recently shipped a new version like any
     other app"). It comes in through Bring one in, and is then a repository like any other, beside Ingenium and the rest. */
  var old=$("fbOpRow");if(old)old.remove();
  bringWatch();fixNames();}
/* Bring one in: The Offline Project, made from your apps, kept as a repository (a new version of it when it is already here) */
/* 6.66: each variation is an app of its own, as the library lists them (her words, 10 November 2026: "The Offline Project without
   Inkwell app has the wrong seal in Fabrica, it still shows the 4 quadrants in the seal with Inkwell in it"). Until 6.65 both were kept
   under the one name, so the copy without Inkwell wore the crest of four (modules/r112.js chooses the crest by the name) and its own
   card in the library said "Not made here yet". */
var OPNAME="The Offline Project",OPNAME3="The Offline Project (without Inkwell)";
function keepAsRepo(four){var H0=H();if(!H0)return;try{H0.busy("Making the Offline Project"+(four?"":" without Inkwell")+" and keeping it in Fabrica…");}catch(e){}
  var name=four?OPNAME:OPNAME3;
  return fixNames().then(function(){return fresh(four);}).then(function(f){var files=[{path:"the_offline_project.html",data:f.text}],msg="Made from the demonstrations"+(four?" (all four)":" (without Inkwell)")+": "+f.r.line;
      return IngRepo.list().then(function(rs){var mine=(rs||[]).filter(function(r){return r&&r.name===name;})[0];
        if(mine)return IngRepo.putMany(mine.id,files).then(function(){return IngRepo.commit(mine.id,msg);}).then(function(){return {id:mine.id,again:true};});
        return IngRepo.fromFiles(files,{name:name,msg:msg}).then(function(x){return {id:x.id,again:false};});});})
    .then(function(x){var h=H();try{h.FBS().sel=x.id;h.saveSoon();h.S.view="history";h.C.diff={};h.C.files={};h.C.log={};}catch(e){}ON=false;views(true);
      return h.refresh().then(function(){h.unbusy();h.paint();toast(x.again?name+" has a new version in Fabrica.":name+" is in Fabrica now, beside your other apps.");return x;});})
    .catch(function(e){try{H().unbusy();}catch(_){}toast("The Offline Project could not be made: "+String(e&&e.message||e));});}
/* 6.66: a copy kept the old way, under the name of four, whose every version was made without Inkwell, takes the name of three (and so
   its crest); one that holds versions of both keeps its name. It is looked at once each time the page opens, before anything is kept. */
var FIXED=null;
function fixNames(){if(FIXED)return FIXED;
  FIXED=Promise.resolve().then(function(){if(!W.IngRepo||typeof IngRepo.list!=="function"||typeof IngRepo.rename!=="function")return null;
    return IngRepo.list().then(function(rs){rs=rs||[];if(rs.some(function(r){return r&&r.name===OPNAME3;}))return null;
      var old=rs.filter(function(r){return r&&r.name===OPNAME&&r.head;})[0];if(!old)return null;
      return IngRepo.log(old.id,{max:500}).then(function(l){l=l||[];if(!l.length||!l.every(function(c){return /^Made from (your apps|the demonstrations) \(without Inkwell\)/.test(c.title||"");}))return null;
        return IngRepo.rename(old.id,OPNAME3).then(function(){try{var h=H();if(h){h.refresh().then(function(){h.paint();},function(){});}}catch(e){}return old.id;});});});})
    .then(null,function(e){warn(e);return null;});
  return FIXED;}
function bringOpts(sh){if(!sh||sh.querySelector(".op-bring"))return;var end=sh.querySelector(".end");
  function opt(ic,t,small,fn){var b=mk("button","f-opt op-bring");b.type="button";var i=mk("span","ic",ic),w=mk("span");w.appendChild(mk("b",null,t));w.appendChild(mk("small",null,small));b.appendChild(i);b.appendChild(w);
    b.addEventListener("click",function(){var wrap=sh.closest(".f-sheet-wrap");if(wrap)wrap.remove();fn();});if(end)sh.insertBefore(b,end);else sh.appendChild(b);return b;}
  opt("✠",OPNAME+", all four apps","Made from your apps' demonstrations (never their full versions), and kept here as an app with its versions",function(){keepAsRepo(true);});
  opt("✠",OPNAME+", without Inkwell","The demonstrations of Carpe Diem, The Forge and Ingenium, made and kept the same way",function(){keepAsRepo(false);});
  opt("✠",OPNAME+": see what each room holds, and its hall","Then make it, open it or save it",function(){openWork();});}
function bringWatch(){var root=$("fb");if(!root||root.__opBring)return;root.__opBring=1;
  try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var a=ms[i].addedNodes;for(var j=0;j<a.length;j++){var n=a[j];if(n.nodeType!==1||!n.classList||!n.classList.contains("f-sheet-wrap"))continue;
      var sh=n.querySelector(".f-sheet"),h3=sh&&sh.querySelector("h3");if(h3&&/^Bring an app in$/.test(h3.textContent))bringOpts(sh);}}}).observe(root,{childList:true});}catch(e){warn(e);}}
/* 9.19: the library's entry for the Offline Project (modules/r480.js) asks for the hall alone, or for the whole app opened for her */
W.IngOP={hall:function(o){return makeHall(o);},open:function(){run("open");},make:function(o){return make(o);},versions:function(){return versNow();},line:function(){return lineOf(versNow(),true);}};
function boot(){if(!data())return;try{wrapApps();wrapPlus();}catch(e){warn(e);}var n=0;(function again(){if($("fbRepos")){watch();return;}if(++n<240)(window.IngGate?IngGate.later:setTimeout)(again,500);})();}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",boot);else boot();
W.addEventListener("load",function(){setTimeout(boot,1200);});
try{var og=W.go;if(typeof og==="function"&&!og.__r246){var ng=function(p){var r=og.apply(this,arguments);try{if(p==="fabrica")setTimeout(function(){watch();var old=$("fbOpRow");if(old)old.remove();if(ON)paintWork();},60);}catch(e){}return r;};ng.__r246=1;W.go=ng;try{go=ng;}catch(e){}}}catch(e){}
W.IngOffline={make:make,open:openWork,keep:keepAsRepo,names:[OPNAME,OPNAME3],fixNames:function(){FIXED=null;return fixNames();},rooms:function(four){var pl=plan(four!==false);return (four===false?KEYS3:KEYS4).map(function(k){return {key:k,holds:pl[k]||""};});},why:whyNot,can:can,data:data,last:function(){return LAST&&LAST.r;},hall:hall,prep:prep,prepParts:prepParts,unpack:gunzip64,editHall:editHall,fresh:fresh};
})();
;try{window.__ingParts["p246"]="running";}catch(_){}
</script>
