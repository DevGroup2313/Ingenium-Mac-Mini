// node rig/t_866_opes.js <page url> <shots folder> [--phx]
// 8.66 (Phaistos 3.60): Blender 4.5 LTS on the Opes page (modules/r433.js) with the computer app's side (desktop/app_tools_866.py), against a
// stand-in app: its own row beside Blender, got and kept as its own copy, its render asked of it and not of Blender; on an Intel Mac, its row
// the same copy as Blender above; what made La Citadelle on its card, each part a key to its row; Python among the Programs (a later build gets
// it); NASA SRTM and Wikimedia Commons among the Libraries, each with its own licence, credit and keys to its own pages; the heads keeping their
// five; Blender's libraries card still naming the three that dress its scenes; no page error; and pictures of the new parts by Day and by Night,
// with every word of them readable in each look (the standing rule).
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const path = require('path');
const URL = process.argv[2], OUT = process.argv[3], PHX = process.argv.includes('--phx');
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const APP = (plat) => {
  const S = { kept: {}, gets: {}, runs: {}, calls: [], toasts: [] };
  const intel = plat === 'mac-x64';
  const state = () => ({ ok: true, platform: plat, computer: 'Test Mac', jobs: [],
    tools: { blender: { kept: !!S.kept.blender, offered: intel ? '4.5.18' : '5.3.1', size: intel ? '340 MB' : '360 MB', needs: '', version: S.kept.blender ? (intel ? '4.5.18' : '5.3.1') : undefined },
             blender45: Object.assign({ kept: !!S.kept.blender45, offered: '4.5.18', size: intel ? '340 MB' : '312 MB', needs: '', version: S.kept.blender45 ? '4.5.18' : undefined,
               sha: S.kept.blender45 ? 'b3d17097e7ae8550' : undefined, path: S.kept.blender45 ? '~/Library/Application Support/Ingenium/tools/blender45/4.5.18' : undefined }, intel ? { same: 'blender' } : {}),
             mpfb: { kept: false, offered: '2.0.18', size: '46 MB', needs: 'blender' } } });
  window.__opes = S;
  window.pywebview = { api: {
    tools_state: () => { S.calls.push('state'); return Promise.resolve(state()); },
    tools_get: (id) => { S.calls.push('get ' + id); S.gets[id] = 0; return Promise.resolve({ ok: true }); },
    tools_progress: (id) => { const n = ++S.gets[id]; const done = n >= 3; if (done) S.kept[id] = true;
      return Promise.resolve({ stage: done ? 'Kept' : ['Downloading', 'Checking its fingerprint'][n - 1], pct: done ? 100 : n * 33, done, ok: done, why: '' }); },
    tools_cancel: (id) => { S.calls.push('cancel ' + id); return Promise.resolve({ ok: true }); },
    tools_open: (id) => { S.calls.push('open ' + id); return Promise.resolve({ ok: true }); },
    tools_remove: (id) => { S.calls.push('remove ' + id); delete S.kept[id]; return Promise.resolve({ ok: true }); },
    tools_render: (o) => { S.calls.push('render ' + o.tool + ' ' + o.quality); S.runs.r1 = 0; return Promise.resolve({ ok: true, job: 'r1' }); },
    tools_job: (j) => { const n = ++S.runs[j]; const done = n >= 3; return Promise.resolve({ n: Math.min(n * 8, 16), N: 16, line: done ? 'Done' : 'Tracing the light', done, ok: done, out: done ? '/Users/test/Scene renders/Scene_0001.png' : '', why: '' }); },
    tools_job_stop: (j) => { S.calls.push('stop ' + j); return Promise.resolve({ ok: true }); },
    tools_show: (p) => { S.calls.push('show ' + p); return Promise.resolve({ ok: true }); } } };
  window.IngBrowser = { open: (u) => S.calls.push('site ' + u) };
};
// the contrast of two colours (WCAG 2), and the colour behind an element (the first one not see-through, going up)
const READ = () => {
  const lum = (c) => { const m = c.match(/[\d.]+/g).map(Number); const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]); };
  // a gradient counts by its colours' mean (the keys and cards are painted with gradients); a see-through colour lets the one beneath show
  const solid = (c) => { const a = (c.match(/[\d.]+/g) || []).map(Number); return a.length >= 3 && (a.length < 4 || a[3] > 0.6) ? a.slice(0, 3) : null; };
  const bg = (e) => { for (let x = e; x; x = x.parentElement) { const s = getComputedStyle(x);
    if (/gradient/.test(s.backgroundImage)) { const cs = (s.backgroundImage.match(/rgba?\([^)]*\)/g) || []).map(solid).filter(Boolean);
      if (cs.length) { const m = [0, 1, 2].map(i => Math.round(cs.reduce((t, c) => t + c[i], 0) / cs.length)); return 'rgb(' + m.join(',') + ')'; } }
    const c = solid(s.backgroundColor); if (c) return 'rgb(' + c.join(',') + ')'; } return document.body.getAttribute('data-theme') === 'night' ? 'rgb(20,20,30)' : 'rgb(255,255,255)'; };
  const out = []; const root = document.getElementById('insDet');
  root.querySelectorAll('h2,h4,.sub,.line,.ins-what,.ins-chip,.ins-k,.ins-credit,small,b').forEach((e) => {
    if (!e.offsetParent || !e.textContent.trim()) return; const fg = getComputedStyle(e).color, b = bg(e);
    const l1 = lum(fg), l2 = lum(b); const r = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
    out.push({ t: e.textContent.trim().slice(0, 40), r: Math.round(r * 100) / 100 }); });
  return out; };
