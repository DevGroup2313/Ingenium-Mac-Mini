// Ingenium 8.98: no lilac light under the pointer on the instruments of the header cards (modules/r461.js). The owner's words
// (28 December 2026): "By the way, I also want you to remove the lighting effect that gets applied whenever I hover over the
// Concordia 3D instrument on its header card." The same light lit the instruments of Mentes, the Guide and Settings. Each page with an
// instrument is opened by Day and by Night; the pointer crosses its instrument; the light (.iil-glow.iil-hover) must never show, the
// open room's mark (.iil-mark) is left as it was, and the instrument still answers the pointer (its layers move).
//   node rig/t_898_no_hover_light.js <Ingenium page url> <out folder>
const pw = require('playwright'); const fs = require('fs');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 600))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
const PAGES = [['blend', 'Concordia'], ['chat', 'Mentes'], ['guide', 'the Guide'], ['settings', 'Settings']];
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage(); p.setDefaultTimeout(120000);
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000 }); await sleep(800);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await sleep(500);
  let tested = 0;
  for (const theme of ['day', 'night']) {
    await p.evaluate(t => { state.theme = t; applyTheme(); }, theme); await sleep(600);
    const done = new Set();
    for (const [pg, name] of PAGES) {
      if (done.has(name)) continue;
      const has = await p.evaluate(pg => !!document.getElementById('page-' + pg), pg); if (!has) continue;
      await p.evaluate(pg => { go(pg); document.scrollingElement.scrollTop = 0; }, pg); await sleep(2600);
      const box = await p.evaluate(pg => { const s = document.querySelector('#page-' + pg + ' .ihx-i3-stage'); if (!s || !s.offsetParent) return null; const r = s.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }, pg);
      if (!box || box.w < 40) { console.log('note: ' + name + ' shows no instrument here (' + theme + ')'); continue; }
      done.add(name); tested++;
      const before = await p.evaluate(pg => [...document.querySelectorAll('#page-' + pg + ' .ihx-i3-stage .iil-l, #page-' + pg + ' .ihx-i3-stage .iil-tilt')].map(e => e.style.transform).join('|'), pg);
      let shown = [], made = 0;
      for (let gy = 0.25; gy <= 0.8; gy += 0.11) for (let gx = 0.2; gx <= 0.85; gx += 0.13) {
        await p.mouse.move(box.x + box.w * gx, box.y + box.h * gy, { steps: 2 }); await sleep(60);
        const r = await p.evaluate(pg => { const g = [...document.querySelectorAll('#page-' + pg + ' .iil-glow.iil-hover')]; return { n: g.length, vis: g.filter(e => getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden' && +getComputedStyle(e).opacity > 0.01).length }; }, pg);
        made = Math.max(made, r.n); if (r.vis) shown.push([gx.toFixed(2), gy.toFixed(2), r.vis]);
      }
      const after = await p.evaluate(pg => [...document.querySelectorAll('#page-' + pg + ' .ihx-i3-stage .iil-l, #page-' + pg + ' .ihx-i3-stage .iil-tilt')].map(e => e.style.transform).join('|'), pg);
      ok(shown.length === 0, name + ' by ' + (theme === 'day' ? 'Day' : 'Night') + ': no light under the pointer anywhere on its instrument (' + made + ' light sprite' + (made === 1 ? '' : 's') + (shown.length ? ' shown' : ' kept hidden') + ')', shown.slice(0, 5));
      ok(before !== after, name + ' by ' + (theme === 'day' ? 'Day' : 'Night') + ': the instrument still answers the pointer (its layers move)');
      if (pg === 'blend') { await p.mouse.move(box.x + box.w * 0.5, box.y + box.h * 0.5, { steps: 3 }); await sleep(400); await p.screenshot({ path: OUT + '/concordia-' + theme + '.png', clip: { x: Math.max(0, box.x - 40), y: Math.max(0, box.y - 30), width: Math.min(1440, box.w + 80), height: Math.min(900, box.h + 60) } }); }
    }
  }
  ok(tested >= 2, 'instruments tested: ' + tested);
  ok(errs.length === 0, 'no page errors', errs.slice(0, 5));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL (crash) ' + e.message); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
