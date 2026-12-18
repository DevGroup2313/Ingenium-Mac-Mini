const pw = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  const logs = [];
  p.on('console', m => logs.push(m.type() + ': ' + m.text().slice(0, 1500)));
  p.on('pageerror', e => logs.push('pageerror: ' + String(e.stack || e).slice(0, 1500)));
  await p.goto(process.argv[2], { timeout: 120000 });
  try { await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 }); } catch (e) { logs.push('timeout'); }
  console.log(JSON.stringify(await p.evaluate(() => window.__urbs && window.__urbs.state())));
  console.log(logs.join('\n'));
  await b.close();
})();
