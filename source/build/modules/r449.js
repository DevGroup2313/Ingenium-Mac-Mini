<style id="r449-css">
/* ============ R449 · INGENIUM AND PHAISTOS, EACH IN THE OTHER (Ingenium 8.65, Phaistos 3.59, 21 December 2026) ============
   Her words (21 December 2026): "I also want you to complete the requests of adding Ingenium into Phaistos' provider list and wiring
   that entire system in and do the same for Ingenium and add Phaistos to it as a provider and everything else." The same request in her
   earlier words: "I also want you to build into Ingenium a path to bring in exported work and data from Phaistos to Ingenium's pages and
   vice versa for Phaistos from Ingenium. I want a true pipeline built in for both apps and also for Phaistos to be offered as an option
   inside of Ingenium next to the other providers such as Claude, ChatGPT, Ollama, and etc.", and "I want Phaistos to be added under the
   list of providers to bring it work from under Ollama inside of the panel".
   Two parts, the same in both apps (Phaistos is made from this page, and each names the other):
   - Who answers: in Connect a service, under Ollama, the other app, its models lent on this computer or on another at home. It is found
     by itself (on this computer at its own address, and on the Wi-Fi), paired once (her Accept there, or its code; sealed end to end, as
     every pairing is: modules/r274.js, r319.js, r360.js), and then its models answer here, named by it in every menu ("Phaistos on this
     computer"). Messages go only to that app, on her own computers.
   - Bring in your work: in Ingenia's Bring in your work (under Ollama) and in Settings' card of chats from other assistants, the other
     app's conversations, projects, notes, parked thoughts, reminders, ways of working and sources come in beside her own: on this computer
     with one press (the computer apps read the other app's own desk and never change it: desktop/app_sib_865.py; a desk sealed by its
     sign-in opens with that app's password or its ten words, kept by neither: modules/r197.js), or, on any device, from the file that
     app's Export your data made. Nothing here is replaced, and what came in once does not come in twice.
   In Phaistos, Ingenium's name is written with an invisible word joiner inside it, so that Phaistos's renaming of the name it came with
   (phaistos/runtime.js) leaves it, as she asked: there, Ingenium is named in these places and nowhere else.
   The sheet and the lists use the page's own colours, so they follow Day and Night as the rest of Connect a service does. */
.sib-list{display:grid;gap:8px;margin:4px 2px 12px}
/* each app found lies flat at rest and rises under the pointer, as the services do (r244, r271's material): no tint */
.sib-row{display:flex;gap:10px;align-items:center;width:100%;text-align:left;padding:10px 12px;border-radius:12px;border:1px solid var(--hairline);cursor:pointer;color:var(--ink-1);font:600 13px/1.3 var(--sans);
  background:var(--card-lo,transparent);box-shadow:none;transition:transform .5s cubic-bezier(.34,1.3,.64,1),box-shadow .3s ease,border-color .3s ease}
