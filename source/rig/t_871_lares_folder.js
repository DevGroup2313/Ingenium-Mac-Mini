// Ingenium 8.71: a folder made under an app's earlier name takes the name the library gives the app now (modules/r362.js, r208.js).
//   node rig/t_871_lares_folder.js <master page url>
// Her words (23 December 2026): "Also, Ingenia still shows the Nexus app instead of Lares, please make sure that the Lares app is updated
// everywhere and the Nexus app is scrubbed from everywhere." A profile like hers: Ingenia set up with a folder made at 8.36 under the app's
// earlier name, holding a conversation and a summary written by Ingenium, and the carried app marked as already given its folder.
// Invented conversations only. Checks:
//   1. on the next start, the folder is called Lares; there is one such folder and none of the earlier name; its conversation, files and
//      instructions stay; the summary, decisions and notes say Lares; the earlier name is kept out of sight for sorting
//   2. Ingenia shows Lares and never the earlier name (drawer, cards, the open folder's head and its parts)
//   3. a conversation that uses the earlier name is still sorted into the Lares folder
//   4. the next start changes nothing more (once only), and nothing is made twice
//   5. with a folder called Lares already there, the two become one under Lares, and nothing in either is lost
//   6. no page errors
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 700))); c ? pass++ : fail++; };
setTimeout(() => { console.log('FAIL the test did not finish in 30 minutes'); process.exit(3); }, 30 * 60 * 1000).unref();
const OLD = ['N', 'e', 'x', 'u', 's'].join('');   // the earlier name, spelt here only to make the test profile
const enter = async (p) => { await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000, polling: 1000 }); await p.waitForTimeout(800);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find((x) => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(600);
  await p.evaluate(() => { const t = document.getElementById('tgTick'); if (t && !t.checked) t.click(); const g = document.getElementById('tgAgree'); if (g) g.click(); });
  await p.waitForTimeout(600); };