(async () => {
  const b = await pw.chromium.launch();
  const open = async (plat) => {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' });
    await ctx.addInitScript(APP, plat);
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
    await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
    await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
    await p.waitForTimeout(3000);
    await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
    await p.waitForTimeout(600);
    await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
      if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
    await p.waitForTimeout(600);
    // what Opes says in its small notes, kept for the checks (the page's own notes still show)
    await p.evaluate(() => { const o = window.toast; window.toast = (m) => { window.__opes.toasts.push(String(m)); try { if (o) o(m); } catch (e) {} }; });
    await p.evaluate(() => { window.IngInstrumenta.open(); });
    await p.waitForFunction(() => window.IngInstrumenta.state().built, null, { timeout: 30000 });
    await p.waitForTimeout(1500);
    return { ctx, p, errs };
  };
  // ---------------- a computer that has its own Blender 4.5 LTS (an Apple silicon Mac)
  let { ctx, p, errs } = await open('mac-arm64');
  const rows = () => p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].map(r => r.querySelector('b').textContent + ' | ' + r.querySelector('small').textContent));
  const tab = (i) => p.evaluate(i => document.querySelectorAll('#insSeg button')[i].click(), i);
  const pick = (name) => p.evaluate(n => [...document.querySelectorAll('#insList .ins-row')].find(r => r.querySelector('b').textContent === n).click(), name);
  const keys = () => p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].map(k => k.textContent + (k.disabled ? ' (off)' : '')));
  const key = (t) => p.evaluate(t => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === t).click(), t);
  const chips = (sel) => p.evaluate(s => [...document.querySelectorAll(s)].map(c => c.textContent), sel);
  const calls = () => p.evaluate(() => window.__opes.calls.slice());
  const toasts = () => p.evaluate(() => window.__opes.toasts.slice());
  const shot = async (name) => { const el = await p.$('#insTool') || await p.$('#page-instrumenta'); await el.screenshot({ path: path.join(OUT, name + '.png') }); };
  const RK = PHX ? 'Make a picture' : 'Render a scene';

  await tab(0); await p.waitForTimeout(300);
  let r = await rows();
  console.log('programs:', JSON.stringify(r));
  ok(r[0] === 'Blender | Not here yet' && r[1] === 'Blender 4.5 LTS | Not here yet' && r[6] === 'Python | Not here yet' && r[7].startsWith('MPFB'),
    'Programs: Blender 4.5 LTS beside Blender, Python after FFmpeg, MPFB last', JSON.stringify(r));
  const sets = await p.evaluate(() => document.querySelectorAll('#page-instrumenta .ins-set').length);
  ok(sets === 0 || sets === 5, 'the heads keep their five programs', sets);
  await pick('Blender 4.5 LTS'); await p.waitForTimeout(300);
  const sub = await p.evaluate(() => document.querySelector('#insDet .ins-top .sub').textContent);
  ok(sub === '4.5.18 · GPL licence', 'it says the version it would get (4.5.18) and its licence', sub);
  let ch = await chips('#insDet > .ins-det > .ins-chips .ins-chip');
  ok(ch[0] === '312 MB' && ch[2] === 'From download.blender.org', 'its size, read before anything is fetched, and its one address', JSON.stringify(ch));
  ok(JSON.stringify(await keys()) === JSON.stringify(['Get it']), 'not kept yet: Get it', JSON.stringify(await keys()));
  const made = await p.evaluate(() => { const c = document.getElementById('insMade'); return c && { h: c.querySelector('h4').textContent, lines: [...c.querySelectorAll('.line')].map(l => l.textContent),
    a: [...c.querySelectorAll('.ins-chips')[0].children].map(x => x.textContent), b: [...c.querySelectorAll('.ins-chips')[1].children].map(x => x.textContent) }; });
  ok(made && made.h === 'What made La Citadelle' && JSON.stringify(made.a) === '["NASA SRTM","Python"]' && JSON.stringify(made.b) === '["Poly Haven","Sketchfab","Wikimedia Commons","FFmpeg"]'
    && /NASA's survey of the real mountain/.test(made.lines[0]) && /Blender 4\.5 LTS/.test(made.lines[0]) && /Poly Haven/.test(made.lines[1]),
    'its card says what made La Citadelle, each part a key', JSON.stringify(made));
  ok(!/Ingenium/.test(JSON.stringify(made)), 'and names no app', '');
  await shot('b45_day');
  await key('Get it');
  const kept = (id) => p.waitForFunction(id => window.IngInstrumenta.state().kept.includes(id), id, { timeout: 30000 }).then(() => true, () => false);
  ok(await kept('blender45') && (await calls()).includes('get blender45'), 'Get it asks the app for Blender 4.5 LTS, and it is kept');
  await p.waitForTimeout(400);
  let k = await keys();
  ok(k[0] === 'Open' && k.includes(RK) && k.includes('Remove'), 'kept: Open, ' + RK + ', Remove', JSON.stringify(k));
  ok(JSON.stringify((await rows()).slice(0, 2)) === JSON.stringify(['Blender | Not here yet', 'Blender 4.5 LTS | Kept on Test Mac']), 'its row says it is kept; Blender\'s does not', JSON.stringify(await rows()));
  await key('Open'); await p.waitForTimeout(300);
  ok((await calls()).includes('open blender45'), 'Open opens Blender 4.5 LTS itself');
  await p.evaluate(() => document.getElementById('insGo').click()); await p.waitForTimeout(400);
  ok((await calls()).some(c => /^render blender45 /.test(c)), 'a render from its card is asked of Blender 4.5 LTS', JSON.stringify(await calls()));
  await p.waitForFunction(() => { const s = document.getElementById('insShow'); return s && getComputedStyle(s).display !== 'none'; }, null, { timeout: 30000 }).catch(() => {});
  await shot('b45_kept_day');
  // the card's chips lead to each part's row
  await p.evaluate(() => [...document.querySelectorAll('#insMade .ins-chip')].find(c => c.textContent === 'NASA SRTM').click()); await p.waitForTimeout(300);
  ok(await p.evaluate(() => window.IngInstrumenta.state().sel) === 'srtm' && await p.evaluate(() => window.IngInstrumenta.state().tab) === 'lib', 'NASA SRTM on the card opens its row among the Libraries');
  // NASA SRTM
  const srtm = await p.evaluate(() => ({ sub: document.querySelector('#insDet .ins-top .sub').textContent, chips: [...document.querySelectorAll('#insDet > .ins-det > .ins-chips .ins-chip')].map(c => c.textContent),
    keys: [...document.querySelectorAll('#insSiteKeys .ins-k')].map(k => k.textContent), credit: (document.querySelector('#insSite .ins-credit') || {}).textContent, q: !!document.getElementById('insSiteQ') }));
  ok(srtm.sub === 'Free to download · public domain, with its credit' && JSON.stringify(srtm.chips) === '["Public domain","From the AWS Terrain Tiles","With Blender 4.5 LTS"]'
    && JSON.stringify(srtm.keys) === '["The AWS Terrain Tiles","NASA\'s page on the mission"]' && srtm.credit === 'SRTM data courtesy of the U.S. Geological Survey, as the AWS Terrain Tiles ask.' && !srtm.q,
    'NASA SRTM: its licence, its credit, where it comes from and its two keys', JSON.stringify(srtm));
  await p.evaluate(() => [...document.querySelectorAll('#insDet > .ins-det > .ins-chips .ins-chip')][0].click()); await p.waitForTimeout(200);
  ok((await toasts()).some(t => /SRTM data courtesy of the U\.S\. Geological Survey/.test(t) && /beyond the United States/.test(t)), 'its licence chip says the credit asked for, and the copyright kept abroad', JSON.stringify((await toasts()).slice(-1)));
  await shot('srtm_day');
  await p.evaluate(() => document.querySelectorAll('#insSiteKeys .ins-k')[0].click()); await p.waitForTimeout(200);
  await p.evaluate(() => document.querySelectorAll('#insSiteKeys .ins-k')[1].click()); await p.waitForTimeout(200);
  let sites = (await calls()).filter(c => c.startsWith('site '));
  ok(sites[0] === 'site https://registry.opendata.aws/terrain-tiles/' && sites[1] === 'site https://www.earthdata.nasa.gov/data/instruments/srtm', 'its keys open its own pages in the browser', JSON.stringify(sites));
  await p.evaluate(() => [...document.querySelectorAll('#insDet .ins-card')].find(c => /With Blender 4\.5 LTS/.test(c.querySelector('h4').textContent)).click()); await p.waitForTimeout(300);
  ok(await p.evaluate(() => window.IngInstrumenta.state().sel) === 'blender45', 'its With Blender 4.5 LTS card leads to Blender 4.5 LTS');
  // Wikimedia Commons
  await tab(3); await p.waitForTimeout(300);
  r = await rows();
  console.log('libraries:', JSON.stringify(r));
  ok(JSON.stringify(r) === JSON.stringify(['Poly Haven | Free · CC0 · polyhaven.com', 'ambientCG | Free · CC0 · ambientcg.com', 'Sketchfab | Free · CC BY · sketchfab.com',
    'NASA SRTM | Free · Public domain · the AWS Terrain Tiles', 'Wikimedia Commons | Free · Each its own licence · commons.wikimedia.org']), 'Libraries: the three, then NASA SRTM and Wikimedia Commons', JSON.stringify(r));
  await pick('Wikimedia Commons'); await p.waitForTimeout(300);
  const wc = await p.evaluate(() => ({ chips: [...document.querySelectorAll('#insDet > .ins-det > .ins-chips .ins-chip')].map(c => c.textContent), ph: (document.getElementById('insSiteQ') || {}).placeholder,
    what: document.querySelector('#insDet .ins-what').textContent }));
  ok(JSON.stringify(wc.chips) === '["Each its own licence","From commons.wikimedia.org","With FFmpeg"]' && wc.ph === 'Search Wikimedia Commons: waterfall, river, rain…' && /David Nind/.test(wc.what),
    'Wikimedia Commons: its licences, its search, and the film of the falls credited', JSON.stringify(wc));
  await p.fill('#insSiteQ', 'waterfall'); await p.press('#insSiteQ', 'Enter'); await p.waitForTimeout(300);
  sites = (await calls()).filter(c => c.startsWith('site '));
  ok(sites[sites.length - 1] === 'site https://commons.wikimedia.org/w/index.php?title=Special:MediaSearch&type=video&search=waterfall', 'its search opens Wikimedia Commons with her words only', sites[sites.length - 1]);
  await shot('commons_day');
  await p.evaluate(() => [...document.querySelectorAll('#insDet .ins-card')].find(c => /With FFmpeg/.test(c.querySelector('h4').textContent)).click()); await p.waitForTimeout(300);
  ok(await p.evaluate(() => window.IngInstrumenta.state().sel) === 'ffmpeg', 'its With FFmpeg card leads to FFmpeg');
  // Python
  await tab(0); await pick('Python'); await p.waitForTimeout(300);
  const py = await p.evaluate(() => ({ sub: document.querySelector('#insDet .ins-top .sub').textContent, k: [...document.querySelectorAll('#insActs .ins-k')].map(k => k.textContent),
    chips: [...document.querySelectorAll('#insDet .ins-chip')].map(c => c.textContent) }));
  ok(py.sub === 'PSF, BSD and MIT-CMU licences' && JSON.stringify(py.k) === '["Get it"]', 'Python: its three licences, and Get it', JSON.stringify(py));
  ok(py.chips.includes('PSF, BSD and MIT-CMU licences') && !py.chips.includes('PSF, BSD and MIT-CMU licence'), 'its licence chip names them as licences', JSON.stringify(py.chips));
  await key('Get it'); await p.waitForTimeout(200);
  ok((await toasts()).slice(-1)[0] === 'Python comes to Opes in a later build. Blender 4.5 LTS already carries Python and NumPy inside it, so its scripts run there.', 'which says Python comes in a later build, and that Blender 4.5 LTS carries it', (await toasts()).slice(-1)[0]);
  await shot('python_day');
  // Blender: its libraries card still names the three that dress its scenes, and its render is its own
  await pick('Blender'); await p.waitForTimeout(300);
  const lf = await p.evaluate(() => { const c = [...document.querySelectorAll('#insDet .ins-card')].find(x => /Libraries for Blender|Light and surfaces for it/.test(x.querySelector('h4').textContent)); return c && { line: c.querySelector('.line').textContent, n: c.querySelectorAll('.ins-chip').length }; });
  ok(lf && /three libraries/.test(lf.line) && lf.n === 3, "Blender's libraries card still names the three that dress its scenes", JSON.stringify(lf));
  await key('Get it'); ok(await kept('blender'), 'Blender kept');
  await p.waitForTimeout(400);
  await p.evaluate(() => document.getElementById('insGo').click()); await p.waitForTimeout(400);
  ok((await calls()).filter(c => /^render /.test(c)).slice(-1)[0] === 'render blender final', "a render from Blender's card is asked of Blender", JSON.stringify(await calls()));
  // Night: the same parts, each word readable
  const readable = async (what) => { const all = await p.evaluate(READ); const low = all.filter(x => x.r < 4.5); ok(all.length > 5 && !low.length, what + ': every word readable (at least 4.5 to 1)', JSON.stringify(low.slice(0, 6))); };
  await pick('Blender 4.5 LTS'); await p.waitForTimeout(300); await readable('Blender 4.5 LTS by Day');
  await tab(3); await pick('NASA SRTM'); await p.waitForTimeout(300); await readable('NASA SRTM by Day');
  await p.evaluate(() => { try { toggleTheme(); } catch (e) {} });
  await p.waitForTimeout(900);
  ok(await p.evaluate(() => document.body.getAttribute('data-theme')) === 'night', 'Night');
  await p.waitForTimeout(300); await shot('srtm_night'); await readable('NASA SRTM by Night');
  await pick('Wikimedia Commons'); await p.waitForTimeout(300); await shot('commons_night'); await readable('Wikimedia Commons by Night');
  await tab(0); await pick('Blender 4.5 LTS'); await p.waitForTimeout(300); await shot('b45_night'); await readable('Blender 4.5 LTS by Night');
  // the card of what made La Citadelle is on Blender 4.5 LTS's side, so it is read before Python is chosen
  const look = await p.evaluate(() => { const c = document.getElementById('insMade'); if (!c) return null; const s = getComputedStyle(c); return { bg: s.backgroundColor, img: s.backgroundImage.slice(0, 60) }; });
  console.log('the card by Night:', JSON.stringify(look));
  ok(!!look, 'the card of what made La Citadelle is there by Night');
  await pick('Python'); await p.waitForTimeout(300); await shot('python_night'); await readable('Python by Night');
  ok(errs.length === 0, 'no page error (an Apple silicon Mac)', errs.join(' | '));
  await ctx.close();
  // ---------------- an Intel Mac: Blender above is already 4.5 LTS; one copy serves both rows
  ({ ctx, p, errs } = await open('mac-x64'));
  await tab(0); await p.waitForTimeout(300);
  r = await rows();
  ok(r[1] === 'Blender 4.5 LTS | Comes with Blender on this Mac', 'an Intel Mac: Blender 4.5 LTS comes with Blender', JSON.stringify(r));
  await pick('Blender 4.5 LTS'); await p.waitForTimeout(300);
  ok(JSON.stringify(await keys()) === JSON.stringify(['Get Blender above']), 'its one key: Get Blender above', JSON.stringify(await keys()));
  const kline = await p.evaluate(() => document.querySelector('#insKeep .line').textContent);
  ok(kline === 'On this Mac, Blender is already 4.5 LTS: Blender makes no newer build for an Intel Mac, so one copy serves both rows.', 'its Kept card says why', kline);
  await shot('b45_intel_day');
  await key('Get Blender above'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => window.IngInstrumenta.state().sel) === 'blender', 'which leads to Blender');
  await key('Get it'); ok(await kept('blender'), 'Blender (4.5.18 here) kept');
  await p.waitForTimeout(400);
  await pick('Blender 4.5 LTS'); await p.waitForTimeout(300);
  r = await rows();
  k = await keys();
  ok(r[1] === 'Blender 4.5 LTS | The same copy as Blender, on this Mac' && JSON.stringify(k) === JSON.stringify(['Open', RK, 'Go to Blender']), 'then: the same copy as Blender; Open, ' + RK + ', Go to Blender, and no Remove', JSON.stringify({ r: r[1], k }));
  ok(!(await calls()).includes('get blender45'), 'nothing is got twice');
  await p.evaluate(() => document.getElementById('insGo').click()); await p.waitForTimeout(400);
  ok((await calls()).some(c => /^render blender45 /.test(c)), 'its render is asked of Blender 4.5 LTS (the app uses the one copy)', JSON.stringify(await calls()));
  await p.evaluate(() => { try { toggleTheme(); } catch (e) {} }); await p.waitForTimeout(900);
  await shot('b45_intel_night'); await readable('Blender 4.5 LTS on an Intel Mac by Night');
  ok(errs.length === 0, 'no page error (an Intel Mac)', errs.join(' | '));
  await ctx.close();
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})();