.sib-row.mr-c3{background:var(--card-lo,transparent);box-shadow:none}
.sib-row.mr-c3.mr-ph,.sib-row.mr-c3:focus-visible{border-color:transparent;background:linear-gradient(var(--mr-keyA),var(--mr-keyB));box-shadow:var(--mr-sh-cardhi)}
@media (hover:hover){.sib-row.mr-c3:hover{border-color:transparent;background:linear-gradient(var(--mr-keyA),var(--mr-keyB));box-shadow:var(--mr-sh-cardhi)}}
.sib-row.mr-c3.mr-pd{border-color:transparent;background:linear-gradient(var(--mr-keyA),var(--mr-keyB));box-shadow:var(--mr-sh-press)}
.sib-row:focus-visible{outline:2.5px solid var(--mr-acc);outline-offset:3px}
.sib-row .wa-mono{background:var(--ok,#2f7a55)}
.sib-row .sib-t{display:flex;flex-direction:column;min-width:0;flex:1 1 auto}
.sib-row small{font-weight:500;font-size:11.5px;color:var(--ink-3)}
.sib-row .wa-tag{margin:0;flex:0 0 auto}
.sib-code{display:flex;gap:6px;align-items:center;margin:2px 0 4px}
.sib-code input{flex:1 1 auto;min-width:0;font:700 15px/1.2 ui-monospace,"SF Mono",Menlo,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase}
.sib-wait{display:flex;gap:8px;align-items:center;font-size:12.5px;line-height:1.45;color:var(--ink-2);margin:6px 0 10px}
.sib-wait i{width:7px;height:7px;flex:0 0 auto;border-radius:50%;background:var(--accent);animation:sib-b 1.2s ease-in-out infinite}
.sib-wait i:nth-child(2){animation-delay:.2s}.sib-wait i:nth-child(3){animation-delay:.4s}
@keyframes sib-b{0%,100%{opacity:.25;transform:translateY(0)}50%{opacity:1;transform:translateY(-3px)}}
@media (prefers-reduced-motion:reduce){.sib-wait i{animation:none;opacity:.7}}
body[data-motion="minimal"] .sib-wait i{animation:none;opacity:.7}
.sib-dlg .sib-kinds{display:grid;gap:5px;margin:8px 0 10px;font-size:12.8px;color:var(--ink-1)}
.sib-dlg .sib-kinds label{display:flex;gap:8px;align-items:center}
.sib-dlg .sib-kinds small{color:var(--ink-3)}
.sib-dlg input[type=password]{margin:6px 0 4px}
.sib-imp{margin-top:12px;padding-top:10px;border-top:.5px solid var(--hairline)}
.sib-imp b{display:block;font-size:13px;color:var(--ink-1);margin-bottom:3px}
.sib-imp p{margin:0}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p449"]="started";}catch(_){}
(function(){"use strict";
if(window.IngSib)return;
var W=window,D=document;
function $(id){return D.getElementById(id);}
function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function btn(cls,txt,fn,title){var b=mk("button",cls,txt);b.type="button";if(title)b.title=title;b.addEventListener("click",function(e){e.stopPropagation();fn(e);});return b;}
function toast(t){try{W.ingToast(t);}catch(e){}}
function save(){try{W.saveState();}catch(e){}}
function shell(){try{return (W.pywebview&&W.pywebview.api)||null;}catch(e){return null;}}
function clone(x){return JSON.parse(JSON.stringify(x));}
function plural(n,one,many){return n+" "+(n===1?one:(many||one+"s"));}
function day(t){try{return t?new Date(t).toLocaleDateString(undefined,{day:"numeric",month:"short",year:"numeric"}):"";}catch(e){return "";}}

/* ---------- the two names: this app's, and the other's ---------- */
var ING=["Inge","nium"].join(""),PHX="Phaistos";
function me(){var m=null;try{m=D.head&&D.head.querySelector('meta[name="application-name"]');}catch(e){}return /phaistos/i.test((m&&m.getAttribute("content"))||"")?PHX:ING;}
function sibIs(){return me()===ING?PHX:ING;}
/* as it is shown: Ingenium's name, in Phaistos, with a word joiner (U+2060) inside it, which Phaistos's renaming does not match */
function sibName(){return me()===ING?PHX:"Inge\u2060nium";}
function meName(){return me()===ING?ING:PHX;}
function same(a,b){return String(a||"").replace(/\u2060/g,"").toLowerCase()===String(b||"").replace(/\u2060/g,"").toLowerCase();}
function isSib(x){return !!(x&&x.app&&same(x.app,sibIs()));}
var LOOP=/^(?:https?:\/\/)?(?:127\.0\.0\.1|localhost|\[::1\])(?::\d+)?(?:\/|$)/i;
function here(x){return !!(x&&(x.here||LOOP.test(String(x.base||x.address||""))));}
function compName(c){return isSib(c)?sibName()+(here(c)?" on this computer":" on "+(c.name||"your other computer")):"";}
function label(k){if(!k||k.provider!=="ingenium"||!isSib(k))return "";return sibName()+(LOOP.test(String(k.base||""))?" on this computer":" on "+(k.computer||"your other computer"));}
function short(k){return k&&k.provider==="ingenium"&&isSib(k)?sibName():"";}
function svc(){var N=sibName();return {n:N,mono:me()===ING?"\u03a6":"I",says:N+" lends you its own models, on this computer or on another at home"};}

/* ---------- finding the other app: on this computer at its own address, and on the Wi-Fi ---------- */
var PORTS=[17860,17861,17862,17863,17864,17865,17866,17867,17868,17869];
function hello(addr,t){return W.netFetch("http://"+addr+"/ingenium/hello",{timeout:t||2}).then(function(r){if(!r.ok)throw new Error("answered "+r.status);return r.json();});}
function findHere(){if(typeof W.netFetch!=="function")return Promise.resolve([]);
  return Promise.all(PORTS.map(function(p){var a="127.0.0.1:"+p;return hello(a,1.5).then(function(h){return h&&h.app==="Ingenium"&&same(h.name,sibIs())?{address:a,here:1,h:h}:null;},function(){return null;});}))
    .then(function(l){return l.filter(Boolean);});}
function findNet(){if(!W.IngLend||typeof W.IngLend.find!=="function")return Promise.resolve([]);
  return Promise.resolve(W.IngLend.find()).then(function(list){return Promise.all((list||[]).map(function(x){
      if(x&&x.name)return same(x.name,sibIs())?{address:x.address,h:x}:null;   /* the computer apps say which app answers (8.65) */
      return hello(x.address,3).then(function(h){return h&&same(h.name,sibIs())?{address:x.address,h:Object.assign({},x,h)}:null;},function(){return null;});}));})
    .then(function(l){return (l||[]).filter(Boolean);},function(){return [];});}
function paired(){try{return (W.IngLend.state().computers||[]).filter(isSib);}catch(e){return [];}}
/* a paired app on this computer whose port moved (each app lends on the first free one from 17860): found at its own address again */
function reachHere(comp){if(!comp||!(comp.here||isSib(comp)&&here(comp)))return Promise.resolve(null);
  return Promise.all(PORTS.map(function(p){var a="127.0.0.1:"+p;return hello(a,1.5).then(function(h){return h&&h.app==="Ingenium"&&(!h.id||h.id===comp.id)&&(!comp.app||same(h.name,comp.app))?{b:"http://"+a,h:h}:null;},function(){return null;});}))
    .then(function(l){return l.filter(Boolean)[0]||null;});}

/* ---------- Connect a service: the other app, in three steps ---------- */
var SS=null;
function open(){SS={step:"find",found:null,busy:false,err:"",target:null,code:"",comp:null,model:"",addr:"",asking:false};paint();try{W.openModal();}catch(e){}look();}
function back(){SS=null;try{if(W.IngWho)W.IngWho.open();else W.closeModal();}catch(e){}}
function look(){if(!SS)return;var me0=SS;SS.busy=true;SS.err="";paint();
  Promise.all([findHere(),findNet()]).then(function(r){if(SS!==me0)return;var seen={},out=[];
      paired().forEach(function(c){seen[c.id]=1;(c.addrs||[]).concat([c.base]).forEach(function(b){seen[String(b||"").replace(/^https?:\/\//,"")]=1;});out.push({paired:c,address:String(c.base||"").replace(/^https?:\/\//,""),here:here(c)});});
      r[0].concat(r[1]).forEach(function(x){var id=x.h&&x.h.id;if((id&&seen[id])||seen[x.address])return;if(id)seen[id]=1;seen[x.address]=1;out.push(x);});
      SS.found=out;SS.busy=false;paint();},function(){if(SS!==me0)return;SS.found=[];SS.busy=false;paint();});}
function paint(){var box=$("modalBox");if(!box||!SS)return;box.classList.remove("pomo-card");box.innerHTML="";var w=mk("div","wa-sheet sib-sheet");box.appendChild(w);var N=sibName();
  w.appendChild(mk("h3",null,"Connect "+N));
  var st=mk("ol","wa-steps"),k=["find","pair","pick"].indexOf(SS.step);["Find "+N,"Pair once","Pick a model"].forEach(function(t,i){st.appendChild(mk("li",k===i?"on":(k>i?"done":""),t));});w.appendChild(st);
  if(SS.step==="find")stepFind(w,N);else if(SS.step==="pair")stepPair(w,N);else stepPick(w,N);}
function stepFind(w,N){
  w.appendChild(mk("p","wa-lede",N+" lends you its own models, as your other computers do: they run in "+N+", on this computer or on another at home, and your messages go only there, never online."));
  if(SS.busy){var wt=mk("div","sib-wait");wt.append(mk("i"),mk("i"),mk("i"),mk("span",null,"Looking for "+N+" on this computer and on this Wi-Fi…"));w.appendChild(wt);}
  else if(SS.found&&SS.found.length){var l=mk("div","sib-list");SS.found.forEach(function(x){l.appendChild(row(x,N));});w.appendChild(l);}
  else if(SS.found)w.appendChild(mk("p","wa-note warn",N+" was not found. Open "+N+" on this computer or on your other computer, and switch on Lend my models to my devices there (Settings, Models and AI, Your devices). Then look again."));
  if(SS.err){var er=mk("div","wa-err",SS.err);er.setAttribute("role","alert");w.appendChild(er);}
  var fa=mk("label","wa-f");fa.appendChild(mk("span",null,"Or type the address "+N+" shows on your other computer"));var ia=mk("input");ia.type="text";ia.id="sibAddr";ia.placeholder="for example 192.168.1.23 or Mac-mini.local";
  ia.autocomplete="off";ia.spellcheck=false;ia.setAttribute("autocapitalize","off");ia.value=SS.addr||"";ia.oninput=function(){SS.addr=ia.value.trim();};ia.onkeydown=function(e){if(e.key==="Enter"){e.preventDefault();byHand();}};fa.appendChild(ia);w.appendChild(fa);
  var f=mk("div","wa-foot");f.appendChild(btn("btn ghost","Back",back));f.appendChild(mk("span","wa-grow"));f.appendChild(btn("btn ghost","Use the address",byHand));
  var lk=btn("btn primary",SS.busy?"Looking…":"Look again",look);lk.disabled=!!SS.busy;lk.id="sibLook";f.appendChild(lk);w.appendChild(f);}
function row(x,N){var c=x.paired,h=x.h||{},ih=x.here||here(c||x),r=btn("sib-row mr-c3 mr-pop","",function(){choose(x);});r.setAttribute("data-addr",x.address||"");r.setAttribute("data-lean",".5");
  var mo=mk("span","wa-mono",svc().mono);mo.setAttribute("aria-hidden","true");r.appendChild(mo);
  var t=mk("span","sib-t");t.appendChild(mk("span",null,N+(ih?" on this computer":" on "+((c&&c.name)||h.computer||x.address))));
  var n=c?(c.models||[]).length:(+h.models||0);
  t.appendChild(mk("small",null,(c?"Paired · ":"")+plural(n,"model")+(c&&(c.status==="away")?" · not found now":"")+(!c&&h.lends===false?" · not lending now":"")));r.appendChild(t);
  r.appendChild(mk("span","wa-tag",c?"Use it":(h.ask&&h.seal?"Press to ask":"Pair")));return r;}
function byHand(){var a=String(SS&&SS.addr||"").trim().replace(/^https?:\/\//i,"").replace(/\/.*$/,"");if(!a){SS.err="Type the address first.";paint();return;}
  if(!/:\d+$/.test(a))a+=":17860";var me0=SS;SS.busy=true;SS.err="";paint();
  hello(a,8).then(function(h){if(SS!==me0)return;SS.busy=false;
      if(!h||h.app!=="Ingenium"){SS.err="Something answered at that address, but it is not "+N0()+".";paint();return;}
      if(!same(h.name,sibIs())){SS.err="That is "+(same(h.name,me())?meName():String(h.name||"another app"))+", not "+N0()+". Type the address "+N0()+" shows.";paint();return;}
      choose({address:a,h:h,here:LOOP.test(a)});},
    function(e){if(SS!==me0)return;SS.busy=false;SS.err="Nothing answered at "+a+". Check that "+N0()+" is open there with Lend my models to my devices switched on, and that both are on the same Wi-Fi.";paint();});}
function N0(){return sibName();}
function compById(id){try{return (W.IngLend.state().computers||[]).filter(function(c){return c.id===id;})[0]||null;}catch(e){return null;}}
function choose(x){SS.err="";
  if(x.paired){var c=x.paired;SS.comp=c;SS.model=c.model||(c.models||[])[0]||"";SS.step="pick";paint();
    try{Promise.resolve(W.IngLend.check(c.id,{find:true})).then(function(){if(SS&&SS.comp&&SS.comp.id===c.id){SS.comp=compById(c.id)||SS.comp;paint();}});}catch(e){}return;}
  SS.target=x;SS.step="pair";SS.code="";SS.asking=false;paint();
  if(x.h&&x.h.ask&&x.h.seal)ask();
  else setTimeout(function(){var i=$("sibCode");if(i)try{i.focus();}catch(_){}},60);}
function ask(){var x=SS&&SS.target,me0=SS;if(!x||!W.IngLend||typeof W.IngLend.ask!=="function")return;SS.asking=true;SS.err="";paint();
  Promise.resolve().then(function(){return W.IngLend.ask(x.address,"use",null);}).then(function(comp){if(SS!==me0)return;SS.asking=false;after(comp,x);},
    function(e){if(SS!==me0)return;SS.asking=false;var m=String(e&&e.message||e||"");if(!/stopped/i.test(m))SS.err=m;paint();
      setTimeout(function(){var i=$("sibCode");if(i)try{i.focus();}catch(_){}},60);});}
function pairCode(){var x=SS&&SS.target,me0=SS,code=String(SS&&SS.code||"").trim();if(!x)return;
  if(code.replace(/[^A-Za-z0-9]/g,"").length<8){SS.err="Type the eight-letter code "+sibName()+" shows (Settings, Models and AI, Your devices).";paint();return;}
  SS.busy=true;SS.err="";paint();
  Promise.resolve().then(function(){return W.IngLend.pair(x.address,code,null);}).then(function(comp){if(SS!==me0)return;SS.busy=false;after(comp,x);},
    function(e){if(SS!==me0)return;SS.busy=false;SS.err=String(e&&e.message||e);paint();});}
function after(comp,x){if(!comp){SS.err="It could not be paired.";paint();return;}
  if(!comp.app&&x.h&&x.h.name)comp.app=String(x.h.name).slice(0,40);if(x.here||LOOP.test(String(comp.base||"")))comp.here=1;save();
  try{W.IngLend.repaint();}catch(e){}
  SS.comp=compById(comp.id)||comp;SS.model=comp.model||(comp.models||[])[0]||"";SS.step="pick";paint();}
function stepPair(w,N){var x=SS.target||{},h=x.h||{},where=x.here?"on this computer":"on "+(h.computer||x.address),asks=!!(h.ask&&h.seal);
  w.appendChild(mk("p","wa-lede","Pair once with "+N+" "+where+". Afterwards it is found again by itself, and everything between the two apps is sealed end to end."));
  if(SS.asking){var wt=mk("div","sib-wait");wt.append(mk("i"),mk("i"),mk("i"),mk("span",null,N+" asks you there: go to "+N+" and press Accept. If both show four words, check that they are the same."));w.appendChild(wt);}
  var fk=mk("label","wa-f");fk.appendChild(mk("span",null,(asks?"Or type the code ":"Type the code ")+N+" shows (Settings, Models and AI, Your devices)"));
  var rc=mk("div","sib-code"),ic=mk("input");ic.type="text";ic.id="sibCode";ic.maxLength=9;ic.placeholder="K7QM-4HXP";ic.autocomplete="off";ic.spellcheck=false;ic.setAttribute("autocapitalize","characters");ic.value=SS.code||"";
  ic.oninput=function(){var v=ic.value.toUpperCase().replace(/[^A-Z0-9]/g,"").slice(0,8);if(v.length>4)v=v.slice(0,4)+"-"+v.slice(4);ic.value=v;SS.code=v;};
  ic.onkeydown=function(e){if(e.key==="Enter"){e.preventDefault();pairCode();}};rc.appendChild(ic);fk.appendChild(rc);w.appendChild(fk);
  if(SS.err){var er=mk("div","wa-err",SS.err);er.setAttribute("role","alert");w.appendChild(er);}
  var f=mk("div","wa-foot");f.appendChild(btn("btn ghost","Back",function(){SS.step="find";SS.err="";paint();}));f.appendChild(mk("span","wa-grow"));
  if(asks&&!SS.asking)f.appendChild(btn("btn","Ask again",ask));
  var go=btn("btn primary",SS.busy?"Pairing…":"Pair",pairCode);go.disabled=!!SS.busy;go.id="sibPair";f.appendChild(go);w.appendChild(f);}
function stepPick(w,N){var c=SS.comp||{},names=(c.models||[]).slice(),where=here(c)?"on this computer":"on "+(c.name||"your other computer");
  w.appendChild(mk("p","wa-note ok","Paired with "+N+" "+where+": "+plural(names.length,"model")+". Choose the one that answers; the others stay a press away in the menu beside the message box."));
  if(!names.length)w.appendChild(mk("p","wa-note warn",N+" has no models to lend yet. Get one in "+N+" first, then come back."));
  var list=mk("div","wa-models");list.setAttribute("role","radiogroup");list.setAttribute("aria-label","Models");
  names.forEach(function(n){var b=btn("wa-model","",function(){SS.model=n;[].forEach.call(list.querySelectorAll(".wa-model"),function(x){x.setAttribute("aria-checked",x.getAttribute("data-m")===n?"true":"false");});var u=$("sibUse");if(u)u.textContent="Use "+n;});
    b.setAttribute("role","radio");b.setAttribute("data-m",n);b.setAttribute("aria-checked",n===SS.model?"true":"false");b.title=n;b.appendChild(mk("span",null,n));if(n===c.model)b.appendChild(mk("span","wa-sug","suggested"));list.appendChild(b);});
  if(names.length)w.appendChild(list);
  var f=mk("div","wa-foot");f.appendChild(btn("btn ghost","Back",function(){SS.step="find";paint();look();}));f.appendChild(mk("span","wa-grow"));
  if(names.length){var u=btn("btn primary","Use "+(SS.model||names[0]),useIt);u.id="sibUse";f.appendChild(u);}w.appendChild(f);}
function useIt(){var c=SS&&SS.comp,m=(SS&&SS.model)||((c&&c.models)||[])[0];if(!c)return;SS=null;try{W.closeModal();}catch(e){}
  try{W.IngLend.use(c.id,m);}catch(e){toast(String(e&&e.message||e));return;}
  try{var cl=W.state.cloud||{};if(cl.lendId===c.id&&!cl.app){cl.app=c.app||sibIs();save();}}catch(e){}
  try{W.paintChatTop();}catch(e){}}

/* ---------- bring in the other app's work ---------- */
function canHere(){var a=shell();return !!(a&&typeof a.sib_desk==="function");}
/* Ingenia's Bring in your work: its own way, under Ollama (modules/r208.js) */
function way(wayFn,key){var N=sibName(),hOk=canHere();
  wayFn(N,(hOk?N+" keeps its own conversations, projects, notes and sources on this computer. "+meName()+" reads them there on your press, shows you what it found, and brings in only what you choose, beside your own work; "+N+"'s copy is never changed. "
      :"In the "+meName()+" app on your Mac or Windows computer, "+N+"'s work on that computer comes in with one press. ")+"On any device, bring in the file "+N+" makes in Settings, Your data, Export your data.",
    (hOk?[key("primary","Bring in "+N+"'s work from this computer",readHere)]:[]).concat([key(hOk?"":"primary","Bring in a "+N+" export",chooseFile)]));}
/* Settings: the card of chats from other assistants (modules/r160.js) gains the other app */
function importRow(c){if(!c)return;var hOk=canHere(),old=c.querySelector(".sib-imp");if(old){if(old.getAttribute("data-here")===String(hOk))return;old.remove();}
  var N=sibName(),s=mk("div","sib-imp");s.setAttribute("data-here",String(hOk));   /* drawn again when the computer app's bridge comes (pywebview's comes after the page) */
  s.appendChild(mk("b",null,"From "+N));
  s.appendChild(mk("p","small muted",N+"'s conversations, projects, notes, parked thoughts, reminders, ways of working and sources, brought in beside your own: "+(hOk?"from "+N+" on this computer, or ":"")+"from the file "+N+"'s Export your data makes. "+N+"'s own copy is never changed."));
  var r=mk("div","imp-row");if(hOk)r.appendChild(btn("btn","Bring in "+N+"'s work from this computer…",readHere));r.appendChild(btn(hOk?"btn ghost":"btn","Bring in a "+N+" export…",chooseFile));s.appendChild(r);
  var lst=c.querySelector(".imp-list");if(lst&&lst.parentNode===c)c.insertBefore(s,lst);else c.appendChild(s);}
function addRow(){try{importRow($("ingImportCard"));}catch(e){}}

function dlg(title){var box=$("modalBox");if(!box)return null;box.classList.remove("pomo-card");box.innerHTML="";var w=mk("div","imp-dlg sib-dlg");w.appendChild(mk("h3",null,title));
  var sum=mk("div","imp-sum");sum.setAttribute("role","status");w.appendChild(sum);box.appendChild(w);try{W.openModal();}catch(e){}w.sum=sum;return w;}
function closeKey(w,txt){var a=mk("div","imp-acts");a.appendChild(btn("btn primary",txt||"Close",function(){try{W.closeModal();}catch(e){}}));w.appendChild(a);}
function readHere(){var a=shell(),N=sibName();if(!(a&&typeof a.sib_desk==="function")){toast("Only the "+meName()+" app on a computer reads "+N+"'s work by itself. Bring in the file "+N+" exports instead.");return;}
  var w=dlg("Bring in "+N+"'s work");if(!w)return;w.sum.textContent="Looking for "+N+"'s work on this computer…";
  Promise.resolve().then(function(){return a.sib_desk();}).then(function(r){
      if(!r||!r.found){w.sum.textContent=N+" keeps no work on this computer yet. If it is on another of your computers, export your data there (Settings, Your data, Export your data), then bring that file in here.";closeKey(w);return;}
      if(r.ok===false){w.sum.textContent=r.error==="TOOBIG"?N+"'s work is larger than "+meName()+" reads at once (over 64 MB). Export it from "+N+" instead, a part at a time.":N+"'s work could not be read here ("+r.error+").";closeKey(w);return;}
      if(r.sealed){askSecret(w,r.text,r.head||{},true);return;}
      readText(w,r.text,null,true);},function(e){w.sum.textContent="It could not be read: "+(e&&e.message||e);closeKey(w);});}
function askSecret(w,env,head,onHere){var N=sibName(),L=W.IngLock;
  if(!L||typeof L.openOther!=="function"){w.sum.textContent=N+"'s work is sealed by its sign-in, and this page cannot open it. In "+N+", export your data (Settings, Your data), then bring that file in here.";closeKey(w);return;}
  w.querySelector("h3").textContent=N+"'s work is sealed";
  w.sum.textContent=N+" keeps its work sealed by its sign-in"+(head.lockUser?" ("+head.lockUser+")":"")+". Type "+N+"'s password, or its ten words, to open it here. They open it once, on this device; neither app keeps them.";
  var i=mk("input");i.type="password";i.id="sibSecret";i.autocomplete="off";i.spellcheck=false;i.setAttribute("aria-label",N+"'s password or its ten words");w.appendChild(i);
  var er=mk("div","wa-err");er.hidden=true;er.setAttribute("role","alert");w.appendChild(er);
  var acts=mk("div","imp-acts"),no=btn("btn ghost","Cancel",function(){try{W.closeModal();}catch(e){}}),go=btn("btn primary","Open it",function(){run();});acts.append(no,go);w.appendChild(acts);
  function run(){var sec=i.value;if(!sec){i.focus();return;}go.disabled=true;go.textContent="Opening…";er.hidden=true;
    L.openOther(env,sec).then(function(o){i.value="";[i,er,acts].forEach(function(x){x.remove();});w.querySelector("h3").textContent="Bring in "+N+"'s work";readText(w,o.text,o.open,onHere);},
      function(e){go.disabled=false;go.textContent="Open it";er.hidden=false;er.textContent=e&&e.message==="nosubtle"?"This page cannot open a sealed desk here. In "+N+", export your data, then bring that file in here.":"That password, or those words, do not open it.";i.select();});}
  i.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();run();}});setTimeout(function(){try{i.focus();}catch(_){}},60);}
function readText(w,text,opener,onHere){var st=null;try{st=JSON.parse(text);}catch(e){}
  if(!st||typeof st!=="object"){w.sum.textContent="That could not be read as "+sibName()+"'s work.";closeKey(w);return;}
  if(st.ing==="locked"&&typeof st.body==="string"){askSecret(w,text,st.n?{lockUser:(st.lock&&st.lock.user)||""}:{},onHere);return;}
  show(w,gather(st),opener,onHere);}
function chooseFile(){var inp=mk("input");inp.type="file";inp.accept=".zip,.json,application/zip,application/json";inp.style.display="none";D.body.appendChild(inp);
  inp.onchange=function(){var f=inp.files&&inp.files[0];inp.remove();if(f)readFile(f);};inp.click();}
function readFile(f){var N=sibName(),w=dlg("Bring in "+N+"'s work");if(!w)return;w.sum.textContent="Reading "+(f.name||"the file")+"…";
  var name=String(f.name||"");
  if(/\.zip$/i.test(name)||f.type==="application/zip"){var Z=W.IngImport&&W.IngImport.Zip;if(!Z){w.sum.textContent="This page cannot open a zip.";closeKey(w);return;}
    var z=new Z(f);z.open().then(function(es){function find(re){return es.filter(function(e){return re.test(e.name);})[0]||null;}
        var whole=find(/(^|\/)([a-z]+-desk-backup|desk)\.json$/i);
        if(whole)return z.text(whole).then(function(t){readText(w,t,null,false);});
        var parts={chats:find(/(^|\/)conversations\.json$/i),notes:find(/(^|\/)notes\.json$/i),settings:find(/(^|\/)settings\.json$/i),sources:find(/(^|\/)sources\/my-sources\.json$/i)};
        if(!parts.chats&&!parts.notes&&!parts.settings&&!parts.sources){w.sum.textContent="That zip is not an export of "+N+"'s data: Export your data (in "+N+"'s Settings, Your data) makes one.";closeKey(w);return;}
        var st={},q=Promise.resolve();
        function read(e,fn){if(!e)return;q=q.then(function(){return z.text(e).then(function(t){try{fn(JSON.parse(t));}catch(x){}});});}
        read(parts.settings,function(o){if(o&&typeof o==="object")Object.keys(o).forEach(function(k){st[k]=o[k];});});
        read(parts.chats,function(o){if(Array.isArray(o))st.chats=o;});
        read(parts.notes,function(o){if(o&&typeof o==="object"){st.notes=o.notes||[];st.parked=o.parked||[];st.reminders=o.reminders||[];}});
        read(parts.sources,function(o){if(Array.isArray(o))st.fontes={items:o};});
        return q.then(function(){show(w,gather(st),null,false);});})
      .catch(function(e){w.sum.textContent="It could not be read: "+(e&&e.message||e);closeKey(w);});return;}
  var rd=new FileReader();rd.onload=function(){var t=String(rd.result||""),o=null;try{o=JSON.parse(t);}catch(e){}
      if(Array.isArray(o)){show(w,gather({chats:o}),null,false);return;}readText(w,t,null,false);};
  rd.onerror=function(){w.sum.textContent="The file could not be read.";closeKey(w);};rd.readAsText(f);}

/* what a desk holds that is her work */
function gather(st){var o={chats:[],projects:[],notes:[],parked:[],reminders:[],skills:[],sources:[],left:0};if(!st||typeof st!=="object")return o;
  (Array.isArray(st.chats)?st.chats:[]).forEach(function(c){if(!c||typeof c!=="object"||c.__tour||!Array.isArray(c.messages))return;
    if(c.imported&&!c.imported.adopted&&!c.messages.length){o.left++;return;}   /* brought there from another assistant and never opened: its words stay in that app's own store */
    o.chats.push(c);});
  o.projects=(Array.isArray(st.projects)?st.projects:[]).filter(function(p){return p&&p.id&&p.name;});
  o.notes=(Array.isArray(st.notes)?st.notes:[]).filter(function(n){return n&&typeof n.text==="string"&&n.text.trim();});
  o.parked=(Array.isArray(st.parked)?st.parked:[]).filter(function(p){return p&&!p.__tour&&String(p.t||p.text||"").trim();});
  o.reminders=(Array.isArray(st.reminders)?st.reminders:[]).filter(function(r){return r&&String(r.text||"").trim();});
  o.skills=(Array.isArray(st.skills)?st.skills:[]).filter(function(s){return s&&s.name&&s.instructions;});
  o.sources=(st.fontes&&Array.isArray(st.fontes.items)?st.fontes.items:[]).filter(function(x){return x&&typeof x==="object";});
  return o;}
var KINDS=[["chats","Conversations","conversation","conversations"],["projects","Projects and folders","project or folder","projects and folders"],["notes","Notes (Schedae)","note","notes"],
  ["parked","Parked thoughts","parked thought","parked thoughts"],["reminders","Reminders","reminder","reminders"],["skills","Ways of working","way of working","ways of working"],["sources","Sources","source","sources"]];
function show(w,o,opener,onHere){var N=sibName(),n=0;KINDS.forEach(function(k){n+=o[k[0]].length;});
  if(!n){w.sum.textContent=N+"'s work holds nothing to bring in yet"+(o.left?" ("+plural(o.left,"conversation")+" it carried over from other assistants were never opened there; open them in "+N+" once, then bring them in)":"")+".";closeKey(w);return;}
  var msgs=0;o.chats.forEach(function(c){msgs+=(c.messages||[]).length;});
  w.sum.textContent="Found in "+N+": "+KINDS.filter(function(k){return o[k[0]].length;}).map(function(k){return plural(o[k[0]].length,k[2],k[3]);}).join(", ")+(msgs?" ("+msgs.toLocaleString()+" messages)":"")+". Tick what comes in: it goes beside your own work, and nothing of yours is replaced.";
  var ks=mk("div","sib-kinds"),cb={};
  KINDS.forEach(function(k){var L=o[k[0]].length;if(!L)return;var lab=mk("label"),c=mk("input");c.type="checkbox";c.checked=true;c.setAttribute("data-k",k[0]);lab.appendChild(c);lab.appendChild(D.createTextNode(" "+k[1]+" "));lab.appendChild(mk("small",null,"("+L+")"));ks.appendChild(lab);cb[k[0]]=c;});
  w.appendChild(ks);
  if(o.left)w.appendChild(mk("div","small muted",plural(o.left,"conversation")+" that "+N+" carried over from other assistants and never opened stay there: open them in "+N+" once, then bring them in."));
  var picks=[];
  if(o.chats.length){var list=mk("div","imp-convs");o.chats.slice().sort(function(a,b){return stamp(b)-stamp(a);}).slice(0,1500).forEach(function(c){var r=mk("label","imp-c"),x=mk("input");x.type="checkbox";x.checked=true;x.setAttribute("aria-label",c.title||"A conversation");r.appendChild(x);
      var t=mk("span");t.appendChild(mk("b",null,c.title||"A conversation"));t.appendChild(mk("br"));t.appendChild(mk("small",null,plural((c.messages||[]).length,"message")+(stamp(c)?" · "+day(stamp(c)):"")));r.appendChild(t);list.appendChild(r);picks.push([x,c]);});
    w.appendChild(list);if(cb.chats)cb.chats.addEventListener("change",function(){list.style.opacity=cb.chats.checked?"":".45";});}
  var acts=mk("div","imp-acts"),no=btn("btn ghost","Cancel",function(){try{W.closeModal();}catch(e){}}),some=btn("btn","Bring the ones ticked",function(){go(true);}),all=btn("btn primary","Bring all",function(){go(false);});
  acts.append(no,some,all);w.appendChild(acts);
  function go(ticked){[no,some,all].forEach(function(b){b.disabled=true;});w.sum.textContent="Bringing it in…";
    var pick={};KINDS.forEach(function(k){pick[k[0]]=!ticked||!cb[k[0]]||cb[k[0]].checked;});
    if(ticked&&picks.length)pick.only=picks.filter(function(p){return p[0].checked;}).map(function(p){return p[1];});
    bring(o,pick,opener,onHere).then(function(made){try{W.closeModal();}catch(e){}toast(sayMade(made));},function(e){w.sum.textContent="It could not all be brought in: "+(e&&e.message||e);[no,some,all].forEach(function(b){b.disabled=false;});});}}
function stamp(c){var t=0;try{(c.messages||[]).forEach(function(m){var x=+(m.t||m.ts||m.at||m.time||0);if(x>t)t=x;});}catch(e){}return t||+(c.updated||c.made||c.created||0)||0;}
function sayMade(m){var N=sibName(),parts=[];KINDS.forEach(function(k){if(m[k[0]])parts.push(plural(m[k[0]],k[2],k[3]));});
  return parts.length?"From "+N+": "+parts.join(", ")+(m.texts?" (and "+plural(m.texts,"attached text")+")":"")+" are in your work now"+(m.again?"; "+m.again+" already here were left as they are":"")+".":"Nothing new came in from "+N+(m.again?": the "+m.again+" chosen were already here":"")+".";}

/* ---------- beside her own work: new names for everything brought, nothing of hers replaced, nothing brought twice ---------- */
function bring(o,pick,opener,onHere){var st=W.state,who=sibIs(),at=Date.now(),made={chats:0,projects:0,notes:0,parked:0,reminders:0,skills:0,sources:0,again:0,texts:0};
  try{
  st.chats=st.chats||[];st.projects=st.projects||[];
  function broughtIds(list){var s={};(list||[]).forEach(function(x){if(x&&x.brought&&same(x.brought.app,who)&&x.brought.id)s[x.brought.id]=1;});return s;}
  function ids(list){var s={};(list||[]).forEach(function(x){if(x&&x.id)s[x.id]=1;});return s;}
  function nid(p){return p+Date.now().toString(36)+Math.random().toString(36).slice(2,7);}
  /* projects first: conversations name them */
  var pmap={},byName={},pb=broughtIds(st.projects);st.projects.forEach(function(p){if(p&&p.name)byName[String(p.name).trim().toLowerCase()]=p;});
  st.projects.forEach(function(p){if(p&&p.brought&&same(p.brought.app,who))pmap[p.brought.id]=p.id;});
  o.projects.forEach(function(p){if(pmap[p.id])return;var nm=String(p.name).trim().toLowerCase();
    if(byName[nm]){pmap[p.id]=byName[nm].id;return;}             /* a folder of the same name is the same folder */
    if(!pick.projects)return;
    var q=clone(p);q.id=nid("p");q.brought={app:who,id:p.id,at:at};st.projects.push(q);byName[nm]=q;pmap[p.id]=q.id;made.projects++;});
  var newChats=[];
  if(pick.chats){var cb=broughtIds(st.chats),here0=ids(st.chats),only=null;if(pick.only){only={};pick.only.forEach(function(c){only[c.id]=1;});}
    o.chats.forEach(function(c){if(only&&!only[c.id])return;if(cb[c.id]||here0[c.id]){made.again++;return;}
      var q=clone(c);q.id=nid("c");q.brought={app:who,id:c.id,at:at};delete q.__tour;
      if(q.projectId){if(pmap[q.projectId])q.projectId=pmap[q.projectId];else delete q.projectId;}
      newChats.push(q);made.chats++;});
    for(var i=newChats.length-1;i>=0;i--)st.chats.unshift(newChats[i]);}
  if(pick.notes){st.notes=st.notes||[];var nb=broughtIds(st.notes),nh=ids(st.notes);
    o.notes.forEach(function(n){if((n.id&&(nb[n.id]||nh[n.id])))return void made.again++;var q=clone(n);q.id="sn-"+Date.now()+"-"+Math.floor(Math.random()*1e6);q.brought={app:who,id:n.id||"",at:at};q.pinned=false;st.notes.push(q);made.notes++;});}
  if(pick.parked){st.parked=st.parked||[];var kb=broughtIds(st.parked),kh=ids(st.parked);
    o.parked.forEach(function(p){if(p.id&&(kb[p.id]||kh[p.id]))return void made.again++;var q=clone(p);q.id=nid("park-");q.brought={app:who,id:p.id||"",at:at};st.parked.push(q);made.parked++;});}
  if(pick.reminders){st.reminders=st.reminders||[];var rt={};st.reminders.forEach(function(r){rt[String(r&&r.text||"").trim()]=1;});
    o.reminders.forEach(function(r){var t=String(r.text).trim();if(rt[t])return void made.again++;var q=clone(r);q.brought={app:who,at:at};st.reminders.push(q);rt[t]=1;made.reminders++;});}
  if(pick.skills){st.skills=st.skills||[];var sk={};st.skills.forEach(function(s){if(s)sk[String(s.name).trim().toLowerCase()+"\u0000"+String(s.instructions||"").trim()]=1;});
    o.skills.forEach(function(s){var k=String(s.name).trim().toLowerCase()+"\u0000"+String(s.instructions||"").trim();if(sk[k])return void made.again++;var q=clone(s);q.id=nid("sk");q.brought={app:who,id:s.id||"",at:at};st.skills.push(q);sk[k]=1;made.skills++;});}
  if(pick.sources){st.fontes=st.fontes||{};st.fontes.items=st.fontes.items||[];var fk={};
    function fkey(x){var d=String(x.doi||x.DOI||"").trim().toLowerCase();return d?"doi:"+d:"t:"+String(x.title||"").trim().toLowerCase()+"|"+String(x.year||(x.issued&&x.issued["date-parts"]&&x.issued["date-parts"][0]&&x.issued["date-parts"][0][0])||"");}
    st.fontes.items.forEach(function(x){if(x)fk[fkey(x)]=1;});
    o.sources.forEach(function(x){var k=fkey(x);if(fk[k])return void made.again++;var q=clone(x);if(q.id)q.id=nid("f");q.brought={app:who,at:at};st.fontes.items.push(q);fk[k]=1;made.sources++;});}
  }catch(e){return Promise.reject(e);}
  save();repaint();
  /* the long texts the conversations name (attachments, pages): from the other app's own folder, on this computer */
  return texts(newChats,opener,onHere).then(function(n){made.texts=n;if(n)save();return made;},function(){return made;});}
function texts(chats,opener,onHere){var a=shell(),B=W.IngBig;if(!onHere||!chats.length||!a||typeof a.sib_big_get!=="function"||!B||typeof B.put!=="function")return Promise.resolve(0);
  var want={},raw="";try{raw=JSON.stringify(chats);}catch(e){}var re=/"(big_[a-z0-9]{7,40})"/g,m;while((m=re.exec(raw)))want[m[1]]=1;
  var n=0,q=Promise.resolve();
  Object.keys(want).forEach(function(id){q=q.then(function(){if(B.get(id)!=null)return;
      return Promise.resolve(a.sib_big_get(id)).then(function(r){if(!r||!r.ok||typeof r.text!=="string")return;
        var t=r.text;return Promise.resolve(/^ING1g?\./.test(t)?(opener?opener(t,"big:"+id):null):t).then(function(clear){if(clear==null)return;return Promise.resolve(B.put(id,clear)).then(function(){n++;});});}).catch(function(){});});});
  return q.then(function(){return n;});}
function repaint(){["ccPaintSide","renderChat","renderStickyPins","updateNotesCount","bellRefresh","fxRenderPark","paintChatTop"].forEach(function(f){try{if(typeof W[f]==="function")W[f]();}catch(e){}});
  addRow();try{var c=$("ingImportCard");if(c&&c.__paint)c.__paint();}catch(e){}}

/* the list of conversations: one brought from the other app says so, as one carried over from another assistant does (r160) */
(function(){if(typeof W.ccRow!=="function"||W.ccRow.__r449)return;var o=W.ccRow;
  var n=function(c){var r=o.apply(this,arguments);try{if(c&&c.brought&&!c.imported&&r&&r.querySelector&&!r.querySelector(".cc-imp")){var s=mk("span","cc-imp",sibName());s.title="Brought in from "+sibName();r.appendChild(s);}}catch(e){}return r;};
  n.__r449=1;W.ccRow=n;try{ccRow=n;}catch(e){}})();

/* the Settings card is made when the page is ready (r160), and again when Settings opens */
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(addRow,0);});else setTimeout(addRow,0);
W.addEventListener("pywebviewready",function(){setTimeout(addRow,50);});
if(typeof W.go==="function"&&!W.go.__r449){var oGo=W.go,nGo=function(pg){var r=oGo.apply(this,arguments);if(pg==="settings")setTimeout(addRow,30);return r;};
  try{Object.keys(oGo).forEach(function(k){if(!(k in nGo))nGo[k]=oGo[k];});}catch(e){}nGo.__r449=1;W.go=nGo;try{go=nGo;}catch(e){}}
D.addEventListener("click",function(e){var t=e.target&&e.target.closest&&e.target.closest('.nav-btn[data-page="settings"]');if(t)setTimeout(addRow,30);},true);
W.addEventListener("load",function(){setTimeout(addRow,400);});

W.IngSib={me:me,name:sibName,plain:sibIs,isSib:isSib,compName:compName,label:label,short:short,svc:svc,open:open,reachHere:reachHere,
  way:way,importRow:importRow,readHere:readHere,chooseFile:chooseFile,readFile:readFile,_gather:gather,_bring:bring,_findHere:findHere};
})();
;try{window.__ingParts["p449"]="running";}catch(_){}
</script>
