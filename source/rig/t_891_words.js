// NO LICENCE IS GRANTED. See LICENCE.txt.
// 8.91: no line of What is new is left in English in any of the seven languages, in any edition; neither are Home's next steps, Lector's
// reading of your apps, nor the Troubleshoot page (its room in the master edition, its page of Settings in the full edition).
// The owner's words (25 December 2026): "please make sure that everything in the apps are fully translated in all 8 languages", and
// before it: "there are still sections and areas that still read in English for example, the "Load your model" button".
// Until 8.91 the gift and demo editions (and so Phaistos, made from the gift) showed about 40 lines of What is new in English in every
// language: those editions say Reader where the language files say Lector, and lang_build.py left every such line out. It now carries
// them as the page says them; the lines each edition words its own way (editions.py) have words of their own too.
// The lines of What is new are read from the page itself (its var NEW=[...]), so a line added later is checked as soon as it is there.
// The other lines are written here as the code writes them (modules r261, r108, r321, r329, r381 and r226, with sample names and numbers).
// A line has words when the language's translation knows it; and it must change: a line of parts joined by " · " is read part by part
// when one part is known, so each part that holds plain words must come out changed too.
// One line is left in English on purpose until the owner says otherwise: the master's 7.40 line on Vocatio's counsellor (--allow-740).
//   node t_891_words.js <page url> [--allow-740]
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL_ = process.argv[2], ALLOW740 = process.argv.includes('--allow-740');
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }

