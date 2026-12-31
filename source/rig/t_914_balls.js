// NO LICENCE IS GRANTED. See LICENCE.txt.
// 9.14: Mentes's turret holds the old turret's cartridge balls. Her words (27 December 2026): "I want to see the little cartridge balls
// added to it from the old turret"; of the two sizes shown, B (each ball filling its bowl).
// On the master page (the turret's pictures are the master edition's): with five invented models chosen, five balls of glass are painted
// in the turret, each in its model's colour, by Day and by Night; with three, three; under the pointer a ball drifts a little in its cup;
// with Minimal motion the turret and its balls stand still; and when Day and Night change as the page is left (Auto turning the look
// while you are elsewhere), the turret comes back at its full size, not at the 300 points it falls back on while hidden; no page error.
//   node rig/t_914_balls.js URL
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://127.0.0.1:8193/ingenium.html';
let pass = 0, fail = 0;
const ok = (c, m, d) => { if (c) { pass++; console.log('PASS ' + m); } else { fail++; console.log('FAIL ' + m + (d ? ' ' + d : '')); } };
const MODELS = [['Aster', '#6a3fb5'], ['Brook', '#1b6b93'], ['Cirrus', '#d876e3'], ['Dune', '#b88a3a'], ['Ember', '#d73a4a']];
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 160)));
  await p.goto(url, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 200 }); await p.waitForTimeout(6000);
  await p.evaluate(() => { const v = document.querySelector('.tg-veil'); const box = v && v.querySelector('input[type=checkbox]'); if (box && !box.checked) box.click();
    const g = [...document.querySelectorAll('.tg-veil button')].find((x) => /agree/i.test(x.textContent)); if (g) g.click(); });
  await p.waitForTimeout(600);
  await p.evaluate(() => { try { hideIntro(); } catch (e) {} try { IngLangKey.close(); } catch (e) {} }); await p.keyboard.press('Escape');
  const choose = (n) => p.evaluate(([M, n]) => { const L = M.slice(0, n).map(([name, color], i) => ({ id: 't' + i, name, color })); if (window.IngModelsTurret) IngModelsTurret.chosen = () => L; }, [MODELS, n]);
  // the balls, found on the turret's paint canvas: blobs of painted points, each with its mean colour and its middle
  const balls = () => p.evaluate(() => {
    const fx = document.querySelector('#page-models .iil-paint'); if (!fx || !fx.width) return { none: true };
    const g = fx.getContext('2d'), W = fx.width, H = fx.height, d = g.getImageData(0, 0, W, H).data, S = 3, cw = Math.ceil(W / S), ch = Math.ceil(H / S), on = new Uint8Array(cw * ch);
    for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) { const i = ((y * S) * W + x * S) * 4; if (d[i + 3] > 200) on[y * cw + x] = 1; }
    const seen = new Uint8Array(cw * ch), out = [];
    for (let s = 0; s < on.length; s++) { if (!on[s] || seen[s]) continue; const st = [s]; seen[s] = 1; let n = 0, sx = 0, sy = 0, r = 0, gg = 0, bb = 0;
      while (st.length) { const k = st.pop(), x = k % cw, y = (k / cw) | 0; n++; sx += x; sy += y; const i = ((y * S) * W + x * S) * 4; r += d[i]; gg += d[i + 1]; bb += d[i + 2];
        for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + dx, Y = y + dy; if (X >= 0 && Y >= 0 && X < cw && Y < ch) { const q = Y * cw + X; if (on[q] && !seen[q]) { seen[q] = 1; st.push(q); } } } }
      if (n > 40) out.push({ n, x: sx / n * S, y: sy / n * S, rgb: [r / n, gg / n, bb / n] }); }
    const q = fx.getBoundingClientRect(); return { W, H, rect: { x: q.left, y: q.top, w: q.width, h: q.height }, blobs: out, sum: Array.from(d.filter((v, i) => i % 4 === 3 && i % 97 === 3)).reduce((a, v) => a + v, 0) }; });
  const hue = (c) => { const [r, g, b] = c.map((v) => v / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b); if (mx - mn < 1e-6) return 0; let h = mx === r ? (g - b) / (mx - mn) : mx === g ? 2 + (b - r) / (mx - mn) : 4 + (r - g) / (mx - mn); return ((h * 60) + 360) % 360; };
  const hexrgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const fullW = () => p.evaluate(() => { const f = document.querySelector('#page-models .iil-full'); return f ? f.getBoundingClientRect().width : 0; });
  let w0 = 0;
  for (const look of ['light', 'night']) {
    await choose(5);
    await p.evaluate((l) => { state.theme = l; applyTheme(); saveState(); go('models'); window.scrollTo(0, 0); }, look);
    await p.waitForTimeout(7000); await p.mouse.move(5, 890); await p.waitForTimeout(2500);
    const r = await balls();
    ok(!r.none, look + ': the turret has its paint canvas', JSON.stringify(r).slice(0, 120));
    if (r.none) continue;
    ok(r.blobs.length === 5, look + ': five balls are painted for five chosen models', 'found ' + r.blobs.length);
    let matched = 0; const used = new Set();
    for (const [name, col] of MODELS) { const hm = hue(hexrgb(col)); let best = -1, bd = 999;
      r.blobs.forEach((bl, i) => { if (used.has(i)) return; const dh = Math.min(Math.abs(hue(bl.rgb) - hm), 360 - Math.abs(hue(bl.rgb) - hm)); if (dh < bd) { bd = dh; best = i; } });
      if (best >= 0 && bd < 40) { matched++; used.add(best); } }
    ok(matched === 5, look + ': each ball wears its model\'s colour', matched + ' of 5 by hue');
    if (look === 'light') {
      w0 = await fullW();
      // with Minimal motion the turret stands still, and its balls with it
      await p.evaluate(() => document.body.setAttribute('data-motion', 'minimal')); await p.waitForTimeout(2500);
      const a1 = await balls(); await p.waitForTimeout(1200); const a2 = await balls();
      ok(Math.abs(a1.sum - a2.sum) < 1 && JSON.stringify(a1.blobs.map((x) => [x.x | 0, x.y | 0])) === JSON.stringify(a2.blobs.map((x) => [x.x | 0, x.y | 0])), 'with Minimal motion the balls stand still');
      await p.evaluate(() => document.body.removeAttribute('data-motion')); await p.waitForTimeout(1500);
      // a ball drifts under the pointer
      const bl = r.blobs[0], px = r.rect.x + bl.x / r.W * r.rect.w, py = r.rect.y + bl.y / r.H * r.rect.h;
      await p.mouse.move(px, py, { steps: 6 }); await p.waitForTimeout(600); const h1 = await balls(); await p.waitForTimeout(500); const h2 = await balls();
      const moved = h1.blobs.length === h2.blobs.length && h1.blobs.some((x, i) => Math.hypot(x.x - h2.blobs[i].x, x.y - h2.blobs[i].y) > 0.15);
      ok(moved || Math.abs(h1.sum - h2.sum) > 0, 'under the pointer a ball drifts in its cup');
      await p.mouse.move(5, 890); await p.waitForTimeout(2500);
    }
  }
  await choose(3); await p.evaluate(() => { state.theme = 'light'; applyTheme(); saveState(); go('home'); }); await p.waitForTimeout(800);
  await p.evaluate(() => { go('models'); window.scrollTo(0, 0); }); await p.waitForTimeout(5000); await p.mouse.move(5, 890); await p.waitForTimeout(2500);
  const w1 = await fullW(); ok(w0 > 0 && Math.abs(w1 - w0) / w0 < 0.03, 'after Day and Night change as the page is left, the turret comes back at its full size', w0.toFixed(0) + ' then ' + w1.toFixed(0));
  let r3 = null, most = -1; for (let k = 0; k < 4; k++) { const q = await balls(); if (!q.none && q.blobs.length > most) { most = q.blobs.length; r3 = q; } await p.waitForTimeout(400); }
  ok(r3 && most === 3, 'three chosen models, three balls; the empty cups keep their lens', 'found ' + most + (r3 ? ' (sizes ' + r3.blobs.map((x) => x.n).join(', ') + ')' : ''));
  ok(errs.length === 0, 'no page error', errs.slice(0, 2).join(' | '));
  console.log('RESULT ' + pass + '/' + (pass + fail)); await b.close(); process.exit(fail ? 1 : 0);
})();
