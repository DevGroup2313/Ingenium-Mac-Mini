/* Ingenium 8.69 and Phaistos 3.63: a page's own name, and a word redrawn before its chevron (22 December 2026).
   Her words (22 December 2026): "make sure that all of the English titled pages are renamed to the chosen language inside of the app
   so that there is full parity across the board".
   Her choices (22 December 2026): the Code page stays "Code" in French; the Browser page is "Internet" in French and "Entènèt" in
   Kreyòl; German and Dutch keep the English words their speakers know (the Home page is "Home"); everything else stays as it was.
   No language ships a page reading of its own yet ("page|<name>"); the feature is here for when one is chosen. This test builds a
   small page from lang/lingua.js as it stands, with TEST lines only (not the app's words), and checks:
   - with a test page reading ("page|Code"), a name in the side list, its tooltip, a page's title and a side key added later take it;
   - the same word elsewhere (the Code key in Adamas) keeps its own reading ("Code");
   - the effort key, emptied and redrawn as its word and then its chevron, keeps its translation ("Hoch", not "High");
   - English again shows every word as it was.
   Usage: node rig/t_869_page_names.js */
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), os = require('os'), path = require('path');
const LINGUA = path.join(__dirname, '..', 'build', 'lang', 'lingua.js');
(async () => {
  const langs = [{ c: 'en', n: 'English', e: 'English', l: 'en-GB', h: 'en' }, { c: 'de', n: 'Deutsch', e: 'German', l: 'de-DE', h: 'de' }];
  let js = fs.readFileSync(LINGUA, 'utf8');
  if (js.indexOf('/*ING_LANGS*/[]') < 0) throw new Error('lingua.js: its place for the languages is not there');
  js = js.replace('/*ING_LANGS*/[]', '/*ING_LANGS*/' + JSON.stringify(langs));
  const de = { x: { 'High': 'Hoch', 'Settings': 'Einstellungen', 'Home': 'Startseite', 'page|Home': 'Startseite', 'Chat': 'Chat', 'page|Chat': 'Gespräch',
    'page|Code': 'Programmieren', 'Effort: High. Press to choose.': 'Aufwand: Hoch. Drücke zum Wählen.' }, g: {}, p: [] };
  const html = '<!doctype html><html><head><meta charset="utf-8"></head><body>' +
    '<nav class="dock"><button class="nav-btn" data-page="home" title="Home"><svg></svg>Home</button><button class="nav-btn" data-page="code" title="Code"><svg></svg>Code</button>' +
    '<button class="nav-btn" data-page="chat"><svg></svg>Chat</button><button class="nav-btn" data-page="settings"><svg></svg>Settings</button></nav>' +
    '<section id="page-code"><h1 class="page-title">Code</h1><span class="seg"><button id="viewCode" class="seg-btn">Code</button></span></section>' +
    '<div class="chat"><button id="effKey" aria-label="Effort: High. Press to choose.">High<span class="chev">\u25be</span></button></div>' +
    '<script type="application/json" id="ing-lang-de">' + JSON.stringify(de) + '</script><script id="ing-lingua">' + js + '</script></body></html>';
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 't869names-')), file = path.join(dir, 'page.html');
  fs.writeFileSync(file, html);
  const b = await pw.chromium.launch(); const p = await (await b.newContext()).newPage();
  await p.goto('file://' + file);
  const r = await p.evaluate(async () => {
    const shown = (sel) => { const e = document.querySelector(sel); let s = ''; const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) s += IngLang.native.text(n); return s; };
    const tick = () => new Promise(res => setTimeout(res, 60));
    IngLang.set('de', false); await tick();
    const out = { navHome: shown('[data-page=home]'), navCode: shown('[data-page=code]'), navChat: shown('[data-page=chat]'), navSettings: shown('[data-page=settings]'),
      navCodeTitle: IngLang.native.attr(document.querySelector('[data-page=code]'), 'title'), h1: shown('h1.page-title'), viewCode: shown('#viewCode'),
      effFirst: shown('#effKey'), tPage: IngLang.t('Code', 'page'), tPlain: IngLang.t('Code'), enNav: document.querySelector('[data-page=code]').textContent };
    const k = document.getElementById('effKey');
    for (let i = 0; i < 3; i++) { k.innerHTML = ''; k.appendChild(document.createTextNode('High')); const c = document.createElement('span'); c.className = 'chev'; c.textContent = '\u25be'; k.appendChild(c); }
    await tick(); out.effAfterRedraw = shown('#effKey');
    const nb = document.createElement('button'); nb.className = 'nav-btn'; nb.setAttribute('data-page', 'code2'); nb.innerHTML = '<svg></svg>Code'; document.querySelector('nav').appendChild(nb);
    await tick(); out.navLater = shown('[data-page=code2]');
    IngLang.set('en', false); await tick(); out.backEn = [shown('[data-page=code]'), shown('#effKey'), shown('#viewCode'), shown('[data-page=home]')].join(' / ');
    return out; });
  await b.close(); fs.rmSync(dir, { recursive: true, force: true });
  const checks = [
    ['test lines: the side list takes the page reading of Home', 'navHome', 'Startseite'],
    ['test lines: the side list takes the page reading of Code', 'navCode', 'Programmieren'],
    ['test lines: the side list takes the page reading of Chat', 'navChat', 'Gespräch'],
    ['test lines: a name with no page reading reads as before', 'navSettings', 'Einstellungen'],
    ['test lines: the side key\'s tooltip takes the page reading', 'navCodeTitle', 'Programmieren'],
    ['test lines: the page\'s title takes the page reading', 'h1', 'Programmieren'],
    ['test lines: the Code key in Adamas keeps the plain reading (code, not the page)', 'viewCode', 'Code'],
    ['German: the effort key reads "Hoch"', 'effFirst', 'Hoch\u25be'],
    ['test lines: IngLang.t(word, "page") gives the page reading', 'tPage', 'Programmieren'],
    ['test lines: IngLang.t(word) gives the plain reading', 'tPlain', 'Code'],
    ['the code still reads its own English from a side key', 'enNav', 'Code'],
    ['German: the effort key, redrawn as its word and then its chevron, keeps "Hoch"', 'effAfterRedraw', 'Hoch\u25be'],
    ['test lines: a side key added later takes the page reading', 'navLater', 'Programmieren'],
    ['English again: every word as it was', 'backEn', 'Code / High\u25be / Code / Home'],
  ];
  let bad = 0;
  for (const [what, k, want] of checks) { const ok = r[k] === want; if (!ok) bad++; console.log((ok ? 'PASS ' : 'FAIL ') + what + (ok ? '' : ' (shown ' + JSON.stringify(r[k]) + ', wanted ' + JSON.stringify(want) + ')')); }
  console.log((checks.length - bad) + ' passed, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
