// Ingenium 8.23 and Phaistos 3.13 (rig/t_823_right_press.js): the right press keeps what she chose (modules/r429.js). node rig/t_823_right_press.js <page url>
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 400))); c ? pass++ : fail++; };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(() => { window.__copied = []; window.__ingClipWrite = t => { window.__copied.push(t); return Promise.resolve(true); }; });
  const p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(URL_, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000, polling: 1000 });
  await p.waitForTimeout(2000);
  await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree|Enter)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); });
  await p.waitForTimeout(1200); await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }); await p.waitForTimeout(2000);
  for (let i = 0; i < 6; i++) { const asked = await p.evaluate(() => { const v = document.querySelector('.tg-veil'); if (!v) return false; v.querySelectorAll('input[type=checkbox]').forEach(c => { if (!c.checked) c.click(); });
      const k = [...v.querySelectorAll('button')].find(x => x.textContent.trim() === 'I agree'); if (k) k.click(); return true; }); if (!asked) break; await p.waitForTimeout(900); }
  await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
  await p.evaluate(() => { window.__ingClipWrite = t => { window.__copied.push(t); return Promise.resolve(true); }; });
  await p.evaluate(() => go('guide')); await p.waitForTimeout(1200);
  // words on the page chosen, then a right press on them
  const box = await p.evaluate(() => { const el = [...document.querySelectorAll('#page-guide p, #page-guide .lede, #page-guide li')].find(e => e.offsetParent && e.textContent.trim().length > 40);
    const r = document.createRange(); r.setStart(el.firstChild, 0); r.setEnd(el.firstChild, Math.min(30, el.firstChild.length)); const s = getSelection(); s.removeAllRanges(); s.addRange(r);
    const b = r.getBoundingClientRect(); return { x: b.left + 8, y: b.top + b.height / 2, text: String(s) }; });
  await p.mouse.move(box.x, box.y); await p.mouse.down({ button: 'right' }); await p.mouse.up({ button: 'right' }); await p.waitForTimeout(500);
  const m1 = await p.evaluate(() => { const m = document.getElementById('cd-em-menu'); if (!m) return null; const rows = [...m.querySelectorAll('.cd-em-row')].map(b => ({ t: b.querySelector('span').textContent, off: b.getAttribute('aria-disabled') === 'true' }));
    return { rows, us: getComputedStyle(m.querySelector('.cd-em-row span')).userSelect || getComputedStyle(m.querySelector('.cd-em-row span')).webkitUserSelect, sel: String(getSelection()) }; });
  ok(m1 && m1.rows.some(r => r.t === 'Copy' && !r.off), 'a right press on chosen words opens the menu with Copy', m1);
  ok(m1 && m1.us === 'none', 'no word of the menu can be chosen (so the Mac\'s web view never takes the menu\'s words for hers)', m1 && m1.us);
  ok(m1 && m1.sel === box.text, 'her selection stays as it was', { sel: m1 && m1.sel, want: box.text });
  await p.evaluate(() => { const b = [...document.querySelectorAll('#cd-em-menu .cd-em-row')].find(x => x.querySelector('span').textContent === 'Copy'); b.click(); }); await p.waitForTimeout(400);
  const c1 = await p.evaluate(() => window.__copied.slice(-1)[0]);
  ok(c1 === box.text, 'Copy copies her words', { c1, want: box.text });
  // her words chosen on the page, the right press on a field (the chat's box): Copy is offered for them too
  await p.evaluate(() => go('chat')); await p.waitForTimeout(1200);
  const box2 = await p.evaluate(() => { const ta = [...document.querySelectorAll('#page-chat textarea')].find(e => e.offsetParent); const el = [...document.querySelectorAll('#page-chat h1, #page-chat h2, #page-chat p')].find(e => e.offsetParent && e.firstChild && e.firstChild.nodeType === 3 && e.textContent.trim().length > 12);
    const r = document.createRange(); r.setStart(el.firstChild, 0); r.setEnd(el.firstChild, Math.min(12, el.firstChild.length)); const s = getSelection(); s.removeAllRanges(); s.addRange(r);
    const b = ta.getBoundingClientRect(); return { x: b.left + 30, y: b.top + 14, text: String(s), ok: !!ta }; });
  await p.mouse.move(box2.x, box2.y); await p.mouse.down({ button: 'right' }); await p.mouse.up({ button: 'right' }); await p.waitForTimeout(500);
  const m2 = await p.evaluate(() => { const m = document.getElementById('cd-em-menu'); return m ? [...m.querySelectorAll('.cd-em-row')].map(b => ({ t: b.querySelector('span').textContent, off: b.getAttribute('aria-disabled') === 'true' })) : null; });
  ok(m2 && m2.some(r => r.t === 'Copy' && !r.off) && m2.some(r => r.t === 'Paste'), 'a right press on the chat\'s box, her words chosen elsewhere: Copy beside Paste', m2);
  await p.evaluate(() => { const b = [...document.querySelectorAll('#cd-em-menu .cd-em-row')].find(x => x.querySelector('span').textContent === 'Copy'); if (b) b.click(); }); await p.waitForTimeout(400);
  const c2 = await p.evaluate(() => window.__copied.slice(-1)[0]);
  ok(c2 === box2.text, 'and it copies them', { c2, want: box2.text });
  ok(!errs.length, 'no page errors', errs);
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
