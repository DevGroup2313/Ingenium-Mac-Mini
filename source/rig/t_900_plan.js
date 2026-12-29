// Ingenium 9.00: your plan in Vocatio keeps its details on your own device (modules/r323.js). The owner's word (28 December 2026), asked
// whether to move her plan's details out of Ingenium's public code: "Move plan details". This test uses an invented plan
// (rig/fixtures/plan_invented.json): no real person, place or application.
//   node rig/t_900_plan.js <page url> <out folder>
// Checks: with no plan on the device, the card in 4. Where you could go says how to bring one in, and the page carries no plan of its own;
// a file that is not a plan is refused and nothing is kept; Open your plan file brings the plan in (title, days, lean, next step); the
// sheet: three tabs, the deciding rows then the rest behind a key, a lean kept, the next three steps then all, a tick is the goal's step in
// Goals and plan; What was checked folds each source; Remove from this device needs two presses and leaves the goal; Night colours; a
// phone's screen; another person's profile shows no card; no page errors.
const pw = require('playwright'); const fs = require('fs'); const path = require('path');
const [URL, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
const PLAN = path.join(__dirname, 'fixtures', 'plan_invented.json'), NOT = path.join(__dirname, 'fixtures', 'plan_not.json');
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 600))); c ? pass++ : fail++; };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(300000);
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true && window.IngDPhil && window.IngCounsel, null, { timeout: 600000, polling: 1000 }); await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} go('career'); });
  await p.waitForTimeout(1200);
  await p.evaluate(() => { IngCareer.state().ui.room = 'mentor'; IngCounsel.go('go'); }); await p.waitForTimeout(1200);
  // 1. no plan on this device
  const e0 = await p.evaluate(() => { const c = document.getElementById('dpCard'); return c ? { text: c.textContent, key: (document.getElementById('dpOpen') || {}).textContent, has: IngDPhil.has() } : null; });
  ok(e0 && /^Your plan/.test(e0.text) && /Open your plan file/.test(e0.key || '') && e0.has === false, 'with no plan on the device, the card says how to bring one in', e0);
  const own = await p.evaluate(() => /var STEPS=\[\["\d{4}-\d{2}-\d{2}"|var (ROWS|FACTS)=\[\[|var GOAL="/.test(document.documentElement.outerHTML));
  ok(own === false, 'the page carries no plan of its own (no days, ways or facts written in its code)');
  await p.screenshot({ path: OUT + '/plan_empty.png' });
  // 2. a file that is not a plan
  let [ch] = await Promise.all([p.waitForEvent('filechooser'), p.click('#dpOpen')]); await ch.setFiles(NOT); await p.waitForTimeout(500);
  ok(await p.evaluate(() => IngDPhil.has() === false && !IngCareer.state().dphil.plan), 'a file that is not a plan is refused, and nothing is kept');
  // 3. the invented plan, opened from its file
  [ch] = await Promise.all([p.waitForEvent('filechooser'), p.click('#dpOpen')]); await ch.setFiles(PLAN); await p.waitForTimeout(600);
  const c0 = await p.evaluate(() => { const c = document.getElementById('dpCard'); return c ? { text: c.textContent, has: IngDPhil.has() } : null; });
  ok(c0 && c0.has && /Your MPhil plan/.test(c0.text) && /days to 1 February/.test(c0.text) && /Leaning: Not decided/.test(c0.text) && /Next: Choose a way/.test(c0.text), 'Open your plan file brings the plan in: its card shows the days, the lean and the next step', c0);
  await p.click('#dpOpen'); await p.waitForTimeout(500);
  const s0 = await p.evaluate(() => { const d = document.querySelector('.dp'); if (!d) return null; return { tabs: [...d.querySelectorAll('.dp-tab')].map(t => t.firstChild.textContent), sel: (d.querySelector('.dp-tab[aria-selected=true]') || {}).firstChild.textContent,
    rows: [...d.querySelectorAll('.dp-cmp > .lab')].filter(x => x.offsetParent).map(x => x.textContent), goal: (IngCareer.state().goals || []).filter(g => g.dphil).map(g => g.steps.length), title: (d.querySelector('h1') || {}).textContent }; });
  ok(s0 && s0.tabs.length === 3 && s0.sel === 'Two ways' && s0.title === 'Your MPhil plan' && s0.rows.join('|') === 'How long|Work alongside|Grants', 'the plan opens on Two ways, with its three deciding rows', s0);
  ok(s0 && s0.goal.length === 1 && s0.goal[0] === 5, 'its five steps are one goal in Goals and plan', s0 && s0.goal);
  await p.locator('.dp .dp-key', { hasText: '2 more rows' }).click(); await p.waitForTimeout(200);
  ok(await p.evaluate(() => [...document.querySelectorAll('.dp-cmp > .lab')].filter(x => x.offsetParent).length) === 5, '2 more rows shows all five');
  await p.locator('.dp .dp-key', { hasText: 'Part-time' }).first().click(); await p.waitForTimeout(200);
  const ln = await p.evaluate(() => ({ lean: IngCareer.state().dphil.lean, mark: (document.querySelector('.dp-cmp > .hd.lean .nm') || {}).textContent }));
  ok(ln.lean === 'pt' && ln.mark === 'Part-time, beside work', 'a lean is kept, and marks its way', ln);
  await p.locator('.dp-tab', { hasText: 'The weeks' }).click(); await p.waitForTimeout(200);
  const w0 = await p.evaluate(() => ({ head: (document.querySelector('.dp-pane h2') || {}).textContent, steps: [...document.querySelectorAll('.dp-step .dp-what')].map(x => x.firstChild.textContent) }));
  ok(w0.head === 'The weeks to 1 February' && w0.steps.length === 3 && w0.steps[0] === 'Choose a way', 'The weeks opens on the next three steps', w0);
  await p.locator('.dp-step').first().click(); await p.waitForTimeout(200);
  const t1 = await p.evaluate(() => { const g = (IngCareer.state().goals || []).filter(x => x.dphil)[0]; return { done: g.steps[0].done, first: (document.querySelector('.dp-step .dp-what') || {}).firstChild.textContent }; });
  ok(t1.done === true, 'a tick here is the goal\'s step in Goals and plan', t1);
  await p.locator('.dp .dp-key', { hasText: 'All 5 steps' }).click(); await p.waitForTimeout(200);
  ok(await p.evaluate(() => document.querySelectorAll('.dp-step').length) === 5, 'All 5 steps shows every step');
  await p.screenshot({ path: OUT + '/plan_weeks.png' });
  await p.locator('.dp-tab', { hasText: 'What was checked' }).click(); await p.waitForTimeout(200);
  const f0 = await p.evaluate(() => ({ n: document.querySelectorAll('.dp-s').length, open: document.querySelectorAll('.dp-s[open]').length }));
  ok(f0.n === 2 && f0.open === 0, 'What was checked folds each source', f0);
  // 4. Night, and a phone
  await p.evaluate(() => document.body.setAttribute('data-theme', 'night')); await p.waitForTimeout(300);
  const nt = await p.evaluate(() => getComputedStyle(document.querySelector('.dp')).backgroundColor);
  ok(nt === 'rgb(32, 26, 43)', 'by Night the plan takes the Night colours', nt);
  await p.screenshot({ path: OUT + '/plan_night.png' });
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(400);
  const ph = await p.evaluate(() => { const r = document.querySelector('.dp').getBoundingClientRect(); return { l: Math.round(r.left), r: Math.round(r.right), vw: innerWidth, sx: document.documentElement.scrollWidth }; });
  ok(ph.l >= 16 && ph.r <= ph.vw - 16 && ph.sx <= ph.vw, 'on a phone the plan fits the screen', ph);
  await p.setViewportSize({ width: 1280, height: 900 }); await p.evaluate(() => document.body.setAttribute('data-theme', 'day')); await p.waitForTimeout(300);
  // 5. Remove from this device: two presses, the goal stays
  await p.click('#dpRemove'); await p.waitForTimeout(150);
  const r1 = await p.evaluate(() => ({ has: IngDPhil.has(), label: (document.getElementById('dpRemove') || {}).textContent }));
  ok(r1.has === true && r1.label === 'Press again to remove it', 'the first press only asks again', r1);
  await p.click('#dpRemove'); await p.waitForTimeout(300);
  const r2 = await p.evaluate(() => ({ has: IngDPhil.has(), goal: (IngCareer.state().goals || []).filter(g => g.dphil).length, empty: /Open your plan file/.test((document.querySelector('.dp') || {}).textContent || '') }));
  ok(r2.has === false && r2.goal === 1 && r2.empty, 'the second press removes the plan from the device; its goal stays in Goals and plan', r2);
  await p.screenshot({ path: OUT + '/plan_removed.png' });
  await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  const c2 = await p.evaluate(() => (document.getElementById('dpCard') || {}).textContent || '');
  ok(/Its steps are in Goals and plan/.test(c2), 'the card then says the steps are still in Goals and plan', c2);
  // 6. another person's profile: no card
  const other = await p.evaluate(async () => { const w = ms => new Promise(r => setTimeout(r, ms)); const S = IngCareer.state(); S.profile.isMe = false; S.ui.room = 'mentor'; IngCareer.render(); await w(300); IngCounsel.go('go'); await w(600);
    const has = !!document.getElementById('dpCard'); S.profile.isMe = true; IngCareer.render(); return has; });
  ok(other === false, 'another person\'s profile shows no plan card', other);
  ok(errs.length === 0, 'no page errors', errs);
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL (crash) ' + e.message); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
