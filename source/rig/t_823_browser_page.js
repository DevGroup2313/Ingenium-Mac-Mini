// Ingenium 8.23 and Phaistos 3.13 (rig/t_823_browser_page.js): the browser (modules/r428.js) held to its own page; its page scrolls on to the masthead (r189). node rig/t_823_browser_page.js <page url> [out folder]
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, OUT] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 400))); c ? pass++ : fail++; };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(URL_, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000, polling: 1000 });
  await p.waitForTimeout(2000);
  await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree|Enter)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); });
  await p.waitForTimeout(1200); await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }); await p.waitForTimeout(2000);
  for (let i = 0; i < 6; i++) { const asked = await p.evaluate(() => { const v = document.querySelector('.tg-veil'); if (!v) return false; v.querySelectorAll('input[type=checkbox]').forEach(c => { if (!c.checked) c.click(); });
      const k = [...v.querySelectorAll('button')].find(x => x.textContent.trim() === 'I agree'); if (k) k.click(); return true; }); if (!asked) break; await p.waitForTimeout(900); }
  await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
  const pages = await p.evaluate(() => [...document.querySelectorAll('main.main > .section')].map(s => s.id.replace('page-', '')).filter(x => ['home', 'chat', 'code', 'models', 'blend', 'guide', 'settings', 'focus', 'notes'].includes(x)));
  for (const pg of pages) {
    await p.evaluate(pg => go(pg), pg); await p.waitForTimeout(700);
    const r = await p.evaluate(() => { const s = document.getElementById('page-browser'); return { shown: !!(s && s.getClientRects().length), disp: s && getComputedStyle(s).display }; });
    ok(!r.shown, 'on ' + pg + ' the browser is not there', r);
  }
  await p.evaluate(() => go('browser')); await p.waitForTimeout(1200);
  const br = await p.evaluate(() => { const s = document.getElementById('page-browser'); const f = document.getElementById('ingColophon'); return { shown: !!(s && s.getClientRects().length), foot: f && f.getAttribute('data-on'), scroll: document.scrollingElement.scrollHeight - innerHeight }; });
  ok(br.shown && br.foot === '1' && br.scroll > 100, 'the Browser shows on its own page, and scrolls on to the masthead at its foot', br);
  await p.evaluate(() => { document.scrollingElement.scrollTop = document.scrollingElement.scrollHeight; }); await p.waitForTimeout(900);
  const fv = await p.evaluate(() => { const f = document.getElementById('ingColophon').getBoundingClientRect(); return { top: Math.round(f.top), bottom: Math.round(f.bottom), vh: innerHeight }; });
  ok(fv.top < fv.vh && fv.bottom > 0, 'the masthead is in view once scrolled down', fv);
  if (OUT) await p.screenshot({ path: OUT + '/browser-foot.png' });
  await p.evaluate(() => { document.scrollingElement.scrollTop = 0; }); await p.waitForTimeout(600);
  const h1 = await p.evaluate(() => getComputedStyle(document.getElementById('page-browser')).getPropertyValue('--wb-h'));
  await p.evaluate(() => { document.scrollingElement.scrollTop = 300; }); await p.waitForTimeout(600);
  const h2 = await p.evaluate(() => getComputedStyle(document.getElementById('page-browser')).getPropertyValue('--wb-h'));
  ok(h1 === h2, 'the page keeps its height as it scrolls (no growing away from the masthead)', { h1, h2 });
  await p.evaluate(() => go('models')); await p.waitForTimeout(800);
  const back = await p.evaluate(() => { const s = document.getElementById('page-browser'); return !!(s && s.getClientRects().length); });
  ok(!back, 'and on Mentes again, the browser is gone');
  ok(!errs.length, 'no page errors', errs);
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
