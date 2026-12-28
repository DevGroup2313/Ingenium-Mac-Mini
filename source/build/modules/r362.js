<script>try{(window.__ingParts=window.__ingParts||{})["p362"]="started";}catch(_){}
/* ============ R362 · EVERY APP INGENIUM CARRIES FOR HER HAS ITS FOLDER IN INGENIA (Ingenium 7.71, 23 November 2026) ============
   Her report (23 November 2026): the newest app of hers that Ingenium carries (since 7.65) was missing from the Ingenia page, from its
   Your apps section and from the rest of the app. The cause, traced: Ingenia (r208, r263) makes a folder for an app at three moments
   only: the first time she sets Ingenia up (the apps her profile names), when she brings in her build library (r258: one folder for
   each app it holds notes for), and when she adds one by hand. Her folders were made before 7.65 (the later ones from her build
   library), so an app carried from 7.65 never had a folder, and Ingenia's drawer, its Your apps cards and its tabs had nothing to show
   for it; its conversations waited under Not sorted yet. The app library, Lector, Fabrica, Adamas, Code and Home already had it.
   Now, in the master edition and in her own profile only (never in another person's profile, never in another edition, which carry none
   of her apps): each app this copy carries inside it (its ing-builtin-<key> copy, named by LIB_NAMES) has a folder in Ingenia, made
   once if she has none for it, named as the library names it, and then the conversations that clearly name it move into it from Not
   sorted yet (r208's own sorting, which moves only a conversation that names one app clearly). Each app is made a folder once: a
   folder she lets go is not made again (state.folders.carried). Ingenium itself and the apps she keeps already have theirs. */
