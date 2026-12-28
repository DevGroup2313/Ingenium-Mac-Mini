// 8.75 (23 December 2026): a word that names a key and also describes something reads as the key's verb on a key, and as it always
// did everywhere else. "Clear" empties a field, a list or a chosen file on some eleven keys, and is a sound's level beside the sliders
// ("Silent", "Quiet", "Gentle", "Clear", "Full"). Before 8.75 every key named Clear read as the level word in each language (French
// "Clair", Spanish "Claro", German "Klar"), which says "bright" on a key that empties something.
// The language layer (lang/lingua.js) and each language's file (lang/<code>.json) are read from the sources and set on a small page of
// their own, as the build sets them, so the test needs no build and no server.
//   node rig/t_875_clear_key.js
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path');
const LANG = path.join(__dirname, '..', 'build', 'lang');
const langs = JSON.parse(fs.readFileSync(path.join(LANG, 'languages.json'), 'utf8'));
const lingua = fs.readFileSync(path.join(LANG, 'lingua.js'), 'utf8').replace('/*ING_LANGS*/[]', JSON.stringify(langs));
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS ' + what); } else { fail++; console.log('FAIL ' + what + '  ' + JSON.stringify(got)); } };
const BODY = `
<button id="k1">Clear</button>
<button id="k2"><span class="lbl">Clear</span></button>
<div role="button" id="k3" tabindex="0">Clear</div>
<button id="k4" title="Clear" aria-label="Clear">&#215;</button>
<div role="menu"><div role="menuitem" id="k5">Clear</div></div>
<input type="button" id="k6" value="Clear">
<div class="snd-row"><input type="range" id="r1" aria-valuetext="Clear"><span class="snd-word" aria-hidden="true" data-snd-word id="w1">Clear</span></div>
<p id="w2">Clear</p>
<span id="w3" title="Clear">level</span>
<button id="k7">Cancel</button>
<p id="w4">Clear the field</p>`;
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext(); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(e.message.slice(0, 200)));
  for (const L of langs) {
    const c = L.c; let x = {};
    if (c !== 'en') x = JSON.parse(fs.readFileSync(path.join(LANG, c + '.json'), 'utf8')).x || {};
    const data = c === 'en' ? '' : '<script type="application/json" id="ing-lang-' + c + '">' +
      fs.readFileSync(path.join(LANG, c + '.json'), 'utf8').replace(/<\//g, '<\\/') + '</script>';
    const html = '<!doctype html><html><head><meta charset="utf-8">' + data + '</head><body>' + BODY +
      '<script>try{localStorage.setItem("ing_lang",' + JSON.stringify(c) + ')}catch(e){}</script><script>' + lingua + '</script></body></html>';
    await p.route('http://t875.test/', (r) => r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: html }));
    await p.goto('http://t875.test/'); await p.unroute('http://t875.test/');
    await p.evaluate((c) => { if (window.IngLang && IngLang.lang() !== c) IngLang.set(c); }, c);
    await p.waitForTimeout(150);
    const got = await p.evaluate(() => {
      const T = (id) => IngLang.native.text(document.getElementById(id)).trim();
      const A = (id, a) => IngLang.native.attr(document.getElementById(id), a);
      return { lang: IngLang.lang(), k1: T('k1'), k2: T('k2'), k3: T('k3'), k4t: A('k4', 'title'), k4a: A('k4', 'aria-label'), k5: T('k5'),
        k6: A('k6', 'value'), r1: A('r1', 'aria-valuetext'), w1: T('w1'), w2: T('w2'), w3: A('w3', 'title'), k7: T('k7'), w4: T('w4'),
        api: IngLang.t('Clear', 'key'), apiNo: IngLang.t('Clear'), en: document.getElementById('k1').textContent.trim() };
    });
    if (c === 'en') {
      ok(got.lang === 'en' && ['k1', 'k2', 'k3', 'k4t', 'k4a', 'k5', 'k6', 'r1', 'w1', 'w2', 'w3'].every((k) => got[k] === 'Clear'),
        'en: every Clear stays as it is', got);
      continue;
    }
    const verb = x['key|Clear'], level = x['Clear'];
    ok(verb && level && verb !== level, c + ': the language holds the key\'s reading and the level\'s, and they differ', { verb, level });
    ok(got.lang === c, c + ': the page reads in ' + c, got.lang);
    for (const k of ['k1', 'k2', 'k3', 'k4t', 'k4a', 'k5', 'k6']) ok(got[k] === verb, c + ': the key ' + k + ' reads ' + verb, got[k]);
    for (const k of ['r1', 'w1', 'w2', 'w3']) ok(got[k] === level, c + ': the level word ' + k + ' still reads ' + level, got[k]);
    ok(got.k7 === x['Cancel'], c + ': another key reads as before', got.k7);
    ok(got.w4 === x['Clear the field'], c + ': a longer line with Clear reads as before', got.w4);
    ok(got.api === verb && got.apiNo === level, c + ': IngLang.t reads the key with "key", and the level without it', [got.api, got.apiNo]);
    ok(got.en === 'Clear', c + ': the code still reads its own English on the key', got.en);
  }
  ok(errs.length === 0, 'no script errors', errs);
  await b.close();
  console.log(pass + ' passed, ' + fail + ' failed');
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
