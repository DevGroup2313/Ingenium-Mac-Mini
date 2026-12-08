// node rig/t_840_lector_crest.js <page url>
// 8.39: in Lector, the Offline Project's apps in a set stand under their one crest, and any other app of the set stands beside it with its
// own logo (modules/r108.js, r140.js, r107.js). Her words (7 December 2026): "I am still having some issues with the Lector page. It still
// stacks up my apps together with their individual logos instead of the unified "The Offline Project" shield logo."
// With all eight apps kept on the device (records made up for the test, nothing of hers), checked for two sets:
//   all four with Clavis and Nexus: the master crest, Clavis and Nexus beside it, "The Offline Project, Clavis and Nexus";
//   three of the four with Phaistos: the shield of three, Phaistos beside it;
// on the brief and on every document's mark (the documents that carry a logo; the others keep none), never the four (or three) logos
// one beside another; and the page raises no error.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2];
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (typeof info === 'string' ? info : JSON.stringify(info)))); }
const EIGHT = ['cd', 'forge', 'ingenium', 'inkwell', 'lakay', 'clavis', 'phaistos', 'nexus'];
(async () => {
  const b = await pw.chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(1200);
  await p.evaluate((EIGHT) => {
    const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {}
    const A = libState().apps;
    EIGHT.forEach(k => { if (!A[k] || !A[k].ref) A[k] = Object.assign({}, A[k] || {}, { ref: 't840-' + k, title: (window.LIB_NAMES || {})[k] || k, version: '1.0' }); });
    try { go('lector'); } catch (e) {}
  }, EIGHT);
  await p.waitForTimeout(2500);
  // a set chosen as she would: each tile pressed until the set is the one wanted (first those to add, then those to leave out)
  const choose = async (want) => {
    for (const pass2 of ['add', 'drop']) for (const k of EIGHT) {
      const on = await p.evaluate(k => { const t = document.querySelector('#lx7 .l-app[data-k="' + k + '"]'); return t && t.getAttribute('aria-pressed') === 'true'; }, k);
      if ((pass2 === 'add' && want.includes(k) && !on) || (pass2 === 'drop' && !want.includes(k) && on)) {
        await p.evaluate(k => document.querySelector('#lx7 .l-app[data-k="' + k + '"]').click(), k); await p.waitForTimeout(150);
      }
    }
    await p.waitForTimeout(700);
    return p.evaluate(() => {
      const sn = document.querySelector('#lx7 .l-setname'), marks = [...document.querySelectorAll('#lx7 .l-mark:not(.none)')], bare = [...document.querySelectorAll('#lx7 .l-mark.none')];
      return { apps: IngLector.state().brief.apps.slice(), crest: !!(sn && sn.classList.contains('has-crest')), also: sn ? sn.querySelectorAll('.l-also img').length : -1,
        name: (sn && sn.querySelector('b') || {}).textContent || '', kind: sn ? [...sn.querySelectorAll(':scope > span')].map(s => s.textContent).join(' ') : '',
        bare: bare.map(m => m.querySelectorAll('img').length), marks: marks.map(m => ({ crest: m.querySelectorAll('.l-mk').length, also: m.querySelectorAll('.l-mk-also').length, others: [...m.querySelectorAll('img')].filter(i => !i.classList.contains('l-mk') && !i.classList.contains('l-mk-also')).length })) };
    });
  };
  const A = await choose(['cd', 'forge', 'ingenium', 'inkwell', 'clavis', 'nexus']);
  console.log('all four with Clavis and Nexus:', JSON.stringify({ apps: A.apps, name: A.name, kind: A.kind, also: A.also, marks: A.marks.length }));
  ok(A.crest, 'all four with Clavis and Nexus: the brief wears the crest');
  ok(A.also === 2, 'Clavis and Nexus stand beside the crest, each with its own logo', A.also);
  ok(A.name === 'The Offline Project, Clavis and Nexus', 'its name: The Offline Project, Clavis and Nexus', A.name);
  ok(/^All four, with Clavis and Nexus/i.test(A.kind.trim()), 'it is said to be all four, with Clavis and Nexus', A.kind);
  ok(A.marks.length > 0 && A.marks.every(m => m.crest === 1 && m.also === 2 && m.others === 0), 'every document\'s mark: the crest and the two beside it, never the four logos', A.marks);
  ok(A.bare.every(n => n === 0), 'the documents that carry no logo show none (as before)', A.bare);
  const T = await choose(['cd', 'forge', 'ingenium', 'phaistos']);
  console.log('three of the four with Phaistos:', JSON.stringify({ apps: T.apps, name: T.name, kind: T.kind, also: T.also }));
  ok(T.crest && T.also === 1, 'three of the four with Phaistos: the shield of three, Phaistos beside it', T);
  ok(/trio of The Offline Project, with Phaistos/i.test(T.kind), 'it is said to be a trio of The Offline Project, with Phaistos', T.kind);
  ok(T.marks.length > 0 && T.marks.every(m => m.crest === 1 && m.also === 1 && m.others === 0), 'every document\'s mark: the shield of three and Phaistos, never three logos', T.marks);
  const F = await choose(['cd', 'forge', 'ingenium', 'inkwell']);
  ok(F.crest && F.also === 0 && F.name === 'The Offline Project', 'all four alone: the master crest and its own name', F);
  ok(errs.length === 0, 'the page raised no error', errs.slice(0, 3).join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error('stopped:', e.message); process.exit(2); });
