var BUILD = /*@@BUILD@@*/{};
(function () {
"use strict";
/* ============================== words ============================== */
/* The research pages are written in English for now; the bar, the keys and the rooms speak English and French, as before. */
var W = {
  en: { navQuestion: "The question", navArgument: "The argument", navStudy: "The study", navInstruments: "The instruments", navPrinciples: "Principles", navDemos: "Demonstrations",
    refreshWord: "Refresh", refreshTip: "Refresh the page if it freezes or looks wrong", langTip: "Choose the language", langHead: "Language", theme: ["Night", "Day"], themeTip: "Change between Day and Night",
    back: "← The Offline Project", tour: "Start the guided tour", alone: "Open on its own ↗", computer: "Computer", tablet: "Tablet", phone: "Phone",
    rights: "All rights reserved.", runs: "On your devices", tryH: "Try this",
    opening: "Opening {app}", sizeLine: "{mb} MB, opened in this page. Nothing is sent anywhere.", ready: "{app} is open. Everything you do stays in this browser.",
    tourGo: "The tour has started in the app.", tourWait: "The app is still opening.", tourNone: "This app keeps its tour in its own menu.",
    failed: "This demonstration could not be opened here. Try “Open on its own”.", parts: "Opening, {pct}%",
    door: "Open {app}", book: "The instruments", thisDemo: "Shown here", sealGo: "{app}: open its live demonstration", sealSee: "{app}: see its instrument" },
  fr: { navQuestion: "La question", navArgument: "L’argument", navStudy: "L’étude", navInstruments: "Les instruments", navPrinciples: "Principes", navDemos: "Démonstrations",
    refreshWord: "Actualiser", refreshTip: "Actualiser la page si elle se fige ou s’affiche mal", langTip: "Choisir la langue", langHead: "Langue", theme: ["Nuit", "Jour"], themeTip: "Passer du jour à la nuit",
    back: "← The Offline Project", tour: "Lancer la visite guidée", alone: "Ouvrir seule ↗", computer: "Ordinateur", tablet: "Tablette", phone: "Téléphone",
    rights: "Tous droits réservés.", runs: "Sur vos appareils", tryH: "À essayer",
    opening: "Ouverture de {app}", sizeLine: "{mb} Mo, ouverte dans cette page. Rien n’est envoyé nulle part.", ready: "{app} est ouverte. Tout ce que vous faites reste dans ce navigateur.",
    tourGo: "La visite a commencé dans l’app.", tourWait: "L’app s’ouvre encore.", tourNone: "Cette app garde sa visite dans son propre menu.",
    failed: "Cette démonstration n’a pas pu s’ouvrir ici. Essayez « Ouvrir seule ».", parts: "Ouverture, {pct} %",
    door: "Ouvrir {app}", book: "Les instruments", thisDemo: "Présentée ici", sealGo: "{app} : ouvrir sa démonstration en direct", sealSee: "{app} : voir son instrument" }
};
/*@@LANG@@*/
/*@@APPS@@*/
/*@@APPS-WITHOUT@@*/
/*@@HELPERS@@*/
/* Clavis, the scholarly search engine, has a room of its own when the build carries its page (--clavis) */
(function () {
  var clv = { slug: "clavis", k: "clavis", name: { en: "Clavis", fr: "Clavis" }, date: "", tour: "",
    line: { en: "A private search engine for scholarship, with no AI in it.", fr: "Un moteur de recherche privé pour les travaux savants, sans IA." },
    about: { en: "Clavis searches scholarly sources for journal articles and scholarly books, with no AI anywhere in it. It asks OpenAlex, Crossref, Europe PMC, PubMed, DOAJ and Semantic Scholar together, keeps one record for each work, leaves retracted work out, and vets every result. It cites in eight styles and exports BibTeX, RIS and CSL-JSON. Its library keeps what a reader saves on the device and searches it with no connection. It speaks English, French and Haitian Creole.",
             fr: "Clavis cherche des articles de revues et des livres savants dans les sources scientifiques, sans aucune IA. Il interroge ensemble OpenAlex, Crossref, Europe PMC, PubMed, DOAJ et Semantic Scholar, garde une seule fiche par œuvre, écarte les travaux rétractés et vérifie chaque résultat. Il cite en huit styles et exporte en BibTeX, RIS et CSL-JSON. Sa bibliothèque garde sur l’appareil ce que le lecteur enregistre et y cherche sans connexion. Il parle anglais, français et créole haïtien." },
    tries: { en: ["Search for a topic and read the first ten results.", "Open a result and see how it was vetted.", "Cite a work in a style of your choice.", "Save a work to the library, then search the library."],
             fr: ["Cherchez un sujet et lisez les dix premiers résultats.", "Ouvrez un résultat et voyez comment il a été vérifié.", "Citez une œuvre dans le style de votre choix.", "Enregistrez une œuvre dans la bibliothèque, puis cherchez dans la bibliothèque."] },
    runs: { en: "Mac · Windows · iPhone and iPad · Fire tablet and Android · any browser", fr: "Mac · Windows · iPhone et iPad · tablette Fire et Android · tout navigateur" } };
  clv.variants = (BUILD.apps && BUILD.apps.clavis) || [];
  APPS.push(clv); BYSLUG.clavis = clv; BYK.clavis = clv;
})();
/* 9.19: the language the hall opens in: the one chosen here before, else this device's own (English (US) on an American device), else
   English (UK), the hall's own */
(function () { var saved = store.get("lang", ""); if (saved && LANG_ORDER.indexOf(saved) >= 0) { lang = saved; return; }
  var n = String(navigator.language || "").toLowerCase(), two = n.slice(0, 2); lang = n === "en-us" ? "en-US" : (two !== "en" && LANG_ORDER.indexOf(two) >= 0 ? two : "en"); })();
/* 9.19: each app's words in every language (APP_TR, lang/*.json); English (US) from English, and a name kept as it is */
(function () { var F = ["name", "line", "about", "tries", "runs"];
  APPS.forEach(function (a) { var T = APP_TR[a.k] || {};
    F.forEach(function (f) { var o = a[f]; if (!o || typeof o !== "object") return;
      LANG_ORDER.forEach(function (l) { if (o[l] !== undefined) return;
        if (T[f] && T[f][l] !== undefined) o[l] = T[f][l];
        else o[l] = l === "en-US" ? (Array.isArray(o.en) ? o.en.map(usSpell) : usSpell(o.en)) : o.en; }); });
    (a.variants || []).forEach(function (v) { if (!v || !v.label) return;
      LANG_ORDER.forEach(function (l) { if (v.label[l] === undefined) v.label[l] = (LABEL_TR[v.label.en] || {})[l] || (l === "en-US" ? usSpell(v.label.en) : v.label.en); }); }); }); })();
var NAMES = { cd: "Carpe Diem", forge: "The Forge", ingenium: "Ingenium", inkwell: "Inkwell", clavis: "Clavis", phaistos: "Phaistos" };
function appName(k) { var a = BYK[k]; return a ? a.name[lang] : (NAMES[k] || k); }
/* set by the author's steps for the version shown (LAYER.render): the apps it leaves out, the order of the seals around the crest,
   the edition each room opens on (and whether it shows that edition only), and the page's own words outside the page */
var HIDDEN_APPS = {}, SEAL_ORDER = null, EDITION_OF = {}, EDITION_ONLY = {}, META = {};
function hasRoom(k) { var a = BYK[k]; return !!(a && a.variants && a.variants.length) && !HIDDEN_APPS[k]; }

/*@@CREST@@*/

/* ============================== the seal keys ============================== */
/* A seal as its app presses it: it rises into place, sways so its depth shows, turns toward the pointer, lifts, sinks when
   pressed and knocks before it acts. A struck seal (Carpe Diem, The Forge, Ingenium, Inkwell) stands on a gilt edge of its own;
   Clavis's astrolabe and Phaistos's Phi are objects, and stand on their own shadow. No white plate behind any (the owner's
   words, 26 December 2026: "remove the white circle overlay that is on the apps' logos and restore their animated clickable
   and weighted 3D look"). */
var ROUND = { cd: 1, forge: 1, ingenium: 1, inkwell: 1 };
function objSrc(k, nt) { var S = (BUILD.img && BUILD.img.seals) || {}, key = k + (nt ? "N" : "");
  return S[key] || S[k] || ("assets/seals/" + (nt && k === "clavis" ? "clavisN" : k) + ".png"); }
function sealKey(k, nt, size, go) {
  var round = !!ROUND[k] && !!MEDK[k];
  var face = round ? lone(k, nt, 3) : '<img src="' + objSrc(k, nt) + '" alt="" draggable="false">';
  var edge = round ? '<i class="sb-edge z0"></i><i class="sb-edge z1"></i><i class="sb-edge z2"></i><i class="sb-edge z3"></i>' : "";
  var ei = round ? (300 / (2 * (MEDK[k].r + 3)) + .5).toFixed(2) + "%" : "0";
  var label = go ? fill(t(go.indexOf("room:") === 0 && hasRoom(go.slice(5)) ? "sealGo" : "sealSee"), { app: NAMES[k] || k }) : (NAMES[k] || k);
  return '<span class="sb rise ' + (round ? "round " : "obj ") + (nt ? "night" : "day") + '" style="--S:' + size + 'px;--ei:' + ei + '" data-k="' + k + '"' +
    (go ? ' role="button" tabindex="0" data-go="' + go + '" aria-label="' + label + '"' : ' role="img" aria-label="' + label + '"') + '>' +
    '<i class="sb-cast"></i><span class="sb-tilt"><span class="sb-knock"><span class="sb-idle">' + edge + '<span class="sb-face">' + face + "</span></span></span></span></span>";
}
function sealButton(k, nt, size) { return sealKey(k, nt, size, null); }
function medalArt(k, nt) { return ROUND[k] && MEDK[k] ? lone(k, nt) : '<img src="' + objSrc(k, nt) + '" alt="">'; }
function knock(sb) {
  if (!sb) return; var q = sb.querySelector(".q");
  sb.classList.remove("knock"); if (q) q.classList.remove("press"); void sb.offsetWidth; sb.classList.add("knock"); if (q) q.classList.add("press");
  setTimeout(function () { sb.classList.remove("knock"); if (q) q.classList.remove("press"); }, 650);
}
function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
function authoring() { return document.documentElement.classList.contains("op-authoring"); }

/* ============================== the hall ============================== */
var hall = $("hall");
var ORBIT = ["cd", "forge", "ingenium", "clavis", "inkwell"];
function paintMark() { var h = $("markSeal"); if (!h) return; h.innerHTML = ""; h.appendChild(master(night(), 30, { small: true })); }
function paintStage(rise) {
  var st = $("crestStage"), cr = $("crest"), ob = $("orbit"); if (!st || !cr || !ob) return;
  var w = st.clientWidth || 400, nt = night(), cw = Math.round(w * .38), s = Math.round(w * .165), R = w * .415;
  var base = (SEAL_ORDER || []).filter(function (k) { return ORBIT.indexOf(k) >= 0; }); ORBIT.forEach(function (k) { if (base.indexOf(k) < 0) base.push(k); });
  var ks = base.filter(function (k) { return !(TRIO && k === "inkwell") && !HIDDEN_APPS[k]; }), step = 360 / Math.max(1, ks.length);
  cr.innerHTML = ""; cr.appendChild(master(nt, cw, { doors: true, rise: !!rise && !reduced }));
  ob.innerHTML = ks.map(function (k, i) { var a = i * step;
    return '<span class="o" style="transform:rotate(' + a + 'deg) translateY(' + (-R).toFixed(1) + 'px) rotate(' + (-a) + 'deg)"><span class="o-up" style="left:' + (-s / 2) + "px;top:" + (-s / 2) + 'px">' +
      sealKey(k, nt, s, "room:" + k) + "</span></span>"; }).join("");
  [].forEach.call(cr.querySelectorAll(".ms-door[data-k]"), function (d) { d.setAttribute("aria-label", fill(t("door"), { app: appName(d.getAttribute("data-k")) })); });
}
function paintSeals() { var nt = night();
  [].forEach.call(hall.querySelectorAll(".sk"), function (h) { var k = h.getAttribute("data-k"); if ((TRIO && k === "inkwell") || HIDDEN_APPS[k]) { h.innerHTML = ""; return; }
    h.innerHTML = sealKey(k, nt, +h.getAttribute("data-size") || 72, h.getAttribute("data-go")); }); }
/* 9.19: a device's caption in the language of the page (only the Fire tablet's two ways of standing need words) */
function capOf(d) { return d[0] === "fire_hd10_upright" ? "Fire HD 10, " + t("fireUp") : d[0] === "fire_hd10_sideways" ? "Fire HD 10, " + t("fireSide") : d[1]; }
function paintShelf() {
  var s = $("shelf"), box = $("devices"); if (!s) return; s.innerHTML = "";
  var D = BUILD.img && BUILD.img.devices; if (box) box.hidden = !D || TRIO;
  if (!D || TRIO) return; var nt = night();
  DEVICES.forEach(function (d) { var dk = d[0] + "_" + (nt ? "night" : "day"); if (!D[dk]) return;
    var f = document.createElement("figure"); f.className = /iphone|ipad|fire/.test(d[0]) ? "hand" : "desk";
    var i = new Image(); i.loading = "lazy"; i.decoding = "async"; i.alt = capOf(d); i.src = D[dk]; f.appendChild(i);
    var c = document.createElement("figcaption"); c.textContent = capOf(d); f.appendChild(c); s.appendChild(f); });
}
/* a key that opens a room the build does not carry stays out of sight; a seal then goes to its instrument instead */
function paintDoors() {
  [].forEach.call(document.querySelectorAll("[data-room]"), function (a) { a.hidden = !hasRoom(a.getAttribute("data-room")); });
}
function paintHallArt(rise) { paintStage(rise); paintSeals(); paintShelf(); paintDoors(); }
function paintArt() { paintMark(); paintHallArt(false); if (cur) paintRoom(); }

/* the hall as built, kept so that the Author Studio can lay its changes over it again at any moment */
var SURF = { hall: hall, foot: $("foot"), nav: $("nav"), brand: document.querySelector(".brand b") };
var PAINTED = ".sk,#crest,#orbit,#shelf,#markSeal";
function surfaceWords() {
  document.querySelectorAll("[data-i18n]").forEach(function (e) { var v = t(e.getAttribute("data-i18n")); if (typeof v === "string") e.textContent = v; });
}
var HALL = window.__opHall = {
  surfaces: SURF, painted: PAINTED,
  /* called after the surfaces are put back as built and the changes laid over them */
  repaint: function () { paintWords(); paintHallArt(false); observeSections(); if (window.__opAfterRender) window.__opAfterRender(); },
  go: function (h) { go(h); }, night: night, lang: function () { return lang; },
  /* 9.19: every language of the hall, and each one's own name, for the Author Studio's choice of the language it writes in */
  langs: function () { return langs(); }, native: function (l) { return NATIVE[l] || l; },
  t: t, store: store, build: BUILD, knock: knock, toast: null
};

/* ---- the seals: still at rest; under the pointer they pop out, and they sink when pressed (her signature, 27 December 2026) ---- */
var hot = null;
function sbOf(e) { return e.target && e.target.closest ? e.target.closest(".sb") : null; }
function cool(sb) { if (!sb) return; sb.classList.remove("hover", "down"); sb.style.setProperty("--rx", "0deg"); sb.style.setProperty("--ry", "0deg"); }
document.addEventListener("pointerover", function (e) { var sb = sbOf(e); if (hot && hot !== sb) cool(hot); hot = sb; if (sb && e.pointerType !== "touch") sb.classList.add("hover"); }, { passive: true });
document.addEventListener("pointerdown", function (e) { var sb = sbOf(e); if (sb) sb.classList.add("down"); }, { passive: true });
function upAll() { [].forEach.call(document.querySelectorAll(".sb.down"), function (x) { x.classList.remove("down"); }); }
document.addEventListener("pointerup", upAll, { passive: true }); document.addEventListener("pointercancel", upAll, { passive: true });
document.addEventListener("animationend", function (e) { if (e.animationName === "sbRise" && e.target.classList) e.target.classList.remove("rise"); });
function act(goTo) {
  if (!goTo) return;
  if (goTo.indexOf("room:") === 0) { var k = goTo.slice(5);
    if (k === "phaistos") { scrollToId("inst-ingenium"); return; }
    if (hasRoom(k)) go(BYK[k].slug); else scrollToId("inst-" + k); return; }
  scrollToId(goTo.replace(/^#/, ""));
}
function scrollToId(id) { var el = $(id); if (el) el.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" }); }
document.addEventListener("click", function (e) {
  if (authoring()) return;
  var sb = e.target && e.target.closest ? e.target.closest(".sb[data-go]") : null; if (!sb) return;
  e.preventDefault(); act(sb.getAttribute("data-go"));
});
document.addEventListener("keydown", function (e) {
  if (authoring()) return;
  var sb = e.target && e.target.classList && e.target.classList.contains("sb") ? e.target : null; if (!sb || (e.key !== "Enter" && e.key !== " ")) return;
  e.preventDefault(); sb.click();
});

/* ---- the crest: still at rest; under the pointer it pops out, pressed it sinks, and a press on a quarter opens that app's room
   (the owner's words, 18 October 2026; still since 27 December 2026) ---- */
document.addEventListener("pointermove", function (e) {
  var ms = e.target && e.target.closest ? e.target.closest("#crest .ms") : null;
  [].forEach.call(document.querySelectorAll("#crest .ms.hov"), function (x) { if (x !== ms) { x.classList.remove("hov", "down"); x.style.removeProperty("--rx"); x.style.removeProperty("--ry"); } });
  if (!ms || e.pointerType === "touch" || reduced) return; var r = ms.getBoundingClientRect(), px = (e.clientX - r.left) / r.width - .5, py = (e.clientY - r.top) / r.height - .5;
  ms.classList.add("hov"); }, { passive: true });
document.addEventListener("pointerdown", function (e) { var ms = e.target && e.target.closest ? e.target.closest("#crest .ms") : null; if (ms) ms.classList.add("down"); }, { passive: true });
document.addEventListener("pointerup", function () { [].forEach.call(document.querySelectorAll("#crest .ms.down"), function (x) { x.classList.remove("down"); }); }, { passive: true });
document.addEventListener("click", function (e) {
  if (authoring()) return;
  var door = e.target && e.target.closest ? e.target.closest("#crest .ms-door[data-k]") : null; if (!door) return; e.preventDefault();
  var k = door.getAttribute("data-k"), m = MEDK[k], ms = $("crest").querySelector(".ms"), q = ms && ms.querySelector(".q-" + k);
  if (q) { q.classList.remove("press"); void q.getBoundingClientRect(); q.classList.add("press"); setTimeout(function () { q.classList.remove("press"); }, 650); }
  if (!hasRoom(k)) { scrollToId("inst-" + k); return; }
  go(BYK[k].slug);
});

/* ---- cards: flat at rest, popped out under the pointer (her signature; the styles alone do it, so nothing leans) ---- */

/* ---- the section in view is named in the bar ---- */
var io = null;
function observeSections() {
  if (!("IntersectionObserver" in window)) return; if (io) io.disconnect();
  var links = [].slice.call(document.querySelectorAll("#nav a"));
  io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { var id = e.target.id; links.forEach(function (a) { a.classList.toggle("on", a.getAttribute("href") === "#" + id); }); } }); }, { rootMargin: "-45% 0px -50% 0px" });
  [].forEach.call(hall.querySelectorAll("section[id]"), function (s) { io.observe(s); });
}

/* ============================== a room ============================== */
var cur = null, curVar = 0, loadedSrc = "", frameEl = $("demoFrame"), tourReady = false, readyTimer = 0;
/* the switch in the room: the apps by name, the one you are in marked */
function paintSwitch() { var s = $("switch"); s.innerHTML = "";
  APPS.forEach(function (a) { if (!hasRoom(a.k)) return; var l = document.createElement("a"); l.href = "#" + a.slug; if (cur && cur.slug === a.slug) l.setAttribute("aria-current", "page");
    l.innerHTML = '<i class="dot" aria-hidden="true"></i>'; l.appendChild(document.createTextNode(a.name[lang])); s.appendChild(l); }); }
function paintRoom() {
  if (!cur) return; var a = cur, nt = night();
  $("roomMedal").innerHTML = sealButton(a.k, nt, 60); $("roomLine").textContent = a.line[lang]; $("veilMedal").innerHTML = medalArt(a.k, nt);
  $("roomTitle").textContent = a.name[lang]; $("roomDate").textContent = a.date; $("roomAbout").textContent = a.about[lang];
  $("tryH").textContent = t("tryH"); $("roomTry").innerHTML = a.tries[lang].map(function (x) { return "<li>" + x + "</li>"; }).join("");
  $("roomRuns").textContent = t("runs") + colon() + a.runs[lang];
  var V = BUILD.versions || {}, ed = BUILD.cdEdition === "Committee demo", B = { cd: "Carpe Diem " + V.cd + ", " + t(ed ? "bCdCommittee" : "bCdSample"),
    forge: "The Forge " + V.forge + ", " + t("bForge"), ingenium: "Ingenium " + V.ingenium + ", " + t("bIngenium"),
    inkwell: "Inkwell " + V.inkwell, clavis: "Clavis " + V.clavis }[a.k];
  var v = a.variants[curVar] || {};
  if (a.k === "cd" && v.label) B = "Carpe Diem " + V.cd + ", " + v.label[lang];
  $("roomBuild").textContent = V[a.k] && B ? t("thisDemo") + colon() + B : "";
  var vb = $("variantBox"), vs = $("variants"); vs.innerHTML = "";
  if (a.variants.length > 1 && !EDITION_ONLY[a.k]) { vb.hidden = false; a.variants.forEach(function (x, i) { var b = document.createElement("button"); b.type = "button"; b.textContent = x.label[lang]; b.setAttribute("aria-pressed", i === curVar ? "true" : "false");
      b.addEventListener("click", function () { if (curVar === i) return; curVar = i; paintRoom(); loadDemo(); }); vs.appendChild(b); }); } else vb.hidden = true;
  $("aloneKey").href = BUILD.app ? "#" + a.slug : (v.file || "#");
  $("veilTitle").textContent = fill(t("opening"), { app: a.name[lang] }); $("veilLine").textContent = v.mb ? fill(t("sizeLine"), { mb: v.mb }) : "";
  paintSwitch(); document.title = a.name[lang] + " · " + (META.title || "The Offline Project");
}
/* the screen an app opens at in its room: a computer, a tablet or a phone, as the author chose for it */
function setScreen(w) { w = /^(computer|tablet|phone)$/.test(w || "") ? w : "computer"; var st = $("stage"); if (st) st.setAttribute("data-w", w);
  [].forEach.call(document.querySelectorAll(".seg.widths button"), function (x) { x.setAttribute("aria-pressed", x.getAttribute("data-w") === w ? "true" : "false"); }); }
/*@@ROOM-LOADING@@*/

/* ============================== the way between ============================== */
function route() {
  var h = (location.hash || "").replace(/^#/, ""), a = BYSLUG[h];
  if (h === "author") { if (window.__opAuthorOpen) window.__opAuthorOpen(); h = ""; a = null; }
  if (a && hasRoom(a.k)) {
    var changed = !cur || cur.slug !== a.slug; if (changed) { var ev = EDITION_OF[a.k]; curVar = ev != null && a.variants[ev] ? ev : 0; } cur = a; if (changed) setScreen(a.screen);
    hall.hidden = true; $("room").hidden = false; document.documentElement.classList.add("in-room"); paintRoom();
    var r = $("room"); r.classList.remove("room-in"); void r.offsetWidth; if (!reduced) r.classList.add("room-in");
    window.scrollTo(0, 0); fitStage(); setTimeout(fitStage, 400); loadDemo();
  } else {
    var wasRoom = !$("room").hidden; cur = null;
    $("room").hidden = true; hall.hidden = false; document.documentElement.classList.remove("in-room"); document.title = META.title || "The Offline Project";
    if (wasRoom) { paintStage(true); window.scrollTo(0, 0); }
    var t0 = h && $(h); if (t0 && hall.contains(t0)) setTimeout(function () { t0.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" }); }, 30);
    paintSwitch();
  }
}
window.addEventListener("hashchange", route);
window.addEventListener("popstate", route);
function go(h) {
  h = String(h || "").replace(/^#/, "");
  var want = h ? "#" + h : location.pathname + location.search;
  try { if ((location.hash || "") !== (h ? "#" + h : "")) history.pushState(null, "", want); } catch (e) { try { location.hash = h; return; } catch (e2) {} }
  route();
}
window.__opGo = go;
/* an app opened on its own from the one-file app asks for the hall by a message (its window has an address of its own) */
window.addEventListener("message", function (e) { if (e && e.data && e.data.opHome === 1) go(""); });
document.addEventListener("click", function (e) {
  if (authoring()) return;
  if (e.defaultPrevented || e.button > 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null; if (!a) return;
  var h = a.getAttribute("href").replace(/^#/, ""); e.preventDefault();
  if (a.id === "markLink" && !h && $("room").hidden) { window.scrollTo({ top: 0, behavior: reduced ? "auto" : "smooth" }); return; }
  go(h);
});

/* ============================== words, day and night ============================== */
function paintWords() {
  document.documentElement.lang = LANG_TAG[lang] || "en-GB";
  surfaceWords();
  $("refreshKey").title = t("refreshTip"); $("refreshKey").setAttribute("aria-label", t("refreshTip"));
  paintLangKey();
  var nt = night(); $("themeWord").textContent = t("theme")[nt ? 1 : 0]; $("themeKey").setAttribute("aria-pressed", nt ? "true" : "false"); $("themeKey").setAttribute("aria-label", t("themeTip"));
  $("themeIcon").innerHTML = nt ? '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/>' : '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>';
  $("builds").textContent = BUILD.line || "";
  paintSwitch(); if (cur) paintRoom();
}
function setLang(l) { lang = langOk(l); store.set("lang", lang); LAYER.render(); if (window.__opAfterWords) window.__opAfterWords(); }  /* 9.19: the blocks too */
/* the language key and its own list (the owner's words, 27 December 2026: "The language button needs its own drop down list panel
   because it will grow and right now its a little confusing how it works with the whole top bar"): the key names the language the
   page is in, with a small arrow; pressed, it opens its own list beneath it, one line for each language the page has words in (so
   the list grows as languages are added), each in its own name, the one in use ticked. Every line lifts under the pointer. */
var NATIVE = LANG_NATIVE;  /* 9.19: English (UK) and English (US), then the languages of her apps, each in its own words */
var GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.6 2.7 3.9 5.7 3.9 9s-1.3 6.3-3.9 9c-2.6-2.7-3.9-5.7-3.9-9s1.3-6.3 3.9-9z"/></svg>';
var CHEV = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
var TICK = '<svg class="tick" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
function langs() { return LANG_ORDER.filter(function (k) { return W[k] && NATIVE[k]; }); }
function paintLangKey() {
  var k = $("langKey"), m = $("langMenu");
  k.innerHTML = GLOBE + '<span class="lw">' + (NATIVE[lang] || lang) + "</span>" + CHEV;
  k.title = t("langTip"); k.setAttribute("aria-label", t("langTip") + ": " + (NATIVE[lang] || lang)); k.setAttribute("aria-haspopup", "listbox");
  k.setAttribute("aria-expanded", m && !m.hidden ? "true" : "false"); k.removeAttribute("lang");
  if (!m) return;
  m.setAttribute("aria-label", t("langTip"));
  m.innerHTML = '<p class="lm-h">' + t("langHead") + "</p>" + langs().map(function (l) { var on = l === lang;
    return '<button type="button" role="option" class="lm-o" data-lang="' + l + '" lang="' + l + '" aria-selected="' + on + '"><span class="lm-n">' + NATIVE[l] + "</span>" + (on ? TICK : "") + "</button>"; }).join("");
}
function placeLang() { var m = $("langMenu"), k = $("langKey"); if (!m || m.hidden) return; var r = k.getBoundingClientRect(), w = m.offsetWidth, vw = document.documentElement.clientWidth;
  m.style.left = Math.max(8, Math.min(r.right - w, vw - w - 8)) + "px"; m.style.top = Math.round(r.bottom + 10) + "px"; }
function langOpen(on) { var m = $("langMenu"), k = $("langKey"); if (!m) return; if (on === undefined) on = m.hidden; m.hidden = !on; k.setAttribute("aria-expanded", on ? "true" : "false");
  if (on) { placeLang(); var sel = m.querySelector('[aria-selected="true"]') || m.querySelector(".lm-o"); if (sel) try { sel.focus({ preventScroll: true }); } catch (e) { sel.focus(); } } }
$("langKey").addEventListener("click", function (e) { e.stopPropagation(); langOpen(); });
$("langMenu").addEventListener("click", function (e) { var b = e.target.closest ? e.target.closest(".lm-o") : null; if (!b) return; var l = b.getAttribute("data-lang");
  langOpen(false); try { $("langKey").focus({ preventScroll: true }); } catch (x) {} if (l && l !== lang) setLang(l); });
/* a press anywhere else closes the list (heard as the press begins, before the Author Studio takes a press on the page for itself) */
document.addEventListener("pointerdown", function (e) { var m = $("langMenu"); if (m && !m.hidden && !m.contains(e.target) && !$("langKey").contains(e.target)) langOpen(false); }, true);
document.addEventListener("keydown", function (e) { var m = $("langMenu"); if (!m || m.hidden) return; var os = [].slice.call(m.querySelectorAll(".lm-o")), i = os.indexOf(document.activeElement), n = os.length;
  if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); langOpen(false); $("langKey").focus(); }
  else if ((e.key === "ArrowDown" || e.key === "ArrowUp") && n) { e.preventDefault(); os[(i + (e.key === "ArrowDown" ? 1 : n - 1) + n) % n].focus(); }
  else if (e.key === "Home" && n) { e.preventDefault(); os[0].focus(); } else if (e.key === "End" && n) { e.preventDefault(); os[n - 1].focus(); }
  else if (e.key === "Tab") langOpen(false); }, true);
window.addEventListener("resize", placeLang); window.addEventListener("scroll", placeLang, { passive: true });
/* the tab's icon (the owner's words, 1 November 2026): the shield, in its night dressing when the page is dark */
function paintIcon() { var I = BUILD.icons; if (!I) return; var set = night() ? I.night : I.day;
  document.querySelectorAll("link[data-op-icon]").forEach(function (l) { var h = set[l.getAttribute("data-op-icon")]; if (!h || l.getAttribute("href") === h) return;
    var n2 = l.cloneNode(false); n2.setAttribute("href", h); l.parentNode.replaceChild(n2, l); }); }
var paintedNight = null;
function repaintTheme() { var nt = night(); if (paintedNight === nt) { paintWords(); return; } paintedNight = nt; paintArt(); paintWords(); paintIcon(); }
$("themeKey").addEventListener("click", function () { var nt = !night(); document.documentElement.setAttribute("data-theme", nt ? "dark" : "light"); document.documentElement.setAttribute("data-choice", nt ? "dark" : "light"); store.set("theme", nt ? "dark" : "light"); repaintTheme(); });
/* Auto: with no choice kept, the page follows the device, at once, whether or not anyone is touching it */
try { var mq = matchMedia("(prefers-color-scheme: dark)"), onMq = function () { if (store.get("theme", "")) return; document.documentElement.setAttribute("data-theme", mq.matches ? "dark" : "light"); repaintTheme(); };
  if (mq.addEventListener) mq.addEventListener("change", onMq); else if (mq.addListener) mq.addListener(onMq); } catch (e) {}
/* a host that sets the page's light itself (data-theme) is followed at once too */
if (window.MutationObserver) new MutationObserver(function () { if (night() !== paintedNight) repaintTheme(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
var rt = 0, lastStageW = 0; window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { var st = $("crestStage"); if (st && Math.abs(st.clientWidth - lastStageW) > 4 && !hall.hidden) { lastStageW = st.clientWidth; paintStage(false); } }, 160); });
if (TRIO) document.documentElement.classList.add("trio");

/* ============================== the layer: the author's changes, laid over the page as built ============================== */
/* Her words (26 December 2026): "I want the entire surface and display of the Offline Project to be editable in the same way
   that my apps are." As in Ingenium's Author Studio (modules/r236.js), a change never rewrites the built page: it is kept as a
   step (rewrite these words, delete this part, put this part there, add this), and the steps are laid over the page as built
   whenever it is drawn. Each part of the page has a name made from what it is and says as built, so a later build that leaves
   a part unchanged keeps its name, and a step whose part is gone is shown as not found rather than put somewhere else.
   The steps come from two places: those saved into this very page (the block op-layer, written by the studio's Save a copy
   or by the build from her exported file), which every visitor sees; and those kept in this browser by the studio, which only
   the person who made them sees until a copy with them is published. */
var LAYER = window.__opLayer = (function () {
  var PRISTINE = {}, baked = [], local = [], LOOK = {}, found = {}, APPS0 = null, W0 = null, curV = "";
  function copy(o) { return JSON.parse(JSON.stringify(o)); }
  var FIELDS = ["name", "line", "about", "tries", "runs", "date"];
  function $$(sel, el) { return [].slice.call((el || document).querySelectorAll(sel)); }
  function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); }
  function insidePainted(el, top) { for (var p = el.parentElement; p && p !== top; p = p.parentElement) if (p.matches && p.matches(PAINTED)) return true; return false; }
  function nameAll(top, sname) {
    var seen = {};
    $$("*", top).forEach(function (el) {
      if (el.hasAttribute("data-op") || insidePainted(el, top)) return;
      var sig = sname + "|" + el.tagName + "|" + (el.id || "") + "|" + (el.getAttribute("class") || "") + "|" + (el.getAttribute("href") || "") + "|" + (el.getAttribute("data-k") || "") + "|" + (el.textContent || "").replace(/\s+/g, " ").trim().slice(0, 160);
      var id = "o" + hash(sig); if (seen[id]) { seen[id]++; id += "-" + seen[id]; } else seen[id] = 1;
      el.setAttribute("data-op", id);
    });
  }
  function clean(html) {
    var tp = document.createElement("template"); tp.innerHTML = String(html == null ? "" : html);
    $$("script,iframe,object,embed,style,link,meta,base,frame,frameset", tp.content).forEach(function (x) { x.parentNode.removeChild(x); });
    $$("*", tp.content).forEach(function (x) { [].slice.call(x.attributes).forEach(function (a) { var n = a.name.toLowerCase();
      if (n.indexOf("on") === 0 || n === "contenteditable" || n === "spellcheck" || n === "srcdoc" || (/^(href|src|xlink:href|action|formaction|poster)$/.test(n) && /^\s*(javascript|vbscript):/i.test(a.value))) x.removeAttribute(a.name); }); });
    return tp.innerHTML;
  }
  function find(id) { return id ? document.querySelector('[data-op="' + String(id).replace(/["\\]/g, "") + '"]') : null; }
  function place(node, ref, pos) { if (pos === "before") ref.parentNode.insertBefore(node, ref); else if (pos === "after") ref.parentNode.insertBefore(node, ref.nextSibling); else if (pos === "start") ref.insertBefore(node, ref.firstChild); else ref.appendChild(node); }
  function applyOne(op) {
    var el, ref, tp;
    try {
      switch (op.t) {
        case "html": el = find(op.el); if (!el) return false; if (!ownLang(op)) return true; el.innerHTML = clean(op.html); return true;
        case "attr": el = find(op.el); if (!el || !/^[a-z][a-z0-9:_-]*$/i.test(op.name || "") || /^on/i.test(op.name)) return false;
          if (op.value == null) el.removeAttribute(op.name); else el.setAttribute(op.name, (/^(href|src)$/i.test(op.name) && /^\s*(javascript|vbscript):/i.test(op.value)) ? "#" : op.value); return true;
        case "del": el = find(op.el); if (!el || !el.parentNode) return false; el.parentNode.removeChild(el); return true;
        case "ins": ref = find(op.ref); if (!ref || ((op.pos === "before" || op.pos === "after") && !ref.parentNode)) return false; tp = document.createElement("template"); tp.innerHTML = clean(op.html); place(tp.content, ref, op.pos); return true;
        case "move": el = find(op.el); ref = find(op.ref); if (!el || !ref || el === ref || el.contains(ref)) return false; place(el, ref, op.pos); return true;
        case "look": if (op.key === "*") LOOK = {}; else if (op.key === "set") { if (!op.value || typeof op.value !== "object") return false; Object.keys(op.value).forEach(function (k) { LOOK[k] = op.value[k]; }); } else LOOK[op.key] = op.value; return true;
        case "app": { var a = BYK[op.k]; if (!a || FIELDS.indexOf(op.field) < 0 && op.field !== "label" && op.field !== "screen") return false;
          if (op.field === "screen") { a.screen = String(op.value); return true; }
          if (op.field === "label") { var v = a.variants[op.i | 0]; if (!v || !v.label) return false; var LL = langOk(op.lang); v.label[LL] = String(op.value); if (LL === "en") v.label["en-US"] = usSpell(String(op.value)); return true; }
          if (op.field === "date") { a.date = String(op.value); return true; }
          var L = langOk(op.lang); if (!a[op.field]) return false;
          a[op.field][L] = op.field === "tries" ? (Array.isArray(op.value) ? op.value.map(String) : String(op.value).split(/\n+/).filter(Boolean)) : String(op.value);
          if (L === "en") a[op.field]["en-US"] = Array.isArray(a[op.field].en) ? a[op.field].en.map(usSpell) : usSpell(a[op.field].en); return true; }
        case "word": { var L2 = langOk(op.lang); if (!W[L2] || !(op.key in W.en)) return false; W[L2][op.key] = op.value;
          if (L2 === "en" && W["en-US"]) W["en-US"][op.key] = Array.isArray(op.value) ? op.value.map(usSpell) : usSpell(op.value); return true; }
        /* a part this version leaves out: hidden from readers, shown faded while the author edits */
        case "hide": el = find(op.el); if (!el) return false; if (op.on === false) el.classList.remove("op-hid"); else el.classList.add("op-hid"); return true;
        case "seals": if (Array.isArray(op.order)) SEAL_ORDER = op.order.map(String);
          if (Array.isArray(op.hide)) { HIDDEN_APPS = {}; op.hide.forEach(function (k) { HIDDEN_APPS[String(k)] = 1; }); } return true;
        case "edition": if (!BYK[op.k]) return false; EDITION_OF[op.k] = op.i | 0; if (op.only != null) EDITION_ONLY[op.k] = !!op.only; return true;
        case "meta": if (!/^(title|description|loading)$/.test(op.key || "")) return false; META[op.key] = String(op.value == null ? "" : op.value); return true;
      }
    } catch (e) {}
    return false;
  }
  /* the steps that count: the saved ones, then this browser's, and after a Reset all only those that follow it */
  function steps() { var all = curV ? local : baked.concat(local), r = -1; for (var i = 0; i < all.length; i++) if (all[i].t === "reset") r = i; return all.slice(r + 1); }
  function lookCss() {
    var L = LOOK, d = [], n = [], css = "";
    function pair(v) { return v && typeof v === "object" ? v : { day: v, night: v }; }
    function ok(c) { return typeof c === "string" && /^#[0-9a-f]{3,8}$/i.test(c); }
    if (L.accent) { var a = pair(L.accent); if (ok(a.day)) d.push("--accent:" + a.day, "--accent-deep:" + a.day, "--dot:" + a.day); if (ok(a.night)) n.push("--accent:" + a.night, "--accent-deep:" + a.night, "--dot:" + a.night); }
    if (L.keys) { var k = pair(L.keys); if (ok(k.day)) d.push("--pri-face:linear-gradient(180deg," + k.day + "," + k.day + ")"); if (ok(k.night)) n.push("--pri-face:linear-gradient(180deg," + k.night + "," + k.night + ")"); }
    if (L.gold) { var g = pair(L.gold); if (ok(g.day)) d.push("--gold:" + g.day); if (ok(g.night)) n.push("--gold:" + g.night); }
    if (L.paper) { var p = pair(L.paper); if (ok(p.day)) d.push("--paper:" + p.day); if (ok(p.night)) n.push("--paper:" + p.night); }
    var FONTS = { Cormorant: '"Cormorant"', Cinzel: '"Cinzel"', Gelasio: '"Gelasio"', Georgia: "Georgia", Palatino: '"Palatino Linotype",Palatino', Baskerville: "Baskerville,\"Libre Baskerville\"", Plain: "-apple-system,\"Segoe UI\",Roboto,Arial" };
    if (FONTS[L.headFont]) d.push("--fd:" + FONTS[L.headFont]);
    if (FONTS[L.textFont]) d.push("--ft:" + FONTS[L.textFont]);
    if (FONTS[L.capsFont]) d.push("--fc:" + FONTS[L.capsFont]);
    if (L.depth === "quiet") { d.push("--drop:0 2px 5px rgba(60,34,110,.06)", "--drop-hi:0 5px 10px rgba(60,34,110,.1)", "--key-drop:0 2px 5px -3px rgba(28,22,10,.14)", "--key-drop-hi:0 3px 8px -4px rgba(28,22,10,.2)");
      n.push("--drop:0 2px 5px rgba(0,0,0,.25)", "--drop-hi:0 5px 10px rgba(0,0,0,.32)", "--key-drop:0 2px 5px -3px rgba(0,0,0,.45)", "--key-drop-hi:0 3px 8px -4px rgba(0,0,0,.55)"); }
    if (L.depth === "deep") { d.push("--drop:0 9px 18px rgba(60,34,110,.15)", "--drop-hi:0 18px 30px rgba(60,34,110,.22)", "--key-drop:0 5px 12px -3px rgba(28,22,10,.28)", "--key-drop-hi:0 9px 20px -4px rgba(28,22,10,.36)");
      n.push("--drop:0 9px 18px rgba(0,0,0,.48)", "--drop-hi:0 18px 30px rgba(0,0,0,.58)", "--key-drop:0 5px 12px -3px rgba(0,0,0,.7)", "--key-drop-hi:0 9px 20px -4px rgba(0,0,0,.8)"); }
    if (d.length) css += ":root{" + d.join(";") + "}";
    if (n.length) css += ':root[data-theme="night"],:root[data-theme="dark"]{' + n.join(";") + "}";
    var z = +L.size; if (z && z !== 1 && z >= .8 && z <= 1.4) css += "#main,#foot{zoom:" + z + "}";
    if (L.space === "compact") css += ".band{padding:54px 0}@media (max-width:760px){.band{padding:40px 0}}";
    if (L.space === "airy") css += ".band{padding:110px 0}@media (max-width:760px){.band{padding:78px 0}}";
    if (L.round === "sharper") css += ".card,.companion,.op-table,.op-timeline li,.op-fig img,.op-welcome{border-radius:6px}";
    if (L.round === "rounder") css += ".card,.companion,.op-table,.op-timeline li,.op-fig img{border-radius:26px}";
    return css;
  }
  function paintLook() { var st = document.getElementById("op-look"); if (!st) { st = document.createElement("style"); st.id = "op-look"; document.head.appendChild(st); } st.textContent = lookCss(); }
  /* 9.19: the blocks of the page in its language (TR, lang/*.json), laid over the page as built, before the author's changes; English (US)
     is the English with American spelling, its references and names kept */
  function laySpeech() { var T = TR[lang], us = lang === "en-US"; if (!T && !us) return;
    Object.keys(SURF).forEach(function (k) { var top = SURF[k]; if (!top) return;
      $$("[data-t]", top).forEach(function (el) { var key = el.getAttribute("data-t");
        if (us) { if (!KEEP_T[key]) { var h = el.innerHTML, u = usSpell(h); if (u !== h) el.innerHTML = u; } return; }
        var v = T[key]; if (typeof v === "string") el.innerHTML = v; }); }); }
  /* an edit of a block's words belongs to the language it was made in (an edit from before 9.19 is English); English (UK) and (US) share theirs;
     an English edit still shows in another language where that language has no words of its own for the block */
  function ownLang(op) { var L0 = langFam(op.lang || "en"), L1 = langFam(lang); if (L0 === L1) return true; if (L0 !== "en") return false;
    var el = find(op.el), key = el && el.getAttribute("data-t"); return !(key && TR[lang] && TR[lang][key] !== undefined); }
  function render(fresh) {
    Object.keys(SURF).forEach(function (k) { if (SURF[k] && PRISTINE[k] != null) SURF[k].innerHTML = PRISTINE[k]; });
    laySpeech();
    if (APPS0) APPS.forEach(function (a) { var o = APPS0[a.slug]; if (!o) return; FIELDS.forEach(function (f) { if (o[f] !== undefined) a[f] = copy(o[f]); });
      (o.labels || []).forEach(function (lb, i) { if (a.variants[i] && lb) a.variants[i].label = copy(lb); }); });
    if (W0) Object.keys(W0).forEach(function (l) { W[l] = copy(W0[l]); });
    LOOK = {}; found = {}; HIDDEN_APPS = {}; SEAL_ORDER = null; EDITION_OF = {}; EDITION_ONLY = {}; META = {}; APPS.forEach(function (a) { delete a.screen; });
    steps().forEach(function (op) { found[op.id] = applyOne(op); });
    markApps(); paintMeta(); paintNotes();
    surfaceWords(); paintLook();
    if (!fresh) HALL.repaint();
  }
  /* the cards of an app the version leaves out go with its seal */
  function markApps() { Object.keys(HIDDEN_APPS).forEach(function (k) { $$("#inst-" + k).forEach(function (x) { x.classList.add("op-hid-app"); });
    $$(".card.demo").forEach(function (c) { if (c.querySelector('.sk[data-k="' + k + '"]')) c.classList.add("op-hid-app"); }); }); }
  function paintMeta() {
    var T = META.title || "The Offline Project"; document.title = cur ? cur.name[lang] + " · " + T : T;
    var md = document.querySelector('meta[name="description"]');
    if (md) { if (!md.hasAttribute("data-op0")) md.setAttribute("data-op0", md.getAttribute("content") || ""); md.setAttribute("content", META.description || md.getAttribute("data-op0")); }
    var ll = document.getElementById("oplLine"); if (ll) { if (!ll.hasAttribute("data-op0")) ll.setAttribute("data-op0", ll.textContent); ll.textContent = META.loading || ll.getAttribute("data-op0"); }
  }
  /* footnotes: each mark keeps its note; the notes are numbered and listed at the foot of their section whenever the page is drawn */
  function paintNotes() { $$("section", hall).forEach(function (sec) { var fns = $$(".op-fn", sec); if (!fns.length) return;
    var ol = document.createElement("ol"); ol.className = "op-notes";
    fns.forEach(function (f, i) { f.setAttribute("data-n", String(i + 1)); var li = document.createElement("li"); li.textContent = f.getAttribute("data-note") || ""; ol.appendChild(li); });
    (sec.querySelector(".wrap") || sec).appendChild(ol); }); }
  var full = false;
  /* each version keeps its own steps: the main version under op:author:ops, every other under op:author:v:<its id> */
  function lsKey(v) { return v ? "op:author:v:" + v : "op:author:ops"; }
  function readList(v) { var l = []; try { l = JSON.parse(localStorage.getItem(lsKey(v)) || "[]"); if (!Array.isArray(l)) l = []; } catch (e) { l = []; }
    if (!v) { var mine = {}; baked.forEach(function (o) { if (o && o.id) mine[o.id] = 1; }); l = l.filter(function (o) { return o && !mine[o.id]; }); } return l.filter(function (o) { return o && typeof o.t === "string"; }); }
  function saveLocal() { try { if (local.length) localStorage.setItem(lsKey(curV), JSON.stringify(local)); else localStorage.removeItem(lsKey(curV)); full = false; } catch (e) { full = true; } }
  return {
    capture: function () {
      APPS0 = {}; APPS.forEach(function (a) { var o = {}; FIELDS.forEach(function (f) { if (a[f] !== undefined) o[f] = copy(a[f]); });
        o.labels = a.variants.map(function (v) { return v && v.label ? copy(v.label) : null; }); APPS0[a.slug] = o; });
      W0 = {}; Object.keys(W).forEach(function (l) { W0[l] = copy(W[l]); });
      Object.keys(SURF).forEach(function (k) { if (SURF[k]) { nameAll(SURF[k], k); PRISTINE[k] = SURF[k].innerHTML; } });
      try { var b = document.getElementById("op-layer"); baked = b ? JSON.parse(b.textContent || "[]") : []; if (!Array.isArray(baked)) baked = []; } catch (e) { baked = []; }
      /* only the author's own copy lays her unpublished steps over the page; the public site shows what was published */
      curV = ""; local = [];
      if (BUILD.author) { try { var cv = localStorage.getItem("op:author:current") || "", vl = JSON.parse(localStorage.getItem("op:author:versions") || "[]");
          if (cv && Array.isArray(vl) && vl.some(function (x) { return x && x.id === cv; })) curV = cv; } catch (e) {}
        local = readList(curV); }
    },
    render: render, clean: clean, find: find, nameAll: nameAll,
    baked: function () { return baked; }, local: function () { return local; }, steps: steps, found: function (id) { return found[id]; },
    push: function (op) { op.id = op.id || ("s" + Date.now().toString(36) + Math.random().toString(36).slice(2, 7)); op.when = op.when || new Date().toISOString(); local.push(op); saveLocal(); render(); return op; },
    pop: function () { var op = local.pop(); saveLocal(); render(); return op; },
    remove: function (id) { local = local.filter(function (o) { return o.id !== id; }); saveLocal(); render(); },
    replaceLocal: function (ops) { var mine = {}; if (!curV) baked.forEach(function (o) { if (o && o.id) mine[o.id] = 1; }); local = (ops || []).filter(function (o) { return o && o.t && !mine[o.id]; }); saveLocal(); render(); },
    version: function () { return curV; },
    use: function (v) { saveLocal(); curV = v || ""; try { localStorage.setItem("op:author:current", curV); } catch (e) {} local = readList(curV); render(); },
    stepsOf: function (v) { v = v || ""; return v === curV ? (curV ? local.slice() : baked.concat(local)) : (v ? readList(v) : baked.concat(readList(""))); },
    setList: function (v, ops) { v = v || ""; ops = (ops || []).filter(function (o) { return o && typeof o.t === "string"; });
      if (v === curV) { local = ops; saveLocal(); render(); return !full; }
      try { if (ops.length) localStorage.setItem(lsKey(v), JSON.stringify(ops)); else localStorage.removeItem(lsKey(v)); return true; } catch (e) { return false; } },
    dropList: function (v) { if (v) { try { localStorage.removeItem(lsKey(v)); } catch (e) {} } },
    pristine: function (k) { return PRISTINE[k]; }, look: function () { return LOOK; }, full: function () { return full; }
  };
})();

/* ============================== the start ============================== */
/* a version kept for a time (her answer B9): after its last day the page closes itself and says so; the next publish takes it away */
if (BUILD.expires && /^\d{4}-\d{2}-\d{2}$/.test(String(BUILD.expires))) { var td0 = new Date(), ts0 = td0.getFullYear() + "-" + ("0" + (td0.getMonth() + 1)).slice(-2) + "-" + ("0" + td0.getDate()).slice(-2);
  if (ts0 > BUILD.expires) { $("app").hidden = true; var gone = document.createElement("div"); gone.id = "opGone"; gone.setAttribute("role", "status");
    gone.innerHTML = '<div class="card"><h2>This page has closed</h2><p>It was kept for its readers for a time, and that time has passed.</p></div>'; document.body.appendChild(gone); } }
LAYER.capture(); LAYER.render(true);
paintedNight = night(); paintWords(); paintMark(); paintHallArt(true); observeSections(); paintIcon();
lastStageW = ($("crestStage") || {}).clientWidth || 0;
/*@@AUTHOR-JS@@*/
route();
/* the refresh key (the owner's words, 25 October 2026: "a refresh button that refreshes the app if it glitches or freezes"):
   the whole page again, in the room it was in */
$("refreshKey").addEventListener("click", function () { try { location.reload(); } catch (e) {} });
/* the loading page goes once the whole page has arrived (in the one-file app, every app inside it too), and the hall is painted */
function arrived() { var L = $("opLoading"); if (!L || L.getAttribute("data-gone")) return;
  requestAnimationFrame(function () { requestAnimationFrame(function () { L.setAttribute("data-gone", "1"); setTimeout(function () { L.hidden = true; }, 450); }); }); }
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", arrived); else arrived();
if (BUILD.site && BUILD.sw !== false && "serviceWorker" in navigator && /^https?:$/.test(location.protocol)) { try { navigator.serviceWorker.register("sw.js").catch(function () {}); } catch (e) {} }
})();
