<script>try{(window.__ingParts=window.__ingParts||{})["p423"]="started";}catch(_){}
/* ============ R423 · NATURE SOUNDS: CAMBRIDGE WINTER NIGHTS, HER OWN RECORDING (Ingenium 8.18, 29 November 2026) ============
   Her words (29 November 2026): "I want you to add the following nature sound that I recorded myself and I want you to clean the audio
   and refine it so that it sounds even better, there is a sniffle in the middle of the audio that I want you to remove from the sound so
   that it does not ruin the entire audio and then I want you to add it to the nature sounds system inside of Ingenium and I want you to
   call the new sound "Cambridge winter nights" or something to that tune since it was recorded in Cambridge, England, it is the sound of
   the strong afternoon winter wind against the last of the autumn leaves and the rest of nature on a dark gloomy November afternoon."
   The recording (57.6 seconds, one channel) was cleaned before it came here (source/build/nature/README.md says how): the sniffle, at 23.9
   to 24.3 seconds, replaced by wind from the same recording with its tone matched to the wind on either side; the tap that started the
   recording taken off the front; the microphone's own rumble below about 45 Hz eased; nothing else changed. It is kept as an MP3 (128
   kbps, one channel, no tags), written in by build_page.py in the master edition alone (her rule: the other editions carry nothing of
   hers), so without it this part does nothing.
   In the page: decoded once; its first and last 80 ms let go (where an MP3 keeps its short silences); its last three seconds folded into
   its first at equal power, so it loops without a seam; widened gently into two channels (a mid-side spread, the side made by a short
   decorrelating filter with no bass in it, so the two channels sum back to the very recording); and set to the same calm loudness as
   every place (r295's finish). It sits in Winter, after Night woods. r295's player waits for a place made this way (make.__async). */
(function(){"use strict";
var W=window;if(W.__r423)return;W.__r423=1;
var DATA=/*ING_CAMBRIDGE*/"";
if(!DATA){try{W.__ingParts["p423"]="none";}catch(_){}return;}
var KEY="cambridge";
function bytes(){var s=atob(DATA),n=s.length,u=new Uint8Array(n);for(var i=0;i<n;i++)u[i]=s.charCodeAt(i);return u.buffer;}
function defs(K){
  function shape(ab,done){
    var d=ab.getChannelData(0),sr=ab.sampleRate,cut=Math.floor(sr*0.08),x=d.subarray(cut,d.length-cut),n=x.length,F=Math.floor(sr*3),m=n-F,k,i;
    if(m<sr*10)return done(null);
    /* the loop: the end folded into the start at equal power (the two are seconds apart, so their powers add) */
    var M=new Float32Array(m);for(k=0;k<m;k++)M[k]=x[k];
    for(k=0;k<F;k++){var a=Math.PI/2*k/F;M[k]=x[k]*Math.sin(a)+x[m+k]*Math.cos(a);}
    /* the side: the mid through 24 taps spread over 24 ms, random signs fading away, their sum taken to nothing (no bass in the side),
       read round the loop so the seam stays closed */
    var r=K.rnd(4423),len=Math.floor(sr*0.024),N=24,P=[],G=[],mean=0,e=0;
    for(i=0;i<N;i++){P.push(Math.floor((i+r())*len/N));G.push((r()<0.5?-1:1)*Math.exp(-2.5*P[i]/len));mean+=G[i]/N;}
    for(i=0;i<N;i++){G[i]-=mean;e+=G[i]*G[i];}
    var g=0.30/Math.sqrt(e||1);for(i=0;i<N;i++)G[i]*=g;
    var B={sr:sr,n:m,L:new Float32Array(m),R:new Float32Array(m)};
    for(k=0;k<m;k++){var s=0;for(i=0;i<N;i++){var j=k-P[i];if(j<0)j+=m;s+=M[j]*G[i];}B.L[k]=M[k]+s;B.R[k]=M[k]-s;}
    done(K.finish(B,0,-1));}
  function make(done){
    var O=W.OfflineAudioContext||W.webkitOfflineAudioContext,sr=K.mk(0).sr;if(!O)return done(null);
    var oc;try{oc=new O(1,1,sr);}catch(e){return done(null);}
    var said=false,ok=function(ab){if(said)return;said=true;try{shape(ab,done);}catch(e){W.__natureErr=String(e);done(null);}},no=function(e){if(said)return;said=true;W.__natureErr="cambridge: "+String(e&&e.message||e);done(null);};
    try{var p=oc.decodeAudioData(bytes(),ok,no);if(p&&p.then)p.then(ok,no);}catch(e){no(e);}}
  make.__async=true;
  return [{k:KEY,name:"Cambridge winter nights",desc:"Your own recording in Cambridge: a strong winter wind in the last autumn leaves, on a dark November afternoon",group:"winter",make:make}];}
var ICONS={cambridge:'<path d="M3 10h9.5a2.8 2.8 0 1 0-2.8-2.8"/><path d="M3 14.5h13a2.8 2.8 0 1 1-2.8 2.8"/><path d="M15.2 3.4c2.9.1 5.2 2.3 5.4 5.3-3-.2-5.2-2.4-5.4-5.3z"/><path d="M15.2 3.4l3.1 3.1"/>'};
var tries=0;
function go(){var ok=W.IngNature&&typeof IngNature.extend==="function"&&typeof IngNature.places==="function"&&W.__r411;
  if(ok){try{ok=IngNature.places().indexOf("nightwoods")>=0;}catch(e){ok=false;}}
  if(!ok){if(++tries<200)setTimeout(go,250);return;}
  if(IngNature.places().indexOf(KEY)<0)IngNature.extend({places:defs,icons:ICONS});
  try{W.__ingParts["p423"]="running";}catch(_){}}
go();
})();
</script>
