// Ingenium 8.65 (Phaistos 3.59): Ingenium and Phaistos, each in the other (modules/r449.js, desktop/app_sib_865.py).
//   node rig/t_865_sib.js <page url> [<out folder>]
// The page is Ingenium's or Phaistos's: the test reads which from the page (its application-name) and expects the other app as the
// new provider. Two stand-in lenders run on this computer (rig/sib865_mock_lender.py): one says it is Ingenium (17860), the other
// Phaistos (17861). Invented computer, models, conversations and people only. Checks:
//   1. Connect a service lists the other app under Ollama (just after Ollama Cloud), by its own name; in Phaistos, Ingenium is named
//      there as she asked (Phaistos's renaming leaves it), and nowhere else in the sheet's list
//   2. pressed, it finds the other app on this computer (and not this app's own lender), pairs with its code, lists its models, and
//      its model answers: the connection is the family's link, named "<app> on this computer" in the menus, the key and the top bar
//   3. a chat message goes to that app only, and its reply is shown
//   4. Bring in your work, on this computer: the other app's desk (plain) comes in beside her own (conversations with their project,
//      notes, parked thoughts, reminders, ways of working, sources, and an attached long text), marked as brought; brought again,
//      nothing doubles
//   5. a desk sealed by the other app's sign-in opens with that app's password (a wrong one is refused), and not otherwise
//   6. the file route: the zip that Export your data makes comes in the same way
//   7. Settings' card of chats from other assistants and (in Ingenium) Ingenia's Bring in your work offer the other app; no page errors
const pw = require('/opt/node-tools/node_modules/playwright');
const { spawn } = require('child_process'); const fs = require('fs'); const path = require('path'); const zlib = require('zlib');
const [URL_, OUT = '/tmp/t865'] = process.argv.slice(2);
fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 700))); c ? pass++ : fail++; };
setTimeout(() => { console.log('FAIL the test did not finish in 20 minutes'); process.exit(3); }, 20 * 60 * 1000).unref();
const CODE = 'K7QM-4HXP';
const mocks = [spawn('python3', [path.join(__dirname, 'sib865_mock_lender.py'), '17860', OUT + '/ingenium.log', 'Ingenium', 'a1a1a1a1a1a1', CODE]),
  spawn('python3', [path.join(__dirname, 'sib865_mock_lender.py'), '17861', OUT + '/phaistos.log', 'Phaistos', 'b2b2b2b2b2b2', CODE])];
const stop = () => mocks.forEach((m) => { try { m.kill(); } catch (e) {} });
process.on('exit', stop);
const plain = (s) => String(s || '').replace(/\u2060/g, '');

async function boot(page) {
  await page.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000, polling: 1000 }); await page.waitForTimeout(1200);
  await page.evaluate(() => { const b = [...document.querySelectorAll('button')].find((x) => x.textContent.trim() === 'Enter' && x.offsetParent); if (b) b.click(); try { tourEnd(); } catch (e) {} });
  await page.waitForTimeout(700);
  await page.evaluate(() => { const t = document.getElementById('tgTick'); if (t && !t.checked) t.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click();
    const l = document.getElementById('grLater'); if (l) l.click(); try { state.grLater = Date.now(); } catch (e) {} });
  await page.waitForTimeout(500);
}

// a desk of the other app, as its own copy keeps it (invented)
const DESK = { theme: 'night', chats: [
  { id: 'c865a', title: 'Planning the garden beds', projectId: 'p865', made: 1797000000000, updated: 1797000600000,
    messages: [{ role: 'me', text: 'Which herbs share a bed well?', at: 1797000000000 }, { role: 'bot', text: 'Thyme, sage and rosemary like the same dry soil.', at: 1797000060000 },
      { role: 'me', text: 'Here is my plan.', at: 1797000300000, attachRef: 'big_t865plan01', attachName: 'plan.txt' }] },
  { id: 'c865b', title: 'A letter to the library', made: 1797100000000, messages: [{ role: 'me', text: 'Help me ask for a longer loan.', at: 1797100000000 }, { role: 'bot', text: 'Dear librarian, ...', at: 1797100030000 }] },
  { id: 'c865c', title: 'Brought from another assistant, never opened', imported: { from: 'ChatGPT', id: 'x1', count: 12 }, messages: [] }],
  projects: [{ id: 'p865', name: 'Garden', instructions: 'Short answers, with the season in mind.', files: [] }],
  notes: [{ id: 'sn-865-1', text: 'Seeds arrive on Friday', ts: 1797000000000, pinned: true, color: 'amber', x: 90, y: 100 }],
  parked: [{ id: 'park-865', t: 'Ask about the compost bin', at: 1797000000000 }],
  reminders: [{ text: 'Water the seedlings' }],
  skills: [{ id: 'sk865', name: 'Plain words', instructions: 'Use plain words and short sentences.' }],
  fontes: { items: [{ id: 'f865', title: 'Companion planting in small gardens', year: 2024, doi: '10.0000/invented.865' }] } };
