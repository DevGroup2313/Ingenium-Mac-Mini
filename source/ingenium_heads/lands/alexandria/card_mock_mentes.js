// The Mentes card on the real page (Ingenium, page "models"), by Day or by Night, before Alexandria: the Library and its lighthouse fill
// the card with no veil and no shading of any kind (her words of the head cards: "I HATE THAT LOOK"); the words read through a soft halo
// round the letters (light by Day, dark by Night); the turret a little smaller and further right, so that the Library and the Pharos stand
// clear between the words and the turret. The engine's panel stays as it is.
// usage: node card_mock_mentes.js URL day|night PICTURE.jpg OUT.png [scale] [pack.js]
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL0, THEME, IMG, OUT, SCALE, PACK] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: +(SCALE || 1) });
  if (PACK && fs.existsSync(PACK)) await ctx.addInitScript({ content: fs.readFileSync(PACK, 'utf8') });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 140)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate((th) => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {}
    try { setTheme(th); } catch (e) {} document.body.setAttribute('data-theme', th); go('models'); }, THEME);
  await p.waitForTimeout(3500);
  const data = 'data:image/jpeg;base64,' + fs.readFileSync(IMG).toString('base64');
  const box = await p.evaluate(([data, night]) => {
    const card = document.querySelector('#page-models .tr-head');
    for (const [k, v] of [['background-image', 'url(' + data + ')'], ['background-size', 'cover'], ['background-position', 'center'], ['background-repeat', 'no-repeat']])
      card.style.setProperty(k, v, 'important');
    const halo = night ? '0 0 10px rgba(10,6,22,.85), 0 0 3px rgba(10,6,22,.75)' : '0 0 10px rgba(255,255,255,.85), 0 0 3px rgba(255,255,255,.75)';
    const halo2 = night ? '0 0 1px rgba(10,6,22,1), 0 0 3px rgba(10,6,22,1), 0 0 7px rgba(10,6,22,.95), 0 0 12px rgba(10,6,22,.8)'
      : '0 0 1px #fff, 0 0 2px #fff, 0 0 4px #fff, 0 0 8px rgba(255,255,255,.95), 0 0 14px rgba(255,255,255,.85)';
    const st = document.createElement('style');
    st.textContent = '#page-models .tr-head .ihx-i3-models{translate:' + (window.__TX || 80) + 'px 0 !important;scale:' + (window.__SC || 0.84) + ' !important}';
    document.head.appendChild(st);
    // the words on the picture: the eyebrow, the title, the lede, the turret's line; the caption under the turret (a halo only)
    const words = [...card.querySelectorAll('h1, .lede, .tr-how')]; const eb = [...card.querySelectorAll('span')].find((s) => /turret/i.test(s.textContent) && s.getBoundingClientRect().y < card.getBoundingClientRect().y + 70);
    if (eb) { words.push(eb); if (!night) eb.style.setProperty('color', 'rgb(74,62,94)', 'important'); }
    words.forEach((el) => { el.style.setProperty('text-shadow', halo, 'important'); el.querySelectorAll('*').forEach((c) => c.style.setProperty('text-shadow', halo, 'important')); });
    card.querySelectorAll('.tr-how, .ihx-i3-say').forEach((el) => { el.style.setProperty('text-shadow', halo2, 'important'); if (!night) el.style.setProperty('color', 'rgb(34,26,46)', 'important'); });
    const q = card.getBoundingClientRect(); return { x: q.x, y: q.y, width: q.width, height: q.height };
  }, [data, THEME === 'night']);
  await p.mouse.move(5, 890); await p.waitForTimeout(2500);
  await p.screenshot({ path: OUT, clip: { x: box.x - 6, y: box.y - 6, width: box.width + 12, height: box.height + 12 } });
  console.log(JSON.stringify({ shot: OUT, box, errs: errs.slice(0, 3) }));
  await b.close();
})().catch(e => { console.error(e.message); process.exit(2); });
