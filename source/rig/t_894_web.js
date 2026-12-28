// NO LICENCE IS GRANTED. See LICENCE.txt.
// 8.94: The web, a group of the side bar of its own (modules/r428.js, r430.js, r431.js, r437.js). The owner's words (27 December 2026):
// "I really like the "the web" section that contains the Browser and Clavis pages in the Lakay app and I want it replicated and applied
// to Ingenium's and Phaistos's side navigation bar as well"; where: "Under Studio". In the master edition: The web stands just under
// Studio's own keys (Vesta stays in Studio), holds the Browser and then Clavis's key, and the next group follows it; Learn keeps Custodia,
// the Guide and Settings; Clavis's key opens the browser with Clavis's tab in front and is the key lit; the group folds away and opens
// again; its name reads in French, Spanish and German; Home's third step reads whole in French; no page errors. In the editions that
// carry no Clavis ("noclavis"): The web holds the Browser alone, and the side bar names Clavis nowhere.
//   node t_894_web.js <page url> [master|noclavis]
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2], WHAT = process.argv[3] || 'master';
let pass = 0, fail = 0;
const ok = (c, w, i) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + w + (c ? '' : '  ' + JSON.stringify(i))); };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: { width: 1512, height: 945 } })).newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200)));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 200 });
  await p.waitForTimeout(6000); await p.evaluate(() => { try { IngLangKey.close(); } catch (e) {} });
  const dock = await p.evaluate(() => [...document.querySelector('.dock').children].filter((n) => n.offsetParent !== null)
    .map((n) => n.classList.contains('grp-label') ? '[' + n.textContent.replace(/[\u25be\s]+$/, '').trim() + ']' : (n.getAttribute('data-page') || '?')));
  const i = dock.indexOf('[The web]'), st = dock.indexOf('[Studio]');
  const want = WHAT === 'master' ? ['browser', 'engine'] : ['browser'];
  ok(i > 0 && want.every((k, n) => dock[i + 1 + n] === k), 'The web holds ' + (WHAT === 'master' ? 'the Browser, then Clavis' : 'the Browser alone'), dock.join(' '));
  ok(st >= 0 && st < i && dock.slice(st + 1, i).every((x) => !/^\[/.test(x)) && dock.slice(st + 1, i).includes('focus'), "just under Studio's keys, Vesta kept in Studio", dock.slice(st, i + 3));
  ok(/^\[/.test(dock[i + 1 + want.length] || ''), 'the next group follows it', dock.slice(i, i + 2 + want.length));
  const learn = dock.indexOf('[Learn]');
  ok(learn > i && ['guide', 'settings'].every((k) => dock.indexOf(k) > learn), 'Learn keeps the Guide and Settings', dock.slice(learn, learn + 4));
  if (WHAT === 'master') {
    await p.evaluate(() => document.querySelector('.dock .nav-btn[data-page="engine"]').click()); await p.waitForTimeout(3000);
    const eng = await p.evaluate(() => ({ view: window.IngBrowser && IngBrowser.view && IngBrowser.view(),
      keyOn: document.querySelector('.dock .nav-btn[data-page="engine"]').classList.contains('active'),
      browserOn: document.querySelector('.dock .nav-btn[data-page="browser"]').classList.contains('active') }));
    ok(eng.view === 'engine' && eng.keyOn && !eng.browserOn, "Clavis's key opens the browser with Clavis's tab in front, and is the key lit", eng);
    await p.evaluate(() => { try { go('home'); } catch (e) {} }); await p.waitForTimeout(800);
  } else {
    const named = await p.evaluate(() => (document.querySelector('.dock').innerText.match(/Clavis/g) || []).length + document.querySelectorAll('.dock [data-page="engine"]').length);
    ok(named === 0, 'the side bar names Clavis nowhere', named);
  }
  const fold = async () => {
    await p.evaluate(() => [...document.querySelectorAll('.dock .grp-label')].find((x) => /The web/.test(x.textContent)).click()); await p.waitForTimeout(700);
    return p.evaluate((ks) => ks.map((k) => getComputedStyle(document.querySelector('.dock .nav-btn[data-page="' + k + '"]')).display), want);
  };
  const f1 = await fold(), f2 = await fold();
  ok(f1.every((x) => x === 'none') && f2.every((x) => x !== 'none'), 'The web folds away and opens again', { f1, f2 });
  const tr = await p.evaluate(() => { const o = {}; for (const l of ['fr', 'es', 'de']) { IngLang.set(l, false); o[l] = IngLang.t('The web'); } IngLang.set('en', false); return o; });
  ok(tr.fr === 'Le Web' && tr.es === 'La web' && tr.de === 'Das Web', 'its name in French, Spanish and German', tr);
  const steps = await p.evaluate(() => { IngLang.set('fr', false); const t = IngLang.t('Step 3 of 4 \u00b7 One press. Small models settle in soon; large ones take patience.'); IngLang.set('en', false); return t; });
  ok(!!steps && !/One press/.test(steps), "Home's third step reads whole in French", steps);
  ok(errs.length === 0, 'no page error', errs.slice(0, 3));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the check could not run: ' + String(e).slice(0, 300)); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
