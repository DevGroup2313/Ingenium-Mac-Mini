<style id="r424-css">
/* ============ R424 · SCHEDAE, ORGANISED (Ingenium 8.20, 30 November 2026) ============
   Her words: "I want to be able to filter through the notes on Schedae's panel and not just have a plain search bar. I want that change
   applied to ALL of my apps where Schedae is present and in use. I want to be able to filter and search through my notes by dates and other
   identifiers. I want them properly organised inside of Schedae instead of having just a bunch of random coloured sticky notes."
   The notes stand in their days (Today, Yesterday, Earlier this week, Earlier this month, Older), each with the day and hour it was written;
   above them, filters that work together with the search: when (any time, today, this week, this month, older), which (all, pinned, put
   away), the paper (one dot for each paper in use), and the order (newest first, oldest first, A to Z). The choices hold while the app is
   open. Nothing about a note changes. */
#schedaePanel .sch-filters{display:flex;flex-direction:column;gap:7px;margin:8px 0 6px}
#schedaePanel .sch-frow{display:flex;flex-wrap:wrap;align-items:center;gap:6px}
#schedaePanel .sch-flab{font:600 10.5px/1 var(--sans,system-ui);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3,#6b6577);min-width:52px}
#schedaePanel .sch-chip{font:600 11.5px/1 var(--sans,system-ui);padding:6px 10px;border-radius:999px;cursor:pointer;color:var(--ink-2,#3b3550);
  border:1px solid var(--hairline,rgba(0,0,0,.12));background:var(--card-hi,#fff);box-shadow:none;transition:transform .16s ease,box-shadow .16s ease,background .16s ease}
#schedaePanel .sch-chip:hover{transform:translateY(-2px);box-shadow:0 2px 0 var(--hairline,rgba(0,0,0,.12)),0 6px 12px rgba(var(--fam-rgb,80,60,120),.14)}
#schedaePanel .sch-chip:active{transform:translateY(1px);box-shadow:inset 0 1px 3px rgba(0,0,0,.18)}
#schedaePanel .sch-chip[aria-pressed="true"]{color:var(--accent-ink,#fff);background:var(--accent,#6a3fb5);border-color:transparent}
#schedaePanel .sch-cdot{width:18px;height:18px;border-radius:50%;padding:0;cursor:pointer;border:1px solid rgba(0,0,0,.2);transition:transform .14s ease,box-shadow .14s ease}
#schedaePanel .sch-cdot:hover{transform:translateY(-2px) scale(1.06)}
#schedaePanel .sch-cdot[aria-pressed="true"]{box-shadow:0 0 0 2px var(--card-hi,#fff),0 0 0 4px var(--accent,#6a3fb5)}
#schedaePanel .sch-count{margin-left:auto;font-size:11.5px;color:var(--ink-3,#6b6577)}
#schedaePanel .sch-sec{font:600 10.5px/1 var(--sans,system-ui);letter-spacing:.16em;text-transform:uppercase;color:var(--ink-3,#6b6577);margin:14px 4px 6px}
#schedaePanel .sch-sec:first-child{margin-top:4px}
#schedaePanel .sch-when{font-size:11px;line-height:1.3;color:var(--ink-3,#6b6577);margin:2px 0 0 0}
#schedaePanel .sch-none{font-size:12.5px;color:var(--ink-3,#6b6577);padding:10px 4px}
body[data-theme="night"] #schedaePanel .sch-chip{background:rgba(255,255,255,.04);color:var(--ink-1,#eee)}
@media (prefers-reduced-motion:reduce){#schedaePanel .sch-chip,#schedaePanel .sch-cdot{transition:none}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p424"]="started";}catch(_){}
(function(){"use strict";
if(window.__r424)return;window.__r424=1;
var F={when:"all",which:"all",col:"",sort:"new"};
var SEC=[["today","Today"],["yesterday","Yesterday"],["week","Earlier this week"],["month","Earlier this month"],["older","Older"]];
function day0(t){var d=new Date(t);d.setHours(0,0,0,0);return d.getTime();}
function whenOf(ts){var now=Date.now(),t0=day0(now);ts=+ts||0;
  if(ts>=t0)return "today";if(ts>=t0-864e5)return "yesterday";if(ts>=t0-6*864e5)return "week";
  var a=new Date(ts),b=new Date(now);if(a.getMonth()===b.getMonth()&&a.getFullYear()===b.getFullYear())return "month";return "older";}
function fmt(ts){ts=+ts||0;if(!ts)return "";var d=new Date(ts),k=whenOf(ts),hm="";
  try{hm=d.toLocaleTimeString([],{hour:"numeric",minute:"2-digit"});}catch(e){hm=d.getHours()+":"+("0"+d.getMinutes()).slice(-2);}
  if(k==="today")return "Today, "+hm;if(k==="yesterday")return "Yesterday, "+hm;
  try{return d.toLocaleDateString([],k==="older"?{day:"numeric",month:"long",year:"numeric"}:{weekday:"long",day:"numeric",month:"long"})+", "+hm;}catch(e){return d.toDateString();}}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function paperName(id){try{return typeof stickyName==="function"?stickyName(id):id;}catch(e){return id;}}
function paperBg(id){try{return typeof stickyColorBg==="function"?stickyColorBg(id):"";}catch(e){return "";}}
function enhance(panel){
  if(!panel||panel.__r424)return;
  var list=panel.querySelector(".schedae-list");if(!list)return;
  var notes=(window.state&&state.notes)||[],rows=[].slice.call(list.querySelectorAll(".sch-row"));
  if(!rows.length||rows.length!==notes.length)return;
  panel.__r424=1;
  rows.forEach(function(r,i){var n=notes[i]||{};r.__n=n;
    var pv=r.querySelector(".sch-pv"),w=el("div","sch-when",fmt(n.ts));
    if(pv&&pv.parentNode)pv.parentNode.insertBefore(w,pv.nextSibling);else r.appendChild(w);});
  var search=panel.querySelector(".sch-search");
  var bar=el("div","sch-filters");bar.setAttribute("role","group");bar.setAttribute("aria-label","Filter the notes");
  function chipRow(label,key,opts){var row=el("div","sch-frow");row.appendChild(el("span","sch-flab",label));
    opts.forEach(function(o){var b=el("button","sch-chip",o[1]);b.type="button";b.setAttribute("aria-pressed",F[key]===o[0]?"true":"false");
      b.onclick=function(){F[key]=o[0];[].forEach.call(row.querySelectorAll(".sch-chip"),function(x){x.setAttribute("aria-pressed","false");});b.setAttribute("aria-pressed","true");render();};
      row.appendChild(b);});return row;}
  bar.appendChild(chipRow("When","when",[["all","Any time"],["today","Today"],["week","This week"],["month","This month"],["older","Older"]]));
  var r2=chipRow("Which","which",[["all","All"],["pinned","Pinned"],["away","Put away"]]);bar.appendChild(r2);
  /* the papers in use, a dot for each */
  var used=[];notes.forEach(function(n){var c=n.color||"";if(c&&used.indexOf(c)<0)used.push(c);});
  if(used.length>1){var cr=el("div","sch-frow");cr.appendChild(el("span","sch-flab","Paper"));
    var all=el("button","sch-chip","Every paper");all.type="button";all.setAttribute("aria-pressed",F.col?"false":"true");cr.appendChild(all);
    var dots=[];
    function pick(c){F.col=c;all.setAttribute("aria-pressed",c?"false":"true");dots.forEach(function(d){d.setAttribute("aria-pressed",d.getAttribute("data-c")===c?"true":"false");});render();}
    all.onclick=function(){pick("");};
    used.forEach(function(c){var d=el("button","sch-cdot");d.type="button";d.setAttribute("data-c",c);d.setAttribute("data-paper-dot",c);d.style.background=paperBg(c);
      d.title=paperName(c);d.setAttribute("aria-label","Notes on "+paperName(c));d.setAttribute("aria-pressed",F.col===c?"true":"false");d.onclick=function(){pick(F.col===c?"":c);};cr.appendChild(d);dots.push(d);});
    bar.appendChild(cr);}
  var r4=chipRow("Order","sort",[["new","Newest first"],["old","Oldest first"],["az","A to Z"]]);
  var count=el("span","sch-count");r4.appendChild(count);bar.appendChild(r4);
  if(search&&search.parentNode)search.parentNode.insertBefore(bar,search.nextSibling);else panel.insertBefore(bar,list);
  if(search){search.oninput=render;search.setAttribute("placeholder","Search notes, or filter them below…");}
  function render(){
    var q=search?String(search.value||"").toLowerCase().trim():"";
    var shown=rows.filter(function(r){var n=r.__n||{},k=whenOf(n.ts);
      if(q&&String(r.getAttribute("data-pv")||"").indexOf(q)<0&&String(n.text||"").toLowerCase().indexOf(q)<0)return false;
      if(F.when==="today"&&k!=="today")return false;
      if(F.when==="week"&&!(k==="today"||k==="yesterday"||k==="week"))return false;
      if(F.when==="month"&&k==="older")return false;
      if(F.when==="older"&&k!=="older")return false;
      if(F.which==="pinned"&&!n.pinned)return false;
      if(F.which==="away"&&n.pinned)return false;
      if(F.col&&n.color!==F.col)return false;
      return true;});
    var order=shown.slice().sort(function(a,b){var x=a.__n||{},y=b.__n||{};
      if(F.sort==="az")return String(a.getAttribute("data-pv")||"").localeCompare(String(b.getAttribute("data-pv")||""));
      return F.sort==="old"?(+x.ts||0)-(+y.ts||0):(+y.ts||0)-(+x.ts||0);});
    while(list.firstChild)list.removeChild(list.firstChild);
    if(!order.length){list.appendChild(el("div","sch-none","No note matches. Clear the search or choose Any time and All."));}
    else if(F.sort==="az"){order.forEach(function(r){list.appendChild(r);});}
    else{var groups={};order.forEach(function(r){var k=whenOf((r.__n||{}).ts);(groups[k]=groups[k]||[]).push(r);});
      var secs=F.sort==="old"?SEC.slice().reverse():SEC;
      secs.forEach(function(s){var g=groups[s[0]];if(!g)return;list.appendChild(el("div","sch-sec",s[1]));g.forEach(function(r){list.appendChild(r);});});}
    count.textContent=order.length===rows.length?(rows.length+(rows.length===1?" note":" notes")):(order.length+" of "+rows.length);
  }
  render();
}
/* every time Schedae opens, however it is opened (its key, the side key, a note's Notes list) */
try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var a=ms[i].addedNodes;for(var j=0;j<a.length;j++){var n=a[j];if(n.nodeType!==1)continue;
  var p=n.id==="schedaePanel"?n:(n.querySelector&&n.querySelector("#schedaePanel"));if(p)try{enhance(p);}catch(e){}}}}).observe(document.body,{childList:true,subtree:false});}catch(e){}
window.IngSchedaeFilters={enhance:enhance,state:F};
})();
;try{window.__ingParts["p424"]="running";}catch(_){}
</script>
