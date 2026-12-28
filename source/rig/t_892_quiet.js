// node rig/t_892_quiet.js <page url> <ingenium|phaistos> [--shots DIR]
// 8.92 (Phaistos 3.86): the Quiet Screen 5.0. The owner's words (26 December 2026): "The waterfalls are all still weirdly placed and
// also look really fake." Of the previews: "Release all four".
// - the screen carries its birds, its things, its clouds and its moon; the nine flowers and three boats (beside the page, or in it); the
//   old film of the falls gone; the places' blocks are the ten cities and the lake, no other;
// - the three largest lands (the elven valley, Velaris and the lake) can wait beside the page: each is fetched when it is first wanted,
//   and then carries its filmed falls (cut), its Day picture and its still picture, or for the lake its Day and its Night;
// - the list of places names the four quiet scenes under their own heading, in English and in French;
// - each of the six new places chosen by Night and by Day: its land drawn in that look, the breathing words said for a scene, no error.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const path = require('path'); const fs = require('fs');
const URL_ = process.argv[2], APP = process.argv[3];
if (!URL_ || !/^(ingenium|phaistos)$/.test(APP || '')) { console.log('usage: node t_892_quiet.js <url> <ingenium|phaistos> [--shots DIR]'); process.exit(2); }
const si = process.argv.indexOf('--shots'), shots = si > 0 ? process.argv[si + 1] : null;
if (shots) fs.mkdirSync(shots, { recursive: true });
let pass = 0, fail = 0;
function check(name, ok, info) { if (ok) { pass++; console.log('ok   ' + name); } else { fail++; console.log('FAIL ' + name + (info !== undefined ? '  ' + JSON.stringify(info).slice(0, 700) : '')); } }
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const CITIES = ['alexandria', 'thebes', 'babylon', 'tenochtitlan', 'minoan', 'angkor', 'citadelle', 'vale', 'isle', 'city'];
const SCENES = ['moonlake', 'mistlake', 'dusklake', 'lanternlake'];
const NAMES = { en: ['Moonlit lake', 'Moon in mist', 'Dusk', 'Lantern'], fr: ['Lac au clair de lune', 'Lune dans la brume', 'Crépuscule', 'Lanterne'] };
const HEAD = { en: 'Quiet scenes', fr: 'Scènes calmes' };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(() => {
    const gc = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function (k, o) { if (/webgl/.test(k) && o) { o = Object.assign({}, o); delete o.failIfMajorPerformanceCaveat; } return gc.call(this, k, o); };
  });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 300)));
  await p.goto(URL_, { waitUntil: 'load', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 200 });
  await wait(3000);
  // the door, as a first visit meets it
  const cb = await p.$('input[type=checkbox]:visible'); if (cb) { await cb.check(); await wait(200); const g = await p.$('button:has-text("I agree")'); if (g) await g.click(); await wait(1500); }
  const k = p.locator('button,[role=button]').filter({ hasText: 'Opens straight away' }).first(); if (await k.count()) await k.click();
  await wait(2500);
  await p.evaluate(() => { try { IngLang.set('en'); } catch (e) {} try { state.theme = 'night'; applyTheme(); saveState(); } catch (e) {} try { tourEnd(); } catch (e) {} });
  await wait(2000);
  const blk = () => p.evaluate(() => {
    const one = (id) => { const e = document.getElementById('ing-quiet-place-' + id); if (!e) return { here: false };
      let j = null; try { j = JSON.parse(e.textContent); } catch (x) {}
      return { here: true, waits: !!e.getAttribute('data-defer'), cut: !!(j && /^data:image\/webp/.test(j.cut || '')), day: !!(j && j.day), still: !!(j && j.still), land: !!(j && j.land) }; };
    return { vale: one('vale'), city: one('city'), lake: one('lake') }; });
  const v = await p.evaluate(() => ({
    wired: !!(window.IngQuiet && IngQuiet.screen),
    data: ['qsc-bird-data', 'qsc-ob-data', 'qsc-clouds-data', 'qsc-moon-data'].filter((id) => document.getElementById(id)).length,
    flowersHere: !!document.getElementById('ing-scene-qsc-flowers'),
    film: !!document.getElementById('qsc-falls-data'),
    blocks: [...document.querySelectorAll('[id^="ing-quiet-place-"]')].map((e) => e.id.replace('ing-quiet-place-', '')),
    words: window.QuietScreen && QuietScreen.words ? { scenes: QuietScreen.words.scenes, placeS: QuietScreen.words.placeS, placesS: QuietScreen.words.placesS } : null }));
  check('the screen is wired, and carries its birds, its things, its clouds and its moon', v.wired && v.data === 4, v);
  const fl = await p.evaluate(() => (window.ingFill ? ingFill('ing-scene-qsc-flowers') : Promise.resolve(document.getElementById('ing-scene-qsc-flowers')))
    .then((e) => { try { return Object.keys(JSON.parse(e.textContent)).length; } catch (x) { return 0; } }, (x) => 'error: ' + (x && x.message)));
  check('the nine flowers and the three boats are carried (' + fl + ')', fl === 12, fl);
  check('the film of the falls carried since 4.4 is gone', !v.film, v.film);
  check('the places\' blocks are the ten cities and the lake, no other', JSON.stringify(v.blocks.slice().sort()) === JSON.stringify(CITIES.concat(['lake']).sort()), v.blocks);
  const b0 = await blk();
  if (APP === 'phaistos') check('Phaistos: the elven valley, Velaris and the lake wait beside the page, as their files', b0.vale.waits && b0.city.waits && b0.lake.waits, b0);
  // fetch them as the screen does the first time each is wanted
  const got = await p.evaluate(() => Promise.all(['vale', 'city', 'lake'].map((id) => (window.ingFill ? ingFill('ing-quiet-place-' + id) : Promise.resolve(null)).then(() => 'ok', (x) => 'error: ' + (x && x.message)))));
  check('each land that waits is fetched without an error', got.every((x) => x === 'ok'), got);
  const b1 = await blk();
  check('the elven valley carries its filmed falls, its Day and its still pictures', b1.vale.cut && b1.vale.day && b1.vale.still && !b1.vale.waits, b1.vale);
  check('Velaris carries its filmed fall, its Day and its still pictures', b1.city.cut && b1.city.day && b1.city.still && !b1.city.waits, b1.city);
  check('the lake of the four scenes, by Night and by Day', b1.lake.land && b1.lake.day && !b1.lake.waits, b1.lake);
  check('the screen\'s words for the scenes (English, its own)', v.words && v.words.scenes === 'Quiet scenes', v.words);
  // the list of places, in English and in French
  for (const L of ['en', 'fr']) {
    await p.evaluate((L) => { IngLang.set(L); }, L); await wait(1200);
    await p.evaluate(() => { IngQuiet.open(); }); await wait(2500);
    const r = await p.evaluate(() => { const key = document.getElementById('ingQuiet-place'); if (key) key.click(); return null; });
    await wait(900);
    const t = await p.evaluate(() => { const l = document.getElementById('ingQuiet-places'); return l ? l.innerText : ''; });
    check(L + ': the list of places has the heading ' + HEAD[L], t.indexOf(HEAD[L]) >= 0, t.slice(0, 400));
    check(L + ': it names the four quiet scenes, ' + NAMES[L].join(', '), NAMES[L].every((n) => t.indexOf(n) >= 0), t.slice(-300));
    await p.keyboard.press('Escape'); await wait(400); await p.evaluate(() => { try { IngQuiet.close(); } catch (e) {} }); await wait(800);
  }
  await p.evaluate(() => { IngLang.set('en'); }); await wait(1000);
  await p.evaluate(() => { IngQuiet.open(); }); await wait(1500);
  const S = () => p.evaluate(() => { const QS = IngQuiet.screen, x = QS.scene(), el = document.getElementById('ingQuiet');
    return { open: x.open, land: x.land && { ready: x.land.ready, fade: x.land.fade }, day: el && el.getAttribute('data-qsc-day'), night: el && el.getAttribute('data-qsc-night'),
      place: QS.place(), small: ((el && el.querySelector('.qsc-small')) || {}).textContent || '', err: x.err || null }; });
  const ready = async (id, ms) => { const t0 = Date.now(); let s; do { await wait(250); s = await S(); } while (!(s.place === id && s.land && s.land.ready && s.land.fade >= 1) && Date.now() - t0 < ms); return s; };
  for (const look of ['night', 'day']) {
    if (look === 'day') { await p.evaluate(() => { state.theme = 'day'; applyTheme(); saveState(); }); await wait(1500); }
    for (const id of ['vale', 'city'].concat(SCENES)) {
      const before = errs.length;
      await p.evaluate((id) => IngQuiet.screen.choose(id), id); let s = await ready(id, 30000); await wait(1200); s = await S();
      check(look + ', ' + id + ': chosen, its land drawn' + (look === 'day' ? ' in its Day look' : ''), s.place === id && s.land && s.land.ready && (look === 'day' ? s.day === '1' : s.night === '1'), s);
      if (SCENES.indexOf(id) >= 0) check(look + ', ' + id + ': its breathing words are said (' + s.small.slice(0, 80) + ')', s.small.length > 20, s.small);
      check(look + ', ' + id + ': no page error', errs.length === before, errs.slice(before));
      if (shots) await p.screenshot({ path: path.join(shots, 'q892_' + APP + '_' + look + '_' + id + '.png') });
    }
  }
  check('no page error at all', errs.length === 0, errs);
  await b.close();
  console.log((fail ? 'FAILED ' : 'PASSED ') + pass + '/' + (pass + fail));
  process.exit(fail ? 1 : 0);
})();
