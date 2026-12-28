// Clavis's side keys inside Ingenium's and Phaistos's browser (24 December 2026), her words: "I just want them temporarily hidden when
// Clavis is opened inside of one of my other apps ... since they already have their own side emoji buttons ... I want them fully present
// inside of the Clavis app and all of its pages and browsers as long as there is no conflict. The hosting app's main side emoji buttons
// should always take precedence." In the browser the app's own side keys (.rail-btn) stand beside Clavis's frame (8.27), so modules/r430.js
// sets Clavis's aside in that frame: its column (#fabs) and its float key (#fab-float, added once one of its apps is open on its desk).
//   node rig/t_clavis_side_keys.js <a built page carrying Clavis 208 or later, over http> <out folder>
// The tab host is a stand-in (as rig/t_clavis208_private.js).
const { chromium } = require('playwright'); const fs = require('fs');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? '  ok   ' : '  FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 500))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
const PNG = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';
function host(platform, priv) { return `(() => { const S = { next: 1, info: {}, active: 0, calls: [] }; const PNG = '${PNG}';
  const push = ev => setTimeout(() => { if (window.AppTabs) window.AppTabs.native(ev); }, 25);
  const done = (id, url) => setTimeout(() => { if (!S.info[id]) return; S.info[id].loading = false; S.info[id].title = 'An invented page ' + id; push({ t: 'tab', id, url, title: S.info[id].title, loading: false, back: true, fwd: false }); push({ t: 'icon', id, src: PNG }); }, 160);
  window.pywebview = { api: {
    tabs_hello: () => Promise.resolve({ ok: true, platform: '${platform}', win: 1, active: 0, private: false, tabs: [], features: { icons: true, dark: true, find: true, print: true, zoom: true, clear: true, float: ${platform === 'darwin'}, private: ${priv} } }),
    tabs_open: (url, active, p) => { const id = S.next++; S.info[id] = { url, loading: true, private: !!p }; S.calls.push(['open', url, !!active, !!p]); push({ t: 'tab', id, url, loading: true, private: !!p }); done(id, url); return Promise.resolve(id); },
    tabs_close: (id, next) => { S.calls.push(['close', id, next]); delete S.info[id]; return Promise.resolve(true); },
    tabs_show: id => { S.calls.push(['show', id]); S.active = id; return Promise.resolve(true); },
    tabs_go: (id, what) => { S.calls.push(['go', id, what]); return Promise.resolve(true); },
    tabs_load: (id, url) => { S.calls.push(['load', id, url]); if (S.info[id]) { S.info[id].url = url; S.info[id].loading = true; } push({ t: 'tab', id, url, loading: true }); done(id, url); return Promise.resolve(true); },
    tabs_layout: r => { S.calls.push(['layout', r]); return Promise.resolve(true); },
    tabs_lower: on => { S.calls.push(['lower', on]); if (on) push({ t: 'snap', id: S.active, src: PNG }); return Promise.resolve(true); },
    tabs_theme: o => { S.calls.push(['theme', o]); return Promise.resolve(true); },
    tabs_clear: o => { S.calls.push(['clear', o]); return Promise.resolve({ ok: true }); },
    tabs_find: (id, q, back) => Promise.resolve({ count: q ? 3 : 0 }),
    tabs_print: id => Promise.resolve(true),
    tabs_zoom: (id, how) => Promise.resolve(1),
    tabs_solid: o => { S.calls.push(['solid', o]); return Promise.resolve(true); },
    open_url: u => { S.calls.push(['out', u]); return Promise.resolve(true); },
    write_clipboard: t => Promise.resolve(true) } };
  window.__mock = S; })()`; }
async function enter(p) {
  await p.waitForFunction(() => window.__ingReady === true && window.IngBrowser, null, { timeout: 600000 }); await sleep(2500);
  await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); }); await sleep(900);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(Enter|Come in)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }); await sleep(1500); await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
  await sleep(800); }

