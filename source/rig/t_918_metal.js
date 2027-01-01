// Ingenium 9.18: every instrument on the 3D head cards in one and the same gold, and a key on each head card that turns every instrument
// to silver and back. The owner's words (1 January 2027): "All of the instruments need to match and have the same gold colour and be
// changeable from gold to silver on the 3D header card. Right now only some are in gold and the rest are in silver and that is no okay."
// And: "The Full and Gift editions seems to be missing key features and updates ... I WAS VERY CLEAR ABOUT WANTING FULL PARITY ACROSS THE
// BUILDS AND EDITIONS." So, in the edition given, and in another person's profile on the master page:
//   - each head with a metal instrument is there, with one key of its own (none on Home, whose orrery she wants without gold);
//   - the instruments stand in gold at first; one press on any head's key turns every instrument and every key to silver, kept with the
//     app's choices and on this device; by Night too; a second press brings the gold back; the choice is kept when the app opens again;
//   - on each head, the instrument itself is gold in gold and silver in silver, by Day and by Night (so no head is left in one metal);
//   - the key overlaps nothing, and says what it does in each of the eight languages; no page error.
//   node rig/t_918_metal.js <page url> <out folder> <master|full|gift|demo> [guest]     (SCALE=2 for pictures at twice the size)
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const [URL0, OUT, ED, MODE] = process.argv.slice(2);
const GUEST = MODE === 'guest', SCALE = Number(process.env.SCALE || 1);   // SCALE=2: the pictures for the owner
fs.mkdirSync(OUT, { recursive: true });
const HEADS = { master: ['models', 'blend', 'guide', 'settings', 'build', 'lector', 'career', 'instrumenta', 'fabrica'] };
HEADS.full = HEADS.master;
HEADS.gift = HEADS.demo = ['models', 'blend', 'guide', 'settings', 'build', 'instrumenta'];   // editions.py: Lector, Vocatio and Fabrica are hers and the full edition's
if (!HEADS[ED]) { console.log('usage: t_918_metal.js <page url> <out folder> <master|full|gift|demo> [guest]'); process.exit(2); }
const LANGS = ['en', 'fr', 'ht', 'es', 'pt', 'it', 'nl', 'de'];
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 300))); };

// a PNG as Playwright writes it (8 bits, not interlaced), read into RGBA
function png(buf) {
  let i = 8, w = 0, h = 0, bd = 0, ct = 0; const idat = [];
  while (i < buf.length) {
    const len = buf.readUInt32BE(i), type = buf.toString('ascii', i + 4, i + 8), d = buf.subarray(i + 8, i + 8 + len);
    if (type === 'IHDR') { w = d.readUInt32BE(0); h = d.readUInt32BE(4); bd = d[8]; ct = d[9]; if (d[12]) throw new Error('interlaced'); }
    else if (type === 'IDAT') idat.push(d); else if (type === 'IEND') break;
    i += 12 + len;
  }
  const bpp = { 6: 4, 2: 3, 0: 1, 4: 2 }[ct]; if (bd !== 8 || !bpp) throw new Error('png ' + bd + '/' + ct);
  const raw = zlib.inflateSync(Buffer.concat(idat)), st = w * bpp, px = new Uint8Array(w * h * 4);
  let prev = new Uint8Array(st), cur = new Uint8Array(st), p = 0;
  for (let y = 0; y < h; y++) {
    const f = raw[p++];
    for (let x = 0; x < st; x++) {
      const a = x >= bpp ? cur[x - bpp] : 0, b = prev[x], c = x >= bpp ? prev[x - bpp] : 0, v = raw[p++];
      let r = v;
      if (f === 1) r = v + a; else if (f === 2) r = v + b; else if (f === 3) r = v + ((a + b) >> 1);
      else if (f === 4) { const pa = Math.abs(b - c), pb = Math.abs(a - c), pc = Math.abs(a + b - 2 * c); r = v + (pa <= pb && pa <= pc ? a : pb <= pc ? b : c); }
      cur[x] = r & 255;
    }
    for (let x = 0; x < w; x++) { const o = (y * w + x) * 4, q = x * bpp; if (bpp >= 3) { px[o] = cur[q]; px[o + 1] = cur[q + 1]; px[o + 2] = cur[q + 2]; } else { px[o] = px[o + 1] = px[o + 2] = cur[q]; } px[o + 3] = 255; }
    const t = prev; prev = cur; cur = t;
  }
  return { w, h, px };
}
// how much of a head's picture is gold (the key's own box left out): a gold pixel has red over green over blue, with warmth to it.
// The card behind is the same in both metals, so what the gold picture has more of is the instrument's own gold.
function goldShare(buf, keyBox) {
  const A = png(buf); let n = 0, all = 0;
  for (let y = 0; y < A.h; y++) for (let x = 0; x < A.w; x++) {
    if (keyBox && x >= keyBox[0] && x < keyBox[2] && y >= keyBox[1] && y < keyBox[3]) continue;
    const o = (y * A.w + x) * 4, r = A.px[o], g = A.px[o + 1], b = A.px[o + 2]; all++;
    if (r >= 70 && r - b >= 40 && r - g >= 8 && g - b >= 12) n++;
  }
  return all ? n / all : 0;
}
function metalShift(goldShot, silverShot) {
  if (!goldShot || !silverShot) return null;
  const g = goldShare(goldShot.buf, goldShot.keyBox), s = goldShare(silverShot.buf, silverShot.keyBox);
  return { gold: +g.toFixed(4), silver: +s.toFixed(4), more: +(g - s).toFixed(4) };
}