async function profile(p, withLares) {
  await p.evaluate(({ OLD, withLares }) => {
    ['Carpe Diem', 'The Forge', 'Ingenium', 'Inkwell', 'Lakay', 'Offline Project'].forEach((n) => IngFolders.make(n));
    const f = IngFolders.make(OLD, ['sphere']);
    f.instructions = 'Keep the knot in polished gold.'; f.files = [{ name: 'notes.txt', text: 'invented' }];
    f.app.brief = OLD + ' 0.9 gave the sapphire its sparkle; ' + OLD + "'s door keeps passkeys."; f.app.briefAt = Date.now() - 86400000;
    f.app.decisions = [OLD + ' keeps the faceted ball']; f.app.open = ['Should ' + OLD + ' carry Clavis?']; f.app.sugg = ['Name ' + OLD + ' first'];
    state.chats = state.chats || [];
    state.chats.push({ id: 'c871a', title: 'Sphere links', projectId: f.id, made: Date.now(), updated: Date.now(), messages: [{ role: 'user', text: 'Thinner links in the sphere, please.', at: Date.now() }] });
    if (withLares) { const g = IngFolders.make('Lares'); g.instructions = 'Rooms first.'; g.app.decisions = ['Lares keeps its rooms'];
      state.chats.push({ id: 'c871c', title: 'Rooms', projectId: g.id, made: Date.now(), updated: Date.now(), messages: [{ role: 'user', text: 'The rooms list.', at: Date.now() }] }); }
    state.folders = state.folders || { how: '', ui: {} }; state.folders.carried = state.folders.carried || {};
    Object.keys(LIB_NAMES).forEach((k) => { state.folders.carried[k] = Date.now(); });   // every carried app was given its folder long ago
    delete state.folders.renamed; saveState(); }, { OLD, withLares });
}
async function next(p) {
  await p.evaluate(() => sessionStorage.setItem('t871hold', '0'));
  await p.reload({ waitUntil: 'domcontentloaded', timeout: 600000 }); await enter(p);
  await p.waitForFunction(() => window.IngCarriedFolders && !window.IngCarriedFolders.held, null, { timeout: 60000 });
  await p.waitForFunction(() => IngFolders.folders().some((f) => f.name === 'Lares'), null, { timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(1500);
}
const read = (p) => p.evaluate((OLD) => { const fs = IngFolders.folders(), L = fs.filter((x) => x.name === 'Lares'), N = fs.filter((x) => x.name.toLowerCase() === OLD.toLowerCase());
  const f = L[0] || {}; const a = f.app || {}; const ch = (id) => (state.chats.filter((c) => c.id === id)[0] || {}).projectId || null;
  return { names: fs.map((x) => x.name), lares: L.length, old: N.length, id: f.id, words: a.words, alias: a.alias, brief: a.brief, decisions: a.decisions, open: a.open, sugg: a.sugg,
    instructions: f.instructions, files: (f.files || []).length, a: ch('c871a'), c: ch('c871c'), renamed: state.folders && state.folders.renamed }; }, OLD);
(async () => {
  const b = await pw.chromium.launch();
  // ---- her copy: a lone folder under the earlier name
  const ctx = await b.newContext({ viewport: { width: 1440, height: 1000 } });
  // the first start stands for her copy before this release: r362 is kept from running (as if it were not in the page)
  await ctx.addInitScript(() => { try { if (sessionStorage.getItem('t871hold') !== '0') window.IngCarriedFolders = { held: true }; } catch (e) {} });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e.message || e).slice(0, 200)));
  await p.goto(URL_, { waitUntil: 'domcontentloaded', timeout: 600000 }); await enter(p);
  ok(await p.evaluate(() => typeof LIB_NAMES === 'object' && LIB_NAMES.nexus === 'Lares'), 'the app library names the app Lares');
  await profile(p, false);
  const before = await p.evaluate((OLD) => IngFolders.folders().map((f) => f.name).filter((n) => n === OLD || n === 'Lares'), OLD);
  ok(before.length === 1 && before[0] === OLD, 'her copy before: one folder under the earlier name, none called Lares', before);
  await next(p);
  const r = await read(p);
  ok(r.lares === 1 && r.old === 0, 'the next start: the folder is called Lares; none is left under the earlier name', r.names);
  ok(r.names.length === 7, 'no folder made or lost (seven in all)', r.names);
  ok(r.a && r.a === r.id && r.instructions === 'Keep the knot in polished gold.' && r.files === 1, 'its conversation, instructions and files stay in it', r);
  const txt = [r.brief].concat(r.decisions || [], r.open || [], r.sugg || []).join(' | ');
  ok(!new RegExp('\\b' + OLD + '\\b').test(txt) && /Lares 0\.9/.test(txt) && /Lares's door/.test(txt), 'the summary, decisions and notes say Lares', txt);
  ok(Array.isArray(r.words) && r.words[0] === 'Lares' && !r.words.some((w) => new RegExp(OLD, 'i').test(w)) && r.words.includes('sphere'), 'its names: Lares first, its parts kept, never the earlier name', r.words);
  ok(Array.isArray(r.alias) && r.alias.includes(OLD), 'the earlier name is kept out of sight, for sorting', r.alias);
  ok(r.renamed && r.renamed.nexus === 'Lares', 'done once (state.folders.renamed)', r.renamed);
  // Ingenia shows Lares and never the earlier name
  await p.evaluate(() => go('folders')); await p.waitForTimeout(2500);
  const shown = await p.evaluate((OLD) => { const pg = document.getElementById('page-folders'); const t = pg ? pg.innerText : '';
    return { lares: t.split('Lares').length - 1, old: (t.match(new RegExp('\\b' + OLD + '\\b', 'g')) || []).length }; }, OLD);
  ok(shown.lares >= 2 && shown.old === 0, 'Ingenia shows Lares (its tab and its card) and never the earlier name', shown);
  const opened = await p.evaluate(({ OLD, id }) => { try { state.folders.ui.open = id; IngFolders.paint(); } catch (e) {}
    const pg = document.getElementById('page-folders'); const t = pg ? pg.innerText : ''; return { old: (t.match(new RegExp('\\b' + OLD + '\\b', 'g')) || []).length, lares: t.split('Lares').length - 1 }; }, { OLD, id: r.id });
  await p.waitForTimeout(800);
  ok(opened.old === 0 && opened.lares >= 1, 'the open folder (its head, its parts and its summary) never shows the earlier name', opened);
  // a conversation that uses the earlier name is still sorted into it
  const sorted = await p.evaluate((OLD) => { state.chats.push({ id: 'c871b', title: OLD + ' door', made: Date.now(), updated: Date.now(), messages: [{ role: 'user', text: 'The ' + OLD + ' door should keep its passkeys. ' + OLD + ' needs them.', at: Date.now() }] });
    try { IngFolders.sortAll(); } catch (e) { return 'err ' + e.message; } const f = IngFolders.folders().filter((x) => x.name === 'Lares')[0]; const c = state.chats.filter((x) => x.id === 'c871b')[0];
    return { into: c && c.projectId, lares: f && f.id }; }, OLD);
  ok(sorted.into && sorted.into === sorted.lares, 'a conversation that uses the earlier name is still sorted into Lares', sorted);
  await p.evaluate(() => saveState());
  // the next start changes nothing more
  await p.reload({ waitUntil: 'domcontentloaded', timeout: 600000 }); await enter(p); await p.waitForTimeout(9000);
  const again = await read(p);
  ok(again.lares === 1 && again.old === 0 && again.names.length === 7 && again.id === r.id, 'the next start: still one Lares folder, the same one, nothing made twice', again.names);
  ok(errs.length === 0, 'no page errors', errs);
  // ---- a copy that has both: the two become one
  const c2 = await b.newContext({ viewport: { width: 1440, height: 1000 } });
  await c2.addInitScript(() => { try { if (sessionStorage.getItem('t871hold') !== '0') window.IngCarriedFolders = { held: true }; } catch (e) {} });
  const q = await c2.newPage(); const e2 = []; q.on('pageerror', (e) => e2.push(String(e.message || e).slice(0, 200)));
  await q.goto(URL_, { waitUntil: 'domcontentloaded', timeout: 600000 }); await enter(q);
  await profile(q, true);
  await next(q);
  const m = await read(q);
  ok(m.lares === 1 && m.old === 0 && m.names.length === 7, 'with a Lares folder already there: one Lares folder, none under the earlier name', m.names);
  ok(m.a === m.id && m.c === m.id, 'the conversations of both are in it', m);
  ok(/Rooms first\./.test(m.instructions || '') && /Keep the knot in polished gold\./.test(m.instructions || '') && m.files === 1, 'the instructions of both and the files are kept', m);
  ok((m.decisions || []).includes('Lares keeps its rooms') && (m.decisions || []).includes('Lares keeps the faceted ball'), 'the decisions of both are kept, saying Lares', m.decisions);
  ok(e2.length === 0, 'no page errors (both)', e2);
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})();
