// NO LICENCE IS GRANTED. See LICENCE.txt.
// 8.74 (r453): the Code page's four idea keys read in the language chosen, and a press puts the words of that language into the
// message box, as the key shows them. In English a press puts the English words there, as before. Her words (23 December 2026): "there
// are still large sections of both apps that are still showing up in English when the app is set to another language, please fix that."
// The app here is invented ("Harbour Garden").
//   node t_874_code_ideas.js <page url>
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2];
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const IDEAS = ['Find and fix any errors in the console', 'Add a new page with its own button in the menu', 'Make it work well on a phone', 'Explain how this app is put together'];
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(e.message.slice(0, 200)));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 }); await p.waitForTimeout(1200);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(900);
  ok(await p.evaluate(() => typeof ccHello === 'function' && !!ccHello.__r453), 'the idea keys are drawn through r453');
  // an app of her own to work on, made as Code makes one, and a session on it
  await p.evaluate(async () => {
    state.projects = state.projects || [];
    const pr = { id: 'p874' + Date.now().toString(36), name: 'Harbour Garden', app: true, files: [{ name: 'index.html', text: '<!doctype html><title>Harbour Garden</title><h1>Harbour Garden</h1>' }] };
    state.projects.push(pr); go('code'); await new Promise((r) => setTimeout(r, 700)); ccNewSession(pr); await new Promise((r) => setTimeout(r, 400));
    try { renderChat(); } catch (e) {} await new Promise((r) => setTimeout(r, 600));
  });
  const press = (i) => p.evaluate(async (i) => {
    const ci = document.getElementById('chatInput'); if (ci) ci.value = '';
    const ks = [...document.querySelectorAll('#chatScroll .cc-idea')]; if (!ks[i]) return { n: ks.length };
    const shown = IngLang.native.inner(ks[i]).replace(/\s+/g, ' ').trim();
    ks[i].click(); await new Promise((r) => setTimeout(r, 150));
    return { n: ks.length, shown, box: ci ? ci.value : null, focus: document.activeElement === ci };
  }, i);
  // English: as before
  for (let i = 0; i < 4; i++) {
    const r = await press(i);
    ok(r.n === 4 && r.shown === IDEAS[i] && r.box === IDEAS[i] && r.focus, 'English, key ' + (i + 1) + ': it reads and writes "' + IDEAS[i] + '"', JSON.stringify(r));
  }
  for (const c of ['fr', 'ht', 'es', 'pt', 'it', 'nl', 'de']) {
    await p.evaluate((c) => { IngLang.set(c); }, c); await p.waitForTimeout(700);
    await p.evaluate(async () => { try { renderChat(); } catch (e) {} await new Promise((r) => setTimeout(r, 500)); });
    for (let i = 0; i < 4; i++) {
      const want = await p.evaluate((en) => IngLang.has(en) ? IngLang.t(en) : null, IDEAS[i]);
      const r = await press(i);
      ok(want && want !== IDEAS[i] && r.shown === want && r.box === want && r.focus, c + ', key ' + (i + 1) + ': it reads and writes "' + want + '"', JSON.stringify(r));
    }
    const under = await p.evaluate(() => { const e = document.querySelector('#chatScroll .cc-hello p'); return e ? IngLang.native.inner(e).trim() : null; });
    const wantU = await p.evaluate(() => IngLang.t('Describe a change, a new feature or a bug. The model reads the app, changes its files, and the app reloads on the right.'));
    ok(under === wantU && !/The model reads the app/.test(under || ''), c + ': the line under the app\'s name reads in ' + c, under);
  }
  await p.evaluate(() => IngLang.set('en')); await p.waitForTimeout(700);
  await p.evaluate(async () => { try { renderChat(); } catch (e) {} await new Promise((r) => setTimeout(r, 500)); });
  const back = await press(0);
  ok(back.box === IDEAS[0] && back.shown === IDEAS[0], 'back in English, the first key writes its English words again', JSON.stringify(back));
  ok(!errs.length, 'no errors on the page', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
