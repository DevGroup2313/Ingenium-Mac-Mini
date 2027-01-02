// t_918_panels.js URL OUT : Ingenium 9.18. The Gold and Silver choice folded into every head's customising panel (her words: "the
// Gold/Silver toggle needs to be folded into the existing customising panel"); the same key and panel on the heads that had none (Vocatio,
// Opes, Fabrica, Vesta); Vesta's instruments (the pool, the lamp with a real flame, the abacus, the hourglass with its purple or natural
// sand), each answering the pointer and a press
// (her words: "I want all of the 3D instruments to be interactive and clickable everywhere and animated and responsive to clicks and
// hovers"); Concordia's crisp night. Every head is pressed and hovered, and must answer; no page error.
const pw = require('playwright'), fs = require('fs'), path = require('path');
const URL = process.argv[2] || 'http://127.0.0.1:8193/ingenium.html', OUT = process.argv[3] || '/tmp/t918p';
fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) { pass++; console.log('PASS ' + m); } else { fail++; console.log('FAIL ' + m + (d !== undefined ? '  ' + JSON.stringify(d).slice(0, 400) : '')); } };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200)));
  await p.goto(URL); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 240000 }); await p.waitForTimeout(800);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} try { state.theme = 'day'; applyTheme(); } catch (e) {} });
  await p.waitForTimeout(1200);
  // the terms, accepted as a person accepts them the first time: the box ticked, then "I agree" (modules/r326.js; the master copy
  // does not ask its owner, every other edition does, as t_918_metal.js accepts them)
  for (let i = 0; i < 3; i++) {
    const left = await p.evaluate(() => { const v = [...document.querySelectorAll('.tg-veil')].filter((x) => x.offsetParent !== null || getComputedStyle(x).position === 'fixed'); if (!v.length) return 0;
      const t = document.getElementById('tgTick'); if (t && !t.checked) t.click(); const k = document.getElementById('tgAgree'); if (k && !k.disabled) k.click(); return v.length; });
    if (!left) break; await p.waitForTimeout(900);
  }
  const wake = async () => { await p.mouse.move(720, 860, { steps: 2 }); await p.mouse.move(700, 880, { steps: 2 }); };
  const HEADS = ['models', 'blend', 'guide', 'settings', 'build', 'lector', 'career', 'instrumenta', 'fabrica', 'focus'];
  const have = await p.evaluate((H) => H.filter((pg) => !!document.getElementById('page-' + pg)), HEADS);
  const go = async (pg) => { await p.evaluate((pg) => { try { go(pg); } catch (e) {} window.scrollTo(0, 0); }, pg); await wake(); await p.waitForTimeout(2600); };
  const openPanel = async (pg) => { await p.locator('#page-' + pg + ' .ihx-ic-ck:visible').first().click({ timeout: 15000 }); await p.waitForTimeout(700);
    return p.evaluate((pg) => { const pan = [...document.querySelectorAll('#page-' + pg + ' .ihx-ic-panel')].find((x) => !x.hidden); if (!pan) return null;
      const now = pan.querySelector('.ihx-ic-metal .ihx-ic-mt.is-now'); return { kids: [...pan.children].map((c) => c.className.split(' ')[0]), metal: now ? (now.classList.contains('ihx-ic-mt-gold') ? 'gold' : 'silver') : null,
        opts: [...pan.querySelectorAll('.ihx-ic-opt')].map((o) => [o.querySelector('b') && o.querySelector('b').textContent, o.classList.contains('is-now')]) }; }, pg); };
  const close = async () => { await p.keyboard.press('Escape'); await p.waitForTimeout(400); };
  // 1. every head: one customising key; its panel opens with the metal's row first (after its title and hint); no coin anywhere
  for (const pg of have) {
    await go(pg);
    const n = await p.evaluate((pg) => [...document.querySelectorAll('#page-' + pg + ' .ihx-ic-ck')].filter((k) => k.offsetParent !== null).length, pg);
    const pan = n ? await openPanel(pg) : null;
    ok(n === 1 && pan && pan.kids[2] === 'ihx-ic-metal' && pan.metal === 'gold', pg + ': one customising key; its panel holds the Gold and Silver row, Gold marked', { n, pan });
    if (pan) await close();
  }
  ok(await p.evaluate(() => document.querySelectorAll('.ihx-mt-ck').length) === 0, 'no separate coin key anywhere');
  // 2. a press on Silver in one panel turns every instrument and every panel
  const first = have[0]; await go(first); await openPanel(first);
  await p.locator('#page-' + first + ' .ihx-ic-panel:visible .ihx-ic-mt-silver').click(); await p.waitForTimeout(1500); await close();
  const st = await p.evaluate(() => ({ html: document.documentElement.getAttribute('data-ing-metal'), api: window.IngMetal && IngMetal.get(), rows: [...new Set([...document.querySelectorAll('.ihx-ic-metal .ihx-ic-mt.is-now')].map((x) => x.classList.contains('ihx-ic-mt-gold') ? 'gold' : 'silver'))] }));
  ok(st.html === 'silver' && st.api === 'silver' && st.rows.join() === 'silver', 'Silver in one panel: every instrument and every panel in silver', st);
  // another head's panel says silver too: Vocatio's where the edition has it (the master and the Full edition), else the next head it has
  const second = have.includes('career') ? 'career' : have.find((pg) => pg !== first);
  await go(second); const pc = await openPanel(second); ok(pc && pc.metal === 'silver', (second === 'career' ? 'Vocatio' : second) + '\'s panel says silver too', pc); await close();
  await go(first); await openPanel(first); await p.locator('#page-' + first + ' .ihx-ic-panel:visible .ihx-ic-mt-gold').click(); await p.waitForTimeout(1200); await close();
  ok(await p.evaluate(() => document.documentElement.getAttribute('data-ing-metal') === 'gold'), 'Gold again from the panel');
  // 3. Vesta: the pool, the lamp, the abacus
  if (have.includes('focus')) {
    await go('focus'); const pv = await openPanel('focus');
    ok(pv && pv.opts.length === 4 && pv.opts[0][1] === true && pv.kids[2] === 'ihx-ic-metal', 'Vesta\'s panel: the metal\'s row, then the pool (chosen), the lamp, the abacus and the hourglass', pv);
    await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-opt').nth(1).click(); await p.waitForTimeout(2500); await close();
    let s = await p.evaluate(() => window.IngVestaInst && IngVestaInst.state());
    ok(s && s.chosen === 'lamp' && s.on && s.off, 'the lamp chosen: it stands on the card, the stones under the water', s);
    await p.waitForTimeout(2500); s = await p.evaluate(() => IngVestaInst.state());
    ok(s.flame === true, 'the real flame is drawn (its photographs on the graphics chip)', s);
    const box = await p.locator('#page-focus .vx-inst').boundingBox();
    const shot = async (tag) => p.screenshot({ path: path.join(OUT, 'vesta_' + tag + '.png'), clip: box });
    const d = async (a, b) => { const A = fs.readFileSync(a), B = fs.readFileSync(b); let n = 0; const L = Math.min(A.length, B.length); for (let i = 0; i < L; i += 7) if (A[i] !== B[i]) n++; return n / (L / 7); };
    await p.mouse.move(10, 10); await p.waitForTimeout(800); await shot('lamp_a'); await p.waitForTimeout(700); await shot('lamp_b');
    ok(await d(path.join(OUT, 'vesta_lamp_a.png'), path.join(OUT, 'vesta_lamp_b.png')) > 0.0005, 'the flame moves while nothing is pressed');
    await p.mouse.move(box.x + box.width * 0.5, box.y + box.height * 0.5, { steps: 4 }); await p.waitForTimeout(700);
    const tr = await p.evaluate(() => getComputedStyle(document.querySelector('#page-focus .vx-inst')).translate);
    ok(tr && tr !== 'none' && tr !== '0px', 'under the pointer, the lamp lifts', tr);
    await p.mouse.click(box.x + box.width * 0.6, box.y + box.height * 0.5); await p.waitForTimeout(250); await shot('lamp_flare');
    ok(errs.length === 0, 'the press on the lamp brings no error', errs);
    await go('focus'); await openPanel('focus'); await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-opt').nth(2).click(); await p.waitForTimeout(2000); await close();
    s = await p.evaluate(() => IngVestaInst.state()); ok(s.chosen === 'abacus' && s.on && s.off, 'the abacus chosen: it stands on the card', s);
    const bx2 = await p.locator('#page-focus .vx-inst').boundingBox(); await p.mouse.click(bx2.x + bx2.width * 0.5, bx2.y + bx2.height * 0.5); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(OUT, 'vesta_abacus_0.png'), clip: bx2 }); await p.waitForTimeout(1400); await p.screenshot({ path: path.join(OUT, 'vesta_abacus_1.png'), clip: bx2 });
    ok(await d(path.join(OUT, 'vesta_abacus_0.png'), path.join(OUT, 'vesta_abacus_1.png')) > 0.001, 'a press slides the abacus\'s bead');
    await p.evaluate(() => { try { state.theme = 'night'; applyTheme(); } catch (e) {} }); await p.waitForTimeout(1500); await p.screenshot({ path: path.join(OUT, 'vesta_abacus_night.png'), clip: bx2 });
    await openPanel('focus'); await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-mt-silver').click(); await p.waitForTimeout(1500); await close();
    await p.screenshot({ path: path.join(OUT, 'vesta_abacus_night_silver.png'), clip: bx2 });
    ok(await d(path.join(OUT, 'vesta_abacus_night.png'), path.join(OUT, 'vesta_abacus_night_silver.png')) > 0.01, 'the abacus turns silver with every instrument');
    await openPanel('focus'); await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-mt-gold').click(); await p.waitForTimeout(800); await close();
    await p.evaluate(() => { try { state.theme = 'day'; applyTheme(); } catch (e) {} });
    // the hourglass (9.18): purple sand first, a row of its own for the sand, a press turns it, in gold and in silver
    await openPanel('focus'); ok(await p.locator('#page-focus .ihx-ic-panel:visible .vx-sand-row').count() === 0, 'no sand row while the abacus is chosen');
    await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-opt').nth(3).click(); await p.waitForTimeout(1500);
    const row = await p.evaluate(() => { const r = document.querySelector('#page-focus .ihx-ic-panel:not([hidden]) .vx-sand-row'); return r ? { kids: r.children.length, now: [...r.querySelectorAll('.is-now')].map((x) => x.className) } : null; });
    ok(row && row.kids === 3 && row.now.length === 1 && /vx-sand-purple/.test(row.now[0]), 'the hourglass chosen: the sand row under the choices, Purple marked', row);
    await close(); s = await p.evaluate(() => Object.assign({}, IngVestaInst.state(), { sand: IngVestaInst.sand() })); ok(s.chosen === 'hourglass' && s.on && s.off && s.sand === 'purple', 'the hourglass stands on the card, its sand purple', s);
    const bx3 = await p.locator('#page-focus .vx-inst').boundingBox(); await p.mouse.move(10, 10); await p.waitForTimeout(3000);
    await p.screenshot({ path: path.join(OUT, 'vesta_hg_a.png'), clip: bx3 }); await p.waitForTimeout(4000); await p.screenshot({ path: path.join(OUT, 'vesta_hg_b.png'), clip: bx3 });
    ok(await d(path.join(OUT, 'vesta_hg_a.png'), path.join(OUT, 'vesta_hg_b.png')) > 0.0005, 'the sand runs while nothing is pressed');
    const purple = await p.evaluate(() => { const c = document.querySelector('#page-focus .vx-inst'), g = c.getContext('2d'), d = g.getImageData(0, 0, c.width, c.height).data; let n = 0, v = 0;
      for (let i = 0; i < d.length; i += 16) { if (d[i + 3] > 200) { n++; if (d[i + 2] > d[i] + 40 && d[i + 2] > d[i + 1] + 50) v++; } } return v / Math.max(1, n); });
    ok(purple > 0.02, 'the sand is drawn in violet', purple);
    await p.mouse.click(bx3.x + bx3.width * 0.5, bx3.y + bx3.height * 0.5); await p.waitForTimeout(300);
    ok(await p.evaluate(() => IngVestaInst.hourglass().turning === true), 'a press turns the hourglass');
    await openPanel('focus'); await p.locator('#page-focus .ihx-ic-panel:visible .vx-sand-natural').click(); await p.waitForTimeout(2600); await close();
    const nat = await p.evaluate(() => { const c = document.querySelector('#page-focus .vx-inst'), g = c.getContext('2d'), d = g.getImageData(0, 0, c.width, c.height).data; let n = 0, v = 0;
      for (let i = 0; i < d.length; i += 16) { if (d[i + 3] > 200) { n++; if (d[i + 2] > d[i] + 40 && d[i + 2] > d[i + 1] + 50) v++; } } return v / Math.max(1, n); });
    ok(await p.evaluate(() => IngVestaInst.sand() === 'natural') && nat < purple * 0.5, 'Natural in the sand row: the sand drawn in its natural colour, and kept', { purple, nat });
    await p.screenshot({ path: path.join(OUT, 'vesta_hg_natural.png'), clip: bx3 });
    await openPanel('focus'); await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-mt-silver').click(); await p.waitForTimeout(1500); await close();
    await p.screenshot({ path: path.join(OUT, 'vesta_hg_silver.png'), clip: bx3 });
    ok(await d(path.join(OUT, 'vesta_hg_natural.png'), path.join(OUT, 'vesta_hg_silver.png')) > 0.01, 'the hourglass turns silver with every instrument');
    await openPanel('focus'); await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-mt-gold').click(); await p.waitForTimeout(600);
    await p.locator('#page-focus .ihx-ic-panel:visible .vx-sand-purple').click(); await p.waitForTimeout(600);
    await p.locator('#page-focus .ihx-ic-panel:visible .ihx-ic-opt').nth(0).click(); await p.waitForTimeout(1500); await close();
    s = await p.evaluate(() => IngVestaInst.state()); ok(s.chosen === 'pool' && !s.on && !s.off, 'the pool chosen again: the stones back, the instrument gone', s);
    await p.evaluate(() => { try { state.theme = 'day'; applyTheme(); } catch (e) {} });
  }
  // 4. Concordia's night: the crisp night's picture
  await p.evaluate(() => { try { state.theme = 'night'; applyTheme(); } catch (e) {} }); await go('blend');
  // 9.18: the hourglass's drawing context and the saved page switch once shared one name in r472.js, so that after the hourglass was
  // first drawn no page would open any more; each has its own name now
  ok(await p.evaluate(() => !!document.getElementById('page-blend').offsetParent), 'after the hourglass has been drawn, another page still opens (Concordia)');
  const bg = await p.evaluate(() => { const h = document.querySelector('#page-blend .bx-head'); return h ? getComputedStyle(h).backgroundImage.slice(0, 80) + '|' + getComputedStyle(h).backgroundImage.length : ''; });
  ok(/data:image\/webp/.test(bg), 'Concordia by Night: its picture is there', bg);
  const cbx = await p.locator('#page-blend .bx-head').boundingBox(); if (cbx) await p.screenshot({ path: path.join(OUT, 'concordia_night.png'), clip: cbx });
  ok(errs.length === 0, 'no page error', errs.slice(0, 5));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})();
