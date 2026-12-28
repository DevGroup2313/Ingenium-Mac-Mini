// Ingenium 8.56 and Phaistos 3.48 (17 December 2026; written for 8.54 and 3.47, numbers another session took first): four new papers, White, Light grey, Dark grey and Black. Her words (14 December
// 2026): "I want you to add a white, light grey, dark grey, and black colour shades to the sticky notes colour shades on all of my apps's
// Schedae panel ... I want those colour shades shown on both Day and Night mode inside of my apps". On 17 December she asked: "please only
// show the dark colour shades of the sticky notes on Night mode and keep the light ones on Day mode." So by day each paper wears its own
// shade, and by night its own dark twin (White Moonstone, Light grey Pewter, Dark grey Graphite; Black stays a true black), and every
// paper dot by night is dark. A note is made on each paper (one with writing, one empty), by day and by night (Phaistos: in Sky
// and in Blush), and what she sees is measured: the paper, its writing, its keys (at rest and under the pointer), the hint in an empty
// note, the paper dots in the note's menu and in the Schedae list, the way back from Night to Day, and the paper kept after a reload.
// The same day she wrote: "The white sticky notes do not look white at all." and "Neither does the black sticky notes." So White's head
// and edges are checked to be white or nearly so, and Black's face, head and dot to be black. She then wrote: "These colours do not look
// right, the white and black colours look tinted and off." So the writing and keys on White, Moonstone and Black are checked to be
// neutral (no tint), and their lit edges too.
//   node rig/t_854_papers.js <page url> <out folder> [ing|phx] [sky|blush]   (Phaistos: both colours unless one is named)
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL_, OUT, KIT = 'ing', ONLY = ''] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 700))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
// id, day face, day name, night face (its dark twin), night name
const NEW = [['white', '#ffffff', 'White', '#464646', 'Moonstone'], ['lightgrey', '#e3e5e8', 'Light grey', '#34373d', 'Pewter'],
             ['darkgrey', '#4b4f56', 'Dark grey', '#27292e', 'Graphite'], ['black', '#0d0d0d', 'Black', '#0d0d0d', 'Black']];
