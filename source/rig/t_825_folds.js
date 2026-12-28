// Ingenium 8.25: the side bar's Make, Learn and Your models fold away as Apps does, and Learn reads Custodia, the Guide, Settings
// (modules/r431.js). Her words (1 December 2026): "make the "Make" section on the side navigation bar ... foldable from view in the same way
// that the "Apps" ... also give the "Learn" section ... the Custodia page should move on top and switch places with the Guide page in the
// middle and have the Settings page be last. I also want you to make the local models list on the side navigation bar foldable".
//   node rig/t_825_folds.js <Ingenium page url> <out folder>
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 600))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function enter(p) {
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000 }); await sleep(2500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(Enter|Come in)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await sleep(900); }
const groups = p => p.evaluate(() => { const d = document.querySelector('.dock'), out = {};
  [...d.querySelectorAll('.grp-label')].forEach(l => { const name = (l.getAttribute('data-r431') || l.getAttribute('data-label') || l.textContent).replace(/[▾\s]+$/, '').trim(); const pages = []; let n = l.nextElementSibling;
    while (n && !n.classList.contains('grp-label')) { if (n.classList.contains('nav-btn')) pages.push({ p: n.getAttribute('data-page'), shown: !!n.offsetParent }); n = n.nextElementSibling; }
    out[name] = { fold2: l.classList.contains('ing-fold2'), fold: l.classList.contains('ing-fold'), exp: l.getAttribute('aria-expanded'), pages }; });
  const dm = document.getElementById('dockModels'); out.__models = { shown: !!(dm && dm.offsetParent), folded: !!(dm && dm.classList.contains('ing-folded2')) }; return out; });
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(120000);
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_); await enter(p); await sleep(1500);
  let g = await groups(p);
  console.log('the side bar:', JSON.stringify(Object.keys(g)));
  ok(g.Make && g.Make.fold2 && g.Make.exp === 'true', 'Make is a fold key, open', g.Make);
  ok(g.Learn && g.Learn.fold2 && g.Learn.exp === 'true', 'Learn is a fold key, open', g.Learn);
  const lp = g.Learn ? g.Learn.pages.map(x => x.p) : [];
  ok(lp.indexOf('custodia') === 0 && lp.indexOf('guide') === 1 && lp.indexOf('settings') === 2, 'Learn reads Custodia, the Guide, Settings', lp);
  ok(g.Apps && g.Apps.fold && !g.Apps.fold2, 'Apps keeps its own fold (r137), untouched', g.Apps);
  ok(await p.evaluate(() => !!document.querySelector('.dock .grp-label.ing-fold .ing-fak-dots')) && await p.evaluate(() => !document.querySelector('.dock .grp-label.ing-fold2 .ing-fak-dots')), 'the apps\' coloured dots stay on Apps alone');
  await p.screenshot({ path: OUT + '/1_open.png', clip: { x: 0, y: 0, width: 260, height: 900 } });
  // fold Make and Learn
  await p.evaluate(() => { [...document.querySelectorAll('.dock .grp-label.ing-fold2')].filter(l => /^(Make|Learn)$/.test(l.getAttribute('data-r431'))).forEach(l => l.click()); }); await sleep(600);
  g = await groups(p);
  ok(g.Make.exp === 'false' && g.Make.pages.every(x => !x.shown), 'Make folds: its pages are put away', g.Make);
  ok(g.Learn.exp === 'false' && g.Learn.pages.every(x => !x.shown), 'Learn folds: its pages are put away', g.Learn);
  ok(await p.evaluate(() => [...document.querySelectorAll('.dock .grp-label.ing-fold2[aria-expanded="false"] .ing-f2-dots i')].length >= 4), 'a folded group wears a small gilt dot for each page');
  await p.screenshot({ path: OUT + '/2_folded.png', clip: { x: 0, y: 0, width: 260, height: 900 } });
  // kept across a reload
  const kept = await p.evaluate(() => { try { return !!(state.v6 && state.v6.makeFolded && state.v6.learnFolded); } catch (e) { return false; } });
  ok(kept, 'the choice is kept with the app\'s state');
  // going to a page in a folded group opens it
  await p.evaluate(() => go('settings')); await sleep(700); g = await groups(p);
  ok(g.Learn.exp === 'true' && g.Learn.pages.some(x => x.p === 'settings' && x.shown), 'going to Settings opens Learn again', g.Learn);
  // Your models
  const ml = await p.evaluate(() => { const l = document.getElementById('modelsGroupLabel'); return l ? { fold2: l.classList.contains('ing-fold2'), text: l.getAttribute('data-r431') } : null; });
  ok(ml && ml.fold2 && ml.text === 'Your models', 'Your models is a fold key too', ml);
  await p.evaluate(() => { const l = document.getElementById('modelsGroupLabel'); l.style.display = ''; l.click(); }); await sleep(400);
  g = await groups(p); ok(g.__models.folded, 'Your models folds: the list is put away', g.__models);
  await p.evaluate(() => document.getElementById('modelsGroupLabel').click()); await sleep(400);
  g = await groups(p); ok(!g.__models.folded, 'and opens again');
  ok(!errs.length, 'no page errors', errs);
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})();
