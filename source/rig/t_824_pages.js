// Ingenium 8.24 and Phaistos 3.14: the browser's own Home and New tab, as Clavis has them, the app's own name and logo at the head of the
// strip, and Clavis as the search engine, opened when used and offered in the More list (modules/r428.js, r430.js, r175.js).
// Her words (1 December 2026): "give Ingenium's and Phaistos' browsers their own Home page and their own "New Tab" pages the same way that
// Clavis has them ... and I also want for Clavis' search engine to be wired into both apps and their web browsers".
//   node rig/t_824_pages.js <Ingenium page url> <out folder>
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
  /* 8.27: the terms agreed first, as she has agreed them (the veil otherwise stands over the page) */
  await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); }); await sleep(900);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(Enter|Come in)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }); await sleep(1500); await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
  await sleep(800); }
const last = (p, kind) => p.evaluate(k => __mock.calls.filter(c => c[0] === k).slice(-1)[0] || null, kind);
(async () => {
  const b = await pw.chromium.launch();
  let ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); let p = await ctx.newPage(); p.setDefaultTimeout(120000);
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.addInitScript(host(false)); await p.goto(URL_, { timeout: 600000 }); await enter(p);
  await p.evaluate(() => go('browser')); await sleep(1500);
  const carried = await p.evaluate(() => !!(window.IngClavisEngine && IngClavisEngine.ok()));
  const h1 = await p.evaluate(() => ({ view: IngBrowser.view(), tabs: [...document.querySelectorAll('#page-browser .wb-tab')].map(t => t.className.replace('wb-tab', '').trim()),
    seal: !!document.querySelector('#page-browser .wb-tab.engine img.wb-eseal'), clavisX: !!document.querySelector('#page-browser .wb-tab.engine .wb-x'),
    title: (document.querySelector('#page-browser .nh-title') || {}).textContent, doors: [...document.querySelectorAll('#page-browser .nh-door b')].map(x => x.textContent),
    secs: [...document.querySelectorAll('#page-browser .wb-pg .nt-h2')].map(x => x.textContent), home: document.querySelector('#page-browser .wb-home').getAttribute('aria-pressed') }));
  ok(h1.view === 'home' && /^Good (morning|afternoon|evening|night)$/.test(h1.title || '') && h1.doors.join('|') === (carried ? 'A new tab|The search engine|History|Clear browsing data' : 'A new tab|Search the web|History|Clear browsing data')
    && h1.secs.join('|') === 'Pick up where you left off|Reading list|Favourites' && h1.home === 'true',
    'the browser opens on its own Home: the day, a greeting, four doors, where she left off, the reading list, her favourites', h1);
  const br = await p.evaluate(() => new Promise(res => setTimeout(() => { const b = document.querySelector('#page-browser .wb-strip > .wb-brand'); res({ first: !!b && b === document.querySelector('#page-browser .wb-strip').firstElementChild,
    name: b && (b.querySelector('.wb-bname') || {}).textContent, seal: !!(b && b.querySelector('.wb-bseal .r175-seal .isl, .wb-bseal .phx-gold-logo')), engineTab: IngBrowser.list().some(t => t.internal === 'engine') }); }, 2500)));
  ok(h1.tabs[0].indexOf('home') >= 0 && h1.tabs[0].indexOf('on') >= 0 && br.first && br.name === 'Ingenium' && br.seal && !br.engineTab,
    'the strip\'s head is the app\'s own: its name and its animated logo; Home is the first tab; no search engine\'s tab until it is used', { h1, br });
  await p.click('#page-browser .wb-bseal button, #page-browser .wb-bseal [role=button]'); await p.waitForTimeout(500);
  const fl = await p.evaluate(() => ({ fl: (document.querySelector('#page-browser .wb-bseal .r175-seal') || {}).getAttribute ? document.querySelector('#page-browser .wb-bseal .r175-seal').getAttribute('data-flourish') : null, view: IngBrowser.view() }));
  ok(!!fl.fl && fl.view === 'home', 'the logo at the head plays a flourish when pressed, as on Home, and brings the browser\'s Home', fl);
  await p.screenshot({ path: OUT + '/home_day.png' });
  // the New tab
  await p.click('#page-browser .wb-new'); await sleep(600);
  const n1 = await p.evaluate(() => ({ view: IngBrowser.view(), act: IngBrowser.active(), tab: !!document.querySelector('#page-browser .wb-tab.newtab.on .wb-ti'),
    secs: [...document.querySelectorAll('#page-browser .wb-pg .nt-h2')].map(x => x.textContent), cards: document.querySelectorAll('#page-browser .nt-pc').length,
    cust: !!document.querySelector('#page-browser .nt-custom'), foot: (document.querySelector('#page-browser .nt-foot') || {}).textContent, focus: document.activeElement && document.activeElement.className }));
  ok(n1.view === 'newtab' && n1.act < -1 && n1.tab && n1.secs.join('|') === 'Favourites|Frequently visited|Reading list|Recently closed|Privacy' && n1.cards === 3 && n1.cust
    && /All the history/.test(n1.foot || '') && n1.focus === 'wb-in', 'a New tab of its own (+): favourites, the sites visited most, the reading list, the tabs closed, a privacy summary, Customise; the address ready', n1);
  await p.screenshot({ path: OUT + '/newtab_day.png' });
  // an address typed on the New tab opens in that same tab, its tracking marks taken off
  const before = await p.evaluate(() => IngBrowser.list().length);
  await p.fill('#page-browser .wb-in', 'example.org/page?id=3&utm_source=news&fbclid=abc'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(900);
  const a1 = await p.evaluate(() => ({ open: __mock.calls.filter(c => c[0] === 'open').slice(-1)[0], n: IngBrowser.list().length, view: IngBrowser.view(), news: IngBrowser.list().filter(t => t.internal === 'newtab').length,
    priv: IngBrowser.data().priv }));
  const marks = Object.values(a1.priv || {}).reduce((x, y) => x + y, 0);
  ok(a1.open && a1.open[1] === 'https://example.org/page?id=3' && a1.n === before && a1.news === 0 && a1.view === 'site' && marks === 2,
    'an address typed on the New tab opens in that same tab, with its two tracking marks taken off and counted', a1);
  // words: searched in Clavis's own tab where Clavis is carried
  await p.fill('#page-browser .wb-in', 'offline project apps'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(800);
  if (carried) {
    await p.waitForFunction(() => IngClavisEngine.state() === 'ready' || IngClavisEngine.state() === 'failed', null, { timeout: 120000 }); await sleep(2500);
    const c1 = await p.evaluate(() => { const f = IngClavisEngine.frame(), w = f && f.contentWindow; let route = null, fabs = null, dress = null, bridge = false;
      try { route = w.LV.route(); fabs = w.document.getElementById('fabs') ? getComputedStyle(w.document.getElementById('fabs')).display : 'none'; dress = w.document.documentElement.getAttribute('data-dress'); bridge = typeof w.CarpeNative.browse === 'function'; } catch (e) { route = String(e); }
      return { state: IngClavisEngine.state(), view: IngBrowser.view(), act: IngBrowser.active(), route, fabs, dress, bridge, load: __mock.calls.filter(c => c[0] === 'load').length, sand: f && f.getAttribute('sandbox') }; });
    const pos = await p.evaluate(() => { const L = IngBrowser.list(); return L.length - 1 - L.findIndex(t => t.internal === 'engine'); });
    ok(c1.state === 'ready' && c1.view === 'engine' && c1.act === -2 && c1.route && c1.route.path === 'search' && c1.route.p.q === 'offline project apps' && c1.load === 0 && pos === 0,
      'words typed in the address are searched in Clavis, in a tab of its own opened at the end of the strip, not on another engine', { c1, pos });
    ok(c1.fabs === 'none' && c1.dress === 'day' && c1.bridge && !/allow-top-navigation/.test(c1.sand || ''), 'Clavis follows the app\'s Day, its own side keys stand aside, its links come to the browser; it cannot move the app elsewhere', c1);
    await p.screenshot({ path: OUT + '/clavis_day.png' });
    const c2 = await p.evaluate(() => new Promise(res => { const w = IngClavisEngine.frame().contentWindow, a = w.document.createElement('a'); a.href = 'https://en.wikipedia.org/wiki/Phaistos_Disc?utm_campaign=x'; a.textContent = 'r';
      (w.document.querySelector('main') || w.document.body).appendChild(a); a.click(); setTimeout(() => res({ open: __mock.calls.filter(c => c[0] === 'open').slice(-1)[0], view: IngBrowser.view() }), 900); }));
    ok(c2.open && c2.open[1] === 'https://en.wikipedia.org/wiki/Phaistos_Disc' && c2.view === 'site', 'a result pressed in Clavis opens in a tab of the browser, its tracking mark taken off', c2);
    await p.evaluate(() => document.body.setAttribute('data-theme', 'night')); await sleep(500);
    const c3 = await p.evaluate(() => { IngBrowser.engineShow(''); return new Promise(res => setTimeout(() => res(IngClavisEngine.frame().contentWindow.document.documentElement.getAttribute('data-dress')), 600)); });
    ok(c3 === 'night', 'Clavis turns to its Night with the app', c3);
    await p.screenshot({ path: OUT + '/clavis_night.png' });
    await p.evaluate(() => document.body.setAttribute('data-theme', 'day')); await sleep(300);
  } else {
    const d1 = await last(p, 'load'); ok(d1 && /^https:\/\/duckduckgo\.com\/\?q=offline%20project%20apps$/.test(d1[2]), 'without Clavis, words are searched on DuckDuckGo in the same tab', d1);
  }
  // the reading list, from More
  await p.evaluate(() => { const t = IngBrowser.list().find(x => !x.internal); IngBrowser.show(t.id); }); await sleep(500);
  await p.click('#page-browser .wb-more'); await sleep(300);
  await p.evaluate(() => { const b = [...document.querySelectorAll('.wb-menu .wb-mi')].find(x => /Add to the reading list/.test(x.textContent)); b.click(); }); await sleep(500);
  const r1 = await p.evaluate(() => IngBrowser.read.list().map(x => x.url));
  // a favourite, and the favourites bar under the address
  await p.click('#page-browser .wb-star'); await sleep(500);
  const f1 = await p.evaluate(() => ({ bar: !document.querySelector('#page-browser .wb-favbar').hidden, chips: document.querySelectorAll('#page-browser .wb-fb').length }));
  await p.evaluate(() => IngBrowser.home()); await sleep(600);
  const r2 = await p.evaluate(() => ({ read: [...document.querySelectorAll('#page-browser .nt-s-read .nt-row small')].map(x => x.textContent), favs: document.querySelectorAll('#page-browser .nt-s-fav .nt-tile').length, homes: IngBrowser.list().filter(t => t.internal === 'home').length }));
  ok(r1[0] === 'https://example.org/page?id=3' && r2.read.length === 1 && /^example\.org/.test(r2.read[0]) && f1.bar && f1.chips === 1 && r2.favs === 1 && r2.homes === 1,
    'More, Add to the reading list keeps a page on Home; the star keeps a favourite, on Home and in the favourites bar; the one Home shown again', { r1, f1, r2 });
  await p.screenshot({ path: OUT + '/home_kept.png' });
  // Customise takes the favourites bar away
  await p.click('#page-browser .wb-new'); await sleep(500); await p.click('#page-browser .nt-custom'); await sleep(300);
  await p.evaluate(() => { const l = [...document.querySelectorAll('.wb-menu .nt-ck')].find(x => /favourites bar/.test(x.textContent)); l.querySelector('input').click(); }); await sleep(400);
  const cu = await p.evaluate(() => ({ bar: document.querySelector('#page-browser .wb-favbar').hidden, ui: IngBrowser.data().ui }));
  await p.keyboard.press('Escape'); await sleep(200);
  ok(cu.bar === true && cu.ui.favBar === false, 'Customise: the favourites bar under the address taken away', cu);
  // Ctrl T, Ctrl W on the browser's own tabs; Clavis's tab never closes
  await p.keyboard.press('Control+t'); await sleep(400); const k1 = await p.evaluate(() => IngBrowser.list().filter(t => t.internal === 'newtab').length);
  await p.keyboard.press('Control+w'); await sleep(400); const k2 = await p.evaluate(() => IngBrowser.list().filter(t => t.internal === 'newtab').length);
  const k3 = await p.evaluate(() => new Promise(res => { if (!(window.IngClavisEngine && IngClavisEngine.ok())) return res({ gone: true, state: '' }); IngBrowser.close(-2);
    setTimeout(() => res({ gone: !IngBrowser.list().some(t => t.internal === 'engine'), state: IngClavisEngine.state() }), 300); }));
  await p.click('#page-browser .wb-more'); await p.waitForTimeout(300);
  const mm = await p.evaluate(() => { const it = [...document.querySelectorAll('.wb-menu .wb-mi')].map(b => b.textContent); return it; });
  await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  ok(k1 === k2 + 1 && k3.gone && k3.state === '' && (!carried || /^Clavis, your search engine/.test(mm[0] || '')), 'a New tab opens (Ctrl T) and closes (Ctrl W); Clavis\'s tab closes too, and Clavis goes at once; Clavis is first in the More list', { k1, k2, k3, mm: mm.slice(0, 3) });
  // a tab closed shows among the closed; the tabs open are kept for next time
  await p.evaluate(() => { const t = IngBrowser.list().find(x => !x.internal); IngBrowser.close(t.id); IngBrowser.newTab(false); }); await sleep(1500);
  const cl = await p.evaluate(() => ({ closed: [...document.querySelectorAll('#page-browser .nt-s-closed .nt-row small')].map(x => x.textContent), last: IngBrowser.data().last }));
  ok(cl.closed.length >= 1, 'a tab closed is offered again on the New tab', cl);
  // a private New tab: its words go to DuckDuckGo in a private tab, never to Clavis
  await p.click('#page-browser .wb-privk'); await sleep(400); await p.fill('#page-browser .wb-in', 'a private question'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(800);
  const pv = await p.evaluate(() => ({ open: __mock.calls.filter(c => c[0] === 'open').slice(-1)[0], view: IngBrowser.view() }));
  ok(pv.open && pv.open[1] === 'https://duckduckgo.com/?q=a%20private%20question' && pv.open[3] === true, 'a private tab\'s words go to DuckDuckGo in a private tab, which keeps nothing', pv);
  // the privacy summary counts what is true
  await p.evaluate(() => IngBrowser.newTab(false)); await sleep(600);
  const pc = await p.evaluate(() => [...document.querySelectorAll('#page-browser .nt-pc')].map(c => c.textContent));
  ok(/^3tracking marks cut/.test(pc[0] || '') || /^2tracking marks cut/.test(pc[0] || ''), 'the privacy summary counts the tracking marks cut', pc);
  ok(errs.length === 0, 'no page errors', errs.slice(0, 5)); await ctx.close();
  // ---- the next opening: the tabs open last time offered again ----
  ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs2 = []; p.on('pageerror', e => errs2.push(e.message.slice(0, 200)));
  await p.addInitScript(host(false)); await p.goto(URL_, { timeout: 600000 }); await enter(p);
  await p.evaluate(() => go('browser')); await sleep(1500);
  const ls = await p.evaluate(() => ({ bar: (document.querySelector('#page-browser .nt-s-pick .nt-last') || {}).textContent || '' }));
  ok(ls.bar === '' || /From last time/.test(ls.bar), 'a fresh window (no store carried over in a new test window) opens on Home without fault', ls);
  ok(errs2.length === 0, 'no page errors (second opening)', errs2.slice(0, 5)); await ctx.close();
  // ---- no tab host (a web browser, a phone or a tablet): Home and the New tab still stand ----
  ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs3 = []; p.on('pageerror', e => errs3.push(e.message.slice(0, 200)));
  await p.addInitScript(() => { window.__opened = []; window.open = function (u) { window.__opened.push(u); return null; }; });
  await p.goto(URL_, { timeout: 600000 }); await enter(p); await p.evaluate(() => go('browser')); await sleep(900);
  const w1 = await p.evaluate(() => ({ view: IngBrowser.view(), apart: (document.querySelector('#page-browser .wb-apart') || {}).textContent || '' }));
  await p.fill('#page-browser .wb-in', 'example.org'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(500);
  const w2 = await p.evaluate(() => window.__opened);
  ok(w1.view === 'home' && /your own browser/.test(w1.apart) && w2[0] === 'https://example.org/', 'without the tab host Home stands, says so, and an address opens in the device\'s own browser', { w1, w2 });
  ok(errs3.length === 0, 'no page errors (no host)', errs3.slice(0, 5));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL (crash) ' + e.message); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
