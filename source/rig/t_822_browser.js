// Ingenium 8.22 and Phaistos 3.12: the browser (modules/r428.js), against a stand-in for the computer app's tab host (ing_tabs.py's calls
// and events). Her words (30 November 2026): "I want them now!", "Clavis parity", a private window, no trackers, encryption.
//   node rig/t_822_browser.js <Ingenium page url> <out folder>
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
  // ---- Windows: the site above the page ----
  let ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); let p = await ctx.newPage(); p.setDefaultTimeout(120000);
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.addInitScript(host(false)); await p.goto(URL_, { timeout: 600000 }); await enter(p);
  const n0 = await p.evaluate(() => { const L = [...document.querySelectorAll('.nav-btn')].map(b => b.getAttribute('data-page')); return { at: L.indexOf('browser'), before: L[L.indexOf('browser') - 1], page: (document.querySelector('section.active') || {}).id, hello: __mock.calls.length }; });
  ok(n0.at > 0 && n0.before === 'code' && n0.page !== 'page-browser' && n0.hello === 0, 'Browser in the side bar after Code; Ingenium opens on Home and the tab host is not asked until the browser opens', n0);
  await p.evaluate(() => go('browser')); await sleep(1500);
  const s1 = await p.evaluate(() => ({ h2: (document.querySelector('#page-browser .nh-title') || {}).textContent, doors: document.querySelectorAll('#page-browser .nh-door,#page-browser .nh-way').length, native: IngBrowser.native(), theme: __mock.theme, home: document.querySelector('#page-browser .wb-row .wb-home[aria-pressed="true"]') ? 1 : 0 }));
  ok(/^Good /.test(s1.h2 || '') && s1.doors === 4 && s1.native && s1.theme && s1.theme.night === false && s1.home === 1, 'the browser opens on its own Home (8.24), the host answering and told the day', s1);
  await p.screenshot({ path: OUT + '/start_day.png' });
  await p.fill('#page-browser .wb-in', 'example.org'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(700);
  const s2 = await p.evaluate(() => { const r = document.querySelector('#page-browser .wb-hole').getBoundingClientRect(); return { open: __mock.calls.find(c => c[0] === 'open'), view: IngBrowser.view(), tabs: [...document.querySelectorAll('#page-browser .wb-tab:not(.own) .wb-tt')].map(t => t.textContent), rect: __mock.rect, hole: { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) }, addr: document.querySelector('#page-browser .wb-in').value, hist: IngBrowser.data().hist.map(e => e.url), fav: !!document.querySelector('#page-browser .wb-tab img.wb-fav'), lock: !!document.querySelector('#page-browser .wb-lock svg rect') }; });
  ok(s2.open && s2.open[1] === 'https://example.org/' && s2.view === 'site' && s2.tabs[0] === 'An invented page 1' && s2.rect && Math.abs(s2.rect.x - s2.hole.x - 1) <= 1 && Math.abs(s2.rect.w - s2.hole.w + 2 + 64) <= 1 && s2.addr === 'https://example.org/' && s2.hist[0] === 'https://example.org/' && s2.fav && s2.lock,
    'an address opens in a tab of its own, laid exactly over the view less the side keys\' band (8.27); its title, its logo and its lock shown; kept in the history', s2);
  await p.fill('#page-browser .wb-in', 'offline project apps'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(500);
  const s3 = await p.evaluate(() => ({ load: __mock.calls.filter(c => c[0] === 'load').slice(-1)[0] || null, view: IngBrowser.view(), engine: IngBrowser.engineOk() }));
  ok(s3.engine ? (s3.view === 'engine' && !s3.load) : (s3.load && s3.load[2] === 'https://duckduckgo.com/?q=offline%20project%20apps'), 'words are searched: in the search engine\'s own tab where Clavis is carried (8.24), else in the same tab', s3);
  await p.evaluate(() => { const t = IngBrowser.list().find(x => !x.internal); IngBrowser.show(t.id); }); await sleep(400);
  await p.click('#page-browser .wb-more'); await sleep(500);
  const s4 = await p.evaluate(() => ({ lower: __mock.calls.filter(c => c[0] === 'lower').map(c => c[1]), snap: !!document.querySelector('#page-browser .wb-hole.lowered .wb-snap[src]') }));
  await p.keyboard.press('Escape'); await sleep(700);
  const s4b = await p.evaluate(() => __mock.calls.filter(c => c[0] === 'lower').map(c => c[1]));
  ok(s4.lower[0] === true && s4.snap && s4b[s4b.length - 1] === false, 'on Windows the site rests under a still picture while a menu covers it, and comes back', { s4, s4b });
  await p.click('#page-browser .wb-privk'); await sleep(300); await p.fill('#page-browser .wb-in', 'private.example.net'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(700);
  const s5 = await p.evaluate(() => ({ open: __mock.calls.filter(c => c[0] === 'open').slice(-1)[0], priv: document.querySelectorAll('#page-browser .wb-tab.priv').length, hist: IngBrowser.data().hist.some(e => /private\.example/.test(e.url)) }));
  ok(s5.open && s5.open[3] === true && s5.priv === 1 && !s5.hist, 'a private tab: opened private, marked, and nothing of it in the history', s5);
  await p.screenshot({ path: OUT + '/tabs_day.png' });
  await p.keyboard.press('Control+f'); await sleep(300); await p.keyboard.type('page'); await sleep(600);
  const s6 = await p.evaluate(() => (document.querySelector('#page-browser .wb-fn') || {}).textContent);
  ok(s6 === '3 on the page', 'Find on the page (Ctrl F): the matches counted', s6); await p.keyboard.press('Escape'); await sleep(300);
  await p.keyboard.press('Control+='); await sleep(400);
  const s7 = await p.evaluate(() => { const z = document.querySelector('#page-browser .wb-zoom'); return { shown: !z.hidden, t: z.textContent }; });
  ok(s7.shown && s7.t === '110 %', 'zoom in (Ctrl +), the zoom shown in the address', s7);
  await p.evaluate(() => go('home')); await sleep(600); const s8 = await last(p, 'show');
  await p.evaluate(() => go('browser')); await sleep(900); const s8b = await last(p, 'show');
  ok(s8 && s8[1] === 0 && s8b && s8b[1] > 0, 'leaving the browser sets the sites aside; coming back shows the tab again', { s8, s8b });
  await p.click('#page-browser .wb-tab:not(.priv):not(.own) .wb-tm'); await sleep(400);
  const before = await p.evaluate(() => IngBrowser.list().length); await p.keyboard.press('Control+w'); await sleep(400);
  const after = await p.evaluate(() => IngBrowser.list().length); await p.keyboard.press('Control+Shift+T'); await sleep(600);
  const again = await p.evaluate(() => IngBrowser.list().length);
  ok(after === before - 1 && again === before, 'a tab closed (Ctrl W), and opened again (Ctrl Shift T); a private one is never kept to reopen', { before, after, again });
  // every link to another site, from anywhere in the page, opens here (safe_html.js asks window.__ingOpenOut first)
  await p.evaluate(() => go('home')); await sleep(500);
  const ln = await p.evaluate(() => { const n0 = IngBrowser.list().length; const took = window.__ingOpenOut('https://huggingface.co/models'); return new Promise(res => setTimeout(() => res({ took, page: (document.querySelector('section.active') || {}).id, n: IngBrowser.list().length - n0, open: __mock.calls.filter(c => c[0] === 'open').slice(-1)[0], out: __mock.calls.filter(c => c[0] === 'out').length }), 900)); });
  ok(ln.took === true && ln.page === 'page-browser' && ln.n === 1 && ln.open[1] === 'https://huggingface.co/models' && ln.out === 0, 'a link pressed anywhere in Ingenium opens in its own browser, never in Safari', ln);
  const real = await p.evaluate(() => { const a = document.createElement('a'); a.href = 'https://ollama.com/library'; a.target = '_blank'; a.textContent = 'x'; document.querySelector('#page-home') ? document.querySelector('#page-home').appendChild(a) : document.body.appendChild(a); go('home'); return new Promise(res => setTimeout(() => { a.click(); setTimeout(() => res({ open: __mock.calls.filter(c => c[0] === 'open').slice(-1)[0], page: (document.querySelector('section.active') || {}).id }), 900); }, 300)); });
  ok(real.open && real.open[1] === 'https://ollama.com/library' && real.page === 'page-browser', 'a real link pressed on a page goes the same way', real);
  await p.evaluate(() => document.body.setAttribute('data-theme', 'night')); await sleep(400);
  ok(await p.evaluate(() => __mock.theme && __mock.theme.night === true), 'Night is told to the sites too');
  await p.evaluate(() => IngBrowser.home()); await sleep(500); await p.screenshot({ path: OUT + '/start_night.png' });
  await p.evaluate(() => document.body.setAttribute('data-theme', 'day')); await sleep(300);
  await p.evaluate(() => IngBrowser.history()); await sleep(500);
  const s9 = await p.evaluate(() => ({ rows: document.querySelectorAll('#page-browser .wb-hr').length, h: (document.querySelector('#page-browser .wb-histv h2') || {}).textContent }));
  await p.evaluate(() => IngBrowser.clearSheet()); await sleep(400); await p.selectOption('.wb-sheet select', 'all'); await p.click('.wb-sheet .wb-sk .wb-k:last-child'); await sleep(900);
  const s9b = await p.evaluate(() => ({ hist: IngBrowser.data().hist.length, clear: __mock.calls.filter(c => c[0] === 'clear').slice(-1)[0] }));
  ok(s9.rows >= 2 && s9.h === 'History' && s9b.hist === 0 && s9b.clear && s9b.clear[1].cookies && s9b.clear[1].cache, 'History shows the pages; Clear browsing data empties it and clears cookies and the cache', { s9, s9b });
  const stored = await p.evaluate(() => new Promise(res => { const r = indexedDB.open('ingenium_browser'); r.onsuccess = () => { const q = r.result.transaction('b').objectStore('b').get('data'); q.onsuccess = () => res(typeof q.result === 'string' ? q.result.slice(0, 40) : JSON.stringify(q.result).slice(0, 40)); q.onerror = () => res(null); }; r.onerror = () => res(null); }));
  ok(stored !== null, 'the history kept in its own store on this device', stored);
  ok(errs.length === 0, 'no page errors (Windows)', errs.slice(0, 5)); await ctx.close();
  // ---- the Mac: the page clear over the site ----
  ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs2 = []; p.on('pageerror', e => errs2.push(e.message.slice(0, 200)));
  await p.addInitScript(host(true)); await p.goto(URL_, { timeout: 600000 }); await enter(p);
  await p.evaluate(() => go('browser')); await sleep(1200); await p.fill('#page-browser .wb-in', 'example.org'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(900);
  const m1 = await p.evaluate(() => { const g = document.getElementById('wbGround'); return { clear: document.documentElement.classList.contains('wb-clear'), body: getComputedStyle(document.body).backgroundColor, ground: g ? getComputedStyle(g).backgroundImage.slice(0, 30) : '', clip: g ? g.style.clipPath.slice(0, 40) : '', hole: getComputedStyle(document.querySelector('#page-browser .wb-hole')).backgroundImage }; });
  ok(m1.clear && m1.body === 'rgba(0, 0, 0, 0)' && /gradient/.test(m1.ground) && /evenodd/.test(m1.clip) && m1.hole === 'none', 'on the Mac the page is clear where the site shows, its ground painted everywhere else', m1);
  await p.click('#page-browser .wb-more'); await sleep(500);
  const m2 = await p.evaluate(() => __mock.solid); await p.keyboard.press('Escape'); await sleep(500); const m3 = await p.evaluate(() => __mock.solid);
  ok(m2 && m3 && m2.rects.length === m3.rects.length + 1 && m3.rects.every(r => r[0] >= 1370), 'a menu over the site is told to the app (it stands over the live page), and taken back; the side keys on the page told too (8.27, as Clavis)', { m2, m3 });
  await p.evaluate(() => go('home')); await sleep(500);
  ok(await p.evaluate(() => !document.documentElement.classList.contains('wb-clear')), 'away from the browser, the page is whole again');
  ok(errs2.length === 0, 'no page errors (Mac)', errs2.slice(0, 5)); await ctx.close();
  // ---- a web browser, a phone or a tablet: no tab host ----
  ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs3 = []; p.on('pageerror', e => errs3.push(e.message.slice(0, 200)));
  await p.addInitScript(() => { window.__opened = []; window.open = function (u) { window.__opened.push(u); return null; }; });
  await p.goto(URL_, { timeout: 600000 }); await enter(p); await p.evaluate(() => go('browser')); await sleep(900);
  await p.fill('#page-browser .wb-in', 'example.org'); await p.press('#page-browser .wb-in', 'Enter'); await sleep(400);
  const f1 = await p.evaluate(() => ({ note: (document.querySelector('#page-browser .wb-apart') || {}).textContent, opened: window.__opened, priv: document.querySelector('#page-browser .wb-privk').disabled }));
  ok(/Here, a page opens in your own browser/.test(f1.note || '') && f1.opened[0] === 'https://example.org/' && f1.priv, 'without the tab host, an address opens in the device\'s own browser, and Home says so', f1);
  ok(errs3.length === 0, 'no page errors (no host)', errs3.slice(0, 5));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL (crash) ' + e.message); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
