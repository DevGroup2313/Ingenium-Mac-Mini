// embed_test.js APPFILE OUTPREFIX : open the app copy as the apps do (modules/r447.js: the page dressed with STREET_EMBED, a blob in a
// sandboxed frame), wait for it to go live, look by Day, tell it Night, press its back key, and report what came back
const pw = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
const [FILE, OUT] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  const logs = [];
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') logs.push(m.type() + ': ' + m.text().slice(0, 300)); });
  p.on('pageerror', e => logs.push('pageerror: ' + String(e).slice(0, 300)));
  await p.route('http://host.test/app.html', r => r.fulfill({ body: fs.readFileSync(FILE), contentType: 'text/html; charset=utf-8' }));
  await p.route('http://host.test/', r => r.fulfill({ contentType: 'text/html', body: `<!doctype html><html><head><meta charset="utf-8">
<style>html,body{margin:0;height:100%;background:#0c121d}iframe{position:fixed;inset:0;width:100%;height:100%;border:0}</style></head><body>
<script>
window.__closed = false;
addEventListener('message', e => { if (e.data && e.data.street === 'close') window.__closed = true; });
(async () => {
  const html = await (await fetch('/app.html')).text();
  const cfg = '<script>window.STREET_EMBED=' + JSON.stringify({ look: 'day', back: 'Back to the Quiet screen' }) + ';<\\/script>';
  const at = html.indexOf('<head>');
  window.__at = at;
  const dressed = html.slice(0, at + 6) + cfg + html.slice(at + 6);
  const f = document.createElement('iframe');
  f.setAttribute('sandbox', 'allow-scripts allow-same-origin');
  f.src = URL.createObjectURL(new Blob([dressed], { type: 'text/html;charset=utf-8' }));
  document.body.appendChild(f); window.__f = f;
})();
</script></body></html>` }));
  await p.goto('http://host.test/', { timeout: 120000 });
  const live = () => p.evaluate(() => { try { const w = window.__f.contentWindow; return w.__urbs ? w.__urbs.state().mode : 'none'; } catch (e) { return 'err ' + e; } });
  let st = 'none';
  for (let i = 0; i < 300 && !['live', 'still'].includes(st); i++) { await p.waitForTimeout(1000); st = await live(); }
  console.log('head at', await p.evaluate(() => window.__at), 'mode', st);
  await p.waitForTimeout(3000);
  await p.screenshot({ path: OUT + '_day.png' });
  await p.evaluate(() => window.__f.contentWindow.postMessage({ street: 'look', look: 'night' }, '*'));
  await p.waitForTimeout(4000);
  console.log('after look message', JSON.stringify(await p.evaluate(() => window.__f.contentWindow.__urbs.state())));
  await p.screenshot({ path: OUT + '_night.png' });
  const fr = p.frames().find(f => f !== p.mainFrame());
  console.log('frames in 5 s:', await fr.evaluate(() => new Promise(r => { let n = 0; const t0 = performance.now(); (function f() { n++; if (performance.now() - t0 < 5000) requestAnimationFrame(f); else r(n); })(); })));
  await p.waitForTimeout(8000);
  await p.screenshot({ path: OUT + '_night2.png' });
  console.log('back key:', JSON.stringify(await fr.evaluate(() => { const k = document.getElementById('k-back'); if (!k) return 'none'; const r = k.getBoundingClientRect(); const e = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return { r: [r.x, r.y, r.width, r.height], hidden: k.hidden, top: e ? (e.id || e.className || e.tagName) : null, vis: getComputedStyle(k).visibility, pe: getComputedStyle(k).pointerEvents }; })));
  const t0 = Date.now();
  try { await fr.click('#k-back', { timeout: 90000 }); console.log('clicked in', Date.now() - t0, 'ms'); }
  catch (e) { console.log('click failed after', Date.now() - t0, 'ms:', String(e).split('\n').slice(0, 6).join(' | ')); await fr.evaluate(() => document.getElementById('k-back').click()); console.log('script click done'); }
  await p.waitForTimeout(1000);
  console.log('back key handed the screen back:', await p.evaluate(() => window.__closed));
  console.log(logs.filter(l => !/GPU stall|parallel_shader/.test(l)).slice(0, 12).join('\n'));
  await b.close();
})();
