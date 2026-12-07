// node rig/t_839_guide_sound.js <page url> [--inject build/modules/r438.js]
// 8.39: every key of the Guide is heard (modules/r438.js). Her words (7 December 2026): "Most of the sections on the Guide cards and
// buttons do not have any sound, they simply lift upon hover, it makes the page too quiet and does not match the rest of the app, please
// fix it." The whole Guide is shown at once; the pointer comes onto each key one after another, as a person's would, and the app's sounds
// must answer each with their tick; a chapter pressed must give the key's sound; nothing on the page may be drawn differently from before
// (the mark is one with no look of its own); and the page must raise no error. --inject runs the module on a page built before it, to try
// it before a build. Every person named here is invented.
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
  await p.waitForTimeout(1200);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(1500);
  await p.evaluate(() => { try { go('guide'); } catch (e) {} });
  await p.waitForTimeout(1200);
  ok(await p.evaluate(() => !!window.IngGuideSound), 'the Guide\'s keys are given their sound (modules/r438.js is on the page)');
  // a first press on the page's own title, so the sounds may play (a browser allows sound only after a person's touch)
  const t = await p.evaluate(() => { const h = document.querySelector('#page-guide .page-title'); const r = h.getBoundingClientRect(); return [r.left + 8, r.top + r.height / 2]; });
  await p.mouse.click(t[0], t[1]);
  await p.waitForTimeout(300);
  // the look of every key before the pointer has touched any, to be compared after
  const look = () => p.evaluate(() => [...document.querySelectorAll('#page-guide .tour-entry-chap, #page-guide .gd-newkey, #page-guide .rm-allkey, #page-guide .gd-head')]
    .slice(0, 12).map(e => { const c = getComputedStyle(e); return [c.backgroundColor, c.boxShadow, c.color, c.borderRadius, c.transform].join('|'); }));
  const before = await look();
  // the whole Guide at once (its own key), so every room's keys are on the page
  await p.evaluate(() => { const k = document.querySelector('#page-guide .rm-allkey'); if (k) k.click(); });
  await p.waitForTimeout(900);
  const keys = await p.evaluate(() => {
    const isK = e => e.matches('button,[role="button"],[role="tab"],summary,.gd-head,.tour-entry-chap,.gd-newkey,.rm-allkey,.tip-fold-btn');
    const seen = e => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e); return r.width > 6 && r.height > 6 && c.visibility !== 'hidden' && c.display !== 'none' && !e.disabled; };
    const all = [...document.querySelectorAll('#page-guide *')].filter(e => isK(e) && seen(e) && !(e.parentElement && e.parentElement.closest('button,[role="button"],summary,.gd-head,.tour-entry-chap')));
    all.forEach((e, i) => e.setAttribute('data-t839', i));
    return all.map((e, i) => ({ i, k: e.tagName.toLowerCase() + '.' + [...e.classList].filter(c => c !== 'hd-key').slice(0, 2).join('.'), t: (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 30) }));
  });
  console.log('keys on the whole Guide:', keys.length);
  const silent = [], kinds = {};
  for (const k of keys.slice(0, 160)) {
    const at = await p.evaluate((i) => { const e = document.querySelector('[data-t839="' + i + '"]'); if (!e) return null; e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(); return [r.left + Math.min(r.width / 2, 40), r.top + r.height / 2]; }, k.i);
    if (!at) continue;
    // twice at most: a tick the sounds hold back because another sound has only just played (their own gaps) is tried once more,
    // as a person's pointer would come back onto the key; a key never heard is silent
    let heard = false;
    for (let n = 0; n < 2 && !heard; n++) {
      await p.mouse.move(2, 470); await p.waitForTimeout(n ? 700 : 380);
      const h0 = await p.evaluate(() => IngSound.count());
      await p.mouse.move(at[0], at[1]); await p.waitForTimeout(180);
      heard = (await p.evaluate(() => IngSound.count())) > h0;
    }
    kinds[k.k] = (kinds[k.k] || 0) + 1;
    if (!heard) silent.push(k.k + ' "' + k.t + '"');
  }
  console.log('kinds tried:', Object.entries(kinds).map(([k, n]) => n + ' ' + k).join(', '));
  ok(silent.length === 0, 'every key of the Guide gives its tick as the pointer comes onto it', silent.length + ' silent: ' + silent.slice(0, 12).join(' | '));
  // a chapter pressed: the key's own sound as it goes down
  const ch = await p.evaluate(() => { const e = [...document.querySelectorAll('#page-guide .tour-entry-chap')].find(x => x.getBoundingClientRect().width > 6); if (!e) return null; e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(); return [r.left + 30, r.top + r.height / 2]; });
  if (ch) {
    await p.mouse.move(ch[0], ch[1]); await p.waitForTimeout(250);
    const h0 = await p.evaluate(() => IngSound.count());
    await p.mouse.down(); await p.waitForTimeout(120);
    const h1 = await p.evaluate(() => IngSound.count());
    await p.mouse.up(); await p.waitForTimeout(500);
    ok(h1 > h0, 'a chapter pressed gives the key\'s sound', h0 + ' -> ' + h1);
    await p.evaluate(() => { try { tourEnd(); } catch (e) {} try { go('guide'); } catch (e) {} });
    await p.waitForTimeout(600);
  } else ok(false, 'a chapter is on the Guide');
  // nothing is drawn differently (the mark has no look of its own): the same keys, in the Start here room again, at rest
  await p.evaluate(() => { const k = document.querySelector('#page-guide .rm-tab'); if (k) k.click(); });
  await p.mouse.move(2, 470); await p.waitForTimeout(900);
  const after = await look();
  ok(JSON.stringify(after) === JSON.stringify(before), 'the keys look as they did before the pointer touched them', JSON.stringify([before[0], after[0]]));
  ok(errs.length === 0, 'the page raised no error', errs.slice(0, 3).join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error('stopped:', e.message); process.exit(2); });
