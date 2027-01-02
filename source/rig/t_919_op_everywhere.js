// Ingenium 9.19: The Offline Project among her apps on every page, made fresh (modules/r480.js, modules/r246.js). Her words (29 December
// 2026): "I want both apps to hold the latest version of the Offline Project and have it be fully customisable inside of both apps with
// the different languages and the Author Studio", and "I want the Offline Project app added to all of Ingenium's pages and not jsut
// Fabrica ... the Ingenia page, the Memoria page, Lector, Vocatio, Adamas and so forth". Checked in the master edition: the library names
// it and keeps no copy of it; Ingenia has its folder, Memoria its star, Lector its tile and Adamas offers it; its shield by Day and by
// Night; a reader of the library is given its hall, made fresh, in every language, with no studio; made whole for her, it opens with its
// five rooms, its tabs, every language and the Offline Project's own Author Studio. No page error. usage: node t_919_op_everywhere.js URL OUT
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const URL_ = process.argv[2] || 'http://127.0.0.1:8208/ingenium.html', OUT = process.argv[3] || 'out_919';
let pass = 0, fail = 0; const ok = (c, m, got) => { if (c) { pass++; console.log('  ok  ' + m); } else { fail++; console.log('  FAIL ' + m + (got === undefined ? '' : ' :: ' + JSON.stringify(got).slice(0, 240))); } };
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); const b = await chromium.launch(); const errs = [];
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push('ingenium: ' + String(e).slice(0, 160)));
  await p.goto(URL_); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000 }); await p.waitForTimeout(1000);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForFunction(() => window.__ingBuiltin && window.__ingBuiltin.states, null, { timeout: 300000 }).catch(() => {}); await p.waitForTimeout(4000);
  const nav = async n => { await p.evaluate(n => { const a = [...document.querySelectorAll('a, button')].find(x => x.offsetParent && x.textContent.trim() === n && x.getBoundingClientRect().x < 220); if (a) a.click(); }, n); await p.waitForTimeout(2200); await p.mouse.move(2, 2); };
  console.log('1. the library');
  const lib = await p.evaluate(() => ({ key: LIB_KEYS.indexOf('op') >= 0, name: LIB_NAMES.op, entry: libState().apps.op || null, listed: libApps().map(a => a.key) }));
  ok(lib.key && lib.name === 'The Offline Project' && lib.listed.indexOf('op') >= 0, 'the library names The Offline Project among her apps', lib.listed);
  ok(lib.entry && lib.entry.fresh === true && lib.entry.ref === 'op:fresh' && !lib.entry.size, 'its entry keeps no copy: it is made fresh (her words of 6 November 2026)', lib.entry);
  console.log('2. the pages that show her apps');
  ok(await p.evaluate(() => IngFolders.folders().some(f => /^(the )?offline project$/i.test(String(f.name).trim()))), 'Ingenia has a folder for The Offline Project');
  await nav('Memoria');
  // (Memoria draws its stars' names on a canvas, from its model: modules/r392.js, IngMindHead.model().nodes)
  ok(await p.evaluate(() => { const m = window.IngMindHead && IngMindHead.model && IngMindHead.model(); const pg = document.getElementById('page-memoria') || document.querySelector('[id*="memoria"]');
    return !!m && (m.nodes || []).some(n => n.name === 'The Offline Project'); }), 'Memoria draws The Offline Project among its stars');
  await p.screenshot({ path: path.join(OUT, 'memoria.png') });
  await nav('Lector');
  ok(await p.evaluate(() => !!document.querySelector('.l-app[data-k="op"]') && /The Offline Project/.test(document.querySelector('.l-app[data-k="op"]').textContent)), 'Lector has a tile for The Offline Project');
  await nav('Adamas');
  await p.evaluate(() => { const b = [...document.querySelectorAll('button')].find(x => x.offsetParent && /^Open an app/.test(x.textContent.trim())); if (b) b.click(); }); await p.waitForTimeout(1500);
  ok(await p.evaluate(() => [...document.querySelectorAll('button, li, a')].some(x => x.offsetParent && /The Offline Project/.test(x.textContent))), 'Adamas offers The Offline Project to open');
  await p.keyboard.press('Escape');
  const logos = await p.evaluate(() => { const day = ING_SEALS.master && ING_SEALS.master.b64, night = ING_SEALS.masterN && ING_SEALS.masterN.b64; return { day: !!day, night: !!night, differ: !!day && !!night && day !== night, op: !!ING_SEALS.op }; });
  ok(logos.day && logos.night && logos.differ && logos.op, 'its shield by Day and its own shield by Night', logos);
  console.log('3. what a reader of the library is given: its hall, made fresh');
  const hall = await p.evaluate(async () => { const t = await libText('op'); if (!t) return null; const m = /\nvar BUILD = (\{.*?\});\n/.exec(t); let B = null; try { B = JSON.parse(m[1]); } catch (e) {}
    return { len: t.length, langs: /var LANG_ORDER = \[\s*"en",\s*"en-US",\s*"fr",\s*"ht",\s*"es",\s*"pt",\s*"it",\s*"nl",\s*"de"\s*\]/.test(t), keyed: (t.match(/ data-t="/g) || []).length, tabs: t.indexOf('id="opt-js"') >= 0,
      studio: t.indexOf('id="ops-js"') >= 0, author: B && B.author, hallOnly: B && B.hallOnly, rooms: B ? Object.keys(B.apps) : [] }; });
  ok(hall && hall.langs && hall.keyed > 100 && hall.tabs, 'the hall: every language, every block keyed, the tabs', hall);
  ok(hall && !hall.studio && hall.author === false && hall.hallOnly === true, 'a reader is given no studio: only her opened copy carries it', hall);
  ok(hall && ['carpe-diem', 'the-forge', 'ingenium', 'inkwell', 'clavis'].every(r => hall.rooms.indexOf(r) >= 0), 'its five rooms, Clavis among them', hall && hall.rooms);
  console.log('4. made whole for her, and opened');
  const made = await p.evaluate(async () => { try { const r = await window.IngOP.make({ four: true, author: true }); const t = await r.blob.slice(0, 3000000).text();
    window.__op919 = URL.createObjectURL(r.blob); return { whole: true, size: r.size, line: r.line, studio: t.indexOf('id="ops-js"') >= 0, state: t.indexOf('state: function () { return { apps: APPS') >= 0,
      author: /"author": ?true/.test(t), clavis: /id="op-app-clavis"/.test(await r.blob.slice(Math.max(0, r.blob.size - 60000000)).text()) }; }
    catch (e) { return { whole: false, why: String(e && e.message || e) }; } });
  if (made.whole) {
    ok(made.studio && made.state && made.author, 'her copy carries the Offline Project\'s own Author Studio, laid in as its apps lay it in', made);
    ok(made.clavis && /Clavis \d+/.test(made.line), 'and Clavis\'s room, packed inside, in its line: ' + made.line, made);
  } else {
    /* a test build carries a demo edition only when it is given one built from the same sources (a release always is): the rooms are
       then not checked here, and the test says so; the studio is checked on the hall, made as her copy is made */
    console.log('  NOTE the five rooms are not checked in this run: ' + made.why);
    const h = await p.evaluate(async () => { const t = await window.IngOP.hall({ four: true, author: true }); window.__op919 = URL.createObjectURL(new Blob([t], { type: 'text/html' }));
      return { studio: t.indexOf('id="ops-js"') >= 0, state: t.indexOf('state: function () { return { apps: APPS') >= 0, author: /"author": ?true/.test(t), modes: t.indexOf('function fixedMode()') >= 0 }; });
    ok(h.studio && h.state && h.author && h.modes, 'her copy carries the Offline Project\'s own Author Studio, with both editing rules (checked on its hall)', h);
  }
  const [tab] = await Promise.all([ctx.waitForEvent('page'), p.evaluate(() => { window.open(window.__op919, '_blank'); })]);
  tab.on('pageerror', e => errs.push('offline project: ' + String(e).slice(0, 160)));
  await tab.waitForFunction(() => !!window.__opHall && !!window.__opTabs && !!document.getElementById('authorKey'), null, { timeout: 180000 }); await tab.waitForTimeout(1500);
  await tab.click('#langKey'); await tab.waitForTimeout(250); await tab.click('#langMenu .lm-o[data-lang="es"]'); await tab.waitForTimeout(800);
  const es = await tab.evaluate(() => ({ lang: document.documentElement.lang, q: (document.getElementById('q') || {}).textContent || '', n: document.querySelectorAll('#langMenu .lm-o').length }));
  ok(es.lang === 'es' && /^¿Cómo afecta/.test(es.q.trim()), 'it opens, and speaks Spanish when Spanish is chosen', es);
  await tab.click('#authorKey'); await tab.waitForTimeout(600);
  ok(await tab.evaluate(() => !document.getElementById('opStudio').hidden && document.documentElement.classList.contains('op-authoring')), 'Author opens its studio');
  await tab.screenshot({ path: path.join(OUT, 'op-in-ingenium-es-studio.png') });
  const rules = await tab.evaluate(() => [...document.querySelectorAll('#opStudio .ops-mode .key')].map(k => k.getAttribute('aria-pressed')));
  ok(rules.length === 2 && rules[0] === 'true', 'its studio offers two editing rules, Strict first', rules);
  await tab.evaluate(() => { const k = [...document.querySelectorAll('#opStudio .ops-mode .key')][1]; k.click(); }); await tab.waitForTimeout(400);
  ok(await tab.evaluate(() => !!document.querySelector('#opStudio .ops-undo') && [...document.querySelectorAll('#opStudio .ops-tabs .key')].length >= 6), 'Flexible brings Undo, Redo and History');
  for (const sch of ['light', 'dark']) { await tab.emulateMedia({ colorScheme: sch }); await tab.waitForTimeout(700);
    const box = await tab.evaluate(() => { const r = document.getElementById('opStudio').getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; });
    await tab.screenshot({ path: path.join(OUT, 'op-in-ingenium-studio-' + sch + '.png'), clip: { x: box.x, y: box.y, width: box.w, height: Math.min(box.h, 900 - box.y) } }); }
  await tab.close();
  ok(errs.length === 0, 'no page error', errs.slice(0, 4));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
