const pw = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 960, height: 540 }, deviceScaleFactor: 1 });
  const logs = []; p.on('pageerror', e => logs.push('pageerror: ' + e)); p.on('console', m => logs.push(m.type() + ': ' + m.text()));
  await p.goto(process.argv[2], { timeout: 60000 });
  await p.waitForFunction(() => window.ready, null, { timeout: 60000 });
  console.log('noise ms', await p.evaluate(() => window.__noiseMs));
  for (const v of JSON.parse(process.argv[4])) {
    await p.evaluate(v => window.draw(v), v);
    await p.screenshot({ path: `${process.argv[3]}/${v.name}.png` });
  }
  console.log(logs.join('\n') || 'no errors');
  await b.close();
})();