const neutral = c => { const m = /rgba?\(([^)]+)\)/.exec(c || ''); if (!m) return false; const v = m[1].split(/[,\s/]+/).filter(Boolean).map(Number).slice(0, 3); return Math.max(...v) - Math.min(...v) <= 1; };
const lumOf = c => { const m = /rgba?\(([^)]+)\)/.exec(c || ''); if (!m) return 1; const v = m[1].split(/[,\s/]+/).filter(Boolean).map(Number).slice(0, 3).map(x => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
const hexRgb = h => 'rgb(' + [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(', ') + ')';

// the page's side of the measuring: colours as she sees them, laid over the paper they sit on
const MEASURE = () => {
  const parse = c => { const m = /rgba?\(([^)]+)\)/.exec(c || ''); if (!m) return null; const p = m[1].split(/[,\s/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const over = (f, b) => [0, 1, 2].map(i => f[i] * f[3] + b[i] * (1 - f[3])).concat(1);
  const lum = c => { const v = c.slice(0, 3).map(x => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return Math.round((Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05) * 100) / 100; };
  const ink = el => { const s = getComputedStyle(el); return parse(s.webkitTextFillColor || s.color); };
  window.__pm = function (card) {
    const cs = getComputedStyle(card), face = parse(cs.backgroundColor);
    const head = card.querySelector('.sn-head'), body = card.querySelector('.sn-body'), btn = card.querySelector('.sn-iconbtn'), tool = card.querySelector('.sn-tool');
    const headFace = over(parse(getComputedStyle(head).backgroundColor) || [0, 0, 0, 0], face);
    const btnBg = parse(getComputedStyle(btn).backgroundColor) || [0, 0, 0, 0];
    const ph = parse(getComputedStyle(body, '::before').webkitTextFillColor || getComputedStyle(body, '::before').color);
    const b = body.querySelector('b');
    return {
      paper: card.getAttribute('data-sn-paper'), face: cs.backgroundColor, img: cs.backgroundImage, shadow: card.style.getPropertyValue('box-shadow'),
      ink: getComputedStyle(body).webkitTextFillColor, inkR: ratio(ink(body), face), boldR: b ? ratio(ink(b), face) : null,
      key: getComputedStyle(btn).webkitTextFillColor, keyR: ratio(ink(btn), over(btnBg, headFace)),
      tool: getComputedStyle(tool).webkitTextFillColor, toolR: ratio(ink(tool), over(parse(getComputedStyle(tool).backgroundColor) || [0, 0, 0, 0], face)),
      hint: body.textContent ? null : (ph ? ratio(over(ph, face), face) : null), empty: !body.textContent,
      headRgb: headFace.slice(0, 3).map(Math.round)
    };
  };
  window.__pkey = function (el, card) {   // a key under the pointer: its lettering over its own lit face, over the head, over the paper
    const face = parse(getComputedStyle(card).backgroundColor), head = card.querySelector('.sn-head');
    const headFace = over(parse(getComputedStyle(head).backgroundColor) || [0, 0, 0, 0], face);
    return { c: getComputedStyle(el).webkitTextFillColor, bg: getComputedStyle(el).backgroundColor, r: ratio(ink(el), over(parse(getComputedStyle(el).backgroundColor) || [0, 0, 0, 0], headFace)) };
  };
};

async function open(b, pal) {
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  if (pal) await ctx.addInitScript(v => { try { localStorage.setItem('phx-pal', v); } catch (e) {} }, pal);
  await p.goto(URL_, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000 }); await sleep(1500);
  // the way in: the welcome's Enter key (#introEnter, as t_847 presses it) where it shows, else the orbit's own orb ("You: Opens straight
  // away. Press to enter."), which is the way in on Phaistos's welcome, where the Enter key is not shown
  const enter = () => p.evaluate(() => { const seen = e => { if (!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    const k = [document.getElementById('introEnter'), ...document.querySelectorAll('button')].find(x => seen(x) && (x.id === 'introEnter' || /^(Enter|Come in)$/.test(x.textContent.trim())))
      || [...document.querySelectorAll('#sioStage .sio-orb:not(.dim)')].find(seen);
    if (k) k.click(); try { tourEnd(); } catch (e) {} try { go('home'); } catch (e) {} });
  await enter(); await sleep(800);
  // a new person's copy (Phaistos, or an Ingenium that is not the owner's) asks for the terms first; agree as she would (t_759 does the same)
  if (await p.evaluate(() => !!document.querySelector('.tg-veil'))) {
    await p.evaluate(() => { const t = document.getElementById('tgTick'); if (t && !t.checked) t.click(); }); await sleep(200);
    await p.evaluate(() => { const a = document.getElementById('tgAgree'); if (a) a.click(); }); await sleep(900);
  }
  // the welcome may still stand once the terms are agreed: Enter again
  const covered = () => p.evaluate(() => { const st = document.getElementById('sioStage');
    return !!document.querySelector('.tg-veil') || !!(st && document.body.classList.contains('sio-on') && getComputedStyle(st).display !== 'none' && getComputedStyle(st).visibility !== 'hidden'); });
  for (let i = 0; i < 3 && await covered(); i++) { await enter(); await sleep(1200); }
  ok(!(await covered()), 'the terms are agreed, the welcome is passed, and nothing covers the page');
  // Phaistos's colour chosen as she chooses it, by the Display panel's own chooser (a colour left in the browser's store before the first
  // start does not hold through a new copy's first start, so the Blush run once measured Sky again)
  if (pal) { await p.evaluate(v => { try { window.__phaistosPalette(v); } catch (e) {} }, pal); await sleep(700); }
  await p.evaluate(MEASURE);
  return { ctx, p, errs };
}
async function theme(p, t) { await p.evaluate(t => { state.theme = t; saveState(); applyTheme(); }, t); await sleep(500); }
async function lay(p) {   // a note with writing and an empty note on each new paper, and one on the first paper to compare the hint with
  await p.evaluate(NEW => {
    state.notes = (state.notes || []).filter(n => !/^t854-/.test(n.id));
    NEW.forEach((w, i) => {
      state.notes.push({ id: 't854-w-' + w[0], color: w[0], text: 'A note on ' + w[2] + ', with a <b>bold</b> word.', pinned: true, x: 70 + i * 235, y: 130, w: 210, h: 150 });
      state.notes.push({ id: 't854-e-' + w[0], color: w[0], text: '', pinned: true, x: 70 + i * 235, y: 330, w: 210, h: 130 });
    });
    state.notes.push({ id: 't854-e-ref', color: STICKY_DEFAULT, text: '', pinned: true, x: 1010, y: 330, w: 210, h: 130 });
    saveState(); renderStickyPins();
  }, NEW);
  await sleep(900);
}
const card = (p, id) => p.evaluate(id => window.__pm(document.querySelector('.sticky-note[data-sn-id="' + id + '"]')), id);

// the hint is faint by design. By night the app's own hint takes the full ink of the writing (it inherits the writing's fill), so by
// night the new papers' hints are judged against the app's own hint by day, on its first paper
let dayRef = null;
async function look(p, look, tag) {
  const night = look === 'night';
  const ref = await card(p, 't854-e-ref');
  if (!night && dayRef === null) dayRef = ref.hint;
  const base = night ? dayRef : ref.hint;
  for (const [id, top0, name0, nf, nn] of NEW) {
    const top = night ? nf : top0, name = night ? nn + ' (' + name0 + ' by night)' : name0;
    const w = await card(p, 't854-w-' + id), e = await card(p, 't854-e-' + id);
    ok(w.paper === id && w.face === hexRgb(top) && !/gradient/.test(w.img), `${tag}: ${name} wears its own shade, flat (${w.face})`, w);
    ok(w.inkR >= 4.5 && w.boldR !== null && w.boldR >= 4.5, `${tag}: ${name}: the writing reads (${w.inkR} to 1, bold ${w.boldR})`, w);
    ok(w.keyR >= 4.5 && w.toolR >= 4.5, `${tag}: ${name}: the keys read (head ${w.keyR}, tools ${w.toolR})`, w);
    ok(e.hint !== null && e.hint >= Math.min(base, 2.8) - 0.05, `${tag}: ${name}: the hint in an empty note reads as the app's own hint does (${e.hint} to 1; ${ref.paper}${night ? ' by day' : ''}: ${base})`, { e, ref, base });
    const dark = id === 'darkgrey' || id === 'black', sh = (w.shadow || '').replace(/\s/g, '');
    const neu = id === 'black' || (night && id === 'white');   // Black, and Moonstone by night: a neutral lit edge
    ok(night ? (neu ? sh.includes('rgba(255,255,255,0.1)0px2px') && !sh.includes('rgba(255,246,228') : sh.includes('rgba(255,246,228,0.1)')) && sh.includes('rgba(0,0,0,0.55)')
             : (id === 'black' ? sh.includes('rgba(255,255,255,0.12)') && !sh.includes('rgba(255,246,228') && !sh.includes('rgba(255,255,255,0.72)')
                : dark ? sh.includes('rgba(255,246,228,0.16)') && !sh.includes('rgba(255,255,255,0.72)') : sh.includes('rgba(255,255,255,0.72)')),
       `${tag}: ${name}: its edges are the ${night ? "night's seat" + (neu ? ', with a neutral lit edge' : '') : (id === 'black' ? 'faint neutral lit edge of a black paper' : dark ? "faint warm lit edge of a dark paper" : "bright lit edge of a light paper")}`, w.shadow);
    // no tint: White by day carries black writing and dark grey keys; Moonstone by night and Black carry white writing and light grey keys
    if (id === 'black' || id === 'white') {
      const want = id === 'white' && !night ? ['rgb(20, 20, 20)', 'rgb(61, 61, 61)'] : ['rgb(240, 240, 240)', id === 'white' ? 'rgb(222, 222, 222)' : 'rgb(212, 212, 212)'];
      ok(w.ink === want[0] && w.key === want[1] && w.tool === want[1] && neutral(w.face), `${tag}: ${name}: its writing and keys are neutral, with no tint (${w.ink}, ${w.key})`, { ink: w.ink, key: w.key, tool: w.tool });
    }
    // White truly white and Black truly black: White's head a whisper of grey and its edges pale; Black's face and head black
    if (id === 'white' && night) {
      const hd = w.headRgb;
      ok(Math.max(...hd) - Math.min(...hd) <= 2 && Math.max(...hd) <= 85, `${tag}: Moonstone is a neutral dark grey: its head ${JSON.stringify(hd)}`, { hd });
    }
    if (id === 'white' && !night) {
      const hd = w.headRgb, pale = /rgb\(224,224,224\)|#e0e0e0/i.test(sh);
      ok(Math.min(...hd) >= 245 && Math.max(...hd) - Math.min(...hd) <= 3 && pale, `${tag}: White looks white: its head ${JSON.stringify(hd)} and its edges pale`, { hd, sh });
    }
    if (id === 'black') {
      const hd = w.headRgb;
      ok(w.face === 'rgb(13, 13, 13)' && Math.max(...hd) <= 24, `${tag}: Black looks black: its face ${w.face}, its head ${JSON.stringify(hd)}`, { hd, face: w.face });
    }
    // a key under the pointer
    const sel = '.sticky-note[data-sn-id="t854-w-' + id + '"] .sn-iconbtn';
    await p.hover(sel); await sleep(250);
    const hk = await p.evaluate(sel => { const el = document.querySelector(sel); return window.__pkey(el, el.closest('.sticky-note')); }, sel);
    ok(hk.r >= 4.5, `${tag}: ${name}: a key under the pointer reads (${hk.r} to 1)`, hk);
    await p.mouse.move(5, 890); await sleep(150);
  }
}
async function dots(p, look, tag) {
  const night = look === 'night';
  // the note's menu, opened on the White note
  await p.evaluate(() => { const n = stickyById('t854-w-white'); openStickyMenu(n, document.querySelector('.sticky-note[data-sn-id="t854-w-white"] .sn-iconbtn')); });
  await sleep(500);
  const all = await p.evaluate(() => [...document.querySelectorAll('.sn-menu .sn-dot[data-sn-col]')].map(d => {
    const cs = getComputedStyle(d), c = STICKY_COLORS.filter(x => x.id === d.getAttribute('data-sn-col'))[0];
    return { id: d.getAttribute('data-sn-col'), title: d.title, bg: cs.backgroundColor, img: cs.backgroundImage, fix: d.classList.contains('ph-keyfix'), top: (/#[0-9a-f]{6}/i.exec(c.bg) || [''])[0] };
  }));
  ok(all.length >= 14 && NEW.every(w => all.some(d => d.id === w[0])), `${tag}: the note's menu offers every paper, the four new ones among them (${all.length})`, all.map(d => d.id));
  for (const [id, top0, name0, nf, nn] of NEW) {
    const top = night ? nf : top0, name = night ? nn : name0;
    const d = all.find(x => x.id === id) || {};
    ok(d.title === name && (night ? (d.bg === hexRgb(top) && /radial-gradient/.test(d.img)) : d.img.indexOf(hexRgb(top)) >= 0),
       `${tag}: ${name0}'s dot shows ${night ? 'its dark twin, lit from above' : 'its own shade'}, named "${name}"`, d);
  }
  if (night) {   // only dark shades by night: every paper dot is dark; Moonstone takes the night dots' own light, Black a faint gleam
    const light = all.filter(d => lumOf(d.bg) > 0.1);
    ok(light.length === 0, `${tag}: only dark shades by night: every paper dot in the menu is dark`, light.map(d => d.id + ' ' + d.bg));
    const wd = all.find(x => x.id === 'white') || {}, bd = all.find(x => x.id === 'black') || {};
    ok(/rgba\(255, 255, 255, 0\.34\) 0%/.test(wd.img || '') && !/rgb\(255, 255, 255\) 0%/.test(wd.img || ''), `${tag}: Moonstone's dot takes the night dots' own light`, wd.img);
    ok(/rgba\(255, 255, 255, 0\.12\) 0%/.test(bd.img || ''), `${tag}: Black's dot keeps only a faint gleam by night`, bd.img);
    const rings = await p.evaluate(() => ['white', 'black'].map(id => getComputedStyle(document.querySelector('.sn-menu .sn-dot[data-sn-col="' + id + '"]')).boxShadow));
    ok(rings.every(r => !/rgba\(255, 246, 228/.test(r) || /0px 0px 0px 2px/.test(r)), `${tag}: Moonstone's and Black's dots wear a neutral ring by night`, rings);
  }
  if (!night) {
    const lost = all.filter(d => d.fix || d.img.indexOf(hexRgb(d.top)) < 0);
    ok(lost.length === 0, `${tag}: every paper's dot shows its own colour by day, none painted as a key`, lost);
  } else {
    await sleep(1800);   // the page looks its keys over now and then: give it time, then no dot may be dressed as a key
    const marked = await p.evaluate(() => [...document.querySelectorAll('.sn-menu .sn-dot[data-sn-col]')].filter(d => d.classList.contains('ph-keyfix')).map(d => d.getAttribute('data-sn-col')));
    ok(marked.length === 0, `${tag}: no paper dot is dressed as a key by night`, marked);
  }
  await p.screenshot({ path: OUT + '/' + tag.replace(/\W+/g, '_') + '_menu.png', clip: { x: 0, y: 60, width: 1440, height: 560 } });
  await p.evaluate(() => closeStickyMenus()); await sleep(200);
  // the Schedae list
  await p.evaluate(() => openSchedae()); await sleep(700);
  const sch = await p.evaluate(() => [...document.querySelectorAll('#schedaePanel .sch-dot[data-paper-dot]')].map(d => {
    const cs = getComputedStyle(d); return { id: d.getAttribute('data-paper-dot'), title: d.title, bg: cs.backgroundColor, img: cs.backgroundImage };
  }));
  for (const [id, top0, name0, nf, nn] of NEW) {
    const top = night ? nf : top0, name = night ? nn : name0;
    const d = sch.find(x => x.id === id);
    ok(d && d.title === name && (night ? d.bg === hexRgb(top) : d.img.indexOf(hexRgb(top)) >= 0), `${tag}: in the Schedae list, a ${name0} note's dot shows ${night ? 'its dark twin' : 'its own shade'}, named "${name}"`, d || sch.map(x => x.id));
  }
  if (night) {
    const light = sch.filter(d => lumOf(d.bg) > 0.1);
    ok(light.length === 0, `${tag}: only dark shades by night: every paper dot in the Schedae list is dark`, light.map(d => d.id + ' ' + d.bg));
  }
  await p.evaluate(() => { try { closeSchedae(); } catch (e) {} }); await sleep(200);
}

(async () => {
  const b = await pw.chromium.launch();
  const pals = KIT === 'phx' ? (ONLY ? [ONLY] : ['sky', 'blush']) : [null];
  for (const pal of pals) {
    const { ctx, p, errs } = await open(b, pal); dayRef = null;
    const P = pal ? ' (' + pal + ')' : '';
    if (pal) ok(await p.evaluate(v => document.documentElement.getAttribute('data-phx-pal') === v, pal), 'Phaistos in ' + pal);
    const names = await p.evaluate(() => STICKY_COLORS.map(c => c.id + ':' + c.name + '/' + c.night));
    ok(['white:White/Moonstone', 'lightgrey:Light grey/Pewter', 'darkgrey:Dark grey/Graphite', 'black:Black/Black'].every(x => names.includes(x)), 'the four papers are on the list, each with its dark twin\'s name by night' + P, names);
    await theme(p, 'day'); await lay(p);
    await look(p, 'day', 'Day' + P);
    await p.screenshot({ path: OUT + '/day' + (pal || '') + '.png' });
    await dots(p, 'day', 'Day' + P);
    await theme(p, 'night'); await sleep(400);
    await look(p, 'night', 'Night' + P);
    await p.screenshot({ path: OUT + '/night' + (pal || '') + '.png' });
    await dots(p, 'night', 'Night' + P);
    // Night gives way to Day: every paper back to its day face and its day writing
    await theme(p, 'day'); await sleep(400);
    await look(p, 'day', 'Day again' + P);
    // after a reload, each note keeps its paper
    await p.reload({ timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000 }); await sleep(1500);
    await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
    await sleep(800);
    const kept = await p.evaluate(() => (state.notes || []).filter(n => /^t854-[we]-(white|lightgrey|darkgrey|black)$/.test(n.id)).map(n => n.id.split('-')[2] === n.color));
    ok(kept.length === 8 && kept.every(Boolean), 'after the app opens again, each note keeps its new paper' + P, kept);
    ok(errs.length === 0, 'no page errors' + P, errs);
    await ctx.close();
  }
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
