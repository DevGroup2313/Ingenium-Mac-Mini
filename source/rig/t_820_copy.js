// Ingenium 8.20 and Phaistos 3.10 (rig/t_820_copy.js): the right-click panel's Copy, Copy the whole field, Copy whole note, Select all
// and Paste, played as the Mac app is: its bridge (write_clipboard and read_clipboard, as the computer apps give the page) and a web view
// whose own copy says yes and keeps the words from the computer's clipboard (the fault found on 30 November 2026).
// Her words: "The "Copy the whole field" function on the right click copy/paste panels does not work. I tried to use it on the sticky
// notes to copy what I had typed ... and nothing appeared"; "The copy and paste and select all fixes that you claim to make did not work".
//   node rig/t_820_copy.js <page url>
// Checks, in a field (the chat's box) and on a note: Select all, pressed in the panel, holds its selection once the panel has gone;
// Copy and Copy the whole field (Copy whole note) hand the very words to the app's clipboard; Paste puts the app's clipboard in; no page
// errors. Every word typed is invented.
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_] = process.argv.slice(2);
if (!URL_) { console.log('usage: node t_820_copy.js <page url>'); process.exit(2); }
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 500))); c ? pass++ : fail++; };
const BRIDGE = () => {
  if (window.top !== window) return;
  window.__clip = []; window.__board = '';
  window.pywebview = { api: {
    write_clipboard: (t) => { t = String(t); window.__clip.push(t); window.__board = t; return Promise.resolve({ ok: true }); },
    read_clipboard: () => Promise.resolve({ ok: true, text: window.__board }),
  } };
  // the Mac's web view: its own copy and cut say yes, and nothing reaches the computer's clipboard
  const ex = Document.prototype.execCommand;
  Document.prototype.execCommand = function (c) { if (/^(copy|cut)$/i.test(String(c))) return true; return ex.apply(this, arguments); };
};
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); await ctx.addInitScript(BRIDGE);
  const p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000, polling: 1000 });
  await p.waitForTimeout(2000);
  // the first start: the agreement, the door, the tour (whichever the page has)
  await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
  await p.waitForTimeout(300);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree|Enter)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); });
  await p.waitForTimeout(1200);
  await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(1200);
  // an edition that asks for its terms first (the Gift and Full editions): agreed to, as she would
  for (let i = 0; i < 6; i++) {
    const asked = await p.evaluate(() => { const v = document.querySelector('.tg-veil'); if (!v) return false;
      v.querySelectorAll('input[type=checkbox]').forEach(c => { if (!c.checked) c.click(); });
      const k = [...v.querySelectorAll('button')].find(x => x.textContent.trim() === 'I agree'); if (k) k.click(); return true; });
    if (!asked) break; await p.waitForTimeout(900);
  }
  await p.evaluate(() => { try { tourEnd(); } catch (e) {} }); await p.waitForTimeout(600);

  const menuRows = () => p.evaluate(() => { const m = document.getElementById('cd-em-menu'); if (!m) return null;
    return [...m.querySelectorAll('.cd-em-row')].map(r => { const s = r.querySelector('span'); const b = r.getBoundingClientRect(); return { t: (s ? s.textContent : r.textContent).trim(), x: b.x + b.width / 2, y: b.y + b.height / 2, off: r.disabled || r.getAttribute('aria-disabled') === 'true' }; }); });
  const press = async (el, label) => {
    const bx = await el.boundingBox(); await p.mouse.click(bx.x + Math.min(60, bx.width / 3), bx.y + Math.min(14, bx.height / 2), { button: 'right' }); await p.waitForTimeout(500);
    const rows = await menuRows(); const r = rows && rows.find(q => (label instanceof RegExp ? label.test(q.t) : q.t === label));
    if (!r) return { ok: false, rows: rows && rows.map(q => q.t) };
    await p.mouse.click(r.x, r.y); await p.waitForTimeout(450); return { ok: true, label: r.t };
  };
  const lastClip = () => p.evaluate(() => window.__clip[window.__clip.length - 1] || null);

  // 1. in a field: the chat's box
  await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await p.waitForTimeout(1500);
  const ci = await p.$('#chatInput');
  ok(!!ci, 'the chat has its box');
  if (ci) {
    const T1 = 'An invented line for the clipboard test, typed in the chat.';
    await ci.click(); await p.keyboard.type(T1); await p.waitForTimeout(200);
    let r = await press(ci, 'Select all'); await p.waitForTimeout(300);
    const s1 = await p.evaluate(() => { const e = document.getElementById('chatInput'); return { a: e.selectionStart, b: e.selectionEnd, n: e.value.length, focus: document.activeElement === e, menu: !!document.getElementById('cd-em-menu') }; });
    ok(r.ok && s1.a === 0 && s1.b === s1.n && s1.n === T1.length && s1.focus, 'the chat box: Select all in the panel selects every word, and holds once the panel has gone', { r, s1 });
    await p.evaluate(() => { window.__clip = []; });
    r = await press(ci, 'Copy'); await p.waitForTimeout(300);
    ok(r.ok && (await lastClip()) === T1, "the chat box: Copy hands the words selected to the app's clipboard", { r, clip: await lastClip() });
    await ci.click(); await p.keyboard.press('End'); await p.evaluate(() => { window.__clip = []; });
    r = await press(ci, 'Copy the whole field'); await p.waitForTimeout(300);
    ok(r.ok && (await lastClip()) === T1, "the chat box: Copy the whole field hands every word to the app's clipboard, with nothing selected", { r, clip: await lastClip() });
    await p.evaluate(() => { window.__board = ' And a line pasted from another app.'; });
    await ci.click(); await p.keyboard.press('End');
    r = await press(ci, 'Paste'); await p.waitForTimeout(600);
    const v = await p.evaluate(() => document.getElementById('chatInput').value);
    ok(r.ok && v === T1 + ' And a line pasted from another app.', "the chat box: Paste puts in what the app's clipboard holds", { r, v });
    await p.evaluate(() => { const e = document.getElementById('chatInput'); e.value = ''; e.dispatchEvent(new Event('input', { bubbles: true })); });
  }

  // 2. on a note
  await p.evaluate(() => { try { newStickyNote(); } catch (e) { console.log('note', String(e)); } }); await p.waitForTimeout(1500);
  const nb = await p.$('.sticky-note .sn-body');
  ok(!!nb, 'a note opens');
  if (nb) {
    const T2 = 'A note to copy, invented for the test, with a second clause.';
    await nb.click(); await p.keyboard.type(T2); await p.waitForTimeout(300);
    let r = await press(nb, 'Select all'); await p.waitForTimeout(350);
    const s2 = await p.evaluate(() => String(window.getSelection() || '').trim());
    ok(r.ok && s2 === T2, 'the note: Select all in the panel selects the whole note, and holds once the panel has gone', { r, s2 });
    await p.evaluate(() => { window.__clip = []; });
    r = await press(nb, 'Copy'); await p.waitForTimeout(300);
    ok(r.ok && ((await lastClip()) || '').trim() === T2, "the note: Copy hands the words selected to the app's clipboard", { r, clip: await lastClip() });
    await nb.click(); await p.keyboard.press('End'); await p.evaluate(() => { window.__clip = []; try { window.getSelection().collapseToEnd(); } catch (e) {} });
    r = await press(nb, /^Copy (the whole field|whole note)$/); await p.waitForTimeout(300);
    ok(r.ok && ((await lastClip()) || '').trim() === T2, "the note: Copy the whole field (Copy whole note) hands the whole note to the app's clipboard", { r, clip: await lastClip() });
    // a word picked out with a double press, then Copy
    const wb = await p.evaluate(() => { const n = document.querySelector('.sticky-note .sn-body'); const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT); const t = w.nextNode(); if (!t) return null;
      const i = t.textContent.indexOf('invented'); const rg = document.createRange(); rg.setStart(t, i); rg.setEnd(t, i + 8); const bx = rg.getBoundingClientRect(); return { x: bx.x + bx.width / 2, y: bx.y + bx.height / 2 }; });
    if (wb) { await p.mouse.dblclick(wb.x, wb.y); await p.waitForTimeout(250); await p.evaluate(() => { window.__clip = []; });
      await p.mouse.click(wb.x, wb.y, { button: 'right' }); await p.waitForTimeout(500);
      const rows = await menuRows(); const cp = rows && rows.find(q => q.t === 'Copy');
      if (cp) { await p.mouse.click(cp.x, cp.y); await p.waitForTimeout(450); }
      ok(!!cp && ((await lastClip()) || '').trim() === 'invented', "the note: one word picked out and copied reaches the app's clipboard alone", { rows: rows && rows.map(q => q.t), clip: await lastClip() }); }
  }
  ok(errs.length === 0, 'no page errors', errs);
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
