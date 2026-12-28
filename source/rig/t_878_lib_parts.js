// node rig/t_878_lib_parts.js <page url> [--inject <library block .js>] [--carried]
// 8.78: an app over 96 MB is kept in the library's store in parts. A browser built on Chromium refuses one stored value over
// 133,169,152 bytes, and Phaistos's page is some 147 MB, so where no computer app's bridge takes it to the disk (the Android and Fire
// tablet apps, and this test's plain Chromium) the library could not keep it. This checks, in plain Chromium:
//   - that the browser still refuses one value of 130 MB (so the parts answer a real limit, and this test would notice if it went);
//   - a small page kept as one record, as before, read back the same;
//   - a page of 110 MB, with characters of two, three and four bytes across the places it is cut, kept as parts of 16 MB and a short
//     record naming them, counted once in the store, read back byte for byte and as the same text, and taken out with all its parts;
//   - the same name kept small, then large, then small: no part is left behind by the record that replaces it;
//   - with a lock (a stand-in that marks each record with the name it is sealed under), each part sealed under its own name and the
//     page read back whole through the lock;
//   - the storage card's clean-up (r142): parts never listed alone; a page in parts that nothing names listed once with its parts'
//     bytes, and parts whose page record never came listed once under the page's name; both freed with every part;
//   - with --carried: the door opened, the library keeps every app the page carries, Phaistos among them, in parts, and reads it back
//     with the fingerprint it was kept with.
// --inject runs the given block (the library's code as build_page.py writes it) over the page first: for trying the change on a page
// built before it.
const pw = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
const URL = process.argv[2], CARRIED = process.argv.includes('--carried');
const ji = process.argv.indexOf('--inject'), INJECT = ji > 0 ? fs.readFileSync(process.argv[ji + 1], 'utf8') : null;
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
(async () => {
  const b = await pw.chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1440, height: 950 } })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(URL, { waitUntil: 'commit' });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  if (INJECT) await p.evaluate(code => { (0, eval)(code); }, INJECT);
  const have = await p.evaluate(() => ['libStore', 'libBytes', 'libPartsInfo', 'libPartsText', 'libPartKey', 'libPartsRange'].filter(n => typeof window[n] !== 'function'));
  ok(!have.length, 'the library has its parts helpers', 'missing: ' + have.join(', '));
  if (have.length) { console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(1); }

  // helpers in the page
  await p.evaluate(() => {
    window.__t = {
      id(ageDays) { const t = Date.now() - (ageDays || 0) * 86400000; return 'big_' + t.toString(36) + Math.random().toString(36).slice(2, 8).padEnd(6, 'q'); },
      keys(id) { return libTx('readonly', s => s.getAllKeys(IDBKeyRange.bound(id, id + '\uffff'))).then(k => (k || []).filter(x => x === id || x.indexOf(id + '#part-') === 0)); },
      raw(k) { return libTx('readonly', s => s.get(k)); },
      sha(u8) { return crypto.subtle.digest('SHA-256', u8).then(h => [...new Uint8Array(h)].map(x => x.toString(16).padStart(2, '0')).join('')); },
      // mb MiB of text in UTF-8: a unit of 12 code units and 18 bytes (characters of one, two, three and four bytes), cut on a whole unit
      text(mb) { const unit = 'abc\u03a6d\u00e9\ud83d\ude00xyz\u20ac', want = Math.ceil(mb * 1048576 / 18) * 12; let s = unit; while (s.length < want) s += s; return s.slice(0, want); },
      wait(ms) { return new Promise(r => setTimeout(r, ms)); }
    };
  });

  // 1. the limit this answers
  const lim = await p.evaluate(() => new Promise(res => { const rq = indexedDB.open('t878_limit', 1); rq.onupgradeneeded = () => rq.result.createObjectStore('s');
    rq.onsuccess = () => { const d = rq.result, t = d.transaction('s', 'readwrite'); t.objectStore('s').put(new Uint8Array(130 * 1048576), 'k');
      t.oncomplete = () => { d.close(); indexedDB.deleteDatabase('t878_limit'); res('kept'); }; t.onabort = () => { const m = t.error && t.error.message; d.close(); indexedDB.deleteDatabase('t878_limit'); res('refused: ' + m); }; };
    rq.onerror = () => res('no store'); }));
  console.log('one value of 130 MB:', lim);
  ok(/^refused/.test(lim), 'the browser refuses one stored value of 130 MB (the limit the parts answer)', lim);

  // 2. a small page: one record, as before
  const small = await p.evaluate(async () => { const T = __t, id = T.id(), text = '<!doctype html><p>' + T.text(1); const u8 = new TextEncoder().encode(text);
    const r = await libPut(id, u8, text); const keys = await T.keys(id); const back = await libBytes(id); const same = (await T.sha(back)) === (await T.sha(u8));
    libDel(id); await T.wait(300); const left = await T.keys(id); return { r, keys: keys.length, parts: keys.filter(k => k !== id).length, same, left: left.length, bytes: u8.length }; });
  ok(small.r === true && small.keys === 1 && small.parts === 0 && small.same && small.left === 0, 'a small page is kept as one record, read back the same, and taken out', JSON.stringify(small));

  // 3. a page of 110 MB: parts and the record naming them
  const big = await p.evaluate(async () => { const T = __t, id = T.id(), text = '<!doctype html><p>' + T.text(110); const u8 = new TextEncoder().encode(text), want = await T.sha(u8);
    const r = await libPut(id, u8.slice(), () => text); const keys = await T.keys(id); const n = await libTx('readonly', s => s.count(id));
    const info = libPartsInfo(await T.raw(id)); const back = await libBytes(id); const got = back ? await T.sha(back) : null;
    libState().apps.__t878 = { ref: id }; const t2 = await libText('__t878'); delete libState().apps.__t878;
    const cut = []; for (let i = 1; i < keys.length - 1; i++) { const q = await T.raw(libPartKey(id, i)); if (q && q[0] >= 0x80 && q[0] < 0xc0) cut.push(i); }
    libDel(id); await T.wait(500); const left = await T.keys(id);
    return { bytes: u8.length, r, records: keys.length, counted: n, info, same: got === want, text: t2 === text, cutInChar: cut.length, left: left.length }; });
  console.log('110 MB page:', JSON.stringify(big));
  const wantParts = Math.ceil(big.bytes / 16777216);
  ok(big.r === true && big.info && big.info.n === wantParts && big.info.size === big.bytes && big.records === wantParts + 1, 'a page of 110 MB is kept as parts of 16 MB and one record that names them', JSON.stringify(big));
  ok(big.counted === 1, 'the store counts it once, under its own name (the count the library checks)', JSON.stringify(big));
  ok(big.same && big.text, 'it is read back byte for byte, and as the same text', JSON.stringify(big));
  ok(big.cutInChar > 0, 'some parts begin inside a character, so joining before reading is what keeps the text whole', JSON.stringify(big));
  ok(big.left === 0, 'taken out, it goes with every part', JSON.stringify(big));

  // 4. the same name: small, large, small
  const swap = await p.evaluate(async () => { const T = __t, id = T.id(); const s1 = new TextEncoder().encode('<p>small one'), L = new TextEncoder().encode('<p>' + T.text(100)), s2 = new TextEncoder().encode('<p>small two');
    await libPut(id, s1, () => ''); const a = (await T.keys(id)).length; await libPut(id, L, () => ''); const b = (await T.keys(id)).length;
    await libPut(id, s2, () => ''); const c = (await T.keys(id)).length; const back = new TextDecoder().decode(await libBytes(id)); libDel(id); await T.wait(300);
    return { a, b, c, back, left: (await T.keys(id)).length, parts: Math.ceil(L.length / 16777216) }; });
  ok(swap.a === 1 && swap.b === swap.parts + 1 && swap.c === 1 && swap.back === '<p>small two' && swap.left === 0, 'one name kept small, then large, then small leaves no part behind', JSON.stringify(swap));

  // 5. with a lock: each part sealed under its own name
  const lock = await p.evaluate(async () => { const T = __t, id = T.id(), real = window.IngLock, names = [];
    const flip = u => { const o = new Uint8Array(u.length); for (let i = 0; i < u.length; i++) o[i] = u[i] ^ 0x5a; return o; };
    window.IngLock = Object.assign({}, real || {}, {
      sealFor: (db, sn, k, v) => { names.push(k); return Promise.resolve({ ing: 'sealed', v: 2, iv: k, ct: flip(v) }); },
      isRecEnv: v => !!(v && v.ing === 'sealed' && v.v === 2), openRec: (db, sn, v) => Promise.resolve(flip(v.ct)) });
    try { const text = '<p>' + T.text(100), u8 = new TextEncoder().encode(text), want = await T.sha(u8);
      await libPut(id, u8, () => text); const keys = await T.keys(id); const raws = await Promise.all(keys.map(k => T.raw(k)));
      const bound = raws.every((v, i) => v && v.ing === 'sealed' && v.iv === keys[i]); const back = await libBytes(id); const same = back && (await T.sha(back)) === want;
      libDel(id); await T.wait(300); return { records: keys.length, sealed: names.filter(k => k === id || k.indexOf(id + '#part-') === 0).length, bound, same, left: (await T.keys(id)).length };
    } finally { window.IngLock = real; } });
  ok(lock.records > 2 && lock.sealed === lock.records && lock.bound && lock.same && lock.left === 0, 'with the lock on, each part and the record naming them are sealed under their own names, and the page reads back whole', JSON.stringify(lock));

  // 6. the storage card's clean-up (r142)
  const r142 = await p.evaluate(async () => { const T = __t; if (!window.IngStore || typeof IngStore.plan !== 'function') return { none: true };
    const live = T.id(3), orphan = T.id(3), lone = T.id(3); const L = new TextEncoder().encode('<p>' + T.text(100));
    await libStore(orphan, L); await libStore(live, L); libState().apps.__t878live = { ref: live };
    await libTx('readwrite', s => { s.put(new Uint8Array(1000), libPartKey(lone, 0)); s.put(new Uint8Array(2000), libPartKey(lone, 1)); });
    const plan = await IngStore.plan(); const lib = plan.items.filter(x => x.kind === 'orphan-lib');
    const mine = lib.filter(x => [orphan, lone, live].includes(x.id)), parts = lib.filter(x => String(x.id).indexOf('#part-') > 0);
    const o = mine.find(x => x.id === orphan), l = mine.find(x => x.id === lone), v = mine.find(x => x.id === live);
    await IngStore.clean({ items: mine }, 'clean'); await T.wait(400);
    const after = { orphan: (await T.keys(orphan)).length, lone: (await T.keys(lone)).length, live: (await T.keys(live)).length };
    libDel(live); delete libState().apps.__t878live; await T.wait(300);
    return { listed: mine.length, parts: parts.length, orphanBytes: o ? o.bytes : 0, loneBytes: l ? l.bytes : 0, liveListed: !!v, after, size: L.length }; });
  console.log('clean-up:', JSON.stringify(r142));
  if (r142.none) ok(false, 'the storage card (IngStore) is on the page', 'IngStore missing');
  else {
    ok(r142.parts === 0, 'the clean-up never lists a part on its own', JSON.stringify(r142));
    ok(!r142.liveListed && r142.listed === 2, 'a page in parts that nothing names, and parts whose page never came, are each listed once; a page the library names is not', JSON.stringify(r142));
    ok(r142.orphanBytes >= r142.size && r142.orphanBytes < r142.size + 65536 && r142.loneBytes >= 3000 && r142.loneBytes < 4096, "each is listed with its parts' bytes", JSON.stringify(r142));
    ok(r142.after.orphan === 0 && r142.after.lone === 0 && r142.after.live > 1, 'freeing them takes every part, and leaves the page the library names', JSON.stringify(r142.after));
  }

  // 7. the carried apps, Phaistos among them, kept on first start
  if (CARRIED) {
    await p.evaluate(() => { const b = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (b) b.click(); });
    await p.waitForFunction(() => window.__ingBuiltin && window.__ingBuiltin.states, null, { timeout: 900000 });
    const st = await p.evaluate(() => window.__ingBuiltin.states);
    console.log('the library on first start:', JSON.stringify(st));
    ok(Object.keys(st).length >= 5 && Object.keys(st).every(k => /^(kept|same|kept again)$/.test(st[k] || '')), 'the library keeps every app the page carries', JSON.stringify(st));
    const ph = await p.evaluate(async () => { const m = libState().apps.phaistos; if (!m || !m.ref) return { none: true };
      const info = libPartsInfo(await __t.raw(m.ref)); const t = await libText('phaistos'); const u = t ? new TextEncoder().encode(t) : null;
      return { size: m.size, sha: m.sha256, parts: info ? info.n : 0, got: u ? u.length : 0, gotSha: u ? await __t.sha(u) : null }; });
    console.log('Phaistos in the library:', JSON.stringify(Object.assign({}, ph, { sha: (ph.sha || '').slice(0, 16), gotSha: (ph.gotSha || '').slice(0, 16) })));
    ok(!ph.none && ph.parts >= 2 && ph.got === ph.size && ph.gotSha === ph.sha, 'Phaistos is kept in parts and read back with the size and fingerprint it was kept with', JSON.stringify(ph));
  }
  ok(!errs.length, 'no errors', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
