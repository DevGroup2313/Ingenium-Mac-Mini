// node rig/t_867_visit.js <page url> [<folder for pictures>]
// 8.67: La Citadelle up close (the Quiet Screen 4.6's visit, with its pictures at last: thoughts/quiet_v3/visit, the two pictures the
// owner approved on 19 December 2026, by Day and by Night, and their motion map). With La Citadelle chosen, the screen shows its key,
// named in the language chosen; the key opens the visit over the whole screen, its pictures read from their block (ing-scene-citadelle,
// carried beside the master page); the visit is drawn by Day and by Night and follows the switch while it is open; the plus and minus
// keys and the fit key move the view; the About key opens the card and closes it again; Esc and the back key close the visit and
// focus goes back to its key; another place has no key; and the page raises no error.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path');
const URL_ = process.argv[2], OUT = process.argv[3] || '';
if (!URL_) { console.log('usage: node rig/t_867_visit.js <page url> [<folder for pictures>]'); process.exit(2); }
if (OUT) fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0;
const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (d === undefined ? '' : '  ' + String(typeof d === 'string' ? d : JSON.stringify(d)).slice(0, 400))); c ? pass++ : fail++; };
const KEY = { en: 'Visit La Citadelle', fr: 'Visiter la Citadelle', ht: 'Vizite Sitadèl la' };
const TITLE = { en: 'La Citadelle', fr: 'La Citadelle', ht: 'Sitadèl la' };
(async () => {
  const b = await pw.chromium.launch({ args: ['--js-flags=--max-old-space-size=6144', '--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 820 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(e => e.textContent.trim() === 'Enter' && e.offsetParent); if (x) x.click(); });
  await p.waitForTimeout(800);
  const night = on => p.evaluate(on => { state.theme = on ? 'night' : 'day'; applyTheme(); }, on);
  const vs = () => p.evaluate(() => IngQuiet.screen.visit.state());
  const shown = sel => p.evaluate(s => { const n = document.querySelector(s); return !!(n && !n.hidden && n.offsetParent !== null && getComputedStyle(n).visibility !== 'hidden'); }, sel);
  ok(await p.evaluate(() => !!document.getElementById('ing-scene-citadelle')), 'the page carries the visit\'s block (ing-scene-citadelle)');

  // the key, in each language, only where the place can be visited
  await night(false);
  await p.evaluate(() => IngQuiet.open());
  await p.waitForFunction(() => { const r = document.getElementById('ingQuiet'); return r && !r.hidden; }, null, { timeout: 15000 });
  await p.evaluate(() => IngQuiet.screen.choose('thebes')); await p.waitForTimeout(900);
  ok(!(await shown('#ingQuiet-visit')), 'Thebes: no key for a visit');
  await p.evaluate(() => IngQuiet.screen.choose('citadelle')); await p.waitForTimeout(1500);
  ok(await p.evaluate(() => IngQuiet.screen.place()) === 'citadelle', 'La Citadelle is the place shown');
  for (const lang of ['fr', 'ht', 'en']) {
    await p.evaluate(() => IngQuiet.close()); await p.evaluate(c => IngLang.set(c), lang); await p.waitForTimeout(500);
    await p.evaluate(() => IngQuiet.open()); await p.waitForTimeout(1200);
    const k = await p.evaluate(() => { const n = document.getElementById('ingQuiet-visit'); return n ? { t: n.textContent.trim(), hidden: n.hidden } : null; });
    ok(k && !k.hidden && k.t === KEY[lang], lang + ': the key names the visit in this language', k);
  }

  // the visit by Day
  await p.click('#ingQuiet-visit');
  await p.waitForFunction(() => { const s = IngQuiet.screen.visit.state(); return s && (s.ready || s.failed); }, null, { timeout: 60000 });
  let s = await vs();
  ok(s.open && s.ready && !s.failed && s.place === 'citadelle', 'the key opens the visit, its pictures read from their block', s);
  ok(s.iw === 1650 && s.ih === 1050, 'the pictures are the ones approved, 1650 by 1050', { iw: s.iw, ih: s.ih });
  ok(s.look === 'day', 'by Day: the Day picture', s.look);
  await p.waitForTimeout(1200);
  const lit = await p.evaluate(() => { const c = document.querySelector('#ingQuiet-vis .qsc-vis-cv'); return c ? [c.width, c.height] : null; });
  ok(lit && lit[0] > 0 && lit[1] > 0, 'the visit is drawn on its canvas', lit);
  ok(await p.evaluate(() => document.activeElement && document.getElementById('ingQuiet-vis').contains(document.activeElement)), 'focus is inside the visit');
  if (OUT) await p.screenshot({ path: path.join(OUT, 'visit-day.png') });
  // the About key: the card opens with the place's title, and closes again
  await p.click('#ingQuiet-vis-about'); await p.waitForTimeout(700);
  const card = await p.evaluate(() => { const c = document.getElementById('ingQuiet-vis-card'); return c ? { open: !c.hidden, text: c.textContent } : null; });
  ok(card && card.open && card.text.includes(TITLE.en) && card.text.includes('Milot'), 'the About key opens the card', card && card.text.slice(0, 160));
  if (OUT) await p.screenshot({ path: path.join(OUT, 'visit-day-card.png') });
  await p.click('#ingQuiet-vis-about'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => document.getElementById('ingQuiet-vis-card').hidden), 'and closes it again');
  // the view: closer, further, back to the whole picture
  const z0 = (await vs()).tz;
  await p.click('#ingQuiet-vis-plus'); await p.waitForTimeout(500);
  const z1 = (await vs()).tz;
  ok(z1 > z0, 'the plus key comes closer', { z0, z1 });
  await p.click('#ingQuiet-vis-minus'); await p.waitForTimeout(500);
  ok((await vs()).tz < z1, 'the minus key goes further');
  await p.click('#ingQuiet-vis-plus'); await p.click('#ingQuiet-vis-plus'); await p.waitForTimeout(300);
  await p.click('#ingQuiet-vis-fit'); await p.waitForTimeout(800);
  ok(Math.abs((await vs()).tz - z0) < 1e-3, 'the fit key brings back the whole picture', { z0, now: (await vs()).tz });

  // by Night, and the switch followed while it is open
  await night(true); await p.waitForTimeout(1500);
  s = await vs();
  ok(s.open && s.look === 'night', 'the switch to Night is followed while the visit is open', s.look);
  if (OUT) await p.screenshot({ path: path.join(OUT, 'visit-night.png') });
  await p.click('#ingQuiet-vis-about'); await p.waitForTimeout(700);
  if (OUT) await p.screenshot({ path: path.join(OUT, 'visit-night-card.png') });
  await p.click('#ingQuiet-vis-about'); await p.waitForTimeout(400);

  // closing: Esc, then the back key, and focus goes back to the visit's key
  await p.keyboard.press('Escape'); await p.waitForTimeout(800);
  s = await vs();
  ok(!s.open, 'Esc closes the visit');
  ok(await p.evaluate(() => { const r = document.getElementById('ingQuiet'); return r && !r.hidden; }), 'and the Quiet Screen stays open');
  ok(await p.evaluate(() => document.activeElement && document.activeElement.id === 'ingQuiet-visit'), 'focus goes back to the visit\'s key',
    await p.evaluate(() => document.activeElement && document.activeElement.id));
  await p.click('#ingQuiet-visit');
  await p.waitForFunction(() => { const s = IngQuiet.screen.visit.state(); return s && s.open && s.ready; }, null, { timeout: 30000 });
  ok((await vs()).look === 'night', 'opened by Night: the Night picture');
  await p.click('#ingQuiet-vis-back'); await p.waitForTimeout(800);
  ok(!(await vs()).open, 'the back key closes the visit');
  await p.evaluate(() => IngQuiet.close()); await night(false);
  ok(errs.length === 0, 'no page errors', errs.join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL ' + e.message); process.exit(1); });
