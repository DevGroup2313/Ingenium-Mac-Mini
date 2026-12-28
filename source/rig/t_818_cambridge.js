// Ingenium 8.18: Cambridge winter nights, her own recording, among the nature sounds (modules/r423.js; r295.js waits for a place made
// from a recording). Her words (29 November 2026): "I want you to add the following nature sound that I recorded myself ... I want you to
// call the new sound "Cambridge winter nights""; of the samples: "I like the Cambridge winter nights recording, please commit and push it
// everywhere".
//   node rig/t_818_cambridge.js <master page url> [<edition page url, which must carry none of it>]
// Checks:
//   1. the master page lists it after Night woods, in Winter, with its words; it is made from the recording: two channels, a loop of
//      about 53 seconds with no seam, at the same calm loudness as the other wind sounds, never clipping
//   2. it plays from the Display panel's Winter group, and the player says so; no other place is made differently (Snowy pines)
//   3. with a second url (another edition): no Cambridge winter nights, no recording, no word of it
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, ED] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 600))); c ? pass++ : fail++; };
setTimeout(() => { console.log('FAIL the test did not finish in 30 minutes'); process.exit(3); }, 30 * 60 * 1000).unref();
const RENDER = (k) => new Promise((res) => { const t0 = performance.now(); IngNature._render(k, (buf) => { if (!buf) return res({ err: String(window.__natureErr || 'no buffer') });
  const n = buf.length, L = buf.getChannelData(0), R = buf.getChannelData(buf.numberOfChannels > 1 ? 1 : 0); let pk = 0, ss = 0, d = 0;
  for (let i = 0; i < n; i++) { pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i])); ss += L[i] * L[i] + R[i] * R[i]; if (i) d += Math.abs(L[i] - L[i - 1]); }
  res({ ms: Math.round(performance.now() - t0), ch: buf.numberOfChannels, sec: n / buf.sampleRate, peak: pk, rms: 10 * Math.log10(ss / (2 * n)), seam: Math.abs(L[0] - L[n - 1]) / (d / (n - 1)) }); }); });
(async () => {
  const b = await pw.chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e.message || e).slice(0, 200)));
  const ready = (q) => q.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000, polling: 1000 });
  await p.goto(URL_, { timeout: 600000 }); await ready(p);
  await p.waitForFunction(() => window.IngNature && IngNature.places().indexOf('cambridge') >= 0, null, { timeout: 120000 }).catch(() => {});
  console.log('1. listed, and made from the recording');
  const pl = await p.evaluate(() => IngNature.places());
  ok(pl.indexOf('cambridge') === pl.indexOf('nightwoods') + 1, 'Cambridge winter nights stands after Night woods', pl.slice(-4));
  const r = await p.evaluate(RENDER, 'cambridge');
  ok(!r.err && r.ch === 2 && r.sec > 50 && r.sec < 56, 'made from the recording: two channels, a loop of about 53 seconds', r);
  ok(!r.err && r.peak <= 0.921 && r.seam < 4, 'never clipping, and the loop has no seam', r);
  const others = await p.evaluate(async (RS) => { const f = eval(RS); const out = {}; for (const k of ['autumn', 'pines', 'nightwoods']) out[k] = (await f(k)).rms; return out; }, '(' + RENDER.toString() + ')');
  const lo = Math.min(...Object.values(others)) - 3, hi = Math.max(...Object.values(others)) + 3;
  ok(!r.err && r.rms >= lo && r.rms <= hi, 'as calm as the other wind sounds (' + (r.rms || 0).toFixed(1) + ' dB; theirs ' + JSON.stringify(others) + ')');
  console.log('2. it plays from the Display panel\'s Winter group');
  await p.evaluate(() => { const k = document.getElementById('displayBtn'); if (k) k.click(); }); await p.waitForTimeout(900);
  const shown = await p.evaluate(() => { const b = document.querySelector('#displayPanel [data-nat-k="cambridge"]'); if (!b) return null;
    const g = b.closest('.nat-grp'); const gl = g && g.querySelector('.nat-gl'); return { group: gl ? gl.textContent.trim() : '', label: (b.getAttribute('aria-label') || b.title || b.textContent || '').trim() }; });
  ok(shown && /winter/i.test(shown.group), 'in Display, under Winter', shown);
  await p.evaluate(() => document.querySelector('#displayPanel [data-nat-k="cambridge"]').click()); await p.waitForTimeout(2500);
  ok(await p.evaluate(() => IngNature.mode() === 'cambridge' && !window.__natureErr), 'pressed, it plays', await p.evaluate(() => [IngNature.mode(), window.__natureErr || '']));
  const pines = await p.evaluate(RENDER, 'pines');
  ok(!pines.err && pines.ch === 2 && pines.sec > 5, 'a place made in the page is made as before (Snowy pines)', pines);
  await p.evaluate(() => IngNature.stop());
  ok(errs.length === 0, 'no page errors', errs);
  if (ED) {
    console.log('3. another edition carries none of it');
    const q = await ctx.newPage(); const e2 = []; q.on('pageerror', (e) => e2.push(String(e.message || e).slice(0, 200)));
    await q.goto(ED, { timeout: 600000 }); await ready(q); await q.waitForTimeout(3000);
    const ed = await q.evaluate(() => ({ places: window.IngNature ? IngNature.places() : [], r423: !!window.__r423, words: /Cambridge winter nights|ING_CAMBRIDGE/.test(document.documentElement.outerHTML) }));
    ok(ed.places.indexOf('cambridge') < 0 && !ed.r423 && !ed.words, 'no Cambridge winter nights, no recording and no word of it', ed);
    ok(e2.length === 0, 'no page errors there', e2);
  }
  await b.close();
  console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
