const pw = require('playwright');
(async () => { const [url, out] = process.argv.slice(2); const b = await pw.chromium.launch(); const p = await b.newPage({ viewport: { width: 1360, height: 1500 }, deviceScaleFactor: 1 });
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200))); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text().slice(0, 200)); });
  await p.goto(url); await p.waitForTimeout(6000);
  for (const look of ['day', 'night']) { await p.click(`[data-look="${look}"]`);
    for (const v of ['new', 'now']) { await p.click(`[data-var="${v}"]`); await p.waitForTimeout(900); if (out) await p.screenshot({ path: `${out}_${look}_${v}.png`, fullPage: true }); } }
  console.log('errors', JSON.stringify(errs)); await b.close(); })();
