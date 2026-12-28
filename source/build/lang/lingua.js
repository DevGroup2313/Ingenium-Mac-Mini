/* ============ LINGUA · the app in the language the person chooses (Ingenium 8.36, Phaistos 3.27, 5 December 2026) ============
   Her words (5 December 2026): "I want it to be accurate and done the same way Carpe Diem was done to ensure that it is corrected properly
   and without faults. I want Ingenium and Phaistos to be translated to French, Haitian Creole, Spanish, Portuguese, Italian, Dutch and
   German. I want to add more languages down the line."
   As the family keeps its languages: Carpe Diem and Clavis write each line beside its English; Clavis keeps its Kreyòl keyed by the English
   line (window.LV_HT), a tool lists any line without it, and a page sets the languages side by side for a native speaker. Ingenium's lines
   were written in English alone, across its base and some three hundred modules, so each language is one file keyed by the English line
   (source/build/lang/<code>.json) and this script shows it: every word Ingenium writes on the screen, in a tooltip or for a screen reader,
   as the page draws and redraws itself. A sentence with bold words inside it is read whole, so its words keep their order in each language.
   What the person writes, the models' replies, code and file names are never touched. The code still reads its own English (a key's words,
   a tooltip, a label): each element and text it has changed answers in English to the code, so no part of Ingenium that looks for its own
   words can lose its way, and nothing loops. Dates, times and numbers are written as each language writes them. In English nothing here
   runs: no watcher, no list read. Adding a language is one more file and one line in lang/languages.json.
   8.99 (28 December 2026): English (US) beside English (UK). Her words: "British English and American English in every app's language
   chooser". English (UK) is the English above, and the language of a device set to any English until a language is chosen. English
   (US) runs as the other languages run, with a list made when the page is built (lang/en-US.json, lang_build.py): the app's own
   lines that the other languages know, in American spelling, and its dates with the month first. lang() answers "en" for both, so
   every part of the app that writes or reads English works as it did; code() answers which English is chosen. */
