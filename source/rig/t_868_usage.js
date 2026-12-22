// node rig/t_868_usage.js <page url> <out dir> built [--phx] [--dsf2]     (a built page: Ingenium 8.68 or Phaistos 3.62 and later)
// node rig/t_868_usage.js <page url> <out dir> <r451.js> [<phaistos css>] [--phx] [--dsf2]     (an older page, with the module laid on it)
// The Usage panel (modules/r451.js; her approval, 22 December 2026: "I approve of the previews, please build it into the app").
// The usage key and its panel, against stand-in services that answer with INVENTED figures in the shapes their documentation gives.
// Pictures of each look (for my own checks and, cropped, for her preview), every word's contrast, every bar's contrast, page errors.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2).filter(a => !a.startsWith('--'));
const [PAGE, OUT, MOD, PCSS] = args, PHX = process.argv.includes('--phx'), DSF = process.argv.includes('--dsf2') ? 2 : 1;
fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const K = { oll: 'oll-test-key-0002-bbbb', or: 'sk-or-test-key-cccc', kimi: 'sk-kimi-test-key-dddd', ant: 'sk-ant-test-key-eeee', gem: 'gem-test-key-gggg' };
const OWNER = { [K.oll]: 'ollama.com', [K.or]: 'openrouter.ai', [K.kimi]: 'api.moonshot.ai', [K.ant]: 'api.anthropic.com', [K.gem]: 'generativelanguage.googleapis.com' };
const iso = (ms) => new Date(Date.now() + ms).toISOString();
const seen = [];
function keyOf(h) { const a = h['x-api-key'] || h['authorization'] || h['Authorization'] || h['x-goog-api-key'] || ''; return String(a).replace(/^Bearer\s+/i, ''); }
function service(url, key) {
  const u = new URL(url), j = (status, o, extra) => ({ status, ctype: 'application/json', body: JSON.stringify(o), limits: extra || null });
  if (u.host === 'ollama.com' && u.pathname === '/api/balance')
    return key === K.oll ? j(200, { included: { session: { remaining_percent: 64, resets_at: iso((2 * 60 + 14) * 60e3 + 30e3) }, weekly: { remaining_percent: 36, resets_at: '2026-12-25T09:00:00Z' } } }) : j(401, { error: 'unauthorized' });
  if (u.host === 'ollama.com' && u.pathname === '/api/usage') { const d = u.searchParams.get('range') === '24h';
    return j(200, { totals: d ? { request_count: 42, usage_usd: 1.84, input_tokens: 182000, output_tokens: 36500 } : { request_count: 311, usage_usd: 12.4, input_tokens: 1420000, output_tokens: 288000 }, buckets: [] }); }
  if (u.host === 'ollama.com' && u.pathname === '/api/chat')
    return { status: 200, ctype: 'application/x-ndjson', body: JSON.stringify({ message: { role: 'assistant', content: 'Hello.' }, done: false }) + '\n' + JSON.stringify({ done: true, prompt_eval_count: 1830, eval_count: 412 }) + '\n' };
  if (u.host === 'openrouter.ai' && u.pathname === '/api/v1/key')
    return j(200, { data: { limit: 20, limit_remaining: 7.6, limit_reset: 'monthly', usage: 12.4, usage_daily: 0.75, usage_weekly: 4.2, usage_monthly: 12.4, is_free_tier: false, free_model_daily_requests: { limit: 1000, remaining: 880, used: 120 } } });
  if (u.host === 'api.moonshot.ai' && u.pathname === '/v1/users/me/balance')
    return j(200, { code: 0, data: { available_balance: 49.58894, voucher_balance: 46.58893, cash_balance: 3.00001 }, scode: '0x0', status: true });
  if (u.host === 'api.anthropic.com' && u.pathname === '/v1/messages') {
    const ev = (t, o) => 'event: ' + t + '\ndata: ' + JSON.stringify(o) + '\n\n';
    return { status: 200, ctype: 'text/event-stream', body: ev('message_start', { type: 'message_start', message: { usage: { input_tokens: 3200, output_tokens: 1 } } })
      + ev('content_block_delta', { type: 'content_block_delta', index: 0, delta: { type: 'text_delta', text: 'Hello.' } })
      + ev('message_delta', { type: 'message_delta', delta: { stop_reason: 'end_turn' }, usage: { output_tokens: 412 } }) + ev('message_stop', { type: 'message_stop' }),
      limits: { 'anthropic-ratelimit-requests-limit': '50', 'anthropic-ratelimit-requests-remaining': '47', 'anthropic-ratelimit-requests-reset': iso(40e3),
        'anthropic-ratelimit-input-tokens-limit': '30000', 'anthropic-ratelimit-input-tokens-remaining': '26800', 'anthropic-ratelimit-input-tokens-reset': iso(35e3),
        'anthropic-ratelimit-output-tokens-limit': '8000', 'anthropic-ratelimit-output-tokens-remaining': '7588', 'anthropic-ratelimit-output-tokens-reset': iso(20e3) } }; }
  return j(404, { error: 'not found' });
}
const HOSTS = ['ollama.com', 'openrouter.ai', 'api.moonshot.ai', 'api.anthropic.com', 'generativelanguage.googleapis.com'];
const CORS = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': 'GET, POST, OPTIONS' };
const READ = () => {
  const num = (c) => (c.match(/[\d.]+/g) || []).map(Number);
  const lum = (m) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]); };
  const under = (e) => { const layers = []; for (let x = e; x; x = x.parentElement) { const s = getComputedStyle(x); const a = num(s.backgroundColor);
      if (s.backgroundImage && s.backgroundImage !== 'none' && /gradient/.test(s.backgroundImage)) { const cs = (s.backgroundImage.match(/rgba?\([^)]*\)/g) || []).map(num); if (cs.length) { const c = cs.reduce((a2, b2) => lum(a2) < lum(b2) ? a2 : b2); const isN = document.body.getAttribute('data-theme') === 'night'; const pickc = isN ? cs.reduce((a2, b2) => lum(a2) > lum(b2) ? a2 : b2) : c; layers.push(pickc.length > 3 ? pickc : pickc.concat([1])); if (!(pickc.length > 3 && pickc[3] < 0.99)) break; } }
      if (a.length >= 3 && (a.length < 4 || a[3] > 0)) { layers.push(a); if (a.length < 4 || a[3] >= 0.99) break; } }
    let c = document.body.getAttribute('data-theme') === 'night' ? [20, 20, 30] : [255, 255, 255];
    if (layers.length && (layers[layers.length - 1].length < 4 || layers[layers.length - 1][3] >= 0.99)) c = layers.pop().slice(0, 3);
    for (let i = layers.length - 1; i >= 0; i--) { const L = layers[i], al = L[3]; c = [0, 1, 2].map(k => L[k] * al + c[k] * (1 - al)); }
    return c; };
  const ratio = (fg, bg) => { const l1 = lum(fg), l2 = lum(bg); return Math.round((Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05) * 100) / 100; };
  const out = []; const root = document.getElementById('usMenu');
  root.querySelectorAll('span,div,dt,dd,b,button').forEach((e) => {
    if (!e.offsetParent || !e.textContent.trim() || e.classList.contains('us-bar')) return;
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); if (!own) return;
    out.push({ t: e.textContent.trim().slice(0, 40), r: ratio(num(getComputedStyle(e).color), under(e)) }); });
  const bars = [...root.querySelectorAll('.us-bar')].map((b) => { const i = b.querySelector('i'); const fi = getComputedStyle(i).backgroundImage; const cs = (fi.match(/rgba?\([^)]*\)/g) || []).map(num);
    const t = num(getComputedStyle(b).backgroundColor), back = under(b.parentElement); const al = t.length > 3 ? t[3] : 1; const tc = [0, 1, 2].map(k => t[k] * al + back[k] * (1 - al));
    return { t: b.getAttribute('aria-label').slice(0, 40), fill: fi.slice(0, 80), r: Math.min(...cs.map(c => ratio(c, tc))) }; });
  const face = getComputedStyle(root).backgroundColor + ' ' + getComputedStyle(root).backgroundImage.slice(0, 60);
  return { words: out, bars, face };
};
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: DSF, locale: 'en-GB', timezoneId: 'Europe/London' });
  await ctx.addInitScript(() => { window.pywebview = { api: { relay_key: () => Promise.resolve('relay-test-key') } }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  for (const h of HOSTS) await ctx.route('https://' + h + '/**', async (route) => { const r = route.request();
    if (r.method() === 'OPTIONS') return route.fulfill({ status: 204, headers: CORS });
    const hd = r.headers(), key = keyOf(hd); seen.push({ via: 'page', host: h, path: new URL(r.url()).pathname, key });
    const a = service(r.url(), key); const headers = Object.assign({}, CORS, { 'content-type': a.ctype }, a.limits || {});
    if (a.limits) headers['access-control-expose-headers'] = Object.keys(a.limits).join(', ');
    return route.fulfill({ status: a.status, headers, body: a.body }); });
  await ctx.route('**/_relay', async (route) => { const r = route.request(); let q = {}; try { q = JSON.parse(r.postData() || '{}'); } catch (e) {}
    const u = new URL(q.url), key = keyOf(q.headers || {}); seen.push({ via: 'relay', host: u.host, path: u.pathname, key });
    const a = service(q.url, key); const headers = { 'content-type': a.ctype, 'x-upstream-status': String(a.status) };
    if (a.limits) headers['x-upstream-limits'] = JSON.stringify(a.limits);
    return route.fulfill({ status: 200, headers, body: a.body }); });
  await p.goto(PAGE, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(500);
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(500);
  const BUILT = MOD === 'built';
  if (BUILT) ok(await p.evaluate(() => !!(window.IngUsage && window.IngUsage.addKey)), 'the built page carries the Usage panel (IngUsage)');
  else { const src = fs.readFileSync(MOD, 'utf8'); const css = src.split(/<style[^>]*>/)[1].split('</style>')[0], js = src.split('<script>')[1].split('</script>')[0];
    await p.addStyleTag({ content: css }); if (PCSS) await p.addStyleTag({ content: fs.readFileSync(PCSS, 'utf8') });
    await p.addScriptTag({ content: js }); }
  // no name in any picture: the greeting says only the time of day
  await p.addStyleTag({ content: '.us-test-hide{visibility:hidden!important}' });
  await p.evaluate((K) => { const at = Date.now(); state.cxKept = [
      { id: 'ollama-cloud|https://ollama.com', provider: 'ollama-cloud', base: 'https://ollama.com', key: K.oll, model: 'gpt-oss:120b', models: [], at },
      { id: 'openrouter|https://openrouter.ai/api/v1', provider: 'openrouter', base: 'https://openrouter.ai/api/v1', key: K.or, model: 'stand-in', models: [], at },
      { id: 'anthropic|https://api.anthropic.com', provider: 'anthropic', base: 'https://api.anthropic.com', key: K.ant, model: 'stand-in', models: [], at },
      { id: 'moonshot|https://api.moonshot.ai/v1', provider: 'moonshot', base: 'https://api.moonshot.ai/v1', key: K.kimi, model: 'stand-in', models: [], at },
      { id: 'gemini|https://generativelanguage.googleapis.com/v1beta/openai', provider: 'gemini', base: 'https://generativelanguage.googleapis.com/v1beta/openai', key: K.gem, model: 'stand-in', models: [], at },
      { id: 'ollama-local|http://localhost:11434', provider: 'ollama-local', base: 'http://localhost:11434', key: '', model: 'stand-in', models: [], at }];
    state.cloud = Object.assign({}, state.cloud || {}, { provider: 'ollama-cloud', base: 'https://ollama.com', key: K.oll, model: 'gpt-oss:120b', on: true });
    try { saveState(); } catch (e) {} try { go('chat'); } catch (e) {} }, K);
  await p.waitForTimeout(1500);
  // two answers, as on her computer: one from Ollama Cloud, one from the Claude API (its limits a minute come back with it)
  await p.evaluate(async (K) => {
    await netFetch('https://ollama.com/api/chat', { method: 'POST', headers: { 'Authorization': 'Bearer ' + K.oll, 'content-type': 'application/json' }, body: '{"model":"gpt-oss:120b","stream":true,"messages":[{"role":"user","content":"Hello"}]}', onChunk: () => {} });
    await netFetch('https://api.anthropic.com/v1/messages', { method: 'POST', headers: { 'x-api-key': K.ant, 'anthropic-version': '2023-06-01', 'content-type': 'application/json' }, body: '{"model":"stand-in","stream":true,"max_tokens":64,"messages":[{"role":"user","content":"Hello"}]}', onChunk: () => {} });
  }, K);
  await p.waitForTimeout(800);
  const hideName = () => p.evaluate(() => { document.querySelectorAll('h1,h2,div,p,span').forEach((e) => { if (e.children.length < 3 && /^\s*Good (morning|afternoon|evening|night)\b/.test(e.textContent) && e.textContent.length < 60) e.classList.add('us-test-hide'); }); });
  const keyInfo = () => p.evaluate(() => { const k = document.querySelector('#page-chat .composer-bar .us-key'); if (!k) return null; const r = k.getBoundingClientRect();
    return { txt: k.textContent, label: k.getAttribute('aria-label'), w: Math.round(r.width), cls: k.className, before: (k.parentNode.nextElementSibling || {}).id || '' }; });
  const shotPanel = async (name, anchorSel) => {
    await hideName();
    // a picture of the panel alone: the pointer rests on the panel's title (no pointer card), and the app's own notices are put away
    await p.evaluate(() => { const t = document.getElementById('ingToast'); if (t) t.classList.add('us-test-hide'); document.querySelectorAll('.tip-card,.ing-tip,[role=tooltip]').forEach(e => e.classList.add('us-test-hide')); });
    { const tb = await p.evaluate(() => { const t = document.querySelector('#usMenu .us-title'); if (!t) return null; const r = t.getBoundingClientRect(); return { x: r.left + 4, y: r.top + r.height / 2 }; }); if (tb) { await p.mouse.move(tb.x, tb.y); await p.waitForTimeout(350); } }
    const box = await p.evaluate((sel) => { const m = document.getElementById('usMenu'), a = document.querySelector(sel); const r1 = m.getBoundingClientRect(), r2 = a.getBoundingClientRect();
      const x0 = Math.min(r1.left, r2.left) - 24, y0 = Math.min(r1.top, r2.top) - 20, x1 = Math.max(r1.right, r2.right) + 24, y1 = Math.max(r1.bottom, r2.bottom) + 20; return { x0, y0, x1, y1 }; }, anchorSel);
    const clip = { x: Math.max(0, box.x0), y: Math.max(0, box.y0), width: Math.min(1280, box.x1) - Math.max(0, box.x0), height: Math.min(900, box.y1) - Math.max(0, box.y0) };
    await p.screenshot({ path: path.join(OUT, name + '.png'), clip });
  };
  const setLook = async (night, pal) => { await p.evaluate(({ night, pal }) => { if (pal) document.documentElement.setAttribute('data-phx-pal', pal); const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night) toggleTheme(); }, { night, pal }); await p.waitForTimeout(700); };
  const openKey = async (sel) => { await p.evaluate(() => { try { window.IngUsage.close(); } catch (e) {} }); await p.waitForTimeout(150); await p.click(sel); await p.waitForTimeout(1200); };
  const check = async (tag) => { const r = await p.evaluate(READ); const low = r.words.filter(x => x.r < 4.5), lowb = r.bars.filter(x => x.r < 3);
    ok(r.words.length > 12 && !low.length, tag + ': every word at least 4.5 to 1 (' + r.words.length + ' read; lowest ' + Math.min(...r.words.map(x => x.r)) + ')', JSON.stringify(low.slice(0, 5)));
    ok(r.bars.length >= 2 && !lowb.length, tag + ': every bar at least 3 to 1 against its track (lowest ' + Math.min(...r.bars.map(x => x.r)) + ')', JSON.stringify(lowb.slice(0, 4)));
    return r; };
  let k = await keyInfo();
  console.log('key:', JSON.stringify(k));
  ok(k && /^\d+%$/.test(k.txt) && k.before === 'chatModelBtn', 'the key sits in the chat textbox, before Who answers, with the share used', JSON.stringify(k));
  const looks = PHX ? [['sky', false], ['sky', true], ['blush', false], ['blush', true], ['lemon', false], ['peach', false]] : [['', false], ['', true]];
  const faces = {}, fillsBy = {};
  for (const [pal, night] of looks) {
    await setLook(night, pal);
    await openKey('#page-chat .composer-bar .us-key');
    const tag = (PHX ? 'phx_' + pal + '_' : 'ing_') + (night ? 'night' : 'day');
    const r = await check(tag); faces[tag] = r.face; if (!night) fillsBy[tag] = (r.bars[0] || {}).fill || '';
    await shotPanel('panel_' + tag, '#page-chat .composer');
  }
  // Day and Night each have their own face in every palette (Phaistos's Day panels are white in all four palettes, as its Effort panel is;
  // its palettes differ by their colours, read as the bars' own colour below)
  const pals = [...new Set(looks.map(l => l[0]))];
  const dnPals = pals.filter(pl => looks.some(l => l[0] === pl && l[1]) && looks.some(l => l[0] === pl && !l[1]));
  ok(dnPals.length && dnPals.every(pl => { const t = (PHX ? 'phx_' + pl + '_' : 'ing_'); return faces[t + 'day'] !== faces[t + 'night']; }), 'Day and Night each have their own panel face', JSON.stringify(faces));
  if (PHX) { const fills = Object.values(fillsBy); ok(new Set(fills).size === fills.length, 'each palette by Day has its own bar colour', JSON.stringify(fillsBy)); }
  const txt = await p.evaluate(() => document.getElementById('usMenu').innerText);
  console.log('---- panel words ----\n' + txt + '\n---------------------');
  ok(/Current session/.test(txt) && /36% used/.test(txt) && /Resets in 2 hr 14 min/.test(txt) && /This week/.test(txt) && /64% used/.test(txt) && /Resets Fri 25 Dec, 09:00/.test(txt), 'the service answering now: Current session and This week, each with its share used and its reset', txt.slice(0, 300));
  ok(/OpenRouter/.test(txt) && /Claude API/.test(txt) && /Kimi/.test(txt) && /Gemini/.test(txt), 'the other services, one row each');
  ok(/Claude usage/.test(txt) && /ChatGPT/.test(txt), 'Claude and ChatGPT: where their plans show their limits');
  // a row opens that service in full
  await p.evaluate(() => { const r = [...document.querySelectorAll('#usMenu .us-row')].find(x => /OpenRouter/.test(x.textContent)); r.click(); }); await p.waitForTimeout(900);
  const t2 = await p.evaluate(() => document.getElementById('usMenu').innerText);
  ok(/This key's limit/.test(t2) && /62% used/.test(t2) && /\$12\.40 of \$20\.00 · Resets each month/.test(t2) && /Free models today/.test(t2), 'pressing OpenRouter shows it in full', t2.slice(0, 260));
  await shotPanel('panel_' + (PHX ? 'phx_peach_day' : 'ing_night') + '_openrouter', '#page-chat .composer');
  await p.evaluate(() => { const r = [...document.querySelectorAll('#usMenu .us-row')].find(x => /Claude API/.test(x.textContent)); r.click(); }); await p.waitForTimeout(900);
  const t3 = await p.evaluate(() => document.getElementById('usMenu').innerText);
  ok(/Requests a minute/.test(t3) && /6% used/.test(t3) && /Input tokens a minute/.test(t3) && /11% used/.test(t3), 'pressing the Claude API shows its limits a minute', t3.slice(0, 260));
  await shotPanel('panel_' + (PHX ? 'phx_peach_day' : 'ing_night') + '_claude', '#page-chat .composer');
  // Who answers, in the top bar: the row, and the panel dropping down from it
  await setLook(false, PHX ? 'sky' : '');
  await p.evaluate(() => { try { window.IngUsage.close(); } catch (e) {} try { go('home'); } catch (e) {} window.scrollTo(0, 0); }); await p.waitForTimeout(400);
  await p.evaluate(() => window.IngWho.pop()); await p.waitForTimeout(600);
  const wa = await p.evaluate(() => { const r = document.querySelector('#waPop .us-wa'); return r && r.textContent; });
  ok(wa && /^Usage/.test(wa) && /this week 64% used/.test(wa), 'Who answers: a Usage row with the service at a glance', wa);
  await hideName();
  const wp = await p.evaluate(() => { const r = document.getElementById('waPop').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; });
  await p.screenshot({ path: path.join(OUT, 'who_' + (PHX ? 'phx_sky' : 'ing') + '_day.png'), clip: { x: Math.max(0, wp.x - 30), y: 0, width: Math.min(1280 - Math.max(0, wp.x - 30), wp.w + 60), height: Math.min(900, wp.y + wp.h + 24) } });
  await p.evaluate(() => document.querySelector('#waPop .us-wa').click()); await p.waitForTimeout(1200);
  const dn = await p.evaluate(() => { const m = document.getElementById('usMenu'), a = document.getElementById('activeModelPill'); return { open: !m.hidden, down: m.classList.contains('down'), below: m.getBoundingClientRect().top >= a.getBoundingClientRect().bottom }; });
  ok(dn.open && dn.down && dn.below, 'its row opens the panel, dropping down from the top bar', JSON.stringify(dn));
  await shotPanel('panel_' + (PHX ? 'phx_sky' : 'ing') + '_day_top', '#activeModelPill');
  if (PHX) {   // the Home textbox: the same key, its panel
    await p.evaluate(() => { try { window.IngUsage.close(); } catch (e) {} try { go('home'); } catch (e) {} });
    await p.waitForTimeout(900);
    const hk = await p.evaluate((built) => { const bar = document.querySelector('.phx-ask-bar'); if (!bar) return 'no bar';
      const k = built ? bar.querySelector('.us-key') : window.IngUsage.addKey(bar, bar.querySelector('.phx-ask-send')); if (!k) return 'no key in the ask bar';
      k.scrollIntoView({ block: 'center' }); return !!k; }, BUILT);
    ok(hk === true, 'Phaistos Home: the key in its textbox', String(hk));
    await p.waitForTimeout(500);
    await openKey('.phx-ask-bar .us-key');
    await check('phx_sky_day_home');
    await shotPanel('panel_phx_sky_day_home', '.phx-ask');
    await setLook(true, 'sky'); await openKey('.phx-ask-bar .us-key'); await check('phx_sky_night_home'); await shotPanel('panel_phx_sky_night_home', '.phx-ask');
    const named = await p.evaluate(() => /Ingenium/.test(document.getElementById('usMenu').textContent));
    ok(!named, 'Phaistos: the panel names no other app');
  }
  ok(seen.every(s => OWNER[s.key] === s.host), 'each key went only to its own service', JSON.stringify(seen.filter(s => OWNER[s.key] !== s.host).slice(0, 3)));
  const kept = await p.evaluate(() => JSON.stringify(state.usage868));
  ok(!Object.values(K).some(x => kept.includes(x)) && !/Hello/.test(kept), 'the app keeps figures only: no key, no message', kept.slice(0, 200));
  ok(!errs.length, 'no page error', JSON.stringify(errs.slice(0, 4)));
  console.log(pass + ' of ' + (pass + fail) + (fail ? '  (' + fail + ' failed)' : ''));
  await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the test stopped: ' + (e && e.stack || e)); process.exit(1); });