const BIG = { big_t865plan01: 'Bed one: thyme and sage. Bed two: basil.' };

(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 1000 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e.message || e).slice(0, 200)));
  await p.goto(URL_, { waitUntil: 'domcontentloaded', timeout: 600000 }); await boot(p);
  const who = await p.evaluate(() => ({ me: window.IngSib && IngSib.me(), sib: window.IngSib && IngSib.plain(), part: (window.__ingParts || {}).p449 }));
  ok(who.part === 'running' && (who.me === 'Ingenium' || who.me === 'Phaistos') && who.sib && who.sib !== who.me, 'r449 runs and knows this app and the other', who);
  const SIB = who.sib, ME = who.me, SIBPORT = SIB === 'Phaistos' ? 17861 : 17860;

  // ---- 1. the provider list ----
  await p.evaluate(() => IngWho.open()); await p.waitForSelector('.wa-sheet .wa-svc', { timeout: 15000 });
  const grid = await p.evaluate(() => [...document.querySelectorAll('.wa-sheet .wa-svc')].map((x) => ({ p: x.getAttribute('data-p'), b: (x.querySelector('b') || {}).textContent || '', t: x.innerText })));
  const iS = grid.findIndex((g) => g.p === 'sibling'), iO = grid.findIndex((g) => g.p === 'ollama-cloud');
  ok(iS > 0 && iS === iO + 1, 'Connect a service lists the other app just under Ollama (after Ollama Cloud)', grid.map((g) => g.p));
  ok(iS > 0 && plain(grid[iS].b) === SIB, 'it is named by its own name: ' + SIB, grid[iS]);
  if (ME === 'Phaistos') {
    ok(iS > 0 && grid[iS].b.indexOf('\u2060') > 0 && !/Phaistos/.test(grid[iS].b), 'in Phaistos, Ingenium is written so that Phaistos\'s renaming leaves it', grid[iS].b);
    const others = grid.filter((g, i) => i !== iS && /Ingenium/.test(plain(g.t))).map((g) => g.p);
    ok(others.length === 0, 'and Ingenium is named nowhere else in the list', others);
  }
  await p.screenshot({ path: OUT + '/1_list.png' });

  // ---- 2. find, pair, pick ----
  await p.evaluate(() => document.querySelector('.wa-sheet .wa-svc[data-p="sibling"]').click());
  await p.waitForFunction(() => document.querySelector('.sib-sheet') && (document.querySelector('.sib-row') || document.querySelector('.sib-sheet .wa-note.warn')), null, { timeout: 30000 });
  const rows = await p.evaluate(() => [...document.querySelectorAll('.sib-row')].map((r) => ({ t: r.innerText.replace(/\s+/g, ' ').trim(), a: r.getAttribute('data-addr') })));
  ok(rows.length === 1 && plain(rows[0].t).indexOf(SIB + ' on this computer') >= 0 && /2 models/.test(rows[0].t) && rows[0].a === '127.0.0.1:' + SIBPORT,
    'it finds ' + SIB + ' on this computer (2 models), and not this app\'s own lender', rows);
  await p.screenshot({ path: OUT + '/2_found.png' });
  await p.evaluate(() => document.querySelector('.sib-row').click());
  await p.waitForSelector('#sibCode', { timeout: 10000 });
  await p.evaluate(() => { const i = document.getElementById('sibCode'); i.value = 'K7QM4HXQ'; i.dispatchEvent(new Event('input')); document.getElementById('sibPair').click(); });
  await p.waitForFunction(() => document.querySelector('.sib-sheet .wa-err'), null, { timeout: 20000 });
  const wrong = await p.evaluate(() => document.querySelector('.sib-sheet .wa-err').textContent);
  ok(/code/i.test(wrong), 'a wrong code is refused, in plain words', wrong);
  await p.evaluate(() => { const i = document.getElementById('sibCode'); i.value = 'k7qm4hxp'; i.dispatchEvent(new Event('input')); document.getElementById('sibPair').click(); });
  await p.waitForSelector('#sibUse', { timeout: 20000 });
  const pick = await p.evaluate(() => ({ models: [...document.querySelectorAll('.sib-sheet .wa-model')].map((x) => x.getAttribute('data-m')), note: document.querySelector('.sib-sheet .wa-note.ok').textContent }));
  ok(pick.models.length === 2 && /Paired with/.test(pick.note), 'paired with its code: its two models are listed', pick);
  await p.screenshot({ path: OUT + '/3_pick.png' });
  await p.evaluate(() => document.getElementById('sibUse').click()); await p.waitForTimeout(800);
  const conn = await p.evaluate(() => { const c = state.cloud || {}, comp = (state.lend && state.lend.computers || []).filter((x) => x.id === c.lendId)[0] || {};
    return { provider: c.provider, app: c.app, base: c.base, on: c.on, src: chatSource(), label: IngConnections.label(c), where: (document.querySelector('#chatModelBtn .wa-where') || {}).textContent || '',
      pill: (document.getElementById('activeModelPill') || { title: '' }).title, comp: { app: comp.app, here: comp.here, name: comp.name, models: (comp.models || []).length } }; });
  ok(conn.provider === 'ingenium' && conn.app === SIB && conn.base === 'http://127.0.0.1:' + SIBPORT + '/v1' && conn.on && conn.src === 'cloud', 'its model answers here, through the family\'s link to ' + SIB, conn);
  ok(plain(conn.label) === SIB + ' on this computer' && conn.comp.app === SIB && conn.comp.here === 1, 'named "' + SIB + ' on this computer"', conn);
  ok(plain(conn.where) === SIB && plain(conn.pill).indexOf(SIB + ' on this computer') >= 0, 'the key beside the message box and the top bar name it', { where: conn.where, pill: conn.pill });

  // ---- 3. a message goes to it ----
  await p.evaluate(() => go('chat')); await p.waitForTimeout(400);
  const n0 = await p.evaluate(() => curMsgs().length); await p.fill('#chatInput', 'Say where you are.'); await p.evaluate(() => sendChat());
  await p.waitForFunction((n) => { const ms = curMsgs(); const l = ms[ms.length - 1]; return ms.length > n + 1 && l.role === 'bot' && !l.live && !l.wake && !l.preview; }, n0, { timeout: 90000, polling: 200 }).catch(() => {});
  const reply = await p.evaluate(() => { const ms = curMsgs(); return (ms[ms.length - 1] || {}).text || ''; });
  const logS = fs.readFileSync(OUT + '/' + SIB.toLowerCase() + '.log', 'utf8'), logM = fs.readFileSync(OUT + '/' + ME.toLowerCase() + '.log', 'utf8');
  ok(reply.indexOf('This reply comes from ' + SIB) === 0, 'the reply comes from ' + SIB, reply.slice(0, 120));
  ok(/"m": "POST"/.test(logS) && !/"m": "POST"/.test(logM), 'the message went to ' + SIB + ' only, never to this app\'s own lender', { sib: logS.split('\n').length, me: logM.split('\n').length });
  await p.screenshot({ path: OUT + '/4_reply.png' });

  // ---- 4. bring in the other app's work, on this computer (the computer app's bridge stood in for) ----
  await p.evaluate(([desk, big]) => { window.__t865 = { desk: JSON.stringify(desk), big: big, sealed: null };
    const api = { sib_desk: () => Promise.resolve(window.__t865.sealed ? { ok: true, app: IngSib.plain(), found: true, sealed: true, head: { lockUser: 'Nadège', chats: 2, messages: 5 }, text: window.__t865.sealed }
        : { ok: true, app: IngSib.plain(), found: true, sealed: false, text: window.__t865.desk, chats: 3, messages: 5 }),
      sib_big_get: (id) => Promise.resolve(window.__t865.big[id] != null ? { ok: true, text: window.__t865.big[id] } : { ok: false }) };
    window.pywebview = { api: api }; }, [DESK, BIG]);
  const before = await p.evaluate(() => ({ chats: state.chats.length, projects: (state.projects || []).length, notes: (state.notes || []).length, parked: (state.parked || []).length,
    reminders: (state.reminders || []).length, skills: (state.skills || []).length, sources: ((state.fontes || {}).items || []).length }));
  await p.evaluate(() => IngSib.readHere());
  await p.waitForFunction(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].some((x) => x.textContent === 'Bring all'), null, { timeout: 20000 });
  const found = await p.evaluate(() => ({ sum: document.querySelector('.sib-dlg .imp-sum').textContent, kinds: [...document.querySelectorAll('.sib-dlg .sib-kinds label')].map((l) => l.textContent.trim()),
    convs: document.querySelectorAll('.sib-dlg .imp-c').length, left: (document.querySelector('.sib-dlg .small.muted') || {}).textContent || '' }));
  ok(found.convs === 2 && found.kinds.length === 7 && /2 conversations/.test(found.sum), 'it shows what it found: two conversations and every kind of work', found);
  ok(/1 conversation that/.test(found.left), 'a conversation that app carried over and never opened is said to stay there', found.left);
  await p.screenshot({ path: OUT + '/5_found.png' });
  await p.evaluate(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].find((x) => x.textContent === 'Bring all').click());
  await p.waitForFunction(() => !document.getElementById('modalRoot').classList.contains('open'), null, { timeout: 20000 });
  await p.waitForTimeout(800);
  const got = await p.evaluate((sib) => { const ch = state.chats.filter((c) => c.brought && c.brought.app === sib), pj = (state.projects || []).filter((x) => x.brought && x.brought.app === sib);
    const a = ch.filter((c) => c.brought.id === 'c865a')[0] || {};
    return { chats: ch.length, ids: ch.map((c) => c.id), projects: pj.length, aProject: a.projectId, projectId: (pj[0] || {}).id, attach: (a.messages || [])[2] && (a.messages[2].attachRef || ''),
      big: IngBig.get('big_t865plan01'), notes: (state.notes || []).filter((x) => x.brought).length, pinned: (state.notes || []).filter((x) => x.brought && x.pinned).length,
      parked: (state.parked || []).filter((x) => x.brought).length, reminders: (state.reminders || []).filter((x) => x.brought).length, skills: (state.skills || []).filter((x) => x.brought).length,
      sources: ((state.fontes || {}).items || []).filter((x) => x.brought).length, mark: [...document.querySelectorAll('.cc-imp')].map((x) => x.textContent) }; }, SIB);
  ok(got.chats === 2 && got.ids.every((id) => !/^c865/.test(id)), 'two conversations came in, each with a name of its own here', got);
  ok(got.projects === 1 && got.aProject === got.projectId, 'its project came with it, and the conversation is in it', got);
  ok(got.big === BIG.big_t865plan01, 'the long text its conversation names came too', got.big);
  ok(got.notes === 1 && got.pinned === 0 && got.parked === 1 && got.reminders === 1 && got.skills === 1 && got.sources === 1, 'and the note (kept in Schedae, not pinned over the page), the parked thought, the reminder, the way of working and the source', got);
  const after1 = await p.evaluate(() => ({ chats: state.chats.length, projects: (state.projects || []).length, notes: (state.notes || []).length, parked: (state.parked || []).length,
    reminders: (state.reminders || []).length, skills: (state.skills || []).length, sources: ((state.fontes || {}).items || []).length }));
  ok(after1.chats === before.chats + 2 && after1.notes === before.notes + 1 && after1.sources === before.sources + 1, 'nothing of hers was replaced: her work is all still there', { before, after1 });
  // brought again: nothing doubles
  await p.evaluate(() => IngSib.readHere());
  await p.waitForFunction(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].some((x) => x.textContent === 'Bring all'), null, { timeout: 20000 });
  await p.evaluate(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].find((x) => x.textContent === 'Bring all').click());
  await p.waitForTimeout(1200);
  const after2 = await p.evaluate(() => ({ chats: state.chats.length, projects: (state.projects || []).length, notes: (state.notes || []).length, parked: (state.parked || []).length,
    reminders: (state.reminders || []).length, skills: (state.skills || []).length, sources: ((state.fontes || {}).items || []).length }));
  ok(JSON.stringify(after2) === JSON.stringify(after1), 'brought again, nothing doubles', { after1, after2 });

  // ---- 5. a desk sealed by the other app's sign-in ----
  await p.evaluate(async ([desk, big]) => {
    const S = crypto.subtle, TE = new TextEncoder(), rnd = (n) => crypto.getRandomValues(new Uint8Array(n));
    const b64 = (u) => { let s = ''; u = new Uint8Array(u); for (let i = 0; i < u.length; i++) s += String.fromCharCode(u[i]); return btoa(s); };
    const enc = async (key, iv, aad, bytes) => new Uint8Array(await S.encrypt({ name: 'AES-GCM', iv, additionalData: TE.encode(aad), tagLength: 128 }, key, bytes));
    const dekRaw = rnd(32), salt = rnd(16), iter = 2000;
    const base = await S.importKey('raw', TE.encode('garden-bench-2026'), 'PBKDF2', false, ['deriveKey']);
    const k = await S.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: iter }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
    const dek = await S.importKey('raw', dekRaw, 'AES-GCM', false, ['encrypt']);
    const iv1 = rnd(12), iv3 = rnd(12), ivb = rnd(12), ivt = rnd(12);
    const lock = { v: 1, user: 'Nadège', made: Date.now(), kdf: { name: 'PBKDF2', hash: 'SHA-256', iter, salt: b64(salt) },
      dek: { iv: b64(iv1), ct: b64(await enc(k, iv1, 'ingenium-lock dek', dekRaw)) }, check: { iv: b64(iv3), ct: b64(await enc(dek, iv3, 'ingenium-lock check', TE.encode('ingenium-lock-check v1'))) } };
    const d2 = JSON.parse(JSON.stringify(desk)); d2.chats = [{ id: 'c865s', title: 'Sealed: the bench plans', messages: [{ role: 'me', text: 'Oak or cedar?', at: 1797200000000, attachRef: 'big_t865seal01' }, { role: 'bot', text: 'Cedar weathers well.', at: 1797200030000 }] }];
    d2.notes = []; d2.parked = []; d2.reminders = []; d2.skills = []; d2.fontes = { items: [] }; d2.projects = [];
    const body = 'ING1.' + b64(ivb) + '.' + b64(await enc(dek, ivb, 'desk', TE.encode(JSON.stringify(d2))));
    window.__t865.sealed = JSON.stringify({ ing: 'locked', v: 1, n: { chats: 1, messages: 2 }, lock, body });
    window.__t865.big.big_t865seal01 = 'ING1.' + b64(ivt) + '.' + b64(await enc(dek, ivt, 'big:big_t865seal01', TE.encode('Cedar, two metres, a back rest.')));
  }, [DESK, BIG]);
  await p.evaluate(() => IngSib.readHere());
  await p.waitForSelector('#sibSecret', { timeout: 20000 });
  const sealedSays = await p.evaluate(() => document.querySelector('.sib-dlg .imp-sum').textContent);
  ok(/sealed by its sign-in \(Nadège\)/.test(sealedSays), 'a sealed desk asks for that app\'s password, naming its sign-in', sealedSays);
  await p.fill('#sibSecret', 'not-the-password'); await p.evaluate(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].find((x) => x.textContent === 'Open it').click());
  await p.waitForFunction(() => { const e = document.querySelector('.sib-dlg .wa-err'); return e && !e.hidden; }, null, { timeout: 30000 });
  const refused = await p.evaluate(() => document.querySelector('.sib-dlg .wa-err').textContent);
  ok(/do not open it/.test(refused), 'a wrong password is refused, and nothing is read', refused);
  await p.fill('#sibSecret', 'garden-bench-2026'); await p.evaluate(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].find((x) => x.textContent === 'Open it').click());
  await p.waitForFunction(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].some((x) => x.textContent === 'Bring all'), null, { timeout: 30000 });
  await p.screenshot({ path: OUT + '/6_sealed_found.png' });
  await p.evaluate(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].find((x) => x.textContent === 'Bring all').click());
  await p.waitForTimeout(1500);
  const sealedGot = await p.evaluate(() => { const c = state.chats.filter((x) => x.brought && x.brought.id === 'c865s')[0]; return { has: !!c, big: IngBig.get('big_t865seal01'), secret: JSON.stringify(state).indexOf('garden-bench-2026') };});
  ok(sealedGot.has && sealedGot.big === 'Cedar, two metres, a back rest.', 'with the right password, its conversation and its sealed long text came in', sealedGot);
  ok(sealedGot.secret === -1, 'the password is kept nowhere in the desk', sealedGot.secret);

  // ---- 6. the file route: the zip of Export your data ----
  const zipPath = OUT + '/export865.zip';
  const files = { 'conversations.json': JSON.stringify([{ id: 'c865z', title: 'From the export: a reading list', messages: [{ role: 'me', text: 'Three novels for winter?', at: 1797300000000 }, { role: 'bot', text: 'Here are three.', at: 1797300030000 }] }]),
    'notes.json': JSON.stringify({ notes: [{ id: 'sn-865-z', text: 'Return the books by the 30th' }], parked: [], reminders: [] }), 'settings.json': JSON.stringify({ projects: [], skills: [] }),
    'sources/my-sources.json': JSON.stringify([]), 'README.txt': 'An invented export for a test.' };
  fs.writeFileSync(zipPath, storeZip(files));
  const [chooser] = await Promise.all([p.waitForEvent('filechooser', { timeout: 15000 }), p.evaluate(() => IngSib.chooseFile())]);
  await chooser.setFiles(zipPath);
  await p.waitForFunction(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].some((x) => x.textContent === 'Bring all'), null, { timeout: 30000 });
  await p.evaluate(() => [...document.querySelectorAll('.sib-dlg .imp-acts button')].find((x) => x.textContent === 'Bring all').click());
  await p.waitForTimeout(1200);
  const zipGot = await p.evaluate(() => ({ chat: state.chats.some((x) => x.brought && x.brought.id === 'c865z'), note: (state.notes || []).some((x) => x.brought && x.brought.id === 'sn-865-z') }));
  ok(zipGot.chat && zipGot.note, 'the zip that Export your data makes comes in the same way', zipGot);

  // ---- 7. where she finds it ----
  await p.evaluate(() => go('settings')); await p.waitForTimeout(1200);
  const card = await p.evaluate(() => { const s = document.querySelector('#ingImportCard .sib-imp'); return s ? s.innerText.replace(/\s+/g, ' ') : ''; });
  ok(plain(card).indexOf('From ' + SIB) === 0 && /from this computer/.test(card), 'Settings\' card of chats from other assistants offers ' + SIB, card.slice(0, 200));
  if (ME === 'Ingenium') {
    await p.evaluate(() => go('folders')); await p.waitForTimeout(2500);
    const ways = await p.evaluate(() => [...document.querySelectorAll('#page-folders .fld-way b')].map((x) => x.textContent));
    const shown = await p.evaluate(() => IngSib.name()); const io = ways.indexOf('Ollama'), ip = ways.indexOf(shown);
    ok(ip > 0 && ip === io + 1, 'Ingenia\'s Bring in your work lists ' + SIB + ' just under Ollama', ways);
    await p.screenshot({ path: OUT + '/7_ingenia.png' });
  }
  ok(errs.length === 0, 'no page errors', errs);
  await b.close(); stop();
  console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the test stopped: ' + (e && e.stack || e)); stop(); process.exit(2); });

