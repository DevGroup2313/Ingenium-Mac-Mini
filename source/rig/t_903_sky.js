// node rig/t_903_sky.js <page url>
// 9.03: the sky and the day (modules/r462.js), Ingenium's own copy of the Sky panel. Her words (29 November 2026): "I want you to
// make clicking on the live time to open up the Sky page panel instead of the Vesta page". Her words (29 December 2026): "The sky
// buttons should also be coloured, they look too plain as just white", "I hate flat and motionless surfaces with light purple shading
// when I hover", and "please make sure that the welcome line at the top actually matches the app and is not just using Carpe Diem's
// greetings". This test opens the built page and checks, in every language the page offers:
//   pressing the live time opens the sky and the day, never Vesta; every word of the panel (its text, tooltips and labels) is in the
//   chosen language, with no English left; the welcome line is Ingenium's own; English (US) spells the American way; the two 9.03
//   lines of What's new read in each language; by Day and by Night each sky key wears its own colours, never plain white; and the page
//   raises no error. Every person named here is invented.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2];
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
// A word that is the same in English and in the other language is no fault (a name, or a word both languages share).
const SAME = { all: ['Vesta', 'Ingenium', 'OK', 'Auto'], fr: ['Calme', 'Minimal'], de: ['Minimal', 'Winter', 'Deadline'], nl: ['Minimaal', 'Winter', 'Deadline'], it: [], es: [], pt: [], ht: [] };
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 2200 }, locale: 'en-GB' });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  p.on('dialog', d => d.dismiss().catch(() => {}));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(1500);
  await p.evaluate(async () => {
    const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {}
    await new Promise(r => setTimeout(r, 900));
    const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find(c => !c.checked); if (tick) tick.click();
    const g = [...document.querySelectorAll('button')].find(x => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click();
    await new Promise(r => setTimeout(r, 900));
    try { go('home'); } catch (e) {}
    await new Promise(r => setTimeout(r, 600));
  });
  ok(await p.evaluate(() => !!window.IngSky && !!document.getElementById('clockPill')), 'the page carries the sky and the day, and the live time is in the top bar');

  // ---------- pressing the live time opens the sky, not Vesta ----------
  const opened = await p.evaluate(async () => {
    // every way the page moves to another page is watched while the time is pressed
    const calls = [], keep = {};
    for (const f of ['go', 'nav']) if (typeof window[f] === 'function') { keep[f] = window[f]; window[f] = function (v) { calls.push(f + ':' + v); return keep[f].apply(this, arguments); }; }
    document.getElementById('clockPill').click();
    await new Promise(r => setTimeout(r, 900));
    const out = { open: IngSky.isOpen(), calls };
    for (const f in keep) window[f] = keep[f];
    // the Open Vesta key inside the panel still opens Vesta
    const v = document.getElementById('iskyVesta');
    out.key = !!v;
    if (v) { const seen = []; const g = window.go; window.go = function (x) { seen.push(x); return g.apply(this, arguments); };
      v.click(); await new Promise(r => setTimeout(r, 900)); window.go = g; out.vesta = seen; }
    try { IngSky.close(); } catch (e) {}
    try { go('home'); } catch (e) {}
    await new Promise(r => setTimeout(r, 500));
    return out;
  });
  ok(opened.open && !opened.calls.some(c => /vesta|focus/i.test(c)), 'pressing the live time opens the sky and the day, and Vesta stays shut', JSON.stringify(opened));
  ok(opened.key && (opened.vesta || []).some(x => /vesta|focus/i.test(x)), 'the Open Vesta key inside the panel opens Vesta', JSON.stringify(opened));

  // ---------- the panel's words, in each language ----------
  const collect = () => p.evaluate(async () => {
    if (!IngSky.isOpen()) document.getElementById('clockPill').click();
    await new Promise(r => setTimeout(r, 900));
    const pop = document.getElementById('ingSkyPop');
    pop.querySelectorAll('details').forEach(d => { d.open = true; });
    await new Promise(r => setTimeout(r, 500));
    const own = (n) => !!(n.closest && n.closest('[data-no-lang],[translate="no"]'));
    // the words as the screen shows them: Lingua answers the page's own code in English (nodeValue, textContent, getAttribute),
    // so the test reads through IngLang.native, which gives what is on screen
    const N = IngLang.native;
    const out = [];
    const w = document.createTreeWalker(pop, NodeFilter.SHOW_TEXT);
    let n, i = 0;
    while ((n = w.nextNode())) {
      const t = (N.text(n) || '').replace(/\s+/g, ' ').trim();
      const el = n.parentElement;
      if (!t || !el || own(el) || !el.getClientRects().length) continue;
      out.push(['text', i++, t]);
    }
    pop.querySelectorAll('[title],[aria-label],[data-tip],[placeholder]').forEach((el) => {
      if (own(el)) return;
      for (const a of ['title', 'aria-label', 'data-tip', 'placeholder']) {
        const v = (N.attr(el, a) || '').replace(/\s+/g, ' ').trim();
        if (v) out.push([a, i++, v]);
      }
    });
    const ge = pop.querySelector('.isky-greet'), greet = ge ? N.inner(ge) || '' : '';
    return { out, greet: greet.replace(/\s+/g, ' ').trim() };
  });
  const setLang = (c) => p.evaluate(async (c) => { IngSky.close(); await new Promise(r => setTimeout(r, 300)); IngLang.set(c);
    await new Promise(r => setTimeout(r, 900)); return IngLang.lang ? (IngLang.code ? IngLang.code() : IngLang.lang()) : ''; }, c);
  await p.evaluate(async () => { state.theme = 'day'; applyTheme(); IngSky.set('sunny'); await new Promise(r => setTimeout(r, 400)); });
  await setLang('en');
  const en = await collect();
  const enSet = new Set(en.out.map(x => x[2]));
  console.log('English: ' + en.out.length + ' words and labels; the welcome line: ' + en.greet);
  ok(en.out.length > 40, 'the panel shows its words in English', String(en.out.length));
  ok(!/Carpe Diem/i.test(en.out.map(x => x[2]).join(' ')), 'no line of the panel names Carpe Diem');
  const langs = await p.evaluate(() => IngLang.langs().map(o => o.c));
  console.log('languages offered: ' + langs.join(', '));
  for (const c of langs) {
    if (c === 'en') continue;
    await setLang(c);
    const got = await collect();
    if (c === 'en-US') {
      const all = got.out.map(x => x[2]).join(' | ');
      const brit = (all.match(/\b(cosy|colour\w*|grey\w*|favourite\w*|centre\w*|realis\w*|organis\w*)\b/gi) || []);
      ok(brit.length === 0, 'English (US): the panel spells the American way (cozy, color, gray)', brit.join(', '));
      ok(/Cozy/.test(all) || !/Cosy/.test(all), 'English (US): the candlelit sky is Cozy', all.slice(0, 200));
      continue;
    }
    const allow = new Set([...SAME.all, ...(SAME[c] || [])]);
    const left = got.out.filter(x => enSet.has(x[2]) && /[A-Za-z]{3,}/.test(x[2]) && !allow.has(x[2]) && !/^[\d:.,\s°%–-]+$/.test(x[2]));
    ok(left.length === 0, c + ': every word of the panel is in the chosen language (' + got.out.length + ' read)',
      left.map(x => x[0] + ':' + x[2]).slice(0, 12).join(' | '));
    ok(got.greet && got.greet !== en.greet && !enSet.has(got.greet), c + ': the welcome line is in the chosen language: ' + got.greet, got.greet);
  }
  await setLang('en');

  // ---------- What's new, 9.03, in each language ----------
  const news = await p.evaluate(() => {
    const src = [...document.scripts].map(s => s.textContent).find(t => /\["9\.03", "Pressing the time/.test(t)) || '';
    const m = src.match(/\["9\.03", ("(?:[^"\\]|\\.)*")/g) || [];
    return m.map(x => JSON.parse(x.replace(/^\["9\.03", /, '')));
  });
  ok(news.length === 2, 'What\'s new has two 9.03 lines', String(news.length));
  for (const c of langs.filter(c => c !== 'en' && c !== 'en-US')) {
    const tr = await p.evaluate(async ([c, lines]) => { IngLang.set(c); await new Promise(r => setTimeout(r, 500)); return lines.map(l => IngLang.t(l)); }, [c, news]);
    ok(tr.every((t, i) => t && t !== news[i]), c + ': both 9.03 lines of What\'s new read in the chosen language', tr.map(t => t.slice(0, 60)).join(' | '));
  }
  await setLang('en');

  // ---------- each sky key's own colours, by Day and by Night ----------
  for (const look of ['day', 'night']) {
    const faces = await p.evaluate(async (look) => {
      IngSky.close(); state.theme = look; applyTheme(); IngSky.set('none');
      await new Promise(r => setTimeout(r, 400));
      document.getElementById('clockPill').click(); await new Promise(r => setTimeout(r, 900));
      const keys = [...document.querySelectorAll('#ingSkyPop [data-sky]')].filter(k => k.getClientRects().length && k.getAttribute('data-sky') !== 'none');
      const res = keys.map(k => { const c = getComputedStyle(k); return [k.getAttribute('data-sky'), c.backgroundImage.slice(0, 80), c.backgroundColor]; });
      IngSky.close();
      return res;
    }, look);
    const white = faces.filter(f => (f[1] === 'none' || !f[1]) && /rgba?\(25[0-5], 25[0-5], 25[0-5]/.test(f[2]));
    const kinds = new Set(faces.map(f => f[1] + f[2]));
    ok(faces.length >= 7 && white.length === 0 && kinds.size >= 7, 'by ' + (look === 'day' ? 'Day' : 'Night') + ' each sky key wears its own colours, none plain white (' + faces.length + ' keys, ' + kinds.size + ' faces)',
      JSON.stringify(white.slice(0, 3)));
  }
  await p.evaluate(() => { state.theme = 'day'; applyTheme(); IngSky.set('none'); });
  ok(errs.length === 0, 'no page error', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL the test stopped: ' + e.message); process.exit(1); });
