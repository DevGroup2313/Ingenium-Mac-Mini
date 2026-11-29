/* ============ PHAISTOS: its own name, pages, logo, Guide and courtyard, over the page it is made from (28 November 2026) ============
   Phaistos is made from Ingenium's Gift edition (nothing of the owner's in it) for her parents: "Phastos is the baby of Ingenium. It is a
   lighter and much more simplified and user-friendly version"; "I don't want any mention of Ingenium, this is an entirely new app with its
   own look and identity"; its pages: Chat and Code, Mentes and Concordia, the Guide and Settings. Every part here is kept in place as the
   page draws and redraws itself (a watcher on the page, never a timer that stops). */
(function (W) {
  "use strict";
  var D = W.document;
  var LOGO = /*PHX_LOGO*/null, WORD = /*PHX_WORD*/"", LEDE = /*PHX_LEDE*/"", EMB = /*PHX_EMB*/null, GOLD = /*PHX_GOLD*/null;
  var KEEP = { home: 1, chat: 1, code: 1, models: 1, blend: 1, guide: 1, settings: 1 };
  /* Home's four doors, each with its own gold emblem (emblems.py) */
  var TILES = [["chat", "Chat", "Talk with a mind on this device, in your own words.", "Start a conversation"],
    ["code", "Code", "Make and change small apps, with a mind beside you.", "Open Code"],
    ["models", "Mentes", "Choose the minds that answer, and keep them on this device.", "Choose a mind"],
    ["blend", "Concordia", "Ask several minds at once, and see where they agree.", "Start a blend"]];
  var ROMAN = { "I": "1", "II": "2", "III": "3", "IV": "4" };
  var HIDE_CH = { "Home": 1, "Vesta": 1, "Your devices": 1, "Making things": 1, "Ingenia": 1, "Scholarship": 1, "The side buttons": 1 };
  /* its own words where the page it is made from speaks of a desk, an orb or the name it came with */
  var SAY = [[/\bPress your orb to enter\./g, "Choose your name to come in."], [/\bPress your orb\./g, "Choose your name."],
    [/\bopens your desk again\b/g, "opens Phaistos again"], [/\bopens your desk\b/g, "opens Phaistos"],
    [/Everything is sealed until its profile signs in again\./g, "Everything stays locked until its person signs in again."],
    [/Each profile opens as its owner chose\./g, "Each person's space opens as its owner chose."],
    [/\bstep I\b/g, "step 1"], [/\bstep II\b/g, "step 2"], [/\bstep III\b/g, "step 3"], [/\bstep IV\b/g, "step 4"],
    [/\bIngenium\b/g, "Phaistos"], [/\bINGENIUM\b/g, "PHAISTOS"],
    [/[\u{1F331}\u{1F33F}\u{1F332}\u{1F333}\u{1F340}\u{1F343}\u{1F49A}\u{1F7E2}\u{1F96C}]/gu, "\u2726"], [/\u2705/g, "\u2713"]];   /* no green, even in a small picture */
  function say(v) { for (var i = 0; i < SAY.length; i++) v = v.replace(SAY[i][0], SAY[i][1]); return v; }
  var TEST = /Ingenium|INGENIUM|Press your orb|your desk|sealed until its profile|Each profile opens|\bstep (?:I|II|III|IV)\b|[\u{1F331}\u{1F33F}\u{1F332}\u{1F333}\u{1F340}\u{1F343}\u{1F49A}\u{1F7E2}\u{1F96C}\u2705]/u;
  function skip(n) {
    for (var p = n.parentNode; p && p.nodeType === 1; p = p.parentNode) {
      var t = p.tagName; if (t === "SCRIPT" || t === "STYLE" || t === "TEXTAREA" || t === "svg" || t === "CODE" || t === "PRE") return true;
      if (p.classList && (p.classList.contains("msg") || p.classList.contains("cc-msg") || p.isContentEditable)) return true;  /* what people write stays theirs */
    }
    return false;
  }
  function fixText(n) { var v = n.nodeValue; if (v && TEST.test(v) && !skip(n)) { var w = say(v); if (w !== v) n.nodeValue = w; } }
  function rename(root) {
    if (!root) return;
    if (root.nodeType === 3) { fixText(root); return; }
    if (root.nodeType !== 1) return;
    var w = D.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n; while ((n = w.nextNode())) fixText(n);
    var els = root.querySelectorAll ? root.querySelectorAll("[title],[aria-label],[placeholder]") : [];
    [].forEach.call(els, function (e) { ["title", "aria-label", "placeholder"].forEach(function (a) { var v = e.getAttribute(a); if (v && TEST.test(v)) e.setAttribute(a, say(v)); }); });
  }
  function logo(host, size, cls) { var e = W.PHL.make(LOGO, { host: host, size: size || 0, cls: cls || "" }); e.classList.add("ph-lamp"); return e; }
  /* ---------- the logo in real gold (gold_render.py), and the pages' emblems: living keys, as Ingenium's seals are ----------
     Her words: "I want to keep its signature look intact and have it be animated and clickable like Ingenium's logo button. I want
     Phaistos' logo buttons to be interactive and amusing in the same way that Ingenium's logo buttons are thoughout the app".
     Under the pointer it lifts and leans toward it, and the light runs across it; pressed, it sinks; let go, it does one of its
     small turns (a hop, a twirl, a wobble, a bow, a spin); at rest the light passes over it now and then. Never a glow at rest. */
  var FX = ["hop", "twirl", "wobble", "bow", "spin"], lastFx = "";
  function still() { try { return W.matchMedia("(prefers-reduced-motion: reduce)").matches || D.body.getAttribute("data-motion") === "minimal"; } catch (e) { return false; } }
  function shine(el) { if (!el.__sweep || still()) return; el.classList.remove("phx-shine"); void el.offsetWidth; el.classList.add("phx-shine"); clearTimeout(el.__st); el.__st = setTimeout(function () { el.classList.remove("phx-shine"); }, 1250); }
  function flourish(el) {
    if (still()) return;
    var k; do { k = FX[Math.floor(Math.random() * FX.length)]; } while (k === lastFx && FX.length > 1); lastFx = k;
    FX.forEach(function (f) { el.classList.remove("phx-fx-" + f); }); void el.offsetWidth; el.classList.add("phx-fx-" + k);
    clearTimeout(el.__ft); el.__ft = setTimeout(function () { el.classList.remove("phx-fx-" + k); }, 1000);
    try { if (W.IngSound && typeof W.IngSound.play === "function") W.IngSound.play("keys"); } catch (e) {}
    shine(el);
  }
  function wireGold(el) {
    el.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") { el.classList.add("phx-hov"); shine(el); } });
    el.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse" || still()) return; var r = el.getBoundingClientRect(); if (!r.width) return;
      el.style.setProperty("--ry", (((e.clientX - r.left) / r.width - .5) * 26).toFixed(1) + "deg");
      el.style.setProperty("--rx", (-((e.clientY - r.top) / r.height - .5) * 22).toFixed(1) + "deg");
    });
    el.addEventListener("pointerleave", function () { el.classList.remove("phx-hov", "phx-down"); el.style.setProperty("--rx", "0deg"); el.style.setProperty("--ry", "0deg"); });
    el.addEventListener("pointerdown", function () { el.classList.add("phx-down"); });
    el.addEventListener("pointerup", function () { el.classList.remove("phx-down"); flourish(el); });
    el.addEventListener("pointercancel", function () { el.classList.remove("phx-down", "phx-hov"); });
    el.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") flourish(el); });
  }
  function goldLogo(size, label, tag) {
    /* never a <button>: a page's own rules paint every button (by night, a dark square round the logo); it is a plain element that acts as a key */
    var el = D.createElement("span");
    if (tag === "span") el.setAttribute("role", "img"); else { el.setAttribute("role", "button"); el.setAttribute("tabindex", "0"); }
    el.className = "phx-gold phx-gold-logo"; el.setAttribute("aria-label", label || "Phaistos"); el.style.setProperty("--g", size + "px");
    el.innerHTML = '<span class="phx-gold-tilt"><span class="phx-gold-img"></span></span>';
    var im = el.querySelector(".phx-gold-img"); im.style.backgroundImage = "url(" + GOLD.frames + ")";
    el.__sweep = true; wireGold(el); return el;
  }
  function emblem(k, size) {
    var el = D.createElement("span"); el.className = "phx-gold phx-emb"; el.setAttribute("aria-hidden", "true"); el.style.setProperty("--g", size + "px"); el.setAttribute("data-k", k);
    el.innerHTML = '<span class="phx-gold-tilt"><img class="phx-gold-pic phx-d" alt="" draggable="false"><img class="phx-gold-pic phx-n" alt="" draggable="false"><i class="phx-glint" aria-hidden="true"></i></span>';
    var im = el.querySelectorAll("img"); im[0].src = GOLD.emblems[k]; im[1].src = (GOLD.emblems_n && GOLD.emblems_n[k]) || GOLD.emblems[k];
    el.style.setProperty("--md-d", (Math.random() * 6).toFixed(1) + "s"); wireGold(el); return el;
  }
  /* at rest, now and then, the light passes over the logo where it can be seen */
  setInterval(function () {
    if (still() || D.hidden) return;
    [].forEach.call(D.querySelectorAll(".phx-gold-logo"), function (el) { if (el.offsetParent && !el.classList.contains("phx-hov") && Math.random() < .55) shine(el); });
  }, 7000);
  function brand() {
    var b = D.querySelector(".topbar .brand");
    if (b && !b.querySelector(".ph-brand")) {
      var s = D.createElement("span"); s.className = "ph-brand"; s.appendChild(goldLogo(28, "Phaistos", "span")); s.insertAdjacentHTML("beforeend", '<span class="phx-brandname">Phaistos</span>'); b.appendChild(s);
      b.title = "Phaistos"; b.setAttribute("aria-label", "Phaistos: open the welcome");
    }
    var seal = D.getElementById("introSeal");
    if (seal && !seal.querySelector(".phx-gold")) { [].forEach.call(seal.children, function (c) { c.style.display = "none"; }); var sw = Math.round(seal.getBoundingClientRect().width) || 96; seal.appendChild(goldLogo(sw, "Phaistos", "span")); }
  }
  /* ---------- the courtyard's head: the logo, the wordmark, the day and the words, kept in step with the sign-in's own ---------- */
  var DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function today() { var d = new Date(); return DAYS[d.getDay()] + ", " + d.getDate() + " " + MONTHS[d.getMonth()]; }
  function court() {
    var st = D.getElementById("sioStage"); if (!st) return;
    var head = st.querySelector(".sio-head"); if (!head) return;
    var mk = head.querySelector(".phx-mark");
    if (!mk) {
      mk = D.createElement("div"); mk.className = "phx-mark";
      var key = goldLogo(96, "Phaistos. Press it for fun.");
      mk.appendChild(key); mk.insertAdjacentHTML("beforeend", '<span class="phx-word">Phaistos</span>');   /* the name in the family's serif, as in the top bar */
      var dy = D.createElement("div"); dy.className = "phx-day"; var h = D.createElement("h1"); h.className = "phx-hello"; var p = D.createElement("p"); p.className = "phx-sub";
      head.insertBefore(mk, head.firstChild); head.appendChild(dy); head.appendChild(h); head.appendChild(p);
    }
    var set = function (sel, t) { var e = head.querySelector(sel); if (e && e.textContent !== t) e.textContent = t; };
    set(".phx-day", today());
    set(".phx-hello", say((head.querySelector(".sio-hello") || {}).textContent || ""));
    set(".phx-sub", say((head.querySelector(".sio-sub") || {}).textContent || ""));
    /* the portraits stand under the words, wherever the words end */
    try { var hb = Math.round(head.getBoundingClientRect().bottom); if (hb > 0 && st.__hb !== hb) { st.__hb = hb; st.style.setProperty("--phx-hb", hb + "px"); } } catch (e) {}
  }
  /* ---------- Phaistos's own pages: Home, and a plaque with its emblem at the head of each ---------- */
  function setText(root, sel, t) { var e = root.querySelector(sel); if (e && e.textContent !== t) e.textContent = t; }
  function go(page) { var b = D.querySelector('.dock .nav-btn[data-page="' + page + '"]'); if (b) b.click(); }
  function greet() { var h = new Date().getHours(); return h < 12 ? "Good morning" : h < 18 ? "Good afternoon" : "Good evening"; }
  function art(host, k, size) {
    if (!host || host.querySelector(":scope > .phx-pl-art")) return;
    var a = D.createElement("div"); a.className = "phx-pl-art"; a.appendChild(emblem(k, size || 132)); host.appendChild(a);
  }
  function eyebrow(words, t) { if (!words || words.querySelector(":scope > .phx-eyebrow")) return; var e = D.createElement("div"); e.className = "phx-eyebrow"; e.textContent = t; words.insertBefore(e, words.firstChild); }
  function home() {
    var pg = D.getElementById("page-home"), hx = D.getElementById("hx"); if (!pg || !hx) return;
    var box = pg.querySelector(".phx-home");
    if (!box) {
      box = D.createElement("section"); box.className = "phx-home";
      /* Ingenium's own head (as its Ingenia head is made): the words and keys at the left, the gold logo standing free at the right */
      box.innerHTML = '<div class="phx-plaque phx-hero"><div class="phx-pl-words"><div class="phx-eyebrow"></div><h1 class="phx-title"></h1><p class="phx-lede"></p>' +
        '<div class="phx-keys"></div><div class="phx-paper" hidden><span>Next</span><p class="phx-small"></p></div><p class="phx-hint">Press the golden \u03a6 for a little surprise.</p></div>' +
        '<div class="phx-pl-art"></div></div><div class="phx-tiles" role="list"></div>';
      box.querySelector(".phx-pl-art").appendChild(goldLogo(200, "Phaistos. Press it for fun."));
      var tiles = box.querySelector(".phx-tiles");
      /* each room a card: its medallion, its name in the serif, what it is for, and its key (the whole card opens it too) */
      TILES.forEach(function (t) {
        var b = D.createElement("article"); b.className = "phx-tile"; b.setAttribute("role", "listitem"); b.setAttribute("data-room", t[0]);
        b.appendChild(emblem(t[0], 84));
        b.insertAdjacentHTML("beforeend", '<span class="phx-tile-name"></span><span class="phx-tile-says"></span><span class="phx-tile-keys"><button type="button" class="btn phx-key phx-tile-key"></button></span>');
        b.querySelector(".phx-tile-name").textContent = t[1]; b.querySelector(".phx-tile-says").textContent = t[2];
        var kb = b.querySelector(".phx-tile-key"); kb.textContent = t[3]; kb.setAttribute("aria-label", t[3] + ": " + t[1]);
        b.addEventListener("click", function (e) { if (e.target.closest(".phx-gold")) return; go(t[0]); });
        tiles.appendChild(b);
      });
      /* what Phaistos keeps, said once, plainly (as Carpe Diem says it is offline by design) */
      var keep = D.createElement("div"); keep.className = "phx-keep";
      keep.innerHTML = '<span class="phx-keep-mark" aria-hidden="true">\u2726</span><div><b>On this device</b><p>Your conversations, the minds you keep and your settings stay on this device.</p></div>';
      box.appendChild(keep);
      hx.parentNode.insertBefore(box, hx);
    }
    setText(box, ".phx-eyebrow", today());
    var hello = say((D.getElementById("hxHello") || {}).textContent || "").trim();
    setText(box, ".phx-title", hello || greet());
    setText(box, ".phx-lede", LEDE);
    /* the next step is the page's own (it changes as a model is fetched): its words and its keys, mirrored here */
    var nx = hx.querySelector(".hx-next"), keys = box.querySelector(".phx-keys");
    var src = nx ? [].filter.call(nx.querySelectorAll("button"), function (b) { return !b.hidden && b.style.display !== "none" && b.textContent.trim(); }) : [];
    var sig = src.map(function (b) { return b.textContent.trim(); }).join("|");
    if (keys.__sig !== sig) {
      keys.__sig = sig; keys.innerHTML = "";
      src.forEach(function (b, i) {
        var k = D.createElement("button"); k.type = "button"; k.className = "phx-key btn" + (i === 0 ? " gold primary" : ""); k.textContent = say(b.textContent.trim());
        k.addEventListener("click", function () { b.click(); }); keys.appendChild(k);
      });
    }
    var np = nx ? nx.querySelector("p") : null, note = np ? say(np.textContent.trim()) : "";
    setText(box, ".phx-small", note); var pp = box.querySelector(".phx-paper"); if (pp && pp.hidden !== !note) pp.hidden = !note;
  }
  function plaque(page, k, brow) {
    var sec = D.getElementById("page-" + page); if (!sec) return;
    var h = sec.querySelector(":scope > .page-title"), l = sec.querySelector(":scope > .lede"), pq = sec.querySelector(":scope > .phx-plaque");
    if (!pq) {
      pq = D.createElement("div"); pq.className = "phx-plaque phx-compact";
      pq.innerHTML = '<div class="phx-pl-words"><div class="phx-eyebrow"></div><h1 class="phx-title"></h1><p class="phx-lede"></p></div>';
      art(pq, k, 150); sec.insertBefore(pq, h || sec.firstChild);
    }
    setText(pq, ".phx-eyebrow", brow); setText(pq, ".phx-title", h ? h.textContent.trim() : ""); setText(pq, ".phx-lede", l ? say(l.textContent.trim()) : "");
  }
  function hello(page, k) {
    var sec = D.getElementById("page-" + page); if (!sec) return;
    [].forEach.call(sec.querySelectorAll("*"), function (e) {
      if (e.children.length || e.closest(".phx-hello-art,.msg,.cm-editor,textarea")) return;
      var t = (e.textContent || "").trim();
      if (!t || t.length > 3 || /[A-Za-z0-9]/.test(t) && t !== "</>") return;
      var r = e.getBoundingClientRect(); if (!r.width || r.top > 700) return;
      var nx = e.nextElementSibling; if (!nx || !/^Good (morning|afternoon|evening)/.test((nx.textContent || "").trim())) return;
      if (e.style.display !== "none") e.style.display = "none";
      if (!e.previousElementSibling || !e.previousElementSibling.classList.contains("phx-hello-art")) {
        var a = D.createElement("div"); a.className = "phx-hello-art"; a.appendChild(emblem(k, 84)); e.parentNode.insertBefore(a, e);
      }
    });
  }
  function heads() {
    var tm = D.querySelector("#page-models .tr-head"); if (tm) { art(tm, "models", 236); eyebrow(D.querySelector("#page-models .tr-words"), "Minds"); }
    var tb = D.querySelector("#page-blend .bx-head"); if (tb) { art(tb, "blend", 236); eyebrow(D.querySelector("#page-blend .bx-words"), "Minds"); }
    [].forEach.call(D.querySelectorAll("#page-blend .bx-steps li *"), function (e) { if (e.children.length) return; var n = ROMAN[(e.textContent || "").trim()]; if (n) e.textContent = n; });
    plaque("guide", "guide", "Help"); plaque("settings", "settings", "Help");
    /* (the chat box keeps its own small star: no gold drawing in it, at her word) */
  }
  function welcome() {
    var c = D.querySelector("#introDoor .intro-card"); if (!c) return;
    var l = c.querySelector(".intro-lede"); if (l && LEDE && l.textContent !== LEDE) l.textContent = LEDE;
  }
  function groups() {
    var dock = D.querySelector(".dock"); if (!dock) return;
    [].forEach.call(dock.querySelectorAll(".nav-btn[data-page]"), function (b) { var v = KEEP[b.getAttribute("data-page")] ? "" : "none"; if (b.style.display !== v) b.style.display = v; });
    [].forEach.call(dock.querySelectorAll(".grp-label"), function (l) { var t = l.textContent.trim(); if (t === "Studio") l.textContent = "Talk"; else if (t === "Learn") l.textContent = "Help"; });
    /* Home stands first, above the groups */
    var hm = dock.querySelector('.nav-btn[data-page="home"]'), fl = dock.querySelector(".grp-label");
    if (hm && fl && hm.compareDocumentPosition(fl) & Node.DOCUMENT_POSITION_PRECEDING) fl.parentNode.insertBefore(hm, fl);
    var m = dock.querySelector('.nav-btn[data-page="models"]');
    if (m && !dock.querySelector(".ph-minds")) { var lab = D.createElement("div"); lab.className = "grp-label ph-minds"; lab.textContent = "Minds"; m.parentNode.insertBefore(lab, m); }
    [].forEach.call(dock.querySelectorAll(".grp-label"), function (l) {
      var e = l.nextElementSibling, seen = false;
      while (e && !e.classList.contains("grp-label")) { if (e.style.display !== "none" && e.classList.contains("nav-btn") && e.getAttribute("data-page")) seen = true; e = e.nextElementSibling; }
      var v = seen ? "" : "none"; if (l.style.display !== v) l.style.display = v;
    });
    [].forEach.call(D.querySelectorAll(".rail-btn,#railChevron"), function (b) { if (b.style.display !== "none") b.style.display = "none"; });  /* no moon, no side keys */
  }
  function guide() {
    var g = D.getElementById("page-guide"); if (!g) return; var n = 0;
    [].forEach.call(g.querySelectorAll(".tour-entry-chap"), function (c) {
      var s = c.querySelectorAll("span"), name = s.length > 1 ? s[1].textContent.trim() : "";
      if (HIDE_CH[name]) { if (c.style.display !== "none") c.style.display = "none"; } else { n++; if (s[0] && s[0].textContent !== String(n)) s[0].textContent = String(n); }
    });
    var cnt = g.querySelector(".gt2-count"); if (cnt && n && cnt.textContent !== n + " chapters") cnt.textContent = n + " chapters";
    [].forEach.call(g.querySelectorAll(".rm-tab"), function (t) { if (/Making and study/.test(t.textContent)) t.style.display = "none"; });
  }
  var KT = 0;
  function keys() {
    var now = Date.now(); if (now - KT < 1200) return; KT = now;
    var acc = getComputedStyle(D.documentElement).getPropertyValue("--accent").trim(); if (!acc) return;
    var d = D.createElement("i"); d.style.color = acc; D.body.appendChild(d); var A = getComputedStyle(d).color; d.remove();
    [].forEach.call(D.querySelectorAll("button,[role=button],a.btn,.chip,.rm-tab,.rm-step"), function (e) {
      if (!e.offsetParent || e.classList.contains("ph-keyfix") || e.classList.contains("rm-tab") || e.closest(".sio-orb,.phl,#sioStage")) return;
      var cs = getComputedStyle(e);
      if (cs.backgroundColor === A || (cs.backgroundImage || "").indexOf(A) >= 0 || cs.color === "rgb(255, 255, 255)") e.classList.add("ph-keyfix");
    });
  }
  function bar() {
    var d = D.getElementById("statusDot"); var pill = d && (d.closest("button") || d.parentElement);
    if (pill && /At the/.test(pill.textContent)) pill.style.display = "none";
    [].forEach.call(D.querySelectorAll(".topbar button"), function (x) { if (x.textContent.trim() === "›") x.style.display = "none"; });
  }
  function type() {
    [].forEach.call(D.querySelectorAll("h1,h2,h3,h4,.page-title,.sec,[class*=hello],[class*=greet],[class*=title]"), function (e) {
      if (e.__phx || e.closest("#sioStage")) return; e.__phx = 1;
      if (/Cormorant|Setup Serif|Iowan|Palatino|Georgia/i.test(getComputedStyle(e).fontFamily)) { e.style.fontFamily = '-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,"Helvetica Neue",Arial,sans-serif'; e.style.fontWeight = "600"; e.style.letterSpacing = "-.01em"; }
    });
  }
  /* ---------- its colours (29 November 2026): the palette chosen (lemon until she chooses), and the Display chooser ---------- */
  var PALS = [["lemon", "Lemon", "linear-gradient(135deg,#fff6c4 50%,#3c6aa0 50%)"], ["sky", "Light blue", "linear-gradient(135deg,#dfeefb 50%,#8dbbe4 50%)"],
    ["blush", "Blush", "linear-gradient(135deg,#fde7ea 50%,#e9a6b6 50%)"], ["peach", "Peach", "linear-gradient(135deg,#ffe8da 50%,#f3b48e 50%)"],
    ["rooms", "Pastel rooms", "conic-gradient(#dfeefb 0 25%,#fff4a6 0 50%,#ffe8da 0 75%,#fde6ee 0)"]];
  function pal(v) { try { if (v) localStorage.setItem("phx-pal", v); v = v || localStorage.getItem("phx-pal") || "lemon"; } catch (e) { v = v || "lemon"; }
    if (D.documentElement.getAttribute("data-phx-pal") !== v) D.documentElement.setAttribute("data-phx-pal", v);
    [].forEach.call(D.querySelectorAll(".phx-pal button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === v ? "true" : "false"); }); }
  W.__phaistosPalette = pal;
  function chooser() {
    var t = D.getElementById("dpTheme"); if (!t || D.getElementById("phxPal")) return; var row = t.closest(".dp-row"); if (!row) return;
    var r = D.createElement("div"); r.className = "dp-row"; r.innerHTML = '<div class="dp-label">Colour</div><div class="phx-pal" id="phxPal" role="group" aria-label="Phaistos\'s colour"></div>';
    var g = r.querySelector(".phx-pal");
    PALS.forEach(function (p) { var b = D.createElement("button"); b.type = "button"; b.setAttribute("data-v", p[0]); b.title = p[1]; b.setAttribute("aria-label", p[1]); b.style.background = p[2];
      b.addEventListener("click", function () { pal(p[0]); }); g.appendChild(b); });
    row.parentNode.insertBefore(r, row.nextSibling); pal();
  }
  /* by day no dark mustard: a key or a word painted from Ingenium's violet (a dark gold now) takes the palette */
  function rgbs(str) { var out = [], re = /rgba?\(([^)]+)\)/g, m; while ((m = re.exec(str || ""))) { var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); if (p.length >= 3 && (p.length < 4 || p[3] > .3)) out.push(p); } return out; }
  function hl(c) { var r = c[0] / 255, g = c[1] / 255, b = c[2] / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn, h = 0, s = 0;
    if (d > 1e-6) { s = l > .5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; if (h < 0) h += 360; } return [h, l, s]; }
  function mustard(c) { var x = hl(c); return x[0] >= 28 && x[0] <= 62 && x[2] >= .28 && x[1] <= .62 && x[1] >= .1; }
  var GSEEN = new WeakSet(), GT = 0;
  function guard(root) {
    if (D.body.getAttribute("data-theme") === "night") return;
    root = root || D.querySelector(".page.active") || D.body; if (!root || root.nodeType !== 1) return;
    var w = D.createTreeWalker(root, NodeFilter.SHOW_ELEMENT, null), e = root, n = 0;
    do {
      if (GSEEN.has(e)) continue; var tg = e.tagName; if (tg === "SCRIPT" || tg === "STYLE" || tg === "IMG" || tg === "CANVAS" || tg === "svg" || tg === "path" || tg === "INPUT" || tg === "TEXTAREA") continue;
      if (e.closest && e.closest(".phx-gold,.phx-plaque .phx-pl-art,#sioStage")) continue;
      if (!e.offsetParent && e !== D.body) continue; GSEEN.add(e); if (++n > 4000) break;
      var cs = getComputedStyle(e), c = rgbs(cs.color)[0];
      if (c && mustard(c) && e.childNodes.length && [].some.call(e.childNodes, function (x) { return x.nodeType === 3 && x.nodeValue.trim(); })) e.classList.add("phx-acc-t");
      var bg = rgbs(cs.backgroundImage).concat(rgbs(cs.backgroundColor));
      if (bg.some(mustard)) {
        var key = tg === "BUTTON" || (tg === "A" && /btn|k\b|key/.test(e.className)) || e.getAttribute("role") === "button";
        e.classList.add(key ? "ph-keyfix" : "phx-acc-bg");
      }
      var bd = rgbs(cs.borderTopColor)[0]; if (bd && mustard(bd) && parseFloat(cs.borderTopWidth) > 0) e.classList.add("phx-acc-bd");
    } while ((e = w.nextNode()));
  }
  /* Mentes: the turret's cartridges, made again as Phaistos's own house medallions (their initial raised in gold on pearl; black enamel by night) */
  var HOUSE = { "lu-velox": "V", "lu-scriba": "S", "lu-magister": "M", "lu-faber": "F", "lu-oracle": "O" };
  function carts() {
    if (!GOLD.houses) return;
    [].forEach.call(D.querySelectorAll("#page-models .tm-stage,#page-models .tm-key"), function (k) {
      if (k.querySelector(".phx-cart")) return; var t = k.closest(".lu-tile"), ch = null;
      if (t) for (var c in HOUSE) if (t.classList.contains(c)) ch = HOUSE[c];
      var d = D.createElement("img"), n = D.createElement("img"); d.alt = n.alt = ""; d.className = "phx-cart phx-d"; n.className = "phx-cart phx-n"; d.draggable = n.draggable = false;
      d.src = ch ? GOLD.houses[ch] : GOLD.emblems.models; n.src = ch ? GOLD.houses_n[ch] : (GOLD.emblems_n.models || GOLD.emblems.models);
      k.appendChild(d); k.appendChild(n);
    });
  }
  function all(q) {
    try { brand(); } catch (e) {} try { court(); } catch (e) {} try { welcome(); } catch (e) {} try { groups(); } catch (e) {}
    try { home(); } catch (e) {} try { heads(); } catch (e) {}
    try { if (q) q.forEach(rename); else rename(D.body); } catch (e) {}
    try { guide(); } catch (e) {} try { keys(); } catch (e) {} try { bar(); } catch (e) {} try { chooser(); } catch (e) {} try { carts(); } catch (e) {}
    try { var now = Date.now(); if (q && q.length) q.forEach(function (x) { if (x && x.nodeType === 1) guard(x); }); if (!q || now - GT > 2500) { GT = now; guard(null); } } catch (e) {}   /* (its titles keep their serif now: the old turning of serif titles into sans is gone) */
    if (D.title !== "Phaistos") D.title = "Phaistos";
  }
  var Q = [], due = 0;
  function soon() { if (due) return; due = setTimeout(function () { due = 0; var q = Q; Q = []; all(q.length > 400 ? null : q); }, 120); }
  function start() {
    W.PHL.style(); all(null);
    try {
      new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) { var m = ms[i]; if (m.type === "characterData") Q.push(m.target); else for (var j = 0; j < m.addedNodes.length; j++) Q.push(m.addedNodes[j]); }
        soon();
      }).observe(D.body, { childList: true, subtree: true, characterData: true });
    } catch (e) {}
    /* the sign-in's own words change without new nodes now and then (a greeting at a new hour): the head is read again each second */
    setInterval(function () { try { court(); } catch (e) {} }, 500);
    W.addEventListener("resize", function () { try { court(); } catch (e) {} });
  }
  if (D.body) start(); else D.addEventListener("DOMContentLoaded", start);
  W.__phaistos = { all: function () { all(null); }, say: say };
})(window);
