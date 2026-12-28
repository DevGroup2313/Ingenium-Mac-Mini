// shot2.js URL OUTDIR VIEWS_JSON : each view {name, look, x, z, yaw, pitch, wait}
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, OUT, VJ] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: +(process.env.W||1280), height: +(process.env.H||720) }, deviceScaleFactor: 1 });
  const logs = [];
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') logs.push(m.type() + ': ' + m.text().slice(0, 600)); });
  p.on('pageerror', e => logs.push('pageerror: ' + String(e).slice(0, 600)));
  p.on('requestfailed', r => logs.push('failed: ' + r.url().slice(0, 200)));
  p.on('response', r => { if (r.status() >= 400) logs.push('http ' + r.status() + ' ' + r.url().slice(0, 200)); });
  await p.goto(URL_, { timeout: 120000 });
  try { await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 }); } catch (e) { logs.push('timeout waiting for live'); }
  await p.waitForTimeout(1500);
  for (const v of JSON.parse(VJ)) {
    await p.evaluate(l => window.__urbs.look(l), v.look || 'day');
    if (v.clock !== undefined) await p.evaluate(t => window.__urbs.clock(t), v.clock);
    await p.evaluate(v => window.__urbs.go({ name: v.name, x: v.x, z: v.z, yaw: v.yaw || 0, pitch: v.pitch || 0 }), v);
    await p.waitForTimeout(v.wait || 2500);
    await p.screenshot({ path: `${OUT}/${v.name}.png` });
    console.log(v.name, JSON.stringify(await p.evaluate(() => window.__urbs.state())));
  }
  console.log(logs.slice(0, 30).join('\n'));
  await b.close();
})();
