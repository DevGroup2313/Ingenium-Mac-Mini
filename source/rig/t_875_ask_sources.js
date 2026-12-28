/* t_875_ask_sources.js (8.75, 23 December 2026): a request for sources is heard in every language the app speaks, not only in English,
   French and Kreyòl. Reads the words from modules/r241.js, or from a built page given as the first argument (Ingenium or Phaistos), and
   asks its own asks() about lines that ask for sources and lines that do not, in the language each line is written in.
   Run from source/:  node rig/t_875_ask_sources.js [page.html]                                                              no browser */
const fs = require('fs'), path = require('path'), vm = require('vm');
const file = process.argv[2] || path.join(__dirname, '..', 'build', 'modules', 'r241.js');
const src = fs.readFileSync(file, 'utf8');
const a = src.indexOf('var ASKS=/'), b = src.indexOf('W.ingAsksSources=', a);
if (a < 0 || b < 0) { console.log('FAIL the words for sources were not found in ' + file); process.exit(1); }
let cur = 'en';
const box = { W: { IngLang: { lang: () => cur } }, String };
vm.createContext(box);
vm.runInContext(src.slice(a, b) + '\nthis.asks = asks;', box);
let P = 0, F = 0;
const ok = (c, m) => { if (c) P++; else { F++; console.log('  not as expected: ' + m); } };
const T = {
  en: { yes: ['Can you give me sources?', 'Cite them please', 'Where did you get that figure?', 'with references'],
        no: ['Write me a poem about the sea', 'Summarise this page'] },
  fr: { yes: ['Donnez-moi les références', "D'où vient ce chiffre ?", 'avec une bibliographie', 'Citez vos sources'],
        no: ['Écris-moi un poème sur la mer', 'Résume cette page'] },
  ht: { yes: ['Ban m sous yo', 'mete referans yo'], no: ['Ekri yon powèm sou lanmè a'] },
  es: { yes: ['Dame las fuentes, por favor', 'con citas', '¿De dónde viene ese dato?', 'añade referencias', 'con notas al pie', 'una bibliografía'],
        no: ['Escríbeme un poema sobre el mar', '¿De dónde eres?', 'Tengo una cita con el médico', 'Resume esta página'] },
  pt: { yes: ['Com fontes, por favor', 'quero as referências', 'De onde vem esse número?', 'com citações', 'notas de rodapé'],
        no: ['Escreva um poema sobre o mar', 'De onde você é?', 'Resuma esta página'] },
  it: { yes: ['Con fonti, per favore', 'cita le fonti', 'Da dove viene questo dato?', 'aggiungi i riferimenti', 'una bibliografia'],
        no: ['Scrivimi una poesia sul mare', 'Da dove sei?', 'Riassumi questa pagina'] },
  nl: { yes: ['Met bronnen graag', 'Waar komt dat getal vandaan?', 'met bronvermelding', 'voeg referenties toe', 'met voetnoten'],
        no: ['Schrijf een gedicht over de zee', 'Vat deze pagina samen', 'Geef me een mooi citaat over de zee'] },
  de: { yes: ['Mit Quellen bitte', 'Woher stammt diese Zahl?', 'mit Quellenangaben', 'bitte mit Fußnoten', 'ein Literaturverzeichnis'],
        no: ['Schreib mir ein Gedicht über das Meer', 'Woher kommst du?', 'Gib mir ein schönes Zitat über das Meer', 'Fasse diese Seite zusammen'] },
};
for (const [lang, t] of Object.entries(T)) {
  cur = lang;
  for (const s of t.yes) ok(box.asks(s) === true, lang + ': heard as asking for sources: "' + s + '"');
  for (const s of t.no) ok(box.asks(s) === false, lang + ': not a request for sources: "' + s + '"');
}
// a line in one language is not read with another's words: a Spanish request while the app speaks German is heard only through English words
cur = 'de'; ok(box.asks('Dame las fuentes') === false, 'de: Spanish words are not German ones');
cur = 'es'; ok(box.asks('Mit Quellen bitte') === false, 'es: German words are not Spanish ones');
console.log(P + ' passed, ' + F + ' failed');
process.exit(F ? 1 : 0);
