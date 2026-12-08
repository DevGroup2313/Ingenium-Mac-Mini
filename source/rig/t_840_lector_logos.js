// node rig/t_840_lector_logos.js <page url> [--shot a/picture.png]   (--shot: a picture of Your apps, for a person to look at)
// 8.39: Lector's Your apps. Her words (7 December 2026): "The Nexus and Phaistos logos are not animated on the Lector page and are entirely
// missing the sway of the other 6 apps and the popped out animated 3D look and effect that the other apps inside of Ingenium have, please make
// the fix. Also clicking on the apps logos on the "Your apps" section on the Lector page have no sound and just feel hollow and heavy, please
// fix that as well."
// Checked here, with all eight apps kept on the device (records made up for the test, nothing of hers):
//   - Nexus and Phaistos stand in planes at depth (apps/more_marks.py), every plane's picture drawn, their sway running and moving,
//     each at its own moment;
//   - a tile gives its tick under the pointer and the key's sound as it goes down (modules/r176.js);
//   - a press shows at once (chosen or not), gives under the finger (its own movement), and the tile is kept: the same tile and logo stay
//     on the page and the logo's sway goes on without starting again (modules/r108.js);
//   - the rest of the brief follows (the set's name); by night the planes are the night ones; the page raises no error.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2], SHOT = process.argv.indexOf('--shot') > 0 ? process.argv[process.argv.indexOf('--shot') + 1] : null;
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (typeof info === 'string' ? info : JSON.stringify(info)))); }
const EIGHT = ['cd', 'forge', 'ingenium', 'inkwell', 'lakay', 'clavis', 'phaistos', 'nexus'];
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(1200);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(1200);
  // every app kept on this device, as on hers (made-up records: a reference, a name, a version)
  const seeded = await p.evaluate((EIGHT) => {
    const A = libState().apps;
    EIGHT.forEach(k => { if (!A[k] || !A[k].ref) A[k] = Object.assign({}, A[k] || {}, { ref: 't840-' + k, title: (window.LIB_NAMES || {})[k] || k, version: '1.0' }); });
    try { go('lector'); } catch (e) {}
    return EIGHT.filter(k => A[k] && A[k].ref).length;
  }, EIGHT);
  await p.waitForTimeout(2500);
  ok(seeded === 8, 'eight apps kept for the test', seeded);
  const tiles = await p.evaluate(() => [...document.querySelectorAll('#lx7 .l-app')].map(t => t.getAttribute('data-k')));
  console.log('tiles:', tiles.join(', '));
  ok(EIGHT.every(k => tiles.includes(k)), 'Your apps shows all eight', tiles);

  // ---- the two logos in planes at depth, swaying ----
  for (const k of ['nexus', 'phaistos']) {
    const s = await p.evaluate((k) => {
      const t = document.querySelector('#lx7 .l-app[data-k="' + k + '"]'); if (!t) return null;
      const ims = [...t.querySelectorAll('.ls .ls-idle img.ls-l')], zs = ims.map(i => parseFloat(i.style.getPropertyValue('--z')) || 0);
      const idle = t.querySelector('.ls-idle'), cs = idle ? getComputedStyle(idle) : null;
      return { planes: ims.length, drawn: ims.filter(i => i.complete && i.naturalWidth > 0).length, zmin: Math.min(...zs), zmax: Math.max(...zs),
        anim: cs ? cs.animationName : '', state: cs ? cs.animationPlayState : '', delay: cs ? cs.animationDelay : '', tf: cs ? cs.transform : '' };
    }, k);
    ok(s && s.planes >= 5, k + ' stands in planes (' + (s && s.planes) + '), not one flat picture', s);
    ok(s && s.drawn === s.planes, k + ': every plane\'s picture is drawn', s && (s.drawn + ' of ' + s.planes));
    // as deep as the others stand, near enough: Ingenium's own seals stand a quarter of their width deep, back to front
    ok(s && s.zmin < 0 && s.zmax > 0 && s.zmax - s.zmin >= 0.15, k + ': its planes reach back behind it and stand forward of it (depth ' + (s && s.zmin) + ' to ' + (s && s.zmax) + ')', s);
    ok(s && s.anim === 'l7Sway' && s.state === 'running', k + ' sways', s);
    await p.waitForTimeout(700);
    const tf2 = await p.evaluate((k) => getComputedStyle(document.querySelector('#lx7 .l-app[data-k="' + k + '"] .ls-idle')).transform, k);
    ok(s && tf2 !== s.tf, k + '\'s sway moves it');
  }
  if (SHOT) { const g = await p.$('#lx7 .l-apps'); if (g) { await g.scrollIntoViewIfNeeded(); await g.screenshot({ path: SHOT }); } }
  const delays = await p.evaluate(() => ['cd', 'nexus', 'phaistos'].map(k => getComputedStyle(document.querySelector('#lx7 .l-app[data-k="' + k + '"] .ls-idle')).animationDelay));
  ok(new Set(delays).size === 3, 'Nexus and Phaistos sway each at its own moment', delays);

  // ---- a press: heard, shown at once, the tile and its logo kept ----
  const title = await p.evaluate(() => { const h = document.querySelector('#page-lector h1, #page-lector .page-title, #lx7 h3'); const r = h.getBoundingClientRect(); return [r.left + 6, r.top + r.height / 2]; });
  await p.mouse.click(title[0], title[1]);   // a first touch on the page, so a browser lets the sounds play
  await p.waitForTimeout(400);
  const at = await p.evaluate(() => { const t = document.querySelector('#lx7 .l-app[data-k="nexus"]'); t.scrollIntoView({ block: 'center' }); const r = t.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  await p.waitForTimeout(300);
  const allowed = await p.evaluate(() => !!(window.IngSound && IngSound.allowed()));
  if (allowed) {
    let heard = false;
    for (let n = 0; n < 2 && !heard; n++) {
      await p.mouse.move(2, 470); await p.waitForTimeout(n ? 700 : 380);
      const h0 = await p.evaluate(() => IngSound.count());
      await p.mouse.move(at[0], at[1], { steps: 3 }); await p.waitForTimeout(200);
      heard = (await p.evaluate(() => IngSound.count())) > h0;
    }
    ok(heard, 'a tile gives its tick as the pointer comes onto it');
  } else console.log('(sounds are not allowed in this browser profile: the tick and the press sound are not measured here)');
  await p.mouse.move(at[0], at[1]); await p.waitForTimeout(300);
  const before = await p.evaluate(() => {
    const t = document.querySelector('#lx7 .l-app[data-k="nexus"]'), idle = t.querySelector('.ls-idle'), a = idle.getAnimations()[0];
    window.__t840 = { t: t, idle: idle }; return { pressed: t.getAttribute('aria-pressed'), time: a ? a.currentTime : null, n: window.IngSound ? IngSound.count() : 0 };
  });
  await p.mouse.down(); await p.waitForTimeout(90);
  const down = await p.evaluate(() => window.IngSound ? IngSound.count() : 0);
  if (allowed) ok(down > before.n, 'a tile pressed gives the key\'s sound as it goes down', before.n + ' -> ' + down);
  await p.mouse.up();
  const at0 = await p.evaluate(() => { const t = window.__t840.t; return { pressed: t.getAttribute('aria-pressed'), knock: t.getAnimations().some(a => { try { return a.effect.getKeyframes().some(f => 'translate' in f || 'scale' in f); } catch (e) { return false; } }) }; });
  ok(at0.pressed !== before.pressed, 'the press shows at once: the tile is chosen as it is released', before.pressed + ' -> ' + at0.pressed);
  ok(at0.knock, 'the tile gives under the finger and springs back');
  const t1 = Date.now(); await p.waitForTimeout(700);
  const after = await p.evaluate(() => {
    const t = document.querySelector('#lx7 .l-app[data-k="nexus"]'), idle = t && t.querySelector('.ls-idle'), a = idle && idle.getAnimations()[0];
    const sn = document.querySelector('#lx7 .l-setname b');
    return { same: t === window.__t840.t, sameLogo: idle === window.__t840.idle, time: a ? a.currentTime : null, pressed: t && t.getAttribute('aria-pressed'), set: sn ? sn.textContent : '' };
  });
  const gone = Date.now() - t1;
  ok(after.same && after.sameLogo, 'the tile and its logo are kept through the press (never taken away and put back)', after);
  ok(before.time != null && after.time != null && after.time >= before.time + gone - 250, 'the logo\'s sway goes on without starting again', { before: before.time, after: after.time, ms: gone });
  ok(/Nexus/.test(after.set) === (after.pressed === 'true'), 'the rest of the brief follows: the set\'s name', after.set);
  // pressed again: back as it was
  await p.mouse.click(at[0], at[1]); await p.waitForTimeout(600);
  const back = await p.evaluate(() => document.querySelector('#lx7 .l-app[data-k="nexus"]').getAttribute('aria-pressed'));
  ok(back === before.pressed, 'pressed again, it is as it was', back);
  // quick presses: each shows, and the page is drawn once they stop
  for (let i = 0; i < 3; i++) { await p.mouse.click(at[0], at[1]); await p.waitForTimeout(40); }
  await p.waitForTimeout(700);
  const q = await p.evaluate(() => ({ pressed: document.querySelector('#lx7 .l-app[data-k="nexus"]').getAttribute('aria-pressed'), set: (document.querySelector('#lx7 .l-setname b') || {}).textContent || '' }));
  ok((q.pressed === 'true') !== (before.pressed === 'true') && /Nexus/.test(q.set) === (q.pressed === 'true'), 'three quick presses: chosen, and the brief agrees', q);

  // ---- by night, the night planes ----
  const day = await p.evaluate(() => [...document.querySelectorAll('#lx7 .l-app[data-k="nexus"] img.ls-l')].map(i => i.src.slice(-40)).join('|'));
  await p.evaluate(() => document.body.setAttribute('data-theme', 'night'));
  await p.waitForTimeout(900);
  const nt = await p.evaluate(() => { const ims = [...document.querySelectorAll('#lx7 .l-app[data-k="nexus"] img.ls-l')]; return { n: ims.length, sig: ims.map(i => i.src.slice(-40)).join('|') }; });
  ok(nt.n >= 5 && nt.sig !== day, 'by night Nexus stands in its night planes', nt.n);
  await p.evaluate(() => document.body.setAttribute('data-theme', 'day'));
  await p.waitForTimeout(500);
  ok(errs.length === 0, 'the page raised no error', errs.slice(0, 3).join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error('stopped:', e.message); process.exit(2); });
