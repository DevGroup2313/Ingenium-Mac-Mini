// shot_real.js URL OUTDIR : the realism views, Day and Night
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, OUT] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  const logs = [];
  p.on('console', m => { if (m.type() === 'error') logs.push(m.type() + ': ' + m.text().slice(0, 900)); });
  p.on('pageerror', e => logs.push('pageerror: ' + String(e).slice(0, 600)));
  await p.goto(URL_, { timeout: 120000 });
  try { await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 }); } catch (e) { logs.push('timeout waiting for live'); }
  await p.waitForTimeout(1500);
  const views = JSON.parse(process.env.VIEWS || '[]');
  for (const v of views) {
    await p.evaluate(l => window.__urbs.look(l), v.look || 'day');
    await p.evaluate(v => window.__urbs.go({ name: v.name, x: v.x, z: v.z, yaw: v.yaw || 0, pitch: v.pitch || 0, fov: v.fov || 0 }), v);
    await p.waitForTimeout(v.wait || 2500);
    await p.screenshot({ path: `${OUT}/${v.name}.png`, timeout: 300000 });
    console.log(v.name, JSON.stringify(await p.evaluate(() => window.__urbs.state())));
  }
  console.log(logs.slice(0, 12).join('\n'));
  await b.close();
})();
