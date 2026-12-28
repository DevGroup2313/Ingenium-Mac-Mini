// stills.js URL OUTDIR VIEWS_JSON : the still pictures (1920x1080, the city only: every key and panel hidden)
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, OUT, VJ] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const logs = [];
  p.on('pageerror', e => logs.push('pageerror: ' + String(e).slice(0, 600)));
  await p.goto(URL_, { timeout: 120000 });
  try { await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 }); } catch (e) { logs.push('timeout waiting for live'); }
  await p.waitForTimeout(1500);
  await p.evaluate(() => { const c = document.getElementById('urbs');
    document.querySelectorAll('body *').forEach(e => { if (e !== c && !e.contains(c)) e.style.visibility = 'hidden'; }); });
  for (const v of JSON.parse(VJ)) {
    await p.evaluate(l => window.__urbs.look(l), v.look || 'day');
    if (v.clock !== undefined) await p.evaluate(t => window.__urbs.clock(t), v.clock);
    await p.evaluate(v => window.__urbs.go({ name: v.name, x: v.x, z: v.z, yaw: v.yaw || 0, pitch: v.pitch || 0 }), v);
    await p.waitForTimeout(v.wait || 4000);
    await p.screenshot({ path: `${OUT}/${v.name}.png` });
    console.log(v.name, JSON.stringify(await p.evaluate(() => window.__urbs.state())));
  }
  console.log(logs.slice(0, 30).join('\n'));
  await b.close();
})();
