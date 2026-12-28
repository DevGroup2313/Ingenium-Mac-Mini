<style id="r458-css">
/* ============ R458 · THE PAGE, IN THE AUTHOR STUDIO (Ingenium 8.93, 27 December 2026; the master edition only) ============
   Her words (27 December 2026): "I want to be able to edit and update all of my apps in the same way as its done on the Offline Project's
   Author Studio", and "I want each app to have their own independant Author Studio that just works and behaves in the same manner".
   Ingenium's own: a part of the page in view lifts under the pointer (flat at rest, popped out under it, sinking when pressed); the chosen
   part wears a ring (Ingenium's deep violet by Day, gold by Night: never a light purple fill); the bar beside it and the look's panel are
   raised, as the studio is (r353). Each look by Day and by Night. */
:root{--ipg-gold:#8a6418;--ipg-slate:#3f5068;--ipg-soft:#4a4852}
body[data-theme="night"]{--ipg-gold:#e0bb63;--ipg-slate:#b9c6d8;--ipg-soft:#d4cee0}
.ipg-up{position:relative;z-index:3;transform:translateY(-2px);background-color:#ffffff;border-radius:12px;box-shadow:0 12px 26px rgba(36,28,51,.15),0 3px 8px rgba(36,28,51,.10);
  transition:transform .16s ease,box-shadow .16s ease,background-color .16s ease;cursor:pointer}
.ipg-ch{position:relative;z-index:3;outline:2px solid #6a3fb5;outline-offset:3px;border-radius:12px}
.ipg-ch.ipg-up{transform:translateY(-1px)}
[data-ipg-hidden]{display:none !important}
.ipg-add{margin:10px 0}
#ipgBar,#ipgLook{position:fixed;z-index:2147482000;display:flex;flex-wrap:wrap;align-items:center;padding:6px 8px;border-radius:16px;color:#241c33;
  background:linear-gradient(#ffffff,#f6f2fb);box-shadow:0 16px 36px rgba(36,28,51,.20),0 3px 8px rgba(36,28,51,.12),inset 0 1px 0 #fff}
#ipgBar[hidden]{display:none}
#ipgLook{flex-direction:column;align-items:stretch;padding:10px 12px}
.ipg-what{margin:0 6px 0 4px;font:600 12px/1.2 inherit;color:#4b4258;max-width:168px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ipg-k{margin:3px 2px;padding:6px 9px;border:0;border-radius:11px;font:600 13px/1.2 inherit;color:#241c33;cursor:pointer;background:linear-gradient(#ffffff,#f4f0f9);
  box-shadow:0 2px 0 rgba(36,28,51,.10),0 3px 8px rgba(36,28,51,.08),inset 0 1px 0 #fff;transition:transform .12s ease,box-shadow .12s ease}
.ipg-k:hover{transform:translateY(-2px);box-shadow:0 4px 0 rgba(36,28,51,.08),0 9px 18px rgba(36,28,51,.14),inset 0 1px 0 #fff}
.ipg-k:active{transform:translateY(1px);box-shadow:inset 0 2px 5px rgba(36,28,51,.18)}
.ipg-k[aria-pressed="true"]{background:linear-gradient(#ebe5f3,#f6f2fb);box-shadow:inset 0 2px 5px rgba(36,28,51,.16)}
.ipg-lrow{display:flex;align-items:center;flex-wrap:wrap;margin:3px 0}
.ipg-lname{min-width:76px;margin-right:6px;font:600 12px/1.2 inherit;color:#4b4258}
.ipg-outline{margin-top:6px}
.ipg-row{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:4px 0;padding:6px 8px;border-radius:12px;background:transparent;
  transition:transform .16s ease,box-shadow .16s ease,background-color .16s ease}
.ipg-row:hover{transform:translateY(-2px);background-color:#ffffff;box-shadow:0 10px 22px rgba(36,28,51,.12),0 2px 6px rgba(36,28,51,.08)}
.ipg-sub{margin-left:18px}
.ipg-off .ipg-name{opacity:.55}
.ipg-name{flex:1 1 220px;min-width:0;margin-right:8px;padding:0;border:0;background:none;text-align:left;font:500 13px/1.35 inherit;color:inherit;cursor:pointer}
button.ipg-name:hover{text-decoration:underline}
.ipg-keys{display:flex;align-items:center;flex-wrap:wrap}
.ipg-gone{margin:0 6px;font:italic 12px/1.2 inherit;opacity:.75}
.ipg-field{flex:1 1 200px;min-width:0;margin:3px 6px 3px 0;padding:7px 10px;border-radius:10px;border:1px solid rgba(36,28,51,.14);background:#fbf9fd;color:inherit;font:inherit}
body[data-theme="night"] .ipg-up{background-color:#2a2239;box-shadow:0 14px 30px rgba(0,0,0,.46),0 3px 9px rgba(0,0,0,.34)}
body[data-theme="night"] .ipg-ch{outline-color:#d9b45e}
body[data-theme="night"] #ipgBar,body[data-theme="night"] #ipgLook{color:#ece6f6;background:linear-gradient(#2a2239,#231c31);
  box-shadow:0 18px 40px rgba(0,0,0,.52),0 3px 9px rgba(0,0,0,.36),inset 0 1px 0 rgba(255,255,255,.07)}
body[data-theme="night"] .ipg-what,body[data-theme="night"] .ipg-lname{color:#cfc6de}
body[data-theme="night"] .ipg-k{color:#ece6f6;background:linear-gradient(#372d4a,#2c243b);box-shadow:0 2px 0 rgba(0,0,0,.4),0 3px 8px rgba(0,0,0,.3),inset 0 1px 0 rgba(255,255,255,.08)}
body[data-theme="night"] .ipg-k:hover{box-shadow:0 4px 0 rgba(0,0,0,.36),0 10px 20px rgba(0,0,0,.42),inset 0 1px 0 rgba(255,255,255,.08)}
body[data-theme="night"] .ipg-k:active,body[data-theme="night"] .ipg-k[aria-pressed="true"]{background:linear-gradient(#231c31,#2a2239);box-shadow:inset 0 2px 6px rgba(0,0,0,.5)}
body[data-theme="night"] .ipg-row:hover{background-color:#2a2239;box-shadow:0 12px 26px rgba(0,0,0,.42),0 2px 7px rgba(0,0,0,.3)}
body[data-theme="night"] .ipg-field{background:#231c31;border-color:rgba(236,230,246,.14)}
@media (prefers-reduced-motion:reduce){.ipg-up,.ipg-row,.ipg-k{transition:none}}
body[data-motion="minimal"] .ipg-up,body[data-motion="minimal"] .ipg-row,body[data-motion="minimal"] .ipg-k{transition:none}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p458"]="started";}catch(_){}
/* R458 · The page, the Author Studio's room for changing any part of Ingenium on the page itself: see the note at the top of its styles.
   window.IngPage. A part is known by the page it stands on, its place there (tag, id and index from the page) and the words it held; a
   change whose place no longer holds those words waits. Ingenium keeps its pages built, so each change, as it is laid, keeps what it needs
   to be taken off again exactly (the words, the place, the look it had): an Undo takes the page's changes off, newest first, and lays the
   kept list on again. Kept in Ingenium's own state (state.author.page), written in the studio's change log (kind "page"). Rewrite hands
   the part's words to the studio's own Words, which keeps a rewrite in the language it was made in. */
(function(){
"use strict";
var W=window,D=document;
function P(){return (W.IngAuthor&&IngAuthor._page)||null;}
function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function clone(o){return o==null?o:JSON.parse(JSON.stringify(o));}
function short(s,n){s=String(s||"").replace(/\s+/g," ").trim();return s.length>n?s.slice(0,n-1)+"…":s;}
function cap(s){s=String(s||"");return s.charAt(0).toUpperCase()+s.slice(1);}
function toast(m){try{if(typeof W.toast==="function")W.toast(m);}catch(e){}}
function uid(){return "pg"+Date.now().toString(36)+Math.random().toString(36).slice(2,6);}
function hhmm(t){var d=new Date(t||Date.now());return ("0"+d.getHours()).slice(-2)+":"+("0"+d.getMinutes()).slice(-2);}
function ops(){var p=P(),a=p&&p.A();if(!a)return [];if(!Array.isArray(a.page))a.page=[];return a.page;}
var PART='h1,h2,h3,h4,h5,h6,p,li,blockquote,figure,section,article,aside,header,footer,button,[class*="card"],[class*="tile"],.ipg-add';
var S={on:false,up:null,ch:null,bar:null,look:null,clip:null};
var REC={};   /* page key -> the records of the changes laid on it, in order */
function pages(){return [].filter.call(D.querySelectorAll('section.section[id^="page-"]'),function(e){return !e.closest("#ingAuthor")&&!(e.parentElement&&e.parentElement.closest('section.section[id^="page-"]'));});}
function view(){var all=pages();for(var i=0;i<all.length;i++)if(all[i].offsetParent!==null)return all[i];return null;}
function pageEl(r){var e=D.getElementById("page-"+r);return e&&e.matches&&e.matches("section.section")?e:null;}
function roomOf(v){return v&&v.id?v.id.replace(/^page-/,""):"";}
function hers(el){return !!(el&&el.closest&&el.closest('input,textarea,select,[contenteditable="true"],[contenteditable="plaintext-only"],.sticky,.stk,.note-card,[data-hers]'));}
function part(t){if(!t||!t.closest)return null;var v=view();if(!v||!v.contains(t)||t.closest("#ipgBar,#ipgLook,#ingAuthor"))return null;var e=t.closest(PART);return e&&e!==v&&v.contains(e)&&!hers(e)?e:null;}
function pathOf(el,v){v=v||view();var a=[];while(el&&el!==v){var p=el.parentElement;if(!p)return "";var i=0,s=el.previousElementSibling;while(s){i++;s=s.previousElementSibling;}
  a.unshift(el.tagName.toLowerCase()+(el.id?"#"+el.id:"")+":"+i);el=p;}return el===v?a.join("/"):"";}
function find(path,v){if(!v||!path)return null;var el=v,parts=path.split("/");for(var i=0;i<parts.length;i++){var m=/^([a-z0-9-]+)(#[^:]*)?:(\d+)$/.exec(parts[i]);if(!m)return null;
  var c=el.children[+m[3]];if(!c||c.tagName.toLowerCase()!==m[1]||(m[2]&&"#"+c.id!==m[2]))return null;el=c;}return el;}
function sq(s){return String(s||"").replace(/\s+/g," ").trim().slice(0,80);}
function sig(el){if(!el)return "";var w=el.closest&&el.closest(".ipg-add");if(w)return "add:"+(w.getAttribute("data-ipg-add")||"");var p=P(),s;
  try{s=p&&p.built?p.built(el):el.textContent;}catch(e){s=el.textContent;}return sq(s);}
function sigNow(el){return sq(el&&el.textContent);}
function kind(el){if(!el)return "part";var t=el.tagName.toLowerCase(),c=String(el.className||"");if(/^h[1-6]$/.test(t))return "heading";if(t==="p")return "paragraph";if(t==="li")return "line";
  if(t==="button")return "key";if(/ipg-add/.test(c))return "addition";if(/card/.test(c))return "card";if(/tile/.test(c))return "tile";if(t==="figure")return "picture";return "section";}
function name(el){var s=textOf(el);return cap(kind(el))+(s?": “"+short(s,44)+"”":"");}
function textOf(el){var s="";if(!el)return s;try{s=W.IngLang&&IngLang.native&&IngLang.native.inner?IngLang.native.inner(el):(el.innerText||el.textContent);}catch(e){s=el.innerText||el.textContent;}
  return String(s||"").replace(/\s+/g," ").trim();}
/* each language's own quotation marks, as its file writes them */
function marks(){var l=W.IngLang&&IngLang.lang?IngLang.lang():"en";return ({fr:["\u00a0: «\u00a0","\u00a0»"],ht:[": « "," »"],es:[": «","»"],it:[": «","»"],pt:[": “","”"],nl:[": ‘","’"],de:[": „","“"]})[l]||[": “","”"];}
function kindWord(el){return {heading:"Heading",paragraph:"Paragraph",line:"Line",key:"A key",addition:"Addition",card:"Card",tile:"Tile",picture:"Picture",section:"Section"}[kind(el)]||"Part";}
function nameNode(kw,txt,n){var f=D.createElement("span"),q=marks();f.appendChild(mk("span","ipg-kw",kw));if(txt){f.appendChild(D.createTextNode(q[0]));f.appendChild(mk("span","ipg-txt",short(txt,n||44)));f.appendChild(D.createTextNode(q[1]));}return f;}
/* a change's line in the change log: its parts joined by " · ", which the language layer reads part by part */
function lab(o){return [o.act,o.kw||"Part"].concat(o.text?["“"+short(o.text,44)+"”"]:[]).join(" · ");}
function about(el,act){return {act:act,kw:kindWord(el),text:short(textOf(el),60)};}
function clean(html){var tp=D.createElement("template");tp.innerHTML=String(html||"");
  [].forEach.call(tp.content.querySelectorAll("script,iframe,object,embed,link,meta,style,base,form"),function(x){x.remove();});
  [].forEach.call(tp.content.querySelectorAll("*"),function(x){[].slice.call(x.attributes).forEach(function(a){var n=a.name.toLowerCase();
    if(/^on/.test(n)||n==="id"||n==="contenteditable"||/^data-ipg/.test(n)||(/^(href|src|action|formaction|xlink:href|srcset)$/.test(n)&&/^\s*(javascript|vbscript|data:text)/i.test(a.value)))x.removeAttribute(a.name);});
    x.classList.remove("ipg-up","ipg-ch");if(!x.getAttribute("class"))x.removeAttribute("class");});
  var d=D.createElement("div");d.appendChild(tp.content.cloneNode(true));return d.innerHTML;}
/* a flow parent: a grid or a row of keys puts a new block in a cell of its own, so an addition goes after the nearest part in the page's order */
function flow(el,v){v=v||view();var a=el;while(a&&a.parentElement&&a.parentElement!==v){var cs=getComputedStyle(a.parentElement),d=cs.display;
  if(/grid/.test(d)||(/flex/.test(d)&&!/column/.test(cs.flexDirection))){a=a.parentElement;continue;}break;}return a||el;}
/* laying one change; the record keeps what taking it off needs */
function lay(o,v){var el=find(o.path,v);if(!el)return null;if(o.t!=="add"&&o.sig!=null&&sig(el)!==o.sig&&sigNow(el)!==o.sig)return null;var r={o:o,el:el};
  if(o.t==="hide"){if(el.hasAttribute("data-ipg-hidden"))r.had=1;else el.setAttribute("data-ipg-hidden","1");}
  else if(o.t==="move"){var p=el.parentElement,s=o.dir<0?el.previousElementSibling:el.nextElementSibling;if(!s)return null;r.sib=s;if(o.dir<0)p.insertBefore(el,s);else p.insertBefore(s,el);}
  else if(o.t==="add"){var w=mk("div","ipg-add");w.setAttribute("data-ipg-add",o.id||"");w.innerHTML=clean(o.html);el.parentElement.insertBefore(w,el.nextSibling);r.w=w;}
  else if(o.t==="look"){var st=o.style||{},f=parseFloat(st.size);r.prev={fs:el.style.fontSize,fw:el.style.fontWeight,ta:el.style.textAlign,co:el.style.color,sz:el.getAttribute("data-ipg-size")};
    el.style.fontSize="";el.removeAttribute("data-ipg-size");if(f>0.5&&f<2.5){var base=parseFloat(getComputedStyle(el).fontSize)||16;el.style.fontSize=(base*f).toFixed(1)+"px";el.setAttribute("data-ipg-size",String(st.size));}
    el.style.fontWeight=st.weight||"";el.style.textAlign=st.align||"";el.style.color=/^(gold|slate|soft)$/.test(st.color||"")?"var(--ipg-"+st.color+")":"";}
  return r;}
function unlay(r){try{var o=r.o,el=r.el;
  if(o.t==="hide"){if(!r.had)el.removeAttribute("data-ipg-hidden");}
  else if(o.t==="move"){var p=el.parentElement;if(!p||!r.sib)return;if(o.dir<0)p.insertBefore(r.sib,el);else p.insertBefore(el,r.sib);}
  else if(o.t==="add"){if(r.w)r.w.remove();}
  else if(o.t==="look"){var q=r.prev||{};el.style.fontSize=q.fs||"";el.style.fontWeight=q.fw||"";el.style.textAlign=q.ta||"";el.style.color=q.co||"";if(q.sz)el.setAttribute("data-ipg-size",q.sz);else el.removeAttribute("data-ipg-size");}
}catch(e){}}
/* each page's changes are laid once, in order; a page built anew (a record's part no longer in it) is laid again */
function layPage(r){var v=pageEl(r);if(!v)return;var list=REC[r]||(REC[r]=[]);if(list.some(function(x){return x&&x.el&&!x.el.isConnected;}))list.length=0;
  var mine=ops().filter(function(o){return o.room===r;}),waiting=false;
  for(var i=0;i<mine.length;i++){if(list[i]&&!list[i].waits)continue;var rec=null;try{rec=lay(mine[i],v);}catch(e){}list[i]=rec||{o:mine[i],waits:true};if(!rec)waiting=true;}
  watch(r,waiting);}
/* while a page has changes waiting for their part, it is watched; a change in it lays them a moment later */
var WATCH={};
function watch(r,on){var w=WATCH[r];if(!on){if(w){w.mo.disconnect();delete WATCH[r];}return;}if(w)return;var v=pageEl(r);if(!v||!W.MutationObserver)return;
  var t=0,mo=new MutationObserver(function(){if(t)return;t=setTimeout(function(){t=0;layPage(r);},300);});mo.observe(v,{childList:true,subtree:true});WATCH[r]={mo:mo};}
function layAll(){var seen={};ops().forEach(function(o){if(!seen[o.room]){seen[o.room]=1;layPage(o.room);}});}
function takeOffAll(){Object.keys(REC).forEach(function(r){var l=REC[r];for(var i=l.length-1;i>=0;i--)if(l[i]&&!l[i].waits)unlay(l[i]);l.length=0;watch(r,false);});}
function sync(){undress();takeOffAll();layAll();repaint();}
function repaint(){var p=P();if(p&&p.isOpen()&&p.cur()==="page")p.repaint();}
/* a change made now */
function did(o,label,line){if(o.act)label=lab(o);var p=P();if(!p)return;var a=p.A();if(!a)return;if(!Array.isArray(a.page))a.page=[];var before=clone(a.page);o.room=o.room||roomOf(view());o.at=Date.now();o.id=o.id||uid();
  o.label=o.label||label;a.page.push(o);p.log(label,before);var list=REC[o.room]||(REC[o.room]=[]);var rec=null;try{rec=lay(o,pageEl(o.room));}catch(e){}list.push(rec||{o:o,waits:true});repaint();toast(line||label);}
/* lifting and choosing */
function lift(e){if(S.up===e)return;if(S.up)S.up.classList.remove("ipg-up");S.up=e||null;if(e)e.classList.add("ipg-up");}
function choose(e){if(S.ch)S.ch.classList.remove("ipg-ch");S.ch=e||null;if(e){e.classList.add("ipg-ch");bar();place();}else if(S.bar)S.bar.hidden=true;lookClose();}
function undress(){lift(null);if(S.ch)S.ch.classList.remove("ipg-ch");S.ch=null;if(S.bar)S.bar.hidden=true;lookClose();}
var KEYS=[["around","Around it","Choose the part around this one"],["rewrite","Rewrite"],["copy","Copy"],["cut","Cut"],["paste","Paste"],["delete","Delete"],["up","↑","Move up"],["down","↓","Move down"],["add","Add after"],["look","Look"],["done","Done"]];
function bar(){if(!S.bar){var b=mk("div");b.id="ipgBar";b.setAttribute("role","toolbar");b.setAttribute("aria-label","Change this part");b.appendChild(mk("span","ipg-what"));
    KEYS.forEach(function(k){var x=mk("button","ipg-k",k[1]);x.type="button";x.setAttribute("data-a",k[0]);x.title=k[2]||k[1];x.setAttribute("aria-label",k[2]||k[1]);
      x.addEventListener("click",function(ev){ev.preventDefault();ev.stopPropagation();act(k[0]);});b.appendChild(x);});D.body.appendChild(b);S.bar=b;}
  S.bar.hidden=false;var wt=S.bar.querySelector(".ipg-what");wt.textContent="";wt.appendChild(nameNode(kindWord(S.ch),textOf(S.ch),28));return S.bar;}
function right(){var st=D.getElementById("ingAuthor");if(st&&!st.hidden&&st.classList.contains("au-dock")){var r=st.getBoundingClientRect();if(r.left>240)return r.left;}return W.innerWidth;}
function place(){if(!S.bar||S.bar.hidden||!S.ch||!S.ch.isConnected)return;var lim=right();S.bar.style.maxWidth=Math.max(240,lim-24)+"px";var r=S.ch.getBoundingClientRect(),bh=S.bar.offsetHeight||48,bw=S.bar.offsetWidth||520;
  var y=r.top-bh-12;if(y<8)y=Math.min(W.innerHeight-bh-8,r.bottom+12);var x=Math.max(8,Math.min(lim-bw-12,r.left));S.bar.style.top=Math.round(y)+"px";S.bar.style.left=Math.round(x)+"px";}
function act(a){var el=S.ch;if(a==="done"){off();return;}if(!el||!el.isConnected){toast("Choose a part first.");return;}var v=view(),path=pathOf(el,v),sg=sig(el),nm=name(el);if(!path)return;
  if(a==="around"){var up=el.parentElement?el.parentElement.closest(PART):null;if(!up||up===v||!v.contains(up)||hers(up)){toast("This is the largest part here.");return;}choose(up);}
  else if(a==="rewrite"){var w0=el.closest(".ipg-add");if(w0){editAdd(el,w0);return;}var p=P();if(!p||!p.rewrite(el))toast("Choose the words themselves to rewrite them.");}
  else if(a==="copy"||a==="cut"){S.clip=clean(el.outerHTML);if(a==="cut"){did(Object.assign({t:"hide",path:path,sig:sg},about(el,"Cut out")),"Cut "+nm,"Cut.");choose(null);}else toast("Copied.");}
  else if(a==="paste"){if(!S.clip){toast("Copy or cut a part first.");return;}var fa=flow(el,v);did(Object.assign({t:"add",path:pathOf(fa,v),sig:sig(fa),html:S.clip},about(fa,"Pasted after")),"Pasted after "+name(fa),"Pasted.");}
  else if(a==="delete"){did(Object.assign({t:"hide",path:path,sig:sg},about(el,"Deleted")),"Deleted "+nm,"Deleted.");choose(null);}
  else if(a==="up"||a==="down"){var s=a==="up"?el.previousElementSibling:el.nextElementSibling;if(!s){toast("It is already at the end.");return;}did(Object.assign({t:"move",path:path,sig:sg,dir:a==="up"?-1:1},about(el,a==="up"?"Moved up":"Moved down")),(a==="up"?"Moved up ":"Moved down ")+nm,a==="up"?"Moved up.":"Moved down.");choose(el);}
  else if(a==="add"){var fb=flow(el,v);did(Object.assign({t:"add",path:pathOf(fb,v),sig:sig(fb),html:"<p>Your words here.</p>"},about(fb,"Added after")),"Added after "+name(fb),"Added.");var n=fb.nextElementSibling;
    if(n&&n.classList.contains("ipg-add")&&n.firstElementChild){choose(n.firstElementChild);editAdd(n.firstElementChild,n);}}
  else if(a==="look")lookOpen(el);}
function editAdd(el,w){if(el.children.length){toast("Choose the words themselves to rewrite them.");return;}var was=el.textContent;el.setAttribute("contenteditable","plaintext-only");el.focus();
  try{var rg=D.createRange();rg.selectNodeContents(el);var sl=getSelection();sl.removeAllRanges();sl.addRange(rg);}catch(e){}
  var done=function(keep){if(!el.hasAttribute("contenteditable"))return;el.removeAttribute("contenteditable");el.removeEventListener("keydown",kd,true);el.removeEventListener("blur",bl,true);
    var now=el.textContent.replace(/\s+/g," ").trim();if(!keep||!now||now===was.replace(/\s+/g," ").trim()){el.textContent=was;return;}el.textContent=now;
    var p=P(),a=p&&p.A();if(!a)return;var id=w.getAttribute("data-ipg-add"),o=(a.page||[]).filter(function(x){return x.id===id;})[0];if(!o)return;var before=clone(a.page);o.html=clean(w.innerHTML);
    p.log("Rewrote · Addition · “"+short(now,40)+"”",before);repaint();if(S.bar&&!S.bar.hidden&&S.ch===el){var wt=S.bar.querySelector(".ipg-what");wt.textContent="";wt.appendChild(nameNode(kindWord(el),textOf(el),28));}toast("Kept: the addition's own words.");};
  var kd=function(e){if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();e.stopPropagation();done(true);}else if(e.key==="Escape"){e.preventDefault();e.stopPropagation();done(false);}};
  var bl=function(){setTimeout(function(){done(true);},0);};el.addEventListener("keydown",kd,true);el.addEventListener("blur",bl,true);}
/* its look: four choices; its colours are fixed ones of its own, each with a Day and a Night value (never a purple) */
function lookClose(){if(S.look){S.look.remove();S.look=null;}}
function lookOpen(el){lookClose();var cur={size:el.getAttribute("data-ipg-size")||"",weight:el.style.fontWeight||"",align:el.style.textAlign||"",color:(/var\(--ipg-([a-z]+)\)/.exec(el.style.color||"")||[])[1]||""};
  var box=mk("div");box.id="ipgLook";box.setAttribute("role","dialog");box.setAttribute("aria-label","The look of this part");
  [["size","Size",[["","As built"],["0.9","Smaller"],["1.15","Larger"],["1.3","Largest"]]],["weight","Weight",[["","As built"],["400","Regular"],["650","Bold"]]],
   ["align","Align",[["","As built"],["left","Left"],["center","Centre"]]],["color","Colour",[["","As built"],["gold","Gold"],["slate","Slate"],["soft","Soft ink"]]]].forEach(function(row){
    var r=mk("div","ipg-lrow");r.appendChild(mk("span","ipg-lname",row[1]));row[2].forEach(function(c){var b=mk("button","ipg-k",c[1]);b.type="button";b.setAttribute("aria-pressed",cur[row[0]]===c[0]?"true":"false");
      b.addEventListener("click",function(ev){ev.preventDefault();ev.stopPropagation();var next=clone(cur);next[row[0]]=c[0];var v=view();did(Object.assign({t:"look",path:pathOf(el,v),sig:sig(el),style:next},about(el,"New look")),"Look of "+name(el),"Look changed.");lookOpen(el);});r.appendChild(b);});
    box.appendChild(r);});
  D.body.appendChild(box);S.look=box;var lim=right();box.style.maxWidth=Math.max(240,lim-24)+"px";var r=S.bar?S.bar.getBoundingClientRect():el.getBoundingClientRect();
  /* below the bar where there is room, else above it, so it never covers the bar's keys */var hgt=box.offsetHeight,below=r.bottom+8,above=r.top-hgt-8;box.style.top=Math.round(below+hgt<=W.innerHeight-8?below:(above>=8?above:Math.max(8,W.innerHeight-hgt-8)))+"px";box.style.left=Math.round(Math.max(8,Math.min(lim-box.offsetWidth-12,r.left)))+"px";}
/* on and off: the studio docks at the right, so Ingenium stays in view beside it */
function onMove(e){if(!S.on)return;var pop=D.getElementById("auPop");if(pop&&!pop.hidden)return;if(D.activeElement&&D.activeElement.getAttribute&&D.activeElement.getAttribute("contenteditable"))return;lift(part(e.target));}
function onClick(e){if(!S.on)return;if(e.target.closest&&e.target.closest("#ipgBar,#ipgLook,#ingAuthor,#auPop,[contenteditable]"))return;var p=part(e.target),v=view();
  if(!p){if(v&&v.contains(e.target)){e.preventDefault();e.stopPropagation();choose(null);}return;}e.preventDefault();e.stopPropagation();choose(p);}
function onKey(e){if(e.key!=="Escape"||!S.on)return;var pop=D.getElementById("auPop");if(pop&&!pop.hidden)return;if(e.target&&e.target.getAttribute&&e.target.getAttribute("contenteditable"))return;e.preventDefault();e.stopPropagation();escape();}
function escape(){if(!S.on)return false;if(S.look)lookClose();else if(S.ch)choose(null);else off();return true;}
function on(){if(S.on)return;var p=P();if(p)p.pickOff();S.on=true;D.documentElement.classList.add("ipg-on");if(p&&p.isOpen()&&W.innerWidth>900)p.dock(true);
  D.addEventListener("pointermove",onMove,true);D.addEventListener("click",onClick,true);D.addEventListener("keydown",onKey,true);W.addEventListener("scroll",place,true);W.addEventListener("resize",place);
  toast("Point at any part of the page, then press it to change it.");repaint();}
function off(){if(!S.on)return;S.on=false;D.documentElement.classList.remove("ipg-on");undress();
  D.removeEventListener("pointermove",onMove,true);D.removeEventListener("click",onClick,true);D.removeEventListener("keydown",onKey,true);W.removeEventListener("scroll",place,true);W.removeEventListener("resize",place);repaint();}
/* versions: everything the studio holds, under a name, kept in Ingenium's own state */
function vlist(){var s=W.state;if(!s)return [];if(!Array.isArray(s.authorVersions))s.authorVersions=[];return s.authorVersions;}
function vkeep(nm){var p=P();if(!p)return;var l=vlist();l.unshift({id:uid(),name:String(nm||"").slice(0,60)||"A version",at:Date.now(),snap:p.snapshot()});if(l.length>20)l.length=20;p.save();toast("Kept as a version.");repaint();}
function vback(id){var p=P();if(!p)return;var v=vlist().filter(function(x){return x.id===id;})[0];if(!v)return;p.restore(v.snap,"Came back to a version · “"+short(v.name,40)+"”");toast("Back to the version you kept.");}
function vdrop(id){var s=W.state;if(!s)return;s.authorVersions=vlist().filter(function(x){return x.id!==id;});var p=P();if(p)p.save();repaint();}
function whatNode(o){var f=D.createElement("span");if(o.act){f.appendChild(mk("span",null,o.act));f.appendChild(D.createTextNode(" "));f.appendChild(nameNode(o.kw||"Part",liveText(o)||o.text||"",40));}
  else f.appendChild(D.createTextNode(short(o.label||o.sig||"",60)));f.appendChild(D.createTextNode(" · "+hhmm(o.at)));return f;}
function liveText(o){var L=REC[o.room]||[];for(var i=0;i<L.length;i++){var r=L[i];if(r&&r.o===o){var e=r.el;if(e&&e.isConnected)return textOf(e);}}return "";}
function what(o){if(o.label)return short(o.label,72)+" · "+hhmm(o.at);var w={hide:"Set aside",move:o.dir<0?"Moved up":"Moved down",add:"Added",look:"Look"}[o.t]||o.t;return w+": “"+short(o.sig||"",46)+"” · "+hhmm(o.at);}
/* the room in the studio */
function paint(body){var p=P(),v=view(),r=roomOf(v);
  var c1=mk("div","au-card");c1.appendChild(mk("h3",null,S.on?"You are working on the page":"Work on the page itself"));
  c1.appendChild(mk("p",null,"Point at any part of Ingenium: it lifts. Press it, and a bar beside it rewrites, copies, cuts, pastes, deletes, moves it, adds after it, or changes its look. Every change is kept, and has its Undo."));
  var k1=mk("div","au-keys");var b1=mk("button","au-pill"+(S.on?"":" prim"),S.on?"Stop working on the page":"Choose parts on the page");b1.type="button";b1.addEventListener("click",function(){S.on?off():on();});k1.appendChild(b1);c1.appendChild(k1);body.appendChild(c1);
  var c2=mk("div","au-card"),h2=mk("h3");h2.appendChild(mk("span",null,"The parts of this page"));if(v){h2.appendChild(D.createTextNode(" · "));h2.appendChild(mk("span",null,v.getAttribute("data-title")||(v.querySelector("h1,h2")?short(v.querySelector("h1,h2").textContent,30):r)));}c2.appendChild(h2);
  c2.appendChild(mk("p",null,"Each part as it stands, top to bottom. Move one, set it aside, or press its name to find it on the page."));
  var list=mk("div","ipg-outline"),n=0;
  if(v)[].slice.call(v.children).forEach(function(top){var kids=[top].concat([].slice.call(top.children).filter(function(k){return k.matches&&k.matches(PART);}));
    kids.forEach(function(el,ix){if(n>=40||!el.matches||(ix>0&&!el.matches(PART))||hers(el))return;n++;var hid=el.hasAttribute("data-ipg-hidden");
      var it=mk("div","ipg-row"+(ix?" ipg-sub":"")+(hid?" ipg-off":""));var nm=mk("button","ipg-name");nm.appendChild(nameNode(kindWord(el),textOf(el)));nm.type="button";
      nm.addEventListener("click",function(){try{el.scrollIntoView({block:"center"});}catch(e){}if(!S.on)on();choose(el);});it.appendChild(nm);
      var ks=mk("span","ipg-keys");[["↑","Move up",-1],["↓","Move down",1]].forEach(function(k){var x=mk("button","ipg-k",k[0]);x.type="button";x.title=k[1];x.setAttribute("aria-label",k[1]);
        x.addEventListener("click",function(){var s=k[2]<0?el.previousElementSibling:el.nextElementSibling;if(!s)return;did(Object.assign({t:"move",path:pathOf(el,v),sig:sig(el),dir:k[2]},about(el,k[2]<0?"Moved up":"Moved down")),(k[2]<0?"Moved up ":"Moved down ")+name(el),k[2]<0?"Moved up.":"Moved down.");});ks.appendChild(x);});
      if(!hid){var x2=mk("button","ipg-k","Set aside");x2.type="button";x2.addEventListener("click",function(){did(Object.assign({t:"hide",path:pathOf(el,v),sig:sig(el)},about(el,"Hidden")),"Set aside "+name(el),"Set aside.");});ks.appendChild(x2);}
      else ks.appendChild(mk("span","ipg-gone","Hidden"));it.appendChild(ks);list.appendChild(it);});});
  if(!n)list.appendChild(mk("p",null,"Open a page of Ingenium to see its parts here."));c2.appendChild(list);body.appendChild(c2);
  var mine=ops().filter(function(o){return o.room===r;});var c3=mk("div","au-card"),h3=mk("h3");h3.appendChild(mk("span",null,"Changes on this page"));h3.appendChild(D.createTextNode(" · "+mine.length));c3.appendChild(h3);
  c3.appendChild(mk("p",null,"Newest first. Take one back, and the page is laid again without it. Rewritten words are in Words."));
  mine.slice().reverse().slice(0,30).forEach(function(o){var it=mk("div","ipg-row ipg-crow"),wn=mk("span","ipg-name");wn.appendChild(whatNode(o));it.appendChild(wn);var x=mk("button","ipg-k","Take back");x.type="button";
    x.addEventListener("click",function(){var a=p&&p.A();if(!a)return;var before=clone(a.page),i=a.page.indexOf(o);if(i<0)return;undress();takeOffAll();a.page.splice(i,1);p.log("Took back · "+(o.act?lab(o):what(o)),before);layAll();repaint();toast("Took back.");});it.appendChild(x);c3.appendChild(it);});
  body.appendChild(c3);
  var c4=mk("div","au-card");c4.appendChild(mk("h3",null,"Versions"));c4.appendChild(mk("p",null,"Keep everything the studio holds under a name, and come back to it whenever you like. Coming back is itself in the change log, with its Undo."));
  var vr=mk("div","au-keys"),vn=mk("input","ipg-field");vn.type="text";vn.placeholder="A name for this version";vn.setAttribute("aria-label","A name for this version");vr.appendChild(vn);
  var vk=mk("button","au-pill","Keep this version");vk.type="button";vk.addEventListener("click",function(){vkeep(vn.value.trim());});vr.appendChild(vk);c4.appendChild(vr);
  vlist().forEach(function(x){var it=mk("div","ipg-row");it.appendChild(mk("span","ipg-name",x.name+" · "+new Date(x.at).toLocaleString(W.IngLang&&IngLang.loc?IngLang.loc():"en-GB",{day:"numeric",month:"short",hour:"2-digit",minute:"2-digit"})));
    var ks=mk("span","ipg-keys"),a1=mk("button","ipg-k","Come back to it");a1.type="button";a1.addEventListener("click",function(){vback(x.id);});ks.appendChild(a1);
    var a2=mk("button","ipg-k","Remove");a2.type="button";a2.addEventListener("click",function(){vdrop(x.id);});ks.appendChild(a2);it.appendChild(ks);c4.appendChild(it);});
  body.appendChild(c4);}
/* a page shown: its changes are laid (once), and the bar leaves the part of the page left behind */
function hookGo(){if(typeof W.go!=="function"||W.go.__ipg)return;var og=W.go;var ng=function(){undress();var r=og.apply(this,arguments);setTimeout(function(){var v=view();if(v)layPage(roomOf(v));},0);return r;};ng.__ipg=1;W.go=ng;}
function start(){hookGo();try{layAll();}catch(e){}}
W.IngPage={paint:paint,on:on,off:off,escape:escape,sync:sync,state:function(){return {on:S.on,changes:clone(ops()),chosen:S.ch?pathOf(S.ch):""};}};
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(start,0);});else setTimeout(start,0);
W.addEventListener("load",function(){setTimeout(function(){hookGo();layAll();},300);});
})();
;try{window.__ingParts["p458"]="running";}catch(_){}
</script>