// a zip with its files stored (no compression), as a small export would be read
function storeZip(files) {
  const crcT = (() => { const t = []; for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc = (b) => { let c = 0xffffffff; for (const x of b) c = crcT[(c ^ x) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
  const parts = [], cen = []; let off = 0;
  for (const [name, text] of Object.entries(files)) {
    const nb = Buffer.from(name), data = Buffer.from(text), c = crc(data);
    const lh = Buffer.alloc(30); lh.writeUInt32LE(0x04034b50, 0); lh.writeUInt16LE(20, 4); lh.writeUInt16LE(0, 6); lh.writeUInt16LE(0, 8); lh.writeUInt32LE(0, 10);
    lh.writeUInt32LE(c, 14); lh.writeUInt32LE(data.length, 18); lh.writeUInt32LE(data.length, 22); lh.writeUInt16LE(nb.length, 26); lh.writeUInt16LE(0, 28);
    parts.push(lh, nb, data);
    const ch = Buffer.alloc(46); ch.writeUInt32LE(0x02014b50, 0); ch.writeUInt16LE(20, 4); ch.writeUInt16LE(20, 6); ch.writeUInt16LE(0, 8); ch.writeUInt16LE(0, 10); ch.writeUInt32LE(0, 12);
    ch.writeUInt32LE(c, 16); ch.writeUInt32LE(data.length, 20); ch.writeUInt32LE(data.length, 24); ch.writeUInt16LE(nb.length, 28); ch.writeUInt16LE(0, 30); ch.writeUInt16LE(0, 32);
    ch.writeUInt16LE(0, 34); ch.writeUInt16LE(0, 36); ch.writeUInt32LE(0, 38); ch.writeUInt32LE(off, 42); cen.push(ch, nb);
    off += 30 + nb.length + data.length;
  }
  const cd = Buffer.concat(cen), end = Buffer.alloc(22); end.writeUInt32LE(0x06054b50, 0); end.writeUInt16LE(Object.keys(files).length, 8); end.writeUInt16LE(Object.keys(files).length, 10);
  end.writeUInt32LE(cd.length, 12); end.writeUInt32LE(off, 16);
  return Buffer.concat([...parts, cd, end]);
}