(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: SCALE });
  // Adamas's drum is drawn live where the graphics card can draw it (on her Mac); here it is asked for by the app's own setting
  // ("ing.gpu.diamond": "full", as t_740_adamas.js does), kept under each edition's own name (the gift keeps "ing-gift:..." and so on)
  await ctx.addInitScript(() => { try { ['', 'ing-full:', 'ing-gift:', 'ing-demo:'].forEach((x) => { localStorage.setItem(x + 'ing.gpu.diamond', 'full'); localStorage.removeItem(x + 'ing.diamond.trying'); }); } catch (e) {} });
  if (GUEST) await ctx.addInitScript(() => { try { if (!localStorage.getItem('ingenium_profiles')) localStorage.setItem('ingenium_profiles', JSON.stringify({ list: [{ id: 'pguest1', name: 'Guest', pw: 'none', t: 1 }], cur: 'pguest1' })); } catch (e) {} });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200)));
  const open = async () => {
    await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
    await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 250 });
    await p.waitForTimeout(2000);
    await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} try { state.theme = 'day'; applyTheme(); } catch (e) {} });
    await p.waitForTimeout(1200);
    // the terms, accepted as a person accepts them the first time: the box ticked, then "I agree" (modules/r326.js)
    for (let i = 0; i < 3; i++) {
      const left = await p.evaluate(() => { const v = [...document.querySelectorAll('.tg-veil')].filter((x) => x.offsetParent !== null || getComputedStyle(x).position === 'fixed'); if (!v.length) return 0;
        const t = document.getElementById('tgTick'); if (t && !t.checked) t.click(); const k = document.getElementById('tgAgree'); if (k && !k.disabled) k.click(); return v.length; });
      if (!left) break; await p.waitForTimeout(900);
    }
  };
  await open();
  // another person's profile on the master page runs as the full edition (R331; t_746_no_apps.js checks the same)
  const edNow = await p.evaluate(() => { try { return ING_EDITION; } catch (e) { return null; } });
  ok(edNow === (GUEST ? 'full' : ED), GUEST ? 'the master page, in another person\'s profile, runs as the full edition' : 'the ' + ED + ' edition', edNow);
  const heads = HEADS[ED];
  const wake = async () => { await p.mouse.move(720, 860, { steps: 2 }); await p.mouse.move(700, 880, { steps: 2 }); };   // a person's pointer: the app is awake
  const look = async (pg) => {
    await p.evaluate((pg) => { try { go(pg); } catch (e) {} window.scrollTo(0, 0); }, pg);
    await wake(); await p.waitForTimeout(2500);
    const t0 = Date.now();
    try { await p.waitForFunction((pg) => [...document.querySelectorAll('#page-' + pg + ' .ihx-ic-ck')].some((k) => k.offsetParent !== null), pg, { timeout: 12000, polling: 250 }); } catch (e) {}
    const waited = Date.now() - t0;
    await wake(); await p.waitForTimeout(3000);
    const r = await p.evaluate((pg) => {
      const sec = document.getElementById('page-' + pg); if (!sec || sec.offsetParent === null) return { shown: false };
      const keys = [...sec.querySelectorAll('.ihx-ic-ck')].filter((k) => k.offsetParent !== null), k = keys[0] || null;
      const head = k && (k.closest('section.skh') || k.closest('.ihx-head') || k.closest('[class*="-head"]'));
      const kb = k && k.getBoundingClientRect(), hb = head && head.getBoundingClientRect();
      const over = [];
      if (k) for (const e of head.querySelectorAll('button, a, .ihx-ic-ck, h1, h2')) { if (e === k || e.contains(k) || k.contains(e)) continue; const r = e.getBoundingClientRect(); if (r.width && r.height && r.left < kb.right && r.right > kb.left && r.top < kb.bottom && r.bottom > kb.top) over.push(String(e.className || e.tagName).slice(0, 40)); }
      const pan = k && (k.closest('section.skh, .ihx-head, [class*="-head"]') || sec).querySelector('.ihx-ic-panel'), now = pan && pan.querySelector('.ihx-ic-metal .ihx-ic-mt.is-now');
      return { shown: true, keys: keys.length, metal: document.documentElement.getAttribute('data-ing-metal'), row: now ? (now.classList.contains('ihx-ic-mt-gold') ? 'gold' : 'silver') : null, label: k && k.getAttribute('aria-label'), over,
        key: kb && [kb.x, kb.y, kb.right, kb.bottom], head: hb && [Math.max(0, hb.x), Math.max(0, hb.y), Math.min(1440, hb.right), Math.min(900, hb.bottom, hb.y + 520)] };
    }, pg);
    r.waited = waited; return r;
  };
  const press = async (pg) => { await p.evaluate((pg) => { try { go(pg); } catch (e) {} window.scrollTo(0, 0); }, pg); await wake(); await p.waitForTimeout(1500);
    await p.locator('#page-' + pg + ' .ihx-ic-ck:visible').first().click({ timeout: 15000 }); await p.waitForTimeout(700);
    await p.locator('#page-' + pg + ' .ihx-ic-panel:visible .ihx-ic-metal .ihx-ic-mt:not(.is-now)').first().click({ timeout: 15000 }); await p.waitForTimeout(1200);
    await p.keyboard.press('Escape'); await p.waitForTimeout(1300); };
  const rowOf = async (pg) => { await p.locator('#page-' + pg + ' .ihx-ic-ck:visible').first().click({ timeout: 15000 }); await p.waitForTimeout(600);
    const r = await p.evaluate((pg) => { const pan = [...document.querySelectorAll('#page-' + pg + ' .ihx-ic-panel')].find((x) => !x.hidden), now = pan && pan.querySelector('.ihx-ic-metal .ihx-ic-mt.is-now'), lab = pan && pan.querySelector('.ihx-ic-metal b');
      return { metal: now ? (now.classList.contains('ihx-ic-mt-gold') ? 'gold' : 'silver') : null, words: lab ? lab.textContent + ' | ' + [...pan.querySelectorAll('.ihx-ic-metal .ihx-ic-mt')].map((b) => b.textContent).join(' | ') : null, first: pan ? [...pan.children].map((c) => c.className).slice(0, 3).join(' / ') : null }; }, pg);
    await p.keyboard.press('Escape'); await p.waitForTimeout(500); return r; };
  const shot = async (pg, r, tag) => {
    if (!r || !r.head) return null;
    const clip = { x: r.head[0], y: r.head[1], width: r.head[2] - r.head[0], height: r.head[3] - r.head[1] };
    if (clip.width < 40 || clip.height < 40) return null;
    const buf = await p.screenshot({ clip }); fs.writeFileSync(path.join(OUT, pg + '_' + tag + '.png'), buf);
    return { buf, keyBox: r.key && [Math.floor((r.key[0] - clip.x - 2) * SCALE), Math.floor((r.key[1] - clip.y - 2) * SCALE), Math.ceil((r.key[2] - clip.x + 2) * SCALE), Math.ceil((r.key[3] - clip.y + 2) * SCALE)] };
  };
  const seen = {};
  for (const pg of heads) {
    const r = await look(pg); seen[pg] = { gold: r, goldShot: await shot(pg, r, 'day_gold') };
    ok(r.shown && r.keys === 1 && r.metal === 'gold' && r.waited < 3000, pg + ': the head is there, with its one customising key, in gold', r);
    const rw = await rowOf(pg);
    ok(rw.metal === 'gold' && /ihx-ic-metal/.test(rw.first || ''), pg + ': the Gold and Silver choice is in the card\'s customising panel (her words: "folded into the existing customising panel"), Gold marked', rw);
    ok(r.shown && r.over.length === 0, pg + ': the key overlaps nothing', r.over);
  }
  // Home's orrery stays as she asked, without gold: no key there
  await p.evaluate(() => { try { go('home'); } catch (e) {} }); await p.waitForTimeout(2500);
  ok(await p.evaluate(() => document.querySelectorAll('#page-home .ihx-mt-ck, #page-home .ihx-ic-metal, #page-home .ihx-cu-ck').length) === 0, 'Home: no metal choice (its orrery is not gold, by her wish)');
  ok(await p.evaluate(() => document.querySelectorAll('.ihx-mt-ck').length) === 0, 'no separate coin key anywhere: the choice lives in the panels');
  // one press: every instrument and every key to silver, kept
  const first = heads[0];
  await press(first);
  const st = await p.evaluate(() => ({ veil: document.querySelectorAll('.tg-veil').length, html: document.documentElement.getAttribute('data-ing-metal'), state: (window.state || {}).ingMetal, stored: localStorage.getItem('ing-metal'),
    rows: [...new Set([...document.querySelectorAll('.ihx-ic-metal .ihx-ic-mt.is-now')].map((b) => b.classList.contains('ihx-ic-mt-gold') ? 'gold' : 'silver'))], api: window.IngMetal ? IngMetal.get() : null }));
  ok(st.html === 'silver' && st.api === 'silver' && st.stored === 'silver' && st.state === 'silver' && st.rows.join() === 'silver', 'one press in a panel turns every instrument and every panel to silver, kept with the app\'s choices and on this device', st);
  for (const pg of heads) {
    const r = await look(pg); const s = await shot(pg, r, 'day_silver');
    const rw2 = await rowOf(pg); ok(r.metal === 'silver' && rw2.metal === 'silver', pg + ': by Day, in silver, its panel saying so', [r.metal, rw2.metal]);
    const m = metalShift(seen[pg].goldShot, s);
    ok(m && m.more >= 0.006, pg + ': by Day the instrument itself is gold in gold and silver in silver', m);
    seen[pg].silverShot = s;
  }
  await p.evaluate(() => { try { state.theme = 'night'; applyTheme(); } catch (e) {} }); await p.waitForTimeout(1500);
  for (const pg of heads) { const r = await look(pg); seen[pg].nightSilver = await shot(pg, r, 'night_silver'); ok(r.metal === 'silver', pg + ': by Night, still silver', r.metal); }
  const last = heads[heads.length - 1];
  await press(last);
  ok(await p.evaluate(() => document.documentElement.getAttribute('data-ing-metal') === 'gold' && [...document.querySelectorAll('.ihx-ic-metal .ihx-ic-mt.is-now')].every((b) => b.classList.contains('ihx-ic-mt-gold'))),
    'a press in another head\'s panel brings the gold back to every instrument and panel');
  for (const pg of heads) {
    const r = await look(pg); const g = await shot(pg, r, 'night_gold');
    const m = metalShift(g, seen[pg].nightSilver);
    ok(r.metal === 'gold' && m && m.more >= 0.006, pg + ': by Night the instrument itself is gold in gold and silver in silver', m);
  }
  // the key's words in each language: its own, never a code
  const words = {};
  for (const L of LANGS) {
    await p.evaluate((L) => { try { if (window.IngLang && IngLang.set) IngLang.set(L); } catch (e) {} }, L); await p.waitForTimeout(900);
    words[L] = (await rowOf(last)).words;
  }
  const bad = LANGS.filter((L) => !words[L] || /\\u[0-9a-f]{4}|\b(finish|gold|silver)\b \|/.test(words[L]) || (L !== 'en' && words[L] === words.en));
  ok(bad.length === 0, 'the panel\'s row says what it does in each of the eight languages', bad.map((L) => L + ': ' + words[L]));
  await p.evaluate(() => { try { if (window.IngLang && IngLang.set) IngLang.set('en'); } catch (e) {} });
  // silver chosen, then the app opened again: silver kept
  await press(first);
  await open();
  await p.evaluate((pg) => { try { go(pg); } catch (e) {} }, first); await p.waitForTimeout(5000);
  ok(await p.evaluate(() => document.documentElement.getAttribute('data-ing-metal') === 'silver') && (await rowOf(first)).metal === 'silver',
    'the choice is kept when the app opens again');
  ok(errs.length === 0, 'no page error', errs.slice(0, 5));
  await b.close();
  console.log(pass + ' passed, ' + fail + ' failed');
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL ' + String(e && e.message || e).replace(/\x1b\[[0-9;]*m/g, '').slice(0, 1600)); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
