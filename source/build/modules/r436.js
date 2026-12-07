<script>
/* ============ R436 · THE SOUNDS REST WHEN THEY ARE SILENT (Ingenium 8.39, 7 December 2026) ============
   Her words (7 December 2026): "As soon as I opened Ingenium, it started lagging and freezing inside of the app even when I am typing
   and my macbook's fan is just on full blast ... I want you to investigate the cause of this issue all over the app and fix it at the
   root so that Ingenium no longer overheats any of my devices".
   Found: the page's sound engine (fdAudioCtx: the keys, the cards, the pages, the notices and the Clepsydra's chime, modules/r176.js)
   was woken at the first touch of a key and never put to rest, so the computer's sound device ran, in silence, for as long as Ingenium
   was open. The sounds of nature (modules/r295.js) and the turret's keys (modules/r304.js) kept their own engines running the same way
   after their last sound. Now an engine rests once it has made no sound for eight seconds and nothing has been touched, and it wakes
   when the pointer moves or a key is pressed, before the next sound is asked for (each engine also wakes itself before it sounds, as
   before). A sound that loops (a place of nature) keeps its engine awake until it stops. An engine that listens to the microphone
   (Scriba, the voice notes: modules/r254.js and r383.js) is never put to rest. Nothing is heard differently. ============ */
(function(){try{
  var W=window,D=document;if(W.__r436)return;W.__r436=1;
  var N=W.AudioContext||W.webkitAudioContext;if(typeof N!=="function")return;
  var REST=8000,ALL=[],timer=0,lastTouch=Date.now(),lastMove=0;
  function now(){return Date.now();}
  /* each engine made from here on is watched; the page asks for engines only when a sound is first wanted */
  function watch(c){var w={c:c,until:0,loops:0,listens:false,rested:false};ALL.push(w);
    function noted(){w.until=Math.max(w.until,now()+2500);w.rested=false;soon();}
    ["createOscillator","createConstantSource"].forEach(function(k){var f=c[k];if(typeof f!=="function")return;
      c[k]=function(){var n=f.apply(c,arguments);noted();return n;};});
    var fb=c.createBufferSource;if(typeof fb==="function")c.createBufferSource=function(){var n=fb.apply(c,arguments);noted();
      var st=n.start;n.start=function(){if(n.loop&&!n.__r436){n.__r436=1;w.loops++;var off=function(){if(n.__r436===1){n.__r436=2;w.loops=Math.max(0,w.loops-1);soon();}};
          try{n.addEventListener("ended",off);}catch(e){}}
        noted();return st.apply(n,arguments);};
      return n;};
    ["createMediaStreamSource","createMediaElementSource","createScriptProcessor","createMediaStreamDestination"].forEach(function(k){var f=c[k];if(typeof f!=="function")return;
      c[k]=function(){w.listens=true;return f.apply(c,arguments);};});
    return w;}
  function Resting(){var c=arguments.length?new N(arguments[0]):new N();try{watch(c);}catch(e){}return c;}
  Resting.prototype=N.prototype;try{Object.setPrototypeOf(Resting,N);}catch(e){}
  W.AudioContext=Resting;if(W.webkitAudioContext)W.webkitAudioContext=Resting;
  /* the page's own engine, if it was made before this script ran */
  try{if(W.__fdAC&&typeof W.__fdAC.suspend==="function")watch(W.__fdAC);}catch(e){}

  function soon(){if(timer)return;timer=setTimeout(check,REST+200);}
  function check(){timer=0;var t=now(),wait=0;
    ALL.forEach(function(w){var c=w.c;if(w.listens||w.loops>0||!c||c.state!=="running")return;
      var free=Math.max(w.until,lastTouch)+REST;
      if(D.hidden)free=Math.max(w.until,t-REST)+REST;  /* the window hidden: rest as soon as the last sound has ended */
      if(t>=free){try{var p=c.suspend();w.rested=true;if(p&&p.catch)p.catch(function(){w.rested=false;});}catch(e){}}
      else wait=Math.max(wait,free-t);});
    if(wait>0)timer=setTimeout(check,wait+200);}
  /* waking: before the sound is asked for, as the pointer arrives or a key goes down (each engine also wakes itself as it sounds) */
  function wake(){ALL.forEach(function(w){if(!w.rested||w.listens)return;var c=w.c;if(!c||c.state!=="suspended")return;
    w.rested=false;try{var p=c.resume();if(p&&p.catch)p.catch(function(){});}catch(e){}});}
  function touched(){lastTouch=now();wake();soon();}
  function moved(){var t=now();if(t-lastMove<250)return;lastMove=t;touched();}
  ["pointerdown","keydown","touchstart","wheel"].forEach(function(t){try{W.addEventListener(t,touched,{capture:true,passive:true});}catch(e){}});
  try{W.addEventListener("pointermove",moved,{capture:true,passive:true});}catch(e){}
  D.addEventListener("visibilitychange",function(){if(D.hidden){if(timer){clearTimeout(timer);timer=0;}timer=setTimeout(check,1200);}});
  W.IngSoundRest={engines:function(){return ALL.map(function(w){return {state:w.c&&w.c.state,rested:w.rested,loops:w.loops,listens:w.listens};});},check:check};
}catch(e){}})();
</script>
