// The Lector card on the real page (Ingenium, page "lector"), by Day or by Night, before Ephesus: the Library of Celsus at the foot of
// Curetes Street fills the card with no veil and no shading of any kind (her words of the head cards: "I HATE THAT LOOK"); the words read
// through a soft halo round the letters (light by Day, dark by Night); the fan of documents a little smaller and further right, so the
// Library stands clear between the words and the fan.
// usage: node card_batch_lector.js URL day|night PICTURE OUTDIR HEIGHT INSTRUMENT.png ...
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL0, THEME, IMG, OUTDIR, IH, ...INSTS] = process.argv.slice(2); const OUT = null, SCALE = 1, TX = 90, SC = 0.84; const path = require('path');
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: +(SCALE || 1) });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 140)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate((th) => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {}
    try { setTheme(th); } catch (e) {} document.body.setAttribute('data-theme', th); go('lector'); }, THEME);
  await p.waitForTimeout(3500);
  const ext = IMG.endsWith('.png') ? 'png' : 'jpeg';
  const data = 'data:image/' + ext + ';base64,' + fs.readFileSync(IMG).toString('base64');
  const inst = 'data:image/png;base64,' + fs.readFileSync(INSTS[0]).toString('base64');
  await p.evaluate(([w, r]) => { window.__IMW = w; window.__IMR = r; }, [+(process.env.IMW || 345), +(process.env.IMR || 34)]);
  const box = await p.evaluate(([data, night, tx, sc, inst, ih]) => {
    const card = document.querySelector('#page-lector .skh');
    const before = {};
    for (const ps of ['::before', '::after']) { const s = getComputedStyle(card, ps); before[ps] = s.content + ' | ' + s.backgroundImage.slice(0, 60) + ' | ' + s.backgroundColor; }
    for (const [k, v] of [['background-image', 'url(' + data + ')'], ['background-size', 'cover'], ['background-position', 'center'], ['background-repeat', 'no-repeat'], ['background-color', 'transparent']])
      card.style.setProperty(k, v, 'important');
    const halo = night ? '0 0 10px rgba(10,6,22,.85), 0 0 3px rgba(10,6,22,.75)' : '0 0 10px rgba(255,255,255,.85), 0 0 3px rgba(255,255,255,.75)';
    const halo2 = night ? '0 0 1px rgba(10,6,22,1), 0 0 3px rgba(10,6,22,1), 0 0 7px rgba(10,6,22,.95), 0 0 12px rgba(10,6,22,.8)'
      : '0 0 1px #fff, 0 0 2px #fff, 0 0 4px #fff, 0 0 8px rgba(255,255,255,.95), 0 0 14px rgba(255,255,255,.85)';
    const st = document.createElement('style');
    st.textContent = '#page-lector .skh .skh-obj{translate:' + tx + 'px 0 !important;scale:' + sc + ' !important}' +
      '#page-lector .skh::before,#page-lector .skh::after{background:none !important;box-shadow:none !important}';
    document.body.appendChild(st);
    const words = [...card.querySelectorAll('.skh-eyebrow, .skh-eyebrow *, .skh-title, .skh-title *, .skh-lede, .skh-lede *')];
    words.forEach((el) => el.style.setProperty('text-shadow', halo, 'important'));
    if (!night) card.querySelectorAll('.skh-eyebrow, .skh-eyebrow span').forEach((el) => el.style.setProperty('color', 'rgb(74,62,94)', 'important'));
    card.querySelectorAll('.skh-says, .skh-hint').forEach((el) => { el.style.setProperty('text-shadow', halo2, 'important'); if (!night) el.style.setProperty('color', 'rgb(34,26,46)', 'important'); });
    if (inst) {   // an instrument option in the fan's place: the fan hidden, the option's picture standing where it stood
      const obj = card.querySelector('.skh-obj'); obj.style.setProperty('visibility', 'hidden', 'important');
      if (getComputedStyle(card).position === 'static') card.style.position = 'relative';
      const im = document.createElement('img'); im.src = inst; im.alt = '';
      im.style.cssText = 'position:absolute;right:' + (+(window.__IMR || 34)) + 'px;top:50%;transform:translateY(-50%);height:' + ih + 'px;width:auto;max-width:' + (+(window.__IMW || 345)) + 'px;object-fit:contain;z-index:3;pointer-events:none';
      card.appendChild(im);
    }
    const q = card.getBoundingClientRect(); const o = card.querySelector('.skh-obj').getBoundingClientRect();
    return { x: q.x, y: q.y, width: q.width, height: q.height, before, fan: [o.x - q.x, o.width].map(Math.round) };
  }, [data, THEME === 'night', +(TX || 90), +(SC || 0.84), inst, +(IH || 380)]);
  await p.mouse.move(5, 890); await p.waitForTimeout(2500); if (inst) await p.waitForFunction(() => [...document.images].every((i) => i.complete), null, { timeout: 20000 });
  for (const f of INSTS) {
    const src = 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
    await p.evaluate((src) => { const im = [...document.querySelectorAll('#page-lector .skh > img')].pop(); im.src = src; }, src);
    await p.waitForFunction(() => [...document.images].every((i) => i.complete), null, { timeout: 20000 }); await p.waitForTimeout(400);
    const out = path.join(OUTDIR, path.basename(f).replace('.png', '_card.png'));
    await p.screenshot({ path: out, clip: { x: box.x - 6, y: box.y - 6, width: box.width + 12, height: box.height + 12 } });
  }
  console.log(JSON.stringify({ cards: INSTS.length, box: [box.x, box.y, box.width, box.height], errs: errs.slice(0, 3) }));
  await b.close();
})().catch(e => { console.error(e.message); process.exit(2); });
