const pw = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
  const logs = []; p.on('pageerror', e => logs.push('pageerror: ' + e));
  await p.goto(process.argv[2], { timeout: 120000 });
  await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 });
  await p.waitForTimeout(2500);
  const out = process.argv[3];
  for (const look of ['day', 'night']) {
    await p.evaluate(l => window.__urbs.look(l), look);
    await p.waitForTimeout(1800);
    await p.screenshot({ path: `${out}/keys_${look}.png`, clip: { x: 760, y: 0, width: 520, height: 110 } });
    await p.hover('#k-places'); await p.waitForTimeout(400);
    await p.screenshot({ path: `${out}/keys_${look}_hover.png`, clip: { x: 760, y: 0, width: 520, height: 110 } });
    await p.click('#k-places'); await p.waitForTimeout(700);
    await p.hover('#places .place:nth-child(2)'); await p.waitForTimeout(400);
    await p.screenshot({ path: `${out}/panel_${look}.png`, clip: { x: 880, y: 0, width: 400, height: 470 } });
    await p.mouse.click(300, 500); await p.waitForTimeout(400);
  }
  console.log(logs.join('\n') || 'no errors');
  await b.close();
})();
