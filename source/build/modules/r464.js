<style id="r464-css">
/* ============ R463 · EACH HEAD BEFORE A PLACE OF ITS OWN (Ingenium 9.04, 29 December 2026) ============
   Her list (29 December 2026): "Ingenium: own 3D landscape for every page head except Opes, Vesta, Home, Adamas"; asked how, her answer:
   "Landscape behind each": the instruments she approved stay, and each head stands before a landscape of its own, as Phaistos's heads
   stand before their cities. So each head stands before one of the Quiet Screen's places, each rendered in 3D in Blender, by Day in the
   sun and by Night with its own lights, and no two heads before the same place:
     Ingenia, the drawer of your apps          Alexandria and its library      Memoria, what Ingenium knows      Knossos
     Mentes, the turret of your models         La Citadelle on its mountain    Concordia, your models together   Tenochtitlan
     Lector, the documents of your apps        Thebes on the Nile              Vocatio, the compass of your path Angkor
     Fabrica, the tree of your versions        the elven vale and its falls    Custodia, your keys               Babylon's walls
     the Guide                                 the quiet lake                  Settings                          the starlit city
   The place is drawn behind the instrument, its sky the look's own (pale by Day, deep with stars by Night), with its reflection in the
   water; it moves a little with the pointer (the land more than the sky), and rests when the pointer does, or always when motion is held
   still. A veil of the head's own colour keeps every word on its left readable, in each look; the look changes at once with the app's. */
