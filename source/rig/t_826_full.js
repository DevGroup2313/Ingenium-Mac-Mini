// Ingenium 8.26 and Phaistos 3.17: the browser fills the window (modules/r428.js, html.wb-full). Her words (2 December 2026): "I want the web
// browser for Ingenium and Phaistos to fill the whole screen and I don't want the app and its side navigation bar in view. I want a path back
// through the app but I want full parity with Clavis' web browser". Checks: the browser covers the window; the strip and the address at the
// very top; the page filling the rest; the top bar, the side navigation, the side keys and the foot out of view and out of reach; the head
// of the strip as the way back, named with the page she came from (Code, the Chat page in its code mode, by its key); the menu's Quick
// notes, Day or night and way back; Schedae over the browser; on a phone, nothing wider than the screen; the date in Latin; the logo clear
// of the name.
//   node rig/t_826_full.js <Ingenium page url> <out folder>
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 700))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await pw.chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } }); p.setDefaultTimeout(120000);
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000 }); await sleep(2500);
  await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); }); await sleep(900);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(Enter|Come in)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }); await sleep(1500); await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
  await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await sleep(800);
  await p.evaluate(() => { const nb = document.querySelector('.nav-btn[data-page="browser"]'); nb.click(); }); await sleep(2500);
  const f = await p.evaluate(() => {
    const H = document.documentElement, sec = document.getElementById('page-browser'), r = sec.getBoundingClientRect(), hole = sec.querySelector('.wb-hole').getBoundingClientRect(), top = sec.querySelector('.wb-top').getBoundingClientRect();
    const vis = s => { const e = document.querySelector(s); return e ? getComputedStyle(e).visibility : 'none'; };
    const at = (x, y) => { const e = document.elementFromPoint(x, y); return e ? !!e.closest('#page-browser') : false; };
    const nm = sec.querySelector('.wb-brand .wb-bname');
    return { full: H.classList.contains('wb-full'), rect: [r.left, r.top, r.width, r.height].map(Math.round), top: [top.left, top.top, top.width, top.height].map(Math.round),
      hole: [hole.left, hole.top, hole.width, hole.height].map(Math.round), topbar: vis('.topbar'), dock: vis('.shell > .dock'), rail: vis('#fabNote'), chev: vis('#railChevron'), foot: vis('#ingColophon'),
      atDock: at(100, 300), atBar: at(700, 20), atRail: at(1400, 700), keysOnTop: [...document.querySelectorAll('.rail-btn')].filter(k => k.getBoundingClientRect().width > 0 && getComputedStyle(k).visibility !== 'hidden').map(k => { const q = k.getBoundingClientRect(), e = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return !!(e && (e === k || k.contains(e))); }), railLeft: Math.round(document.getElementById('fabNote').getBoundingClientRect().left), back: !sec.querySelector('.wb-brand .wb-bback') && !!sec.querySelector('.wb-brand .wb-bname'), tip: nm ? nm.title : '', name: nm ? nm.textContent : '',
      scrollH: document.scrollingElement.scrollHeight, overflow: getComputedStyle(document.body).overflow, last: window.IngBrowser.cameFrom(), api: window.IngBrowser.full() };
  });
  ok(f.full && f.api, 'the browser takes the window (html.wb-full)', f);
  ok(f.rect.join() === '0,0,1440,900', 'the browser covers the whole window, the side keys standing on its page as on Clavis\'s (8.27)', f.rect);
  ok(f.top[1] === 0 && f.top[2] === 1440, 'the strip and the address stand at the very top, edge to edge', f.top);
  ok(f.hole[0] === 0 && f.hole[2] === 1440 && Math.abs(f.hole[1] + f.hole[3] - 900) <= 1 && Math.abs(f.hole[1] - (f.top[1] + f.top[3])) <= 1, 'the page fills the rest of the window', { hole: f.hole, top: f.top });
  ok(f.topbar === 'hidden' && f.dock === 'hidden' && f.rail === 'visible' && f.foot === 'hidden', 'the top bar, the side navigation and the foot out of view; the side keys in view (8.27)', f);
  ok(f.atDock && f.atBar && f.keysOnTop.length >= 4 && f.keysOnTop.every(Boolean) && f.railLeft >= 1374, 'where the side bar and the top bar stood, the browser answers; the side keys stand on its page, each in reach', f);
  ok(f.back && /^Back to Ingenium: Chat$/.test(f.tip) && /ingenium/i.test(f.name), 'the logo and the name are the way back, named with the page she came from; no arrow key (8.27)', f);
  const dl = await p.evaluate(() => { const d = document.querySelector('#page-browser .nh-hall .nt-day'), sl = document.querySelector('#page-browser .wb-brand .wb-bseal'), nm = document.querySelector('#page-browser .wb-brand .wb-bname');
    const disc = sl.querySelector('.isl') || sl.firstElementChild || sl; return { day: d ? d.textContent.trim() : '', gap: Math.round(nm.getBoundingClientRect().left - disc.getBoundingClientRect().right) }; });
  ok(/^[IVXLC]+ · (IANVARII|FEBRVARII|MARTII|APRILIS|MAII|IVNII|IVLII|AVGVSTI|SEPTEMBRIS|OCTOBRIS|NOVEMBRIS|DECEMBRIS) · [MDCLXVI]+$/.test(dl.day), 'the date on the browser\'s Home is in Latin, in the family\'s one form (II · DECEMBRIS · MMXXVI)', dl.day);
  ok(dl.gap >= 10, 'the logo stands clear of the name at the head of the strip (her words: "way too close")', dl.gap);
  await p.screenshot({ path: OUT + '/full_day.png' });
  await p.evaluate(() => { const B = window.IngBrowser, D = B.data(), now = Date.now();
    [['https://www.google.com/', 'Google'], ['https://en.wikipedia.org/wiki/Hanging_Gardens_of_Babylon', 'Hanging Gardens of Babylon - Wikipedia, the free encyclopedia'], ['https://www.ox.ac.uk/', 'Oxford'], ['https://www.jstor.org/', 'JSTOR Home']].forEach((x, i) => D.hist.unshift({ url: x[0], title: x[1], at: now - (i + 1) * 3600e3 }));
    B.home(); }); await sleep(1500);
  const tl = await p.evaluate(() => [...document.querySelectorAll('#page-browser .nh-pick .nt-stile')].map(t => { const r = t.getBoundingClientRect(); return Math.round(r.width) + 'x' + Math.round(r.height); }));
  ok(tl.length >= 2 && new Set(tl).size === 1, 'where she left off: every tile the same size and height (8.27)', tl);
  /* the menu: the way back, quick notes, day or night */
  await p.evaluate(() => document.querySelector('#page-browser .wb-more').click()); await sleep(600);
  const m = await p.evaluate(() => { const mm = document.querySelector('.wb-menu'); if (!mm) return null; const items = [...mm.querySelectorAll('button')].map(x => x.textContent.trim());
    const r = mm.getBoundingClientRect(), e = document.elementFromPoint(r.left + r.width / 2, r.top + 20); return { items, onTop: !!(e && e.closest('.wb-menu')) }; });
  ok(m && m.onTop && m.items.some(x => /^Quick notes/.test(x)) && m.items.some(x => /^Switch to night/.test(x)) && m.items.some(x => /^Back to Ingenium: Chat/.test(x)), 'the menu carries Quick notes, Switch to night and the way back, above the browser', m);
  await p.screenshot({ path: OUT + '/full_menu.png' });
  await p.evaluate(() => { const k = [...document.querySelectorAll('.wb-menu button')].find(x => /^Quick notes/.test(x.textContent.trim())); k.click(); }); await sleep(900);
  const sp = await p.evaluate(() => { const s = document.getElementById('schedaePanel'); if (!s) return null; const r = s.getBoundingClientRect(); const e = document.elementFromPoint(r.left + r.width / 2, r.top + Math.min(40, r.height / 2));
    return { r: [r.left, r.top, r.width, r.height].map(Math.round), onTop: !!(e && e.closest('#schedaePanel')) }; });
  ok(sp && sp.onTop, 'Quick notes opens Schedae over the browser', sp);
  await p.screenshot({ path: OUT + '/full_notes.png' });
  await p.evaluate(() => { try { closeSchedae(); } catch (e) {} }); await sleep(400);
  await p.evaluate(() => document.querySelector('#page-browser .wb-more').click()); await sleep(500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('.wb-menu button')].find(x => /^Switch to night/.test(x.textContent.trim())); k.click(); }); await sleep(1500);
  const nt = await p.evaluate(() => document.body.getAttribute('data-theme'));
  ok(nt === 'night', 'Switch to night turns the app to night', nt);
  await p.screenshot({ path: OUT + '/full_night.png' });
  /* the way back */
  await p.evaluate(() => document.querySelector('#page-browser .wb-brand .wb-bname').click()); await sleep(1500);
  const bk = await p.evaluate(() => ({ full: document.documentElement.classList.contains('wb-full'), page: (document.querySelector('.main > section.section.active') || {}).id, topbar: getComputedStyle(document.querySelector('.topbar')).visibility,
    dock: getComputedStyle(document.querySelector('.shell > .dock')).visibility, rail: getComputedStyle(document.getElementById('fabNote')).visibility, overflow: getComputedStyle(document.documentElement).overflow }));
  ok(!bk.full && bk.page === 'page-chat' && bk.topbar === 'visible' && bk.dock === 'visible' && bk.rail === 'visible', 'the way back brings Chat, with the app whole again', bk);
  await p.screenshot({ path: OUT + '/back_chat.png' });
  /* in again by a link from another page, then back with the name */
  await p.evaluate(() => { try { go('code'); } catch (e) {} }); await sleep(600);
  await p.evaluate(() => window.IngBrowser.open('https://example.com/')); await sleep(1500);
  const again = await p.evaluate(() => ({ full: document.documentElement.classList.contains('wb-full'), tip: document.querySelector('#page-browser .wb-bname').title }));
  ok(again.full && /: Code$/.test(again.tip), 'opened by a link from Code, the browser takes the window and its way back names Code', again);
  await p.evaluate(() => document.querySelector('#page-browser .wb-bname').click()); await sleep(1200);
  const b2 = await p.evaluate(() => ({ full: document.documentElement.classList.contains('wb-full'), page: (document.querySelector('.main > section.section.active') || {}).id,
    key: (document.querySelector('.nav-btn.active[data-page]') || { getAttribute: () => '' }).getAttribute('data-page') }));
  ok(!b2.full && b2.key === 'code', 'the name brings back Code (the Chat page in its code mode, its key in use)', b2);
  /* the side bar's Browser key opens it again, whole */
  await p.evaluate(() => document.querySelector('.nav-btn[data-page="browser"]').click()); await sleep(1200);
  const w3 = await p.evaluate(() => { const r = document.getElementById('page-browser').getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round).join(); });
  ok(w3 === '0,0,1440,900', 'opened again from the side bar, it covers the whole window', w3);
  /* a phone */
  await p.setViewportSize({ width: 390, height: 844 }); await sleep(1200);
  const ph = await p.evaluate(() => { const r = document.getElementById('page-browser').getBoundingClientRect(), b = document.querySelector('#page-browser .wb-bseal').getBoundingClientRect(); const sw = document.documentElement.scrollWidth;
    return { r: [r.left, r.top, r.width, r.height].map(Math.round).join(), back: b.width > 0 && b.left >= 0, sw }; });
  ok(ph.r === '0,0,390,844' && ph.back && ph.sw <= 390, 'on a phone the browser covers the screen, the logo (the way back there) in reach, nothing wider than the screen', ph);
  await p.screenshot({ path: OUT + '/phone.png' });
  ok(!errs.length, 'no page errors', errs);
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})();
