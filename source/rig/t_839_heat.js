// node rig/t_839_heat.js <page url>
// 8.39: nothing on a still page is drawn again by the processor (modules/r439.js, and modules/r306.js's drift). Her words (7 December
// 2026): "As soon as I opened Ingenium, it started lagging and freezing inside of the app even when I am typing and my macbook's fan is
// just on full blast ... I want you to investigate the cause of this issue all over the app and fix it at the root". The page is opened as
// Safari's engine runs it (the browser names Apple as its maker, so the seals are turned by the graphics chip, modules/r306.js): Home's six
// orbs must drift smooth on the chip, never in steps (a Mac's chip cannot take a stepped motion); no part inside a drawing may move; with
// motion on, the engine's dot breathes on its own ring; under reduced motion and under Minimal motion it is still and no shadow is redrawn
// at every frame. Every person named here is invented.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
let pass = 0, fail = 0; function ok(c, w, i) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + w + (c ? '' : '  ' + (i || ''))); }
async function open(b, motion) {
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, locale: 'en-US', reducedMotion: motion });
  await ctx.addInitScript(() => { try { Object.defineProperty(Navigator.prototype, 'vendor', { get: () => 'Apple Computer, Inc.', configurable: true }); } catch (e) {} });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(process.argv[2], { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(5000);
  return { ctx, p, errs };
}
(async () => {
  const b = await pw.chromium.launch();
  let { ctx, p, errs } = await open(b, 'no-preference');
  const d = await p.evaluate(() => ({ gc: !!window.IngSealGC, drifts: window.IngSealGC ? IngSealGC.drifts() : null,
    ease: [...document.querySelectorAll('.isl-gc-orb svg')].map(s => s.getAnimations().map(a => [a.effect.getTiming().easing].concat(a.effect.getKeyframes().map(k => k.easing)).join('/')).join(';')),
    stepped: document.getAnimations().filter(a => a.playState === 'running').filter(a => { try { return /steps/.test(a.effect.getTiming().easing) || a.effect.getKeyframes().some(k => /steps/.test(k.easing || '')); } catch (e) { return false; } }).length,
    inSvg: document.getAnimations().filter(a => a.playState === 'running' && a.effect && a.effect.target && a.effect.target.ownerSVGElement).length,
    ring: (() => { const e = document.querySelector('#enginePill .dot'); return e ? [getComputedStyle(e).animationName, getComputedStyle(e, '::after').animationName] : null; })() }));
  console.log(JSON.stringify(d));
  ok(d.gc, 'the seals are turned by the graphics chip on Safari\'s path (r306)');
  ok(d.drifts && d.drifts.length === 6 && d.drifts.every(x => x.on && x.moving), 'Home\'s six orbs drift on the graphics chip', JSON.stringify(d.drifts));
  ok(d.ease.length === 6 && d.ease.every(x => x && !/steps/.test(x)), 'each orb\'s drift is smooth, never in steps', JSON.stringify(d.ease));
  ok(d.stepped === 0, 'no motion on Home runs in steps', d.stepped);
  ok(d.inSvg === 0, 'no part inside a drawing is moved on Home', d.inSvg);
  ok(d.ring && d.ring[0] === 'none' && d.ring[1] === 'r242Ring', 'with motion on, the engine\'s dot breathes on its own ring', JSON.stringify(d.ring));
  // the drift moves: two moments a second apart give two places
  const t = await p.evaluate(async () => { const a = document.querySelector('.isl-gc-orb svg').getAnimations()[0]; const x = a.currentTime; await new Promise(r => setTimeout(r, 1000)); return [x, a.currentTime, a.playState]; });
  ok(t[1] > t[0] && t[2] === 'running', 'the drift goes on moving', JSON.stringify(t));
  ok(errs.length === 0, 'no page error with motion on', errs.join(' | '));
  await ctx.close();
  ({ ctx, p, errs } = await open(b, 'reduce'));
  const r = await p.evaluate(() => { const e = document.querySelector('#enginePill .dot'); const s = document.querySelector('#statusPill .pdot');
    return { dot: e ? getComputedStyle(e).animationName : null, after: e ? getComputedStyle(e, '::after').animationName : null, pdot: s ? getComputedStyle(s).animationName : null,
      shadowAnims: document.getAnimations().filter(a => a.playState === 'running').filter(a => { try { return a.effect.getKeyframes().some(k => 'boxShadow' in k || 'filter' in k); } catch (x) { return false; } }).map(a => a.animationName) }; });
  console.log(JSON.stringify(r));
  ok(r.dot === 'none' && r.after !== 'r242Ring', 'under reduced motion the engine\'s dot is still', JSON.stringify(r));
  ok(r.pdot === 'none', 'and the status dot beside it is still, as before');
  ok(r.shadowAnims.length === 0, 'under reduced motion no shadow is redrawn at every frame', JSON.stringify(r.shadowAnims));
  ok(errs.length === 0, 'no page error under reduced motion', errs.join(' | '));
  await ctx.close();
  ({ ctx, p, errs } = await open(b, 'no-preference'));
  await p.evaluate(() => { document.body.setAttribute('data-motion', 'minimal'); });
  await p.waitForTimeout(800);
  const m = await p.evaluate(() => { const e = document.querySelector('#enginePill .dot'); return { dot: getComputedStyle(e).animationName, after: getComputedStyle(e, '::after').animationName, shadow: document.getAnimations().filter(a => a.playState === 'running').filter(a => { try { return a.effect.getKeyframes().some(k => 'boxShadow' in k); } catch (x) { return false; } }).length }; });
  ok(m.dot === 'none' && m.after !== 'r242Ring' && m.shadow === 0, 'under Minimal motion the engine\'s dot is still and no shadow is redrawn', JSON.stringify(m));
  await ctx.close();
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error('stopped:', e.message); process.exit(2); });