(function (W) {
  "use strict";
  if (W.IngLang) return;
  var D = W.document;
  var LANGS = /*ING_LANGS*/[];
  var KEY = "ing_lang";
  var APP0 = "Ingenium";
  function pd(o, p) { try { return Object.getOwnPropertyDescriptor(o, p) || {}; } catch (e) { return {}; } }
  var NT = { tc: pd(Node.prototype, "textContent"), nv: pd(Node.prototype, "nodeValue"), dt: pd(CharacterData.prototype, "data"),
    it: pd(HTMLElement.prototype, "innerText"), ti: pd(HTMLElement.prototype, "title"), ga: Element.prototype.getAttribute, sa: Element.prototype.setAttribute };
  function tcGet(n) { return NT.tc.get.call(n); }
  function dGet(t) { return NT.dt.get.call(t); }
  function dSet(t, v) { NT.dt.set.call(t, v); }
  function known(c) { for (var i = 0; i < LANGS.length; i++) if (LANGS[i].c === c) return LANGS[i]; return null; }
  /* 8.99: a language may come in more than one form ("en-US", American English, beside "en", British English): the code asks
     lang() for the language itself, so every part of the app that writes or reads English works as it did; the chooser asks code() */
  function base(c) { return String(c || "en").split("-")[0]; }
  function stored() { try { return W.localStorage.getItem(KEY) || ""; } catch (e) { return ""; } }
  /* unless the person has chosen, the device's own language, when the app speaks it (as Clavis does) */
  function device() {
    var l = ""; try { l = String((navigator.languages && navigator.languages[0]) || navigator.language || ""); } catch (e) {}
    l = l.toLowerCase(); var c = l.slice(0, 2); return known(c) ? c : "en";
  }
  var CUR = (function () { var s = stored(); return known(s) ? s : device(); })();
  var DATA = null, X = {}, G = {}, GS = [], SK = {}, PB = {}, PS = {}, PA = [], CACHE = new Map(), MISS = {};
  var ORIG = new WeakMap(), MINE = new WeakMap(), AOR = new WeakMap(), SEGT = new WeakSet(), SH = new WeakSet(), TSH = new WeakSet(), HITS = new WeakMap();
  var PRE = null, APP = APP0, EPOCH = 0, MO = null, BUSY = 0, SKALL = "";
  var ATTRS = ["title", "aria-label", "placeholder", "alt", "aria-description", "aria-roledescription", "aria-valuetext", "data-tip"];
  var SKIPT = { SCRIPT: 1, STYLE: 1, NOSCRIPT: 1, TEXTAREA: 1, CODE: 1, PRE: 1, KBD: 1, SAMP: 1, VAR: 1, TEMPLATE: 1, IFRAME: 1, OBJECT: 1, CANVAS: 1, VIDEO: 1, AUDIO: 1, MATH: 1 };
  /* what the person wrote or chose to keep, and what a model wrote: never translated */
  var SKIPSEL = '[contenteditable]:not([contenteditable="false"]),[translate="no"],.notranslate,[data-no-lang],.cm-editor,.CodeMirror,.monaco-editor';
  /* a page's own name (the side list and its group names, a page's title, the rooms on Home, the tour's chapters, the Display
     panel's rows) may read otherwise than the same word elsewhere, as when a word that names a page also names a thing on another
     page. A language that needs it holds the page's reading as "page|<the English name>" in its x; a word without one reads as it
     always did. The place is looked up only for a word that has such a reading, so the rest of the page costs nothing more */
  var CXSEL = '.nav-btn[data-page],.grp-label,h1.page-title,.tour-entry-chap,.hx-key,.dp-label,[data-lang-cx="page"]', CXK = false;
  function cxOf(el) { if (typeof el === "string") return el; try { return el && el.nodeType === 1 && el.closest(CXSEL) ? "page" : ""; } catch (e) { return ""; } }
  /* 8.75 (23 December 2026): a word that names a key may also describe something, as "Clear" empties a field on a key and is a sound's
     level beside a slider. A language holds the key's reading as "key|<the English word>" in its x; the word reads so on a key (and in a
     key's own tooltip or spoken name), and as it always did everywhere else. As for a page's name, the place is looked up only for a word
     that has such a reading */
  var KXSEL = 'button,[role="button"],[role="menuitem"],input[type="button"],input[type="submit"],input[type="reset"]', KXK = false;
  function onKey(el) { if (typeof el === "string") return el === "key"; try { return !!(el && el.nodeType === 1 && el.closest(KXSEL)); } catch (e) { return false; } }
  /* a sentence ends at a block; any other element inside it (bold words, a link, a key, an icon, a line break) keeps its place */
  var BLOCK = { DIV: 1, P: 1, UL: 1, OL: 1, LI: 1, TABLE: 1, TBODY: 1, THEAD: 1, TFOOT: 1, TR: 1, TD: 1, TH: 1, SECTION: 1, ARTICLE: 1, HEADER: 1,
    FOOTER: 1, NAV: 1, ASIDE: 1, MAIN: 1, H1: 1, H2: 1, H3: 1, H4: 1, H5: 1, H6: 1, FORM: 1, FIELDSET: 1, DETAILS: 1, SUMMARY: 1, DL: 1, DT: 1,
    DD: 1, BLOCKQUOTE: 1, FIGURE: 1, FIGCAPTION: 1, HR: 1, DIALOG: 1, MENU: 1, LEGEND: 1, OPTION: 1, OPTGROUP: 1, SELECT: 1, TEXTAREA: 1,
    SCRIPT: 1, STYLE: 1, TEMPLATE: 1, IFRAME: 1, CANVAS: 1, VIDEO: 1, AUDIO: 1, OBJECT: 1, NOSCRIPT: 1, PRE: 1 };

  function norm(s) { return String(s).replace(/\s+/g, " ").trim(); }
  function esc(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  /* ---------- the language's file ---------- */
  function read(c) {
    var e = D.getElementById("ing-lang-" + c); if (!e) return null;
    try { return JSON.parse(tcGet(e)); } catch (x) { return null; }
  }
  /* {w}: a person's own words in a line (a name they gave), kept exactly as written and never looked up */
  var PH = { "#": "(\\d+(?:[.,:\\u00a0\\u202f]\\d+)*)", n: "(\\d{1,3}(?:,\\d{3})*(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)", s: "(.+?)", w: "(.+?)", l: "(.+?)", r: "(.+?)", q: "([\\u201c\"\\u2018'][^\\u201d\"\\u2019]*[\\u201d\"\\u2019'])", d: null, t: "(\\d{1,2}:\\d{2}(?:\\s?[AaPp]\\.?[Mm]\\.?)?|\\d{1,2}\\s?[AaPp]\\.?[Mm]\\.?)" };
  function load(c) {
    DATA = null; X = {}; G = {}; GS = []; SK = {}; PB = {}; PS = {}; PA = []; CACHE = new Map(); MISS = {}; CXK = false; KXK = false;
    if (c === "en") return;
    var d = read(c); if (!d) return;
    DATA = d; X = d.x || {}; G = d.g || {};
    CXK = Object.keys(X).some(function (k) { return k.indexOf("page|") === 0; });
    KXK = Object.keys(X).some(function (k) { return k.indexOf("key|") === 0; });
    /* a sentence in pieces whose numbers change (a count, a size) is found by its shape, as a line is */
    GS = [];
    Object.keys(G).forEach(function (en) { if (!/\{[#n]\d*\}/.test(en)) return; var names = [];
      var rx = "^" + en.split(/(\{[#n]\d*\})/).map(function (part) { if (/^\{[#n]\d*\}$/.test(part)) { names.push(part); return PH[part.charAt(1)]; } return esc(part); }).join("") + "$";
      try { GS.push({ rx: new RegExp(rx), names: names, to: G[en] }); } catch (e) {} });
    (d.p || []).forEach(function (pr) {
      var en = pr[0], to = pr[1];
      /* a line whose only changing parts are numbers is found at once by its shape */
      if (/^[^{}]*(?:\{[#n]\d*\}[^{}]*)+$/.test(en) && !/\d/.test(en.replace(/\{[#n]\d*\}/g, ""))) { SK[en.replace(/\{[#n]\d*\}/g, "\u0001")] = { en: en, to: to, names: (en.match(/\{[#n]\d*\}/g) || []) }; return; }
      var names = [], rx = "^" + en.split(/(\{[#nsqdtwlr]\d*\})/).map(function (part) {
        var m = /^\{([#nsqdtwlr])(\d*)\}$/.exec(part); if (!m) return esc(part);
        names.push(part); return m[1] === "d" ? "(" + DATE_RX + ")" : PH[m[1]];
      }).join("") + "$";
      var o; try { o = { rx: new RegExp(rx), names: names, to: to }; } catch (e) { return; }
      var head = /^([^{\s]+)\s/.exec(en), tail = /\s([^}\s]+)$/.exec(en);
      if (head) (PB[head[1]] = PB[head[1]] || []).push(o); else if (tail) (PS[tail[1]] = PS[tail[1]] || []).push(o); else PA.push(o);
    });
  }

  /* ---------- numbers, dates and times, as each language writes them ---------- */
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var DAY = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var MS = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec", DS = "Sun|Mon|Tue|Tues|Wed|Thu|Thur|Thurs|Fri|Sat";
  var ML = MON.join("|"), DL = DAY.join("|");
  var DATE_RX = "(?:(?:" + DL + "|" + DS + ")\\.?,? )?(?:\\d{1,2} (?:" + ML + "|" + MS + ")\\.?(?: \\d{4})?|(?:" + ML + "|" + MS + ")\\.? \\d{1,2}(?:st|nd|rd|th)?(?:,? \\d{4})?|(?:" + ML + ") \\d{4})";
  var DATE_ONLY = new RegExp("^" + DATE_RX + "$");
  function monthOf(w) { w = w.replace(/\.$/, "").slice(0, 3).toLowerCase(); for (var i = 0; i < 12; i++) if (MON[i].slice(0, 3).toLowerCase() === w) return i; return -1; }
  function dayOf(w) { w = w.replace(/[.,]$/, "").slice(0, 3).toLowerCase(); for (var i = 0; i < 7; i++) if (DAY[i].slice(0, 3).toLowerCase() === w) return i; return -1; }
  function num(v, quantity) {
    if (!DATA || !DATA.num) return v;
    var dec = DATA.num.dec || ",", grp = DATA.num.grp != null ? DATA.num.grp : " ";
    if (!quantity) return v;
    var m = /^(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?$/.exec(v); if (!m) return v;
    var ip = m[1].replace(/,/g, ""); if (ip.length > 4 || (ip.length === 4 && DATA.num.four)) ip = ip.replace(/\B(?=(\d{3})+(?!\d))/g, grp);
    return ip + (m[2] != null ? dec + m[2] : "");
  }
  function time(v) {
    /* 8.99: American English writes a time as the app writes it */
    if (DATA && DATA.us) return v;
    var m = /^(\d{1,2})(?::(\d{2}))?\s?([AaPp])\.?[Mm]\.?$/.exec(v);
    if (m) { var h = +m[1] % 12 + (/[Pp]/.test(m[3]) ? 12 : 0); return (DATA && DATA.time ? DATA.time : "{H}:{M}").replace("{H}", (h < 10 && DATA && DATA.pad === false ? "" : (h < 10 ? "0" : "")) + h).replace("{M}", m[2] || "00"); }
    m = /^(\d{1,2}):(\d{2})$/.exec(v); if (m && DATA && DATA.time) return DATA.time.replace("{H}", m[1]).replace("{M}", m[2]);
    return v;
  }
  function date(v) {
    if (!DATA || !DATA.dates) return v;
    var t = v.replace(/,/g, " ").replace(/\s+/g, " ").trim().split(" "), wd = -1, mo = -1, dd = "", yy = "", short = false, i = 0;
    var sday = false;
    if (t.length && dayOf(t[0]) >= 0 && /^[A-Za-z]/.test(t[0]) && t[0].length >= 3 && monthOf(t[0]) < 0) { wd = dayOf(t[0]); sday = t[0].replace(/\.$/, "").length <= 4; i = 1; }
    for (; i < t.length; i++) {
      var w = t[i];
      if (/^\d{4}$/.test(w)) yy = w;
      else if (/^\d{1,2}(st|nd|rd|th)?$/.test(w)) dd = String(parseInt(w, 10));
      else if (monthOf(w) >= 0 && mo < 0) { mo = monthOf(w); short = w.replace(/\.$/, "").length <= 4 && MON[mo].length > 4 ? true : (w.length <= 3); }
      else return v;
    }
    if (mo < 0) return v;
    var L = DATA.dates, M = (short && L.monthsShort ? L.monthsShort : L.months)[mo], Wd = wd >= 0 ? ((sday && L.daysShort) ? L.daysShort : (L.days || DAY))[wd] : "";
    var form = (wd >= 0 ? "w" : "") + (dd ? "d" : "") + "m" + (yy ? "y" : "");
    var tpl = (short && L.formsShort && L.formsShort[form]) || (L.forms && L.forms[form]) || (L.forms && L.forms.dmy) || "{D} {M} {Y}";
    return tpl.replace("{W}", Wd).replace("{D}", dd).replace("{M}", M).replace("{Y}", yy).replace(/\s+/g, " ").trim();
  }

  /* a date and time in figures in the order of the United States ("12/5/2026, 7:09:15 PM", as toLocaleString writes it on a
     computer set to American English): a French or Haitian reader takes 12/5 for the 12th of May, so it is written in the
     language's own order ("dnum") and hours. Only the form with AM or PM is changed: that alone is surely in that order. */
  var USDT = /^(\d{1,2})\/(\d{1,2})\/(\d{4}),?\s(\d{1,2}):(\d{2})(?::(\d{2}))?\s?([AaPp])\.?[Mm]\.?$/;
  function usdt(v) {
    var m = USDT.exec(v); if (!m || !DATA || !DATA.dnum) return null;
    var two = function (x) { return (+x < 10 ? "0" : "") + (+x); }, h = +m[4] % 12 + (/[Pp]/.test(m[7]) ? 12 : 0);
    var t = (DATA.time || "{H}:{M}").replace("{H}", (h < 10 && DATA.pad !== false ? "0" : "") + h).replace("{M}", m[5]) + (m[6] ? ":" + m[6] : "");
    return DATA.dnum.replace("{D}", two(m[2])).replace("{M}", two(m[1])).replace("{Y}", m[3]) + " " + t;
  }

  /* 8.99: a date in figures in the British order ("05/12/2026", "28/12/2026, 19:05:33", as toLocaleString writes it in British
     English), written in the American order for American English ("12/5/2026", "12/28/2026, 7:05:33 PM"): an American reader takes
     05/12 for the 12th of May. A date is changed only when it is surely in the British order: its day is past 12, a single figure is
     written with a nought before it (as Britain writes it and the United States does not), or a time on the 24-hour clock follows it.
     A date such as 10/11/2026 could be either, and is left as it is. */
  var GBDT = /^(\d{1,2})\/(\d{1,2})\/(\d{4})(?:,?\s(\d{1,2}):(\d{2})(?::(\d{2}))?)?$/;
  function gbus(v) {
    var m = GBDT.exec(v); if (!m || !DATA || !DATA.us) return null;
    var d = +m[1], mo = +m[2];
    if (mo < 1 || mo > 12 || d < 1 || d > 31) return null;
    if (!(d > 12 || /^0\d$/.test(m[1]) || /^0\d$/.test(m[2]) || m[4] != null)) return null;
    var out = mo + "/" + d + "/" + m[3];
    if (m[4] != null) { var h = +m[4]; if (h > 23) return null; out += ", " + ((h % 12) || 12) + ":" + m[5] + (m[6] ? ":" + m[6] : "") + " " + (h < 12 ? "AM" : "PM"); }
    return out;
  }

  /* ---------- one English line, in the language chosen; null when the language has none for it ---------- */
  /* 8.37: a list of names ("Carpe Diem 1096, The Forge 659 and Lares 0.11", {l}) joined as the language joins one: each name read as
     a line of its own (a version after it kept as it is), and the last two joined by the file's "and" */
  function list(v) {
    var and = (DATA && DATA.and) || "and", i = v.lastIndexOf(" and "), last = i > 0 ? v.slice(i + 5) : null;
    var items = (last == null ? v : v.slice(0, i)).split(", ");
    if (last != null) items.push(last);
    items = items.map(function (it) {
      var r = look(it, 1); if (r != null) return r;
      var m = /^(.*\S)\s(\d[\w.]*)$/.exec(it); if (m) { var nm = look(m[1], 1); if (nm != null) return nm + " " + m[2]; }
      return it;
    });
    if (last == null || items.length < 2) return items.join(", ");
    /* 8.69: a language may change its "and" before some sounds, as its file says ("andBefore": [[the start of the last name, the
       word]]): Spanish writes "e" before an i sound (Clavis e Imago), Italian "ed" before an e */
    var ab = (DATA && DATA.andBefore) || [];
    for (var k = 0; k < ab.length; k++) {
      try { if (new RegExp(ab[k][0]).test(items[items.length - 1])) { and = ab[k][1]; break; } } catch (e) {}
    }
    return items.slice(0, -1).join(", ") + " " + and + " " + items[items.length - 1];
  }
  /* 8.95: {r}, parts the page joins by "; " (Troubleshoot's computers in your order: "1. Mac mini: on; 2. Studio: away"), each read as
     a line of its own, its changing parts included, and joined as the language writes a semicolon (the file's "semi"; French puts a
     no-break space before it). Only a pattern that says {r} reads its parts so: a name or a title in {s} is never read as the app's */
  function parts(v) {
    var sp = v.split("; ");
    for (var i = 0; i < sp.length; i++) { var t = look(sp[i], 0); if (t != null) sp[i] = t; }
    return sp.join((DATA && DATA.semi) || "; ");
  }
  function fill(o, caps) {
    var out = o.to;
    o.names.forEach(function (nm, i) {
      var v = caps[i], k = nm.charAt(1), r = v;
      if (k === "n") r = num(v, true);
      else if (k === "d") r = date(v);
      else if (k === "t") r = time(v);
      else if (k === "s") { var tv = look(v, 1);
        /* 8.70: words made of reasons joined by "; " (a web search that did not answer gives one reason for each place it asked) are read
           reason by reason, and each one known is written in the language chosen */
        if (tv == null && v.indexOf("; ") > 0) { var sp = v.split("; "), sk2 = false; for (var si = 0; si < sp.length; si++) { var sv = look(sp[si], 1); if (sv != null) { sp[si] = sv; sk2 = true; } } if (sk2) tv = sp.join("; "); }
        r = tv != null ? tv : v; }
      else if (k === "l") r = list(v);
      else if (k === "r") r = parts(v);
      if (/\d\}$/.test(nm)) out = out.split(nm).join(r); else out = out.replace(nm, function () { return r; });
    });
    return out;
  }
  /* the app's own name in a line of the language chosen: Phaistos speaks of itself, never of Ingenium; French writes "de Phaistos"
     where it writes "d'Ingenium" (the file's "elide" says how) */
  function appOut(r) {
    if (r == null || APP === APP0 || r.indexOf(APP0) < 0) return r;
    var el = DATA && DATA.elide;
    if (el && !/^[AEIOUYHaeiouyh\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u00ff]/.test(APP)) el.forEach(function (e) { r = r.split(e[0] + APP0).join(e[1] + APP0); });
    return r.split(APP0).join(APP);
  }
  function look(k, depth) {
    var r = X[k]; if (r != null) return r;
    if (APP !== APP0 && k.indexOf(APP) >= 0) { r = X[k.split(APP).join(APP0)]; if (r != null) return appOut(r); }
    if (CACHE.has(k)) return CACHE.get(k);
    r = null;
    var sk = k.replace(/\d+(?:[.,:]\d+)*/g, "\u0001"), o = SK[sk];
    if (o) { var caps = k.match(/\d+(?:[.,:]\d+)*/g) || []; r = fill(o, caps); }
    if (r == null && !depth) {
      var head = /^(\S+)\s/.exec(k), tail = /\s(\S+)$/.exec(k), lists = [head ? PB[head[1]] : null, tail ? PS[tail[1]] : null, PA];
      outer: for (var a = 0; a < lists.length; a++) { var L = lists[a]; if (!L) continue;
        for (var b = 0; b < L.length; b++) { var m = L[b].rx.exec(k); if (m) { r = fill(L[b], m.slice(1)); break outer; } } }
    }
    /* a line of parts joined by " · " (a model's maker, its size, how it works) is read part by part, when one part at least is known */
    if (r == null && !depth && k.indexOf("\u00b7") >= 0) {
      var lead = /^\u00b7\s/.test(k) ? "\u00b7 " : "", parts = (lead ? k.slice(2) : k).split(/\s\u00b7\s/), any = false;
      if (parts.length > 1 || lead) {
        for (var pi = 0; pi < parts.length; pi++) { var pr = parts[pi].indexOf("\u00b7") < 0 ? look(parts[pi], 0) : null; if (pr != null) { parts[pi] = pr; any = true; } }
        if (any) r = lead + parts.join(" \u00b7 ");
      }
    }
    if (r == null && DATE_ONLY.test(k)) { var dv = date(k); if (dv !== k) r = dv; }
    if (r == null && /^\d{1,2}(?::\d{2})?\s?[AaPp]\.?[Mm]\.?$/.test(k)) { var tv2 = time(k); if (tv2 !== k) r = tv2; }
    if (r == null) { var ud = usdt(k); if (ud != null) r = ud; }
    if (r == null && DATA && DATA.us) { var gb = gbus(k); if (gb != null) r = gb; }
    /* a line that names the app by another name is read with the name the file knows, its changing parts included ("Phaistos calls you
       {w}"); the line read again never names it twice over, so this cannot loop */
    if (r == null && APP !== APP0 && k.indexOf(APP) >= 0) { var k2 = k.split(APP).join(APP0); if (k2.indexOf(APP) < 0) { var r2 = look(k2, depth); if (r2 != null) r = appOut(r2); } }
    if (CACHE.size > 6000) CACHE = new Map();
    CACHE.set(k, r);
    return r;
  }
  function tr(s, cx) {
    if (CUR === "en" || !DATA) return null;
    var k = norm(s); if (!k) return null;
    /* 8.99: a line without two letters together is not looked up, except, in American English, a date in figures written in the
       British order, which reads in the American order (gbus) */
    if (!/[A-Za-z]{2}/.test(k)) return DATA.us ? appOut(gbus(k)) : null;
    if (cx && CXK) { var rc = X["page|" + k]; if (rc != null && cxOf(cx) === "page") return appOut(rc); }
    if (cx && KXK) { var rk = X["key|" + k]; if (rk != null && onKey(cx)) return appOut(rk); }
    if (PRE) { try { var p = norm(PRE(k)); if (p !== k) { var rp = look(p, 0); if (rp != null) return appOut(rp); k = p; } } catch (e) {} }
    var r = look(k, 0);
    if (r == null && !DATA.us) MISS[k] = (MISS[k] || 0) + 1;
    return appOut(r);
  }

  /* ---------- the code reads its own English: each element and text Lingua changed answers in English ---------- */
  function enOf(t) { var c = dGet(t), m = MINE.get(t); return (m !== undefined && c === m) ? ORIG.get(t) : c; }
  function enText(n) {
    if (n.nodeType === 3) return enOf(n);
    var s = "", w = D.createTreeWalker(n, NodeFilter.SHOW_TEXT), x;
    while ((x = w.nextNode())) s += enOf(x);
    return s;
  }
  function enInner(el) {
    var s = NT.it.get.call(el), w = D.createTreeWalker(el, NodeFilter.SHOW_TEXT), x, pos = 0, out = "";
    while ((x = w.nextNode())) {
      var m = MINE.get(x); if (m === undefined) continue; var cur = dGet(x); if (cur !== m) continue;
      var tv = norm(cur); if (!tv) continue; var i = s.indexOf(tv, pos); if (i < 0) continue;
      out += s.slice(pos, i) + norm(ORIG.get(x)); pos = i + tv.length;
    }
    return out + s.slice(pos);
  }
  function shieldEl(el) {
    for (var n = el, k = 0; n && n.nodeType === 1 && k < 64; n = n.parentNode, k++) {
      if (SH.has(n)) return; SH.add(n);
      try {
        Object.defineProperty(n, "textContent", { configurable: true, get: function () { return enText(this); }, set: function (v) { NT.tc.set.call(this, v); } });
        if (NT.it.get && n instanceof HTMLElement) Object.defineProperty(n, "innerText", { configurable: true, get: function () { return enInner(this); }, set: function (v) { NT.it.set.call(this, v); } });
      } catch (e) {}
    }
  }
  function shieldText(t) {
    if (TSH.has(t)) return; TSH.add(t);
    var g = function () { return enOf(this); }, s = function (v) { dSet(this, v); };
    try { ["data", "nodeValue", "textContent"].forEach(function (p) { Object.defineProperty(t, p, { configurable: true, get: g, set: s }); }); } catch (e) {}
  }
  function shieldAttr(el) {
    if (el.__lgA) return;
    try {
      Object.defineProperty(el, "__lgA", { value: 1 });
      Object.defineProperty(el, "getAttribute", { configurable: true, writable: true, value: function (n) {
        var v = NT.ga.call(this, n), r = AOR.get(this), k = String(n).toLowerCase(); return (r && r[k] && v === r[k].v) ? r[k].en : v; } });
      if (NT.ti.get && el instanceof HTMLElement) Object.defineProperty(el, "title", { configurable: true, get: function () { var v = this.getAttribute("title"); return v == null ? "" : v; }, set: function (v) { NT.sa.call(this, "title", v); } });
    } catch (e) {}
  }

  /* ---------- what is never read: the person's own words, code, and what a model wrote ---------- */
  var SKC = new WeakMap(), SKE = -1;
  function skipEl(el) {
    if (SKE !== EPOCH) { SKC = new WeakMap(); SKE = EPOCH; }
    var c = SKC.get(el); if (c !== undefined) return c;
    var r = false;
    for (var n = el; n && n.nodeType === 1; n = n.parentNode) {
      if (SKIPT[n.nodeName] || SKIPT[String(n.nodeName).toUpperCase()]) { r = true; break; }
      var sc = SKC.get(n); if (sc !== undefined && n !== el) { r = sc; break; }
    }
    if (!r) try { r = !!el.closest(skall()); } catch (e) {}
    SKC.set(el, r); return r;
  }
  function skall() { if (!SKALL) SKALL = SKIPSEL + (W.IngLangSkip ? "," + W.IngLangSkip : ""); return SKALL; }
  function skipOne(n) { try { return n.matches(skall()); } catch (e) { return false; } }

  /* ---------- writing it on the page ---------- */
  function hot(n) { var h = HITS.get(n) || { t: 0, n: 0 }, now = Date.now(); if (now - h.t > 2000) { h.t = now; h.n = 0; } h.n++; HITS.set(n, h); return h.n > 24; }
  function doText(t) {
    var p = t.parentNode; if (!p || p.nodeType !== 1 || SEGT.has(t)) return;
    var cur = dGet(t); if (!cur || !/\S/.test(cur)) return;
    if (skipEl(p)) return;
    var mine = MINE.get(t), en;
    if (mine !== undefined && cur === mine) en = ORIG.get(t); else { en = cur; ORIG.set(t, en); MINE.delete(t); }
    var out = tr(en, p);
    if (out == null) { if (mine !== undefined && cur === mine) { dSet(t, en); MINE.delete(t); } return; }
    var v = /^\s*/.exec(en)[0] + out + /\s*$/.exec(en)[0];
    if (v !== cur) { if (hot(t)) return; dSet(t, v); }
    MINE.set(t, v); shieldText(t); shieldEl(p);
  }
  /* a sentence drawn in pieces (bold words inside, or text written in parts) is read whole, so its words keep their order */
  function tplOf(el) {
    var kids = el.childNodes, texts = 0, inl = [], tpl = "", gaps = [[]], any = false;
    for (var i = 0; i < kids.length; i++) {
      var c = kids[i];
      if (c.nodeType === 3) { texts++; gaps[gaps.length - 1].push(c); tpl += enOf(c); if (/[A-Za-z]/.test(dGet(c))) any = true; }
      else if (c.nodeType === 1) { if (BLOCK[c.nodeName] || BLOCK[String(c.nodeName).toUpperCase()]) return null; inl.push(c); tpl += "{" + inl.length + "}"; gaps.push([]); }
    }
    if (!any || (texts < 2 && !inl.length)) return null;
    return { k: norm(tpl), inl: inl, gaps: gaps, texts: texts };
  }
  function doSeg(el) {
    if (!el || el.nodeType !== 1 || skipEl(el)) return false;
    var T = tplOf(el); if (!T) return false;
    var k = T.k, inl = T.inl, gaps = T.gaps, to = null;
    if (!inl.length) to = tr(k);
    else if (CUR !== "en" && DATA) {
      to = G[k]; if (to == null && APP !== APP0 && k.indexOf(APP) >= 0) { to = G[k.split(APP).join(APP0)]; }
      if (to == null && GS.length && /\d/.test(k.replace(/\{\d+\}/g, ""))) for (var gi = 0; gi < GS.length; gi++) { var gm = GS[gi].rx.exec(k); if (gm) { to = fill(GS[gi], gm.slice(1)); break; } }
      if (to == null && PRE) { try { var pk = norm(PRE(k)); to = G[pk]; if (to == null && APP !== APP0 && pk.indexOf(APP) >= 0) { to = G[pk.split(APP).join(APP0)]; } } catch (e) {} }
      if (to == null && T.texts > 1 && !DATA.us) MISS["\u00a7 " + k] = (MISS["\u00a7 " + k] || 0) + 1;
    }
    if (to == null) { gaps.forEach(function (g) { g.forEach(function (t) { SEGT.delete(t); }); }); return restoreSeg(gaps); }
    to = appOut(to);
    var pieces = to.split(/\{\d+\}/), order = (to.match(/\{(\d+)\}/g) || []).map(function (x) { return +x.slice(1, -1); });
    for (var j = 0; j < order.length; j++) if (order[j] !== j + 1) return false;
    if (pieces.length !== gaps.length) return false;
    gaps.forEach(function (g, gi) {
      var piece = pieces[gi], last = gi === gaps.length - 1;
      if (!g.length) { if (!piece) return; var nt = D.createTextNode(piece); ORIG.set(nt, ""); MINE.set(nt, piece); SEGT.add(nt); shieldText(nt);
        el.insertBefore(nt, gi < inl.length ? inl[gi] : null); return; }
      var lead = gi === 0 ? /^\s*/.exec(enOf(g[0]))[0] : "", trail = last ? /\s*$/.exec(enOf(g[g.length - 1]))[0] : "";
      if (gi === 0) piece = piece.replace(/^\s+/, ""); if (last) piece = piece.replace(/\s+$/, "");
      g.forEach(function (t, ti) {
        var en = enOf(t); ORIG.set(t, en); var v = ti === 0 ? lead + piece + trail : "";
        if (dGet(t) !== v) dSet(t, v); MINE.set(t, v); SEGT.add(t); shieldText(t);
      });
    });
    shieldEl(el);
    return true;
  }
  function restoreSeg(gaps) {
    gaps.forEach(function (g) { g.forEach(function (t) { var m = MINE.get(t); if (m !== undefined && dGet(t) === m) { dSet(t, ORIG.get(t)); MINE.delete(t); } }); });
    return false;
  }
  function doAttr(el, a) {
    if (a === "value" && !(el.nodeName === "INPUT" && /^(button|submit|reset)$/i.test(el.type))) return;
    var cur = NT.ga.call(el, a); if (cur == null || !/[A-Za-z]{2}/.test(cur)) return;
    var up = el.parentNode; if (up && up.nodeType === 1 && skipEl(up)) return;
    if (el.closest && el.closest('[translate="no"],.notranslate,[data-no-lang]')) return;
    var rec = AOR.get(el), mine = rec && rec[a], en = (mine && cur === mine.v) ? mine.en : cur;
    var out = tr(en, el);
    if (out == null) { if (mine && cur === mine.v) { NT.sa.call(el, a, en); delete rec[a]; } return; }
    if (out !== cur) { if (hot(el)) return; NT.sa.call(el, a, out); }
    if (!rec) { rec = {}; AOR.set(el, rec); }
    rec[a] = { en: en, v: out }; shieldAttr(el);
  }
  function attrs(el) { for (var i = 0; i < ATTRS.length; i++) if (el.hasAttribute && el.hasAttribute(ATTRS[i])) doAttr(el, ATTRS[i]); }
  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { var pp = root.parentNode; if (pp && pp.nodeType === 1 && !SEGT.has(root) && !(pp.childNodes.length > 1 && doSeg(pp))) doText(root); return; }
    if (root.nodeType !== 1 && root.nodeType !== 11 && root.nodeType !== 9) return;
    if (root.nodeType === 1 && skipEl(root)) { attrs(root); return; }
    var w = D.createTreeWalker(root, NodeFilter.SHOW_ELEMENT, { acceptNode: function (n) { if (SKIPT[n.nodeName] || skipOne(n)) { attrs(n); return NodeFilter.FILTER_REJECT; } return NodeFilter.FILTER_ACCEPT; } }), el = root.nodeType === 1 ? root : w.nextNode();
    while (el) {
      attrs(el);
      if (el.nodeName === "INPUT" && /^(button|submit|reset)$/i.test(el.type)) doAttr(el, "value");
      var kids = el.childNodes, nt = 0;
      for (var j = 0; j < kids.length; j++) if (kids[j].nodeType === 3 && /\S/.test(dGet(kids[j]))) nt++;
      if (nt) {
        var segd = (kids.length > 1) && doSeg(el);
        if (!segd) for (var q = 0; q < kids.length; q++) if (kids[q].nodeType === 3) doText(kids[q]);
      }
      el = w.nextNode();
    }
  }
  function onMut(ms) {
    EPOCH++;
    if (BUSY) return;
    BUSY = 1;
    try {
      for (var i = 0; i < ms.length; i++) {
        var m = ms[i];
        if (m.type === "childList") { for (var j = 0; j < m.addedNodes.length; j++) walk(m.addedNodes[j]); if (m.target && m.target.nodeType === 1 && m.addedNodes.length && !skipEl(m.target)) { var ch = m.target.childNodes;
          /* a sentence in pieces is read whole; when it is not one, each text in it is read alone, as walk() does, so a word drawn
             just before its chevron (the effort key) keeps its translation */
          if (ch.length > 1 && !doSeg(m.target)) for (var q = 0; q < ch.length; q++) if (ch[q].nodeType === 3) doText(ch[q]); } }
        /* 8.79: when one text of a sentence in pieces changes and the whole is not a known line, every text in it is read alone again,
           as walk() does, and not only the one that changed: Phaistos writes its name again in one half of a help line, and until
           now the other half went back to English (the help panel, at New to this) */
        else if (m.type === "characterData") { var t = m.target, p = t.parentNode; if (p && p.nodeType === 1 && (SEGT.has(t) || p.childNodes.length > 1)) { SEGT.delete(t); if (!doSeg(p)) { var cc = p.childNodes; for (var q2 = 0; q2 < cc.length; q2++) if (cc[q2].nodeType === 3) doText(cc[q2]); } } else doText(t); }
        else if (m.type === "attributes") doAttr(m.target, m.attributeName);
      }
    } catch (e) {}
    if (MO) MO.takeRecords();
    EPOCH++;
    BUSY = 0;
  }
  function watch(on) {
    if (on && !MO && W.MutationObserver) {
      MO = new MutationObserver(onMut);
      MO.observe(D.documentElement || D, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ATTRS.concat(["value"]) });
    } else if (!on && MO) { MO.disconnect(); MO = null; }
  }
  function all() {
    if (MO) onMut(MO.takeRecords());
    BUSY = 1; EPOCH++;
    try { walk(D.documentElement); } catch (e) {}
    if (MO) MO.takeRecords();
    EPOCH++; BUSY = 0;
  }
  function htmlLang() { try { var L = known(CUR); D.documentElement.setAttribute("lang", L && L.h ? L.h : CUR); } catch (e) {} }

  function set(c, keep) {
    if (!known(c)) return false;
    if (keep !== false) { try { W.localStorage.setItem(KEY, c); } catch (e) {} }
    if (c === CUR) return true;
    var was = CUR; CUR = c; load(c); htmlLang();
    if (c !== "en") watch(true);
    all();
    if (c === "en") watch(false);
    try { W.dispatchEvent(new CustomEvent("ing-lang", { detail: { lang: c, was: was } })); } catch (e) {}
    return true;
  }

  /* the browser's own boxes (few are left; Ingenium asks in its own dialog) say their words in the language chosen too */
  ["alert", "confirm", "prompt"].forEach(function (f) {
    var o = W[f]; if (typeof o !== "function") return;
    W[f] = function (m) { var a = Array.prototype.slice.call(arguments); if (typeof a[0] === "string") { var r = tr(a[0]); if (r != null) a[0] = r; } return o.apply(W, a); };
  });

  W.IngLang = {
    lang: function () { return base(CUR); },
    code: function () { return CUR; },
    langs: function () { return LANGS.slice(); },
    info: function (c) { return known(c || CUR); },
    chosen: function () { return known(stored()) ? stored() : ""; },
    set: set,
    t: function (s, cx) { var r = tr(s, cx); return r == null ? String(s) : r; },
    has: function (s, cx) { return tr(s, cx) != null; },
    en: function (n) { return n ? (n.nodeType === 3 ? enOf(n) : enText(n)) : ""; },
    loc: function () { var L = known(CUR); return (L && L.l) || "en-GB"; },
    date: function (v) { return date(v); }, time: function (v) { return time(v); }, num: function (v) { return num(String(v), true); },
    missing: function () { return MISS; },
    refresh: function () { CACHE = new Map(); if (CUR !== "en") all(); },
    pre: function (f) { PRE = typeof f === "function" ? f : null; CACHE = new Map(); if (CUR !== "en") all(); },
    app: function (n) { if (n && typeof n === "string") { APP = n; CACHE = new Map(); if (CUR !== "en") all(); } return APP; },
    walk: function (root) { if (CUR !== "en") { BUSY = 1; EPOCH++; try { walk(root); } catch (e) {} if (MO) MO.takeRecords(); EPOCH++; BUSY = 0; } },
    skip: function (sel) { if (sel) { W.IngLangSkip = (W.IngLangSkip ? W.IngLangSkip + "," : "") + sel; SKALL = ""; } return skall(); },
    tpl: function (el) { var T = el && el.nodeType === 1 ? tplOf(el) : null; return T ? T.k : null; },
    native: { text: function (n) { return tcGet(n); }, inner: function (n) { return NT.it.get.call(n); }, attr: function (n, a) { return NT.ga.call(n, a); } }
  };
  load(CUR); htmlLang();
  if (CUR !== "en" && DATA) { watch(true); all(); }
})(window);