(function(){"use strict";
var W=window,D=document;if(W.IngCarriedFolders)return;
if(W.__ingGuest)return;
try{if(typeof ING_EDITION==="string"&&ING_EDITION!=="master")return;}catch(e){}
function norm(s){return String(s||"").trim().toLowerCase().replace(/\s+/g," ").replace(/^the /,"");}
/* the apps this copy carries for her, in her order, by the library's own names */
var ORDER=["cd","forge","ingenium","inkwell","lakay","clavis","phaistos","nexus"];  /* 8.36: Clavis, Phaistos and Nexus after Lakay */
function carried(){var N=(typeof LIB_NAMES==="object"&&LIB_NAMES)||{},keys=[];
  [].forEach.call(D.querySelectorAll('script[id^="ing-builtin-"],[id^="ing-builtin-"]'),function(el){var k=el.id.replace(/^ing-builtin-/,"");
    if(/^[a-z0-9]{2,24}$/.test(k)&&N[k]&&keys.indexOf(k)<0)keys.push(k);});
  keys.sort(function(a,b){var i=ORDER.indexOf(a),j=ORDER.indexOf(b);return (i<0?99:i)-(j<0?99:j)||a.localeCompare(b);});
  return keys.map(function(k){return {key:k,name:N[k]};});}
function ready(){return W.state&&W.IngFolders&&typeof IngFolders.folders==="function"&&typeof IngFolders.make==="function";}
function mark(){var s=W.state;if(!s.folders||typeof s.folders!=="object")s.folders={how:"",ui:{}};if(!s.folders.carried||typeof s.folders.carried!=="object")s.folders.carried={};return s.folders.carried;}
/* 8.71 (23 December 2026): a folder made under an app's earlier name takes the name the library gives the app now. Her words (23 December
   2026): "Also, Ingenia still shows the Nexus app instead of Lares, please make sure that the Lares app is updated everywhere and the Nexus
   app is scrubbed from everywhere." The cause, traced: her folder for the app was made here at 8.36 under the name it had then; 8.51 renamed
   the app everywhere Ingenium names it, but a folder's name is hers, so it stood. Now the folder is called by the app's present name: its
   conversations, files, instructions and summary stay in it; the summary, its decisions and the notes Ingenium wrote from the conversations
   say the present name; and the earlier name is kept out of sight, so that a conversation which uses it is still sorted into the folder.
   Should she have a folder of the present name already, the two become one under it, and nothing in either is lost. Her own words (the
   folder's instructions, her conversations) are never changed. Once only (state.folders.renamed). */
var EARLIER={nexus:["Nexus"]};
function swapName(v,from,to){var re=new RegExp("\\b"+from+"\\b","g");
  if(typeof v==="string")return v.replace(re,to);
  if(Array.isArray(v))return v.map(function(x){return typeof x==="string"?x.replace(re,to):x;});
  return v;}
function renamed(){var s=W.state,N=(typeof LIB_NAMES==="object"&&LIB_NAMES)||{};if(!s||!Array.isArray(s.projects))return 0;
  if(!s.folders||typeof s.folders!=="object")s.folders={how:"",ui:{}};if(!s.folders.renamed||typeof s.folders.renamed!=="object")s.folders.renamed={};
  var R=s.folders.renamed,n=0;
  Object.keys(EARLIER).forEach(function(k){var now=N[k];if(!now||R[k]===now)return;
    EARLIER[k].forEach(function(old){if(norm(old)===norm(now))return;
      var all=s.projects.filter(function(p){return p&&p.kind==="app"&&p.app;}),
          was=all.filter(function(p){return norm(p.name)===norm(old);}),
          to=all.filter(function(p){return norm(p.name)===norm(now);})[0]||null;
      was.forEach(function(p){var a=p.app;
        ["brief","decisions","open","sugg"].forEach(function(f){if(a[f]!=null)a[f]=swapName(a[f],old,now);});
        var w=(a.words||[]).filter(function(x){return norm(x)!==norm(old)&&norm(x)!==norm(now);});
        if(!to){p.name=now;a.words=[now].concat(w);}
        else{                                                   /* the two become one, under the present name */
          (s.chats||[]).forEach(function(c){if(c&&c.projectId===p.id)c.projectId=to.id;});
          to.files=(to.files||[]).concat(p.files||[]);
          var ins=String(p.instructions||"").trim();if(ins&&String(to.instructions||"").indexOf(ins)<0)to.instructions=(String(to.instructions||"").trim()?String(to.instructions).trim()+"\n\n":"")+ins;
          var ta=to.app;ta.words=[now].concat((ta.words||[]).filter(function(x){return norm(x)!==norm(now)&&norm(x)!==norm(old);}),w.filter(function(x){return (ta.words||[]).map(norm).indexOf(norm(x))<0;}));
          if(!String(ta.brief||"").trim()&&a.brief){ta.brief=a.brief;ta.briefAt=a.briefAt||0;}
          if(a.read&&typeof a.read==="object"){ta.read=ta.read&&typeof ta.read==="object"?ta.read:{};Object.keys(a.read).forEach(function(id){if(!(id in ta.read))ta.read[id]=a.read[id];});}
          ["decisions","open","sugg"].forEach(function(f){var have=(ta[f]||[]).map(function(x){return String(x).toLowerCase();});
            (a[f]||[]).forEach(function(x){if(have.indexOf(String(x).toLowerCase())<0)(ta[f]=ta[f]||[]).push(x);});});
          a=ta;
          try{var U=s.folders.ui||{};if(U.open===p.id)U.open=to.id;if(U.renaming===p.id)U.renaming=null;}catch(e){}
          var i=s.projects.indexOf(p);if(i>=0)s.projects.splice(i,1);}
        (a.alias=(a.alias||[]).filter(function(x){return norm(x)!==norm(old);})).push(old);
        n++;});});
    R[k]=now;});
  return n;}
var DONE=false;
function run(){if(DONE||!ready())return null;
  var fs=IngFolders.folders();
  /* Ingenia not set up yet: its first page offers the apps (her profile's); nothing is made behind her back */
  if(!fs.length)return null;
  DONE=true;
  var rn=0;try{rn=renamed();}catch(e){rn=0;}if(rn)fs=IngFolders.folders();  /* 8.71: a folder under an app's earlier name takes its present one */
  var have={};fs.forEach(function(p){have[norm(p.name)]=1;});
  var M=mark(),made=[];
  carried().forEach(function(a){if(M[a.key])return;M[a.key]=Date.now();if(have[norm(a.name)])return;
    var p=null;try{p=IngFolders.make(a.name);}catch(e){p=null;}if(p)made.push(a.name);});
  var moved=0;
  if(made.length){try{var r=IngFolders.sortAll&&IngFolders.sortAll();moved=(r&&r.n)||0;}catch(e){}}
  try{W.saveState();}catch(e){}
  if(rn&&!made.length){try{IngFolders.paint();}catch(e){}}
  if(made.length){try{IngFolders.paint();}catch(e){}
    try{if(typeof W.ingToast==="function")W.ingToast("Ingenia has a folder for "+made.join(" and ")+" now"+(moved?", with "+moved+" conversation"+(moved===1?"":"s")+" that name"+(moved===1?"s":"")+" it":"")+".");}catch(e){}}
  return {made:made,moved:moved,renamed:rn};}
/* once the desk is read and Ingenia is running: at start, and on the first visit to Ingenia if it was not ready before */
var tries=0;
function soon(){if(run()!==null||DONE)return;if(++tries<40)setTimeout(soon,1500);}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(soon,2500);});else setTimeout(soon,2500);
W.IngCarriedFolders={run:run,carried:carried,renamed:renamed,_reset:function(){DONE=false;tries=0;}};
})();
;try{window.__ingParts["p362"]="running";}catch(_){}
</script>
