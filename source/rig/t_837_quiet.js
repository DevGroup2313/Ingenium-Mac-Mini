// node rig/t_837_quiet.js <page url>
// 8.37: the Quiet Screen speaks the language chosen (modules/r154.js, thoughts/quiet_v3/places.py: screen_words), and a list of
// names ({l}) is joined as each language joins one (lang/lingua.js). For each of English, French and Haitian Creole: the screen's
// large words, its back key, the key that names the city and the list of the cities are in that language; going back to English
// gives the English again; a line naming a list of apps ends with "and", "et" or "ak"; and the page raises no error.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL_ = process.argv[2];
let pass = 0, fail = 0;
const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + String(d).slice(0, 300))); c ? pass++ : fail++; };
const WANT = {
  en: { big: 'Nothing needs doing right now.', back: 'I am ready to come back', city: 'Thebes', and: ' and Nexus 0.9.' },
  fr: { big: 'Rien n’est à faire pour l’instant.', back: 'Je suis prêt à revenir', city: 'Thèbes', and: ' et Nexus 0.9.' },
  ht: { big: 'Pa gen anyen pou fè kounye a.', back: 'Mwen pare pou m retounen', city: 'Tèb', and: ' ak Nexus 0.9.' },
};
const LIST = 'Built into this Ingenium: Carpe Diem 1096, The Forge 659 and Nexus 0.9. They are kept here on first start, checked against their fingerprints. A newer copy you add yourself always stays.';
(async () => {
  const b = await pw.chromium.launch({ args: ['--js-flags=--max-old-space-size=6144'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 820 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(e => e.textContent.trim() === 'Enter' && e.offsetParent); if (x) x.click(); });
  await p.waitForTimeout(800);
  for (const lang of ['fr', 'ht', 'en']) {
    const w = WANT[lang];
    await p.evaluate(c => IngLang.set(c), lang);
    await p.waitForTimeout(700);
    ok(await p.evaluate(() => IngLang.lang()) === lang, lang + ': the language is set');
    const t = await p.evaluate(s => IngLang.t(s), LIST);
    ok(t.includes(w.and), lang + ': a list of apps is joined as the language joins one', t);
    await p.evaluate(() => { if (window.IngQuiet && IngQuiet.open) IngQuiet.open(); else window.quietOpen(); });
    await p.waitForFunction(() => { const r = document.getElementById('ingQuiet'); return r && !r.hidden && getComputedStyle(r).display !== 'none'; }, null, { timeout: 15000 });
    await p.waitForTimeout(900);
    // the list of cities is drawn each time it opens (so that its words follow the language): its key opens it, and again closes it
    await p.evaluate(() => { const k = document.getElementById('ingQuiet-place'); if (k) k.click(); });
    await p.waitForTimeout(400);
    const got = await p.evaluate(() => {
      const r = document.getElementById('ingQuiet'), q = s => r.querySelector(s);
      const pk = document.getElementById('ingQuiet-place'), list = document.getElementById('ingQuiet-places');
      return { big: (q('.qsc-big') || {}).textContent || '', back: (document.getElementById('ingQuiet-back') || {}).textContent || '',
        label: r.getAttribute('aria-label') || '', key: pk ? pk.textContent.trim() : '', list: list && !list.hidden ? list.textContent : '' };
    });
    await p.evaluate(() => { const k = document.getElementById('ingQuiet-place'); if (k) k.click(); });
    await p.waitForTimeout(300);
    ok(got.big.trim() === w.big, lang + ': the large words', got.big);
    ok(got.back.trim() === w.back, lang + ': the back key', got.back);
    ok(got.list.includes(w.city), lang + ': the list of cities names Thebes in this language', got.list.slice(0, 200));
    ok(got.key.length > 0, lang + ': the key names the city shown', got.key);
    await p.keyboard.press('Escape');
    await p.waitForTimeout(700);
    ok(await p.evaluate(() => { const r = document.getElementById('ingQuiet'); return !r || r.hidden || getComputedStyle(r).display === 'none'; }), lang + ': Esc closes it');
  }
  ok(errs.length === 0, 'no page errors', errs.join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL ' + e.message); process.exit(1); });
