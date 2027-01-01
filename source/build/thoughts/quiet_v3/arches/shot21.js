const pw = require('playwright');
(async () => { const [url, out] = process.argv.slice(2); const b = await pw.chromium.launch(); const p = await b.newPage({ viewport: { width: 1320, height: 1150 }, deviceScaleFactor: 1 });
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200))); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text().slice(0, 200)); });
  await p.goto(url); await p.waitForTimeout(5000);
  const n = await p.$$eval('[data-var]', (x) => x.length);
  for (const look of ['night', 'day']) { await p.click(`[data-look="${look}"]`);
    for (let v = 0; v < n; v++) { await p.click(`[data-var="${v}"]`); await p.waitForTimeout(500); if (out) await p.screenshot({ path: `${out}/p21_${look}_${v}.png`, fullPage: true }); } }
  console.log('buttons', n, 'errors', JSON.stringify(errs)); await b.close(); })();
