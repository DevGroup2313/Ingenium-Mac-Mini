// Ingenium 9.10: Mentes's head before Alexandria (modules/r467.js), its turret in gold (instruments/ing_inst_img.json), and Concordia's
// Night with its moon set right (modules/r465.js). Her words (30 December 2026): "Mentes next"; "The moon is still wrong and looks
// smudged"; "There is still this weird circle effect around the moon, please fix it"; "Mentes with gold".
// By Day and by Night, on Mentes: the card's background is Alexandria's own picture for that look, the very one the module carries, and
// it changes the moment the theme does; no veil, no gradient, no blur laid over the picture behind the words; a halo round the words;
// the words in their colours for each look (readable on the sky); the turret a little smaller and further right, and drawn in gold.
// On Concordia by Night: the picture is the one with the moon set right. No page error.
//   node rig/t_910_mentes.js <page url> <out dir for pictures (checks only)> [--inject]
// --inject: lay r465.js, r467.js and the turret of ing_inst_img.json onto an older page (to check them before a page is built).
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path');
const [URL0, OUT] = process.argv.slice(2); const INJECT = process.argv.includes('--inject');
const MOD = path.join(__dirname, '..', 'build', 'modules');
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + String(d).slice(0, 300))); };
const tails = (file, sel) => {   // the last characters of each picture the module carries, by Day and by Night
  const s = fs.readFileSync(path.join(MOD, file), 'utf8'); const out = {};
  for (const [th, re] of [['day', new RegExp('html body ' + sel + '\\{background:url\\(data:image/webp;base64,([A-Za-z0-9+/=]+)\\)')],
    ['night', new RegExp('html body\\[data-theme="night"\\] ' + sel + '\\{background:url\\(data:image/webp;base64,([A-Za-z0-9+/=]+)\\)')]]) {
    const m = s.match(re); out[th] = m ? m[1].slice(-80) : null; }
  return out; };
