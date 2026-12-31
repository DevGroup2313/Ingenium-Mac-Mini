// NO LICENCE IS GRANTED. See LICENCE.txt.
// 8.93: The page, the Author Studio's room for the page itself (modules/r458.js, with the studio's own parts in r236's IngAuthor._page).
// The owner's words (27 December 2026): "I don't want a shared Author Studio. I want each app to have their own independant Author
// Studio that just works and behaves in the same manner as the one from the Author Studio." Ingenium's copy is its own, written here.
// In the master edition: a part lifts under the pointer and is chosen on a press; its bar rewrites it (through the studio's Words),
// changes its look, adds after it, chooses the part around it, moves, deletes, copies and pastes; every change is kept over a reload and
// has its Undo; a part restyled and then rewritten through Words keeps its look after a reload (a part is known by its built words);
// the room and the bar read in French (read as the screen shows them: the language layer answers code in English), the laid changes
// stay when the language changes, and a part's words are quoted as French quotes them; by Day the ring is the studio's violet, by Night gold, and Gold is its own colour by Night; neither the bar nor the
// Look panel shows a scroll bar; no page errors. In the other editions: no room, no bar, no part of r458 at all.
//   node t_893_page.js <page url> <out folder> [absent]
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs');
const URL_ = process.argv[2], OUT = (process.argv[3] || '.') + '/', ABSENT = process.argv[4] === 'absent';
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
try { fs.mkdirSync(OUT, { recursive: true }); } catch (e) {}

