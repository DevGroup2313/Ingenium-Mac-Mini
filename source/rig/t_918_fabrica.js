// t_918_fabrica.js URL OUT [master|full|gift|demo] : Ingenium 9.18. Fabrica's loom, hand press and tower of floors beside the tree of
// your versions (modules/r473.js, source/ingenium_heads/lands/fabrica). The owner's words (1 January 2027): "I approve of all the
// previews for Fabrica's 3D instruments, I want you to build the loom, the hand press, and the tower of floors into the app in addition
// to the Fabrica tree." And: "I want all of the 3D instruments to be interactive and clickable everywhere and animated and responsive to
// clicks and hovers." Fabrica's customising panel lists the four; each is drawn by Day and by Night, in gold and in silver; it lifts and
// leans under the pointer, a press (or Enter) plays its movement and it comes back to rest exactly; with Motion set to minimal only the
// lights answer; at rest it stops; the tree is hidden and stops while another is chosen, and turns again when chosen; the choice is kept;
// the words follow the language. The gift and demo editions have no Fabrica, and so no r473 either.
// SHOTS=1 keeps pictures of the head card (SCALE=2 for sharp ones).
const pw = require('playwright'), fs = require('fs'), path = require('path');
const URL = process.argv[2] || 'http://127.0.0.1:8193/ingenium.html', OUT = process.argv[3] || '/tmp/t918f', ED = process.argv[4] || 'master';
fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) { pass++; console.log('PASS ' + m); } else { fail++; console.log('FAIL ' + m + (d !== undefined ? '  ' + JSON.stringify(d).slice(0, 400) : '')); } };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: +(process.env.SCALE || 1) }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200)));
  const boot = async () => { await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 240000 }); await p.waitForTimeout(800);
    await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} try { state.theme = 'day'; applyTheme(); } catch (e) {} });
    await p.waitForTimeout(1200);
    // the terms, accepted as a person accepts them the first time: the box ticked, then "I agree" (modules/r326.js; the master copy
    // does not ask its owner, every other edition does, as t_918_metal.js accepts them)
    for (let i = 0; i < 3; i++) {
      const left = await p.evaluate(() => { const v = [...document.querySelectorAll('.tg-veil')].filter((x) => x.offsetParent !== null || getComputedStyle(x).position === 'fixed'); if (!v.length) return 0;
        const t = document.getElementById('tgTick'); if (t && !t.checked) t.click(); const k = document.getElementById('tgAgree'); if (k && !k.disabled) k.click(); return v.length; });
      if (!left) break; await p.waitForTimeout(900);
    } };
  await p.goto(URL); await boot();
  const wake = async () => { await p.mouse.move(720, 860, { steps: 2 }); await p.mouse.move(700, 880, { steps: 2 }); };
  const has = await p.evaluate(() => ({ page: !!document.getElementById('page-fabrica'), opts: !!(window.IngHeadOpts && IngHeadOpts.fabrica), part: !!(window.__ingParts && __ingParts.p473), api: !!window.IngFabricaInst }));
  if (ED === 'gift' || ED === 'demo') {
    ok(!has.page && !has.opts && !has.part && !has.api, ED + ': no Fabrica, so no Fabrica instruments either', has);
    ok(errs.length === 0, 'no page error', errs); console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
  }
  ok(has.page && has.opts && has.part && has.api, ED + ': Fabrica and its instruments are here', has);
  const go = async (pg) => { await p.evaluate((pg) => { try { go(pg); } catch (e) {} window.scrollTo(0, 0); }, pg); await wake(); await p.waitForTimeout(2600); };
  const st = () => p.evaluate(() => window.IngFabricaInst && IngFabricaInst.state());
  const canv = () => p.evaluate(() => { const c = document.querySelector('#page-fabrica .fx-cv'); if (!c || !c.width) return null; const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
    let h = 0, n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 8) n++; for (let i = 0; i < d.length; i += 13) h = (h * 31 + d[i]) % 1000000007; return { w: c.width, fill: +(n / (d.length / 4)).toFixed(4), h }; });
  const dump = async (tag) => { const u = await p.evaluate(() => { const c = document.querySelector('#page-fabrica .fx-cv'); return c ? c.toDataURL('image/png') : null; }); if (u) fs.writeFileSync(path.join(OUT, 'canvas_' + tag + '.png'), Buffer.from(u.split(',')[1], 'base64')); };
  const steady = async () => { let a = await canv(); for (let k = 0; k < 20; k++) { await p.waitForTimeout(500); const c = await canv(); if (c && a && c.h === a.h && c.fill > 0.12) return c; a = c; } return a; };
  const until = async (f, ms) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { if (await f()) return true; await p.waitForTimeout(150); } return false; };
  const openPanel = async () => { await p.locator('#page-fabrica .ihx-ic-ck:visible').first().click({ timeout: 15000 }); await p.waitForTimeout(700);
    return p.evaluate(() => { const pan = [...document.querySelectorAll('#page-fabrica .ihx-ic-panel')].find((x) => !x.hidden); if (!pan) return null;
      return { kids: [...pan.children].map((c) => c.className.split(' ')[0]), title: (pan.querySelector('.ihx-ic-title') || {}).textContent,
        opts: [...pan.querySelectorAll('.ihx-ic-opt')].map((o) => [o.querySelector('b') && o.querySelector('b').textContent, o.classList.contains('is-now')]) }; }); };
  const close = async () => { await p.keyboard.press('Escape'); await p.waitForTimeout(400); };
  const choose = async (i) => { await openPanel(); await p.locator('#page-fabrica .ihx-ic-panel:visible .ihx-ic-opt').nth(i).click(); await p.waitForTimeout(600); await close(); await p.mouse.move(10, 880, { steps: 2 }); await p.waitForTimeout(1500); };   // (the pointer away: not over the instrument)
  const tree = () => p.evaluate(() => { const s = document.querySelector('#page-fabrica .fbt-stage'); return { vis: s ? getComputedStyle(s).visibility : null, angle: window.IngTree ? IngTree.state().angle : null }; });
  const head = async () => p.locator('#page-fabrica section.skh').first().boundingBox();
  const shot = async (tag) => { if (!process.env.SHOTS) return; const bx = await head(); if (bx) await p.screenshot({ path: path.join(OUT, 'fab_' + tag + '.png'), clip: bx }); };
  const theme = async (t) => { await p.evaluate((t) => { state.theme = t; applyTheme(); }, t); await p.waitForTimeout(900); };
  const metal = async (m) => { await p.evaluate((m) => IngMetal.set(m), m); await p.waitForTimeout(900); };

  await go('fabrica');
  const p0 = await openPanel();
  ok(p0 && p0.kids[2] === 'ihx-ic-metal' && p0.opts.length === 4 && p0.opts[0][1] === true && p0.opts.map((o) => o[0]).join('|') === 'The tree of your versions|The loom|The hand press|The tower of floors' && p0.title === "Fabrica's instrument",
    'Fabrica\'s panel: its title, the metal\'s row, then the tree (chosen), the loom, the hand press and the tower of floors', p0);
  await close();
  const t0 = await tree(); await p.waitForTimeout(1200); const t1 = await tree();
  ok(t0.vis === 'visible' && t0.angle !== t1.angle, 'the tree stands on the card and turns, as before', [t0, t1]);
  await shot('tree_day_gold');
  const NAMES = { 1: 'loom', 2: 'press', 3: 'tower' }, MID = { loom: 500, press: 380, tower: 500 };
  for (const i of [1, 2, 3]) {
    const id = NAMES[i]; await choose(i);
    let s = await st(); const tr = await tree();
    ok(s && s.chosen === id && s.mounted && s.on && s.off && tr.vis === 'hidden', id + ' chosen: it stands on the card, the tree hidden', { s, tr });
    ok(await p.evaluate((id) => document.documentElement.getAttribute('data-fab-inst') === id && localStorage.getItem('ing-fabrica-inst') === id && state.fabricaInst === id, id), id + ' kept with the app\'s choices and on the device');
    const a1 = await tree(); await p.waitForTimeout(1200); const a2 = await tree();
    ok(a1.angle === a2.angle, 'while the ' + id + ' is chosen the tree stops drawing', [a1, a2]);
    await until(async () => { const c = await canv(); return c && c.fill > 0.12; }, 8000);
    const rest = await steady(); await dump(id + '_rest');
    ok(rest && rest.fill > 0.12, 'the ' + id + ' is drawn (its pictures read)', rest);
    const pan = await openPanel(); ok(pan && pan.opts[i][1] === true && pan.opts.filter((o) => o[1]).length === 1, 'the panel marks the ' + id + ' as chosen', pan); await close();
    // the pointer: it lifts and leans, its star lights a little
    const bx = await p.locator('#page-fabrica .fx-inst').boundingBox();
    await p.mouse.move(bx.x + bx.width * 0.62, bx.y + bx.height * 0.4, { steps: 5 }); await p.waitForTimeout(900);
    const hv = await p.evaluate(() => { const t = document.querySelector('#page-fabrica .fx-tilt'); return { tr: getComputedStyle(t).translate, tf: t.style.transform, hv: IngFabricaInst.state().hv }; });
    ok(hv.tr && hv.tr !== 'none' && hv.tr !== '0px' && /rotateY/.test(hv.tf) && hv.hv > 0.5, 'under the pointer the ' + id + ' lifts, leans toward it and its star lights', hv);
    await p.mouse.move(10, 880, { steps: 3 }); await p.waitForTimeout(1200);
    const back = await steady(); if (back.h !== rest.h) await dump(id + '_back'); ok(back.h === rest.h, 'the pointer gone, the ' + id + ' is drawn as before', [rest.h, back.h]);
    // a press: it moves, then comes back exactly to rest
    await p.mouse.click(bx.x + bx.width * 0.5, bx.y + bx.height * 0.55); await p.waitForTimeout(MID[id]);
    s = await st(); const mid = await canv(); await shot(id + '_press_day_gold');
    ok(s.playing === id && s.pos > 0.15 && mid.h !== rest.h, 'a press plays the ' + id + '\'s movement', { s, mid: mid.h });
    await p.mouse.move(10, 880, { steps: 2 });
    ok(await until(async () => { const x = await st(); return x.playing === null; }, 12000), 'the movement ends');
    const after = await steady(); s = await st();
    ok(after.h === rest.h && s.pos === 0, 'and the ' + id + ' is back at rest, drawn exactly as before', [rest.h, after.h, s.pos]);
    // the keyboard: Enter presses it too
    await p.focus('#page-fabrica .fx-inst'); await p.keyboard.press('Enter'); await p.waitForTimeout(200); s = await st();
    ok(s.playing === id, 'Enter presses the ' + id + ' too', s);
    await until(async () => (await st()).playing === null, 12000); await p.evaluate(() => document.activeElement && document.activeElement.blur());
    const hint = await p.evaluate(() => [...document.querySelectorAll('#page-fabrica .skh-hint')].filter((h) => getComputedStyle(h).display !== 'none').map((h) => h.textContent));
    ok(hint.length === 1 && hint[0] === (await p.evaluate((id) => IngHeadOpts.fabrica.list().find((x) => x.id === id).desc, id)), 'the card\'s hint line speaks of the ' + id + ', not of the tree', hint);
    const label = await p.evaluate(() => document.querySelector('#page-fabrica .fx-inst').getAttribute('aria-label'));
    ok(label && label.indexOf(p0.opts[i][0]) === 0, 'the ' + id + ' is named for a screen reader', label);
    // Day and Night, gold and silver: four looks, each its own
    await shot(id + '_day_gold');
    const looks = { day_gold: rest.h };
    for (const [t, m] of [['day', 'silver'], ['night', 'silver'], ['night', 'gold']]) { await theme(t); await metal(m); await p.waitForTimeout(600);
      await until(async () => { const c = await canv(); return c && c.fill > 0.12 && Object.values(looks).indexOf(c.h) < 0; }, 8000);
      const c = await steady(); looks[t + '_' + m] = c.h; await shot(id + '_' + t + '_' + m); ok(c.fill > 0.12, 'the ' + id + ' by ' + t + ' in ' + m, c); }
    ok(new Set(Object.values(looks)).size === 4, 'the ' + id + '\'s four looks differ (Day and Night, gold and silver)', looks);
    await theme('day'); await metal('gold');
  }
  // Motion set to minimal: only the lights answer a press
  await p.evaluate(() => document.body.setAttribute('data-motion', 'minimal')); await p.waitForTimeout(600);
  await p.evaluate(() => IngFabricaInst.press()); await p.waitForTimeout(450); let s = await st();
  const sway = await p.evaluate(() => getComputedStyle(document.querySelector('#page-fabrica .fx-sway')).animationName);
  ok(s.playing === 'tower' && s.pos === 0 && sway === 'none', 'with Motion set to minimal nothing moves (the tower\'s floor stays, no sway); only its lights answer', { s, sway });
  await until(async () => (await st()).playing === null, 12000);
  await p.evaluate(() => document.body.setAttribute('data-motion', 'calm')); await p.waitForTimeout(400);
  // at rest: it stops, and it draws again when the app wakes
  await p.evaluate(() => { IngStill.now(); IngFabricaInst.press(); }); await p.waitForTimeout(500); s = await st();
  const paused = await p.evaluate(() => getComputedStyle(document.querySelector('#page-fabrica .fx-sway')).animationPlayState);
  ok(s.playing === null && paused === 'paused', 'at rest the instrument stops (no movement, its sway paused)', { s, paused });
  await wake(); await p.waitForTimeout(800); ok(await p.evaluate(() => !IngStill.on()), 'the app wakes at a touch');
  // the words follow the language
  await p.evaluate(() => IngLang.set('fr')); await p.waitForTimeout(900);
  const fr = await p.evaluate(() => ({ title: IngHeadOpts.fabrica.title(), label: document.querySelector('#page-fabrica .fx-inst').getAttribute('aria-label'), names: IngHeadOpts.fabrica.list().map((x) => x.name) }));
  ok(fr.title === 'L\u2019instrument de Fabrica' && /^La tour des étages\./.test(fr.label) && fr.names[1] === 'Le métier à tisser', 'in French: the panel\'s words and the instrument\'s name', fr);
  for (const l of ['ht', 'es', 'pt', 'it', 'nl', 'de']) { await p.evaluate((l) => IngLang.set(l), l); await p.waitForTimeout(300);
    const w = await p.evaluate(() => IngHeadOpts.fabrica.list().map((x) => x.name).join('|')); ok(w.indexOf('The ') < 0, 'in ' + l + ': the four names are translated', w); }
  await p.evaluate(() => IngLang.set('en')); await p.waitForTimeout(500);
  // the choice is kept: after a reload the press is still on the card
  await choose(2); await p.reload(); await boot(); await go('fabrica'); s = await st();
  ok(s && s.chosen === 'press' && s.on && (await tree()).vis === 'hidden', 'after a reload the hand press is still on the card', s);
  // the tree again: it stands and turns again
  await choose(0); s = await st(); const u0 = await tree(); await p.waitForTimeout(1200); const u1 = await tree();
  const shown = await p.evaluate(() => getComputedStyle(document.querySelector('#page-fabrica .fx-inst')).display);
  ok(s.chosen === 'tree' && !s.on && !s.off && shown === 'none' && u0.vis === 'visible' && u0.angle !== u1.angle, 'the tree chosen again: it stands on the card and turns; the others are gone', { s, u0, u1, shown });
  const th = await p.evaluate(() => [...document.querySelectorAll('#page-fabrica .skh-hint')].filter((h) => getComputedStyle(h).display !== 'none').map((h) => h.textContent));
  ok(th.length === 1 && /^Point at the tree/.test(th[0]), 'and the card\'s hint line is the tree\'s again', th);
  // the tree's silver: polished and deeper, as the three instruments' (her words, 1 January 2027: "the silver ones look too pale and
  // faded, please fix that"; patch_r294_rich.py); its gold is made from it as before. Pictures of its four looks with SHOTS=1.
  ok(await p.evaluate(() => [...document.scripts].some((s) => s.textContent.indexOf('function vcSilverM(') >= 0 && s.textContent.indexOf('fbRichHex(h)') >= 0)),
    'the tree carries the deeper silver of the three (its metal, ramps and fixed colours)');
  for (const [t, m] of [['day', 'gold'], ['day', 'silver'], ['night', 'silver'], ['night', 'gold']]) { await theme(t); await metal(m); await p.waitForTimeout(1500); await shot('tree_' + t + '_' + m); }
  await theme('day'); await metal('gold');
  ok(errs.length === 0, 'no page error', errs);
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the test stopped: ' + String(e).slice(0, 300)); process.exit(1); });