const MENTES = tails('r467.js', '#page-models#page-models \\.tr-head\\.ihx-has-i3');
const CONCORDIA = tails('r465.js', '#page-blend#page-blend \\.bx-head\\.ihx-has-i3');
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  if (INJECT) {
    // the whole of the instruments' pictures as the build carries them (the page keeps a set given before it loads)
    await ctx.addInitScript({ content: 'window.ING_INST_IMG=' + fs.readFileSync(path.join(MOD, '..', 'instruments', 'ing_inst_img.json'), 'utf8') + ';' });
  }
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 160)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  if (INJECT) for (const f of ['r465.js', 'r467.js']) {
    const css = fs.readFileSync(path.join(MOD, f), 'utf8').replace(/^\s*<style[^>]*>/, '').replace(/<\/style>\s*$/, '');
    await p.evaluate((css) => { const st = document.createElement('style'); st.textContent = css; document.body.appendChild(st); }, css);   // last, as the module stands after the page's own
  }
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} go('models'); });
  await p.waitForTimeout(3000);
  const setTheme_ = (th) => p.evaluate((th) => { try { if (typeof setTheme === 'function') setTheme(th); } catch (e) {} document.body.setAttribute('data-theme', th); }, th);
  const seen = {};
  const WANT = { day: { how: 'rgb(34, 26, 46)', brow: 'rgb(74, 62, 94)', halo: '255, 255, 255' },
                 night: { how: 'rgb(211, 201, 227)', brow: 'rgb(154, 143, 176)', say: 'rgb(201, 180, 240)', halo: '10, 6, 22' } };
  for (const th of ['day', 'night']) {
    await setTheme_(th);
    // the picture follows the theme at once: read it at the next frame, before anything else has run
    const at_once = await p.evaluate(() => new Promise((res) => requestAnimationFrame(() => res(getComputedStyle(document.querySelector('#page-models .tr-head')).backgroundImage.slice(-90)))));
    await p.waitForTimeout(2500);
    const r = await p.evaluate(() => {
      const card = document.querySelector('#page-models .tr-head'); const cs = getComputedStyle(card); const over = [];
      for (const el of [card, card.querySelector('.tr-words')]) {
        if (!el) continue;
        for (const ps of [null, '::before', '::after']) {
          const s = getComputedStyle(el, ps);
          const veil = (el !== card && s.backgroundImage !== 'none') || /gradient/.test(s.backgroundImage) || (s.backdropFilter && s.backdropFilter !== 'none') || (el !== card && !/rgba\(0, 0, 0, 0\)|transparent/.test(s.backgroundColor));
          if (veil && !(ps && s.content === 'none')) over.push((String(el.className) + (ps || '')).slice(0, 40) + ': ' + (s.backgroundImage.slice(0, 50) + ' ' + s.backgroundColor + ' ' + s.backdropFilter));
        }
      }
      const g = (sel) => card.querySelector(sel); const c = (sel, k) => { const e = g(sel); return e ? getComputedStyle(e)[k] : 'none'; };
      const i3 = getComputedStyle(g('.ihx-i3-models'));
      return { bg: cs.backgroundImage, over, halo: [c('h1.page-title', 'textShadow'), c('.lede', 'textShadow'), c('.tr-eyebrow span', 'textShadow')],
        how: c('.tr-how', 'color'), howHalo: c('.tr-how', 'textShadow'), brow: c('.tr-eyebrow span', 'color'), say: c('.ihx-i3-say', 'color'),
        tr: i3.translate, sc: i3.scale, turretSize: (() => { const k = document.body.getAttribute('data-theme') === 'night' ? 'night' : 'day';
          if (window.ING_INST_IMG && window.ING_INST_IMG.turret) return window.ING_INST_IMG.turret[k].size;
          // 9.18: the gold pictures in the page's own block (whole in a whole page; in the repositories' form, in the file beside it)
          const el = document.getElementById('ing-scene-instruments'), tx = el ? (el.textContent || '').trim() : '';
          if (tx.charAt(0) === '{') { try { return JSON.parse(tx).turret[k].size; } catch (e) { return 'unread: ' + e.message; } }
          return -1; })() };
    });
    const W = WANT[th]; seen[th] = r.bg.slice(-90);
    ok(/data:image\/webp/.test(r.bg) && MENTES[th] && r.bg.includes(MENTES[th]), th + ': Mentes shows Alexandria\'s own picture for this look', r.bg.slice(0, 60));
    ok(at_once === r.bg.slice(-90), th + ': the picture follows the theme at once');
    ok(r.over.length === 0, th + ': no veil, gradient or blur laid over the picture behind the words', r.over.join(' | '));
    ok(r.halo.every((h) => h.includes(W.halo)), th + ': a halo round the title, the lede and the eyebrow', r.halo.join(' | '));
    ok(r.how === W.how && r.howHalo.includes(W.halo), th + ': the turret\'s line in its colour, with its halo', r.how + ' ' + r.howHalo.slice(0, 50));
    ok(r.brow === W.brow, th + ': the eyebrow in its colour', r.brow);
    if (W.say) ok(r.say === W.say, th + ': the turret\'s caption in the page\'s Night colour', r.say);
    ok(r.tr === '80px' && r.sc === '0.84', th + ': the turret a little smaller and further right', r.tr + ' ' + r.sc);
    // the built page keeps the instruments' pictures in a file beside it (carried-ing-scene-instruments.txt), fetched once: read it there
    if (r.turretSize === -1) { try { const j = await (await fetch(new URL('carried-ing-scene-instruments.txt', URL0))).json(); r.turretSize = j.turret[th].size; } catch (e) { r.turretSize = 'unread: ' + e.message; } }
    ok(r.turretSize === 1100, th + ': the turret\'s pictures are the gold ones', r.turretSize);
    const box = await p.evaluate(() => { const e = document.querySelector('#page-models .ihx-i3-models'); const q = e.getBoundingClientRect(); return { x: q.x, y: q.y, w: q.width, h: q.height }; });
    const shot = await p.screenshot({ clip: { x: Math.round(box.x), y: Math.round(box.y), width: Math.round(Math.min(box.w, 1440 - box.x)), height: Math.round(box.h) } });
    const gold = await p.evaluate(async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const cv = document.createElement('canvas'); cv.width = im.width; cv.height = im.height;
      const x = cv.getContext('2d'); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, cv.width, cv.height).data; let warm = 0, cool = 0;
      for (let i = 0; i < d.length; i += 16) { const R = d[i], G = d[i + 1], B = d[i + 2]; const mx = Math.max(R, G, B), mn = Math.min(R, G, B); if (mx - mn < 25 || mx < 70) continue;
        if (R > B + 25 && G > B + 10) warm++; else if (B > R + 25) cool++; }
      return { warm, cool }; }, shot.toString('base64'));
    ok(gold.warm > 400, th + ': the turret drawn in gold', JSON.stringify(gold));
    if (OUT) { const q = await p.evaluate(() => { const r = document.querySelector('#page-models .tr-head').getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; });
      await p.screenshot({ path: path.join(OUT, 'mentes_' + th + '.png'), clip: { x: q.x - 6, y: q.y - 6, width: q.w + 12, height: q.h + 12 } }); }
  }
  ok(seen.day && seen.night && seen.day !== seen.night, 'Mentes: Day and Night are two different pictures');
  // Concordia by Night: the picture with the moon set right
  await p.evaluate(() => go('blend')); await p.waitForTimeout(2500);
  const cbg = await p.evaluate(() => getComputedStyle(document.querySelector('#page-blend .bx-head')).backgroundImage);
  ok(CONCORDIA.night && cbg.includes(CONCORDIA.night), 'night: Concordia shows the picture with its moon set right');
  const mv = await p.evaluate(() => { const e = document.querySelector('#page-blend .ihx-i3-blend'); if (!e) return 'none'; const q = e.getBoundingClientRect();
    const im = e.querySelectorAll('img, canvas'); return { w: Math.round(q.width), h: Math.round(q.height), drawn: im.length }; });
  ok(mv !== 'none' && mv.w > 200 && mv.drawn > 0, 'night: Concordia\'s movement is there beside the words', JSON.stringify(mv));
  if (OUT) { const q = await p.evaluate(() => { const r = document.querySelector('#page-blend .bx-head').getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; });
    await p.screenshot({ path: path.join(OUT, 'concordia_night.png'), clip: { x: q.x - 6, y: q.y - 6, width: q.w + 12, height: q.h + 12 } }); }
  await setTheme_('day'); await p.evaluate(() => go('models')); await p.waitForTimeout(1500);
  const back = await p.evaluate(() => getComputedStyle(document.querySelector('#page-models .tr-head')).backgroundImage.slice(-90));
  ok(back === seen.day, 'Mentes returns to its Day picture with the Day theme');
  ok(errs.length === 0, 'no page error', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(1); });
