<script>try{(window.__ingParts=window.__ingParts||{})["p480"]="started";}catch(_){}
/* ============ R480 · THE OFFLINE PROJECT AMONG HER APPS, ON EVERY PAGE, MADE FRESH (Ingenium 9.19, 29 December 2026) ============
   Her words (29 December 2026): "I also want the latest version of the Offline Project apps built into Ingenium and the Forge. I want
   both apps to hold the latest version of the Offline Project and have it be fully customisable inside of both apps with the different
   languages and the Author Studio. Please prioritise this request." And, the same day: "I want the Offline Project app added to all of
   Ingenium's pages and not jsut Fabrica, it should be updated on and added to the Ingenia page, the Memoria page, Lector, Vocatio,
   Adamas and so forth the app it self needs to be updated everywhere it is featured on both the Forge and Ingenium."
   Measured on 9.00: the Offline Project was made in Fabrica alone (modules/r246.js, 6.48), from a hall of 7 November 2026. The pages that
   show her apps read the app library's list (LIB_KEYS: the app library, Lector, Code, Adamas, Fabrica, Home) and Ingenia's folders
   (Memoria's stars are those folders, modules/r392.js), and none of them named it: Ingenia's notice listed eight folders, Lector's Your
   apps had no card for it. Her words of 6 November 2026 still hold: "Yes, the app library stop keeping saved copies of the Offline
   Project's page", so that it "can always reflect the 4 latest apps that is kept inside of Ingenium instead of an old saved version".
   So, in the master edition and her own profile only: The Offline Project is one of her apps (the library's key op), named as the
   library names it, wearing the master shield by Day and by Night (modules/r277.js), with a folder in Ingenia (and so a star in Memoria),
   made once. Its entry in the library keeps no copy: whatever reads its page (Lector, Code, the chat, the library) is given its hall,
   made fresh, at that moment, from the hall this copy carries (op_make.json, r246's makeHall: the new hall of December 2026, without its
   pictures); opening it to use makes the whole app fresh from the apps Ingenium holds now, in a window of its own, with its Author
   Studio in her copy (r246's open). Another person's profile, and every other edition, carry none of this. */
(function(){"use strict";
var W=window,D=document;if(W.IngOPLib)return;
if(W.__ingGuest)return;
try{if(typeof ING_EDITION==="string"&&ING_EDITION!=="master")return;}catch(e){}
var KEY="op",NAME="The Offline Project",REF="op:fresh";
function warn(e){try{console.warn("Ingenium, the Offline Project among her apps:",e);}catch(_){}}
function data(){try{var el=D.getElementById("op-make-data");return el?JSON.parse(el.textContent):null;}catch(e){return null;}}
var BUILD="";(function(){var d=data();BUILD=d&&d.build?String(d.build):"";})();
/* 1. its name in the library's list, after the apps already there */
function name(){try{if(typeof LIB_KEYS!=="undefined"&&LIB_KEYS.indexOf(KEY)<0)LIB_KEYS.push(KEY);if(typeof LIB_NAMES!=="undefined")LIB_NAMES[KEY]=NAME;return true;}catch(e){return false;}}
name();
/* 2. its entry: no copy, a mark that says it is made fresh */
function entry(){try{if(typeof libState!=="function"||!W.state)return false;var A=libState().apps,m=A[KEY];
    var want={ref:REF,title:NAME,name:NAME+".html",version:BUILD,fresh:true,size:0,sha256:"",color:"#8f6b2b",added:(m&&m.added)||Date.now()};  /* its gold, as Lector gave it in 6.42 */
    if(!m||m.ref!==REF||m.version!==want.version||!m.fresh||m.color!==want.color){A[KEY]=Object.assign({},m||{},want);try{if(typeof saveState==="function")saveState();}catch(e){}}
    return true;}catch(e){warn(e);return false;}}
/* 3. read: the hall made fresh, never a copy kept (r246's makeHall); the library's own reading goes through libBytes, and libText reads
   through it, so every page that reads an app's page is given the hall */
var oBytes=W.libBytes,oDel=W.libDel;
function hallBytes(){var M=W.IngOP;if(!M||typeof M.hall!=="function")return Promise.resolve(null);
  return Promise.resolve(M.hall({four:true,author:false,lean:true})).then(function(t){return t?new TextEncoder().encode(t):null;},function(e){warn(e);return null;});}
if(typeof oBytes==="function"&&!oBytes.__r480){W.libBytes=function(id){if(id===REF)return hallBytes();return oBytes.apply(this,arguments);};W.libBytes.__r480=1;}
if(typeof oDel==="function"&&!oDel.__r480){W.libDel=function(id){if(id===REF)return;return oDel.apply(this,arguments);};W.libDel.__r480=1;}
/* 3b. its logo under its own key too (a page that asks for an app's seal by its key: Lector's tiles, by Day and by Night) */
function seal(){try{var S=W.ING_SEALS;if(!S||!S.master)return false;if(!S.op)S.op=S.master;if(!S.opN&&S.masterN)S.opN=S.masterN;return true;}catch(e){return false;}}
seal();
/* 4. its folder in Ingenia, made once (as modules/r362.js makes one for each app this copy carries); a folder she lets go is not made again */
function norm(s){return String(s||"").trim().toLowerCase().replace(/\s+/g," ").replace(/^the /,"");}
var FOLDER=false;
function folder(){if(FOLDER)return true;try{if(!W.state||!W.IngFolders||typeof IngFolders.folders!=="function"||typeof IngFolders.make!=="function")return false;
    var fs=IngFolders.folders();if(!fs.length)return false;  /* Ingenia not set up yet: nothing is made behind her back */
    var s=W.state;if(!s.folders||typeof s.folders!=="object")s.folders={how:"",ui:{}};if(!s.folders.carried||typeof s.folders.carried!=="object")s.folders.carried={};
    FOLDER=true;if(s.folders.carried[KEY])return true;s.folders.carried[KEY]=Date.now();
    var have=fs.some(function(p){return norm(p.name)===norm(NAME)||(p.alias||[]).some(function(a){return norm(a)===norm(NAME);});});
    var made=null;if(!have){try{made=IngFolders.make(NAME);}catch(e){made=null;}}
    if(made){try{if(IngFolders.sortAll)IngFolders.sortAll();}catch(e){}try{IngFolders.paint();}catch(e){}
      try{if(typeof W.ingToast==="function")W.ingToast("Ingenia has a folder for The Offline Project now.");}catch(e){}}
    try{if(typeof saveState==="function")saveState();}catch(e){}return true;}catch(e){warn(e);return false;}}
/* 5. at start, once the desk is read, and again while Ingenia is still being set up */
var tries=0;
function soon(){name();seal();var a=entry(),b=folder();if(a&&b)return;if(++tries<60)setTimeout(soon,1500);}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(soon,1200);});else setTimeout(soon,1200);
W.IngOPLib={key:KEY,name:NAME,ref:REF,entry:entry,folder:folder,open:function(){var M=W.IngOP;if(M&&typeof M.open==="function"){M.open();return true;}return false;},
  hall:function(o){var M=W.IngOP;return M&&typeof M.hall==="function"?M.hall(o||{four:true}):Promise.resolve(null);}};
})();
;try{window.__ingParts["p480"]="running";}catch(_){}
</script>
