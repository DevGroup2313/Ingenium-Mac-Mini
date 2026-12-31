// Vocatio's head card on a page (a scratch copy of Ingenium, page "career"), by Day or by Night, with a picture filling the card and
// the live compass standing in it: no veil and no shading (her words of the head cards: "I HATE THAT LOOK"); the words read through a
// soft halo round the letters (light by Day, dark by Night), as on Lector's card. An invented person only.
// usage: node card_vocatio.js URL day|night PICTURE|- OUT.png [TX] [SC]
//   PICTURE "-" keeps the card as the page draws it (to compare); TX moves the compass right (px), SC scales it.
const pw = require('playwright'); const fs = require('fs');
const [URL0, THEME, IMG, OUT, TX0, SC0] = process.argv.slice(2);
if (!URL0 || !THEME || !IMG || !OUT) { console.log('usage: node card_vocatio.js URL day|night PICTURE|- OUT.png [TX] [SC]'); process.exit(2); }
const TX = TX0 === undefined ? 0 : +TX0, SC = SC0 === undefined ? 1 : +SC0;
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true && window.IngStudios, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(1500);
  await p.evaluate((th) => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {}
    const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked); if (tick) tick.click();
    const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click();
    try { state.theme = th; applyTheme(); } catch (e) {} document.body.setAttribute('data-theme', th); }, THEME);
  await p.waitForTimeout(900);
  await p.evaluate(() => { go('career'); const S = IngCareer.state(); S.profile.name = 'Rosalind Okafor'; S.ui.room = 'mentor'; S.ui.show = 'work';
    if (window.IngCounsel) { IngCounsel.done = k => k === 'have' || k === 'record'; IngCounsel.next = () => 'want'; IngCounsel.state().stage = 'want'; } IngCareer.render(); });
  await p.waitForTimeout(3000);
  await p.evaluate(() => document.fonts && document.fonts.ready); await p.waitForTimeout(400);
  if (process.env.MODCSS) {   // the module itself (its <style> block), laid on the page as the build will lay it
    const m = fs.readFileSync(process.env.MODCSS, 'utf8'); const css = m.slice(m.indexOf('>') + 1, m.lastIndexOf('</style>'));
    await p.evaluate((css) => { const st = document.createElement('style'); st.id = 'mod-under-test'; st.textContent = css; document.head.appendChild(st); }, css);
    await p.waitForTimeout(1200);
    const hit = await p.evaluate(() => { const h = document.querySelector('#page-career section.skh.skv-head'); return h ? getComputedStyle(h).backgroundImage.slice(0, 30) : 'no head'; });
    console.log('module laid on the head:', hit);
  }
  const data = IMG === '-' ? null : 'data:image/' + (IMG.endsWith('.png') ? 'png' : IMG.endsWith('.webp') ? 'webp' : 'jpeg') + ';base64,' + fs.readFileSync(IMG).toString('base64');
  const box = await p.evaluate(([data, night, tx, sc]) => {
    const card = document.querySelector('#page-career .skh');
    if (!card) return null;
    if (data) {
      for (const [k, v] of [['background-image', 'url(' + data + ')'], ['background-size', 'cover'], ['background-position', 'center'], ['background-repeat', 'no-repeat'], ['background-color', 'transparent']])
        card.style.setProperty(k, v, 'important');
      const halo = night ? '0 0 10px rgba(10,6,22,.85), 0 0 3px rgba(10,6,22,.75)' : '0 0 10px rgba(255,255,255,.85), 0 0 3px rgba(255,255,255,.75)';
      const halo2 = night ? '0 0 1px rgba(10,6,22,1), 0 0 3px rgba(10,6,22,1), 0 0 7px rgba(10,6,22,.95), 0 0 12px rgba(10,6,22,.8)'
        : '0 0 1px #fff, 0 0 2px #fff, 0 0 4px #fff, 0 0 8px rgba(255,255,255,.95), 0 0 14px rgba(255,255,255,.85)';
      const st = document.createElement('style');
      st.textContent = '#page-career .skh .skh-obj{translate:' + tx + 'px 0 !important;scale:' + sc + ' !important}' +
        '#page-career .skh::before,#page-career .skh::after{background:none !important;box-shadow:none !important}';
      document.body.appendChild(st);
      [...card.querySelectorAll('.skh-eyebrow, .skh-eyebrow *, .skh-title, .skh-title *, .skh-lede, .skh-lede *')].forEach((el) => el.style.setProperty('text-shadow', halo, 'important'));
      if (!night) card.querySelectorAll('.skh-eyebrow, .skh-eyebrow span').forEach((el) => el.style.setProperty('color', 'rgb(74,62,94)', 'important'));
      card.querySelectorAll('.skh-says, .skh-hint, .skh-label').forEach((el) => { el.style.setProperty('text-shadow', halo2, 'important'); if (!night) el.style.setProperty('color', 'rgb(34,26,46)', 'important'); });
    }
    card.scrollIntoView({ block: 'start' }); window.scrollBy(0, -70);
    const q = card.getBoundingClientRect(), o = card.querySelector('.skh-obj'), r = o ? o.getBoundingClientRect() : null;
    return { x: q.x, y: q.y, width: q.width, height: q.height, obj: r ? [r.x - q.x, r.y - q.y, r.width, r.height].map(Math.round) : null,
      theme: document.body.getAttribute('data-theme'), compass: !!document.querySelector('#page-career .skv-dial') };
  }, [data, THEME === 'night', TX, SC]);
  if (!box) { console.error('no Vocatio card on the page'); process.exit(3); }
  await p.mouse.move(5, 890); await p.waitForTimeout(2500);
  const q = await p.evaluate(() => { const r = document.querySelector('#page-career .skh').getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; });
  await p.screenshot({ path: OUT, clip: { x: Math.max(0, q[0] - 6), y: Math.max(0, q[1] - 6), width: q[2] + 12, height: q[3] + 12 } });
  console.log(JSON.stringify({ box, errs: errs.slice(0, 3) }));
  await b.close();
})().catch(e => { console.error(e.message); process.exit(2); });
