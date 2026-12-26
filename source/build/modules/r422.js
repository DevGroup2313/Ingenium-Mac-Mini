<style id="r422-css">
/* ============ R422 · NOTHING LOST: RECENTLY DELETED, AND UNDO (Ingenium 8.17, 29 November 2026) ============
   Her words (28 November 2026): "There is no way to bring back a "Dropped" goal on the Vocatio page inside of Ingenium, please fix it
   so that I can bring back anything that I have deleted inside of the Vocatio page and also the app. I really don't want to be trapped
   inside the app without a way back or unable to revert a change or bring back a recently deleted item. Please build those
   capabilities inside of Ingenium and Phaistos."
   So every save of the desk is compared with the one before it, once the page is quiet: whatever you removed (a goal, a step, a
   conversation, a note, a person, an entry, anything with a name of its own) is kept for thirty days in Recently deleted, inside your
   profile's own desk (sealed with it when the lock is on). A notice says what went and offers Undo; Ctrl+Z (Command+Z on a Mac), outside
   a place where you are writing, brings back the last thing removed; Recently deleted (Settings, Data on this device, beside Recover an
   earlier moment) lists everything, to bring back or to delete for good; Recover an earlier moment turns back any other change. */
#r422Toast{position:fixed;left:50%;bottom:22px;transform:translate(-50%,20px);z-index:980;display:flex;align-items:center;gap:12px;max-width:min(640px,calc(100vw - 32px));
  padding:10px 12px 10px 16px;border-radius:14px;background:linear-gradient(180deg,var(--card-hi,#fff),var(--card,#fbfaf8));color:var(--ink-1,#222);
  border:1px solid var(--hairline,rgba(0,0,0,.1));box-shadow:var(--pop-hi,0 10px 30px rgba(0,0,0,.18));opacity:0;pointer-events:none;
  transition:opacity .22s ease,transform .32s cubic-bezier(.34,1.35,.64,1);font:500 13.5px/1.4 var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif)}
