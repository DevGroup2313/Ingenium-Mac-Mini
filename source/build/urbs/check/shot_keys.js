// shot_keys.js URL OUTDIR : the keys by Day and Night, closed and open, then the lane and way views (shadow check)
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, OUT] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  const logs = [];
  p.on('console', m => { if (m.type() === 'error') logs.push(m.type() + ': ' + m.text().slice(0, 300)); });
  p.on('pageerror', e => logs.push('pageerror: ' + String(e).slice(0, 300)));
  await p.goto(URL_, { timeout: 120000 });
  try { await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 }); } catch (e) { logs.push('timeout waiting for live'); }
  await p.waitForTimeout(1500);
  const views = [
    { name: 'lane', look: 'day', x: -80, z: -190, yaw: 1.2, pitch: 0 },
    { name: 'way', look: 'day', x: -57, z: -167, yaw: 0, pitch: 0.035 },
    { name: 'way_n', look: 'night', x: -57, z: -167, yaw: 0, pitch: 0.035 },
  ];
  for (const v of views) {
    await p.evaluate(l => window.__urbs.look(l), v.look);
    await p.evaluate(v => window.__urbs.go({ name: v.name, x: v.x, z: v.z, yaw: v.yaw, pitch: v.pitch }), v);
    await p.waitForTimeout(2500);
    await p.screenshot({ path: `${OUT}/${v.name}.png` });
    if (v.name !== 'lane') {
      await p.click('#k-places'); await p.waitForTimeout(500);
      await p.screenshot({ path: `${OUT}/${v.name}_open.png` });
      await p.mouse.click(640, 600); await p.waitForTimeout(300);
      await p.hover('#k-places'); await p.waitForTimeout(400);
      await p.screenshot({ path: `${OUT}/${v.name}_hover.png`, clip: { x: 1000, y: 0, width: 280, height: 70 } });
      await p.mouse.move(640, 400);
    }
    const r = await p.evaluate(() => { const d = document.querySelector('.dock').getBoundingClientRect(); return [d.x, d.y, d.width, d.height].map(Math.round); });
    console.log(v.name, 'dock', JSON.stringify(r));
  }
  console.log(logs.slice(0, 20).join('\n'));
  await b.close();
})();
