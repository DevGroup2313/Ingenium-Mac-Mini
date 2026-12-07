// node rig/t_836_lang.js <page url> [--no-clavis]
// 8.36: Ingenium in the language chosen (lang/lingua.js, modules/r434.js). Her words (5 December 2026): "I want Ingenium and Phaistos to
// be translated to French, Haitian Creole, Spanish, Portuguese, Italian, Dutch and German. I want to add more languages down the line."
// The page must offer each language it has a file for, each named in its own words, with a chooser on the welcome door, in Display and
// in Settings; choosing one must change the app's own words and never what the person wrote nor a name they gave; going back to English
// must give back every line as it was; the licence and the terms must say, in another language, that the English text is the one that
// applies; dates, times and numbers must follow the language; dictation, Clavis and the models must follow it too; a device set to
// French must open in French until the person chooses; and the page must raise no error. Every person named here is invented.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2], CLAVIS = !process.argv.includes('--no-clavis');
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const wait = ms => new Promise(r => setTimeout(r, ms));
async function ready(p) {
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(1200);
}
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  const said = []; p.on('dialog', d => { said.push(d.message()); d.dismiss().catch(() => {}); });
  await ready(p);

  // ---------- what is offered, and the door ----------
  const offer = await p.evaluate(() => ({ cur: IngLang.lang(), chosen: IngLang.chosen(), langs: IngLang.langs().map(o => [o.c, o.n]),
    html: document.documentElement.lang,
    door: (() => { const s = document.getElementById('introLangSel'); return s ? [...s.options].map(o => [o.value, IngLang.native.text(o)]) : null; })() }));
  console.log('languages offered:', offer.langs.map(x => x.join('=')).join(', '));
  ok(offer.langs.length >= 3 && ['en', 'fr', 'ht'].every(c => offer.langs.some(x => x[0] === c)), 'English, French and Haitian Creole are offered', JSON.stringify(offer.langs));
  const own = { en: 'English', fr: 'Français', ht: 'Kreyòl' };
  ok(offer.langs.every(([c, n]) => !own[c] || n === own[c]), 'each language is named in its own words', JSON.stringify(offer.langs));
  ok(offer.cur === 'en' && offer.chosen === '' && /^en/.test(offer.html), 'a device in English opens in English, with nothing chosen yet', JSON.stringify(offer));
  // 8.39 (her words, 7 December 2026): "remove the language toggle ... from the home page of Ingenium and on the Display panel"
  ok(offer.door === null, 'the welcome door carries no language chooser (it is chosen in Settings, as in Clavis)', JSON.stringify(offer.door));

  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); });
  await p.waitForTimeout(1500);
  await p.evaluate(async () => { try { go('settings'); } catch (e) {} await new Promise(r => setTimeout(r, 900)); });

  // the English as drawn, before any other language: the Settings page's headings, the side bar's keys and the language card, each
  // marked, so that the same elements are read after each change (a part drawn again in between is left out of the comparison)
  const snap = (mark) => p.evaluate((mark) => {
    const T = n => IngLang.native.text(n).replace(/\s+/g, ' ').trim();
    if (mark) [...document.querySelectorAll('#page-settings h2, #page-settings h3, [data-page], #ingLangCard p')].forEach((e, i) => e.setAttribute('data-t836', i));
    const o = {}; document.querySelectorAll('[data-t836]').forEach(e => { o[e.getAttribute('data-t836')] = T(e); }); return o;
  }, mark);
  const both = (a, b) => Object.keys(a).filter(k => k in b);
  const en0 = await snap(true);
  const card = await p.evaluate(() => ({ card: !!document.getElementById('ingLangCard'), sel: !!document.getElementById('setLangSel'),
    legal: ['ingPermitCard', 'termsCard'].map(id => { const c = document.getElementById(id), n = c && c.querySelector('.lg-legal'); return c ? (n ? (n.hidden ? 'hidden' : 'shown') : 'none') : 'no card'; }) }));
  ok(card.card && card.sel, "Settings has a Language card with its chooser", JSON.stringify(card));
  ok(card.legal.every(x => x === 'hidden' || x === 'none' || x === 'no card'), 'in English no note stands on the licence and the terms', JSON.stringify(card.legal));

  // the person's own words, before the change: a message of theirs, a note, a line marked as theirs, and what they are typing
  await p.evaluate(() => {
    const add = (cls, id, attr) => { const d = document.createElement('div'); d.className = cls; d.id = id; if (attr) d.setAttribute(attr, ''); d.textContent = 'Settings'; document.body.appendChild(d); };
    add('msg me', 't836me'); add('sticky-body', 't836note'); add('', 't836user', 'data-user-text'); add('', 't836ctl');
    const box = document.getElementById('chatInput'); if (box) box.value = 'Settings';
  });

  // ---------- French chosen in the Settings card, as a person would ----------
  await p.selectOption('#setLangSel', 'fr').catch(async () => { await p.evaluate(() => IngLang.set('fr')); });
  await p.waitForTimeout(1500);
  const fr = await p.evaluate(() => {
    const T = id => { const e = document.getElementById(id); return e ? IngLang.native.text(e) : null; };
    return { cur: IngLang.lang(), chosen: IngLang.chosen(), html: document.documentElement.lang, stored: localStorage.getItem('ing_lang'),
      h: T('ingLangH'), want: IngLang.t('Language'), ctl: T('t836ctl'), wantCtl: IngLang.t('Settings'), me: T('t836me'), note: T('t836note'), user: T('t836user'),
      box: (document.getElementById('chatInput') || {}).value, codeReads: (document.getElementById('ingLangH') || {}).textContent,
      legal: ['ingPermitCard', 'termsCard'].map(id => { const c = document.getElementById(id), n = c && c.querySelector('.lg-legal'); return c ? (n ? (n.hidden ? 'hidden' : 'shown') : 'none') : 'no card'; }),
      sels: ['setLangSel', 'dpLangSel', 'introLangSel'].map(id => { const s = document.getElementById(id); return s ? s.value : null; }) };
  });
  ok(fr.cur === 'fr' && fr.chosen === 'fr' && fr.stored === 'fr' && fr.html === 'fr', 'choosing French in Settings shows French and keeps the choice', JSON.stringify(fr));
  ok(fr.h && fr.h === fr.want && fr.want !== 'Language', 'the Language card speaks French', fr.h + ' / ' + fr.want);
  ok(fr.ctl === fr.wantCtl && fr.wantCtl !== 'Settings', "the app's own words change", fr.ctl);
  ok(fr.me === 'Settings' && fr.note === 'Settings' && fr.user === 'Settings', "the person's message, note and own line stay as they wrote them", JSON.stringify([fr.me, fr.note, fr.user]));
  ok(fr.box === 'Settings', 'what the person is typing stays as they typed it', fr.box);
  ok(fr.codeReads === 'Language', 'the code still reads its own English from a line shown in French', fr.codeReads);
  ok(fr.legal.every(x => x === 'shown' || x === 'no card') && fr.legal.some(x => x === 'shown'), 'in French the licence and the terms say the English text is the one that applies', JSON.stringify(fr.legal));
  ok(fr.sels.filter(v => v !== null).every(v => v === 'fr'), 'every chooser shows the language chosen', JSON.stringify(fr.sels));
  ok(fr.sels[0] === 'fr' && fr.sels[1] === null && fr.sels[2] === null, 'the language is chosen in Settings only: not in the Display panel, not on the door', JSON.stringify(fr.sels));

  const frNow = await snap(false), common = both(en0, frNow);
  const changed = common.filter(k => frNow[k] !== en0[k]).length;
  ok(common.length >= 10 && changed >= Math.floor(common.length / 2), 'the headings, keys and card of the Settings page are shown in French', changed + ' of ' + common.length + ' changed');

  // names a person gave, dates, times, numbers and the browser's own boxes
  const f2 = await p.evaluate(() => {
    const app = IngLang.app() || 'Ingenium';
    return { name: IngLang.t(app + ' calls you Odile Brassart'), nameWord: IngLang.t(app + ' calls you Settings'), date: IngLang.date('5 Dec 2026'),
      day: IngLang.date('Saturday, 5 December 2026'), time: IngLang.time('7:09 PM'), num: IngLang.num('1234.5'), big: IngLang.num('2,500,000') };
  });
  ok(/Odile Brassart$/.test(f2.name) && !/calls you/.test(f2.name), 'a name a person gave stays as they wrote it inside a French line', f2.name);
  ok(/Settings$/.test(f2.nameWord) && !/calls you/.test(f2.nameWord), 'a name that is also one of the app\'s words is still kept as written', f2.nameWord);
  ok(f2.date === '5 déc. 2026' && f2.day === 'samedi 5 décembre 2026', 'dates are written the French way', JSON.stringify([f2.date, f2.day]));
  ok(f2.time === '19:09', 'times are written on the 24-hour clock', f2.time);
  ok(/^1\s234,5$/.test(f2.num) && /^2\s500\s000$/.test(f2.big), 'numbers take a comma for the decimal point and spaces between thousands', JSON.stringify([f2.num, f2.big]));
  // a message the app gives in a box (its own dialog stands in for the browser's alert; the browser's own box, where one is left, is
  // wrapped by the language layer)
  const seen = () => p.evaluate((w) => [...document.querySelectorAll('body *')].filter(e => e.offsetParent && !e.children.length && IngLang.native.text(e).trim() === w).length, fr.wantCtl);
  const before = await seen();
  await p.evaluate(() => { setTimeout(() => { try { alert('Settings'); } catch (e) {} }, 0); });
  await p.waitForTimeout(700);
  const after = await seen();
  ok((said.length && said[said.length - 1] === fr.wantCtl) || after > before, "a message the app gives in a box is in French", JSON.stringify({ said, before, after }));
  await p.keyboard.press('Escape'); await p.waitForTimeout(300);

  // dictation, the models and Clavis follow the language chosen
  const f3 = await p.evaluate(() => {
    let ears = null; try { ears = window.IngEars && IngEars.lang ? IngEars.lang() : null; } catch (e) { ears = 'error ' + e; }
    let rules = ''; try { rules = typeof window.ingRulesLayer === 'function' ? String(window.ingRulesLayer()) : 'none'; } catch (e) { rules = 'error ' + e; }
    return { ears, rules: rules.slice(-260) };
  });
  ok(f3.ears === 'fr', 'dictation set to follow the app listens in French', String(f3.ears));
  ok(f3.rules === 'none' || /reads this app in French/.test(f3.rules), 'the models are asked to answer in French', f3.rules);

  if (CLAVIS) {
    const has = await p.evaluate(() => !!(window.IngClavisEngine && IngClavisEngine.ok()));
    if (!has) console.log('SKIP Clavis: this edition does not carry it');
    else {
      await p.evaluate(() => IngClavisEngine.search(''));
      const st = await p.waitForFunction(() => /^(ready|failed)$/.test(IngClavisEngine.state()), null, { timeout: 180000, polling: 250 }).then(() => p.evaluate(() => IngClavisEngine.state()), () => 'timeout');
      if (st !== 'ready') ok(false, 'Clavis opens', st);
      else {
        await p.waitForFunction(() => { try { const L = IngClavisEngine.frame().contentWindow.LV; return L && L.lang && L.lang() === 'fr'; } catch (e) { return false; } }, null, { timeout: 15000, polling: 200 }).catch(() => {});
        const c1 = await p.evaluate(() => { try { return IngClavisEngine.frame().contentWindow.LV.lang(); } catch (e) { return 'error ' + e; } });
        ok(c1 === 'fr', 'Clavis opens in French when the app is in French', c1);
        // a language chosen in Clavis itself is kept when the theme changes
        await p.evaluate(() => { const L = IngClavisEngine.frame().contentWindow.LV; L.ui.setLang('ht'); const t = document.body.getAttribute('data-theme'); document.body.setAttribute('data-theme', t || ''); });
        await p.waitForTimeout(600);
        const c2 = await p.evaluate(() => { try { return IngClavisEngine.frame().contentWindow.LV.lang(); } catch (e) { return 'error ' + e; } });
        ok(c2 === 'ht', "a theme change does not undo the language chosen in Clavis itself", c2);
        await p.evaluate(() => IngLang.set('ht'));
        await p.waitForTimeout(600);
        await p.evaluate(() => IngLang.set('fr'));
        await p.waitForTimeout(800);
        const c3 = await p.evaluate(() => { try { return IngClavisEngine.frame().contentWindow.LV.lang(); } catch (e) { return 'error ' + e; } });
        ok(c3 === 'fr', "Clavis follows when the app's language changes again", c3);
      }
      await p.evaluate(async () => { try { go('settings'); } catch (e) {} await new Promise(r => setTimeout(r, 900)); });
    }
  }

  // ---------- Haitian Creole, then back to English ----------
  await p.evaluate(() => IngLang.set('ht'));
  await p.waitForTimeout(1200);
  const ht = await p.evaluate(() => ({ cur: IngLang.lang(), html: document.documentElement.lang, h: IngLang.native.text(document.getElementById('ingLangH')), want: IngLang.t('Language'),
    me: IngLang.native.text(document.getElementById('t836me')), ears: window.IngEars ? IngEars.lang() : null, date: IngLang.date('5 Dec 2026') }));
  ok(ht.cur === 'ht' && ht.html === 'ht' && ht.h === ht.want && ht.want !== 'Language' && ht.want !== 'Langue', 'Haitian Creole is shown when chosen, in its own words and not the French', JSON.stringify(ht));
  ok(ht.me === 'Settings', "the person's message stays as written in Haitian Creole too", ht.me);
  ok(ht.ears === 'ht', 'dictation follows Haitian Creole', String(ht.ears));
  ok(ht.date === '5 desanm 2026', 'dates are written in Haitian Creole', ht.date);

  await p.selectOption('#setLangSel', 'en').catch(async () => { await p.evaluate(() => IngLang.set('en')); });
  await p.waitForTimeout(1500);
  const en1 = await snap(false), common1 = both(en0, en1);
  const back = await p.evaluate(() => ({ cur: IngLang.lang(), html: document.documentElement.lang, ctl: IngLang.native.text(document.getElementById('t836ctl')),
    legal: ['ingPermitCard', 'termsCard'].map(id => { const c = document.getElementById(id), n = c && c.querySelector('.lg-legal'); return c ? (n ? (n.hidden ? 'hidden' : 'shown') : 'none') : 'no card'; }),
    ears: window.IngEars ? IngEars.lang() : null }));
  const diff = common1.filter(k => en1[k] !== en0[k]).map(k => en0[k] + ' -> ' + en1[k]);
  ok(back.cur === 'en' && /^en/.test(back.html) && back.ctl === 'Settings', 'English chosen again shows English', JSON.stringify(back));
  ok(common1.length >= 10 && !diff.length, 'every line comes back exactly as it was in English (' + common1.length + ' read again)', diff.slice(0, 4).join(' | '));
  ok(back.legal.every(x => x !== 'shown'), 'the note on the licence and the terms is hidden again in English', JSON.stringify(back.legal));
  ok(back.ears !== 'fr' && back.ears !== 'ht', 'dictation no longer listens in French', String(back.ears));
  ok(!errs.length, 'no errors while the language changes', errs.slice(0, 3).join(' | '));
  await ctx.close();

  // ---------- a device set to French, nothing chosen: the app opens in French, and the choice stays the device's until one is made ----------
  const ctx2 = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'fr-FR' });
  const p2 = await ctx2.newPage();
  const errs2 = []; p2.on('pageerror', e => errs2.push(e.message.slice(0, 300)));
  await (async () => { await p2.goto(URL, { waitUntil: 'commit', timeout: 300000 }); await p2.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 }); await p2.waitForTimeout(1500); })();
  const dev = await p2.evaluate(() => ({ cur: IngLang.lang(), chosen: IngLang.chosen(), html: document.documentElement.lang,
    enter: (() => { const k = document.getElementById('introEnter'); return k ? IngLang.native.text(k).trim() : null; })(), want: IngLang.t('Enter'),
    door: (document.getElementById('introLangSel') || {}).value }));
  ok(dev.cur === 'fr' && dev.chosen === '' && dev.html === 'fr', 'a device in French opens the app in French, with nothing chosen', JSON.stringify(dev));
  ok(dev.enter === null || (dev.enter === dev.want && dev.want !== 'Enter'), 'the welcome door can be read in French', JSON.stringify(dev));
  ok(dev.door === undefined, 'the door carries no chooser: the device\'s own language is used until one is chosen in Settings', String(dev.door));
  ok(!errs2.length, 'no errors on a device in French', errs2.slice(0, 3).join(' | '));
  await ctx2.close();

  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });

