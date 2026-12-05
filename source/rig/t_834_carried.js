// node rig/t_834_carried.js <page url> [--parts]
// 8.34: the apps Ingenium carries live beside its page, each in a file of its own (build/carried.py: carried-<id>.txt, or its parts),
// and the page keeps each block empty, naming its file. Her words: "I want more space added to Ingenium's page, there should be no
// limits." The page must open without them, the library must keep every app of hers from them on first start, checked
// against its size and fingerprint, each block must be let go once its app is kept (so a page carrying many apps holds none of them in
// memory), a block kept in parts must arrive whole, and a demonstration the Offline Project needs must arrive whole when it is wanted.
const pw = require('/opt/node-tools/node_modules/playwright');
const URL = process.argv[2], PARTS = process.argv.includes('--parts');
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
(async () => {
  const b = await pw.chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1440, height: 950 } })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  const got = []; p.on('request', r => { const u = r.url(); if (/carried-[^/]+\.txt$/.test(u)) got.push(u.split('/').pop()); });
  await p.goto(URL, { waitUntil: 'commit' });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  const early = await p.evaluate(() => [...document.querySelectorAll('script[data-defer]')].filter(e => /^carried-/.test(e.getAttribute('data-defer')))
    .map(e => ({ id: e.id, src: e.getAttribute('data-defer'), side: e.getAttribute('data-side'), bytes: +e.getAttribute('data-defer-bytes'), len: e.textContent.length })));
  console.log('carried blocks named in the page:', early.map(x => x.id + ' -> ' + x.src).join('; '));
  ok(early.length >= 5 && early.every(x => x.len === 0 && x.side === x.src && x.bytes > 1024), 'the page opens with every carried block empty, naming its file', JSON.stringify(early.slice(0, 3)));
  if (PARTS) ok(early.some(x => x.src.split(/\s+/).length > 1), 'a block too long for one file is named in parts', JSON.stringify(early.map(x => x.src)));
  await p.evaluate(() => { const b = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (b) b.click(); });
  await p.waitForFunction(() => window.__ingBuiltin && window.__ingBuiltin.states, null, { timeout: 600000 });
  const st = await p.evaluate(() => window.__ingBuiltin.states);
  const apps = early.filter(x => /^ing-builtin-/.test(x.id)).map(x => x.id.slice(12));
  console.log('the library on first start:', JSON.stringify(st));
  ok(apps.length >= 5 && apps.every(k => /^(kept|same|kept again)$/.test(st[k] || '')), 'the library keeps every carried app of hers from the files beside the page', apps.map(k => k + ':' + st[k]).join(', '));
  const kept = await p.evaluate(ks => ks.map(k => { const m = libState().apps[k] || {}; return { k, ref: !!m.ref, size: m.size, sha: (m.sha256 || '').slice(0, 12), v: m.version }; }), apps);
  ok(kept.every(x => x.ref && x.size > 1e5 && x.sha.length === 12), 'each is kept with its size and fingerprint', JSON.stringify(kept));
  const after = await p.evaluate(ks => ks.map(k => { const e = document.getElementById('ing-builtin-' + k); return { k, len: e ? e.textContent.length : -1, defer: e ? e.getAttribute('data-defer') : null }; }), apps);
  ok(after.every(x => x.len === 0 && x.defer), 'each block is let go once its app is kept, and names its file again', JSON.stringify(after));
  const demo = await p.evaluate(() => { const e = document.getElementById('ing-demo-cd'); if (!e) return 'none'; const want = +e.getAttribute('data-defer-bytes');
    return ingFill('ing-demo-cd').then(x => ({ len: x.textContent.length, want }), er => ({ err: String(er) })); });
  ok(demo === 'none' || (demo.len > 1e6 && demo.len === demo.want), "the Offline Project's demonstration arrives whole when it is wanted", JSON.stringify(demo));
  const twice = got.filter((u, i) => got.indexOf(u) !== i);
  ok(!twice.length, 'no carried file is fetched twice in one opening', twice.join(', '));
  ok(!errs.length, 'no errors', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
