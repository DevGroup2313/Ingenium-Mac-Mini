// NO LICENCE IS GRANTED. See LICENCE.txt.
// 8.79 (Phaistos 3.72): two faults found when the help panel and the tour were read in seven languages on 23 December 2026.
//  1. A line drawn in pieces (several texts in one element) whose first piece is written again by other code, in English (Phaistos's
//     name check writes its name in the first half of a help line): until now only the piece written again was read, and the other
//     pieces went back to English. Each piece must stay in the chosen language. This part runs lang/lingua.js itself on a page of its own.
//  2. The Expert level shows each tour card's first sentences, and the help panel's Expert level each line's first sentence. A sentence
//     ended at every . ! or ? followed by a space, so the Help card was cut inside its own key's name ("... Its What is this?"). A
//     sentence now ends only where the next word does not begin with a small letter. This part runs r144.js's own two functions.
// Every line here is invented for the test.
//   node t_879_pieces.js
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path');
const BUILD = path.join(__dirname, '..', 'build');
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }

(async () => {
  // ---------- 1. the pieces of one line ----------
  const A = "Mentes holds the models, Phaistos's own.", B = 'A model is one large file.';
  const data = { x: { [A]: 'Mentes contient les modèles, ceux de Phaistos.', [B]: 'Un modèle est un seul gros fichier.' }, g: {}, p: [] };
  const js = fs.readFileSync(path.join(BUILD, 'lang', 'lingua.js'), 'utf8')
    .replace('/*ING_LANGS*/[]', '[{"c":"en","n":"English"},{"c":"fr","n":"Français","h":"fr","l":"fr-FR"}]');
  ok(js.indexOf('8.79: when one text of a sentence in pieces changes') >= 0, 'lingua.js carries the 8.79 reading of a line in pieces');
  const html = "<!doctype html><html><head><meta charset=utf-8><script>localStorage.setItem('ing_lang','fr');</script>" +
    '<script type="application/json" id="ing-lang-fr">' + JSON.stringify(data).replace(/</g, '\\u003c') + '</script></head><body><script>' +
    js.replace(/<\/script/gi, '<\\/script') + '</script></body></html>';
  const b = await pw.chromium.launch();
  try {
    const p = await (await b.newContext()).newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(String(e)));
    // a page of its own, opened from a file (a page set from a string may not keep a language choice)
    const dir = fs.mkdtempSync(path.join(require('os').tmpdir(), 't878-')), file = path.join(dir, 'pieces.html');
    fs.writeFileSync(file, html);
    await p.goto('file://' + file, { waitUntil: 'load' });
    const r = await p.evaluate(([A, B]) => new Promise((res) => {
      const el = document.createElement('p'); const n = [A, ' ', B].map((x) => document.createTextNode(x)); n.forEach((x) => el.appendChild(x));
      document.body.appendChild(el);
      const show = () => n.map((x) => IngLang.native.text(x)).join('|');
      setTimeout(() => { const first = show(); n[0].nodeValue = n[0].nodeValue;   // written again, in English
        setTimeout(() => { const once = show(); n[2].nodeValue = n[2].nodeValue;     // and the other half too
          setTimeout(() => res({ lang: IngLang.lang(), first, once, twice: show() }), 60); }, 60); }, 60);
    }), [A, B]);
    ok(r.lang === 'fr', 'the page reads in French', r.lang);
    const want = 'Mentes contient les modèles, ceux de Phaistos.| |Un modèle est un seul gros fichier.';
    ok(r.first === want, 'both pieces read in French at first', r.first);
    ok(r.once === want, 'after the first piece is written again in English, both pieces still read in French', r.once);
    ok(r.twice === want, 'after the second piece is written again too, both still read in French', r.twice);
    ok(!errs.length, 'no error on the page', errs.join(' / '));
  } finally { await b.close(); }

  // ---------- 2. where a sentence ends ----------
  const src = fs.readFileSync(path.join(BUILD, 'modules', 'r144.js'), 'utf8');
  const f1 = /function firstSentence\(t\)\{[^\n]*\n/.exec(src), f2 = /function sentences\(t\)\{[\s\S]*?return out\.length\?out:\[t\];\}\n/.exec(src);
  ok(!!f1 && !!f2, "r144.js's firstSentence and sentences are found");
  if (f1 && f2) {
    const lib = new Function(f1[0] + f2[0] + 'return {firstSentence:firstSentence,sentences:sentences};')();
    const help = "The help panel explains the page you are on, and tips for your level. Its What is this? key explains any part you point at. Esc closes it.";
    ok(lib.firstSentence(help) === 'The help panel explains the page you are on, and tips for your level.', 'the first sentence ends at the real full stop', lib.firstSentence(help));
    const s = lib.sentences(help);
    ok(s.length === 3 && s[1].trim() === 'Its What is this? key explains any part you point at.', 'a key named "What is this?" stays inside its sentence', JSON.stringify(s));
    ok(s.join('') === help, 'the sentences put together give the line back whole', s.join(''));
    const t2 = lib.sentences('Open it at 9 a.m. on a Monday. Then press Done! 2 more steps wait. 🌱 One last card.');
    ok(t2.length === 4, 'abbreviations followed by a small letter do not end a sentence; a number or a picture after the stop does', JSON.stringify(t2));
    ok(lib.firstSentence('One sentence only') === 'One sentence only', 'a line with no stop is one sentence');
    ok(lib.firstSentence('Ends here.') === 'Ends here.', 'a stop at the very end ends the sentence');
  }
  console.log('\n' + pass + ' passed, ' + fail + ' failed');
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
