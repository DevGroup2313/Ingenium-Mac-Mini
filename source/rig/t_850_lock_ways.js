// node rig/t_850_lock_ways.js <Ingenium page url> <out dir> [repro]
// Ingenium 8.50 (14 December 2026): every way back in must open, whatever older sealed copy of the desk lies on the device.
// What she found (14 December 2026): her right password, her right ten words and her recovery key file were all refused. Her
// words: "a sign-in/sign-out that entirely locks me out of my own is absolutely UNACCEPTABLE."
// Measured on 8.48 (modules/r197.js): the password, the ten words and the key file are all checked against one lock record, and
// pickRec() took the record written inside any sealed desk that arrived later whenever the two were made at different times, even
// when the arriving one was the older; it then wrote it over the newer one. So one older sealed desk left on the device (here: the
// computer app's copy on disk, kept from an earlier sign-in) turned away the right password, the right words and the right file.
// With "repro" the test only shows the fault on the page given (expected on 8.48); without it, it asks the whole of the fix.
// Invented people only. A stand-in of the computer apps' bridge (window.pywebview.api) keeps its disk in sessionStorage, so that it
// survives the page's reloads, and can be handed a desk to put in place before the next start ("__t850plant").
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const URL_ = process.argv[2], OUT = process.argv[3], REPRO = process.argv[4] === 'repro'; fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + String(typeof d === 'string' ? d : JSON.stringify(d)).slice(0, 900))); c ? pass++ : fail++; };
const NAME = 'Mira Okafor', PWA = 'first-lantern-harbour-41', PWB = 'second-quarry-meadow-73', MARK = 'DESK-MARK the herbarium of the second sign-in';
const SHELL = `(function(){var D={};try{D=JSON.parse(sessionStorage.getItem("__t850disk")||"{}");}catch(e){}
  try{var pl=sessionStorage.getItem("__t850plant");if(pl){D.desk=pl;sessionStorage.removeItem("__t850plant");}}catch(e){}
  function keep(){try{sessionStorage.setItem("__t850disk",JSON.stringify(D));}catch(e){}}keep();
  window.pywebview={api:{
    load_state:function(){return Promise.resolve(D.desk||null);},
    save_state:function(raw){D.desk=String(raw);keep();return Promise.resolve({ok:true});},
    big_put:function(id,text){D["big:"+id]=String(text);keep();return Promise.resolve({ok:true});},
    big_get:function(id){var t=D["big:"+id];return Promise.resolve(t==null?{ok:false}:{ok:true,text:t});},
    big_del:function(id){delete D["big:"+id];keep();return Promise.resolve({ok:true});},
    big_gc:function(){return Promise.resolve({ok:true});},
    desk_keep_text:function(){return Promise.resolve({ok:true});},
    device_info:function(){return Promise.resolve({});}}};
  window.__t850disk=function(){return D;};
  setTimeout(function(){try{window.dispatchEvent(new Event("pywebviewready"));}catch(e){}},0);})();`;
// the page's own store refusing the desk, as it does when the desk is larger than it holds (about 5 MB): set by "__t850full"
const FULL = `(function(){try{if(sessionStorage.getItem("__t850full")!=="1")return;var SP=Storage.prototype,o=SP.setItem;
  SP.setItem=function(k,v){if(this===window.localStorage&&String(k)==="ingenium_v4"){var e;try{e=new DOMException("The quota has been exceeded.","QuotaExceededError");}catch(_){e=new Error("QuotaExceededError");}throw e;}return o.apply(this,arguments);};}catch(e){}})();`;
