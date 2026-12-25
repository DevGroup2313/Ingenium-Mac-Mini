// Ingenium 8.88 (heat, at its root): the page wakes rarely at rest. The owner's words (3 December 2026): "I think that Phaistos or
// Ingenium might be overheating my devices again, please find the issue and fix it at the root so that it doesn't happen again".
// 8.86's master page, left alone, woke about 45 times a second (rig census, after four and a half quiet minutes): some sixty timers, in
// many modules, each looking at the page every half second to two seconds for ever. 8.88 puts one rest rule over every timer (IngGate,
// build/boot/gate.js, the page's first script). This checks it in two parts:
//   A. the gate's own rules, on a page of its own (its shared clock made 1.5 s for the check): timers held at rest and run together,
//      kept timers and timers of a minute or more untouched, a look set again (later) waiting at rest, each held timer run once as rest
//      begins, every timer back on its own clock at the first touch, ids cleared as before;
//   B. the page itself, served: the gate is its first script; at rest (IngStill.now(), the rest that comes after 30 s without a touch
//      on a computer, 12 s on a phone) the page's timers, timeouts and frames together wake it at most 1.5 times a second, counted for
//      30 s; Clepsydra keeps time at rest and the clock in the top bar keeps turning; at a touch every held timer is back at once.
// 8.89: the budget counts Clepsydra's own second hand apart. Clepsydra runs during the count, and its tick (once a second, kept at rest
//      because it shows the time passing and turns the clock in the top bar) is itself one wake a second; 8.88's budget of 1.5 a second
//      for everything together was set before that was measured. Now: Clepsydra's tick at most once a second (no more ticks than the
//      seconds it counts down), and everything else together at most once a second. 8.88's master page at its release: 431 wakes in 30
//      s, 401 of them not Clepsydra's (two half-second waits of r246 and r126 for a part of the page not yet open, and watchers of
//      the page set off by Clepsydra's own writing each second); 8.89: 51, 21 of them not Clepsydra's.
//   node rig/t_888_rest_wakes.js <page url> [out folder]
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs'); const path = require('path');
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 1200))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
const BUDGET = 1.0, CLEP_KEY = 'interval 1000ms start @', COUNT_S = 30;
(async () => {
  const [URL_, OUT] = process.argv.slice(2); if (OUT) fs.mkdirSync(OUT, { recursive: true });
  const b = await pw.chromium.launch();
  // ---------- A. the gate's own rules ----------
  {
    const src = fs.readFileSync(path.join(__dirname, '..', 'build', 'boot', 'gate.js'), 'utf8');
    const gate = src.replace('EVERY = 30000', 'EVERY = 1500');
    ok(gate !== src, 'A. the gate\'s shared clock is 30 s (made 1.5 s for this check)');
    const p = await (await b.newContext()).newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.setContent('<!doctype html><meta charset="utf-8"><script>' + gate + '</script><body>gate</body>');
    await p.evaluate(() => {
      window.C = { plain: 0, kept: 0, every: 0, long: 0, args: null, self: null, waits: 0, gone: 0 };
      window.idPlain = setInterval(function (a, b) { C.plain++; C.args = [a, b]; C.self = this === window; }, 100, 'x', 2);
      window.idKept = setInterval(IngGate.keep(function () { C.kept++; }), 100);
      window.idEvery = IngGate.every(function () { C.every++; }, 100);
      window.idLong = setInterval(function () { C.long++; }, 60000);
      window.idGone = setInterval(function () { C.gone++; }, 100);
    });
    await sleep(1050);
    let c = await p.evaluate(() => JSON.parse(JSON.stringify(C)));
    ok(c.plain >= 8 && c.kept >= 8 && c.every >= 8, 'A. in use every timer runs on its own clock', c);
    ok(c.args && c.args[0] === 'x' && c.args[1] === 2 && c.self === true, 'A. the arguments and "this" reach the timer as before', c);
    const ids = await p.evaluate(() => [idPlain, typeof idPlain]);
    ok(ids[0] > 1073741824 && ids[1] === 'number', 'A. the ids are numbers, in the gate\'s own range', ids);
    await p.evaluate(() => clearInterval(String(idGone))); const g0 = await p.evaluate(() => C.gone); await sleep(400);
    ok((await p.evaluate(() => C.gone)) === g0, 'A. clearInterval with the id given as text clears it');
    await p.evaluate(() => { C.plain = 0; C.kept = 0; C.every = 0; IngGate.rest(true); }); await sleep(60);
    let s = await p.evaluate(() => IngGate.state());
    ok(s.asleep === true && s.held === 1 && s.kept === 2 && s.intervals === 4, 'A. at rest the plain timer under a minute is held; the kept ones and the one of a minute are not', s);
    ok((await p.evaluate(() => C.plain)) === 1, 'A. a held timer runs once as rest begins');
    await sleep(1000); c = await p.evaluate(() => JSON.parse(JSON.stringify(C)));
    ok(c.plain === 1 && c.kept >= 8 && c.every >= 8, 'A. at rest a held timer waits for the shared clock; kept timers keep their own', c);
    await sleep(700); c = await p.evaluate(() => JSON.parse(JSON.stringify(C)));
    ok(c.plain === 2, 'A. the shared clock runs the held timers', c);
    await p.evaluate(() => { window.look = function () { C.waits++; if (!document.getElementById('there')) IngGate.later(look, 100); }; look(); });
    await sleep(500);
    ok((await p.evaluate(() => C.waits)) === 1 && (await p.evaluate(() => IngGate.state().waiting)) === 1, 'A. at rest a look set again (later) waits, not every 100 ms');
    await sleep(1200);
    ok((await p.evaluate(() => C.waits)) === 2, 'A. the shared clock runs the waiting look once');
    await p.evaluate(() => { C.late = 0; window.idLate = setInterval(function () { C.late++; }, 50); }); await sleep(500);
    ok((await p.evaluate(() => C.late)) === 0, 'A. a timer set at rest is held from the start');
    await p.evaluate(() => { clearInterval(idLate); clearInterval(idPlain); document.body.insertAdjacentHTML('beforeend', '<i id="there"></i>'); });
    await sleep(1700); s = await p.evaluate(() => IngGate.state());
    ok(s.held === 0 && s.waiting === 0, 'A. cleared at rest: nothing held or waiting is left', s);
    await p.evaluate(() => { C.late2 = 0; window.idL2 = setInterval(function () { C.late2++; }, 50); });
    await p.evaluate(() => window.dispatchEvent(new CustomEvent('ing-wake'))); await sleep(520);
    s = await p.evaluate(() => IngGate.state()); c = await p.evaluate(() => JSON.parse(JSON.stringify(C)));
    ok(s.asleep === false && s.held === 0 && c.late2 >= 7, 'A. at the first touch (ing-wake) every held timer is back on its own clock at once', { s, late2: c.late2 });
    await p.evaluate(() => { C.t = 0; const t = setTimeout(function () { C.t++; }, 100); clearTimeout(t); }); await sleep(250);
    ok((await p.evaluate(() => C.t)) === 0, 'A. clearTimeout still clears a timeout of the browser\'s own');
    ok(errs.length === 0, 'A. no page errors', errs);
    await p.close();
  }
  // ---------- B. the page itself ----------
  if (URL_) {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(180000);
    const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
    // the counters wrap the browser's own timers before any of the page's scripts, the gate included: each time the browser calls back
    // into the page for a timer, a timeout or a frame is one wake, counted by where it was set
    await p.addInitScript(() => {
      const ST = window.setTimeout, SI = window.setInterval, RAF = window.requestAnimationFrame, W = window;
      W.__wk = {}; W.__wkOn = false;
      const where = () => { const s = (new Error().stack || '').split('\n').slice(2); const f = s.find(x => /https?:/.test(x)) || '?';
        return f.trim().replace(/^at /, '').replace(/\(?https?:\/\/[^)\s]*?\/([^/:]+):(\d+):\d+\)?/, '@$1:$2').slice(0, 140); };
      const hit = k => { if (W.__wkOn) W.__wk[k] = (W.__wk[k] || 0) + 1; };
      W.setInterval = function (fn, ms, ...a) { if (typeof fn !== 'function') return SI(fn, ms, ...a); const k = 'interval ' + ms + 'ms ' + where();
        return SI(function () { hit(k); return fn.apply(this, arguments); }, ms, ...a); };
      W.setTimeout = function (fn, ms, ...a) { if (typeof fn !== 'function' || !W.__wkOn) return ST(fn, ms, ...a); const k = 'timeout ' + (ms | 0) + 'ms ' + where();
        return ST(function () { hit(k); return fn.apply(this, arguments); }, ms, ...a); };
      W.requestAnimationFrame = function (fn) { if (!W.__wkOn) return RAF(fn); const k = 'frame ' + where(); return RAF(function (t) { hit(k); return fn(t); }); };
    });
    await p.goto(URL_, { timeout: 600000 });
    await p.waitForFunction(() => window.__ingReady === true && window.IngStill, null, { timeout: 600000, polling: 500 });
    const first = await p.evaluate(() => { const s = document.scripts[0]; return { id: s && s.id, gate: !!window.IngGate, v: window.IngGate && IngGate.version, period: window.IngGate && IngGate.period }; });
    ok(first.id === 'ing-gate' && first.gate && first.v === 1 && first.period === 30000, 'B. the gate is the page\'s first script (a shared clock of 30 s)', first);
    // the opening's own work first (the apps Ingenium carries are checked and kept on a new profile: r120 says when it is over)
    await p.waitForFunction(() => !!window.__ingBuiltin, null, { timeout: 120000, polling: 500 }).catch(() => {});
    await p.evaluate(() => { const e = document.getElementById('introEnter'); if (e) e.click(); }); await sleep(3000);
    await p.evaluate(() => { try { go('home'); } catch (e) {} IngStill.touched(); }); await sleep(20000);
    // Clepsydra running, and the clock in the top bar counted as it turns
    const clep = await p.evaluate(() => { try { pomoStart(); } catch (e) { return { err: String(e) }; }
      try { const f = window.supClock; window.__clk = 0; window.supClock = function () { window.__clk++; return f.apply(this, arguments); }; } catch (e) {}
      return { running: !!(window.pomo && pomo.running), remaining: window.pomo ? pomo.remaining : null, t: Date.now() }; });
    // rest, as it comes after 30 s without a touch on a computer
    const out = await p.evaluate(async (secs) => {
      IngStill.now(); await new Promise(r => setTimeout(r, 2000));
      const atRest = { still: IngStill.on(), gate: IngGate.state() }; window.__wk = {}; window.__clk = 0;
      window.__wkOn = true; await new Promise(r => setTimeout(r, secs * 1000)); window.__wkOn = false;
      const top = Object.entries(window.__wk).sort((a, b) => b[1] - a[1]);
      return { atRest, stillAfter: IngStill.on(), wakes: top.reduce((s, x) => s + x[1], 0), top: top.slice(0, 30), clock: window.__clk,
               clep: { running: !!(window.pomo && pomo.running), remaining: window.pomo ? pomo.remaining : null, t: Date.now() } };
    }, COUNT_S);
    const rate = out.wakes / COUNT_S;
    console.log('wakes at rest: ' + out.wakes + ' in ' + COUNT_S + ' s (' + rate.toFixed(2) + ' a second)');
    out.top.forEach(x => console.log(String(x[1]).padStart(6) + ' ' + x[0]));
    ok(out.atRest.still && out.stillAfter && out.atRest.gate.asleep === true, 'B. at rest, and the gate is told so by IngStill', out.atRest);
    ok(out.atRest.gate.held > 10, 'B. at rest the page\'s timers under a minute are held (not kept)', out.atRest.gate);
    // Clepsydra's tick: the gate's restart of a kept one-second interval (its own second hand), no more ticks than seconds counted
    const dt = (out.clep.t - clep.t) / 1000, ran = clep.remaining - out.clep.remaining;
    const ck = out.top.filter(x => x[0].indexOf(CLEP_KEY) === 0).reduce((s, x) => s + x[1], 0), tick = Math.min(ck, Math.max(0, ran)), rest = out.wakes - tick;
    ok(tick <= COUNT_S + 1, 'B. at rest Clepsydra\'s own second hand wakes the page at most once a second', { ticks: ck, counted: ran, secs: COUNT_S });
    ok(rest / COUNT_S <= BUDGET, 'B. at rest everything else wakes the page at most ' + BUDGET + ' time a second (timers, timeouts and frames together; 8.86: about 45; 8.88: about 13)', { wakes: out.wakes, clepsydra: tick, others: rest, secs: COUNT_S, rate: +(rest / COUNT_S).toFixed(2), top: out.top.slice(0, 8) });
    ok(clep.running && out.clep.running && Math.abs(ran - dt) <= 3, 'B. Clepsydra keeps time at rest (its seconds counted down as they pass)', { before: clep, after: out.clep, seconds: +dt.toFixed(1), counted: ran });
    ok(out.clock >= COUNT_S - 3, 'B. the clock in the top bar keeps turning at rest (Clepsydra\'s tick turns it each second while it runs)', { calls: out.clock });
    // a touch: rest ends, every held timer is back on its own clock at once
    await p.mouse.move(700, 420); await p.mouse.move(712, 431); await sleep(400);
    const woke = await p.evaluate(() => ({ still: IngStill.on(), gate: IngGate.state() }));
    ok(!woke.still && woke.gate.asleep === false && woke.gate.held === 0 && woke.gate.waiting === 0, 'B. at a touch the page wakes and every held timer is back on its own clock', woke);
    const awake = await p.evaluate(async () => { window.__wk = {}; window.__wkOn = true; await new Promise(r => setTimeout(r, 5000)); window.__wkOn = false;
      return Object.values(window.__wk).reduce((s, x) => s + x, 0); });
    console.log('NOTE wakes in 5 s in use, after the touch: ' + awake);
    try { await p.evaluate(() => { try { pomoStop(); } catch (e) {} }); } catch (e) {}
    if (OUT) fs.writeFileSync(path.join(OUT, 'rest_wakes.json'), JSON.stringify({ url: URL_, countSeconds: COUNT_S, budget: BUDGET, rest: out, woke, awake5s: awake }, null, 1));
    ok(errs.length === 0, 'B. no page errors', errs);
  }
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL the check stopped: ' + e.message); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
