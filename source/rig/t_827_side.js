// Ingenium 8.27 and Phaistos 3.18: the side keys stand on the browser's own page, as Clavis's side buttons stand on its page, and a site's view
// stops 64 px (Clavis's SIDE_W) short of the right edge, so no site covers them. Against a stand-in for the computer app's tab host.
// Her words (2 December 2026): "I don't want the side buttons to outside of the page. I want them to be a part of the web browser's page the
// same way it is on Clavis' web browser."
//   node rig/t_827_side.js <page url> <out folder>
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 600))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
const PNG = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';
function host(float) { return `(() => { const S = { next: 1, info: {}, active: 0, calls: [] }; const PNG = '${PNG}';
  const push = ev => setTimeout(() => { if (window.AppTabs) window.AppTabs.native(ev); }, 25);
  const done = (id, url) => setTimeout(() => { if (!S.info[id]) return; S.info[id].loading = false; S.info[id].title = 'An invented page ' + id; push({ t: 'tab', id, url, title: S.info[id].title, loading: false, back: true, fwd: false }); push({ t: 'icon', id, src: PNG }); }, 160);
  window.pywebview = { api: {
    tabs_hello: () => Promise.resolve({ ok: true, platform: ${float ? "'darwin'" : "'win32'"}, win: 1, active: 0, private: false, tabs: [], features: { icons: true, dark: true, find: true, print: true, zoom: true, clear: true, float: ${float}, private: true } }),
    tabs_open: (url, active, priv) => { const id = S.next++; S.info[id] = { url, loading: true, private: !!priv }; S.calls.push(['open', url, !!active, !!priv]); push({ t: 'tab', id, url, loading: true, private: !!priv }); done(id, url); return Promise.resolve(id); },
    tabs_close: (id, next) => { S.calls.push(['close', id, next]); delete S.info[id]; return Promise.resolve(true); },
    tabs_show: id => { S.calls.push(['show', id]); S.active = id; return Promise.resolve(true); },
    tabs_go: (id, what) => { S.calls.push(['go', id, what]); return Promise.resolve(true); },
    tabs_load: (id, url) => { S.calls.push(['load', id, url]); if (S.info[id]) { S.info[id].url = url; S.info[id].loading = true; } push({ t: 'tab', id, url, loading: true }); done(id, url); return Promise.resolve(true); },
    tabs_layout: r => { S.calls.push(['layout', r]); S.rect = r; return Promise.resolve(true); },
    tabs_lower: on => { S.calls.push(['lower', on]); if (on) push({ t: 'snap', id: S.active, src: PNG }); return Promise.resolve(true); },
    tabs_theme: o => { S.calls.push(['theme', o]); S.theme = o; return Promise.resolve(true); },
    tabs_clear: o => { S.calls.push(['clear', o]); return Promise.resolve({ ok: true }); },
    tabs_find: (id, q, back) => { S.calls.push(['find', id, q, back]); return Promise.resolve({ count: q ? 3 : 0 }); },
    tabs_print: id => { S.calls.push(['print', id]); return Promise.resolve(true); },
    tabs_zoom: (id, how) => Promise.resolve(how === 'zoomin' ? 1.1 : how === 'zoomout' ? 0.9 : 1),
    tabs_solid: o => { S.calls.push(['solid', o]); S.solid = o; return Promise.resolve(true); },
    open_url: u => { S.calls.push(['out', u]); return Promise.resolve(true); },
    write_clipboard: t => { S.clip = t; return Promise.resolve(true); } } };
  window.__mock = S; })()`; }
