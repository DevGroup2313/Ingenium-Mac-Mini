// node rig/t_867_visit.js <page url> [<folder for pictures>] [--phx]
// 8.67: La Citadelle up close (the Quiet Screen 4.6's visit, with its pictures at last: thoughts/quiet_v3/visit, the two pictures the
// owner approved on 19 December 2026, by Day and by Night, and their motion map). With La Citadelle chosen, the screen shows its key,
// named in the language chosen; the key opens the visit over the whole screen, its pictures read from their block (ing-scene-citadelle,
// carried beside the master page); the visit is drawn by Day and by Night and follows the switch while it is open; the plus and minus
// keys and the fit key move the view; the About key opens the card and closes it again; Esc and the back key close the visit and
// focus goes back to its key; another place has no key; and the page raises no error.
// --phx (Phaistos 3.61): the page is Phaistos's. Its block holds its own two pictures (lossless WebP, make_phaistos.py and
// visit_blue.py), read back here as the browser decodes them: not one pixel purple (no_purple.py's rule: a channel spread of 6 or more
// and a hue from 230 to 332 degrees); and every colour the visit paints, its keys, card and words, is no purple by Day or by Night.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path');
const ARGS = process.argv.slice(2).filter(a => !a.startsWith('--')), PHX = process.argv.includes('--phx');
const URL_ = ARGS[0], OUT = ARGS[1] || '';
if (!URL_) { console.log('usage: node rig/t_867_visit.js <page url> [<folder for pictures>] [--phx]'); process.exit(2); }
// no_purple.py's rule (is_purple and purple_pixels): a spread of at least 6 of 255 between the strongest and the weakest channel, and a
// hue (as colorsys gives it) from 230 to 332 degrees; the pictures' pixels are read in the page with the same rule, written out there
const isPurple = (r, g, b) => { const mx = Math.max(r, g, b), mn = Math.min(r, g, b), c = mx - mn; if (c < 6) return false;
  let h = mx === r ? ((((g - b) / c) % 6) + 6) % 6 : mx === g ? (b - r) / c + 2 : (r - g) / c + 4; h *= 60; return h >= 230 && h <= 332; };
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
  if (PHX) {  // Phaistos's door and its terms, as rig/t_866_opes.js meets them
    await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k && k.offsetParent) k.click(); try { tourEnd(); } catch (e) {} });
    await p.waitForTimeout(600);
    await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
      if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
    await p.waitForTimeout(600);
    ok(await p.evaluate(() => { const m = document.querySelector('meta[name="phaistos-build"]'); return !!m; }), 'the page is Phaistos\'s');
    // 3.61: its own copy of Clavis is kept beside the page in its repositories (carried-wb-clavis-page.txt); fetched as the browser's
    // search fetches it (modules/r430.js: ingFill, then unpacked and checked against its size and fingerprint), it must arrive whole
    const cl = await p.evaluate(async () => { const e = document.getElementById('wb-clavis-page'); if (!e) return { none: true };
      const side = e.getAttribute('data-side'); await (typeof ingFill === 'function' ? ingFill(e.id) : null);
      const s = atob(e.textContent.trim()), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i);
      const raw = new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
      const h = [...new Uint8Array(await crypto.subtle.digest('SHA-256', raw))].map(x => ('0' + x.toString(16)).slice(-2)).join('');
      return { side, version: e.getAttribute('data-version'), size: raw.length, wantSize: +e.getAttribute('data-size'), same: h === e.getAttribute('data-sha256'),
        engine: !!(window.IngClavisEngine && IngClavisEngine.ok()) }; });
    ok(!cl.none && cl.same && cl.size === cl.wantSize && cl.engine, 'Phaistos: its copy of Clavis arrives whole, its size and fingerprint checked'
      + (cl.side ? ' (fetched from ' + cl.side + ')' : ' (inside the page)'), cl);
  }
  // every colour painted inside a part, as [r, g, b] with alpha, from its words, grounds and edges
  const paints = sel => p.evaluate(sel => { const out = [], root = document.querySelector(sel); if (!root) return out;
    const take = (v, where) => { const re = /rgba?\(([^)]+)\)/g; let m; while ((m = re.exec(v))) { const a = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
      if ((a.length < 4 || a[3] >= 0.1) && a.length >= 3) out.push({ c: a.slice(0, 3).map(Math.round), where }); } };
    [root, ...root.querySelectorAll('*')].forEach(e => { if (!e.getClientRects().length) return; const cs = getComputedStyle(e);
      ['color', 'backgroundColor', 'borderTopColor', 'borderBottomColor', 'outlineColor', 'boxShadow', 'backgroundImage', 'fill', 'stroke']
        .forEach(k => take(cs[k] || '', (e.id || e.className || e.tagName) + ' ' + k)); });
    return out; }, sel);
  const purpleIn = list => list.filter(x => isPurple(x.c[0], x.c[1], x.c[2]));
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
  if (PHX) {  // Phaistos's own pictures, read back as the browser decodes them
    const px = await p.evaluate(async () => { const J = JSON.parse(document.getElementById('ing-scene-citadelle').textContent), out = {};
      for (const lk of ['day', 'night']) { const src = J[lk].pic, im = new Image(); im.src = src; await im.decode();
        const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight;
        const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data;
        let n = 0, seen = 0;
        for (let i = 0; i < d.length; i += 4) { if (d[i + 3] < 24) continue; seen++; const r = d[i], g = d[i + 1], b = d[i + 2];
          const mx = Math.max(r, g, b), mn = Math.min(r, g, b), cc = mx - mn; if (cc < 6) continue;
          let h = mx === r ? ((((g - b) / cc) % 6) + 6) % 6 : mx === g ? (b - r) / cc + 2 : (r - g) / cc + 4; h *= 60; if (h >= 230 && h <= 332) n++; }
        out[lk] = { mime: src.slice(5, src.indexOf(';')), w: c.width, h: c.height, purple: n, seen }; }
      out.mot = J.mot.slice(5, J.mot.indexOf(';')); return out; });
    ok(px.day.mime === 'image/webp' && px.night.mime === 'image/webp', 'Phaistos: its own two pictures, lossless WebP', { day: px.day.mime, night: px.night.mime, mot: px.mot });
    ok(px.day.w === 1650 && px.day.h === 1050 && px.night.w === 1650 && px.night.h === 1050, 'Phaistos: both 1650 by 1050', px);
    ok(px.day.purple === 0 && px.day.seen === 1650 * 1050, 'Phaistos: not one pixel of the Day picture purple', px.day);
    ok(px.night.purple === 0 && px.night.seen === 1650 * 1050, 'Phaistos: not one pixel of the Night picture purple', px.night);
  }
  // the About key: the card opens with the place's title, and closes again
  await p.click('#ingQuiet-vis-about'); await p.waitForTimeout(700);
  const card = await p.evaluate(() => { const c = document.getElementById('ingQuiet-vis-card'); return c ? { open: !c.hidden, text: c.textContent } : null; });
  ok(card && card.open && card.text.includes(TITLE.en) && card.text.includes('Milot'), 'the About key opens the card', card && card.text.slice(0, 160));
  if (OUT) await p.screenshot({ path: path.join(OUT, 'visit-day-card.png') });
  if (PHX) { const all = (await paints('#ingQuiet-vis')).concat(await paints('#ingQuiet-visit')), bad = purpleIn(all);
    ok(all.length > 10 && bad.length === 0, 'Phaistos by Day: no purple in the visit\'s keys, card and words (' + all.length + ' colours)', bad.slice(0, 6)); }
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
  if (PHX) { const all = (await paints('#ingQuiet-vis')).concat(await paints('#ingQuiet-visit')), bad = purpleIn(all);
    ok(all.length > 10 && bad.length === 0, 'Phaistos by Night: no purple in the visit\'s keys, card and words (' + all.length + ' colours)', bad.slice(0, 6)); }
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
