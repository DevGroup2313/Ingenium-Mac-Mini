// Clavis 208 inside Ingenium's and Phaistos's browser: Travel's private links (23 December 2026). Clavis 208 opens Travel's fare sites,
// airlines and trains in private tabs where its host lends it a way to (its bridge's browsePrivate and canPrivate, Clavis src/core.js);
// modules/r430.js lends them, and r428.js's openFrom opens a private tab. Before this, Clavis inside the browser greyed its switch and
// said "This tablet cannot open one", and its fare sites opened in ordinary tabs.
//   node rig/t_clavis208_private.js <a built page carrying Clavis 208 or later> <out folder>
// The tab host is a stand-in (as rig/t_824_pages.js): it records each tab it is asked to open, private or not.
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
/* the browser, Clavis's tab, and Travel inside it, from London to Port-au-Prince */
async function travel(b, url, platform, priv, name) {
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(180000);
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.addInitScript(host(platform, priv)); await p.goto(url, { timeout: 600000 }); await enter(p);
  await p.evaluate(() => go('browser')); await sleep(1500);
  await p.evaluate(() => IngBrowser.engineShow(''));
  await p.waitForFunction(() => IngClavisEngine.state() === 'ready' || IngClavisEngine.state() === 'failed', null, { timeout: 180000 }); await sleep(3000);
  const st = await p.evaluate(() => IngClavisEngine.state());
  if (st !== 'ready') { ok(false, name + ': Clavis opened in its tab', st); return { p, ctx, errs, ready: false }; }
  await p.evaluate(() => { const w = IngClavisEngine.frame().contentWindow; w.LV.go('travel', { from: 'LHR', to: 'PAP', dep: '2027-02-06', ret: '2027-02-20' }); });
  await p.waitForFunction(() => { try { return !!IngClavisEngine.frame().contentWindow.document.querySelector('#tv-guard'); } catch (e) { return false; } }, null, { timeout: 60000 }); await sleep(600);
  return { p, ctx, errs, ready: true };
}
const look = p => p.evaluate(() => { const w = IngClavisEngine.frame().contentWindow, d = w.document, c = d.getElementById('tv-private'), cell = d.querySelector('.tv-gp');
  return { build: w.LV && w.LV.BUILD || (d.querySelector('meta[name="clavis-build"]') || {}).content || '', on: !!(c && c.checked), off: !!(c && c.disabled),
    line: cell ? (cell.querySelector('.tv-gw') || {}).textContent || '' : '', bridge: Object.keys(w.CarpeNative || {}).sort().join(','),
    marked: [...d.querySelectorAll('#tv-p-fares a.tv-link')].map(a => a.getAttribute('data-private')).join('') }; });
async function press(p) {
  await p.evaluate(() => { __mock.calls.length = 0; IngClavisEngine.frame().contentWindow.document.querySelector('#tv-p-fares a.tv-link').click(); }); await sleep(1200);
  return p.evaluate(() => ({ open: __mock.calls.filter(c => c[0] === 'open'), out: __mock.calls.filter(c => c[0] === 'out'), view: IngBrowser.view(), tab: (IngBrowser.list().find(t => t.id === IngBrowser.active()) || {}) }));
}
(async () => {
  const b = await chromium.launch();
  try {
    let R;
    console.log('1. on the Mac, its tab host with private tabs');
    R = await travel(b, URL_, 'darwin', true, 'Mac');
    if (R.ready) {
      let s = await look(R.p);
      ok(/browsePrivate/.test(s.bridge) && /canPrivate/.test(s.bridge), 'the browser lends Clavis browsePrivate and canPrivate', s.bridge);
      ok(s.on && !s.off && /Nothing is kept, so no site can recognise a search you repeat/.test(s.line) && /^1+$/.test(s.marked), 'Travel\'s switch is on and free, and says what a private tab does; its fare links are marked', s);
      let c = await press(R.p);
      ok(c.open.length === 1 && /^https:\/\/www\.google\.com\/travel\/flights/.test(c.open[0][1]) && c.open[0][3] === true && !c.out.length, 'a fare site opens in a private tab of the browser, nowhere else', c);
      ok(c.view === 'site' && c.tab.private === true, 'and that tab is shown, marked private', { view: c.view, tab: c.tab });
      await R.p.screenshot({ path: OUT + '/clavis208_private_tab.png' });
      // turned off: ordinary tabs
      await R.p.evaluate(() => { IngBrowser.engineShow(''); }); await sleep(800);
      await R.p.evaluate(() => { const d = IngClavisEngine.frame().contentWindow.document; d.getElementById('tv-private').click(); }); await sleep(400);
      s = await look(R.p);
      ok(!s.on && !s.off && /Off: sites open in ordinary tabs/.test(s.line) && /^0+$/.test(s.marked), 'turned off, it says so and its links lose their mark', s);
      c = await press(R.p);
      ok(c.open.length === 1 && c.open[0][3] === false, 'and a fare site opens in an ordinary tab', c.open);
      // an ordinary link of Clavis's (a search result) stays an ordinary tab, its mark taken off
      await R.p.evaluate(() => { IngBrowser.engineShow(''); }); await sleep(800);
      const r = await R.p.evaluate(() => new Promise(res => { __mock.calls.length = 0; const w = IngClavisEngine.frame().contentWindow, a = w.document.createElement('a'); a.href = 'https://en.wikipedia.org/wiki/Phaistos_Disc?utm_campaign=x'; a.textContent = 'r';
        (w.document.querySelector('main') || w.document.body).appendChild(a); a.click(); setTimeout(() => res(__mock.calls.filter(x => x[0] === 'open')), 900); }));
      ok(r.length === 1 && r[0][1] === 'https://en.wikipedia.org/wiki/Phaistos_Disc' && r[0][3] === false, 'a result Clavis opens elsewhere still comes to an ordinary tab, its tracking mark taken off', r);
      ok(!R.errs.length, 'no error in the page', R.errs);
    }
    await R.ctx.close();

    console.log('2. on Windows, its tab host without private tabs');
    R = await travel(b, URL_, 'win32', false, 'no private tabs');
    if (R.ready) {
      const s = await look(R.p);
      ok(s.off && !s.on, 'where the tab host has no private tabs, the switch is greyed', s);
      const c = await press(R.p);
      ok(c.open.length === 1 && c.open[0][3] === false, 'and a fare site opens in an ordinary tab, never one called private', c.open);
    }
    await R.ctx.close();
  } finally { await b.close(); }
  console.log('\n' + pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
