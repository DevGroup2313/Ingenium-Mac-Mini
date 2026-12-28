// node rig/t_847_opes.js <page url> <shots folder> [--phx]
// 8.47 (Phaistos 3.41): the Opes page (modules/r433.js) with the computer app's side at last (desktop/app_tools_847.py), against a stand-in
// app: Blender got (its stages told, then kept), MPFB asking for Blender first and then got, a render (its Stop key, then Show the picture),
// Sketchfab among the Libraries, looked inside on her press only (its answers stand in here: nothing is asked of the web), each tile with
// its maker and licence, a piece opening on its own page in the app's browser; the heads keeping their five programs; no page error; and
// pictures of the new parts in Day and in Night (the standing rule: each look checked).
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const path = require('path');
const URL = process.argv[2], OUT = process.argv[3], PHX = process.argv.includes('--phx');
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const APP = () => {
  const S = { kept: {}, gets: {}, runs: {}, calls: [] };
  const state = () => ({ ok: true, platform: 'mac-arm64', computer: 'Test Mac', jobs: [{ title: 'Kept Blender 5.3.1', text: 'From download.blender.org.', at: 1 }],
    tools: { blender: { kept: !!S.kept.blender, offered: '5.3.1', size: '360 MB', needs: '', version: S.kept.blender ? '5.3.1' : undefined, sha: S.kept.blender ? '06033f8b57a87dc2' : undefined, path: S.kept.blender ? '~/Library/Application Support/Ingenium/tools/blender/5.3.1' : undefined },
             mpfb: { kept: !!S.kept.mpfb, offered: '2.0.18', size: '46 MB', needs: 'blender', version: S.kept.mpfb ? '2.0.18' : undefined } } });
  window.__opes = S;
  window.pywebview = { api: {
    tools_state: () => { S.calls.push('state'); return Promise.resolve(state()); },
    tools_get: (id) => { S.calls.push('get ' + id); if (id === 'mpfb' && !S.kept.blender) return Promise.resolve({ ok: false, why: 'Blender is needed first' }); S.gets[id] = 0; return Promise.resolve({ ok: true }); },
    tools_progress: (id) => { const n = ++S.gets[id]; const done = n >= 4; if (done) S.kept[id] = true;
      return Promise.resolve({ stage: done ? 'Kept' : ['Reading its makers\' list', 'Downloading', 'Checking its fingerprint'][n - 1], pct: done ? 100 : n * 25, done, ok: done, why: '' }); },
    tools_cancel: (id) => { S.calls.push('cancel ' + id); return Promise.resolve({ ok: true }); },
    tools_open: (id) => { S.calls.push('open ' + id); return Promise.resolve({ ok: true }); },
    tools_remove: (id) => { S.calls.push('remove ' + id); delete S.kept[id]; return Promise.resolve({ ok: true }); },
    tools_render: (o) => { S.calls.push('render ' + o.quality); S.runs.r1 = 0; return Promise.resolve({ ok: true, job: 'r1' }); },
    tools_job: (j) => { const n = ++S.runs[j]; const done = n >= 4; return Promise.resolve({ n: Math.min(n * 8, 32), N: 32, line: done ? 'Done: Scene_0001.png' : 'Tracing the light: sample ' + n * 8 + ' of 32', done, ok: done, out: done ? '/Users/test/Scene renders/Scene_0001.png' : '', why: '' }); },
    tools_job_stop: (j) => { S.calls.push('stop ' + j); return Promise.resolve({ ok: true }); },
    tools_show: (p) => { S.calls.push('show ' + p); return Promise.resolve({ ok: true }); } } };
  window.IngBrowser = { open: (u) => S.calls.push('site ' + u) };
};
const SF = { results: [
  { uid: 'fd208a3fae144d8290f3ef547ed6a3cd', name: 'Carved stone capital', viewerUrl: 'https://sketchfab.com/3d-models/carved-stone-capital-fd208a3fae144d8290f3ef547ed6a3cd', faceCount: 1955531,
    license: { label: 'CC Attribution' }, user: { displayName: 'A. Maker', username: 'amaker' }, thumbnails: { images: [{ width: 256, url: 'https://media.sketchfab.com/models/fd2/t256.jpeg' }, { width: 64, url: 'https://media.sketchfab.com/models/fd2/t64.jpeg' }] } },
  { uid: 'b91c140cd167434bbeae85f03240bf25', name: 'Clay storage jar', viewerUrl: 'https://evil.example/3d-models/x-b91c140cd167434bbeae85f03240bf25', faceCount: 46933,
    license: { label: 'CC Attribution' }, user: { displayName: 'B. Potter' }, thumbnails: { images: [{ width: 256, url: 'https://elsewhere.example/t.jpeg' }] } }],
  next: 'https://api.sketchfab.com/v3/search?count=24&cursor=24&downloadable=true&license=by&q=stone&type=models' };
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' });
  await ctx.addInitScript(APP);
  const asked = [];
  await ctx.route('https://api.sketchfab.com/**', r => { asked.push(r.request().url()); r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(SF) }); });
  const png = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mN8/5+hHgAHggJ/PchI7wAAAABJRU5ErkJggg==', 'base64');
  const pics = [];
  await ctx.route('https://media.sketchfab.com/**', r => { pics.push(r.request().url()); r.fulfill({ status: 200, contentType: 'image/png', body: png }); });
  await ctx.route('https://elsewhere.example/**', r => { pics.push(r.request().url()); r.fulfill({ status: 404, body: '' }); });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(3000);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(600);
  // the editions other than the master show their terms first (r326; Phaistos too): agree, as t_626_guide does, so the pictures show Opes
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((b) => /^I agree$/.test(b.textContent.trim()) && b.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(600);
  await p.evaluate(() => { window.IngInstrumenta.open(); });
  await p.waitForFunction(() => window.IngInstrumenta.state().built, null, { timeout: 30000 });
  await p.waitForTimeout(1500);
  const rows = () => p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].map(r => r.querySelector('b').textContent + ' | ' + r.querySelector('small').textContent));
  const tab = (i) => p.evaluate(i => document.querySelectorAll('#insSeg button')[i].click(), i);
  const pick = (name) => p.evaluate(n => [...document.querySelectorAll('#insList .ins-row')].find(r => r.querySelector('b').textContent === n).click(), name);
  const keys = () => p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].map(k => k.textContent + (k.disabled ? ' (off)' : '')));
  const key = (t) => p.evaluate(t => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === t).click(), t);
  const calls = () => p.evaluate(() => window.__opes.calls.slice());
  const shot = async (name) => { const el = await p.$('#insTool') || await p.$('#page-instrumenta'); await el.screenshot({ path: path.join(OUT, name + '.png') }); };

  await tab(0); await p.waitForTimeout(300);
  let r = await rows();
  console.log('programs:', JSON.stringify(r));
  // 8.66: Blender 4.5 LTS (beside Blender) and Python (after FFmpeg) join the Programs, beside the heads' five; MPFB stays last
  ok(r.length === 8 && r[7].startsWith('MPFB | Needs Blender first'), 'Programs: the five, with Blender 4.5 LTS and Python beside them, then MPFB, which needs Blender first', JSON.stringify(r));
  const sets = await p.evaluate(() => document.querySelectorAll('#page-instrumenta .ins-set').length);
  ok(sets === 0 || sets === 5, 'the heads keep their five programs (MPFB rides with Blender)', sets);
  await pick('MPFB'); await p.waitForTimeout(300);
  ok(JSON.stringify(await keys()) === JSON.stringify(['Get Blender first']), 'MPFB offers only: Get Blender first', JSON.stringify(await keys()));
  const sub = await p.evaluate(() => document.querySelector('#insDet .ins-top .sub').textContent);
  ok(sub === '2.0.18 · GPL licence', 'MPFB says the version it would get and its licence', sub);
  await shot('mpfb_day');
  await key('Get Blender first'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => window.IngInstrumenta.state().sel) === 'blender', 'which takes her to Blender');
  const chips = await p.evaluate(() => [...document.querySelectorAll('#insDet .ins-chips .ins-chip')].map(c => c.textContent));
  ok(chips[0] === '360 MB' && chips[2] === 'From download.blender.org', 'Blender: its size read before anything is fetched, and its one address', JSON.stringify(chips));
  await key('Get it');
  await p.waitForTimeout(250);
  const mid = await keys();
  ok(mid.includes('Getting it… (off)') && mid.includes('Stop'), 'while it is got: Getting it… and a Stop key', JSON.stringify(mid));
  const kept = (id) => p.waitForFunction(id => window.IngInstrumenta.state().kept.includes(id), id, { timeout: 30000 }).then(() => true, () => false);
  ok(await kept('blender'), 'Blender kept once its stages are done');
  await p.waitForTimeout(400);
  const k2 = await keys();
  const RK = PHX ? 'Make a picture' : 'Render a scene';   // Phaistos says it in its own words (whats_new.json 3.41)
  ok(k2[0] === 'Open' && k2.includes(RK) && k2.includes('Remove'), 'kept: Open, ' + RK + ', Remove', JSON.stringify(k2));
  // a render: Stop while it works, then Show the picture
  await p.evaluate(() => document.getElementById('insGo').click());
  await p.waitForTimeout(400);
  ok((await p.evaluate(() => document.getElementById('insGo').textContent)).includes('Stop the render'), 'while it renders, the key stops it');
  const show = await p.waitForFunction(() => { const s = document.getElementById('insShow'); return s && getComputedStyle(s).display !== 'none'; }, null, { timeout: 30000 }).then(() => true, () => false);
  ok(show, 'a finished render shows the key Show the picture');
  await p.evaluate(() => document.getElementById('insShow').click()); await p.waitForTimeout(300);
  ok((await calls()).includes('show /Users/test/Scene renders/Scene_0001.png'), 'which shows the picture where it is kept');
  await shot('blender_day');
  // MPFB now
  await tab(0); await pick('MPFB'); await p.waitForTimeout(300);
  ok(JSON.stringify(await keys()) === JSON.stringify(['Get it']), 'with Blender kept, MPFB can be got', JSON.stringify(await keys()));
  await key('Get it');
  ok(await kept('mpfb'), 'MPFB kept once its stages are done');
  await p.waitForTimeout(400);
  const k3 = await keys();
  ok(k3[0] === 'Open' && !k3.includes(RK) && !(await p.$('#insRenderCard')), 'MPFB kept: Open and Remove, no render of its own', JSON.stringify(k3));
  await key('Open'); await p.waitForTimeout(300);
  ok((await calls()).includes('open mpfb'), 'Open asks the app to open Blender, with MPFB inside');
  // Sketchfab
  await tab(3); await p.waitForTimeout(300);
  r = await rows();
  console.log('libraries:', JSON.stringify(r));
  // 8.66: NASA SRTM and Wikimedia Commons follow Sketchfab
  ok(r.length === 5 && r[2] === 'Sketchfab | Free · CC BY · sketchfab.com', 'Libraries: Poly Haven, ambientCG, then Sketchfab (and the two of 8.66)', JSON.stringify(r));
  await pick('Sketchfab'); await p.waitForTimeout(300);
  ok(asked.length === 0, 'nothing is asked of Sketchfab before she presses');
  const sfsub = await p.evaluate(() => document.querySelector('#insDet .ins-top .sub').textContent);
  ok(sfsub === 'Free to download · CC BY or CC0, piece by piece', 'its licences said plainly', sfsub);
  await p.fill('#insSfQ', 'stone');
  await p.press('#insSfQ', 'Enter');
  await p.waitForTimeout(900);
  ok(asked.length === 1 && /downloadable=true/.test(asked[0]) && /license=by/.test(asked[0]) && /q=stone/.test(asked[0]), 'pressed: one search, for downloadable CC BY pieces, with only her words', asked[0]);
  const tiles = await p.evaluate(() => [...document.querySelectorAll('#insSfGrid .ins-tile')].map(t => (t.querySelector('img') ? 'img ' : '') + t.textContent));
  ok(JSON.stringify(tiles) === JSON.stringify(['img Carved stone capital', 'Clay storage jar']), 'its tiles, pictures only from its own picture address', JSON.stringify(tiles));
  ok(pics.every(u => u.startsWith('https://media.sketchfab.com/')), 'no picture asked of any other address', JSON.stringify(pics));
  await p.evaluate(() => document.querySelectorAll('#insSfGrid .ins-tile')[0].click()); await p.waitForTimeout(300);
  const by = await p.evaluate(() => document.querySelector('#insSfPick small').textContent);
  ok(by === 'By A. Maker · CC Attribution · 2.0 million faces', 'a piece names its maker and its licence', by);
  await shot('sketchfab_day');
  await p.evaluate(() => [...document.querySelectorAll('#insSfPick .ins-k')].find(k => k.textContent === 'Open its page').click()); await p.waitForTimeout(300);
  await p.evaluate(() => document.querySelectorAll('#insSfGrid .ins-tile')[1].click()); await p.waitForTimeout(200);
  await p.evaluate(() => [...document.querySelectorAll('#insSfPick .ins-k')].find(k => k.textContent === 'Open its page').click()); await p.waitForTimeout(300);
  const sites = (await calls()).filter(c => c.startsWith('site '));
  ok(sites[0] === 'site https://sketchfab.com/3d-models/carved-stone-capital-fd208a3fae144d8290f3ef547ed6a3cd' && sites[1] === 'site https://sketchfab.com/models/b91c140cd167434bbeae85f03240bf25',
    'a piece opens on its own Sketchfab page (an address elsewhere is never opened)', JSON.stringify(sites));
  await p.evaluate(() => [...document.querySelectorAll('#insSfGrid .ins-k')].find(k => k.textContent === 'Show more').click()); await p.waitForTimeout(700);
  ok(asked.length === 2 && asked[1].includes('cursor=24'), 'Show more asks for the next page', asked[1]);
  // Night
  await p.evaluate(() => { try { toggleTheme(); } catch (e) {} });
  await p.waitForTimeout(900);
  ok(await p.evaluate(() => document.body.getAttribute('data-theme')) === 'night', 'Night');
  await shot('sketchfab_night');
  await tab(0); await pick('MPFB'); await p.waitForTimeout(300); await shot('mpfb_night');
  await pick('Blender'); await p.waitForTimeout(300); await shot('blender_night');
  ok(errs.length === 0, 'no page error', errs.join(' | '));
  console.log('calls:', JSON.stringify(await calls()));
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})();
