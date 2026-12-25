/* 8.88 · IngGate: ONE REST RULE FOR EVERY TIMER (the heat, at its root). The owner's words (3 December 2026): "I think that Phaistos
   or Ingenium might be overheating my devices again, please find the issue and fix it at the root so that it doesn't happen again".
   Measured on 8.86's master page left alone (rig census, after four and a half quiet minutes): the page woke about 45 times a second
   at rest, from some sixty timers that each look at the page every half second to two seconds for ever, in many modules; each fix
   until 8.87 reached one of them (the sticky notes, the frames, the marks), and the rest went on. This is the first script of the
   page, before any of them is set, so it reaches them all, and every one written later:
   - while the page is in use nothing changes: each timer runs on the browser's own clock, as it was given;
   - while the page rests (IngStill, r324, tells it) or is hidden, every repeating timer under a minute that is not kept runs once,
     leaves its own clock, and one shared clock runs them all, once every 30 seconds: one wake in 30 seconds for all of them, so what
     they look after (a greeting at a new hour, a card that changed) is still put right at rest, a little later;
   - at the first touch each goes back to its own clock at once;
   - kept, never touched: a timer whose function is marked IngGate.keep(fn) before it is set (the clocks that keep time, the idle
     lock, work in progress shown as it goes, messages between Ingenium's windows), and any timer of a minute or more;
   - IngGate.later(fn, ms), for a look that sets itself again and again until something appears (Fabrica, a menu): a timeout while
     the page is in use; while it rests or is hidden, it waits for the shared clock or the first touch.
   Ids are the gate's own, in a range of their own, and clearInterval or clearTimeout clears them as before. */
(function () {
  "use strict";
  var W = window; if (W.IngGate) return;
  var nSI = W.setInterval, nCI = W.clearInterval, nST = W.setTimeout, nCT = W.clearTimeout;
  var REG = {}, N = 0, VBASE = 1073741824, REST = false, ASLEEP = false, TICK = 0, LONG = 60000, EVERY = 30000, TICKS = 0, WAIT = [];
  var KS = (typeof WeakSet === "function") ? new WeakSet() : null, KL = [];
  function kept(fn) { return KS ? KS.has(fn) : KL.indexOf(fn) >= 0; }
  function hidden() { try { return !!document.hidden; } catch (e) { return false; } }
  function held(e) { return !e.keep && e.ms < LONG; }
  function call(fn, args) { try { fn.apply(W, args || []); } catch (x) { try { if (W.reportError) W.reportError(x); else if (W.console) console.error(x); } catch (_) {} } }
  function start(e) { e.nid = nSI.apply(W, [e.fn, e.ms].concat(e.args)); }
  function needTick() { if (WAIT.length) return true; for (var id in REG) { if (!REG[id].nid) return true; } return false; }
  function ensureTick() { if (!TICK) TICK = nSI(tickAll, EVERY); }
  function trim() { if (TICK && !needTick()) { nCI(TICK); TICK = 0; } }
  function flush() { var w = WAIT; WAIT = []; for (var i = 0; i < w.length; i++) call(w[i]); }
  function runHeld() { var ids = Object.keys(REG); for (var i = 0; i < ids.length; i++) { var e = REG[ids[i]]; if (e && !e.nid) call(e.fn, e.args); } }
  function tickAll() { TICKS++; flush(); runHeld(); trim(); }
  /* each held timer runs once as rest begins, so that whatever looks for the rest (a mark, a light to dim) sees it at once */
  function sleep() { for (var id in REG) { var e = REG[id]; if (held(e) && e.nid) { nCI(e.nid); e.nid = 0; } } if (needTick()) { ensureTick(); nST(function () { if (ASLEEP) runHeld(); }, 0); } }
  function wake() { if (TICK) { nCI(TICK); TICK = 0; } for (var id in REG) { var e = REG[id]; if (!e.nid) start(e); } if (WAIT.length) nST(flush, 0); }
  function apply() { var a = REST || hidden(); if (a === ASLEEP) return; ASLEEP = a; if (a) sleep(); else wake(); }
  W.setInterval = function (fn, ms) {
    if (typeof fn !== "function") return nSI.apply(W, arguments);
    var e = { fn: fn, ms: Math.max(0, +ms || 0), args: [].slice.call(arguments, 2), keep: kept(fn), nid: 0 }, id = VBASE + (++N);
    REG[id] = e;
    if (ASLEEP && held(e)) ensureTick(); else start(e);
    return id;
  };
  function drop(id) {
    var n = +id; if (!(n > VBASE)) return false;
    var e = REG[n]; if (!e) return false;
    if (e.nid) nCI(e.nid); delete REG[n]; trim();
    return true;
  }
  W.clearInterval = function (id) { if (!drop(id)) return nCI.apply(W, arguments); };
  W.clearTimeout = function (id) { if (!drop(id)) return nCT.apply(W, arguments); };
  try { document.addEventListener("visibilitychange", apply); } catch (e) {}
  W.addEventListener("ing-wake", function () { REST = false; apply(); });
  W.IngGate = {
    version: 1, period: EVERY, long: LONG,
    /* r324 calls this when rest begins and ends */
    rest: function (on) { REST = !!on; apply(); },
    /* a timer that must keep its own clock at rest: setInterval(IngGate.keep(fn), ms) */
    keep: function (fn) { if (typeof fn === "function") { if (KS) KS.add(fn); else KL.push(fn); } return fn; },
    /* the same in one step, written where setInterval stood: (window.IngGate?IngGate.every:setInterval)(fn, ms) */
    every: function (fn) { W.IngGate.keep(fn); return W.setInterval.apply(W, arguments); },
    /* a look set again until something appears: (window.IngGate?IngGate.later:setTimeout)(fn, ms) */
    later: function (fn, ms) {
      if (typeof fn !== "function") return 0;
      if (!ASLEEP) return nST(fn, ms);
      if (WAIT.indexOf(fn) < 0) WAIT.push(fn);
      ensureTick(); return 0;
    },
    state: function () { var n = 0, h = 0, k = 0; for (var id in REG) { n++; if (!REG[id].nid) h++; if (REG[id].keep) k++; } return { asleep: ASLEEP, intervals: n, held: h, kept: k, waiting: WAIT.length, ticks: TICKS }; }
  };
})();
