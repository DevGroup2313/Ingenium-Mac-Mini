// Ingenium 8.26: the browser's Home is Clavis's calm hall, its round keys in the earlier flatter look and smaller, where she left off in
// short tiles; the New tab as she chose it (one shelf); no ring on a tab or key in use (modules/r428.js); the Guide's Your level as three
// round medallions (modules/r432.js). Her words (2 December 2026): "please redesign the page and give it the same treatment as the Clavis
// web browser home page"; "remove the gold outlines from the Home and little home symbol buttons ... the same thing to the Ingenium web
// browser as well with the purple outline"; of the previews: "I choose option A - the one shelf look", "I preferred the ealier flatter
// buttons look ... revert the buttons back", "I also don't like the "Pick up where you left off" cards please redesign them, they are too
// wide and long", "For the "Your level" options I choose option C the three round medallions", "reduce the buttons height".
//   node rig/t_826_browser.js <Ingenium page url> <out folder>
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 600))); c ? pass++ : fail++; };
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
  await sleep(900);
  /* a few pages she has been on, favourites and a page to read later */
  await p.evaluate(() => { const B = window.IngBrowser, D = B.data(), now = Date.now();
    const pages = [['https://www.google.com/', 'Google', 10], ['https://www.britishmuseum.org/collection', 'Babylon: research notes | British Museum', 30], ['https://www.ox.ac.uk/admissions/graduate', 'DPhil in History | University of Oxford', 50],
      ['https://en.wikipedia.org/wiki/Hanging_Gardens_of_Babylon', 'Hanging Gardens of Babylon - Wikipedia', 70], ['https://www.jstor.org/', 'JSTOR Home', 90], ['https://www.smb.museum/', 'Staatliche Museen zu Berlin', 110]];
    pages.forEach((x, i) => D.hist.unshift({ url: x[0], title: x[1], at: now - x[2] * 60000 * (i + 1) }));
    D.favs.unshift({ url: 'https://www.ox.ac.uk/', title: 'Oxford', at: now }); D.favs.unshift({ url: 'https://www.google.com/', title: 'Google', at: now });
    D.read.unshift({ url: 'https://www.smb.museum/ishtar', title: 'Ishtar Gate reconstruction', at: now }); });
  await p.evaluate(() => { try { go('browser'); } catch (e) {} }); await sleep(1200);
  await p.evaluate(() => window.IngBrowser.home()); await sleep(3500);
  const h = await p.evaluate(() => { const hall = document.querySelector('#page-browser .nh-hall'); if (!hall) return null;
    const med = hall.querySelector('.nh-way-medal'), mr = med ? med.getBoundingClientRect() : null, tiles = [...hall.querySelectorAll('.nh-pick .nt-stile')];
    return { ways: hall.querySelectorAll('.nh-way').length, pick: !!hall.querySelector('.nh-pick'), tiles: tiles.length, rows: hall.querySelectorAll('.nh-pick .nt-row').length,
      tileW: tiles.length ? Math.round(tiles[0].getBoundingClientRect().width) : 0, doors: document.querySelectorAll('#page-browser .nh-doors').length,
      readList: !!hall.querySelector('.nt-s-read'), favs: !!hall.querySelector('.nt-s-fav'), medal: mr ? Math.round(mr.width) : 0, medalSh: med ? getComputedStyle(med).boxShadow : '',
      seal: (hall.querySelector('.nh-seal-hero') || {}).firstElementChild ? hall.querySelector('.nh-seal-hero').firstElementChild.className.toString() : '' }; });
  ok(h && h.ways === 4 && h.pick, 'Home is the calm hall: four round ways and where she left off', h);
  ok(h && !h.doors && !h.readList && !h.favs, 'no old doors on Home; the reading list and the favourites stay on the New tab', h);
  ok(h && h.medal >= 36 && h.medal <= 42, 'the round ways are small (40 px)', h && h.medal);
  ok(h && /0px -1\.5px 0px 0px inset/.test(h.medalSh) && /0px 2px 0px 0px/.test(h.medalSh) && !/rgba\(255, 255, 255, 0\.\d+\) 0px 1px 0px 0px inset/.test(h.medalSh),
    'the round ways wear the matte lift (no lit top edge, a firm two-pixel lip)', h && h.medalSh);
  ok(h && h.tiles >= 1 && h.tiles <= 4 && h.rows === 0 && h.tileW <= 130, 'where she left off: four short tiles at most, no long rows', h);
  ok(h && /\bisl\b|r175-lent/.test(h.seal), 'the hall carries Ingenium\'s own seal (lent from the door), not another app\'s mark', h && h.seal);
  const rings = await p.evaluate(() => { const on = document.querySelector('#page-browser .wb-tab.on'), ks = [...document.querySelectorAll('#page-browser .wb-k[aria-pressed="true"]')];
    return { tab: on ? getComputedStyle(on).boxShadow : '', keys: ks.map(k => getComputedStyle(k).boxShadow) }; });
  ok(rings.tab && !/0px 0px 0px 2px/.test(rings.tab), 'the tab in use has no ring', rings.tab);
  ok(rings.keys.every(s => !/0px 0px 0px 2px/.test(s)), 'a key in use has no ring', rings.keys);
  const af = await p.evaluate(() => { const a = document.querySelector('#page-browser .wb-addr'), i = a && a.querySelector('input'); if (i) i.focus(); return a ? getComputedStyle(a).boxShadow : ''; });
  ok(af && !/0px 0px 0px 2px/.test(af), 'the address, with the cursor in it, wears no ring either', af);
  await p.screenshot({ path: OUT + '/home_day.png' });
  /* the New tab, one shelf */
  await p.evaluate(() => window.IngBrowser.newTab()); await sleep(1500);
  const n = await p.evaluate(() => { const pg = document.querySelector('#page-browser .wb-pg:not([hidden])') || document.querySelector('#page-browser'); const shelf = pg.querySelector('.nt-shelf');
    const stiles = [...pg.querySelectorAll('.nt-cols2 .nt-stile')], chips = [...pg.querySelectorAll('.nt-chips .nt-chip')], cust = pg.querySelector('.nt-custom');
    return { shelf: !!shelf, keys: shelf ? shelf.querySelectorAll('.nt-tile').length : 0, stars: shelf ? shelf.querySelectorAll('.nt-fav').length : 0, plate: shelf ? Math.round(shelf.querySelector('.nt-plate').getBoundingClientRect().width) : 0,
      cards: pg.querySelectorAll('.nt-cols2 > .nt-sec').length, stiles: stiles.length, rows: pg.querySelectorAll('.nt-cols2 .nt-row').length, chips: chips.map(c => c.textContent.trim()),
      chipH: chips.length ? Math.round(chips[0].getBoundingClientRect().height) : 0, custH: cust ? Math.round(cust.getBoundingClientRect().height) : 0, oldPriv: pg.querySelectorAll('.nt-pc').length }; });
  ok(n.shelf && n.keys >= 2 && n.stars === 2 && n.plate >= 36 && n.plate <= 42, 'the New tab: one shelf of round keys, the favourites first with their stars', n);
  ok(n.cards === 2 && n.stiles >= 1 && n.rows === 0, 'the reading list and the closed tabs side by side, as short tiles', n);
  ok(n.chips.length === 3 && n.chipH <= 24 && n.custH <= 24 && !n.oldPriv, 'the privacy summary, History and Clear browsing data as low chips; Customise a low chip', n);
  await p.screenshot({ path: OUT + '/newtab_day.png' });
  await p.evaluate(() => { document.body.setAttribute('data-theme', 'night'); }); await sleep(800);
  await p.screenshot({ path: OUT + '/newtab_night.png' });
  await p.evaluate(() => { document.body.setAttribute('data-theme', 'day'); window.IngBrowser.home(); }); await sleep(800);
  await p.evaluate(() => { document.body.setAttribute('data-theme', 'night'); }); await sleep(800);
  await p.screenshot({ path: OUT + '/home_night.png' });
  await p.evaluate(() => { document.body.setAttribute('data-theme', 'day'); }); await sleep(500);
  /* the Guide's Your level: three round medallions */
  await p.evaluate(() => { try { go('guide'); } catch (e) {} window.scrollTo(0, 0); }); await sleep(2500);
  const lv = await p.evaluate(() => { const g = [...document.querySelectorAll('.ih-lv[role=radiogroup]')].find(x => x.offsetParent); if (!g) return null;
    const keys = [...g.querySelectorAll('.ih-lvk')], disc = keys[0] && keys[0].querySelector('.ih-lvi'), dr = disc ? disc.getBoundingClientRect() : null, line = g.nextElementSibling;
    return { r432: g.classList.contains('r432'), n: keys.length, disc: dr ? [Math.round(dr.width), Math.round(dr.height)] : null, round: disc ? getComputedStyle(disc).borderRadius : '', svg: !!(disc && disc.querySelector('svg')),
      jewels: g.querySelectorAll('.r432-jewel').length, keyBg: keys[0] ? getComputedStyle(keys[0]).backgroundImage : '', line: line && line.classList.contains('r432-line') ? line.textContent : null }; });
  ok(lv && lv.r432 && lv.n === 3 && lv.disc && lv.disc[0] <= 38 && lv.svg && lv.jewels === 3, 'Your level: three small round medallions with their marks and jewels', lv);
  ok(lv && /none/.test(lv.keyBg), 'no raised card stands behind a level: the medallion alone', lv && lv.keyBg);
  if (lv) { await p.evaluate(() => { const g = [...document.querySelectorAll('.ih-lv[role=radiogroup]')].find(x => x.offsetParent); g.querySelector('.ih-lvk[data-lv="expert"]').click(); }); await sleep(900);
    const ch = await p.evaluate(() => { const g = [...document.querySelectorAll('.ih-lv[role=radiogroup]')].find(x => x.offsetParent); const on = g.querySelector('.ih-lvk[aria-checked="true"]');
      return { on: on && on.getAttribute('data-lv'), jewel: on ? getComputedStyle(on.querySelector('.r432-jewel')).backgroundImage : '', line: g.nextElementSibling ? g.nextElementSibling.textContent : '' }; });
    ok(ch.on === 'expert' && /gradient/.test(ch.jewel) && /essentials/.test(ch.line), 'choosing Expert: its jewel lit and its line written under the three', ch);
    await p.screenshot({ path: OUT + '/guide_levels.png', clip: await p.evaluate(() => { const g = [...document.querySelectorAll('.ih-lv[role=radiogroup]')].find(x => x.offsetParent); const r = g.parentNode.getBoundingClientRect(); return { x: Math.max(0, r.left - 10), y: Math.max(0, r.top - 10), width: Math.min(900, r.width + 20), height: Math.min(400, r.height + 20) }; }) }); }
  ok(!errs.length, 'no page errors', errs);
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})();
