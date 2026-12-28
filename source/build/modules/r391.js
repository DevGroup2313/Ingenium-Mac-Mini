<script>try{(window.__ingParts=window.__ingParts||{})["p391"]="started";}catch(_){}
/* ============ R391 · COOL RUNNING: A CEILING ON FRAMES AND ON PIXELS, FOR EVERY SCENE (Ingenium 7.89, 25 November 2026) ============
   Her words (25 November 2026): "Please make sure that you account for my devices when building the new 3D visuals. I don't want it to
   drain my devices and overheat them and have the fan running high ... I had the same issue with Adamas' 3D diamond and the rest of the
   headers' animations overheating my devices and also slowing down the entire app and lagging everything. I want it fixed in any new 3D
   design and animation so this issue does not happen again. I want this to be made standard and added as a rule for all of my apps."
   Found: r310 and r324 already rest every scene 30 seconds after the last touch (12 on a phone) and when Ingenium is not the window in
   use. What they left: while she works, each scene asks for a frame at every refresh of the screen, 120 a second on a MacBook's 120 Hz
   screen, and each scene draws at the screen's full Retina sharpness (two pixels for each point, four times the pixels).
   Now, for every scene, present and future, with no scene changed:
   - frames: requestAnimationFrame is answered at most 30 times a second (every scene and every moving part asks through it); each
     callback still receives the true time, so nothing runs faster or slower, only less often;
   - pixels: a scene's canvas reads the device's pixel ratio to size itself; it now reads at most 1.25 (a Retina screen's 2 drew 2.56
     times the pixels); the page's text, pictures and keys keep the screen's full sharpness, as the browser draws those itself;
   - IngCool.on() is the rule's switch, kept with her settings (state.cool, on unless she turns it off), so any future scene can read
     IngCool.fps and IngCool.ratio. Minimal motion and r324's rest are unchanged. */
(function r391(){"use strict";
if(window.IngCool)return;var W=window;
var FPS=30,RATIO=1.25,on=true;try{var s=JSON.parse(localStorage.getItem("ingenium_cool")||"null");if(s&&s.off)on=false;}catch(e){}
/* pixels: what scenes read to size their canvases (the browser's own drawing is not affected) */
try{var d0=Object.getOwnPropertyDescriptor(W,"devicePixelRatio")||Object.getOwnPropertyDescriptor(Object.getPrototypeOf(W),"devicePixelRatio");
  var real=function(){try{return d0&&d0.get?d0.get.call(W):1;}catch(e){return 1;}};
  Object.defineProperty(W,"devicePixelRatio",{configurable:true,get:function(){var r=real();return on?Math.min(r,RATIO):r;}});W.__ingRealRatio=real;}catch(e){}
/* frames: one shared wake, at most FPS a second, each callback given the true time */
/* 8.45 (her words, 9 December 2026, of Phaistos's Home: "The home page header card is motionless and does not look 3D AT ALL. THE PICTURE
   DOES NOT MOVE"; her Mac's About said "The fire's loop: not started yet": the head's loop asked for its first frame, the answer never
   came, and it waited for it for ever, so the water, the sky, the tripod and the fire were each drawn once and held). What this shared
   wake left open, and now closes:
   - its numbers began at 1, as the browser's own frame numbers and its timers' numbers do, so a cancel given one of those (a number
     taken before this part loaded, or a timer's) struck whichever waiting frame had the same number, and the scene that asked for it
     waited for ever. Its numbers now begin at 100,000,000, far above any the browser gives in a session, and a smaller number is the
     browser's own and goes to the browser's own cancel;
   - a frame the screen did not answer was waited for for ever (Safari's engine, which runs the Mac apps, can hold a frame where
     Chromium, in which the checks ran, does not). Now a frame the screen has not answered within half a second, while the window is
     shown, is given by a timer; after two such, timers give the frames (at the same ceiling) until the screen answers again, and it is
     asked again every five seconds. Nothing is given while the window is hidden, as before;
   - a time that goes back (a clock started again) no longer holds the frames until the old time is reached again.
   IngCool.frames() says where the frames come from, for About's "What is running". */
var nRAF=W.requestAnimationFrame?W.requestAnimationFrame.bind(W):null,nCAF=W.cancelAnimationFrame?W.cancelAnimationFrame.bind(W):null;
var FR={mode:"screen",screen:0,timer:0,late:0};
if(nRAF){var D=W.document,BASE=100000000,Q=[],ids=BASE,pending=0,seq=0,last=0,gap=1000/FPS,guard=0,lateRun=0,probeAt=0;
  function now(){try{return W.performance.now();}catch(e){return Date.now();}}
  function hid(){try{return !!D.hidden;}catch(e){return false;}}
  function flush(t){pending=0;if(typeof t!=="number"||!(t>=0))t=now();if(t<last)last=t-gap;if(on&&t-last<gap-2){ask();return;}last=t;var run=Q;Q=[];for(var i=0;i<run.length;i++){var c=run[i];if(c.dead)continue;try{c.f(t);}catch(e){setTimeout(function(){throw e;},0);}}}
  function ask(){if(pending||!Q.length)return;var my=++seq;pending=my;
    if(FR.mode==="timer"){setTimeout(function(){if(pending!==my)return;if(hid()){pending=0;return;}FR.timer++;flush(now());},Math.max(8,gap-(now()-last)));
      if(Date.now()-probeAt>5000){probeAt=Date.now();try{nRAF(function(){FR.mode="screen";lateRun=0;});}catch(e){}}return;}
    nRAF(function(ts){if(pending!==my){lateRun=0;return;}FR.screen++;lateRun=0;flush(ts);});arm(my);}
  /* the frame asked for (my) not answered by the screen within half a second while the window is shown: a timer gives it */
  /* a guard that itself fired late found the page busy, not the screen silent: its frame is given, but only a guard on time counts
     towards giving every frame by a timer (so a slow computer at work is not taken for a screen that stopped) */
  function arm(my){clearTimeout(guard);var at=now();guard=setTimeout(function(){guard=0;if(pending!==my||hid())return;FR.late++;if(now()-at-500<150&&++lateRun>=2){FR.mode="timer";probeAt=Date.now();}pending=0;FR.timer++;flush(now());},500);}
  /* shown again: a frame still waiting is watched again (the screen may have dropped it while hidden), or one is asked for */
  try{D.addEventListener("visibilitychange",function(){if(hid())return;if(pending&&FR.mode==="screen")arm(pending);else if(!pending&&Q.length)ask();});}catch(e){}
  W.requestAnimationFrame=function(f){var c={id:++ids,f:f,dead:false};Q.push(c);ask();return c.id;};
  W.cancelAnimationFrame=function(id){if(typeof id==="number"&&id>BASE){for(var i=0;i<Q.length;i++)if(Q[i].id===id){Q[i].dead=true;break;}return;}if(nCAF)try{nCAF(id);}catch(e){}};}
/* the scenes that sized themselves before this part loaded size themselves again, at the new ceiling */
try{setTimeout(function(){try{W.dispatchEvent(new Event("resize"));}catch(e){}},1500);}catch(e){}
W.IngCool={fps:FPS,ratio:RATIO,frames:function(){return {mode:FR.mode,screen:FR.screen,timer:FR.timer,late:FR.late};},on:function(){return on;},set:function(v){on=!!v;try{localStorage.setItem("ingenium_cool",JSON.stringify({off:!on}));}catch(e){}return on;}};
})();
;try{window.__ingParts["p391"]="running";}catch(_){}
</script>
