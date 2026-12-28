const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, OUT, LOOKS, PLACES] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  const logs = [];
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') logs.push(m.type() + ': ' + m.text().slice(0, 400)); });
  p.on('pageerror', e => logs.push('pageerror: ' + String(e).slice(0, 400)));
  const t0 = Date.now();
  await p.goto(URL_, { timeout: 120000 });
  try { await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 }); } catch (e) { logs.push('timeout waiting for live'); }
  console.log('ready in', ((Date.now() - t0) / 1000).toFixed(1), 's', JSON.stringify(await p.evaluate(() => window.__urbs && window.__urbs.state())));
  await p.waitForTimeout(1500);
  const places = PLACES ? PLACES.split(',').map(Number) : [-1];
  for (const look of LOOKS.split(',')) {
    await p.evaluate(l => window.__urbs.look(l), look);
    for (const pi of places) {
      if (pi >= 0) await p.evaluate(i => window.__urbs.go(window.__urbs.places[i]), pi);
      await p.waitForTimeout(2500);
      const f = `${OUT}/${look}_${pi < 0 ? 'start' : 'p' + pi}.png`;
      await p.screenshot({ path: f });
      console.log(f, JSON.stringify(await p.evaluate(() => window.__urbs.state())));
    }
  }
  console.log(logs.slice(0, 30).join('\n'));
  await b.close();
})();