(async () => {
  const b = await pw.chromium.launch(); const errs = [];
  const ctx = await b.newContext({ viewport: { width: 1366, height: 860 }, deviceScaleFactor: 2, locale: 'en-GB' });
  const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e.message).slice(0, 180)));
  const terms = async () => {
    await p.evaluate(() => { const v = document.querySelector('.tg-veil'); const box = v && v.querySelector('input[type=checkbox]'); if (box && !box.checked) box.click(); const k = document.getElementById('tgAgree'); if (k && !k.disabled) k.click(); });
    await p.waitForTimeout(800); await p.evaluate(() => { try { if (typeof hideIntro === 'function') hideIntro(); } catch (e) {} }); await p.waitForTimeout(600);
    await p.keyboard.press('Escape'); await p.waitForTimeout(400);
  };

  if (ABSENT) {
    await p.goto(URL_, { timeout: 300000 });
    await p.waitForFunction(() => document.querySelector('section.section[id^="page-"]') && window.IngLang, null, { timeout: 240000 });
    await p.waitForTimeout(4000); await terms();
    const r = await p.evaluate(() => ({ page: typeof window.IngPage, studio: typeof window.IngAuthor, css: !!document.getElementById('r458-css'), bar: !!document.getElementById('ipgBar'), parts: document.querySelectorAll('[class*="ipg-"]').length,
      source: document.documentElement.outerHTML.search(/IngPage(?!s)/) }));   // (9.14: IngPages, the paid pages of 9.12, is not The page)
    ok(r.page === 'undefined', 'no IngPage in this edition', r.page);
    ok(r.studio === 'undefined', 'no Author Studio in this edition', r.studio);
    ok(!r.css && !r.bar && r.parts === 0, 'no style, bar or part of The page', JSON.stringify(r));
    ok(r.source < 0, 'the page holds no word of The page\'s code', 'at ' + r.source);
    ok(errs.length === 0, 'no page errors', JSON.stringify(errs.slice(0, 4)));
    await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
  }

  const boot = async () => {
    await p.goto(URL_, { timeout: 300000 });
    await p.waitForFunction(() => window.IngAuthor && window.IngPage && document.querySelector('section.section[id^="page-"]'), null, { timeout: 240000 });
    await p.waitForTimeout(3000); await terms();
  };
  const theme = async night => { await p.evaluate(n => { try { state.theme = n ? 'night' : 'day'; applyTheme(); saveState(); } catch (e) {} }, night); await p.waitForTimeout(800); };
  const view = 'section.section[id^="page-"]';
  // the line under Home's greeting, or the first heading in view
  const H = () => p.evaluate(v0 => { const v = [...document.querySelectorAll(v0)].find(e => e.offsetParent !== null); if (!v) return null; let h = null; const g = document.getElementById('hxHello');
    if (g && g.nextElementSibling && g.nextElementSibling.tagName === 'P') h = g.nextElementSibling; if (!h) h = [...v.querySelectorAll('h2,h3')].find(x => { const r = x.getBoundingClientRect(); return r.width > 60 && r.height > 12; }); if (!h) return null;
    document.querySelectorAll('[data-test-h]').forEach(x => x.removeAttribute('data-test-h')); h.setAttribute('data-test-h', '1'); return h.textContent.trim().slice(0, 60); }, view);
  const barOpen = () => p.evaluate(() => { const b = document.getElementById('ipgBar'); return !!(b && !b.hidden); });
  const pick = async sel => { if (await barOpen()) { await p.keyboard.press('Escape'); await p.waitForTimeout(250); }
    try { await p.locator(sel).first().scrollIntoViewIfNeeded({ timeout: 8000 }); await p.waitForTimeout(300); } catch (e) {}
    const bx = await p.locator(sel).first().boundingBox(); if (!bx) return false; const x = bx.x + bx.width / 2, y = bx.y + Math.min(bx.height / 2, 16);
    await p.mouse.move(x, y); await p.waitForTimeout(250); const up = await p.evaluate(s => document.querySelector(s).classList.contains('ipg-up'), sel); await p.mouse.click(x, y); await p.waitForTimeout(350); return up; };
  const key = async a => { await p.click('#ipgBar .ipg-k[data-a="' + a + '"]'); await p.waitForTimeout(450); };
  const words = async text => { const open = await p.evaluate(() => { const q = document.getElementById('auPop'); return !!(q && !q.hidden); }); if (!open) return false;
    await p.evaluate(t => { const q = document.getElementById('auPop'), ta = q.querySelector('textarea'); ta.value = t; ta.dispatchEvent(new Event('input', { bubbles: true })); const k = [...q.querySelectorAll('button')].find(x => /Keep it/.test(x.textContent)); if (k) k.click(); }, text);
    await p.waitForTimeout(900); return true; };
  const noScroll = sel => p.evaluate(s => { const e = document.querySelector(s); if (!e || e.hidden) return 'absent'; const cs = getComputedStyle(e);
    return (e.scrollWidth <= e.clientWidth + 1 && e.scrollHeight <= e.clientHeight + 1 && cs.overflowX !== 'scroll' && cs.overflowY !== 'scroll') ? 'none' : (e.scrollWidth + 'x' + e.scrollHeight + ' in ' + e.clientWidth + 'x' + e.clientHeight); }, sel);

  await boot(); await theme(false);
  await p.evaluate(() => IngAuthor.open('page')); await p.waitForTimeout(900); await p.evaluate(() => IngPage.on()); await p.waitForTimeout(900);
  const h0 = await H(); ok(!!h0, 'a part to work on', h0);
  ok(await pick('[data-test-h]'), 'the part lifts under the pointer');
  const what0 = await p.evaluate(() => { const b = document.getElementById('ipgBar'); return b && !b.hidden ? b.querySelector('.ipg-what').textContent : ''; });
  ok(/“/.test(what0), 'pressed, it is chosen and the bar names it', what0);
  ok(await p.evaluate(() => getComputedStyle(document.querySelector('.ipg-ch')).outlineColor) === 'rgb(106, 63, 181)', 'by Day the ring is the studio\'s violet');
  // Rewrite, through the studio's own Words
  await key('rewrite');
  ok(await words('Your own room, on this device, kept just as you like it.'), 'Rewrite opens the studio\'s Words');
  const h1 = await p.evaluate(() => { const h = document.querySelector('[data-test-h]'); return h ? h.textContent.trim() : ''; });
  ok(/^Your own room, on this device/.test(h1), 'the words are rewritten in place', h1);
  // Look: larger, and the bar and its panel clear of the studio, with no scroll bar
  const built = await p.evaluate(() => parseFloat(getComputedStyle(document.querySelector('[data-test-h]')).fontSize));
  await pick('[data-test-h]'); await key('look');
  const clear = await p.evaluate(() => { const st = document.getElementById('ingAuthor').getBoundingClientRect(), b = document.getElementById('ipgBar').getBoundingClientRect(), k = document.getElementById('ipgLook').getBoundingClientRect();
    const off = (a, c) => a.right <= c.left + 1 || a.left >= c.right - 1 || a.bottom <= c.top + 1 || a.top >= c.bottom - 1; return off(b, st) && off(k, st); });
  ok(clear, 'the bar and the Look panel stay clear of the studio');
  ok(await noScroll('#ipgBar') === 'none', 'no scroll bar in the bar', await noScroll('#ipgBar'));
  ok(await noScroll('#ipgLook') === 'none', 'no scroll bar in the Look panel', await noScroll('#ipgLook'));
  await p.click('#ipgLook .ipg-k:has-text("Larger")'); await p.waitForTimeout(500);
  const big = await p.evaluate(() => parseFloat(getComputedStyle(document.querySelector('[data-test-h]')).fontSize));
  ok(big > built * 1.05, 'Larger makes it larger than it was built', built + ' -> ' + big);
  await p.screenshot({ path: OUT + 'day_look.png' });
  await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  // a part low in the window: its Look panel opens above the bar, never over the bar's keys; the bar stays in one row
  const low = await p.evaluate(v0 => { const v = [...document.querySelectorAll(v0)].find(e => e.offsetParent !== null);
    const c = [...v.querySelectorAll('h2,h3,p,li,button')].filter(x => { const r = x.getBoundingClientRect(); return r.top > 600 && r.bottom < innerHeight - 20 && r.left < 700 && r.width > 40 && !x.closest('#ingAuthor'); })[0];
    document.querySelectorAll('[data-test-low]').forEach(x => x.removeAttribute('data-test-low')); if (!c) return null; c.setAttribute('data-test-low', '1'); return c.tagName + ' at ' + Math.round(c.getBoundingClientRect().top); }, view);
  if (low) {
    await pick('[data-test-low]');
    const rows = await p.evaluate(() => { const b = document.getElementById('ipgBar'); const ks = [...b.querySelectorAll('.ipg-k')].map(k => Math.round(k.getBoundingClientRect().top)); return new Set(ks).size; });
    ok(rows === 1, 'the bar stays in one row', rows + ' rows');
    await key('look');
    const over = await p.evaluate(() => { const b = document.getElementById('ipgBar').getBoundingClientRect(), k = document.getElementById('ipgLook').getBoundingClientRect(); return !(k.bottom <= b.top + 1 || k.top >= b.bottom - 1 || k.right <= b.left + 1 || k.left >= b.right - 1); });
    ok(!over, 'a low part\'s Look panel never covers the bar', low);
    await p.keyboard.press('Escape'); await p.waitForTimeout(250); await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  }
  // two additions, each with words of its own
  for (const t of ['Everything I keep stays on this device.', 'A second line, with words of its own.']) {
    await pick('[data-test-h]'); await key('add'); await p.keyboard.press('Control+A'); await p.keyboard.type(t); await p.keyboard.press('Enter'); await p.waitForTimeout(700);
  }
  const added = await p.evaluate(() => [...document.querySelectorAll('.ipg-add')].map(x => x.textContent.trim()));
  ok(added.length === 2 && added[0] !== added[1], 'two additions, each with its own words', JSON.stringify(added));
  await pick('[data-test-h]'); await p.waitForTimeout(1500); await p.screenshot({ path: OUT + 'day_bar.png' });
  // a row of parts: the part around one, move, delete, copy and paste
  const row = await p.evaluate(v0 => { const v = [...document.querySelectorAll(v0)].find(e => e.offsetParent !== null); const PART = 'h1,h2,h3,h4,h5,h6,p,li,blockquote,figure,section,article,aside,header,footer,button,[class*="card"],[class*="tile"]'; let best = null, bn = 0;
    [...v.querySelectorAll('*')].forEach(e => { if (e.closest('#ingAuthor') || e.querySelector('[data-test-h]') || e.closest('[data-test-h]')) return; const kids = [...e.children]; const n = kids.filter(k => k.matches(PART) && k.getBoundingClientRect().height > 18).length; if (n >= 3 && n === kids.length && n > bn) { best = e; bn = n; } });
    if (!best) return null; best.setAttribute('data-test-row', '1'); return best.tagName + ' (' + bn + ')'; }, view);
  ok(!!row, 'a row of parts on the page', row);
  const tile = async n => { await pick('[data-test-row] > :nth-child(' + n + ')'); for (let i = 0; i < 4; i++) { const on = await p.evaluate(n => document.querySelector('.ipg-ch') === document.querySelector('[data-test-row]').children[n - 1], n); if (on) return true; await key('around'); } return false; };
  if (row) {
    const first = await p.evaluate(() => document.querySelector('[data-test-row]').children[0].textContent.replace(/\s+/g, ' ').trim().slice(0, 30));
    ok(await tile(1), 'Around it chooses the whole tile');
    await key('down');
    ok(await p.evaluate(f => document.querySelector('[data-test-row]').children[1].textContent.replace(/\s+/g, ' ').trim().slice(0, 30) === f, first), 'moved down one place');
    await tile(3); await key('delete');
    ok(await p.evaluate(() => document.querySelector('[data-test-row]').children[2].getAttribute('data-ipg-hidden')) === '1', 'deleted (set aside, kept to take back)');
    await pick('[data-test-h]'); await key('copy'); await tile(2); await key('paste');
    ok(await p.evaluate(() => document.querySelectorAll('.ipg-add').length) === 3, 'copied and pasted after another part');
  }
  const ops = await p.evaluate(() => IngPage.state().changes.length);
  // kept over a reload
  await p.evaluate(() => { try { saveState(); } catch (e) {} }); await p.waitForTimeout(800);
  await boot(); await p.waitForTimeout(2500);
  const after = await p.evaluate(() => ({ adds: document.querySelectorAll('.ipg-add').length, hidden: document.querySelectorAll('[data-ipg-hidden]').length, sized: document.querySelectorAll('[data-ipg-size]').length, ops: IngPage.state().changes.length }));
  ok(after.ops === ops && after.adds === (row ? 3 : 2) && after.hidden === (row ? 1 : 0) && after.sized === 1, 'every change is laid again after a reload', JSON.stringify(after) + ' (ops before ' + ops + ')');
  const h2 = await H(); ok(/^Your own room, on this device/.test(h2 || ''), 'the rewritten words are kept', h2);
  // a part restyled, then rewritten through Words, keeps its look after a reload: a part is known by its built words
  const other = await p.evaluate(v0 => { const v = [...document.querySelectorAll(v0)].find(e => e.offsetParent !== null);
    const c = [...v.querySelectorAll('h2,h3,p')].find(x => !x.closest('[data-test-row],.ipg-add,#ingAuthor') && !x.hasAttribute('data-test-h') && !x.hasAttribute('data-ipg-size') && x.getBoundingClientRect().height > 12 && x.textContent.trim().length > 8 && x.children.length === 0);
    if (!c) return null; c.setAttribute('data-test-b', '1'); return c.textContent.trim().slice(0, 50); }, view);
  ok(!!other, 'a second part to restyle', other);
  if (other) {
    await p.evaluate(() => IngPage.on()); await p.waitForTimeout(500);
    await pick('[data-test-b]'); await key('look'); await p.click('#ipgLook .ipg-k:has-text("Bold")'); await p.waitForTimeout(500);
    ok(await p.evaluate(() => document.querySelector('[data-test-b]').style.fontWeight) === '650', 'Bold is laid on the part');
    await p.keyboard.press('Escape'); await p.waitForTimeout(300);
    await pick('[data-test-b]'); await key('rewrite'); await words('Words of my own for this line.');
    ok(await p.evaluate(() => document.querySelector('[data-test-b]').textContent.trim()) === 'Words of my own for this line.', 'then its words are rewritten through Words');
    await p.evaluate(() => { try { saveState(); } catch (e) {} }); await p.waitForTimeout(800);
    await boot(); await p.waitForTimeout(2500);
    const kept = await p.evaluate(v0 => { const v = [...document.querySelectorAll(v0)].find(e => e.offsetParent !== null); const c = [...v.querySelectorAll('h2,h3,p')].find(x => x.textContent.trim() === 'Words of my own for this line.'); return c ? (c.style.fontWeight || 'none') : 'not found'; }, view);
    ok(kept === '650', 'after a reload the rewritten part keeps its look', kept);
  }
  // in French: the room, the bar and the change log's lines; the changes stay where they are
  await p.evaluate(() => IngLang.set('fr', false)); await p.waitForTimeout(1500);
  await p.evaluate(() => IngAuthor.open('page')); await p.waitForTimeout(1200);
  const fr = await p.evaluate(() => { const shown = e => (e ? IngLang.native.inner(e) : ''); const r = document.getElementById('ingAuthor'); const t = shown(r); const row = r && r.querySelector('.ipg-crow .ipg-name');
    return { parts: /Les parties de cette page/.test(t), changes: /Changements sur cette page/.test(t), versions: /Garder cette version/.test(t), first: shown(row),
      adds: document.querySelectorAll('.ipg-add').length, hidden: document.querySelectorAll('[data-ipg-hidden]').length, sized: document.querySelectorAll('[data-ipg-size]').length }; });
  ok(fr.parts && fr.changes && fr.versions, 'the room reads in French', JSON.stringify(fr));
  ok(/^Nouvelle apparence Titre|^Nouvelle apparence Paragraphe/.test(fr.first), 'the newest change reads in French', fr.first);
  ok(fr.adds === (row ? 3 : 2) && fr.hidden === (row ? 1 : 0) && fr.sized === 1, 'the laid changes stay when the language changes', JSON.stringify(fr));
  await p.evaluate(() => IngPage.on()); await p.waitForTimeout(500); await H(); await pick('[data-test-h]'); await p.waitForTimeout(1200);
  const frBar = await p.evaluate(() => { const b = document.getElementById('ipgBar'); return b && !b.hidden ? IngLang.native.inner(b).replace(/[ \t\n\r]+/g, ' ') : ''; });
  ok(/Réécrire/.test(frBar) && /Couper/.test(frBar) && /Ajouter après/.test(frBar) && /Autour/.test(frBar), 'the bar\'s keys read in French', frBar);
  ok(/«\u00a0/.test(frBar), 'the part\'s words are quoted as French quotes them', frBar.slice(0, 80));
  const logFr = await p.evaluate(() => { const l = IngAuthor.log().filter(e => e.kind === 'page'); return l.length ? l[0].label : ''; });
  ok(/ · /.test(logFr) && await p.evaluate(s => IngLang.t(s) !== s, logFr), 'the change log\'s line for a change reads part by part in French', logFr);
  await p.screenshot({ path: OUT + 'fr_bar.png' });
  await p.keyboard.press('Escape'); await p.evaluate(() => IngLang.set('en', false)); await p.waitForTimeout(1200);
  // Take back the newest, then the change log's Undo of that taking back
  await p.evaluate(() => IngAuthor.open('page')); await p.waitForTimeout(800);
  const n0 = await p.evaluate(() => IngPage.state().changes.length);
  await p.evaluate(() => { const k = [...document.querySelectorAll('#ingAuthor .ipg-crow .ipg-k')].find(x => /Take back/.test(x.textContent)); if (k) k.click(); }); await p.waitForTimeout(900);
  const n1 = await p.evaluate(() => IngPage.state().changes.length);
  ok(n1 === n0 - 1, 'Take back removes one change', n0 + ' -> ' + n1);
  await p.evaluate(() => { const l = IngAuthor.log().filter(e => e.kind === 'page' && !e.undone); if (l[0]) IngAuthor.undo(l[0].id); }); await p.waitForTimeout(900);
  ok(await p.evaluate(() => IngPage.state().changes.length) === n0, 'the change log\'s Undo gives it back');
  // by Night
  await theme(true); await p.evaluate(() => IngPage.on()); await p.waitForTimeout(600); await H();
  await pick('[data-test-h]'); await p.waitForTimeout(1500); await p.screenshot({ path: OUT + 'night_bar.png' });
  ok(await p.evaluate(() => { const c = document.querySelector('.ipg-ch'); return c ? getComputedStyle(c).outlineColor : ''; }) === 'rgb(217, 180, 94)', 'by Night the ring is gold');
  await key('look'); await p.waitForTimeout(400); await p.click('#ipgLook .ipg-k:has-text("Gold")'); await p.waitForTimeout(1500);
  await p.screenshot({ path: OUT + 'night_look.png' });
  ok(await p.evaluate(() => getComputedStyle(document.querySelector('[data-test-h]')).color) === 'rgb(224, 187, 99)', 'by Night Gold is its own gold');
  ok(await p.evaluate(() => document.body.getAttribute('data-theme')) === 'night', 'the page is in its Night look');
  await theme(false);
  ok(errs.length === 0, 'no page errors', JSON.stringify(errs.slice(0, 4)));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the check stopped: ' + e.message); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
