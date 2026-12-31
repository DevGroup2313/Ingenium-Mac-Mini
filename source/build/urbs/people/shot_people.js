// shot_people.js URL OUT.png : the live city with townspeople added (SPEC in the environment, JSON)
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_, OUT] = process.argv.slice(2);
const S = JSON.parse(process.env.SPEC);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: S.w || 1100, height: S.h || 620 }, deviceScaleFactor: S.dpr || 1 });
  const logs = [];
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') logs.push(m.type() + ': ' + m.text().slice(0, 400)); });
  p.on('pageerror', e => logs.push('pageerror: ' + String(e).slice(0, 600)));
  await p.goto(URL_, { timeout: 120000 });
  try { await p.waitForFunction(() => window.__urbs && window.__urbs.state().mode !== 'boot', null, { timeout: 300000, polling: 1000 }); } catch (e) { logs.push('timeout waiting for live'); }
  await p.waitForTimeout(1000);
  await p.evaluate(l => window.__urbs.look(l), S.look || 'day');
  await p.evaluate(c => window.__urbs.go(c), S.cam);
  for (const f of S.people) {
    const n = await p.evaluate(f => window.__urbs.people.add(f), f);
  }
  await p.evaluate(() => window.__urbs.people.hold(true));
  await p.waitForTimeout(S.wait || 3000);
  await p.evaluate(() => window.__urbs.draw());
  await p.waitForTimeout(500);
  await p.screenshot({ timeout: 300000, path: OUT, type: OUT.endsWith('.jpg') ? 'jpeg' : 'png', quality: OUT.endsWith('.jpg') ? 88 : undefined });
  console.log('state', JSON.stringify(await p.evaluate(() => window.__urbs.state())), 'people', await p.evaluate(() => window.__urbs.people.count()));
  console.log(logs.slice(0, 15).join('\n'));
  await b.close();
})();
