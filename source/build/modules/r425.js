<style id="r425-css">
/* ============ R425 · THE CARDS THAT COME TO HER, MOVED WHERE SHE LIKES (Ingenium 8.20, 30 November 2026) ============
   Her words: "I want you to make the "Where you were" cards draggable and moveable throughout Ingenium' and Phaistos' display. I also want
   you to give the Thoughts bubble popups the same treatment, so that a "thought" reminder that pops up on the screen can also be draggable
   and moveable and not be limited to the little corner that it pops up at. I want to be able to drag and move them around all of my apps at
   my leisure."
   "Where you were" and every support note (the time away, a break offered), and every thought that comes back on the screen: held anywhere
   but on a key, each follows the pointer or the finger, lifts while it moves, stays inside the window, and is laid down where she leaves
   it. The next card of its kind comes where she last laid one; a card never moves on its own. */
.ing-draggable{cursor:grab;touch-action:none;-webkit-user-select:none;user-select:none}
.ing-draggable button,.ing-draggable a,.ing-draggable input,.ing-draggable textarea{cursor:pointer;-webkit-user-select:auto;user-select:auto}
.ing-dragging{cursor:grabbing !important;transition:none !important;animation:none !important;z-index:2147483000 !important;
  box-shadow:0 2px 0 rgba(0,0,0,.12),0 18px 34px rgba(0,0,0,.24),0 34px 60px rgba(0,0,0,.16) !important}
@media (prefers-reduced-motion:reduce){.ing-dragging{box-shadow:0 8px 20px rgba(0,0,0,.2) !important}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p425"]="started";}catch(_){}
(function(){"use strict";
if(window.__r425)return;window.__r425=1;
var KEY="ing-float-pos";
function all(){try{return JSON.parse(localStorage.getItem(KEY)||"{}")||{};}catch(e){return {};}}
function keep(k,x,y){try{var p=all();p[k]={x:Math.round(x),y:Math.round(y)};localStorage.setItem(KEY,JSON.stringify(p));}catch(e){}}
function kindOf(el){return el.classList.contains("tc-nudge")?"thought":"note";}
function clamp(el,x,y){var r=el.getBoundingClientRect(),W=window.innerWidth||800,H=window.innerHeight||600;
  return [Math.max(6,Math.min(x,W-Math.min(r.width,W-12)-6)),Math.max(6,Math.min(y,H-Math.min(r.height,H-12)-6))];}
function lay(el,x,y){var p=clamp(el,x,y);el.style.position="fixed";el.style.left=p[0]+"px";el.style.top=p[1]+"px";el.style.right="auto";el.style.bottom="auto";
  el.style.margin="0";el.style.transform="none";el.classList.add("ing-moved");return p;}
function arm(el){
  if(!el||el.__r425)return;el.__r425=1;el.classList.add("ing-draggable");
  var p=all()[kindOf(el)];
  if(p)requestAnimationFrame(function(){try{lay(el,p.x,p.y);}catch(e){}});
  el.addEventListener("pointerdown",function(e){
    if(e.button!=null&&e.button!==0)return;
    if(e.target&&e.target.closest&&e.target.closest("button,a,input,textarea,select,[contenteditable='true'],[role='button']"))return;
    var r=el.getBoundingClientRect(),dx=e.clientX-r.left,dy=e.clientY-r.top,sx=e.clientX,sy=e.clientY,moved=false,last=null,id=e.pointerId;
    function move(ev){if(ev.pointerId!==id)return;
      if(!moved){if(Math.abs(ev.clientX-sx)+Math.abs(ev.clientY-sy)<5)return;moved=true;lay(el,r.left,r.top);el.classList.add("ing-dragging");try{el.setPointerCapture(id);}catch(x){}}
      ev.preventDefault();last=lay(el,ev.clientX-dx,ev.clientY-dy);}
    function up(ev){if(ev.pointerId!==id)return;window.removeEventListener("pointermove",move,true);window.removeEventListener("pointerup",up,true);window.removeEventListener("pointercancel",up,true);
      if(moved){el.classList.remove("ing-dragging");if(last)keep(kindOf(el),last[0],last[1]);}}
    window.addEventListener("pointermove",move,true);window.addEventListener("pointerup",up,true);window.addEventListener("pointercancel",up,true);
  });
}
function scan(root){if(!root||root.nodeType!==1)return;
  if(root.matches&&(root.matches("#supNotice .sup-note")||root.matches(".tc-el.tc-nudge")))arm(root);
  if(root.querySelectorAll)[].forEach.call(root.querySelectorAll("#supNotice .sup-note,.tc-el.tc-nudge"),arm);}
try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var a=ms[i].addedNodes;for(var j=0;j<a.length;j++)scan(a[j]);}}).observe(document.body,{childList:true,subtree:true});}catch(e){}
scan(document.body);
/* a window made smaller never hides a card laid near its edge */
window.addEventListener("resize",function(){[].forEach.call(document.querySelectorAll(".ing-moved"),function(el){var r=el.getBoundingClientRect();lay(el,r.left,r.top);});});
window.IngFloatMove={arm:arm,positions:all};
})();
;try{window.__ingParts["p425"]="running";}catch(_){}
</script>
