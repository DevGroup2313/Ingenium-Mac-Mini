// NO LICENCE IS GRANTED. See LICENCE.txt.
// 8.95: Opes's astrolabe draws fewer pictures while it is only seen (modules/r443.js). Her answer (27 December 2026) to calming Opes's
// astrolabe, Vesta and the logo: "Yes, calm them". The astrolabe's own draw calls are counted, and made to do nothing, so that each
// picture costs this machine nothing and the astrolabe's own pace shows (on a machine with no graphics chip a picture of it takes
// longer than its pace allows). Checked: with the pointer away it draws clearly fewer pictures than with the pointer on the astrolabe
// itself, measured as the share of the page's own frames it draws in (a slow machine shows fewer frames; the share is the rule's);
// under the pointer it still draws in a third of them or more; no page errors. Without 8.95's rule both shares are alike.
//   node t_895_opes_pace.js <page url>
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
let pass = 0, fail = 0; const ok = (c, w, i) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + w + (c ? '' : '  ' + JSON.stringify(i))); };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 900, height: 640 } }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200)));
  await p.addInitScript(() => { const C = new Map(); window.__drawsBy = C;
    for (const P of [WebGLRenderingContext.prototype, WebGL2RenderingContext.prototype]) for (const f of ['drawArrays', 'drawElements', 'clear']) { const o = P[f];
      P[f] = function () { const id = (this.canvas && this.canvas.className) || '?'; if (f !== 'clear') { const s = C.get(id) || new Set(); s.add(window.__frameNo || 0); C.set(id, s); } if (id === 'oa-cv') return; return o.apply(this, arguments); }; }
    const raf = window.requestAnimationFrame.bind(window); let n = 0; (function tick() { n++; window.__frameNo = n; raf(tick); })(); });
  await p.goto(process.argv[2], { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 200 }); await p.waitForTimeout(10000);
  await p.evaluate(() => { const v = document.querySelector('.tg-veil'); const box = v && v.querySelector('input[type=checkbox]'); if (box && !box.checked) box.click();
    const g = [...document.querySelectorAll('.tg-veil button')].find((x) => /agree/i.test(x.textContent)); if (g) g.click(); }); await p.waitForTimeout(800);
  await p.evaluate(() => { try { if (typeof hideIntro === 'function') hideIntro(); } catch (e) {} }); await p.waitForTimeout(600); await p.keyboard.press('Escape'); await p.waitForTimeout(400);
  await p.evaluate(() => { try { IngLangKey.close(); } catch (e) {} try { go('instrumenta'); } catch (e) {} window.scrollTo(0, 0); }); await p.waitForTimeout(2500);
  const spot = await p.evaluate(() => { const c = document.querySelector('canvas.oa-cv'); if (!c) return []; const r = c.getBoundingClientRect(), hits = [];
    for (let fx = 0.95; fx > 0.05; fx -= 0.05) for (let fy = 0.2; fy < 0.9; fy += 0.1) { const x = r.left + r.width * fx, y = r.top + r.height * fy; if (document.elementFromPoint(x, y) === c) hits.push([x, y]); }
    return hits; });
  ok(spot.length > 0, 'the astrolabe is on the page, with places where the pointer reaches it', spot.length);
  if (spot.length) {
    /* counted against the page's own frames: a slow machine shows fewer frames, but the share of them the astrolabe draws in is its rule */
    const n = () => p.evaluate(() => { const s = window.__drawsBy.get('oa-cv'); return [s ? s.size : 0, window.__frameNo || 0]; });
    const rate = async (over) => { await p.mouse.move(over ? spot[0][0] : 20, over ? spot[0][1] : 600); await p.waitForTimeout(over ? 300 : 1800); const a = await n(), t0 = Date.now();
      for (let k = 0; k < 10; k++) { if (over) { const q = spot[(k * 7) % spot.length]; await p.mouse.move(q[0], q[1], { steps: 4 }); } else await p.mouse.move(20 + 6 * (k % 2), 600 - 4 * k); await p.waitForTimeout(500); }
      const z = await n(), s = (Date.now() - t0) / 1000; return { a_s: (z[0] - a[0]) / s, fps: (z[1] - a[1]) / s, share: (z[0] - a[0]) / Math.max(1, z[1] - a[1]) }; };
    const away = await rate(false), over = await rate(true);
    console.log('pointer away: ' + away.a_s.toFixed(1) + ' pictures a second in ' + away.fps.toFixed(1) + ' frames (' + Math.round(100 * away.share) + '%); on the astrolabe: ' +
      over.a_s.toFixed(1) + ' in ' + over.fps.toFixed(1) + ' (' + Math.round(100 * over.share) + '%)');
    ok(over.share >= 0.35, 'on the astrolabe it draws in a third of the frames or more (30 a second where the screen shows 60)', over);
    ok(away.a_s > 0 && away.share <= over.share * 0.75, 'with the pointer away it draws in fewer of the frames, and still moves', { away, over });
  }
  ok(errs.length === 0, 'no page error', errs.slice(0, 3));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the check could not run: ' + String(e).slice(0, 300)); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
