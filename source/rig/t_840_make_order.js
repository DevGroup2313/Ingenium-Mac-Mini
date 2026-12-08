// node rig/t_840_make_order.js <page url> [--inject build/modules/r440.js]
// 8.39: the side bar's Make section in her order (modules/r440.js). Her words (7 December 2026): "I want you to move the Opes page to the
// top of the "Make" section and move the Adamas page to the middle and have Fabrica as the third option, please reorganise the pages on
// the side navigation bar to fit that order." The keys under Make must read Opes, Adamas, Fabrica; each must still open its page; Make must
// still fold all three away and bring them back; and the page must raise no error. --inject runs the module on a page built before it.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs');
const URL = process.argv[2], INJ = process.argv.indexOf('--inject') > 0 ? process.argv[process.argv.indexOf('--inject') + 1] : null;
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' });
  if (INJ) { const src = fs.readFileSync(INJ, 'utf8').replace(/^[\s\S]*?<script>/, '').replace(/<\/script>[\s\S]*$/, ''); await ctx.addInitScript(src); }
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(5000);
  const under = () => p.evaluate(() => { const ls = [...document.querySelectorAll('.dock .grp-label')]; const m = ls.find(l => /^make\b/i.test((l.getAttribute('data-r431') || l.textContent || '').trim()));
    if (!m) return null; const out = []; let n = m.nextElementSibling; while (n && !n.classList.contains('grp-label')) { if (n.classList.contains('nav-btn')) out.push(n.getAttribute('data-page')); n = n.nextElementSibling; } return out; });
  const order = await under();
  console.log('under Make:', JSON.stringify(order));
  ok(JSON.stringify(order) === JSON.stringify(['instrumenta', 'build', 'fabrica']), 'Make reads Opes, Adamas, Fabrica', JSON.stringify(order));
  const names = await p.evaluate(() => ['instrumenta', 'build', 'fabrica'].map(k => { const e = document.querySelector('.dock .nav-btn[data-page="' + k + '"]'); return e ? e.textContent.trim() : null; }));
  ok(JSON.stringify(names) === JSON.stringify(['Opes', 'Adamas', 'Fabrica']), 'the three keys are named Opes, Adamas and Fabrica', JSON.stringify(names));
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  for (const k of ['instrumenta', 'build', 'fabrica']) {
    await p.evaluate(k => { const e = document.querySelector('.dock .nav-btn[data-page="' + k + '"]'); e.scrollIntoView({ block: 'center' }); e.click(); }, k);
    await p.waitForTimeout(900);
    const on = await p.evaluate(k => { const s = document.getElementById('page-' + k); return !!s && (s.classList.contains('active') || getComputedStyle(s).display !== 'none'); }, k);
    ok(on, 'its key opens the page "' + k + '"');
  }
  await p.evaluate(() => { try { go('home'); } catch (e) {} });
  await p.waitForTimeout(600);
  // Make folds its three pages away and brings them back, in the same order
  const fold = async () => p.evaluate(() => { const ls = [...document.querySelectorAll('.dock .grp-label')]; const m = ls.find(l => /^make\b/i.test((l.getAttribute('data-r431') || l.textContent || '').trim())); m.click(); });
  const shown = () => p.evaluate(() => ['instrumenta', 'build', 'fabrica'].map(k => { const e = document.querySelector('.dock .nav-btn[data-page="' + k + '"]'); return !!e && e.getBoundingClientRect().height > 4 && getComputedStyle(e).display !== 'none'; }));
  const s0 = await shown(); await fold(); await p.waitForTimeout(700); const s1 = await shown(); await fold(); await p.waitForTimeout(700); const s2 = await shown();
  ok(s0.every(Boolean) && s1.every(x => !x) && s2.every(Boolean), 'Make folds all three away and brings them back', JSON.stringify([s0, s1, s2]));
  ok(JSON.stringify(await under()) === JSON.stringify(['instrumenta', 'build', 'fabrica']), 'the order holds after folding');
  ok(errs.length === 0, 'the page raised no error', errs.slice(0, 3).join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error('stopped:', e.message); process.exit(2); });
