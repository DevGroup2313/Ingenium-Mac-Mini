// Ingenium 8.30 and Phaistos 3.22: every page rests, on a computer's screen. Her words (3 December 2026): "I think that Phaistos or Ingenium
// might be overheating my devices again". For each page of the side bar: the page is shown, rest is called at once (IngStill.now(), the same
// rest that comes 30 s after the last touch, 12 s on a phone), and for 6 s are counted the page's own work (its main thread, CDP TaskDuration),
// its style passes a second, and the drawing process's share of a core (Chromium draws in software here, so drawing shows as processor time;
// /proc, Linux). 8.29 measured, at rest: Phaistos's Home 41 per cent of a core in drawing (its fire, tripod and pool drew on at 8 frames a
// second for ever, runtime.js), Ingenium's Models 13 per cent and 32 style passes a second (the turret swayed for ever, r304).
//   node rig/t_830_rest.js <page url> [label]
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 900))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
function kids(root) { const out = []; for (const d of fs.readdirSync('/proc')) { if (!/^\d+$/.test(d)) continue; try { const st = fs.readFileSync('/proc/' + d + '/stat', 'utf8'); if (+st.slice(st.lastIndexOf(')') + 2).split(' ')[1] === root) out.push(+d); } catch (e) {} } return out; }
function tree(root) { const all = [root]; for (let i = 0; i < all.length; i++) all.push(...kids(all[i])); return all; }
function cpu(pids) { let t = 0; for (const p of pids) { try { const f = fs.readFileSync('/proc/' + p + '/stat', 'utf8'); const x = f.slice(f.lastIndexOf(')') + 2).split(' '); t += (+x[11]) + (+x[12]); } catch (e) {} } return t / 100; }
function gpuPids() { return tree(process.pid).filter(p => { try { return /--type=gpu-process/.test(fs.readFileSync('/proc/' + p + '/cmdline', 'utf8')); } catch (e) { return false; } }); }
(async () => {
  const [URL_, LABEL] = process.argv.slice(2);
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(180000);
  const cdp = await ctx.newCDPSession(p); await cdp.send('Performance.enable'); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  // 8.30: a part that stumbles says so in the console (warn); it counts as an error here
  p.on('console', m => { if ((m.type() === 'warning' || m.type() === 'error') && /^r\d{3}\b/.test(m.text())) errs.push('console: ' + m.text().slice(0, 160)); });
  await p.goto(URL_, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true && window.IngStill, null, { timeout: 600000, polling: 500 }); await sleep(1500);
  const g = (m, n) => (m.metrics.find(x => x.name === n) || {}).value || 0;
  const res = {}, hot = {}, warm = {};
  async function measure(pg) {
    await p.evaluate(() => IngStill.now()); await sleep(2500);
    const gp = gpuPids(); const c0 = cpu(gp), m0 = await cdp.send('Performance.getMetrics'), t0 = Date.now(); await sleep(6000);
    const dt = (Date.now() - t0) / 1000, m1 = await cdp.send('Performance.getMetrics');
    const r = { rest: await p.evaluate(() => IngStill.on()), page: +((g(m1, 'TaskDuration') - g(m0, 'TaskDuration')) / dt * 100).toFixed(1), styles: Math.round((g(m1, 'RecalcStyleCount') - g(m0, 'RecalcStyleCount')) / dt), drawing: +((cpu(gp) - c0) / dt * 100).toFixed(1) };
    res[pg] = r; if (!(r.page < 4 && r.drawing < 4)) hot[pg] = r; if (r.styles > 8) warm[pg] = r.styles;
    console.log((LABEL || '') + ' ' + pg + ' ' + JSON.stringify(r));
  }
  // 8.30: the welcome (the sign-in orbit), left open with no one there, rests too (it rewrote its words about eight times a second).
  // It is measured once the opening's own work is over: 9 s after the page is ready, the apps Ingenium carries are checked and, on a
  // device that has not yet kept them, unpacked, checked against their fingerprints and kept (r120: once for each new version; every
  // run here starts on a new profile, so it is done each time). That is the opening's work, not the rest's (measured on the welcome:
  // 7.7 to 17 per cent of a core while it runs, about 1 per cent once it is over). r120 says when it is over (window.__ingBuiltin).
  const atDoor = await p.evaluate(() => document.body.classList.contains('sio-on'));
  if (atDoor) { await p.waitForFunction(() => !!window.__ingBuiltin, null, { timeout: 90000, polling: 500 }).catch(() => {}); await sleep(3000); await measure('welcome'); }
  // in, as Enter does (Phaistos keeps Enter out of sight and lets her orb enter; the key is pressed all the same)
  await p.evaluate(() => { const e = document.getElementById('introEnter'); if (e) e.click(); else { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); } try { tourEnd(); } catch (e) {} });
  await sleep(2500);
  ok(!(await p.evaluate(() => document.body.classList.contains('sio-on') || document.body.classList.contains('intro-open'))), 'in: the welcome has given way to the desk');
  const pages = await p.evaluate(() => { const s = new Set(['home']); document.querySelectorAll('.nav-btn[data-page]').forEach(k => { const v = k.getAttribute('data-page'); if (v && document.getElementById('page-' + v)) s.add(v); }); return [...s]; });
  for (const pg of pages) {
    await p.evaluate(pg => { try { go(pg); } catch (e) {} IngStill.touched(); }, pg); await sleep(8000);   // a page's own opening motion ends first
    await measure(pg);
  }
  ok(Object.values(res).every(r => r.rest), 'every page is at rest once rest is called', Object.keys(res).filter(k => !res[k].rest));
  ok(!Object.keys(hot).length, 'at rest every page uses under 4 per cent of a core for itself and for its drawing (' + Object.keys(res).length + ' pages)', hot);
  if (Object.keys(warm).length) console.log('NOTE style passes a second above 8 at rest (cheap with nothing drawn; worth a look): ' + JSON.stringify(warm));
  await p.mouse.move(700, 420); await sleep(400);
  ok(!(await p.evaluate(() => IngStill.on())), 'the pointer wakes it');
  // 8.30: the apps Ingenium carries rest with it, each in its own frame (Tabula's keys glittered on at rest: 63 style passes a second).
  // At rest no animation runs in any frame the page can reach; a movement inside the frame alone wakes the app; and once awake nothing
  // of the rest is left in the frame (no sheet, no marks), its animations running again.
  if (pages.includes('tabula')) {
    await p.evaluate(() => { try { go('tabula'); } catch (e) {} IngStill.touched(); }); await sleep(6000);
    const frameState = () => p.evaluate(() => { const out = { frames: 0, running: 0, paused: 0, sheets: 0, marks: 0 }; const one = (doc, depth) => { if (depth > 3) return; doc.querySelectorAll('iframe,frame').forEach(f => { let c = null; try { c = f.contentDocument; } catch (e) {} if (!c || !c.documentElement) return;
        out.frames++; const an = c.getAnimations ? c.getAnimations() : []; out.running += an.filter(a => a.playState === 'running').length; out.paused += an.filter(a => a.playState === 'paused').length;
        out.sheets += (c.adoptedStyleSheets || []).length + (c.getElementById('ing-rest-f') ? 1 : 0); out.marks += c.querySelectorAll('.ing-done,.ing-done-b,.ing-done-a').length; one(c, depth + 1); }); }; one(document, 0); return out; });
    const awake0 = await frameState();
    await p.evaluate(() => IngStill.now()); await sleep(1500); const still = await frameState();
    ok(still.frames > 0 && still.running === 0, 'at rest no animation runs in the carried apps\' frames (Tabula open)', { awake: awake0, rest: still });
    const box = await p.evaluate(() => { const f = [...document.querySelectorAll('iframe')].find(x => x.offsetParent && x.getBoundingClientRect().width > 200); if (!f) return null; const r = f.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; });
    if (box) { await p.mouse.move(box.x, box.y); await p.mouse.move(box.x + 12, box.y + 9); await sleep(600); }
    const woke = await frameState();
    ok(!!box && !(await p.evaluate(() => IngStill.on())) && woke.sheets === 0 && woke.marks === 0 && woke.running >= awake0.running, 'a movement inside Tabula\'s frame wakes the app, and nothing of the rest is left in the frame', woke);
  }
  ok(errs.length === 0, 'no page errors', errs);
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