#r422Toast.on{opacity:1;transform:translate(-50%,0);pointer-events:auto}
#r422Toast .r422-t{flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#r422Toast .r422-t b{font-weight:700}
#r422Toast .btn{white-space:nowrap}
#r422Bin{position:fixed;inset:0;z-index:990;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(20,18,24,.32);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
#r422Bin[hidden]{display:none}
#r422Bin .r422-box{width:min(680px,100%);max-height:min(82vh,760px);display:flex;flex-direction:column;border-radius:20px;overflow:hidden;
  background:linear-gradient(180deg,var(--card-hi,#fff),var(--card,#fbfaf8));border:1px solid var(--hairline,rgba(0,0,0,.1));box-shadow:var(--pop-hi,0 20px 60px rgba(0,0,0,.25))}
#r422Bin .r422-head{padding:20px 22px 10px}
#r422Bin h2{margin:0;font:600 26px/1.15 var(--serif,Georgia,serif);color:var(--ink-1,#222)}
#r422Bin .r422-note{margin:6px 0 0;font-size:13px;line-height:1.5;color:var(--ink-2,#555)}
#r422Bin .r422-list{flex:1 1 auto;overflow:auto;padding:6px 22px 10px}
#r422Bin .r422-day{margin:14px 0 6px;font:700 10.5px/1 var(--sans,sans-serif);letter-spacing:.2em;text-transform:uppercase;color:var(--ink-3,#888)}
#r422Bin .r422-row{display:flex;align-items:center;gap:12px;padding:10px 12px;margin:0 0 8px;border-radius:12px;background:var(--card-hi,#fff);border:1px solid var(--hairline,rgba(0,0,0,.08));box-shadow:var(--pop,0 2px 6px rgba(0,0,0,.08))}
#r422Bin .r422-what{flex:1 1 auto;min-width:0}
#r422Bin .r422-what b{display:block;font:600 15px/1.3 var(--serif,Georgia,serif);color:var(--ink-1,#222);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#r422Bin .r422-what small{display:block;margin-top:2px;font-size:12px;color:var(--ink-3,#888)}
#r422Bin .r422-keys{display:flex;gap:8px;flex:0 0 auto}
#r422Bin .r422-empty{padding:26px 6px;text-align:center;color:var(--ink-3,#888);font:italic 500 16px/1.4 var(--serif,Georgia,serif)}
#r422Bin .r422-foot{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:12px 22px 18px;border-top:1px solid var(--hairline,rgba(0,0,0,.08))}
#r422Bin .r422-foot .r422-grow{flex:1 1 auto}
.r422-gone{margin:12px 0 4px}
.r422-gone summary{cursor:pointer;font-size:12.5px;color:var(--ink-3,#888);list-style:none}
.r422-gone summary::-webkit-details-marker{display:none}
.r422-gone .r422-grow{display:flex;align-items:center;gap:10px;padding:6px 0;border-top:1px solid var(--hairline,rgba(0,0,0,.06));font-size:13px;color:var(--ink-2,#555)}
.r422-gone .r422-grow span{flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
@media (max-width:640px){#r422Bin .r422-row{flex-wrap:wrap}#r422Bin .r422-keys{width:100%;justify-content:flex-end}}
@media (prefers-reduced-motion:reduce){#r422Toast{transition:none}}
</style>
<script>
(function(){"use strict";
if(window.__r422)return;window.__r422=1;
var W=window,D=document;
var KEEP_DAYS=30,MAX_N=300,MAX_BYTES=1500000,QUIET=700,MAX_WAIT=2500;
var SKIP={ui:1,cache:1,caches:1,tmp:1,temp:1,runs:1,log:1,logs:1,stats:1,seen:1,timers:1,queue:1,jobs:1,progress:1,status:1,busy:1,live:1,draft:1,drafts:1};
var KIND={goals:"Goal",steps:"Step",suggested:"Suggestion",chats:"Conversation",messages:"Message",notes:"Note",stickies:"Note",items:"Entry",people:"Profile",
  folders:"Folder",apps:"App",projects:"Project",tasks:"Task",sources:"Source",models:"Model",memories:"Memory",facts:"Memory",blends:"Blend",docs:"Document",
  documents:"Document",sheets:"Sheet",builds:"Build",contacts:"Person",socii:"Person",opps:"Application",applications:"Application",entries:"Entry",skills:"Skill",
  readings:"Reading",books:"Book",cards:"Card",lists:"List",rules:"Rule",prompts:"Prompt",templates:"Template",issues:"Issue",milestones:"Milestone",comments:"Comment"};
var TITLE=["title","name","text","label","role","q","question","subject","heading","note","body","org","msg","content","summary","file","path"];
var prev=null,prevRef=null,timer=0,first=0,lastAct=0,busy=false,toastT=0;

function st(){return W.state&&typeof W.state==="object"?W.state:null;}
function bin(){var s=st();if(!s)return [];if(!Array.isArray(s.__bin))s.__bin=[];return s.__bin;}
function isObj(x){return !!x&&typeof x==="object"&&!Array.isArray(x);}
function hasId(x){return isObj(x)&&(typeof x.id==="string"||typeof x.id==="number");}
function clone(x){return JSON.parse(JSON.stringify(x));}
function short(t,n){t=String(t||"").replace(/\s+/g," ").trim();return t.length>n?t.slice(0,n-1)+"…":t;}
function titleOf(x){if(!isObj(x))return "";for(var i=0;i<TITLE.length;i++){var v=x[TITLE[i]];if(typeof v==="string"&&v.trim())return short(v,80);}
  if(Array.isArray(x.messages)){for(var j=0;j<x.messages.length;j++){var m=x.messages[j];if(m&&typeof m.text==="string"&&m.text.trim())return short(m.text,80);}}return "";}
function kindOf(key){if(KIND[key])return KIND[key];var k=String(key||"item").replace(/[_-]+/g," ");k=k.replace(/ies$/,"y").replace(/s$/,"");return k.charAt(0).toUpperCase()+k.slice(1);}
function meaningful(x){if(!isObj(x))return false;if(titleOf(x))return true;try{return JSON.stringify(x).length>60;}catch(e){return false;}}
function where(){var a=D.querySelector(".nav-btn.active");return a?short(a.textContent,30):"";}
function curPage(){var a=D.querySelector(".nav-btn.active");return a?a.getAttribute("data-page"):null;}

/* the removed items between two saves: each with the path to the list or place that held it, its place there, and what stood before it */
function walk(a,b,path,out,depth){
  if(depth>14||a===b)return;
  if(Array.isArray(a)&&Array.isArray(b)){
    if(!a.length||!a.every(hasId))return;
    var ids={},added=0,i;for(i=0;i<b.length;i++)if(hasId(b[i]))ids[String(b[i].id)]=b[i];
    var had={};for(i=0;i<a.length;i++)had[String(a[i].id)]=1;for(i=0;i<b.length;i++)if(hasId(b[i])&&!had[String(b[i].id)])added++;
    var gone=[];for(i=0;i<a.length;i++){var x=a[i],k=String(x.id);if(!(k in ids))gone.push({item:x,idx:i,after:i>0?a[i-1].id:null});else walk(x,ids[k],path.concat([{id:x.id}]),out,depth+1);}
    if(gone.length&&!(gone.length>=3&&added>=3))gone.forEach(function(g){out.push({path:path,idx:g.idx,after:g.after,item:g.item});});  /* a list remade whole is not a removal */
    return;}
  if(isObj(a)&&isObj(b)){for(var key in a){if(!Object.prototype.hasOwnProperty.call(a,key)||key.charAt(0)==="_"||SKIP[key])continue;var va=a[key];
      if(!Object.prototype.hasOwnProperty.call(b,key)){if(isObj(va)&&meaningful(va)&&depth>0)out.push({path:path,key:key,val:va});continue;}
      var vb=b[key];if(va&&typeof va==="object"&&vb&&typeof vb==="object")walk(va,vb,path.concat([{k:key}]),out,depth+1);}}}
function lastKey(path){for(var i=path.length-1;i>=0;i--)if(path[i].k!==undefined)return path[i].k;return "";}

function prune(B){var now=Date.now();for(var i=B.length-1;i>=0;i--)if(now-(B[i].at||0)>KEEP_DAYS*864e5)B.splice(i,1);
  while(B.length>MAX_N)B.shift();var size=0;for(var j=B.length-1;j>=0;j--){try{size+=JSON.stringify(B[j]).length;}catch(e){}if(size>MAX_BYTES){B.splice(0,j+1);break;}}}
function save(){busy=true;try{if(typeof W.saveState==="function")W.saveState();}catch(e){}busy=false;}

/* 8.90 (speed, 26 December 2026): the desk remembered part by part, as text. Until 8.89 each comparison turned the whole desk into text,
   read it back whole and walked every part of it, then, when something had gone, turned it into text and read it back once more: with a
   large history (eight megabytes, measured in Chromium) a few tenths of a second each time, a second or so after every save, and often
   while the owner was typing or opening a page. The owner's words (25 December 2026): "the apps are still lagging ... it feels really slow
   and glitchy". Now each part of the desk is kept as its text (a list of things with names, such as the conversations, one text for
   each of them), the next save is turned into text once, and only the parts whose text changed are read back and compared, exactly as
   before; a part whose text is the same holds nothing removed. What is found removed, and when, is unchanged. */
function snap(s){var o={order:[],keys:{}};
  for(var key in s){if(!Object.prototype.hasOwnProperty.call(s,key)||key.charAt(0)==="_"||SKIP[key])continue;
    var v=s[key];if(v===undefined||typeof v==="function")continue;
    if(!v||typeof v!=="object"){o.order.push(key);o.keys[key]={t:"p"};continue;}
    var e;
    if(Array.isArray(v)&&v.length&&v.every(hasId)){var ids=[],strs=[];for(var i=0;i<v.length;i++){ids.push(v[i].id);strs.push(JSON.stringify(v[i]));}e={t:"a",ids:ids,strs:strs};}
    else{var tx=JSON.stringify(v);if(tx===undefined)continue;e={t:"o",str:tx};}
    o.order.push(key);o.keys[key]=e;}
  return o;}
function whole(e){return JSON.parse(e.t==="a"?"["+e.strs.join(",")+"]":e.str);}
function list(pe,ne,path,out){   /* walk()'s own reading of a list of things with names, from their texts */
  var ids={},had={},added=0,gone=[],i;for(i=0;i<ne.ids.length;i++)ids[String(ne.ids[i])]=i;
  for(i=0;i<pe.ids.length;i++)had[String(pe.ids[i])]=1;for(i=0;i<ne.ids.length;i++)if(!had[String(ne.ids[i])])added++;
  for(i=0;i<pe.ids.length;i++){var k=String(pe.ids[i]);
    if(!(k in ids))gone.push({item:JSON.parse(pe.strs[i]),idx:i,after:i>0?pe.ids[i-1]:null});
    else if(pe.strs[i]!==ne.strs[ids[k]])walk(JSON.parse(pe.strs[i]),JSON.parse(ne.strs[ids[k]]),path.concat([{id:pe.ids[i]}]),out,2);}
  if(gone.length&&!(gone.length>=3&&added>=3))gone.forEach(function(g){out.push({path:path,idx:g.idx,after:g.after,item:g.item});});}
function cmp(P,N,out){for(var x=0;x<P.order.length;x++){var key=P.order[x],pe=P.keys[key],ne=N.keys[key];
    if(!ne||pe.t==="p"||ne.t==="p")continue;
    if(pe.t==="a"&&ne.t==="a"){list(pe,ne,[{k:key}],out);continue;}
    if(pe.t==="o"&&ne.t==="o"&&pe.str===ne.str)continue;
    walk(whole(pe),whole(ne),[{k:key}],out,1);}}
function diff(){timer=0;first=0;var s=st();if(!s||W.__ingLocked||W.__ingResetting)return;
  var next;try{next=snap(s);}catch(e){return;}
  if(!prev||prevRef!==s){prev=next;prevRef=s;return;}
  var out=[];try{cmp(prev,next,out);}catch(e){out=[];}
  prev=next;
  if(!out.length)return;
  if(out.length>40||Date.now()-lastAct>6000)return;   /* a desk changed for another profile, or the app tidying itself: not a removal of yours */
  var B=bin(),pg=where(),now=Date.now(),made=[];
  out.forEach(function(o){var e={id:"b"+now.toString(36)+Math.random().toString(36).slice(2,7),at:now,where:pg,path:o.path};
    if(o.key!==undefined){e.key=o.key;e.val=clone(o.val);e.kind=kindOf(lastKey(o.path)||o.key);e.title=titleOf(o.val)||o.key;}
    else{e.idx=o.idx;e.after=o.after;e.item=clone(o.item);e.kind=kindOf(lastKey(o.path));e.title=titleOf(o.item)||e.kind;}
    B.push(e);made.push(e);});
  prune(B);save();
  try{prev=snap(s);}catch(e){}
  toast(made);}
function soon(){if(busy)return;var now=Date.now();if(!first)first=now;clearTimeout(timer);timer=setTimeout(diff,now-first>MAX_WAIT?0:QUIET);}

/* where a removed item lived, found again by its path (by id where the list has ids) */
function resolve(path){var o=st();for(var i=0;i<path.length&&o!=null;i++){var p=path[i];
    if(p.k!==undefined)o=o[p.k];else if(Array.isArray(o)){var f=null;for(var j=0;j<o.length;j++)if(o[j]&&o[j].id===p.id){f=o[j];break;}o=f;}else o=null;}
  return o==null?null:o;}
function restore(id,quiet){var B=bin(),i,e=null;for(i=0;i<B.length;i++)if(B[i].id===id){e=B[i];break;}if(!e)return false;
  var c=resolve(e.path||[]);
  if(e.key!==undefined){if(!isObj(c)){say("Its place is gone: bring back what held it first.");return false;}
    if(Object.prototype.hasOwnProperty.call(c,e.key)&&c[e.key]!=null){say("Something new stands in its place, so it was not brought back.");return false;}c[e.key]=clone(e.val);}
  else{if(!Array.isArray(c)){say("Its place is gone: bring back what held it first.");return false;}
    var dup=false;for(var j=0;j<c.length;j++)if(c[j]&&c[j].id===e.item.id){dup=true;break;}
    if(!dup){var at=Math.min(e.idx||0,c.length);if(e.after!=null){for(var k=0;k<c.length;k++)if(c[k]&&c[k].id===e.after){at=k+1;break;}}c.splice(at,0,clone(e.item));}}
  B.splice(i,1);save();try{prev=snap(st());prevRef=st();}catch(_){}
  refresh();if(!quiet)say("Brought back: "+(e.title||e.kind)+".");paintBin();return true;}
function forget(id){var B=bin();for(var i=0;i<B.length;i++)if(B[i].id===id){B.splice(i,1);save();break;}paintBin();}
function refresh(){var p=curPage();try{if(p&&typeof W.go==="function")W.go(p);}catch(e){}try{W.dispatchEvent(new CustomEvent("ing:restored"));}catch(e){}}

/* the notice: what went, and Undo */
var TOAST=null;
function toastEl(){if(TOAST&&TOAST.isConnected)return TOAST;TOAST=D.createElement("div");TOAST.id="r422Toast";TOAST.setAttribute("role","status");TOAST.setAttribute("aria-live","polite");
  TOAST.innerHTML='<span class="r422-t"></span><button type="button" class="btn small primary r422-undo">Undo</button><button type="button" class="btn small r422-all">Recently deleted</button>';
  TOAST.addEventListener("pointerenter",function(){clearTimeout(toastT);});TOAST.addEventListener("pointerleave",function(){hideSoon(4000);});
  TOAST.querySelector(".r422-all").addEventListener("click",function(){hide();openBin();});D.body.appendChild(TOAST);return TOAST;}
function hide(){if(TOAST)TOAST.classList.remove("on");}
function hideSoon(ms){clearTimeout(toastT);toastT=setTimeout(hide,ms);}
function toast(made){var t=toastEl(),m=made.length===1?made[0]:null;
  t.querySelector(".r422-t").innerHTML=m?'<b></b> was removed.':'<b></b> were removed.';t.querySelector(".r422-t b").textContent=m?(m.kind+": "+m.title):(made.length+" items");
  var u=t.querySelector(".r422-undo");u.textContent="Undo";u.onclick=function(){var ok=true;made.slice().reverse().forEach(function(e){ok=restore(e.id,true)&&ok;});hide();if(ok)say(m?"Brought back: "+m.title+".":"Brought back.");};
  t.classList.add("on");hideSoon(10000);}
function say(text){var t=toastEl();t.querySelector(".r422-t").textContent=text;var u=t.querySelector(".r422-undo");u.textContent="OK";u.onclick=hide;t.classList.add("on");hideSoon(5000);}

/* Recently deleted */
var BIN=null;
function openBin(){if(!BIN||!BIN.isConnected){BIN=D.createElement("div");BIN.id="r422Bin";BIN.setAttribute("role","dialog");BIN.setAttribute("aria-modal","true");BIN.setAttribute("aria-label","Recently deleted");
    BIN.innerHTML='<div class="r422-box"><div class="r422-head"><h2>Recently deleted</h2><p class="r422-note">What you removed in the last thirty days, kept on this device inside your profile. Bring back anything; delete it for good when you are sure. To turn back any other change, go back to an earlier moment.</p></div>'
      +'<div class="r422-list"></div><div class="r422-foot"><button type="button" class="btn small r422-moment">Go back to an earlier moment</button><span class="r422-grow"></span>'
      +'<button type="button" class="btn small r422-clear">Empty it</button><button type="button" class="btn small primary r422-close">Close</button></div></div>';
    BIN.addEventListener("click",function(ev){if(ev.target===BIN)closeBin();});
    BIN.querySelector(".r422-close").addEventListener("click",closeBin);
    BIN.querySelector(".r422-moment").addEventListener("click",function(){closeBin();var b=D.getElementById("recoverSnap");if(b)b.click();});
    BIN.querySelector(".r422-clear").addEventListener("click",function(){var go=function(){var s=st();if(s){s.__bin=[];save();}paintBin();};
      if(typeof W.ingConfirm==="function")W.ingConfirm("Empty Recently deleted?\nWhat is in it is deleted for good.",go);else if(W.confirm("Empty Recently deleted? What is in it is deleted for good."))go();});
    D.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&BIN&&!BIN.hidden)closeBin();});D.body.appendChild(BIN);}
  BIN.hidden=false;paintBin();try{BIN.querySelector(".r422-close").focus();}catch(e){}}
function closeBin(){if(BIN)BIN.hidden=true;}
function dayOf(t){var d=new Date(t),n=new Date();var a=new Date(n.getFullYear(),n.getMonth(),n.getDate()).getTime();if(t>=a)return "Today";if(t>=a-864e5)return "Yesterday";
  return d.toLocaleDateString(undefined,{weekday:"long",day:"numeric",month:"long"});}
function paintBin(){if(!BIN||BIN.hidden)return;var L=BIN.querySelector(".r422-list"),B=bin().slice().reverse();L.innerHTML="";
  if(!B.length){L.innerHTML='<p class="r422-empty">Nothing here. What you remove stays here for thirty days.</p>';return;}
  var day="";B.forEach(function(e){var d=dayOf(e.at);if(d!==day){day=d;var h=D.createElement("div");h.className="r422-day";h.textContent=d;L.appendChild(h);}
    var r=D.createElement("div");r.className="r422-row";var w=D.createElement("div");w.className="r422-what";var b=D.createElement("b");b.textContent=e.title||e.kind;var sm=D.createElement("small");
    sm.textContent=[e.kind,e.where?"in "+e.where:"",new Date(e.at).toLocaleTimeString(undefined,{hour:"2-digit",minute:"2-digit"})].filter(Boolean).join(" · ");w.appendChild(b);w.appendChild(sm);
    var k=D.createElement("div");k.className="r422-keys";var back=D.createElement("button");back.type="button";back.className="btn small primary";back.textContent="Bring it back";back.onclick=function(){restore(e.id);};
    var del=D.createElement("button");del.type="button";del.className="btn small";del.textContent="Delete for good";del.onclick=function(){forget(e.id);};k.appendChild(back);k.appendChild(del);
    r.appendChild(w);r.appendChild(k);L.appendChild(r);});}

/* Settings, Data on this device: Recently deleted beside Recover an earlier moment */
function entry(){var r=D.getElementById("recoverSnap");if(!r||D.getElementById("r422Open"))return;var b=D.createElement("button");b.type="button";b.id="r422Open";b.className=r.className||"btn small ghost";
  b.textContent="Recently deleted";b.title="Bring back what you removed in the last thirty days";b.addEventListener("click",openBin);r.parentNode.insertBefore(b,r);}

/* Ctrl+Z (Command+Z on a Mac), outside a place where you are writing: the last thing removed comes back */
D.addEventListener("keydown",function(ev){if(!(ev.ctrlKey||ev.metaKey)||ev.shiftKey||ev.altKey||String(ev.key).toLowerCase()!=="z")return;
  var t=ev.target,tg=t&&t.tagName;if(tg==="INPUT"||tg==="TEXTAREA"||tg==="SELECT"||(t&&(t.isContentEditable||(t.closest&&t.closest(".cm-editor,[contenteditable]")))))return;
  var B=bin();if(!B.length)return;ev.preventDefault();restore(B[B.length-1].id);},true);
["pointerdown","keydown"].forEach(function(n){D.addEventListener(n,function(){lastAct=Date.now();},true);});

/* the desk's own save, watched */
function hook(){if(typeof W.saveState!=="function"||W.saveState.__r422)return false;var o=W.saveState;var f=function(){var r=o.apply(this,arguments);try{soon();}catch(e){}return r;};f.__r422=1;W.saveState=f;return true;}
var tries=0,iv=setInterval(function(){tries++;var ok=hook();entry();if(W.__ingReady&&!prev){var s=st();if(s){try{prev=snap(s);prevRef=s;}catch(e){}}}if((ok||W.saveState&&W.saveState.__r422)&&prev&&D.getElementById("r422Open"))clearInterval(iv);if(tries>400)clearInterval(iv);},250);
try{new MutationObserver(function(){entry();}).observe(D.body,{childList:true,subtree:true});}catch(e){}

W.IngBin={list:function(f){var B=bin().slice();return typeof f==="function"?B.filter(f):B;},restore:function(id){return restore(id);},forget:forget,open:openBin,
  diffNow:function(){clearTimeout(timer);diff();},_walk:function(a,b){var o=[];walk(a,b,[],o,0);return o;}};
try{(window.__ingParts=window.__ingParts||{})["p422"]="running";}catch(_){}
})();
</script>
