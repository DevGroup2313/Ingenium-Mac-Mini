const pw = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const out = process.argv[3];
  const logs = [];
  for (const look of ['day', 'night']) {
    const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
    p.on('pageerror', e => logs.push('pageerror: ' + e));
    await p.addInitScript(l => { window.STREET_EMBED = { look: l, back: 'Quiet Screen' }; }, look);
    await p.goto(process.argv[2], { timeout: 120000 });
    await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 });
    await p.waitForTimeout(3000);
    await p.screenshot({ path: `${out}/phone_${look}.png` });
    await p.tap('#k-places'); await p.waitForTimeout(800);
    await p.screenshot({ path: `${out}/phone_${look}_places.png` });
    await p.close();
  }
  console.log(logs.join('\n') || 'no errors');
  await b.close();
})();
