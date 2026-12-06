// node rig/t_838.js <page url>
// 8.38: the Quiet Screen 3.3 (thoughts/quiet_screen.html, "v:3,rev:3"): nine places, the elven valley and Númenor among them; a press on the
// open water starts a ring; the valley chosen, the sound on is its own. And R435 (modules/r435.js): a model file of the lineup is
// known by its name even when its download was given a mark such as " (1)", "(1)", "-2" or " 2", but only at the lineup's exact
// size. (The French back key, "Je reviens", is checked by rig/t_837_quiet.js in each language.)
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL_ = process.argv[2];
let pass = 0, fail = 0;
const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + String(typeof d === 'string' ? d : JSON.stringify(d)).slice(0, 300))); c ? pass++ : fail++; };
(async () => {
  const b = await pw.chromium.launch({ args: ['--js-flags=--max-old-space-size=6144', '--autoplay-policy=no-user-gesture-required', '--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 820 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(e => e.textContent.trim() === 'Enter' && e.offsetParent); if (x) x.click(); });
  await p.waitForTimeout(800);
  await p.evaluate(() => IngLang.set('en')); await p.waitForTimeout(400);
  ok(await p.evaluate(() => /v:3,rev:3/.test(document.documentElement.innerHTML)), 'the Quiet Screen is version 3.3');
  // ---- R435: the lineup's files, marked or not
  const K = await p.evaluate(() => {
    const k = (f, n) => { try { return lineupKeyOfRec({ fileName: f, sizeBytes: n }) || null; } catch (e) { return 'threw ' + e.message; } };
    const Q = 1280835840, V = 730895168;
    return { r435: !!(window.lineupKeyOfRec && lineupKeyOfRec.__r435), exact: k('Qwen3.5-2B-Q4_K_M.gguf', Q), paren: k('Qwen3.5-2B-Q4_K_M (1).gguf', Q),
      tight: k('LFM2.5-1.2B-Instruct-Q4_K_M(1).gguf', V), dash: k('Qwen3.5-2B-Q4_K_M-2.gguf', Q), space: k('Qwen3.5-2B-Q4_K_M 2.gguf', Q),
      wrongSize: k('Qwen3.5-2B-Q4_K_M (1).gguf', 1234), other: k('Something-else (1).gguf', Q) };
  });
  ok(K.r435, 'R435 is in the page', K);
  ok(K.exact === 'qwen3.5-2b', "Scriba's file by its own name is known as qwen3.5-2b", K.exact);
  ok(K.paren === 'qwen3.5-2b' && K.dash === 'qwen3.5-2b' && K.space === 'qwen3.5-2b', 'a download marked " (1)", "-2" or " 2" is known too', K);
  ok(K.tight === 'lfm2.5-1.2b-instruct', 'a mark with no space, "(1)", is known too (Velox\'s file)', K.tight);
  ok(K.wrongSize === null && K.other === null, 'a marked name at another size, or another name, is not taken for it', K);
  // ---- the Quiet Screen 3.3
  await p.evaluate(() => { if (window.IngQuiet && IngQuiet.open) IngQuiet.open(); else window.quietOpen(); });
  await p.waitForFunction(() => { const r = document.getElementById('ingQuiet'); return r && !r.hidden && getComputedStyle(r).display !== 'none'; }, null, { timeout: 15000 });
  await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = document.getElementById('ingQuiet-place'); if (k) k.click(); }); await p.waitForTimeout(400);
  const names = await p.evaluate(() => { const l = document.getElementById('ingQuiet-places'); return l ? Array.from(l.children).filter(e => !e.classList.contains('qsc-placenote')).map(e => e.textContent.trim()).filter(Boolean) : []; });
  ok(names.length >= 9 && names.some(n => /elven valley/i.test(n)) && names.some(n => /Númenor/.test(n)), 'its list holds nine places, the elven valley and Númenor among them', names);
  await p.evaluate(() => { const k = document.getElementById('ingQuiet-place'); if (k) k.click(); }); await p.waitForTimeout(300);
  const api = await p.evaluate(() => { const q = window.IngQuiet && IngQuiet.screen; return q ? Object.keys(q).join(',') : ''; });
  const Q = await p.evaluate(() => { const q = window.IngQuiet && IngQuiet.screen; return !!(q && q.scene && q.choose && q.sound && q.place); });
  ok(Q, 'the screen answers for its scene, its place and its sound', api);
  if (Q) {
    const W = await p.evaluate(() => { const S = IngQuiet.screen.scene(), L = S.layout, hy = L.hy || L.h * 0.58;
      for (let y = L.h - 30; y > hy + 20; y -= 15) for (let x = 40; x < L.w - 40; x += 37) { const t = document.elementFromPoint(x, y); if (t && t.closest('#ingQuiet') && !t.closest('button,[role=button],p,a,input,[id$="-places"]')) return { x, y }; }
      return null; });
    ok(!!W, 'a point of open water is found', W);
    if (W) { await p.mouse.click(W.x, W.y); await p.waitForTimeout(250);
      const st = await p.evaluate(() => { const s = IngQuiet.screen.scene(); return { rings: s.rings, clock: s.clock }; });
      ok(st.rings.some(r => r > 0 && Math.abs(st.clock - r) < 1.5), 'a press on the water starts a ring', st); }
    await p.evaluate(() => IngQuiet.screen.choose('vale')); await p.waitForTimeout(1500);
    const pl = await p.evaluate(() => { const v = IngQuiet.screen.place(); return typeof v === 'string' ? v : JSON.stringify(v); });
    ok(/vale/.test(pl || ''), 'the elven valley can be chosen', pl);
    await p.mouse.move(500, 400); await p.mouse.move(520, 410); await p.waitForTimeout(300);
    await p.click('#ingQuiet-sound', { timeout: 8000 }).catch(async () => { await p.evaluate(() => document.getElementById('ingQuiet-sound').click()); });
    await p.waitForTimeout(1500);
    const so = await p.evaluate(() => IngQuiet.screen.sound());
    ok(so && so.on && /^vale\|/.test(so.key || ''), "the sound on, it is the valley's own", so);
  }
  await p.keyboard.press('Escape'); await p.waitForTimeout(600);
  ok(errs.length === 0, 'no page errors', errs.join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL ' + e.message); process.exit(1); });