.hl-on{isolation:isolate}
.hl-land{position:absolute;inset:0;border-radius:inherit;overflow:hidden;pointer-events:none;z-index:-1}
.hl-land canvas{position:absolute;inset:0;width:100%;height:100%;display:block;opacity:0;transition:opacity .9s ease}
.hl-land canvas.on{opacity:1}
.hl-veil{position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:-1}
.hl-name{position:absolute;right:16px;bottom:12px;z-index:2;font:600 11px/1 var(--sans,-apple-system,sans-serif);letter-spacing:.08em;padding:5px 10px;border-radius:999px;
  color:#fff;background:rgba(20,16,30,.38);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);pointer-events:none;opacity:0;transition:opacity .6s ease}
.hl-name.on{opacity:.92}
body:not([data-theme="night"]) .hl-name{color:#1c1830;background:rgba(255,255,255,.55)}
@media (prefers-reduced-motion:reduce){.hl-land canvas{transition:none}}
</style>
<script>
(function r464(){"use strict";var W=window,D=document;
var HEADS=[
  {page:"folders",sel:"#page-folders .fd-head",place:"alexandria",name:"Alexandria"},
  /* Memoria's head is its own sky of stars (what Ingenium knows): Knossos lies under it, its sky left to the stars */
  {page:"memoria",sel:"#knHead",place:"minoan",name:"A Minoan town",sky:false,after:"canvas",hz:0.93,deg:78},
  {page:"models",sel:"#page-models .tr-head",place:"citadelle",name:"La Citadelle"},
  {page:"blend",sel:"#page-blend .bx-head",place:"tenochtitlan",name:"Tenochtitlan"},
  {page:"lector",sel:"#page-lector .skh",place:"thebes",name:"Thebes"},
  {page:"career",sel:"#page-career .skh",place:"angkor",name:"Angkor"},
  {page:"fabrica",sel:"#page-fabrica .skh",place:"vale",name:"The elven valley"},
  {page:"custodia",sel:"#cuHead",place:"babylon",name:"Babylon"},
  {page:"guide",sel:"#page-guide .skh",place:"lake",name:"The lake"},
  {page:"settings",sel:"#page-settings .skh",place:"city",name:"Velaris"}];
var PICS={},BUSY={},ON=[];
function night(){return D.body.getAttribute("data-theme")==="night";}
function still(){try{if(W.matchMedia&&W.matchMedia("(prefers-reduced-motion: reduce)").matches)return true;return D.documentElement.getAttribute("data-motion")==="still"||D.body.classList.contains("motion-still");}catch(e){return false;}}
function block(id){try{var n=D.getElementById("ing-quiet-place-"+id);if(!n)return Promise.resolve(null);
    if(n.getAttribute("data-defer")&&!(n.textContent||"").replace(/\s+/g,"")&&typeof W.ingFill==="function")return Promise.resolve(W.ingFill(n.id)).then(function(){return JSON.parse(n.textContent);},function(){return null;});
    return Promise.resolve(JSON.parse(n.textContent));}catch(e){return Promise.resolve(null);}}
function img(src){return new Promise(function(res,rej){if(!src)return res(null);var i=new Image();i.onload=function(){res(i);};i.onerror=function(){res(null);};i.src=src;});}
/* the land of a place in one look, as a picture with its own transparency (its mask), made once: by Night the land with its lights,
   by Day the land in the sun; its haze the colour of the look's horizon */
function landOf(pid,nt){var k=pid+(nt?":n":":d");if(PICS[k])return Promise.resolve(PICS[k]);if(BUSY[k])return BUSY[k];
  BUSY[k]=block(pid).then(function(L){if(!L)return null;var dayPic=!nt&&L.day?L.day:L.land;
    return Promise.all([img(dayPic),img(nt?L.lights:null),img(L.mask)]).then(function(a){var land=a[0],lights=a[1],mask=a[2];if(!land||!mask)return null;
      var w=Math.min(1800,land.naturalWidth),h=Math.round(land.naturalHeight*w/land.naturalWidth),c=D.createElement("canvas");c.width=w;c.height=h;
      var x=c.getContext("2d");x.drawImage(land,0,0,w,h);if(lights){x.globalCompositeOperation="lighter";x.drawImage(lights,0,0,w,h);x.globalCompositeOperation="source-over";}
      var m=D.createElement("canvas");m.width=w;m.height=h;var mx=m.getContext("2d");mx.drawImage(mask,0,0,w,h);
      var px=x.getImageData(0,0,w,h),mk=mx.getImageData(0,0,w,h).data,d=px.data,hz=nt?[28,26,52]:[214,220,236];
      for(var i=0;i<d.length;i+=4){var a2=mk[i]/255,g=mk[i+1]/255;d[i]=d[i]*(1-g)+hz[0]*g;d[i+1]=d[i+1]*(1-g)+hz[1]*g;d[i+2]=d[i+2]*(1-g)+hz[2]*g;d[i+3]=Math.round(255*a2);}
      x.putImageData(px,0,0);var meta=L.meta||{};var o={pic:c,el:meta.el||[12,-0.75],az:meta.az||[-40,40]};PICS[k]=o;return o;});});
  return BUSY[k];}
/* the head's own colour, read from its background, for the veil */
function headColour(h){for(var e=h;e&&e!==D.body;e=e.parentElement){var s=getComputedStyle(e),m=(s.backgroundImage||"").match(/rgba?\([^)]*\)/),c=m?m[0]:s.backgroundColor,v=(c.match(/[\d.]+/g)||[]).map(Number);
    if(v.length>=3&&(v.length<4||v[3]>0.5))return v.slice(0,3);}return night()?[26,21,38]:[250,248,252];}
function veil(o){if(!o.veil)return;var c=headColour(o.head),r=c[0],g=c[1],b=c[2],a=function(x){return "rgba("+r+","+g+","+b+","+x+")";};
  o.veil.style.background="linear-gradient(90deg,"+a(.94)+" 0%,"+a(.86)+" 30%,"+a(.45)+" 52%,"+a(0)+" 72%),linear-gradient(180deg,"+a(.22)+" 0%,"+a(0)+" 30%)";}
function stars(x,w,hz,seed){var s=seed||7;function R(){s=(s*9301+49297)%233280;return s/233280;}x.fillStyle="#fff";for(var i=0;i<140;i++){var sx=R()*w,sy=R()*hz*0.92,r=R()<0.1?1.3:0.7;x.globalAlpha=0.35+R()*0.55;x.beginPath();x.arc(sx,sy,r,0,6.283);x.fill();}x.globalAlpha=1;}
function draw(o){var L=o.L;if(!L)return;var cv=o.cv,r=o.head.getBoundingClientRect(),dpr=Math.min(2,W.devicePixelRatio||1),w=Math.max(1,Math.round(r.width*dpr)),h=Math.max(1,Math.round(r.height*dpr));
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}var x=cv.getContext("2d"),nt=o.nt,hz=Math.round(h*(o.hz||0.74)),sx=o.px||0,sy=o.py||0;
  var sky=x.createLinearGradient(0,0,0,hz);if(nt){sky.addColorStop(0,"#07061a");sky.addColorStop(0.6,"#14123a");sky.addColorStop(1,"#2a2452");}else{sky.addColorStop(0,"#bfd3ee");sky.addColorStop(0.65,"#dfe8f5");sky.addColorStop(1,"#eef0f7");}
  x.clearRect(0,0,w,h);
  if(o.sky!==false){x.fillStyle=sky;x.fillRect(0,0,w,h);if(nt)stars(x,w,hz,o.seed);}
  var water=x.createLinearGradient(0,hz,0,h);if(nt){water.addColorStop(0,o.sky===false?"rgba(29,26,62,.85)":"#1d1a3e");water.addColorStop(1,"#0a0918");}else{water.addColorStop(0,o.sky===false?"rgba(201,214,232,.85)":"#c9d6e8");water.addColorStop(1,"#9fb3cf");}
  x.fillStyle=water;x.fillRect(0,hz,w,h-hz);
  var P=L.pic,deg=o.deg||48,ppd=w/deg,azc=(L.az[0]+L.az[1])/2+sx*3,srcPpd=P.width/(L.az[1]-L.az[0]),sw=deg*srcPpd,sxx=(azc-deg/2-L.az[0])*srcPpd;
  var top=L.el[0],bot=L.el[1],dh=(top-bot)*ppd,dy=hz-top*ppd+sy*6;
  x.drawImage(P,sxx,0,sw,P.height,0,dy,w,dh);
  /* its reflection in the water, softer and fading */
  x.save();x.globalAlpha=nt?0.34:0.28;x.translate(0,2*hz+sy*6);x.scale(1,-1);x.drawImage(P,sxx,0,sw,P.height,0,dy-sy*6,w,dh);x.restore();
  var f=x.createLinearGradient(0,hz,0,h);f.addColorStop(0,nt?"rgba(10,9,24,0)":"rgba(160,179,207,0)");f.addColorStop(0.7,nt?"rgba(10,9,24,.75)":"rgba(160,179,207,.7)");x.fillStyle=f;x.fillRect(0,hz,w,h-hz);
  /* a head whose words reach down to its foot (Memoria): its place fades in from the left, leaving the words their own ground */
  if(o.sky===false){x.save();x.globalCompositeOperation="destination-in";var fl=x.createLinearGradient(0,0,w,0);fl.addColorStop(0,"rgba(0,0,0,0)");fl.addColorStop(0.34,"rgba(0,0,0,0)");fl.addColorStop(0.58,"rgba(0,0,0,1)");x.fillStyle=fl;x.fillRect(0,0,w,h);x.restore();}
  cv.classList.add("on");if(o.tag)o.tag.classList.add("on");}
function lookOf(o){var nt=night();if(o.nt===nt&&o.L)return;o.nt=nt;veil(o);landOf(o.place,nt).then(function(L){if(!L||o.nt!==nt)return;o.L=L;draw(o);});}
function mount(spec){var h=D.querySelector(spec.sel);if(!h||h.__hl)return null;var r=h.getBoundingClientRect();if(r.width<500||r.height<200)return null;
  if(getComputedStyle(h).position==="static")h.style.position="relative";if(spec.sky!==false)h.classList.add("hl-on");
  var land=D.createElement("div");land.className="hl-land";land.setAttribute("aria-hidden","true");var cv=D.createElement("canvas");land.appendChild(cv);
  var ve=D.createElement("div");ve.className="hl-veil";ve.setAttribute("aria-hidden","true");
  if(spec.sky===false){var at=spec.after?h.querySelector(":scope > "+spec.after):null;land.style.zIndex="0";h.insertBefore(land,at?at.nextSibling:h.firstChild);}
  else{h.insertBefore(ve,h.firstChild);h.insertBefore(land,h.firstChild);}
  var tag=D.createElement("div");tag.className="hl-name";tag.setAttribute("aria-hidden","true");tag.textContent=spec.name;h.appendChild(tag);
  var o={head:h,cv:cv,veil:spec.sky===false?null:ve,tag:tag,place:spec.place,page:spec.page,sky:spec.sky,hz:spec.hz,deg:spec.deg,nt:null,L:null,px:0,py:0,tx:0,ty:0,raf:0,seed:spec.place.length*131+7};h.__hl=o;ON.push(o);
  h.addEventListener("pointermove",function(e){if(still())return;var b=h.getBoundingClientRect();o.tx=((e.clientX-b.left)/b.width-0.5);o.ty=((e.clientY-b.top)/b.height-0.5);ease(o);},{passive:true});
  h.addEventListener("pointerleave",function(){o.tx=0;o.ty=0;ease(o);},{passive:true});
  lookOf(o);return o;}
function ease(o){if(o.raf)return;(function step(){o.raf=0;var dx=o.tx-o.px,dy=o.ty-o.py;o.px+=dx*0.12;o.py+=dy*0.12;draw(o);if(Math.abs(dx)>0.002||Math.abs(dy)>0.002)o.raf=requestAnimationFrame(step);})();}
function scan(){HEADS.forEach(function(s){var sec=D.getElementById("page-"+s.page);if(sec&&sec.classList.contains("active"))mount(s);});
  ON.forEach(function(o){if(o.head.isConnected){var sec=o.head.closest(".section");if(!sec||sec.classList.contains("active"))lookOf(o);}});}
/* the look follows the app's at once; a head drawn again when its page is shown, or when it changes size */
new MutationObserver(function(){ON.forEach(function(o){if(o.head.isConnected)lookOf(o);});}).observe(D.body,{attributes:true,attributeFilter:["data-theme","data-palette"]});
var RT=0;W.addEventListener("resize",function(){clearTimeout(RT);RT=setTimeout(function(){ON.forEach(function(o){if(o.L)draw(o);});},120);});
(function hook(){if(typeof W.go==="function"&&!W.go.__r464){var og=W.go;W.go=function(){var r=og.apply(this,arguments);setTimeout(scan,60);setTimeout(scan,900);return r;};W.go.__r464=1;}else if(!W.go)setTimeout(hook,400);})();
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(scan,800);});else setTimeout(scan,800);
W.IngHeadLands={heads:HEADS,scan:scan,state:function(){return ON.map(function(o){return {page:o.page,place:o.place,night:o.nt,drawn:!!o.L,connected:o.head.isConnected};});}};
})();
</script>
