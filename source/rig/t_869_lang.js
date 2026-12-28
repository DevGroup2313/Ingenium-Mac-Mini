// NO LICENCE IS GRANTED. See LICENCE.txt.
// 8.69: Ingenium (and Phaistos, with --phx) in Spanish, Portuguese, Italian, Dutch and German (lang/es.json ... lang/de.json), beside
// French and Haitian Creole (t_836_lang.js). Her words (22 December 2026): "I want Phaistos and Ingenium to be fully and properly
// translated to all 7 languages and I want the apps to be fully translated." Each language must be offered in its own words, shown
// when chosen in Settings, write dates, times and numbers in its own way, end a list with its own word for "and" (Spanish "e" before an
// i sound, Italian "ed" before an e), keep what the person wrote as written, tell the models and dictation, set Clavis to English (it
// speaks English, French and Haitian Creole for now), leave no key whose words spill out of it more than in English, and come back to
// English exactly. A device set to one of them opens in it until a language is chosen. Every person named here is invented.
//   node t_869_lang.js <page url> [--phx] [--no-clavis] [--shots <folder>]
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2], PHX = process.argv.includes('--phx'), CLAVIS = !process.argv.includes('--no-clavis');
const SHOTS = process.argv.includes('--shots') ? process.argv[process.argv.indexOf('--shots') + 1] : null;
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const WANT = {
  es: { n: 'Español', e: 'Spanish', date: '5 dic. 2026', day: 'sábado, 5 de diciembre de 2026', num: '1234,5', big: '2.500.000', and: 'Lares y Clavis', alt: ['Lares and Imago', 'Lares e Imago'], keep: ['Lares and iPhone', 'Lares y iPhone'] },
  pt: { n: 'Português', e: 'Portuguese', date: '5 de dez. de 2026', day: 'sábado, 5 de dezembro de 2026', num: '1.234,5', big: '2.500.000', and: 'Lares e Clavis' },
  it: { n: 'Italiano', e: 'Italian', date: '5 dic 2026', day: 'sabato 5 dicembre 2026', num: '1.234,5', big: '2.500.000', and: 'Lares e Clavis', alt: ['Lares and Eco', 'Lares ed Eco'] },
  nl: { n: 'Nederlands', e: 'Dutch', date: '5 dec. 2026', day: 'zaterdag 5 december 2026', num: '1.234,5', big: '2.500.000', and: 'Lares en Clavis' },
  de: { n: 'Deutsch', e: 'German', date: '5. Dez. 2026', day: 'Samstag, 5. Dezember 2026', num: '1.234,5', big: '2.500.000', and: 'Lares und Clavis' },
};
async function ready(p) {
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(1200);
}
// the keys and headings whose words are wider than their own box (a key cut short, or words running out of it), each known by its place
// (its id, or its kind and its turn among those of its kind), so the same element is compared in each language
const spill = (p) => p.evaluate(() => {
  const out = {}, seen = {};
  document.querySelectorAll('#page-settings button, #page-settings h2, #page-settings h3, #page-settings label, [data-page], header button').forEach((e) => {
    const k0 = e.id ? '#' + e.id : e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0];
    const k = k0 + ':' + (seen[k0] = (seen[k0] || 0) + 1);
    if (!e.offsetParent || e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 8 || r.height < 8 || r.bottom < 0 || r.top > innerHeight) return;
    if (e.scrollWidth > e.clientWidth + 2) out[k] = IngLang.native.text(e).replace(/\s+/g, ' ').trim().slice(0, 40) + ' (' + e.scrollWidth + ' in ' + e.clientWidth + ')';
  });
  return out;
});
// 8.69: every sliding marker that shows the chosen key (Settings' strips, r313; Lector's, Fabrica's and the backup card's thumbs, r108,
// r112, r143 and r396; Code's start window, r333; the Author Studio's strips, r353) must sit under the chosen key's words after a
// language change, and not where the English words were. Each is read as its own module places it.
const markers = (p) => p.evaluate(() => {
  const bad = [], n = (v) => Math.round(parseFloat(v) || 0), say = (b) => IngLang.native.text(b).replace(/\s+/g, ' ').trim().slice(0, 30);
  const off = (x, b) => Math.abs(x - b) > 2;
  document.querySelectorAll('.st-slide.st-ready').forEach((s) => {
    if (!s.offsetWidth || s.closest('[hidden]')) return;
    const b = s.querySelector(':scope > [aria-checked="true"], :scope > [aria-pressed="true"], :scope > .on, :scope > .active');
    if (!b || !b.offsetWidth) return;
    const x = n(s.style.getPropertyValue('--st-x')), w = n(s.style.getPropertyValue('--st-w'));
    if (off(x, b.offsetLeft) || off(w, b.offsetWidth)) bad.push(say(b) + ' (marker at ' + x + ' wide ' + w + '; the key at ' + b.offsetLeft + ' wide ' + b.offsetWidth + ')');
  });
  document.querySelectorAll('.l-thumb, .f-thumb, .bk-thumb').forEach((t) => {
    const g = t.parentElement; if (!g || !g.offsetWidth || g.closest('[hidden]')) return;
    const b = g.querySelector('button[aria-pressed="true"], button[aria-selected="true"], [role="tab"][aria-selected="true"]');
    if (!b || !b.offsetWidth) return;
    const w = n(t.style.width), m = /translateX\((-?[\d.]+)px\)/.exec(t.style.transform || ''), x = m ? n(m[1]) : n(t.style.left);
    // r108 and r112 draw the thumb 3 pixels to the left of the key, r143, r333 and r396 at the key itself
    if (off(w, b.offsetWidth) || (off(x, b.offsetLeft) && off(x, b.offsetLeft - 3))) bad.push(say(b) + ' (thumb at ' + x + ' wide ' + w + '; the key at ' + b.offsetLeft + ' wide ' + b.offsetWidth + ')');
  });
  document.querySelectorAll('#ingAuthor .au-strip').forEach((s) => {
    if (!s.offsetWidth) return;
    const b = [...s.children].find((k) => k.getAttribute('aria-selected') === 'true' || k.getAttribute('aria-pressed') === 'true' || /\b(on|sel|chosen|active|cur)\b/.test(k.className));
    if (!b || !b.offsetWidth) return;
    const x = n(s.style.getPropertyValue('--au-sx')), w = n(s.style.getPropertyValue('--au-sw'));
    if (off(x, b.offsetLeft) || off(w, b.offsetWidth)) bad.push(say(b) + ' (strip at ' + x + ' wide ' + w + '; the key at ' + b.offsetLeft + ' wide ' + b.offsetWidth + ')');
  });
  return bad;
});
const setNight = (p, night) => p.evaluate((night) => { const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night && typeof toggleTheme === 'function') toggleTheme(); }, night);
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  p.on('dialog', d => d.dismiss().catch(() => {}));
  await ready(p);
  const app = await p.evaluate(() => IngLang.app() || 'Ingenium');
  ok(app === (PHX ? 'Phaistos' : 'Ingenium'), 'the app knows its own name', app);

  const langs = await p.evaluate(() => IngLang.langs().map(o => ({ c: o.c, n: o.n, e: o.e, h: o.h })));
  console.log('languages offered:', langs.map(x => x.c + '=' + x.n).join(', '));
  // 8.99: English comes in two forms, English (UK) and English (US) (her words, 28 December 2026: "British English and American English
  // in every app's language chooser"), so nine are offered
  ok(langs.length === 9, 'nine languages are offered: English (UK), English (US), French, Haitian Creole and the five others', String(langs.length));
  ok(langs[0] && langs[0].c === 'en' && langs[0].n === 'English (UK)' && langs[1] && langs[1].c === 'en-US' && langs[1].n === 'English (US)',
    'English is offered first in its two forms, English (UK) and then English (US)', JSON.stringify(langs.slice(0, 2)));
  for (const c of Object.keys(WANT)) ok(langs.some(x => x.c === c && x.n === WANT[c].n), WANT[c].e + ' is offered, named in its own words (' + WANT[c].n + ')', JSON.stringify(langs.find(x => x.c === c)));

  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  // a first opening: the terms stand over the app until they are agreed, as a person agrees to them (t_868_usage.js does the same)
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(900);
  await p.evaluate(async () => { try { go('settings'); } catch (e) {} await new Promise(r => setTimeout(r, 900)); });
  const veil = await p.evaluate(() => { const k = document.getElementById('ingLangKey'); if (!k) return 'no key'; const r = k.getBoundingClientRect();
    const t = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return t && k.contains(t) ? 'free' : (t ? (t.id || t.className) : 'nothing'); });
  ok(veil === 'free', 'after the terms are agreed, nothing stands over the language key', veil);
  const snap = (mark) => p.evaluate((mark) => {
    const T = n => IngLang.native.text(n).replace(/\s+/g, ' ').trim();
    if (mark) [...document.querySelectorAll('#page-settings h2, #page-settings h3, [data-page], #ingLangCard p')].forEach((e, i) => e.setAttribute('data-t869', i));
    const o = {}; document.querySelectorAll('[data-t869]').forEach(e => { o[e.getAttribute('data-t869')] = T(e); }); return o;
  }, mark);
  const both = (a, b2) => Object.keys(a).filter(k => k in b2);
  const en0 = await snap(true), spill0 = await spill(p);
  await p.evaluate(() => {
    const add = (cls, id, attr) => { const d = document.createElement('div'); d.className = cls; d.id = id; if (attr) d.setAttribute(attr, ''); d.textContent = 'Settings'; document.body.appendChild(d); };
    add('msg me', 't869me'); add('sticky-body', 't869note'); add('', 't869user', 'data-user-text');
  });

  // Clavis first in French, so that the change to a language it does not speak can be seen
  let clavis = false;
  if (CLAVIS) {
    clavis = await p.evaluate(() => !!(window.IngClavisEngine && IngClavisEngine.ok()));
    if (!clavis) console.log('SKIP Clavis: this edition does not carry it');
    else {
      await p.evaluate(() => IngLang.set('fr')); await p.waitForTimeout(800);
      await p.evaluate(() => IngClavisEngine.search(''));
      const st = await p.waitForFunction(() => /^(ready|failed)$/.test(IngClavisEngine.state()), null, { timeout: 180000, polling: 250 }).then(() => p.evaluate(() => IngClavisEngine.state()), () => 'timeout');
      if (st !== 'ready') { ok(false, 'Clavis opens', st); clavis = false; }
      else {
        await p.waitForFunction(() => { try { return IngClavisEngine.frame().contentWindow.LV.lang() === 'fr'; } catch (e) { return false; } }, null, { timeout: 15000, polling: 200 }).catch(() => {});
        const c0 = await p.evaluate(() => { try { return IngClavisEngine.frame().contentWindow.LV.lang(); } catch (e) { return 'error ' + e; } });
        ok(c0 === 'fr', 'Clavis speaks French while the app is in French', c0);
      }
      await p.evaluate(async () => { try { go('settings'); } catch (e) {} await new Promise(r => setTimeout(r, 900)); });
    }
  }

  // the language is chosen as a person would: the language key on the top bar (modules/r441.js; the Settings card went in 8.40), then
  // the language's row in its panel
  const choose = async (c) => {
    let how = 'key';
    try { await p.click('#ingLangKey', { timeout: 4000 }); await p.waitForTimeout(450); await p.click('#ingLangPop .ing-lp-row[data-lang="' + c + '"]', { timeout: 4000 }); }
    catch (e) { how = 'set'; await p.evaluate((c) => { try { IngLangKey.close(); } catch (e) {} IngLang.set(c); }, c); }
    await p.waitForTimeout(1500); return how;
  };
  const panel = () => p.evaluate(async () => {
    const k = document.getElementById('ingLangKey'); if (!k) return null;
    k.click(); await new Promise(r => setTimeout(r, 500));
    const t = document.getElementById('ingLangPopT'), say = document.querySelector('#ingLangPop .ing-lp-say');
    const out = { t: t ? IngLang.native.text(t).trim() : null, say: say ? IngLang.native.text(say).trim() : null, label: k.getAttribute('aria-label'),
      rows: [...document.querySelectorAll('#ingLangPop .ing-lp-row')].map(r => r.getAttribute('data-lang') + (r.getAttribute('aria-selected') === 'true' ? '*' : '')).join(' ') };
    try { IngLangKey.close(); } catch (e) {} await new Promise(r => setTimeout(r, 150)); return out;
  });
  for (const c of Object.keys(WANT)) {
    const W = WANT[c], L = langs.find(x => x.c === c) || {};
    const how = await choose(c);
    ok(how === 'key', W.e + ': chosen with the language key on the top bar and its panel', how);
    const pn = await panel(), wantLang = await p.evaluate(() => IngLang.t('Language'));
    ok(pn && pn.t === wantLang && wantLang !== 'Language' && wantLang !== 'Langue' && pn.label === wantLang + ': ' + W.n && pn.rows.includes(c + '*') && pn.rows.split(' ').length === 9,
      W.e + ': the language key and its panel speak ' + W.e + ' (' + (pn && pn.t) + '), with ' + W.n + ' ticked among the nine', JSON.stringify(pn));
    const s = await p.evaluate((a) => {
      const T = id => { const e = document.getElementById(id); return e ? IngLang.native.text(e) : null; };
      let ears = null; try { ears = window.IngEars && IngEars.lang ? IngEars.lang() : null; } catch (e) { ears = 'error ' + e; }
      let rules = ''; try { rules = typeof window.ingRulesLayer === 'function' ? String(window.ingRulesLayer()) : 'none'; } catch (e) { rules = 'error ' + e; }
      const built = (names) => IngLang.t('Built into this ' + a.app + ': ' + names + '. They are kept here on first start, checked against their fingerprints. A newer copy you add yourself always stays.');
      return { cur: IngLang.lang(), chosen: IngLang.chosen(), html: document.documentElement.lang, stored: localStorage.getItem('ing_lang'),
        me: T('t869me'), note: T('t869note'), user: T('t869user'),
        legal: ['ingPermitCard', 'termsCard'].map(id => { const c = document.getElementById(id), n = c && c.querySelector('.lg-legal'); return c ? (n ? (n.hidden ? 'hidden' : 'shown') : 'none') : 'no card'; }),
        name: IngLang.t(a.app + ' calls you Odile Brassart'),
        date: IngLang.date('5 Dec 2026'), day: IngLang.date('Saturday, 5 December 2026'), time: IngLang.time('7:09 PM'),
        num: IngLang.num('1234.5'), big: IngLang.num('2,500,000'),
        and: built('Lares and Clavis'), alt: a.alt ? built(a.alt[0]) : null, keep: a.keep ? built(a.keep[0]) : null,
        ears, rules: rules.slice(-300) };
    }, { app, alt: W.alt, keep: W.keep });
    ok(s.cur === c && s.chosen === c && s.stored === c && (s.html === c || s.html === L.h), W.e + ': shown and kept as the chosen language', JSON.stringify([s.cur, s.chosen, s.stored, s.html]));
    const now = await snap(false), common = both(en0, now), changed = common.filter(k => now[k] !== en0[k]).length;
    ok(common.length >= 10 && changed >= Math.floor(common.length / 2), W.e + ': the headings, keys and card of the Settings page are shown in ' + W.e, changed + ' of ' + common.length + ' changed');
    ok(s.me === 'Settings' && s.note === 'Settings' && s.user === 'Settings', W.e + ": the person's message, note and own line stay as they wrote them", JSON.stringify([s.me, s.note, s.user]));
    ok(s.legal.every(x => x === 'shown' || x === 'no card') && s.legal.some(x => x === 'shown'), W.e + ': the licence and the terms say the English text is the one that applies', JSON.stringify(s.legal));
    ok(/Odile Brassart$/.test(s.name) && !/calls you/.test(s.name), W.e + ': a name a person gave stays as written inside a translated line', s.name);
    ok(s.date === W.date && s.day === W.day, W.e + ': dates are written in its own way', JSON.stringify([s.date, s.day]));
    ok(s.time === '19:09', W.e + ': times are written on the 24-hour clock', s.time);
    ok(s.num === W.num && s.big === W.big, W.e + ': numbers are written in its own way', JSON.stringify([s.num, s.big]));
    ok(s.and && s.and.includes(W.and) && !s.and.includes('Built into'), W.e + ': a list ends with its own word for and (' + W.and + ')', s.and);
    if (W.alt) ok(s.alt && s.alt.includes(W.alt[1]), W.e + ': and changes before the sound that asks it (' + W.alt[1] + ')', s.alt);
    if (W.keep) ok(s.keep && s.keep.includes(W.keep[1]), W.e + ': but not before a name said otherwise (' + W.keep[1] + ')', s.keep);
    ok(s.ears === c, W.e + ': dictation set to follow the app listens in ' + W.e, String(s.ears));
    ok(s.rules === 'none' || new RegExp('reads this app in ' + W.e).test(s.rules), W.e + ': the models are asked to answer in ' + W.e, s.rules);
    const sNow = await spill(p), sp = Object.keys(sNow).filter(k => !(k in spill0)).map(k => k + ' «' + sNow[k] + '»');
    ok(sp.length === 0, W.e + ': no key or heading in Settings and the side bar spills out of its box where the English does not', sp.slice(0, 6).join(' | '));
    await p.waitForTimeout(300);
    const mk = await markers(p), mkN = await p.evaluate(() => document.querySelectorAll('#page-settings .st-slide.st-ready').length);
    ok(mkN > 0 && mk.length === 0, W.e + ': each sliding marker in Settings sits under its chosen key\'s words (' + mkN + ' strips)', mk.slice(0, 4).join(' | '));
    if (clavis) {
      await p.waitForTimeout(600);
      const cl = await p.evaluate(() => { try { return IngClavisEngine.frame().contentWindow.LV.lang(); } catch (e) { return 'error ' + e; } });
      ok(cl === 'en', W.e + ': Clavis, which does not speak it yet, speaks English and not the language shown before', cl);
    }
    if (SHOTS && (c === 'de' || c === 'nl')) {
      for (const night of [false, true]) {
        await setNight(p, night); await p.waitForTimeout(700);
        await p.screenshot({ path: SHOTS + '/' + (PHX ? 'phx' : 'ing') + '_' + c + '_settings_' + (night ? 'night' : 'day') + '.png' });
      }
      await setNight(p, false); await p.waitForTimeout(500);
    }
  }

  await choose('en');
  const en1 = await snap(false), common1 = both(en0, en1);
  const diff = common1.filter(k => en1[k] !== en0[k]).map(k => en0[k] + ' -> ' + en1[k]);
  const back = await p.evaluate(() => ({ cur: IngLang.lang(), html: document.documentElement.lang,
    legal: ['ingPermitCard', 'termsCard'].map(id => { const c = document.getElementById(id), n = c && c.querySelector('.lg-legal'); return c ? (n ? (n.hidden ? 'hidden' : 'shown') : 'none') : 'no card'; }) }));
  ok(back.cur === 'en' && /^en/.test(back.html), 'English chosen again shows English', JSON.stringify(back));
  await p.waitForTimeout(300);
  const mkEn = await markers(p);
  ok(mkEn.length === 0, 'in English again, each sliding marker sits under its chosen key\'s English words', mkEn.slice(0, 4).join(' | '));
  ok(common1.length >= 10 && !diff.length, 'every line comes back exactly as it was in English (' + common1.length + ' read again)', diff.slice(0, 4).join(' | '));
  ok(back.legal.every(x => x !== 'shown'), 'the note on the licence and the terms is hidden again in English', JSON.stringify(back.legal));
  ok(!errs.length, 'no errors while the language changes', errs.slice(0, 3).join(' | '));
  await ctx.close();

  // devices set to German and to Mexican Spanish, nothing chosen: the app opens in that language
  for (const [loc, c] of [['de-DE', 'de'], ['es-MX', 'es']]) {
    const ctx2 = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: loc });
    const p2 = await ctx2.newPage();
    const errs2 = []; p2.on('pageerror', e => errs2.push(e.message.slice(0, 300)));
    await ready(p2);
    const dev = await p2.evaluate(() => ({ cur: IngLang.lang(), chosen: IngLang.chosen(),
      enter: (() => { const k = document.getElementById('introEnter'); return k ? IngLang.native.text(k).trim() : null; })(), want: IngLang.t('Enter') }));
    ok(dev.cur === c && dev.chosen === '', 'a device set to ' + loc + ' opens the app in ' + WANT[c].e + ', with nothing chosen', JSON.stringify(dev));
    ok(dev.enter === null || (dev.enter === dev.want && dev.want !== 'Enter'), 'the welcome door can be read in ' + WANT[c].e, JSON.stringify(dev));
    ok(!errs2.length, 'no errors on a device set to ' + loc, errs2.slice(0, 3).join(' | '));
    await ctx2.close();
  }

  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