// the array of What is new, read with its strings respected: [["8.90", "line", "kind"?], ...]
function news(html) {
  const at = html.indexOf('var NEW=[');
  if (at < 0) return null;
  let i = at + 'var NEW='.length, depth = 0, inStr = false, q = '', end = -1;
  for (; i < html.length; i++) {
    const c = html[i];
    if (inStr) { if (c === '\\') { i++; continue; } if (c === q) inStr = false; continue; }
    if (c === '"' || c === "'") { inStr = true; q = c; continue; }
    if (c === '[') depth++;
    else if (c === ']') { depth--; if (depth === 0) { end = i; break; } }
  }
  if (end < 0) return null;
  const lit = html.slice(at + 'var NEW='.length, end + 1), out = [];
  const rx = /\[\s*"(\d+\.\d+(?:\.\d+)?)"\s*,\s*"((?:[^"\\]|\\.)*)"/g; let m;
  while ((m = rx.exec(lit))) out.push([m[1], JSON.parse('"' + m[2].replace(/\\'/g, "'") + '"')]);
  return out;
}

// Home's next steps (modules r261, the base page's renderNextStep): the words a person sees on the key and under it
const NEXT = ['Your models are downloading', 'Get your first model', 'Add the engine files', "Link your model's file again", 'Load your model',
  'Start a chat', 'One download, about 2 GB, once. After that everything works with no internet.', 'Load Qwen3 8B into the engine',
  'Talk to Qwen3 8B', 'Step 1 of 4', 'Step 3 of 4 · One press. Small models settle in soon; large ones take patience.',
  'Step 4 of 4 · Everything is running, and its answers are written on this device.'];

// Lector's reading of your apps (r108), each sentence a block of its own since 8.91; an edition without Lector says Reader
const LECTOR = ['Its screens, its words, the notes in its code and how it is built.',
  'All of that, and every line of its own code with the functions declared by name, for the deepest documents. With it, Every function is written too.',
  'Measuring your apps…', '12 parts to read.', '1 part to read.', 'Already read: Lector writes from that reading.',
  'Needs about 5.2 GB of the 12.0 GB this Mac can spare.', 'Needs about 3.1 GB of the 6.0 GB this computer can spare.',
  'Reading 12 parts and writing 3 documents.', 'Reading 1 part and writing 1 document.', 'Nothing left to read and writing 2 documents.',
  'The time appears after the first part.', 'Under a minute.', 'About 1 minute.', 'About 25 minutes.', 'About 2 hours 5 minutes.', 'About 1 hour.',
  'This is a rough guide until the first part is read.',
  'Lector will read your apps, part by part. You can watch it here, and press any note to see the part of the app it came from.'];

// Troubleshoot (r329), with the check's lines (r381 in the full edition, r226 in the master's) as r329 shows them: the first sentence, capitalised,
// then the whole; the version line is made from the page's own version, date and edition
const TROUBLE = ['Device memory', 'About 8 GB or more, as the browser rounds it.', 'About 4 GB, as the browser rounds it.',
  'Ready, in the page.', 'ready, in the page. Models kept: 2, 1 ready.', 'Disconnected, in the computer app.',
  'disconnected, in the computer app. Models kept: 0, 0 ready.', 'Busy, in the page.', 'Unknown, in the page.',
  '2 kept (OpenAI, Anthropic); the chat uses this device.',
  '2 kept (OpenAI, Anthropic); the chat uses this device. Their keys stay on this device and are not in this report.',
  'None kept; the chat uses this device.', 'none kept; the chat uses this device. Their keys stay on this device and are not in this report.',
  'None added.', '3 added.', '3 added, 1 with an error at its last test (Gmail).',
  '2 of 300 did not finish loading (p12, p40).', '1 did not open: Vesta.', '14 opened, with 2 errors meanwhile (listed below).',
  'In your order: 1. Mac mini: on; 2. Studio: away.', 'In your order: 1. Mac mini: looking.',
  'Latest: Reply for Qwen3 8B was asked to be 99999 in Chat (14:05); 4096 was kept.', 'Latest: Memory for a model was asked to be nothing (09:30); 8192 was kept.',
  "One setting for each model, the same in Chat, Code and Fabrica. Press a model's key to change it.", 'The apps: press to open',
  'The apps: press to fold it away', 'Word', 'PDF', 'Unknown.', 'Not carried.'];

(async () => {
  const html = await (await fetch(URL_)).text();
  const all = news(html);
  ok(all && all.length > 100, 'the page carries its What is new (var NEW)', all ? all.length + ' lines' : 'not found');
  if (!all) { console.log(pass + ' passed, ' + fail + ' failed'); process.exit(1); }
  const lines = all.filter((x) => !(ALLOW740 && x[0] === '7.40' && /^Vocatio, Your counsellor, Where you could go:/.test(x[1])));
  console.log('NOTE ' + lines.length + ' lines of What is new checked' + (lines.length < all.length ? ' (' + (all.length - lines.length) + ' allowed in English)' : ''));
  const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: { width: 1280, height: 800 }, locale: 'en-GB' })).newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 160)));
  await p.goto(URL_, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(1200);
  await p.evaluate(() => { try { IngLangKey.close(); } catch (e) {} });
  const ed = await p.evaluate(() => ({ e: typeof ING_EDITION === 'string' ? ING_EDITION : 'master', v: typeof ING_VERSION === 'string' ? ING_VERSION : '',
    d: typeof ING_PAGE_DATE === 'string' ? ING_PAGE_DATE : '', lector: !!document.getElementById('page-lector') }));
  const trouble = ed.e === 'master' || ed.e === 'full';
  const reader = (s) => (/^(gift|demo)$/.test(ed.e) ? s.replace(/Lector/g, 'Reader') : s);
  const own = [];
  if (ed.lector) own.push(...LECTOR.map(reader));
  if (trouble) own.push(...TROUBLE, 'Ingenium ' + ed.v + ' (' + ed.d + '), the ' + ed.e + ' edition.');
  console.log('NOTE the ' + ed.e + ' edition: ' + own.length + " of the page's own lines checked besides What is new and the next steps");
  // 8.99: English (US) is English too: its lines are the English ones in American spelling (t_899_us.js checks it)
  const langs = await p.evaluate(() => IngLang.langs().map((L) => L.c || L.code || L).filter((c) => c && !/^en(-|$)/.test(c)));
  ok(langs.length === 7, 'seven languages besides English are offered', JSON.stringify(langs));
  for (const c of langs) {
    const miss = await p.evaluate(([c, L, N, O]) => {
      IngLang.set(c, false);
      // the line has words, and changes; each part of a " · " line that holds plain words changes too
      const words = (s) => /\b[a-z]{3,}\b/.test(s);
      const bad = (s) => {
        if (!IngLang.has(s)) return 'none';
        const t = IngLang.t(s);
        if (words(s) && t === s) return 'unchanged';
        if (s.indexOf(' \u00b7 ') > 0) { const left = s.split(' \u00b7 ').filter((x) => words(x) && t.indexOf(x) >= 0); if (left.length) return 'part unchanged: ' + left[0].slice(0, 50); }
        return '';
      };
      const list = (A) => A.map((s) => [s, bad(s)]).filter((x) => x[1]).map((x) => x[1] + ' | ' + x[0].slice(0, 90));
      return { news: list(L.map((x) => x[1])), next: list(N), own: list(O) };
    }, [c, lines, NEXT, own]);
    ok(miss.news.length === 0, c + ': every line of What is new has words (' + lines.length + ')', miss.news.length + ' without: ' + JSON.stringify(miss.news.slice(0, 6)));
    ok(miss.next.length === 0, c + ": Home's next steps have words (" + NEXT.length + ')', JSON.stringify(miss.next));
    if (own.length) ok(miss.own.length === 0, c + ": Lector's reading" + (trouble ? ' and Troubleshoot have' : ' has') + ' words (' + own.length + ')', miss.own.length + ' without: ' + JSON.stringify(miss.own.slice(0, 8)));
  }
  await p.evaluate(() => IngLang.set('en', false));
  ok(errs.length === 0, 'no page errors', JSON.stringify(errs.slice(0, 4)));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the check stopped: ' + e.message); console.log(pass + ' passed, ' + (fail + 1) + ' failed'); process.exit(1); });