(async () => {
  const b = await chromium.launch();
  try {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(180000);
    const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
    await p.addInitScript(host('darwin', true)); await p.goto(URL_, { timeout: 600000 }); await enter(p);
    console.log('1. the browser, and Clavis in its tab');
    await p.evaluate(() => go('browser')); await sleep(1500);
    await p.evaluate(() => IngBrowser.engineShow(''));
    await p.waitForFunction(() => IngClavisEngine.state() === 'ready' || IngClavisEngine.state() === 'failed', null, { timeout: 180000 }); await sleep(3000);
    const st = await p.evaluate(() => IngClavisEngine.state());
    ok(st === 'ready', 'Clavis opens in its tab', st);
    if (st === 'ready') {
      await p.waitForFunction(() => { try { return IngClavisEngine.frame().contentWindow.document.querySelectorAll('#fabs .fab').length >= 5; } catch (e) { return false; } }, null, { timeout: 120000 }).catch(() => {});
      const s1 = await p.evaluate(() => { const shownIn = (d, sel) => [...d.querySelectorAll(sel)].filter(k => { if (!k.getClientRects().length) return false; const r = k.getBoundingClientRect(), s = d.defaultView.getComputedStyle(k); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden'; }).length; const w = IngClavisEngine.frame().contentWindow, d = w.document;
        return { app: shownIn(document, '.rail-btn'), drawn: d.querySelectorAll('#fabs .fab').length, clavis: shownIn(d, '#fabs .fab'), rule: !!d.getElementById('ing-host-side') }; });
      ok(s1.app >= 2, "the app's own side keys stand beside Clavis's frame", s1);
      ok(s1.drawn >= 5 && s1.clavis === 0, 'Clavis draws its column of side keys, and shows none of them', s1);
      console.log("2. one of Clavis's apps open on its desk: its float key");
      const opened = await p.evaluate(() => IngClavisEngine.frame().contentWindow.LV.desk.open('tabula').then(x => x, () => false)); await sleep(1500);
      const s2 = await p.evaluate(() => { const shownIn = (d, sel) => [...d.querySelectorAll(sel)].filter(k => { if (!k.getClientRects().length) return false; const r = k.getBoundingClientRect(), s = d.defaultView.getComputedStyle(k); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden'; }).length; const w = IngClavisEngine.frame().contentWindow, d = w.document, f = d.getElementById('fab-float');
        const r = f ? f.getBoundingClientRect() : null, inView = !!r && r.width > 0 && r.bottom > 0 && r.top < w.innerHeight && r.right > 0 && r.left < w.innerWidth;
        return { made: !!f, hiddenAttr: f ? f.hidden : null, shown: shownIn(d, '#fab-float'), inView, rect: r ? [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] : null, frameH: w.innerHeight,
          bottom: f ? f.style.bottom : '', column: shownIn(d, '#fabs .fab'), app: shownIn(document, '.rail-btn'), state: w.LV.desk.state() }; });
      ok(opened === true && s2.made && s2.hiddenAttr === false, 'Clavis opens Tabula on its desk and makes its float key, meant to be seen', s2);
      console.log('     float key: displayed ' + s2.shown + ', within the frame ' + s2.inView + ', at ' + JSON.stringify(s2.rect) + ' in a frame ' + s2.frameH + ' px high (bottom ' + s2.bottom + ')');
      ok(s2.shown === 0 && s2.column === 0, 'and neither its float key nor its column is displayed: only the app\'s own side keys stand at the side', s2);
      ok(s2.app >= 2, "the app's own side keys are still there", s2.app);
      await p.screenshot({ path: OUT + '/clavis_side_keys.png' });
      await p.evaluate(() => { try { IngClavisEngine.frame().contentWindow.LV.desk.show(false); } catch (e) {} });
    }
    ok(!errs.length, 'no error in the page', errs);
    await ctx.close();
  } finally { await b.close(); }
  console.log('\n' + pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
