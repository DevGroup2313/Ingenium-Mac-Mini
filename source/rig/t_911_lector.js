// Ingenium 9.11: Lector before Ephesus. By Day and by Night: the head shows Ephesus behind its words with no veil, the words in
// their halo, the instrument standing in place of the fan of documents (the reading glass first), each of the seven designs chosen
// from the corner key as she would choose it, the hint naming the instrument, a press saying the step the reading is at, and no page
// error. Pictures for checks only.
// usage: node t_911_lector.js <url of ingenium.html> <out dir>
const pw = require('/opt/node-tools/node_modules/playwright');
const [url, out] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 200)); } };
const DESIGNS = ['lens', 'lectern', 'quill', 'cipher', 'binding', 'rdial', 'rscroll'];
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(url, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  for (const theme of ['day', 'night']) {
    await p.evaluate((th) => { try { setTheme(th); } catch (e) {} document.body.setAttribute('data-theme', th); go('lector'); }, theme);
    await p.waitForTimeout(600);
    await p.evaluate(() => { try { window.IngInst3D && window.IngInst3D.make && window.IngInst3D.make(); } catch (e) {} });
    try { await p.waitForFunction(() => { const b = document.querySelector('#page-lector section.skh .ihx-i3'); return b && b.querySelector('.iil-l'); }, null, { timeout: 60000 }); } catch (e) {}
    const h = await p.evaluate(() => { const s = document.querySelector('#page-lector section.skh'); if (!s) return null; const cs = getComputedStyle(s), lede = s.querySelector('.skh-lede'), bx = s.querySelector('.ihx-i3');
      return { has: s.classList.contains('ihx-has-i3'), bg: /^url\("data:image\/webp/.test(cs.backgroundImage), inst: bx && bx.getAttribute('data-instrument'), fan: getComputedStyle(s.querySelector('.skh-obj')).visibility,
        halo: lede ? getComputedStyle(lede).textShadow : '', ink: lede ? getComputedStyle(lede).color : '', hint: (s.querySelector('.skh-hint') || {}).textContent, say: (s.querySelector('.ihx-i3-say') || {}).textContent,
        box: bx ? [Math.round(bx.getBoundingClientRect().width), Math.round(bx.getBoundingClientRect().right - s.getBoundingClientRect().right)] : null }; });
    ok(h && h.has && h.bg, theme + ': Ephesus behind Lector\'s head', h);
    ok(h && h.fan === 'hidden' && h.inst === 'lens', theme + ': the instrument in place of the fan, the reading glass first', h && [h.fan, h.inst]);
    ok(h && (theme === 'day' ? /rgb\(255, 255, 255\)/.test(h.halo) && /rgb\(28, 20, 40\)/.test(h.ink) : /rgb\(10, 6, 22\)/.test(h.halo)), theme + ': the words in their halo, no veil', h && [h.halo.slice(0, 60), h.ink]);
    ok(h && /Press the instrument/.test(h.hint || '') && /^Step 1 of 4/.test(h.say || ''), theme + ': the hint names the instrument; its line names the step', h && [h.hint, h.say]);
    await p.mouse.move(5, 890); await p.waitForTimeout(1500);
    await p.screenshot({ path: `${out}/t911_lector_${theme}.png` });
    const seen = [];
    for (const d of DESIGNS) {
      try { await p.click('#page-lector section.skh .ihx-ic-ck'); await p.waitForTimeout(400);
        await p.evaluate((ix) => { const o = document.querySelectorAll('#page-lector section.skh .ihx-ic-panel .ihx-ic-opt')[ix]; if (o) o.click(); }, DESIGNS.indexOf(d));
        await p.waitForFunction((d) => { const b = document.querySelector('#page-lector section.skh .ihx-i3'); return b && b.getAttribute('data-instrument') === d && b.querySelector('.iil-l'); }, d, { timeout: 30000 });
        seen.push(d); } catch (e) { }
      await p.keyboard.press('Escape');
    }
    ok(seen.length === DESIGNS.length, theme + ': each of the seven designs chosen from the corner key', seen);
    const pr = await p.evaluate(() => { const st = document.querySelector('#page-lector section.skh .ihx-i3-stage'); const r = st.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; });
    await p.mouse.move(pr[0], pr[1]); await p.waitForTimeout(300); await p.mouse.down(); await p.mouse.up(); await p.waitForTimeout(500);
    const said = await p.evaluate(() => (document.querySelector('#page-lector section.skh .ihx-i3-say') || {}).textContent);
    ok(/^Step \d of \d/.test(said || ''), theme + ': a press says the step the reading is at', said);
    await p.click('#page-lector section.skh .ihx-ic-ck'); await p.waitForTimeout(300);
    await p.evaluate(() => { const o = document.querySelectorAll('#page-lector section.skh .ihx-ic-panel .ihx-ic-opt')[0]; if (o) o.click(); }); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
  }
  ok(errs.length === 0, 'no page error', errs);
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(2); });