const waitBoot = (p) => p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000 });
const doorUp = (p) => p.evaluate(() => { const d = document.querySelector('#ingLockDoor'); return !!(d && !d.hidden && d.querySelector('#ildPw')); });
const settle = async (p) => { for (let i = 0; i < 80; i++) { const n = await p.evaluate(() => (window.IngLock && window.IngLock._test.pending()) || 0); if (!n) break; await p.waitForTimeout(100); } await p.waitForTimeout(900); };
const lockRec = (p) => p.evaluate(() => { try { return JSON.parse(localStorage.getItem('ingenium_lock')); } catch (e) { return null; } });
async function openLockCard(p) {
  await p.evaluate(() => { go('settings'); if (window.IngRooms) IngRooms.open('settings', 'data'); if (window.IngSettingsParts) IngSettingsParts.show('data', 'lock'); });
  await p.waitForSelector('#ingLockCard', { timeout: 15000 });
}
async function protect(p, pwd, saveKey) {
  await openLockCard(p);
  await p.evaluate(() => [...document.querySelectorAll('#ingLockCard button')].find(b => /Protect this copy/.test(b.textContent)).click());
  await p.waitForSelector('#ingLockDoor #ildUser', { timeout: 8000 }); await p.fill('#ildUser', NAME); await p.fill('#ildP1', pwd); await p.fill('#ildP2', pwd); await p.click('#ingLockDoor form button[type=submit]');
  await p.waitForSelector('#ingLockDoor .ild-words', { timeout: 20000 });
  const words = await p.evaluate(() => [...document.querySelectorAll('#ingLockDoor .ild-words div')].map(d => d.textContent.replace(/^\d+/, '').trim()));
  await p.click('#ingLockDoor #ildWrote'); await p.waitForSelector('#ingLockDoor #ildW1', { timeout: 10000 });
  const asked = await p.evaluate(() => { const m = /word (\d+) and word (\d+)/.exec(document.querySelector('#ingLockDoor p').textContent); return [+m[1], +m[2]]; });
  await p.fill('#ildW1', words[asked[0] - 1]); await p.fill('#ildW2', words[asked[1] - 1]); await p.click('#ingLockDoor form button[type=submit]');
  await p.waitForFunction(() => /^Protected$/.test((document.querySelector('#ingLockDoor h2') || {}).textContent || ''), null, { timeout: 120000 });
  if (saveKey) { await p.click('#ingLockDoor #ildSaveKey'); await p.waitForFunction(() => !!window.__t850key, null, { timeout: 20000 }); await p.waitForTimeout(400); }
  await p.click('#ingLockDoor #ildDone'); await p.waitForTimeout(800); return words;
}
async function protectionOff(p, pwd) {
  await openLockCard(p);
  await p.evaluate(() => [...document.querySelectorAll('#ingLockCard button')].find(b => /Turn protection off/.test(b.textContent)).click());
  await p.waitForSelector('#ingLockDoor #ildPw', { timeout: 8000 }); await p.fill('#ingLockDoor #ildPw', pwd); await p.click('#ingLockDoor form button[type=submit]');
  await p.waitForFunction(() => /Protection is off/.test((document.querySelector('#ingLockDoor h2') || {}).textContent || ''), null, { timeout: 120000 });
  await p.click('#ingLockDoor #ildDone'); await p.waitForTimeout(800);
}
// the sign-in, with a password: the page's own answer, read from the door
async function signIn(p, pwd) {
  await p.fill('#ingLockDoor #ildPw', pwd); await p.click('#ingLockDoor #ildGo');
  const r = await p.waitForFunction(() => { const d = document.querySelector('#ingLockDoor'); if (window.__ingLocked === false && d && d.hidden) return { open: true };
    const e = d && d.querySelector('.ild-err'); const t = e && e.offsetParent !== null ? (e.textContent || '').trim() : ''; return t ? { open: false, said: t } : false; }, null, { timeout: 90000 });
  return r.jsonValue();
}
async function withWords(p, words) {
  await p.evaluate(() => document.querySelector('#ingLockDoor #ildForgot').click()); await p.waitForTimeout(400);
  // the list of ways back in: the ten words
  await p.evaluate(() => { const b = [...document.querySelectorAll('#ingLockDoor button')].find(x => /ten words|recovery words|recovery phrase/i.test(x.textContent)); if (b) b.click(); });
  await p.waitForSelector('#ingLockDoor #ildPhrase', { timeout: 8000 }); await p.fill('#ingLockDoor #ildPhrase', words.join(' ')); await p.click('#ingLockDoor #ildFg button[type=submit]');
  const r = await p.waitForFunction(() => { const d = document.querySelector('#ingLockDoor'); if (d && d.querySelector('#ildP1')) return { open: true };
    const e = d && d.querySelector('.ild-err'); const t = e && e.offsetParent !== null ? (e.textContent || '').trim() : ''; return t ? { open: false, said: t } : false; }, null, { timeout: 90000 });
  return r.jsonValue();
}
async function sceneDisk(b) {
  console.log('--- 1. an older sealed desk on the computer app\'s disk');
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); await ctx.addInitScript(SHELL); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL_); await waitBoot(p); await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); }); await p.waitForTimeout(600);
  // 1. a first sign-in (A), its desk sealed on the stand-in disk, kept aside
  const wordsA = await protect(p, PWA); await settle(p);
  const recA = await lockRec(p); const diskA = await p.evaluate(() => window.__t850disk().desk || null);
  ok(recA && recA.made && diskA && /^\{"ing":"locked"/.test(diskA), 'a first sign-in: its lock record is kept and its desk is sealed on the disk', { made: recA && recA.made, disk: diskA && diskA.slice(0, 30) });
  // 2. turned off, then a second sign-in (B) with a new password and new words; a mark written in the desk under B
  await protectionOff(p, PWA); await p.waitForTimeout(600);
  const wordsB = await protect(p, PWB); await settle(p);
  await p.evaluate((m) => { state.notes = state.notes || []; if (Array.isArray(state.notes)) state.notes.push({ id: 'n850', title: m, text: m, at: Date.now() }); saveState(); }, MARK); await settle(p);
  const recB = await lockRec(p);
  ok(recB && recB.made && recB.made !== recA.made, 'a second sign-in has a lock record of its own', { a: recA && recA.made, b: recB && recB.made });
  // 3. the first sign-in's sealed desk is left on the disk (as an older copy kept by the computer app would be), and Ingenium starts again
  await p.evaluate((d) => sessionStorage.setItem('__t850plant', d), diskA);
  await p.reload(); await waitBoot(p); await p.waitForTimeout(1500);
  ok(await doorUp(p), 'Ingenium starts again at its sign-in');
  const recNow = await lockRec(p);
  const kept = recNow && recNow.made === recB.made;
  if (REPRO) console.log('INFO the lock record in the store after the start is ' + (kept ? 'the second sign-in\'s (the newer)' : (recNow && recNow.made === recA.made ? 'the FIRST sign-in\'s (the older one took its place)' : 'neither')));
  else ok(kept || (recNow && recNow.made === recA.made), 'the store still holds a lock record after the start', recNow && recNow.made);
  // 4. (8.50) the earlier password: it is right for the earlier sign-in, so she is asked first, and nothing opens until she chooses
  if (!REPRO) {
    await p.fill('#ingLockDoor #ildPw', PWA); await p.click('#ingLockDoor #ildGo');
    const asked = await p.waitForFunction(() => { const d = document.querySelector('#ingLockDoor'); const h = d && d.querySelector('h2'); if (h && /A sign-in from before/.test(h.textContent)) return { asked: true, locked: window.__ingLocked === true };
      if (window.__ingLocked === false) return { asked: false, opened: true }; const e = d && d.querySelector('.ild-err'); const t = e && e.offsetParent !== null ? (e.textContent || '').trim() : ''; return t ? { asked: false, said: t } : false; }, null, { timeout: 90000 }).then(h => h.jsonValue());
    ok(asked.asked && asked.locked, 'the earlier password is not refused as wrong: she is asked whether to open the earlier desk, and nothing opens yet', asked);
    await p.evaluate(() => document.querySelector('#ingLockDoor #ildBack').click()); await p.waitForSelector('#ingLockDoor #ildPw', { timeout: 8000 });
  }
  // 5. her right password, the second one
  const rB = await signIn(p, PWB);
  if (REPRO) { console.log('INFO the second (right) password: ' + (rB.open ? 'opens' : 'REFUSED: ' + rB.said)); }
  ok(rB.open, 'the right password (the second sign-in\'s) opens Ingenium', rB);
  if (!rB.open) {
    // her right ten words, the second set
    const wB = await withWords(p, wordsB);
    if (REPRO) console.log('INFO the second (right) ten words: ' + (wB.open ? 'open' : 'REFUSED: ' + wB.said));
    ok(wB.open, 'the right ten words (the second set) open Ingenium', wB);
  } else {
    const mark = await p.evaluate((m) => JSON.stringify(state.notes || []).includes(m), MARK);
    ok(mark, 'and the desk opened is the newest one, with what was written under the second sign-in', mark);
    const recAfter = await lockRec(p);
    ok(recAfter && recAfter.made === recB.made, 'after the sign-in the store holds the second sign-in\'s record again', recAfter && recAfter.made);
  }
  await p.screenshot({ path: OUT + '/t850_door.png' });
  if (!REPRO) ok(errs.length === 0, 'no script errors on the page', errs.join(' | '));
  await ctx.close();
}
async function sceneStore(b) {
  console.log('--- 2. the page\'s own store refuses the desk, and an older sealed desk is left in it');
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); await ctx.addInitScript(SHELL); await ctx.addInitScript(FULL); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL_); await waitBoot(p); await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); }); await p.waitForTimeout(600);
  await protect(p, PWA); await settle(p);
  const recA = await lockRec(p); const lsA = await p.evaluate(() => localStorage.getItem('ingenium_v4'));
  ok(recA && lsA && /^\{"ing":"locked"/.test(lsA), 'a first sign-in: its desk is sealed in the page\'s store', lsA && lsA.slice(0, 30));
  await protectionOff(p, PWA); await p.waitForTimeout(600);
  const wordsB = await protect(p, PWB); await settle(p);
  const recB = await lockRec(p);
  // from here the page's store refuses the desk; what it held is the first sign-in's sealed desk
  await p.evaluate((d) => { localStorage.setItem('ingenium_v4', d); sessionStorage.setItem('__t850full', '1'); }, lsA);
  await p.reload(); await waitBoot(p); await p.waitForTimeout(1500);
  if (!(await doorUp(p))) { ok(false, 'Ingenium starts again at its sign-in (before the mark)'); await ctx.close(); return; }
  let r0 = await signIn(p, PWB);
  if (REPRO) console.log('INFO before the mark, the right password: ' + (r0.open ? 'opens' : 'REFUSED: ' + r0.said));
  if (!r0.open) { const w0 = await withWords(p, wordsB); if (REPRO) console.log('INFO before the mark, the right ten words: ' + (w0.open ? 'open' : 'REFUSED: ' + w0.said)); ok(false, 'the right password opens while the page\'s store refuses the desk', r0); await p.screenshot({ path: OUT + '/t850_store_door.png' }); await ctx.close(); return; }
  await p.evaluate((m) => { state.notes = state.notes || []; if (Array.isArray(state.notes)) state.notes.push({ id: 'n850b', title: m, text: m, at: Date.now() }); saveState(); }, MARK); await settle(p); await p.waitForTimeout(1200);
  const stale = await p.evaluate((d) => localStorage.getItem('ingenium_v4') === d, lsA);
  ok(stale, 'the page\'s store still holds the first sign-in\'s desk (it refused the newer one)', stale);
  await p.reload(); await waitBoot(p); await p.waitForTimeout(1500);
  ok(await doorUp(p), 'Ingenium starts again at its sign-in');
  const recNow = await lockRec(p); const kept = recNow && recNow.made === recB.made;
  if (REPRO) console.log('INFO the lock record in the store after the start is ' + (kept ? 'the second sign-in\'s (the newer)' : (recNow && recNow.made === recA.made ? 'the FIRST sign-in\'s (the older one took its place)' : 'neither')));
  const rB = await signIn(p, PWB);
  if (REPRO) console.log('INFO the second (right) password: ' + (rB.open ? 'opens' : 'REFUSED: ' + rB.said));
  ok(rB.open, 'the right password (the second sign-in\'s) opens Ingenium', rB);
  if (!rB.open) {
    await p.screenshot({ path: OUT + '/t850_store_door.png' });
    const wB = await withWords(p, wordsB);
    if (REPRO) console.log('INFO the second (right) ten words: ' + (wB.open ? 'open' : 'REFUSED: ' + wB.said));
    ok(wB.open, 'the right ten words (the second set) open Ingenium', wB);
  } else {
    const mark = await p.evaluate((m) => JSON.stringify(state.notes || []).includes(m), MARK);
    ok(mark, 'and the desk opened is the newest one, with what was written under the second sign-in', mark);
    const recAfter = await lockRec(p);
    ok(recAfter && recAfter.made === recB.made, 'after the sign-in the store holds the second sign-in\'s record again', recAfter && recAfter.made);
  }
  if (!REPRO) ok(errs.length === 0, 'no script errors on the page', errs.join(' | '));
  await ctx.close();
}
// 3. the computer app's copy on disk is the newest desk but sealed under the earlier sign-in (written by another window or another copy of
//    the app at another address, which still held the earlier lock): until 8.49 its record took the place of the newer one
async function sceneNewerDisk(b) {
  console.log('--- 3. the newest desk on the disk is sealed under the earlier sign-in');
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); await ctx.addInitScript(SHELL); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL_); await waitBoot(p); await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); }); await p.waitForTimeout(600);
  await protect(p, PWA); await settle(p);
  const recA = await lockRec(p); const diskA = await p.evaluate(() => window.__t850disk().desk || null);
  await protectionOff(p, PWA); await p.waitForTimeout(600);
  // the key file is saved with the second sign-in, as she did
  await p.evaluate(() => { window.saveFileNative = function (name, mime, bytes) { window.__t850key = { name: name, text: new TextDecoder().decode(bytes) }; return Promise.resolve(); }; });
  const wordsB = await protect(p, PWB, true); await settle(p);
  const keyFile = await p.evaluate(() => window.__t850key || null);
  ok(keyFile && /ingenium-key$/.test(keyFile.name), 'the second sign-in\'s recovery key file is saved', keyFile && keyFile.name);
  await p.evaluate((m) => { state.notes = state.notes || []; if (Array.isArray(state.notes)) state.notes.push({ id: 'n850c', title: m, text: m, at: Date.now() }); saveState(); }, MARK); await settle(p);
  const recB = await lockRec(p);
  // the earlier sign-in's desk, its saving time made the newest, on the disk
  const newer = diskA.replace(/"__deskAt":\d+/, '"__deskAt":' + (Date.now() + 60000));
  await p.evaluate((d) => sessionStorage.setItem('__t850plant', d), newer);
  await p.reload(); await waitBoot(p); await p.waitForTimeout(2500);
  ok(await doorUp(p), 'Ingenium starts again at its sign-in');
  const recNow = await lockRec(p); const kept = recNow && recNow.made === recB.made;
  if (REPRO) console.log('INFO the lock record in the store after the start is ' + (kept ? 'the second sign-in\'s (the newer)' : (recNow && recNow.made === recA.made ? 'the FIRST sign-in\'s (the older one took its place)' : 'neither')));
  else ok(kept, 'the store still holds the newer sign-in\'s record after the start', recNow && recNow.made);
  // Caps Lock is told
  if (!REPRO) {
    const caps = await p.evaluate(() => { const i = document.querySelector('#ingLockDoor #ildPw'); if (!i) return 'no field';
      i.dispatchEvent(new KeyboardEvent('keydown', { key: 'A', bubbles: true, modifierCapsLock: true })); const n = document.querySelector('#ingLockDoor .ild-caps'); const on = !!(n && !n.hidden && n.offsetParent);
      i.dispatchEvent(new KeyboardEvent('keyup', { key: 'A', bubbles: true, modifierCapsLock: false })); const off = !!(n && n.hidden); return on && off ? 'ok' : 'on ' + on + ' off ' + off; });
    ok(caps === 'ok', 'Caps Lock is told beside the password, and the note goes when it is off', caps);
  }
  // the key file: chosen with no filter
  await p.evaluate(() => document.querySelector('#ingLockDoor #ildForgot').click()); await p.waitForTimeout(300);
  await p.evaluate(() => { const b = document.querySelector('#ingLockDoor #ildWayFile'); if (b) b.click(); }); await p.waitForTimeout(300);
  const hasDrop = await p.evaluate(() => !!document.querySelector('#ingLockDoor #ildDrop'));
  if (REPRO) {
    const acc = await p.evaluate(() => { const b = document.querySelector('#ingLockDoor #ildPick'); if (!b) return 'no file way shown'; let a = null; const oc = HTMLInputElement.prototype.click; HTMLInputElement.prototype.click = function () { a = this.getAttribute('accept'); HTMLInputElement.prototype.click = oc; }; b.click(); return a; });
    console.log('INFO the key file picker filter on this page: ' + JSON.stringify(acc));
  } else {
    ok(hasDrop, 'the key file has its own place to choose or drop it');
    const [chooser] = await Promise.all([p.waitForEvent('filechooser', { timeout: 8000 }), p.click('#ingLockDoor #ildDrop')]);
    const acc = await chooser.element().getAttribute('accept');
    ok(!acc, 'the file picker shows every file (no filter that could grey the key file out)', acc);
    await chooser.setFiles({ name: keyFile.name, mimeType: 'application/octet-stream', buffer: Buffer.from(keyFile.text) });
    const rf = await p.waitForFunction(() => { const d = document.querySelector('#ingLockDoor'); if (d && d.querySelector('#ildP1')) return { open: true };
      const e = d && d.querySelector('.ild-err'); const t = e && e.offsetParent !== null ? (e.textContent || '').trim() : ''; return t ? { open: false, said: t } : false; }, null, { timeout: 90000 }).then(h => h.jsonValue());
    ok(rf.open, 'the second sign-in\'s key file opens Ingenium', rf);
    if (rf.open) {
      await p.fill('#ingLockDoor #ildP1', PWB); await p.fill('#ingLockDoor #ildP2', PWB); await p.click('#ingLockDoor form button[type=submit]');
      await p.waitForFunction(() => window.__ingLocked === false && (!document.querySelector('#ingLockDoor') || document.querySelector('#ingLockDoor').hidden), null, { timeout: 60000 });
      const mark = await p.evaluate((m) => JSON.stringify(state.notes || []).includes(m), MARK);
      ok(mark, 'and the desk opened is the newest of the second sign-in, with what was written under it', mark);
      const recAfter = await lockRec(p);
      ok(recAfter && recAfter.made === recB.made, 'after it the store holds the second sign-in\'s record', recAfter && recAfter.made);
      const aside = await p.evaluate(() => new Promise(res => { const rq = indexedDB.open('ingenium_desk', 1); rq.onsuccess = () => { const d = rq.result; const t = d.transaction('d', 'readonly'); const r = t.objectStore('d').getAllKeys(); r.onsuccess = () => { res(r.result.map(String)); d.close(); }; r.onerror = () => res([]); }; rq.onerror = () => res([]); }));
      ok(aside.some(k => /^desk\.sealed-/.test(k)), 'the newer desk sealed under the earlier sign-in is kept aside, not written over', aside);
    }
  }
  if (REPRO) {
    // back to the sign-in: her right password and right words
    await p.evaluate(() => { const b = [...document.querySelectorAll('#ingLockDoor button')].find(x => /Other ways back in|Back to the sign-in/.test(x.textContent)); if (b) b.click(); }); await p.waitForTimeout(300);
    await p.evaluate(() => { const b = [...document.querySelectorAll('#ingLockDoor button')].find(x => /Back to the sign-in/.test(x.textContent)); if (b) b.click(); }); await p.waitForTimeout(300);
    const rB = await signIn(p, PWB);
    console.log('INFO the second (right) password: ' + (rB.open ? 'opens' : 'REFUSED: ' + rB.said));
    if (!rB.open) { const wB = await withWords(p, wordsB); console.log('INFO the second (right) ten words: ' + (wB.open ? 'open' : 'REFUSED: ' + wB.said)); }
    await p.screenshot({ path: OUT + '/t850_newerdisk_door.png' });
  }
  if (!REPRO) ok(errs.length === 0, 'no script errors on the page', errs.join(' | '));
  await ctx.close();
}
// 4. the ten words: a word in its British spelling is taken; a word not on the list is named by its number; the password, once more
async function sceneWords(b) {
  console.log('--- 4. the ten words, and the password again');
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); await ctx.addInitScript(SHELL); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL_); await waitBoot(p); await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); }); await p.waitForTimeout(600);
  const words = await protect(p, PWA); await settle(p);
  await p.evaluate((m) => { state.notes = state.notes || []; if (Array.isArray(state.notes)) state.notes.push({ id: 'n850d', title: m, text: m, at: Date.now() }); saveState(); }, MARK); await settle(p);
  await p.reload(); await waitBoot(p); await p.waitForTimeout(1500);
  ok(await doorUp(p), 'Ingenium starts at its sign-in');
  const wrong = await signIn(p, PWA + 'x');
  ok(!wrong.open && /does not open this copy/.test(wrong.said || ''), 'a wrong password is refused, and nothing changes', wrong);
  // a misspelt word, named
  const bad = words.slice(); bad[3] = bad[3].slice(0, -1) + (bad[3].slice(-1) === 'q' ? 'z' : 'q');
  const r1 = await withWords(p, bad);
  ok(!r1.open && /Word 4/.test(r1.said || ''), 'a word not on the list is named by its number', r1);
  // in capitals, with commas and numbers between them, as written on paper
  await p.fill('#ingLockDoor #ildPhrase', words.map((w, i) => (i + 1) + '. ' + w.toUpperCase()).join(', ')); await p.click('#ingLockDoor #ildFg button[type=submit]');
  const r2 = await p.waitForFunction(() => { const d = document.querySelector('#ingLockDoor'); if (d && d.querySelector('#ildP1')) return { open: true };
    const e = d && d.querySelector('.ild-err'); const t = e && e.offsetParent !== null ? (e.textContent || '').trim() : ''; return t && !/Word 4/.test(t) ? { open: false, said: t } : false; }, null, { timeout: 90000 }).then(h => h.jsonValue());
  ok(r2.open, 'the right words open it, written in capitals with numbers and commas between them', r2);
  if (r2.open) {
    await p.fill('#ingLockDoor #ildP1', PWB); await p.fill('#ingLockDoor #ildP2', PWB); await p.click('#ingLockDoor form button[type=submit]');
    await p.waitForFunction(() => window.__ingLocked === false && (!document.querySelector('#ingLockDoor') || document.querySelector('#ingLockDoor').hidden), null, { timeout: 60000 });
    ok(await p.evaluate((m) => JSON.stringify(state.notes || []).includes(m), MARK), 'and the desk is all there');
    await settle(p); await p.reload(); await waitBoot(p); await p.waitForTimeout(1500);
    const rN = await signIn(p, PWB);
    ok(rN.open, 'the new password chosen after the words opens it next time', rN);
  }
  ok(errs.length === 0, 'no script errors on the page', errs.join(' | '));
  await ctx.close();
}
// 5. the key file pasted as text, and dropped on the card
async function scenePaste(b) {
  console.log('--- 5. the key file pasted, and dropped');
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); await ctx.addInitScript(SHELL); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL_); await waitBoot(p); await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); }); await p.waitForTimeout(600);
  await p.evaluate(() => { window.saveFileNative = function (name, mime, bytes) { window.__t850key = { name: name, text: new TextDecoder().decode(bytes) }; return Promise.resolve(); }; });
  await protect(p, PWA, true); await settle(p);
  const keyFile = await p.evaluate(() => window.__t850key || null);
  await p.evaluate((m) => { state.notes = state.notes || []; if (Array.isArray(state.notes)) state.notes.push({ id: 'n850e', title: m, text: m, at: Date.now() }); saveState(); }, MARK); await settle(p);
  const toFile = async () => { await p.evaluate(() => document.querySelector('#ingLockDoor #ildForgot').click()); await p.waitForTimeout(300);
    await p.evaluate(() => document.querySelector('#ingLockDoor #ildWayFile').click()); await p.waitForSelector('#ingLockDoor #ildDrop', { timeout: 8000 }); };
  const opened = () => p.waitForFunction(() => { const d = document.querySelector('#ingLockDoor'); if (d && d.querySelector('#ildP1')) return { open: true };
    const e = d && d.querySelector('.ild-err'); const t = e && e.offsetParent !== null ? (e.textContent || '').trim() : ''; return t ? { open: false, said: t } : false; }, null, { timeout: 90000 }).then(h => h.jsonValue());
  const newPw = async (pwd) => { await p.fill('#ingLockDoor #ildP1', pwd); await p.fill('#ingLockDoor #ildP2', pwd); await p.click('#ingLockDoor form button[type=submit]');
    await p.waitForFunction(() => window.__ingLocked === false && (!document.querySelector('#ingLockDoor') || document.querySelector('#ingLockDoor').hidden), null, { timeout: 60000 }); };
  // pasted, with the stray space and line breaks a copy from a text editor brings
  await p.reload(); await waitBoot(p); await p.waitForTimeout(1500); await toFile();
  await p.evaluate(() => { const d = document.querySelector('#ingLockDoor details.ild-paste'); if (d) d.open = true; });
  await p.fill('#ingLockDoor #ildKeyText', '\n  ' + keyFile.text + '\n\n'); await p.click('#ingLockDoor #ildPasteGo');
  const r1 = await opened(); ok(r1.open, 'the key file\'s text, pasted, opens Ingenium', r1);
  if (r1.open) { await newPw(PWB); ok(await p.evaluate((m) => JSON.stringify(state.notes || []).includes(m), MARK), 'and the desk is all there'); await settle(p); }
  // a file that is not a key file is named as such
  await p.reload(); await waitBoot(p); await p.waitForTimeout(1500); await toFile();
  const notKey = await p.evaluate(() => { const dt = new DataTransfer(); dt.items.add(new File(['{"hello":"a note, not a key"}'], 'notes.txt', { type: 'text/plain' }));
    const t = document.querySelector('#ingLockDoor #ildDrop'); t.dispatchEvent(new DragEvent('dragover', { bubbles: true, cancelable: true, dataTransfer: dt })); t.dispatchEvent(new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer: dt })); return true; });
  const r2 = await opened(); ok(!r2.open && /not a recovery key file/.test(r2.said || ''), 'a file that is not a key file is named as such, and nothing changes', r2);
  // dropped on the card
  await p.evaluate((k) => { const dt = new DataTransfer(); dt.items.add(new File([k.text], k.name, { type: '' }));
    const t = document.querySelector('#ingLockDoor #ildDrop'); t.dispatchEvent(new DragEvent('dragover', { bubbles: true, cancelable: true, dataTransfer: dt })); t.dispatchEvent(new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer: dt })); }, keyFile);
  const r3 = await p.waitForFunction(() => { const d = document.querySelector('#ingLockDoor'); if (d && d.querySelector('#ildP1')) return { open: true };
    const e = d && d.querySelector('.ild-err'); const t = e && e.offsetParent !== null ? (e.textContent || '').trim() : ''; return t && !/not a recovery key file/.test(t) ? { open: false, said: t } : false; }, null, { timeout: 90000 }).then(h => h.jsonValue());
  ok(r3.open, 'the key file, dropped on the card, opens Ingenium', r3);
  if (r3.open) { await newPw(PWA); ok(await p.evaluate((m) => JSON.stringify(state.notes || []).includes(m), MARK), 'and the desk is all there'); }
  ok(errs.length === 0, 'no script errors on the page', errs.join(' | '));
  await ctx.close();
}
(async () => {
  const b = await pw.chromium.launch();
  const only = process.env.T850_ONLY || '';
  if (!only || only === 'disk') await sceneDisk(b);
  if (!only || only === 'store') await sceneStore(b);
  if (!only || only === 'newer') await sceneNewerDisk(b);
  if ((!only || only === 'words') && !REPRO) await sceneWords(b);
  if ((!only || only === 'paste') && !REPRO) await scenePaste(b);
  await b.close();
  console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.error('ERR', e); process.exit(2); });
