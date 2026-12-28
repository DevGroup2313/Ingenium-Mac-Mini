// node rig/t_836_apps.js <master page url> <outdir>
// 8.36: every app Ingenium carries, at its latest build, kept in the app library on first start and listed wherever her apps are
// listed, Phaistos and Lares (first called Nexus) among them. Her words (6 December 2026): "The apps still have not been updated inside of Ingenium even
// though I have made this request numerous times and Phaistos and Nexus are still missing from the apps list inside of the app".
// The versions are read from the build's own record (apps/builtin/builtin.json), so the test follows the next build of each app.
const pw = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const URL_ = process.argv[2], OUT = process.argv[3] || '/tmp/t836';
fs.mkdirSync(OUT, { recursive: true });
const BI = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'build', 'apps', 'builtin', 'builtin.json'), 'utf8'));
const KEYS = Object.keys(BI);
const NAMES = { cd: 'Carpe Diem', forge: 'The Forge', inkwell: 'Inkwell', lakay: 'Lakay', clavis: 'Clavis', phaistos: 'Phaistos', nexus: 'Lares' };
let pass = 0, fail = 0;
const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (d !== undefined ? '  ' + String(d).slice(0, 400) : '')); c ? pass++ : fail++; };
(async () => {
  const b = await pw.chromium.launch({ args: ['--js-flags=--max-old-space-size=6144'] });
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL_, { timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000 });
  await p.evaluate(() => { const b = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (b) b.click(); });

  // 1. the page names each app, Phaistos and Lares among them, and carries each one
  const named = await p.evaluate(() => ({ keys: LIB_KEYS.slice(), names: Object.assign({}, LIB_NAMES), ed: ING_EDITION,
    blocks: [...document.querySelectorAll('script[id^="ing-builtin-"]')].map(e => e.id.replace('ing-builtin-', '')),
    meta: Object.fromEntries(Object.entries(IngBuiltin.meta).map(([k, v]) => [k, v.version])) }));
  ok(named.ed === 'master', 'the master edition', named.ed);
  ok(['phaistos', 'nexus'].every(k => named.keys.includes(k)) && named.names.phaistos === 'Phaistos' && named.names.nexus === 'Lares',
    'the app library names Phaistos and Lares', JSON.stringify(named.keys));
  ok(KEYS.every(k => named.blocks.includes(k)), 'the page carries every app of builtin.json', JSON.stringify(named.blocks));
  ok(KEYS.every(k => named.meta[k] === BI[k].version), 'each at the build builtin.json names', JSON.stringify(named.meta));

  // 2. on its own, soon after it opens, every app is unpacked, checked and kept
  await p.waitForFunction(() => window.__ingBuiltin && window.__ingBuiltin.states, null, { timeout: 900000 });
  const st = await p.evaluate(() => ({ st: window.__ingBuiltin.states, ms: window.__ingBuiltin.ms,
    apps: Object.fromEntries(Object.entries(libState().apps).map(([k, m]) => [k, { v: m.version, src: m.source, sha: m.sha256 }])) }));
  ok(KEYS.every(k => /^(kept|same|kept again)$/.test(st.st[k])), 'each app is kept on first start', JSON.stringify(st.st) + ' in ' + st.ms + ' ms');
  ok(KEYS.every(k => st.apps[k] && st.apps[k].v === BI[k].version && st.apps[k].sha === BI[k].sha256),
    'the library holds each at its version, with its fingerprint', JSON.stringify(Object.fromEntries(KEYS.map(k => [k, st.apps[k] && st.apps[k].v]))));

  // 3. listed wherever her apps are listed
  const lists = await p.evaluate(() => {
    const card = document.createElement('div'); card.innerHTML = typeof libCardHtml === 'function' ? libCardHtml() : '';
    return { libKeys: typeof libKeys === 'function' ? libKeys() : null, apps: typeof libApps === 'function' ? libApps().map(m => m.key) : null,
      card: card.textContent, names: ['phaistos', 'nexus'].map(k => libName(k)),
      folders: window.IngCarriedFolders ? IngCarriedFolders.carried().map(a => a.key) : null };
  });
  ok(['phaistos', 'nexus'].every(k => lists.libKeys.includes(k) && lists.apps.includes(k)), 'the library lists Phaistos and Lares', JSON.stringify(lists.apps));
  ok(KEYS.every(k => lists.apps.includes(k)), 'the library lists every app it carries', JSON.stringify(lists.apps));
  ok(/Phaistos/.test(lists.card) && /Lares/.test(lists.card), 'the Your apps card shows both', lists.card.slice(0, 300));
  ok(lists.names[0] === 'Phaistos' && lists.names[1] === 'Lares', 'each by its own name', JSON.stringify(lists.names));
  ok(lists.folders && ['phaistos', 'nexus'].every(k => lists.folders.includes(k)), 'Ingenia makes a folder for each', JSON.stringify(lists.folders));
  for (const [pg, sel] of [['lector', '#page-lector'], ['fabrica', '#page-fabrica']]) {
    await p.evaluate(x => { try { go(x); } catch (e) {} }, pg);
    await p.waitForTimeout(2500);
    // Fabrica's own list holds the repositories kept in it; the app library's apps are offered under Bring one in
    if (pg === 'fabrica') await p.evaluate(() => { const b = [...document.querySelectorAll('#page-fabrica button')].find(x => /Bring one in/.test(x.textContent) && x.offsetParent); if (b) b.click(); });
    await p.waitForTimeout(1200);
    const txt = await p.evaluate(s => { const e = document.querySelector(s); return (e ? e.innerText : '') + '\n' + [...document.querySelectorAll('.f-sheet, [role="dialog"]')].map(d => d.innerText).join('\n'); }, sel);
    ok(/Phaistos/.test(txt) && /Lares/.test(txt), pg + ' lists Phaistos and Lares', (txt.match(/(Phaistos|Lares)[^\n]{0,40}/g) || []).slice(0, 4).join(' | '));
    await p.screenshot({ path: path.join(OUT, pg + '.png') });
    await p.keyboard.press('Escape');
  }

  // 4. their logos: their own, by day and by night, flat and in 3D
  const logos = await p.evaluate(() => {
    const r = {};
    for (const k of ['phaistos', 'nexus']) {
      const nm = LIB_NAMES[k], e = IngAppLogo.el(nm, 48);
      r[k] = { key: IngAppLogo.key(nm), tag: e.tagName, which: e.getAttribute('data-applogo'), day: !!(ING_SEALS[k] && ING_SEALS[k].b64),
        night: !!(ING_SEALS[k + 'N'] && ING_SEALS[k + 'N'].b64), src: (e.src || '').slice(0, 22), layers: !!(window.LX7_LAYERS && LX7_LAYERS[k] && LX7_LAYERS[k + 'N']) };
    }
    return r;
  });
  ok(['phaistos', 'nexus'].every(k => logos[k].key === k && logos[k].tag === 'IMG' && logos[k].which === k && logos[k].day && logos[k].night && logos[k].src === 'data:image/png;base64,'),
    'each wears its own logo, by day and by night', JSON.stringify(logos));
  ok(['phaistos', 'nexus'].every(k => logos[k].layers), 'Ingenia and Lector stand each logo in 3D', JSON.stringify(logos));

  // 5. a page of either added by hand is known by name and its version read
  const det = await p.evaluate(() => Promise.all(['phaistos', 'nexus'].map(k => libText(k).then(t => ({ k, det: libDetect(t), v: libVersionOf(k, t), want: IngBuiltin.meta[k].version })))));
  ok(det.every(d => d.det === d.k && d.v === d.want), 'each page read back whole is known by name, with its version', JSON.stringify(det));
  const self = await p.evaluate(() => libDetect(document.documentElement.outerHTML.slice(0, 600000)));
  ok(self !== 'phaistos' && self !== 'nexus', 'this page is never taken for either', self);

  ok(!errs.length, 'no page errors', errs.join(' | '));
  console.log('\n' + pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