async function enter(p) {
  await p.waitForFunction(() => window.__ingReady === true && window.IngBrowser, null, { timeout: 600000 }); await sleep(2500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(Enter|Come in)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await sleep(800); }
(async () => {
  const b = await pw.chromium.launch();
  for (const [W, H] of [[1440, 900], [1024, 768]]) {
    const ctx = await b.newContext({ viewport: { width: W, height: H } }); const p = await ctx.newPage(); p.setDefaultTimeout(120000);
    const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
    await p.addInitScript(host(false)); await p.goto(URL_, { timeout: 600000 }); await enter(p);
    /* the terms, agreed as she has agreed them */
    await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
    await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); }); await sleep(900);
    await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }); await sleep(1500); await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
    await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await sleep(600);
    await p.evaluate(() => document.querySelector('.nav-btn[data-page="browser"]').click()); await sleep(2500);
    const home = await p.evaluate(() => { const sec = document.getElementById('page-browser'), r = sec.getBoundingClientRect(), bg = getComputedStyle(document.body).backgroundColor;
      const keys = [...document.querySelectorAll('.rail-btn')].filter(k => { const s = getComputedStyle(k); return s.display !== 'none' && s.visibility !== 'hidden' && k.getBoundingClientRect().width > 0; });
      const onTop = keys.map(k => { const q = k.getBoundingClientRect(), e = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return !!(e && (e === k || k.contains(e))); });
      const hall = sec.querySelector('.nh-hall,.wb-start'), hr = hall ? hall.getBoundingClientRect() : null;
      return { rect: [r.left, r.top, r.width, r.height].map(Math.round).join(), keys: keys.length, onTop, left: Math.min(...keys.map(k => Math.round(k.getBoundingClientRect().left))),
        hall: hr ? [Math.round(hr.left), Math.round(hr.right)] : null, col: getComputedStyle(sec).backgroundColor };
    });
    ok(home.rect === '0,0,' + W + ',' + H, W + ' px: the browser covers the whole window (8.27, as Clavis)', home);
    ok(home.keys >= 4 && home.onTop.every(Boolean), W + ' px: the side keys stand on the browser\'s page, each one in reach', home);
    await p.screenshot({ path: OUT + '/side_home_' + W + '.png' });
    /* a site: its view stops SIDE_W short of the right edge, never under the keys */
    await p.evaluate(() => window.IngBrowser.open('https://example.org/')); await sleep(1500);
    const site = await p.evaluate(() => { const r = __mock.rect, h = document.querySelector('#page-browser .wb-hole').getBoundingClientRect();
      const keys = [...document.querySelectorAll('.rail-btn')].filter(k => k.getBoundingClientRect().width > 0);
      return { rect: r, holeW: Math.round(h.width), left: Math.min(...keys.map(k => Math.round(k.getBoundingClientRect().left))), cls: document.documentElement.classList.contains('wb-sidekeys'), view: window.IngBrowser.view() }; });
    ok(site.view === 'site' && site.rect && site.rect.x + site.rect.w <= site.left && site.rect.w === site.holeW - 2 - 64 && site.cls, W + ' px: a site\'s view stops 64 px short of the right edge, clear of the side keys', site);
    /* a phone: the browser covers the screen; nothing is held back for keys there */
    if (W === 1440) {
      await p.setViewportSize({ width: 390, height: 844 }); await sleep(1200);
      const ph = await p.evaluate(() => ({ r: __mock.rect, cls: document.documentElement.classList.contains('wb-sidekeys'), sw: document.documentElement.scrollWidth }));
      ok(ph.sw <= 390 && !ph.cls, 'on a phone nothing wider than the screen, and no band held back for the keys', ph);
    }
    ok(!errs.length, W + ' px: no page errors', errs);
    await ctx.close();
  }
  /* the app's bridge still starting when a site is asked for (her words: the browsers "do not always open the website"): inside the app
     (its page at the computer's own address with the app's ?b= mark) the browser waits for the bridge, then opens the site in its own tab */
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(120000);
    const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
    await p.addInitScript('window.__bridgeLate = function () { ' + host(false) + '; window.dispatchEvent(new Event("pywebviewready")); };');
    await p.addInitScript(() => { window.__outs = []; const o = window.open; window.open = function (u) { window.__outs.push(String(u)); return null; }; });
    const u = URL_ + (URL_.indexOf('?') < 0 ? '?b=t827' : '&b=t827');
    await p.goto(u, { timeout: 600000 }); await enter(p);
    await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
    await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); }); await sleep(900);
    await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
    await p.evaluate(() => { window.IngBrowser.open('https://example.org/late'); }); await sleep(1500);
    const before = await p.evaluate(() => ({ outs: window.__outs.slice(), mock: !!window.__mock }));
    await p.evaluate(() => window.__bridgeLate()); await sleep(2500);
    const after = await p.evaluate(() => ({ outs: window.__outs.slice(), opens: (window.__mock ? __mock.calls : []).filter(c => c[0] === 'open').map(c => c[1]), view: window.IngBrowser.view(), rec: window.IngBrowser.record() }));
    ok(!before.outs.length && after.opens.indexOf('https://example.org/late') >= 0 && !after.outs.length && after.view === 'site', 'a site asked for while the app\'s bridge starts opens in the browser\'s own tab once the bridge is ready (8.27)', { before, after });
    ok(after.rec.some(l => /example\.org: (opened in|still opening)/.test(l)) && after.rec.filter(l => /example\.org/.test(l)).length === 1, 'About\'s record holds that site once', after.rec);
    ok(!errs.length, 'the late bridge: no page errors', errs);
    await ctx.close();
  }
  /* anywhere else (no ?b= mark) the browser never waits: with no tab host, a site opens in the device's own browser at once */
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(120000);
    await p.addInitScript(() => { window.__outs = []; window.open = function (u) { window.__outs.push(String(u)); return null; }; });
    await p.goto(URL_, { timeout: 600000 }); await enter(p);
    await p.evaluate(() => { window.IngBrowser.open('https://example.org/apart'); }); await sleep(400);
    const o = await p.evaluate(() => ({ outs: window.__outs.slice(), rec: window.IngBrowser.record() }));
    ok(o.outs.some(x => /example\.org\/apart/.test(x)), 'outside the app, a site opens in the device\'s own browser at once (no wait)', o);
    await ctx.close();
  }
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})();
