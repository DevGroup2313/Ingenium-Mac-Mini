<style id="r429-css">
/* ============ R429 · THE RIGHT PRESS KEEPS WHAT SHE CHOSE (Ingenium 8.23 and Phaistos 3.13, 1 December 2026) ============
   Her words (1 December 2026): "the right click panel copy/paste fix only worked on the Clavis app, I am still having the same issues on
   both Ingenium and Phaistos, its really hard to copy something after selecting the area. Half of the time the copy function does not
   even show up on the list, just the paste choice and a lot of times the words on the right click panel itself would be selected instead
   of my selected text, this is really bugging me."
   Why: the menu opens at the press itself, under the pointer; a moment later the Mac's web view, before its own context menu, chooses the
   word under the pointer, which is by then a word of the menu, and her selection is gone. Clavis's menu is never chosen (its words cannot
   be selected), so the web view leaves her selection where it was. Here too: no word of the menu can be chosen; and what she had chosen is
   read at the press, before anything moves it, so the menu offers Copy for it even when the field under the pointer holds none of it. */
#cd-em-menu,#cd-em-menu *{-webkit-user-select:none !important;user-select:none !important;-webkit-touch-callout:none}
</style>
<script>
(function(){
"use strict";
var W=window,D=document,snap=null;
function secondary(e){return e.button===2||(e.button===0&&e.ctrlKey);}
function inMenu(n){try{var el=n&&(n.nodeType===1?n:n.parentElement);return !!(el&&el.closest&&el.closest("#cd-em-menu"));}catch(e){return false;}}
/* what she has chosen, as it stands: in a field (its own start and end) or anywhere on the page; never words of the menu */
function chosen(){
  var a=D.activeElement;
  try{if(a&&(a.tagName==="TEXTAREA"||a.tagName==="INPUT")&&a.type!=="password"&&typeof a.selectionStart==="number"&&a.selectionEnd>a.selectionStart)
    return {text:a.value.substring(a.selectionStart,a.selectionEnd),field:a,s:a.selectionStart,e:a.selectionEnd};}catch(e){}
  try{var s=W.getSelection();if(s&&s.rangeCount&&!s.isCollapsed&&!inMenu(s.anchorNode)&&!inMenu(s.focusNode)){var t=String(s);if(t.trim())return {text:t,range:s.getRangeAt(0).cloneRange()};}}catch(e){}
  return null;}
/* followed as it changes (the selection's own event comes a moment after a change, so what it holds at a press is what she had chosen
   before it: the page's menu, opening at the press, may focus a field and so clear it), and read at the press itself too */
var cur=null;
D.addEventListener("selectionchange",function(){var c=chosen();if(c){c.at=Date.now();cur=c;}else if(!D.getElementById("cd-em-menu"))cur=null;});
function press(e){if(!secondary(e)||inMenu(e.target))return;var c=chosen();snap=c?(c.at=Date.now(),c):(cur&&Date.now()-cur.at<120000?cur:null);if(snap)snap.pressed=Date.now();}
W.addEventListener("pointerdown",press,true);W.addEventListener("mousedown",function(e){if(!snap||Date.now()-snap.pressed>600)press(e);},true);
/* put her selection back if anything took it away while the menu opened (not while the menu is for a field she pressed on: Paste goes there) */
function restore(field){if(!snap)return;try{
  if(snap.field){var f=snap.field;if(f.isConnected&&(f.selectionStart!==snap.s||f.selectionEnd!==snap.e)){f.focus({preventScroll:true});f.setSelectionRange(snap.s,snap.e);}return;}
  if(field)return;var s=W.getSelection();if(snap.range&&(!s.rangeCount||String(s)!==snap.text)){s.removeAllRanges();s.addRange(snap.range);}}catch(e){}}
function write(t){
  var f=null;try{f=W.__ingClipWrite||(W.parent&&W.parent!==W&&W.parent.__ingClipWrite)||null;}catch(e){}
  var ok=false;try{var ta=D.createElement("textarea");ta.value=t;ta.setAttribute("readonly","");ta.setAttribute("aria-hidden","true");ta.tabIndex=-1;
    ta.style.cssText="position:fixed;left:-9999px;top:0;width:2px;height:2px;opacity:0;pointer-events:none";D.body.appendChild(ta);ta.select();ok=D.execCommand("copy");ta.remove();}catch(e){}
  if(typeof f==="function"){try{f(t);}catch(e){}}else if(!ok){try{navigator.clipboard.writeText(t);}catch(e){}}
  try{if(W.ingToast)W.ingToast("Copied");}catch(e){}}
/* the menu, as it opens: Copy offered for what she chose (its own Copy kept when it already has words to copy) */
function dress(m){
  if(!m||m.__r429)return;m.__r429=1;
  /* the page's menu is made within the press, before the press is read here: what she had chosen is the selection as last followed */
  if(!snap||Date.now()-snap.pressed>1500){var c=chosen()||(cur&&Date.now()-cur.at<120000?cur:null);if(!c)return;snap=c;snap.pressed=Date.now();}
  var rows=[].slice.call(m.querySelectorAll(".cd-em-row")),field=rows.some(function(b){var l=b.querySelector("span");return l&&l.textContent.trim()==="Paste";});
  setTimeout(function(){restore(field);},0);setTimeout(function(){restore(field);},120);
  rows.forEach(function(b){
    var lab=b.querySelector("span");if(!lab||lab.textContent.trim()!=="Copy")return;
    if(b.getAttribute("aria-disabled")!=="true")return;
    var text=snap.text;b.removeAttribute("aria-disabled");
    b.onclick=function(){write(text);try{m.remove();}catch(e){}};});}
try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++)for(var j=0;j<ms[i].addedNodes.length;j++){var n=ms[i].addedNodes[j];if(n.id==="cd-em-menu")dress(n);}})
  .observe(D.body,{childList:true});}catch(e){}
W.IngRightPress={chosen:chosen,last:function(){return snap?{text:snap.text,at:snap.at}:null;}};
})();
;try{window.__ingParts["p429"]="running";}catch(_){}
</script>
