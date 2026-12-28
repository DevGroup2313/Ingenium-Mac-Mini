/* ============================== the Author Studio ============================== */
/* The owner's words (26 December 2026): "I want it to have its own Author Studio so that I can edit and customise it at my
   leisure. I want to be able to copy, paste, delete, rewrite, rearrange and cut as I please with no restrictions." and "I want to
   be able to update it on the fly and recustomise it for prospective employers, grants and scholarships and Phd programmes".
   Her questionnaire (26 December 2026) set the rest: rewriting, cutting and rearranging, and versions for readers come first;
   a delete asks first, every time; a Day colour comes with a proposed Night colour to check; each version has its own words,
   order, sections, apps, editions, pictures and look; the studio looks like her apps' Author Studio by Day and by Night; it is
   absent from the public site and lives in her own copies, opened by the pen key or by #author, behind a passphrase if she sets one.
   Every change is a step in the layer: the page as built is never rewritten, and every step can be undone. */
(function () {
  var A = { open: false, selId: "", editId: "", before: "", clip: null, clipWhat: "", redo: [], tab: "edit", roomK: "", roomL: "en", drag: "",
    pending: null, ask: null, prop: null, propChoose: false, renaming: "", unlocked: false, pick: "" };
  var root = document.documentElement, seq = 0;
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function fresh() { return "n" + Date.now().toString(36) + (++seq).toString(36) + Math.random().toString(36).slice(2, 5); }
  function sid() { return "s" + Date.now().toString(36) + (++seq).toString(36) + Math.random().toString(36).slice(2, 6); }
  function sget(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } }
  function sset(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  function textOf(e) { if (e.isConnected && e.innerText) return e.innerText; var out = [];
    (function w(n) { [].forEach.call(n.childNodes, function (c) { if (c.nodeType === 3) out.push(c.nodeValue); else if (c.nodeType === 1) { var bl = /^(P|DIV|H[1-6]|LI|ARTICLE|SECTION|SPAN|FIGCAPTION|BLOCKQUOTE|TD|TH)$/.test(c.tagName); if (bl) out.push(" "); w(c); if (bl) out.push(" "); } }); })(e);
    return out.join(""); }
  function snip(e, n) { return (e ? textOf(e) || "" : "").replace(/\s+/g, " ").trim().slice(0, n || 46); }
  function opOf(e) { return e ? e.getAttribute("data-op") : ""; }
  function inSurface(e) { for (var k in SURF) if (SURF[k] && SURF[k].contains(e) && SURF[k] !== e) return true; return false; }
  function partOf(t) { var e = t && t.closest ? t.closest("[data-op]") : null; return e && inSurface(e) ? e : null; }
  function painted(e) { return !!(e && e.matches && e.matches(PAINTED)); }
  function kind(e) {
    if (!e) return "";
    var tg = e.tagName.toLowerCase(), c = " " + (e.getAttribute("class") || "") + " ";
    if (e.matches(".sk")) return "Seal"; if (e.id === "crest" || e.id === "crestStage") return "Crest"; if (e.id === "orbit") return "Seals around the crest";
    if (e.id === "shelf") return "Devices"; if (/ op-welcome /.test(c)) return "Welcome line"; if (/ op-fig /.test(c) || tg === "figure" || tg === "img") return "Picture";
    if (/ op-table /.test(c) || tg === "table") return "Table"; if (tg === "tr") return "Table row"; if (tg === "td" || tg === "th") return "Table cell";
    if (/ op-timeline /.test(c)) return "Timeline"; if (tg === "section") return "Section"; if (tg === "h1" || tg === "h2") return "Heading"; if (/^h[3-6]$/.test(tg)) return "Subheading";
    if (tg === "p") return "Paragraph"; if (tg === "ul" || tg === "ol") return "List"; if (tg === "li") return "List item";
    if (tg === "blockquote" || tg === "q") return "Quotation"; if (/ card /.test(c) || tg === "article") return "Card"; if (/ grid /.test(c)) return "Group of cards";
    if (tg === "a") return / key /.test(c) ? "Key" : "Link"; if (tg === "nav") return "Menu"; if (/ caps /.test(c)) return "Label";
    if (tg === "button") return "Key"; if (/ cite /.test(c)) return "Citation"; if (tg === "b" || tg === "strong" || tg === "em" || tg === "i") return "Words"; return "Part";
  }
  function what(verb, e) { var s = snip(e); return verb + " " + (kind(e) || "part").toLowerCase() + (s ? ": \u201c" + s + (s.length >= 46 ? "\u2026" : "") + "\u201d" : ""); }
  function ymd(d) { return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function when(iso) { try { return new Date(iso).toLocaleString("en-GB", { day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" }); } catch (e) { return ""; } }
  function day(iso) { try { return new Date(iso + "T12:00:00").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }); } catch (e) { return iso; } }

  /* ---------- the sound of a key, as in the family's apps ---------- */
  /* no sound (her words, 27 December 2026: "I also really hate the sounds"): a key answers with its lift alone */
  function tick() {}

  /* ---------- drawings ---------- */
  function svg(d, extra) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"' + (extra || "") + ">" + d + "</svg>"; }
  var IC = {
    edit: '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    outline: '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1.1"/><circle cx="4.5" cy="12" r="1.1"/><circle cx="4.5" cy="18" r="1.1"/>',
    versions: '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    rooms: '<path d="M6 21V4.5a1 1 0 011-1h10a1 1 0 011 1V21"/><path d="M3.5 21h17"/><circle cx="14.6" cy="12.6" r="1"/>',
    look: '<path d="M12 3a9 9 0 100 18c1.1 0 2-.9 2-2 0-.5-.2-1-.5-1.3-.3-.4-.5-.8-.5-1.3 0-1.1.9-2 2-2h2.4A4.6 4.6 0 0022 9.8C22 6 17.5 3 12 3z"/><circle cx="7.5" cy="11" r="1.1"/><circle cx="10.5" cy="7" r="1.1"/><circle cx="15.5" cy="7.5" r="1.1"/>',
    page: '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/><path d="M9 12h7M9 16h5"/>',
    checks: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7 5.8-5.7"/>',
    log: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    keep: '<path d="M4 8h16v12H4z"/><path d="M3 4h18v4H3z"/><path d="M10 12h4"/>',
    eye: '<path d="M2 12s3.6-6 10-6 10 6 10 6-3.6 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="2.6"/>',
    shut: '<path d="M3 3l18 18"/><path d="M10.6 6.1A10 10 0 0112 6c6.4 0 10 6 10 6a17 17 0 01-3.1 3.8M6.1 7.9A17 17 0 002 12s3.6 6 10 6a9.7 9.7 0 004.2-1"/>'
  };
  var ROOMS = [
    ["edit", "The Editor", "Choose any part of the page, then rewrite, cut, copy, paste, move, hide, delete or add."],
    ["outline", "Outline", "Every section and paragraph, in order. Drag a row, or use the arrows. The eye hides a part in this version."],
    ["versions", "Versions", "A version of the page for each kind of reader, each with its own words, order, sections, apps and look."],
    ["rooms", "Rooms", "Each app's room: its words, its editions, the screen it opens at, and which apps this version shows."],
    ["look", "Look", "Colours by Day and by Night, the ground, fonts, size, spacing, corners and depth. Each version keeps its own look."],
    ["page", "Page", "The words outside the page: the tab title, the description in search results, the loading words, and a welcome line."],
    ["checks", "Checks", "Words and reading time, your writing rules, British spelling, links, and both looks."],
    ["log", "Change log", "Every change, newest first, each with its own undo. Restore points you can return to."],
    ["keep", "Keep", "Export, copy, bring in, save a copy, publish, print, and lock the studio."]
  ];

  /* ---------- the studio ---------- */
  var box = el("aside"); box.id = "opStudio"; box.hidden = true; box.setAttribute("aria-label", "Author Studio");
  box.innerHTML =
    '<div class="ops-top"><div class="ops-brand"><span class="ops-seal">' + svg(IC.edit) + '</span><b class="ops-name">Author Studio</b></div>' +
    '<div class="ops-keys"><button type="button" class="ops-k" data-a="undo" title="Undo (Command or Control and Z)">Undo</button><button type="button" class="ops-k" data-a="redo" title="Redo">Redo</button>' +
    '<button type="button" class="ops-k ops-fold" data-a="fold" aria-pressed="false">Fold</button><button type="button" class="ops-k" data-a="close">Close</button></div>' +
    '<div class="ops-line2"><span class="ops-kept" id="opsKept"><i></i><span>All changes kept</span></span><span class="ops-ver" id="opsVer"></span></div></div>' +
    '<div id="opsProp"></div>' +
    '<div class="ops-shell"><nav class="ops-rail" role="tablist" aria-label="Rooms of the studio">' +
    ROOMS.map(function (r) { return '<button type="button" role="tab" data-tab="' + r[0] + '" aria-selected="' + (r[0] === "edit") + '" title="' + r[1] + '" aria-label="' + r[1] + '">' + svg(IC[r[0]]) + '<span class="n" data-n="' + r[0] + '"></span></button>'; }).join("") +
    '</nav><div class="ops-body" id="opsBody"></div></div>' +
    '<p class="ops-note">Your changes are kept on this device. Readers see them only once you publish.</p>';
  document.body.appendChild(box);
  var tools = el("div"); tools.id = "opTools"; tools.hidden = true; tools.setAttribute("role", "toolbar"); tools.setAttribute("aria-label", "The chosen part"); document.body.appendChild(tools);
  var selBox = el("div", "", "<b></b>"); selBox.id = "opSel"; document.body.appendChild(selBox);
  var hovBox = el("div"); hovBox.id = "opHov"; document.body.appendChild(hovBox);
  var body = $("opsBody");

  /* ---------- versions for readers ---------- */
  var READERS = [
    ["admissions", "Doctoral programmes and admissions committees"], ["supervisors", "Supervisors and potential supervisors"], ["employers", "Prospective employers"],
    ["grants", "Grant panels"], ["scholarships", "Scholarship panels"], ["fellowships", "Fellowship panels"], ["talks", "Conferences and talks"],
    ["publishers", "Publishers and editors"], ["partners", "Collaborators and partners"], ["public", "The general public"], ["other", "Another kind of reader"]];
  function readerName(k) { for (var i = 0; i < READERS.length; i++) if (READERS[i][0] === k) return READERS[i][1]; return "Another kind of reader"; }
  /* the prepared outline for each kind of reader (her answer B7): the order of the sections, those left out, a welcome line to
     rewrite, and prepared sections to fill. Nothing in them names her, her plans or any programme: she writes those herself. */
  var OUTLINES = {
    admissions: { order: ["question", "argument", "study", "instruments", "demonstrations", "principles", "sources"], welcome: "For the admissions committee: the research question, the argument and the study, with the instruments that carry it.", blocks: ["research", "publications"] },
    supervisors: { order: ["question", "argument", "study", "principles", "instruments", "sources", "demonstrations"], welcome: "For a potential supervisor: the question, the argument, and how the study tests it.", blocks: ["research"] },
    employers: { order: ["question", "instruments", "demonstrations", "principles", "argument"], hide: ["study", "sources"], welcome: "For a prospective employer: the apps I designed and built, shown working, and the principles behind them.", blocks: ["talks"] },
    grants: { order: ["question", "argument", "study", "instruments", "principles", "sources", "demonstrations"], welcome: "For the grant panel: the question, the study and its plan, and the instruments already built.", blocks: ["grants"] },
    scholarships: { order: ["question", "argument", "study", "instruments", "demonstrations", "principles", "sources"], welcome: "For the scholarship panel: the question, the study, and the instruments already built.", blocks: ["grants"] },
    fellowships: { order: ["question", "argument", "study", "principles", "instruments", "sources", "demonstrations"], welcome: "For the fellowship panel: the question, the argument and the study.", blocks: ["research", "talks"] },
    talks: { order: ["question", "argument", "demonstrations", "instruments", "principles", "study", "sources"], welcome: "For the audience of this talk: the argument, and the apps shown working.", blocks: ["talks"] },
    publishers: { order: ["question", "argument", "study", "principles", "sources", "instruments", "demonstrations"], welcome: "For the editors: the argument, and the study behind it.", blocks: ["publications"] },
    partners: { order: ["question", "instruments", "demonstrations", "principles", "study", "argument", "sources"], welcome: "For collaborators and partners: the question, and the instruments we could build on together.", blocks: ["news"] },
    public: { order: ["question", "argument", "demonstrations", "instruments", "principles", "study", "sources"], welcome: "Welcome. This is a study of reading, attention and artificial intelligence, and of the apps built for it.", blocks: ["faq"] },
    other: { order: null, welcome: "", blocks: [] }
  };
  function vList() { var l = sget("op:author:versions", []); return Array.isArray(l) ? l.filter(function (x) { return x && x.id; }) : []; }
  function vSave(l) { return sset("op:author:versions", l); }
  function vGet(id) { var l = vList(); for (var i = 0; i < l.length; i++) if (l[i].id === id) return l[i]; return null; }
  function vSet(id, patch) { var l = vList(); l.forEach(function (x) { if (x.id === id) for (var k in patch) x[k] = patch[k]; }); vSave(l); }
  function vName(id) { if (!id) return "Main version"; var v = vGet(id); return v ? v.name : "A version"; }
  function slug(s) { return String(s || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 40) || "version"; }

  /* ---------- steps ---------- */
  function since(n) { var c = +sget("op:author:since", 0) || 0; if (!c) sset("op:author:dirty", new Date().toISOString()); sset("op:author:since", c + n); }
  function step(op) {
    A.redo = []; A.ask = null; var r = LAYER.push(op); since(1); kept(true);
    if (!LAYER.version() && vList().length && op.t !== "reset") { A.prop = JSON.parse(JSON.stringify(r)); A.propChoose = false; paintProp(); }
    return r;
  }
  function kept(flash) {
    /* the reminder to save a copy comes after fifteen changes, or three days after the first change not yet saved (her answer H5) */
    var k = $("opsKept"), n = LAYER.local().length, s = +sget("op:author:since", 0) || 0, dirty = sget("op:author:dirty", null), lab = k.lastChild;
    var old = dirty ? (Date.now() - new Date(dirty).getTime()) / 864e5 : 0;
    k.className = "ops-kept"; k.title = "";
    if (LAYER.full()) { lab.textContent = "This device's store is full: export now"; k.classList.add("warn"); }
    else if (s >= 15 || (s > 0 && old >= 3)) { lab.textContent = "All changes kept \u00b7 save a copy soon"; k.classList.add("due"); k.title = s + " changes since you last exported them or saved a copy."; }
    else { lab.textContent = "All changes kept" + (n ? " \u00b7 " + n : ""); if (n) k.title = n + (n === 1 ? " change" : " changes") + " in this version on this device."; }
    if (flash) { k.classList.add("flash"); setTimeout(function () { k.classList.remove("flash"); }, 900); }
    $("opsVer").innerHTML = "Editing<b>" + esc(vName(LAYER.version())) + "</b>";
    var nb = box.querySelector('[data-n="log"]'); if (nb) nb.textContent = n ? String(n > 99 ? "99+" : n) : "";
    var nv = box.querySelector('[data-n="versions"]'); if (nv) { var c = vList().length; nv.textContent = c ? String(c) : ""; }
  }
  function saved() { sset("op:author:since", 0); sset("op:author:dirty", null); sset("op:author:saved", { when: new Date().toISOString() }); kept(false); }
  function undo() { if (A.editId) { stopEdit(false); return; } var op = LAYER.pop(); if (op) { A.redo.push(op); msg("Undone: " + (op.what || "a change")); } A.prop = null; paintProp(); kept(false); }
  function redo() { var op = A.redo.pop(); if (!op) return; LAYER.push(op); msg("Done again: " + (op.what || "a change")); kept(true); }

  /* ---------- the same change in other versions (her answer B6: ask me each time) ---------- */
  function paintProp() {
    var p = $("opsProp"); if (!A.prop || !A.open) { p.innerHTML = ""; return; }
    var vs = vList();
    if (!vs.length) { A.prop = null; p.innerHTML = ""; return; }
    p.innerHTML = '<div class="ops-prop"><p><b>You changed the main version.</b> Make the same change in your other versions too?</p>' +
      (A.propChoose ? vs.map(function (v) { return '<label><input type="checkbox" data-propv="' + esc(v.id) + '" checked>' + esc(v.name) + "</label>"; }).join("") +
        '<div class="ops-row">' + K("prop-chosen", "Make it in those chosen", "pri") + K("prop-no", "Only here") + "</div>"
      : '<div class="ops-row">' + K("prop-all", vs.length === 1 ? "In \u201c" + esc(vs[0].name) + "\u201d too" : "In every version", "pri") + (vs.length > 1 ? K("prop-choose", "Let me choose") : "") + K("prop-no", "Only here") + "</div>") + "</div>";
  }
  function propagate(ids) {
    var op = A.prop; A.prop = null; A.propChoose = false; if (!op) { paintProp(); return; }
    var n = 0; ids.forEach(function (id) { var l = LAYER.stepsOf(id), c = JSON.parse(JSON.stringify(op)); c.id = sid(); c.when = new Date().toISOString();
      l.push(c); if (LAYER.setList(id, l)) n++; });
    paintProp(); msg(n ? "Made in " + (n === 1 ? "1 other version" : n + " other versions") + " too." : "Nothing was changed elsewhere.");
  }

  /* ---------- choosing a part ---------- */
  function chosen() { return A.selId ? LAYER.find(A.selId) : null; }
  function choose(e, quiet) {
    if (A.editId) stopEdit(true);
    A.selId = e ? opOf(e) : ""; A.ask = null; place(); if (A.tab === "edit") paintPane(); if (A.tab === "outline") paintOutline();
    if (e && !quiet) tick();
  }
  /* the part under the pointer pops out with her signature lift, and the chosen part stays raised with a fine ring (her words,
     27 December 2026: no light purple shading under the pointer). Each is dressed by what it is: a part with no ground of its own
     takes a white face (by Night, the night face); a part drawn as a picture lifts on its own shadow; a part that already stands
     in place by a transform of its own keeps it and takes the shadow alone. */
  var upEl = null, chEl = null;
  function dress(e, cls) {
    if (!(e.classList.contains("op-up") || e.classList.contains("op-chosen"))) {
      var cs = getComputedStyle(e), pos = cs.position, tf = cs.transform, bg = cs.backgroundColor, bi = cs.backgroundImage;
      if (pos === "static") e.classList.add("op-rel");
      if (tf && tf !== "none" && !e.classList.contains("card")) e.classList.add("op-still");
      if (painted(e) || e.matches(".stage,.ms,figure,img,svg,.shelf")) e.classList.add("op-shape");
      else if (/rgba\(\s*0,\s*0,\s*0,\s*0\s*\)|transparent/.test(bg) && (!bi || bi === "none")) e.classList.add("op-face");
    }
    e.classList.add(cls);
  }
  function undress(e, cls) { if (!e) return; e.classList.remove(cls); if (!e.classList.contains("op-up") && !e.classList.contains("op-chosen")) e.classList.remove("op-rel", "op-still", "op-shape", "op-face"); }
  function lift(p) { if (upEl === p) return; undress(upEl, "op-up"); upEl = p || null; if (p) dress(p, "op-up"); }
  function mark(e) { if (chEl === e) return; undress(chEl, "op-chosen"); chEl = e || null; if (e) { if (upEl === e) { e.classList.remove("op-up"); upEl = null; } dress(e, "op-chosen"); } }
  function rectOf(e) { var r = e.getBoundingClientRect(); return { x: r.left + window.pageXOffset, y: r.top + window.pageYOffset, w: r.width, h: r.height, top: r.top, bottom: r.bottom, left: r.left }; }
  function place() {
    var e = chosen();
    if (!A.open || !e || !e.getClientRects().length) { mark(null); selBox.style.display = "none"; tools.hidden = true; return; }
    mark(e); selBox.className = e.classList.contains("op-face") ? "face" : "";
    var r = rectOf(e); selBox.style.display = "block"; selBox.style.left = r.x + "px"; selBox.style.top = r.y + "px"; selBox.style.width = r.w + "px"; selBox.style.height = r.h + "px";
    selBox.firstChild.textContent = kind(e) + (A.editId ? " \u00b7 rewriting" : e.classList.contains("op-hid") ? " \u00b7 hidden in this version" : "");
    /* the bar keeps to the page: on a wide screen it stops where the studio begins */
    var vw = document.documentElement.clientWidth, lim = vw - (vw >= 1000 && document.documentElement.classList.contains("op-authoring") ? 440 : 0);
    paintTools(); tools.style.maxWidth = Math.min(660, lim - 16) + "px"; tools.hidden = false;
    /* a part with a raised face stands 12 pixels wider: the bar keeps clear of its face and of its name above it */
    var tw = tools.offsetWidth, th = tools.offsetHeight, x = Math.max(8, Math.min(r.left, lim - tw - 8)), y = r.top - th - (e.classList.contains("op-face") ? 48 : 34);
    if (y < 70) y = Math.min(window.innerHeight - th - 8, r.bottom + 10);
    if (A.editId && y > window.innerHeight - th - 8) y = 70;
    tools.style.left = x + "px"; tools.style.top = Math.max(8, y) + "px";
  }
  var raf = 0; function soon() { if (raf) return; raf = requestAnimationFrame(function () { raf = 0; place(); }); }
  window.addEventListener("scroll", soon, { passive: true }); window.addEventListener("resize", soon);
  document.addEventListener("pointermove", function (e) {
    if (!A.open || A.editId || e.pointerType === "touch") { lift(null); return; }
    var p = partOf(e.target);
    /* a part that has just risen keeps the pointer for a few pixels below its foot, so that it does not fall back and rise again */
    if (upEl && p !== upEl && (!p || !upEl.contains(p))) { var ur = upEl.getBoundingClientRect(); if (e.clientX >= ur.left && e.clientX <= ur.right && e.clientY >= ur.top && e.clientY <= ur.bottom + 8) return; }
    if (!p || opOf(p) === A.selId) { lift(null); return; }
    lift(p);
  }, { passive: true });
  /* while the studio is open, a press on the page chooses the part pressed instead of following it */
  document.addEventListener("click", function (e) {
    if (!A.open || box.contains(e.target) || tools.contains(e.target)) return;
    var lk = $("opLock"), la = $("opLockAsk"); if ((lk && lk.contains(e.target)) || (la && la.contains(e.target))) return;
    var p = partOf(e.target);
    if (A.editId) { var ed = LAYER.find(A.editId); if (ed && ed.contains(e.target)) { if (e.target.closest("a")) e.preventDefault(); return; } stopEdit(true); }
    if (!p) return;
    e.preventDefault(); e.stopPropagation(); choose(p);
    /* on a phone or a small tablet the studio folds down when a part is chosen, so that the page stays in view; Unfold opens it again */
    if (window.innerWidth <= 999 && !box.classList.contains("folded")) act("fold");
  }, true);

  /* ---------- the small keys beside the chosen part ---------- */
  function K(a, label, cls, title) { return '<button type="button" class="ops-k' + (cls ? " " + cls : "") + '" data-a="' + a + '"' + (title ? ' title="' + esc(title) + '"' : "") + ">" + label + "</button>"; }
  function paintTools() {
    var e = chosen(); if (!e) return;
    if (A.editId) {
      tools.innerHTML = K("bold", "<b>B</b>", "", "Bold") + K("italic", "<i>I</i>", "", "Italic") + K("underline", "<u>U</u>", "", "Underline") + K("sc", "Small capitals", "", "Small capitals") +
        '<button type="button" class="sw" data-a="c1" title="Amethyst, from your palette" aria-label="Amethyst" style="background:var(--accent)"></button><button type="button" class="sw" data-a="c2" title="Gold, from your palette" aria-label="Gold" style="background:var(--gold)"></button>' +
        '<button type="button" class="sw" data-a="c3" title="Soft ink, from your palette" aria-label="Soft ink" style="background:var(--ink-3)"></button>' + K("plain", "Plain", "", "Take away the styles of the chosen words") +
        '<input type="text" id="opLinkTo" placeholder="An address, a note or a citation" aria-label="An address, a note or a citation">' +
        K("link", "Link", "", "Make the chosen words a link to the address") + K("unlink", "No link") + K("fn", "Footnote", "", "Add a footnote here, with the note written beside") +
        K("citeit", "Citation", "", "Add a citation here, such as Eyal 2014, in Chicago author-date style") + K("done", "Done", "pri") + K("cancel", "Cancel");
      return;
    }
    if (A.ask && A.ask.id && A.ask.id === A.selId) { tools.innerHTML = '<span class="ask">Delete this ' + esc(kind(e).toLowerCase()) + "?</span>" + K("del-yes", "Delete", "del") + K("del-no", "Keep it", "pri"); return; }
    tools.innerHTML = (painted(e) ? "" : K("rewrite", "Rewrite", "pri")) + K("cut", "Cut") + K("copy", "Copy") + K("paste-after", "Paste after", "", "Paste after the chosen part") +
      K("dup", "Duplicate") + K("up", "\u2191", "", "Move up") + K("down", "\u2193", "", "Move down") + K("wider", "Wider", "", "Choose the part around it") +
      K("hide", e.classList.contains("op-hid") ? "Show" : "Hide", "", "Hide or show it in this version") + K("del", "Delete", "del");
  }

  /* ---------- rewriting on the page ---------- */
  function startEdit() {
    var e = chosen(); if (!e || painted(e)) return;
    A.editId = opOf(e); A.before = e.innerHTML; e.setAttribute("contenteditable", "true"); e.setAttribute("spellcheck", "true"); e.setAttribute("lang", "en-GB");
    try { e.focus(); var r = document.createRange(); r.selectNodeContents(e); r.collapse(false); var s = getSelection(); s.removeAllRanges(); s.addRange(r); } catch (x) {}
    place(); msg("Rewrite the words on the page. Press Done when you finish, or Escape to leave them as they were.");
  }
  function stopEdit(keep) {
    var e = LAYER.find(A.editId), id = A.editId; A.editId = "";
    if (!e) { place(); return; }
    e.removeAttribute("contenteditable"); e.removeAttribute("spellcheck");
    var html = e.innerHTML;
    if (!keep) { e.innerHTML = A.before; msg("Left as it was."); place(); return; }
    if (html !== A.before) { step({ t: "html", el: id, html: LAYER.clean(html), what: what("Rewrote", e) }); msg("Kept."); } else place();
  }
  function inEdit() { var s = getSelection(), ed = LAYER.find(A.editId); return s && s.rangeCount && ed && ed.contains(s.getRangeAt(0).commonAncestorContainer) ? s.getRangeAt(0) : null; }
  function wrapSel(cls) { var r = inEdit(); if (!r || r.collapsed) { msg("Choose some words first.", true); return; }
    var w = document.createElement("span"); w.className = cls; try { w.appendChild(r.extractContents()); r.insertNode(w); var s = getSelection(), nr = document.createRange(); nr.selectNodeContents(w); s.removeAllRanges(); s.addRange(nr); } catch (e) {} }
  function plainSel() { var r = inEdit(); if (!r) return; try { document.execCommand("removeFormat"); } catch (e) {}
    var ed = LAYER.find(A.editId); [].slice.call(ed.querySelectorAll(".op-sc,.op-c1,.op-c2,.op-c3")).forEach(function (s) { if (!r.intersectsNode(s)) return; var f = document.createDocumentFragment(); while (s.firstChild) f.appendChild(s.firstChild); s.parentNode.replaceChild(f, s); }); }
  function insertAtCaret(node) { var r = inEdit(); if (!r) { msg("Put the cursor where it should go first.", true); return false; } r.collapse(false); r.insertNode(node); r.setStartAfter(node); r.collapse(true); var s = getSelection(); s.removeAllRanges(); s.addRange(r); return true; }
  /* from Word, Pages or a web page: bold, italic, underline, links and line breaks stay; every other dress is left behind */
  document.addEventListener("paste", function (e) {
    if (!A.editId) return; var ed = LAYER.find(A.editId); if (!ed || !ed.contains(e.target)) return;
    var cd = e.clipboardData; if (!cd) return; e.preventDefault();
    var html = cd.getData("text/html"), text = cd.getData("text/plain");
    if (html) {
      var tp = document.createElement("template"); tp.innerHTML = LAYER.clean(html);
      (function walk(n) { [].slice.call(n.childNodes).forEach(function (c) { if (c.nodeType === 8) { c.parentNode.removeChild(c); return; } if (c.nodeType !== 1) return; walk(c);
        var tg = c.tagName.toLowerCase(), st = (c.getAttribute("style") || "").toLowerCase();
        if (tg === "span" && /font-weight:\s*(bold|[6-9]00)/.test(st)) { var b = document.createElement("b"); while (c.firstChild) b.appendChild(c.firstChild); c.parentNode.replaceChild(b, c); return; }
        if (tg === "span" && /font-style:\s*italic/.test(st)) { var i2 = document.createElement("i"); while (c.firstChild) i2.appendChild(c.firstChild); c.parentNode.replaceChild(i2, c); return; }
        if (/^(b|strong|i|em|u|a|br|sup|sub)$/.test(tg)) { [].slice.call(c.attributes).forEach(function (at) { if (!(tg === "a" && at.name === "href")) c.removeAttribute(at.name); }); return; }
        var f = document.createDocumentFragment(); while (c.firstChild) f.appendChild(c.firstChild); if (/^(p|div|li|h[1-6])$/.test(tg)) f.appendChild(document.createElement("br")); c.parentNode.replaceChild(f, c); }); })(tp.content);
      document.execCommand("insertHTML", false, tp.innerHTML.replace(/(<br>\s*)+$/, ""));
    } else document.execCommand("insertText", false, text);
  });

  /* ---------- cut, copy, paste, duplicate, move, hide, delete ---------- */
  function copyOf(e) {
    var tp = document.createElement("template"); tp.innerHTML = e.outerHTML;
    [].forEach.call(tp.content.querySelectorAll("*"), function (x) { x.removeAttribute("data-op"); x.removeAttribute("id"); x.removeAttribute("contenteditable"); x.removeAttribute("aria-current"); x.classList.remove("op-hid"); x.classList.remove("op-hid-app"); if (x.matches(PAINTED)) x.innerHTML = ""; });
    return tp.innerHTML;
  }
  function named(html) { var tp = document.createElement("template"); tp.innerHTML = LAYER.clean(html); [].forEach.call(tp.content.querySelectorAll("*"), function (x) { x.setAttribute("data-op", fresh()); }); return tp; }
  function insertHTML(html, ref, pos, verb, sel) {
    var tp = named(html), first = tp.content.firstElementChild, id = first ? first.getAttribute("data-op") : "";
    if (first && first.tagName === "SECTION") first.id = "s-" + fresh();
    var label = first ? what(verb, first) : verb;
    step({ t: "ins", ref: opOf(ref), pos: pos, html: tp.innerHTML, what: label });
    if (sel !== false && id) { var ne = LAYER.find(id); if (ne) { choose(ne, true); try { ne.scrollIntoView({ block: "nearest", behavior: reduced ? "auto" : "smooth" }); } catch (x) {} } }
  }
  function act(a) {
    var e = chosen();
    if (a === "undo") return undo(); if (a === "redo") return redo(); if (a === "close") return close();
    if (a === "fold") { var f = !box.classList.contains("folded"); box.classList.toggle("folded", f); root.classList.toggle("ops-fold", f); var fk = box.querySelector(".ops-fold"); fk.textContent = f ? "Unfold" : "Fold"; fk.setAttribute("aria-pressed", f ? "true" : "false"); soon(); return; }
    if (A.editId) {
      if (a === "done") return stopEdit(true); if (a === "cancel") return stopEdit(false);
      if (a === "bold" || a === "italic" || a === "underline") { document.execCommand(a); return; }
      if (a === "sc") return wrapSel("op-sc"); if (a === "c1" || a === "c2" || a === "c3") return wrapSel("op-" + a); if (a === "plain") return plainSel();
      var to = (($("opLinkTo") || {}).value || "").trim();
      if (a === "link") { if (!/^(https?:|mailto:|#|\/|\.)/i.test(to)) { msg("Write an address that starts with https://, mailto: or #.", true); return; } document.execCommand("createLink", false, to); return; }
      if (a === "unlink") { document.execCommand("unlink"); return; }
      if (a === "fn") { if (!to) { msg("Write the note in the field first, then press Footnote.", true); return; } var sup = document.createElement("sup"); sup.className = "op-fn"; sup.setAttribute("data-note", to); sup.setAttribute("title", to); sup.setAttribute("data-n", "*"); if (insertAtCaret(sup)) $("opLinkTo").value = ""; return; }
      if (a === "citeit") { if (!to) { msg("Write the citation in the field first, such as Eyal 2014, 23.", true); return; } var c = document.createElement("span"); c.className = "cite"; c.textContent = /^\(.*\)$/.test(to) ? to : "(" + to + ")";
        if (insertAtCaret(c)) $("opLinkTo").value = ""; return; }
    }
    if (!e && /^(rewrite|cut|copy|paste-|dup|up|down|wider|narrower|del|hide|add-|href|block)/.test(a)) { msg("Press a part of the page first.", true); return; }
    switch (a) {
      case "rewrite": return startEdit();
      case "copy": A.clip = copyOf(e); A.clipWhat = kind(e); msg("Copied: " + kind(e).toLowerCase() + ". Choose a place, in this version or another, then paste."); try { navigator.clipboard.writeText(snip(e, 100000)).catch(function () {}); } catch (x) {} paintPane(); return;
      /* a cut is a move: the part waits to be pasted, so it does not ask first; Undo brings it back where it was */
      case "cut": A.clip = copyOf(e); A.clipWhat = kind(e); var w0 = what("Cut", e), id0 = opOf(e); A.selId = ""; step({ t: "del", el: id0, what: w0 }); msg("Cut. Choose a place, in this version or another, then paste."); return;
      case "paste-before": case "paste-after": case "paste-inside":
        if (!A.clip) { msg("Nothing has been cut or copied yet.", true); return; }
        if (a === "paste-inside" && painted(e)) { msg("This part is drawn by the page, so nothing can go inside it.", true); return; }
        return insertHTML(A.clip, e, a === "paste-before" ? "before" : a === "paste-after" ? "after" : "end", "Pasted");
      case "dup": return insertHTML(copyOf(e), e, "after", "Duplicated");
      case "up": case "down": {
        var sib = a === "up" ? e.previousElementSibling : e.nextElementSibling;
        while (sib && !sib.hasAttribute("data-op")) sib = a === "up" ? sib.previousElementSibling : sib.nextElementSibling;
        if (!sib) { msg(a === "up" ? "It is already first in its place." : "It is already last in its place."); return; }
        step({ t: "move", el: opOf(e), ref: opOf(sib), pos: a === "up" ? "before" : "after", what: what(a === "up" ? "Moved up" : "Moved down", e) }); place(); return; }
      case "wider": { var p = e.parentElement; while (p && !p.hasAttribute("data-op")) p = p.parentElement; if (p && inSurface(p)) choose(p); else msg("This is already the widest part here."); return; }
      case "narrower": { var c2 = e.querySelector("[data-op]"); if (c2) choose(c2); else msg("There is nothing smaller inside it."); return; }
      case "hide": { var on = !e.classList.contains("op-hid"); step({ t: "hide", el: opOf(e), on: on, what: what(on ? "Hid, in this version," : "Showed again", e) }); msg(on ? "Hidden in this version. Readers will not see it; you see it faded while you edit." : "Shown again in this version."); return; }
      /* her answer D5: when you delete something, ask me first, every time */
      case "del": A.ask = { id: opOf(e) }; place(); paintPane(); return;
      case "del-no": A.ask = null; place(); paintPane(); msg("Kept."); return;
      case "del-yes": { if (!A.ask || A.ask.id !== opOf(e)) return; var w1 = what("Deleted", e), id1 = opOf(e); A.ask = null; A.selId = ""; step({ t: "del", el: id1, what: w1 }); msg("Deleted. Undo brings it back."); return; }
      case "href": { var link = e.closest("a") || e.querySelector("a"); var v = ($("opHref") || {}).value || "";
        if (!link || !link.hasAttribute("data-op")) { msg("There is no link here.", true); return; }
        if (v && !/^(https?:|mailto:|#|\/|\.)/i.test(v)) { msg("Write an address that starts with https://, mailto: or #.", true); return; }
        step({ t: "attr", el: opOf(link), name: "href", value: v || "#", what: what("Changed the address of", link) }); msg("The link now goes to " + (v || "#") + "."); return; }
      case "block": { var bk = ($("opBlock") || {}).value; if (!BLOCKS[bk]) return; var s0 = e.closest("section[data-op]"); insertHTML(blockHtml(bk), s0 && s0 !== hall ? s0 : e, "after", "Added a prepared section:"); return; }
    }
    if (a.indexOf("add-") === 0) return add(a.slice(4), e);
  }
  /* ready parts to add after the chosen part, dressed as the page's own */
  var NEW = {
    p: ["Paragraph", "<p>New words. Choose them, then Rewrite.</p>"],
    h2: ["Heading", "<h2>A new heading</h2>"],
    h3: ["Subheading", "<h3>A new subheading</h3>"],
    h4: ["Smaller heading", "<h4>A smaller heading</h4>"],
    list: ["Bulleted list", "<ul><li>A first point</li><li>A second point</li></ul>"],
    olist: ["Numbered list", "<ol><li>A first step</li><li>A second step</li></ol>"],
    q: ["Quotation", "<blockquote><p>A quotation.</p></blockquote>"],
    card: ["Card", '<article class="card"><h3>A new card</h3><p>Its words.</p></article>'],
    key: ["Key", '<a class="key" href="#">A new key</a>'],
    table: ["Table", '<table class="op-table"><thead><tr><th>A heading</th><th>A heading</th><th>A heading</th></tr></thead><tbody><tr><td>A cell</td><td>A cell</td><td>A cell</td></tr><tr><td>A cell</td><td>A cell</td><td>A cell</td></tr></tbody></table>'],
    timeline: ["Timeline", '<ol class="op-timeline"><li><b>A first date</b>What happened then.</li><li><b>A second date</b>What happened then.</li></ol>'],
    section: ["Section", '<section class="band op-sec"><div class="wrap"><div class="head"><div><span class="caps">A new section</span><h2>Its heading</h2></div><p>Its opening words.</p></div></div></section>']
  };
  /* prepared sections (her answer E2). They hold no facts about anyone: each line says what belongs there, for her to write.
     The Contact section holds no address (her answer E4) until she writes one herself. */
  var BLOCKS = {
    cv: ["Curriculum vitae", "Curriculum vitae", "A short account of education and work.", [["Education", "A degree, the place, the years."], ["Work", "A post, the place, the years."], ["Skills", "Languages, methods and tools."]]],
    publications: ["Publications", "Publications", "Work in print and in preparation.", [["In print", "Author, year. Title. Where it appeared."], ["In preparation", "Author, year. Working title."]]],
    grants: ["Grants and awards", "Grants and awards", "Support received, and what it made possible.", [["An award", "Its name, the body that gave it, the year."]]],
    teaching: ["Teaching", "Teaching", "Courses taught and the students reached.", [["A course", "Its level, the place, the years."]]],
    talks: ["Talks and conferences", "Talks and conferences", "Papers given and meetings attended.", [["A talk", "Its title, the meeting, the place, the date."]]],
    research: ["Research interests", "Research interests", "The questions pursued, and why they matter.", [["A first interest", "A sentence on it."], ["A second interest", "A sentence on it."]]],
    contact: ["Contact", "Contact", "How a reader may write. No address is written here until you add one.", [["Writing", "Words of your choice."]]],
    thanks: ["Acknowledgements", "Acknowledgements", "Those who made this work possible.", [["Thanks", "A sentence of thanks."]]],
    news: ["News and updates", "News and updates", "What is new in the project.", [["A first piece of news", "Its date, and a sentence on it."]]],
    faq: ["Questions readers often ask", "Questions", "Short answers to the questions readers ask most.", [["A first question?", "Its answer."], ["A second question?", "Its answer."]]]
  };
  function blockHtml(k) { var b = BLOCKS[k]; return '<section class="band op-sec"><div class="wrap"><div class="head"><div><span class="caps">' + esc(b[1]) + "</span><h2>" + esc(b[0]) + "</h2></div><p>" + esc(b[2]) + '</p></div><div class="grid">' +
    b[3].map(function (c) { return '<article class="card"><h3>' + esc(c[0]) + "</h3><p>" + esc(c[1]) + "</p></article>"; }).join("") + "</div></div></section>"; }
  function add(k, e) {
    if (k === "picture") { A.pick = "picture"; paintPane(); return; }
    var n = NEW[k]; if (!n) return;
    if (k === "section") { var s = e.closest("section[data-op]"); insertHTML(n[1], s && s !== hall ? s : e, "after", "Added"); return; }
    insertHTML(n[1], e, "after", "Added");
  }

  /* ---------- the panes ---------- */
  var M = { text: "", warn: false };
  function msg(t, warn) { M.text = t; M.warn = !!warn; var m = body.querySelector(".ops-msg"); if (m) { m.textContent = t; m.className = "ops-msg" + (warn ? " warn" : ""); } }
  function head(n) { for (var i = 0; i < ROOMS.length; i++) if (ROOMS[i][0] === n) return '<div class="ops-kick">' + esc(vName(LAYER.version())) + '</div><h3 class="ops-h">' + ROOMS[i][1] + '</h3><p class="ops-sub">' + ROOMS[i][2] + "</p>"; return ""; }
  function mbox() { return '<p class="ops-msg' + (M.warn ? " warn" : "") + '">' + esc(M.text) + "</p>"; }
  function card(h, inner, note) { return '<div class="ops-card">' + (h ? "<h4>" + h + "</h4>" : "") + (note ? "<p>" + note + "</p>" : "") + inner + "</div>"; }
  /* the room shown is written on the studio, so that a room can wear its own look (the Outline and the Rooms are flat at rest) */
  function tab(n) { A.tab = n; A.pick = ""; box.setAttribute("data-room", n); [].forEach.call(box.querySelectorAll("[data-tab]"), function (b) { b.setAttribute("aria-selected", b.getAttribute("data-tab") === n ? "true" : "false"); }); paintPane(); body.scrollTop = 0; }
  function paintPane() {
    if (!A.open) return;
    var f = { edit: paintEdit, outline: paintOutline, versions: paintVersions, rooms: paintRooms, look: paintLook, page: paintPage, checks: paintChecks, log: paintLog, keep: paintKeep }[A.tab];
    if (f) f();
  }

  /* ---------- The Editor ---------- */
  function paintEdit() {
    var e = chosen();
    if (A.pick === "picture") {
      body.innerHTML = head("edit") + mbox() + card("Add a picture after the chosen part",
        '<label class="ops-field"><span>The Day picture</span><input type="file" accept="image/*" id="opPicDay"></label>' +
        '<label class="ops-field"><span>The Night picture</span><input type="file" accept="image/*" id="opPicNight"></label>' +
        '<label class="ops-check"><input type="checkbox" id="opPicOne">One picture for Day and Night, as I choose</label>' +
        '<label class="ops-field"><span>What it shows, for readers who cannot see it</span><input type="text" id="opPicAlt"></label>' +
        '<label class="ops-field"><span>A caption (it may stay empty)</span><input type="text" id="opPicCap"></label>' +
        '<div class="ops-row">' + K("pic-add", "Add the picture", "pri") + K("pic-cancel", "Cancel") + "</div>",
        "Your rule asks for a Day look and a Night look for every picture. Choose both, or say that one picture serves both.");
      return;
    }
    var h = head("edit") + mbox();
    if (!e) h += card("Choose a part", '<p class="ops-muted">Press any part of the page: a word, a paragraph, a card, a key or a whole section. Wider chooses the part around it.</p>' +
      '<p class="ops-muted">Then rewrite it, cut it, copy it and paste it elsewhere (in this version or another), duplicate it, move it, hide it in this version, or delete it.</p>' +
      '<p class="ops-muted">Keys: Command or Control with Z undoes, with C copies, with X cuts, with V pastes after, with D duplicates, and with S saves your changes to a file. Enter rewrites. Delete asks before it deletes.</p>');
    else {
      var ask = A.ask && A.ask.id && A.ask.id === A.selId ? '<div class="ops-ask"><p>Delete this ' + esc(kind(e).toLowerCase()) + "? Undo can bring it back.</p>" + '<div class="ops-row">' + K("del-yes", "Delete", "del") + K("del-no", "Keep it", "pri") + "</div></div>" : "";
      var inner = ask + '<div class="ops-chosen"><b>' + esc(kind(e)) + "</b>" + esc(snip(e, 110)) + "</div>" +
        '<div class="ops-row">' + (painted(e) ? "" : K("rewrite", "Rewrite", "pri")) + K("cut", "Cut") + K("copy", "Copy") + K("dup", "Duplicate") + K("hide", e.classList.contains("op-hid") ? "Show" : "Hide") + K("del", "Delete", "del") + "</div>" +
        '<div class="ops-row">' + K("paste-before", "Paste before") + K("paste-after", "Paste after") + K("paste-inside", "Paste inside") + "</div>" +
        '<div class="ops-row">' + K("up", "Move up") + K("down", "Move down") + K("wider", "Wider") + K("narrower", "Narrower") + "</div>";
      var link = e.closest("a") || (e.querySelector && e.querySelector("a"));
      if (link && link.hasAttribute("data-op")) inner += '<label class="ops-field"><span>Where the link goes</span><input type="url" id="opHref" value="' + esc(link.getAttribute("href") || "") + '"></label><div class="ops-row">' + K("href", "Use this address") + "</div>";
      h += card("The chosen part", inner);
      h += card("Add after it", '<div class="ops-row">' + Object.keys(NEW).map(function (k) { return K("add-" + k, NEW[k][0]); }).join("") + K("add-picture", "Picture") + "</div>" +
        '<label class="ops-field"><span>A prepared section</span><select id="opBlock">' + Object.keys(BLOCKS).map(function (k) { return '<option value="' + k + '">' + esc(BLOCKS[k][0]) + "</option>"; }).join("") + "</select></label>" +
        '<div class="ops-row">' + K("block", "Add this section") + "</div>", "Each comes in the page's own dress. A prepared section holds lines that say what belongs there, for you to write.");
    }
    if (A.clip) h += '<p class="ops-muted">Ready to paste: ' + esc(A.clipWhat.toLowerCase()) + ". It waits while you move between versions.</p>";
    body.innerHTML = h;
  }
  function shrink(file, cb) {
    var fr = new FileReader();
    fr.onload = function () { var src = fr.result, im = new Image();
      im.onload = function () { var s = Math.min(1, 1600 / Math.max(im.naturalWidth, im.naturalHeight)); if (s === 1 && file.size < 450000) { cb(src); return; }
        var c = document.createElement("canvas"); c.width = Math.round(im.naturalWidth * s); c.height = Math.round(im.naturalHeight * s); c.getContext("2d").drawImage(im, 0, 0, c.width, c.height);
        var out = c.toDataURL("image/webp", .86); if (out.indexOf("data:image/webp") !== 0) out = c.toDataURL("image/jpeg", .86); cb(out); };
      im.onerror = function () { cb(null); }; im.src = src; };
    fr.onerror = function () { cb(null); }; fr.readAsDataURL(file);
  }
  function addPicture() {
    var e = chosen(), d = $("opPicDay").files[0], n = $("opPicNight").files[0], one = $("opPicOne").checked, alt = $("opPicAlt").value.trim(), cap = $("opPicCap").value.trim();
    if (!e) { msg("Press a part of the page first.", true); return; }
    if (!d) { msg("Choose the Day picture.", true); return; }
    if (!n && !one) { msg("Choose the Night picture too, or say that one picture serves both.", true); return; }
    msg("Preparing the picture\u2026");
    shrink(d, function (ds) { if (!ds) { msg("That picture could not be read.", true); return; }
      var fin = function (ns) { var html = '<figure class="op-fig' + (ns ? "" : " one") + '"><img class="op-day" src="' + ds + '" alt="' + esc(alt) + '">' + (ns ? '<img class="op-night" src="' + ns + '" alt="' + esc(alt) + '">' : "") + (cap ? "<figcaption>" + esc(cap) + "</figcaption>" : "") + "</figure>";
        A.pick = ""; insertHTML(html, e, "after", "Added"); paintPane(); msg(LAYER.full() ? "The picture is too large for this device's store. Export your changes, or choose a smaller picture." : "The picture is in place.", LAYER.full()); };
      if (n && !one) shrink(n, function (ns) { if (!ns) { msg("The Night picture could not be read.", true); return; } fin(ns); }); else fin(null); });
  }

  /* ---------- Outline ---------- */
  var BLOCK = "h1,h2,h3,h4,p,ul,ol,blockquote,figure,article,table,.card,.caps,.grid,.stage,.devices,.op-fig,.op-welcome,.title-line,.keys,.key";
  function blocks(sec) { var out = [];
    [].forEach.call(sec.querySelectorAll("[data-op]"), function (x) { if (!x.matches(BLOCK) || (x.closest(PAINTED) !== null && !x.matches(PAINTED))) return;
      for (var i = 0; i < out.length; i++) if (out[i].contains(x)) return; out.push(x); });
    return out; }
  function eyeKey(e) { var off = e.classList.contains("op-hid"); return '<button type="button" class="mv" data-eye="' + opOf(e) + '" aria-label="' + (off ? "Show it in this version" : "Hide it in this version") + '" title="' + (off ? "Hidden in this version: show it" : "Hide it in this version") + '">' + svg(off ? IC.shut : IC.eye) + "</button>"; }
  function paintOutline() {
    var rows = [];
    [].forEach.call(hall.children, function (sec) { if (!sec.hasAttribute("data-op")) return;
      rows.push({ e: sec, cls: "sec" }); blocks(sec).forEach(function (b) { rows.push({ e: b, cls: "blk" }); }); });
    if (SURF.foot) { var ft = SURF.foot.querySelector("[data-op]"); if (ft) rows.push({ e: ft, cls: "sec", label: "Footer" }); }
    body.innerHTML = head("outline") + mbox() + '<ul class="ops-outline">' + rows.map(function (r) {
      var id = opOf(r.e), off = r.e.classList.contains("op-hid") || r.e.classList.contains("op-hid-app");
      return '<li class="' + r.cls + (id === A.selId ? " on" : "") + (off ? " off" : "") + '" draggable="true" data-id="' + id + '"><span class="kd">' + esc(r.label || kind(r.e)) + '</span><span class="tx">' + esc(snip(r.e, 70) || "\u00a0") +
        "</span>" + eyeKey(r.e) + '<button type="button" class="mv" data-mv="up" aria-label="Move up">\u2191</button><button type="button" class="mv" data-mv="down" aria-label="Move down">\u2193</button></li>'; }).join("") + "</ul>";
  }
  box.addEventListener("dragstart", function (e) { var li = e.target.closest && e.target.closest(".ops-outline li[data-id]"); if (!li) return; A.drag = li.getAttribute("data-id"); try { e.dataTransfer.setData("text/plain", A.drag); e.dataTransfer.effectAllowed = "move"; } catch (x) {} });
  box.addEventListener("dragover", function (e) { var li = e.target.closest && e.target.closest(".ops-outline li[data-id]"); if (!li || !A.drag) return; e.preventDefault();
    var r = li.getBoundingClientRect(), after = e.clientY > r.top + r.height / 2;
    [].forEach.call(box.querySelectorAll(".drop-before,.drop-after"), function (x) { x.classList.remove("drop-before", "drop-after"); }); li.classList.add(after ? "drop-after" : "drop-before"); });
  box.addEventListener("drop", function (e) { var li = e.target.closest && e.target.closest(".ops-outline li[data-id]"); if (!li || !A.drag) return; e.preventDefault();
    var after = li.classList.contains("drop-after"), to = li.getAttribute("data-id"), from = A.drag; A.drag = "";
    if (to === from) { paintOutline(); return; }
    var fe = LAYER.find(from), te = LAYER.find(to); if (!fe || !te || fe.contains(te)) { msg("A part cannot go inside itself.", true); paintOutline(); return; }
    step({ t: "move", el: from, ref: to, pos: after ? "after" : "before", what: what("Moved", fe) }); });
  box.addEventListener("dragend", function () { A.drag = ""; [].forEach.call(box.querySelectorAll(".drop-before,.drop-after"), function (x) { x.classList.remove("drop-before", "drop-after"); }); });

  /* ---------- Versions ---------- */
  function paintVersions() {
    var cur0 = LAYER.version(), vs = vList(), h = head("versions") + mbox();
    var rows = [{ id: "", name: "Main version", reader: "", note: "The page readers see at your site's own address." }].concat(vs);
    h += card("Your versions", '<ul class="ops-vers">' + rows.map(function (v) {
      var meta = v.id ? [readerName(v.reader), v.lock && v.lock.on ? "locked with a passphrase" : "open to anyone with its address", v.expires ? "until " + day(v.expires) : ""].filter(Boolean).join(" \u00b7 ") : v.note;
      var nm = A.renaming === v.id && v.id ? '<label class="ops-field"><span>Its new name</span><input type="text" id="opRename" value="' + esc(v.name) + '"></label><div class="ops-row">' + K("vren-ok:" + v.id, "Keep this name", "pri") + K("vren-no", "Cancel") + "</div>"
        : '<span class="vn">' + esc(v.name) + "</span>" + (v.id === cur0 ? '<span class="now">Editing now</span>' : "");
      var ask = A.ask && A.ask.v === v.id && v.id ? '<div class="ops-ask"><p>Delete the version \u201c' + esc(v.name) + "\u201d and all its changes? This cannot be undone. Export all first if you may want it again.</p>" +
        '<div class="ops-row">' + K("vdel-yes:" + v.id, "Delete it", "del") + K("vdel-no", "Keep it", "pri") + "</div></div>" : "";
      return "<li>" + nm + '<span class="vm">' + esc(meta) + "</span>" + ask + '<div class="ops-row">' + (v.id === cur0 ? "" : K("vuse:" + v.id, "Edit it", "pri")) +
        (v.id ? K("vren:" + v.id, "Rename") + K("vdup:" + v.id, "Duplicate") + K("vdel:" + v.id, "Delete", "del") : K("vdup:", "Duplicate")) + "</div></li>"; }).join("") + "</ul>");
    h += card("A new version", '<label class="ops-field"><span>Its name, for you</span><input type="text" id="opVName" placeholder="For example: Admissions, winter round"></label>' +
      '<label class="ops-field"><span>Its reader</span><select id="opVReader">' + READERS.map(function (r) { return '<option value="' + r[0] + '">' + esc(r[1]) + "</option>"; }).join("") + "</select></label>" +
      '<label class="ops-field"><span>It begins from</span><select id="opVFrom"><option value="outline">A prepared outline for this reader</option><option value="main">Your main version as it stands</option><option value="built">The page as built, with no changes</option>' +
      vs.map(function (v) { return '<option value="copy:' + esc(v.id) + '">A copy of \u201c' + esc(v.name) + "\u201d</option>"; }).join("") + "</select></label>" +
      '<div class="ops-row">' + K("vnew", "Make the version", "pri") + "</div>", "You choose each time how it begins. A prepared outline orders the sections for that reader, and adds a welcome line and prepared sections for you to rewrite.");
    if (cur0) {
      var v = vGet(cur0) || {}, lk = v.lock || { on: true };
      h += card("This version: \u201c" + esc(v.name) + "\u201d",
        '<label class="ops-field"><span>Its reader</span><select id="opVReader2">' + READERS.map(function (r) { return '<option value="' + r[0] + '"' + (r[0] === v.reader ? " selected" : "") + ">" + esc(r[1]) + "</option>"; }).join("") + "</select></label>" +
        '<label class="ops-field"><span>The end of its address</span><input type="text" id="opVAddr" value="' + esc(v.address || "") + '"></label>' +
        '<label class="ops-check"><input type="checkbox" id="opVLock"' + (lk.on ? " checked" : "") + '>Lock it with a passphrase</label>' +
        '<label class="ops-field"><span>Its passphrase (kept on this device; readers need it to open the page)</span><input type="password" id="opVPass" value="' + esc(v.pass || "") + '" autocomplete="new-password"></label>' +
        '<label class="ops-field"><span>It disappears after (leave empty to keep it)</span><input type="date" id="opVExp" value="' + esc(v.expires || "") + '"></label>' +
        '<div class="ops-row">' + K("vlockview", "See the lock as a reader will") + "</div>",
        "Each reader sees only their own version, at its own address. A version that names a programme, a panel or a person is locked unless you say otherwise.");
    }
    h += card("Between versions", '<p class="ops-muted">To copy a part from one version into another: copy or cut it, press Edit it on the other version, choose a place, and paste.</p>' +
      '<p class="ops-muted">When you change your main version, the studio asks whether to make the same change in your other versions.</p>');
    body.innerHTML = h;
  }
  /* a prepared outline is made from the page as built, whatever version is open */
  function outlineSteps(k) {
    var o = OUTLINES[k] || OUTLINES.other, out = [], ids = {}, tp0 = document.createElement("template");
    tp0.innerHTML = LAYER.pristine("hall") || "";
    [].forEach.call(tp0.content.children, function (s) { if (s.id && s.hasAttribute("data-op")) ids[s.id] = s.getAttribute("data-op"); });
    if (o.order) { var prev = ""; o.order.forEach(function (sn) { var me = ids[sn]; if (!me) return; if (prev) out.push({ t: "move", el: me, ref: prev, pos: "after", what: "Put the section \u201c" + sn + "\u201d in its place", id: sid() }); prev = me; }); }
    (o.hide || []).forEach(function (sn) { if (ids[sn]) out.push({ t: "hide", el: ids[sn], on: true, what: "Hid the section \u201c" + sn + "\u201d in this version", id: sid() }); });
    var capsEl = tp0.content.querySelector("#question .caps[data-op]");
    if (o.welcome && capsEl) { var tp = named('<p class="op-welcome">' + esc(o.welcome) + "</p>"); out.push({ t: "ins", ref: opOf(capsEl), pos: "before", html: tp.innerHTML, what: "Added a welcome line for the reader", id: sid() }); }
    var last = ids.sources || ids.demonstrations;
    (o.blocks || []).forEach(function (bk) { if (!BLOCKS[bk] || !last) return; var tp2 = named(blockHtml(bk)), f = tp2.content.firstElementChild; f.id = "s-" + fresh();
      out.push({ t: "ins", ref: last, pos: "before", html: tp2.innerHTML, what: "Added the prepared section \u201c" + BLOCKS[bk][0] + "\u201d", id: sid() }); });
    var stamp = new Date().toISOString(); out.forEach(function (s) { s.when = stamp; });
    return out;
  }
  function copySteps(list) { return list.map(function (o) { var c = JSON.parse(JSON.stringify(o)); c.id = sid(); return c; }); }
  function newVersion() {
    var name = ($("opVName").value || "").trim(), reader = $("opVReader").value, from = $("opVFrom").value;
    if (!name) { msg("Give the version a name first: it is for you, and readers do not see it.", true); return; }
    var id = "v" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), list = [];
    if (from === "outline") list = outlineSteps(reader);
    else if (from === "main") list = copySteps(LAYER.stepsOf(""));
    else if (from.indexOf("copy:") === 0) list = copySteps(LAYER.stepsOf(from.slice(5)));
    var vs = vList(); vs.push({ id: id, name: name, reader: reader, from: from, created: new Date().toISOString(), address: slug(name) + "-" + Math.random().toString(36).slice(2, 6), lock: { on: reader !== "public" }, pass: "", expires: "" });
    if (!vSave(vs) || !LAYER.setList(id, list)) { msg("This device's store is full: export your changes first.", true); return; }
    A.selId = ""; A.prop = null; paintProp(); LAYER.use(id); kept(false);
    msg("The version \u201c" + name + "\u201d is made, and you are editing it now." + (from === "outline" ? " Its sections are ordered for its reader, with a welcome line and prepared sections to rewrite." : ""));
  }
  function useVersion(id) { if (A.editId) stopEdit(true); A.selId = ""; A.ask = null; A.prop = null; paintProp(); LAYER.use(id); kept(false); msg("You are editing \u201c" + vName(id) + "\u201d."); }
  /* how a reader meets a locked version: the page's own paper, a raised card and the project's shield (Day and Night follow the page) */
  function lockView() {
    var v = vGet(LAYER.version()); if (!v) return; var lk = $("opLock");
    if (!lk) { lk = el("div"); lk.id = "opLock"; lk.setAttribute("role", "dialog"); lk.setAttribute("aria-modal", "true"); lk.setAttribute("aria-label", "A locked version"); document.body.appendChild(lk); }
    var seal = ($("oplSeal") || {}).src || "";
    lk.innerHTML = '<div class="card">' + (seal ? '<img src="' + esc(seal) + '" alt="">' : "") + "<h2>A page kept for its readers</h2><p>Write the passphrase you were given to open it.</p>" +
      '<input type="password" id="opLockIn" aria-label="Passphrase" autocomplete="off"><div class="why" id="opLockWhy"></div><div class="keys"><button type="button" class="key pri" id="opLockGo">Open</button></div>' +
      '<p class="note">This is how the lock will look. The page itself is locked when the version is published.</p><div class="keys"><button type="button" class="key" id="opLockOut">Back to the studio</button></div></div>';
    lk.hidden = false; setTimeout(function () { try { $("opLockIn").focus(); } catch (e) {} }, 30);
    $("opLockGo").onclick = function () { tick(); var ok = !!v.pass && ($("opLockIn").value || "") === v.pass; $("opLockWhy").textContent = ok ? "Opened." : (v.pass ? "That passphrase does not open this page." : "This version has no passphrase yet: write one in the studio.");
      if (ok) setTimeout(function () { lk.hidden = true; }, 500); };
    $("opLockOut").onclick = function () { tick(); lk.hidden = true; };
  }

  /* ---------- Rooms ---------- */
  var ROOMF = [["name", "Name", 0], ["line", "The line under its name", 0], ["about", "About the app", 1], ["tries", "Try this (one per line)", 1], ["runs", "Where it runs", 0], ["date", "Its date", 0]];
  var WORDF = [["tour", "The tour key"], ["alone", "The key that opens it alone"], ["tryH", "The heading of the list"], ["runs", "The words before where it runs"], ["thisDemo", "The words before the build"]];
  function sealState() { var order = (SEAL_ORDER || []).filter(function (k) { return ORBIT.indexOf(k) >= 0; }); ORBIT.forEach(function (k) { if (order.indexOf(k) < 0) order.push(k); });
    return { order: order, hide: Object.keys(HIDDEN_APPS) }; }
  function paintRooms() {
    var list = APPS.filter(function (a) { return a.variants.length; }); if (!A.roomK || !BYK[A.roomK]) A.roomK = list.length ? list[0].k : "";
    var a = BYK[A.roomK], L = A.roomL, h = head("rooms") + mbox(), ss = sealState();
    h += card("Which apps this version shows, and in what order", '<ul class="ops-outline">' + ss.order.map(function (k, i) { var off = ss.hide.indexOf(k) >= 0;
      return '<li class="' + (off ? "off" : "") + '"><span class="tx">' + esc(NAMES[k] || k) + '</span><button type="button" class="mv" data-seal-eye="' + k + '" aria-label="' + (off ? "Show " : "Hide ") + esc(NAMES[k] || k) + '">' + svg(off ? IC.shut : IC.eye) + "</button>" +
        '<button type="button" class="mv" data-seal-mv="' + k + ':-1" aria-label="Earlier"' + (i ? "" : " disabled") + '>\u2191</button><button type="button" class="mv" data-seal-mv="' + k + ':1" aria-label="Later"' + (i < ss.order.length - 1 ? "" : " disabled") + ">\u2193</button></li>"; }).join("") + "</ul>",
      "A hidden app leaves this version with its seal, its card and its room. The order is the order of the seals around the crest.");
    h += '<div class="ops-seg" role="group" aria-label="The app">' + list.map(function (x) { return '<button type="button" data-room-k="' + x.k + '" aria-pressed="' + (x.k === A.roomK) + '">' + esc(x.name.en) + "</button>"; }).join("") + "</div> " +
      '<div class="ops-seg" role="group" aria-label="Language"><button type="button" data-room-l="en" aria-pressed="' + (L === "en") + '">English</button><button type="button" data-room-l="fr" aria-pressed="' + (L === "fr") + '">Fran\u00e7ais</button></div>';
    if (!a) { body.innerHTML = h + '<p class="ops-muted">This build carries no rooms.</p>'; return; }
    var inner = "";
    ROOMF.forEach(function (f) { var v = f[0] === "date" ? a.date : (a[f[0]] && a[f[0]][L]); if (f[0] === "tries") v = (v || []).join("\n");
      inner += '<label class="ops-field"><span>' + f[1] + "</span>" + (f[2] ? '<textarea data-room-f="' + f[0] + '">' + esc(v) + "</textarea>" : '<input type="text" data-room-f="' + f[0] + '" value="' + esc(v) + '">') + "</label>"; });
    inner += '<div class="ops-field"><span>The screen it opens at</span><div class="ops-seg" role="group" aria-label="The screen it opens at">' + [["computer", "Computer"], ["tablet", "Tablet"], ["phone", "Phone"]].map(function (s) {
      return '<button type="button" data-screen="' + s[0] + '" aria-pressed="' + ((a.screen || "computer") === s[0]) + '">' + s[1] + "</button>"; }).join("") + "</div></div>";
    if (a.variants.length > 1) {
      inner += '<label class="ops-field"><span>The edition it opens on in this version</span><select id="opEd">' + a.variants.map(function (v, i) { return '<option value="' + i + '"' + ((EDITION_OF[a.k] | 0) === i ? " selected" : "") + ">" + esc(v.label ? v.label.en : "Edition " + (i + 1)) + "</option>"; }).join("") + "</select></label>" +
        '<label class="ops-check"><input type="checkbox" id="opEdOnly"' + (EDITION_ONLY[a.k] ? " checked" : "") + ">Show that edition only</label>";
      a.variants.forEach(function (v, i) { inner += '<label class="ops-field"><span>The name of edition ' + (i + 1) + '</span><input type="text" data-room-label="' + i + '" value="' + esc(v.label ? v.label[L] : "") + '"></label>'; });
    }
    h += card(esc(a.name.en) + "\u2019s room", inner + '<div class="ops-row">' + K("room-open", "Open this room") + "</div>", "A change is kept when you leave its field.");
    var w = ""; WORDF.forEach(function (f) { w += '<label class="ops-field"><span>' + f[1] + '</span><input type="text" data-word="' + f[0] + '" value="' + esc(W[L][f[0]]) + '"></label>'; });
    h += card("The words of every room", w);
    body.innerHTML = h;
  }

  /* ---------- Look ---------- */
  var COLOURS = [["accent", "Words and marks", "#5b36a3", "#c7abf4"], ["keys", "The main keys", "#6a3fb5", "#7a56c8"], ["gold", "Gold", "#94702a", "#dcbb70"], ["paper", "The ground", "#f8f5ef", "#12101a"]];
  var READY = { Ingenium: { accent: ["#5b36a3", "#c7abf4"], keys: ["#6a3fb5", "#7a56c8"], gold: ["#94702a", "#dcbb70"], paper: ["#f8f5ef", "#12101a"] },
    Clavis: { accent: ["#1c1a17", "#d9b866"], keys: ["#1c1a17", "#b8963f"], gold: ["#8a6526", "#d9b866"], paper: ["#fbf7ee", "#141417"] },
    "Carpe Diem": { accent: ["#1b5a7a", "#8cc8e6"], keys: ["#2f7aa0", "#1f5f80"], gold: ["#9a7426", "#f0d48e"], paper: ["#f4f8fb", "#0d1c26"] },
    Phaistos: { accent: ["#14284a", "#9fb8e6"], keys: ["#1f3d6e", "#2a4a80"], gold: ["#9a7426", "#e8cf8c"], paper: ["#eef3fa", "#0b1424"] },
    Inkwell: { accent: ["#24607d", "#8ec6e0"], keys: ["#24607d", "#174459"], gold: ["#9a7426", "#f0d48e"], paper: ["#f2f6f8", "#0a1a24"] },
    "The Forge": { accent: ["#7a5a22", "#e2c27a"], keys: ["#8a6526", "#6b5124"], gold: ["#94702a", "#e2c27a"], paper: ["#fbf5e6", "#17140e"] } };
  var GROUNDS = [["As made", null], ["White", ["#ffffff", "#0f0d14"]], ["Lilac", ["#f4eff9", "#151120"]], ["Wisteria", ["#ece5f7", "#181229"]], ["Parchment", ["#f6efe1", "#17130d"]], ["Mist", ["#eef2f6", "#0e131a"]]];
  var FONTL = ["Cormorant", "Gelasio", "Cinzel", "Georgia", "Palatino", "Baskerville", "Plain"];
  function lk(key, i, dflt) { var v = LAYER.look()[key]; if (v && typeof v === "object") return (i ? v.night : v.day) || dflt; return v || dflt; }
  function hx(c) { c = String(c || "").replace("#", ""); if (c.length === 3) c = c.replace(/(.)/g, "$1$1"); var n = parseInt(c, 16) || 0; return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
  function toHex(r) { return "#" + r.map(function (x) { x = Math.max(0, Math.min(255, Math.round(x))); return ("0" + x.toString(16)).slice(-2); }).join(""); }
  function mixc(c, w, t) { var a = hx(c), b = hx(w); return toHex([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]); }
  function hsl(c) { var r = hx(c).map(function (x) { return x / 255; }), mx = Math.max(r[0], r[1], r[2]), mn = Math.min(r[0], r[1], r[2]), l = (mx + mn) / 2, h = 0, s = 0, d = mx - mn;
    if (d) { s = l > .5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r[0] ? (r[1] - r[2]) / d + (r[1] < r[2] ? 6 : 0) : mx === r[1] ? (r[2] - r[0]) / d + 2 : (r[0] - r[1]) / d + 4; h /= 6; } return [h, s, l]; }
  function fromHsl(h, s, l) { function f(p, q, t) { if (t < 0) t += 1; if (t > 1) t -= 1; return t < 1 / 6 ? p + (q - p) * 6 * t : t < .5 ? q : t < 2 / 3 ? p + (q - p) * (2 / 3 - t) * 6 : p; }
    if (!s) return toHex([l * 255, l * 255, l * 255]); var q = l < .5 ? l * (1 + s) : l + s - l * s, p = 2 * l - q; return toHex([f(p, q, h + 1 / 3) * 255, f(p, q, h) * 255, f(p, q, h - 1 / 3) * 255]); }
  /* her answer G2: she sets a colour for Day, and the studio proposes its Night colour for her to check: the ground turns to a deep
     shade of the same hue; words and marks, gold and the keys turn lighter, so that they stand clear of the night ground */
  function propose(key, dayC) { if (key === "paper") { var c = hsl(dayC); return fromHsl(c[0], Math.min(c[1], .32), .075); }
    if (key === "accent") return mixc(dayC, "#ffffff", .55); if (key === "gold") return mixc(dayC, "#ffffff", .38); return mixc(dayC, "#ffffff", .12); }
  function paintLook() {
    var L = LAYER.look(), h = head("look") + mbox();
    h += card("Ready looks from your apps", '<div class="ops-row">' + Object.keys(READY).map(function (n) { var r = READY[n]; return '<button type="button" class="ops-sw" data-a="ready:' + esc(n) + '"><i style="background:' + r.keys[0] + '"></i>' + esc(n) + "</button>"; }).join("") +
      K("ready:*", "The look as made") + "</div>", "Each gives a Day look and a Night look. Your signature lift stays on every card and key.");
    h += card("Colours", '<div class="ops-colours"><span></span><span class="hd">Day</span><span class="hd">Night</span>' +
      COLOURS.map(function (c) { var v = L[c[0]]; return "<span>" + c[1] + '</span><input type="color" data-look="' + c[0] + '" data-i="0" value="' + lk(c[0], 0, c[2]) + '" aria-label="' + c[1] + ' by Day"><input type="color" data-look="' + c[0] + '" data-i="1" value="' + lk(c[0], 1, c[3]) + '" aria-label="' + c[1] + ' by Night">' +
        (v && v.proposed ? '<span class="prop">The Night colour was proposed from your Day colour. Check it, and change it if you wish.</span>' : ""); }).join("") + "</div>",
      "Set a colour by Day, and the studio proposes its Night colour for you to check.");
    h += card("The ground", '<div class="ops-row">' + GROUNDS.map(function (g) { return '<button type="button" class="ops-sw" data-ground="' + esc(g[0]) + '"><i style="background:' + (g[1] ? g[1][0] : "#f8f5ef") + '"></i>' + esc(g[0]) + "</button>"; }).join("") + "</div>", "Each ground has its own Day and Night colour.");
    h += card("Fonts", [["headFont", "Headings", "Cormorant"], ["textFont", "Text", "Gelasio"], ["capsFont", "Capitals", "Cinzel"]].map(function (f) {
      return '<label class="ops-field"><span>' + f[1] + '</span><select data-look="' + f[0] + '">' + FONTL.map(function (n) { return "<option" + ((L[f[0]] || f[2]) === n ? " selected" : "") + ">" + n + "</option>"; }).join("") + "</select></label>"; }).join(""));
    function seg(key, opts) { return '<div class="ops-seg" role="group">' + opts.map(function (d) { return '<button type="button" data-lseg="' + key + ":" + d[0] + '" aria-pressed="' + ((L[key] || "") === d[0]) + '">' + d[1] + "</button>"; }).join("") + "</div>"; }
    h += card("Size, spacing, corners and depth",
      '<label class="ops-field"><span>The size of the words: <b id="opSizeV">' + Math.round((+L.size || 1) * 100) + '%</b></span><input type="range" min="90" max="125" step="5" data-look="size" value="' + Math.round((+L.size || 1) * 100) + '"></label>' +
      '<div class="ops-field"><span>Spacing between sections</span>' + seg("space", [["compact", "Closer"], ["", "As made"], ["airy", "Airier"]]) + "</div>" +
      '<div class="ops-field"><span>Corners of the cards</span>' + seg("round", [["sharper", "Sharper"], ["", "As made"], ["rounder", "Rounder"]]) + "</div>" +
      '<div class="ops-field"><span>Depth of the raised cards and keys</span>' + seg("depth", [["quiet", "Quiet"], ["", "As made"], ["deep", "Deep"]]) + "</div>");
    body.innerHTML = h;
  }
  function lookChange(t) {
    var key = t.getAttribute("data-look");
    if (t.type === "color") { var i = +t.getAttribute("data-i"), c = COLOURS.filter(function (x) { return x[0] === key; })[0];
      var v = { day: lk(key, 0, c[2]), night: lk(key, 1, c[3]) };
      if (i) { v.night = t.value; step({ t: "look", key: key, value: v, what: "Changed " + c[1].toLowerCase() + " by Night" }); }
      else { v.day = t.value; v.night = propose(key, t.value); v.proposed = true; step({ t: "look", key: key, value: v, what: "Changed " + c[1].toLowerCase() + " by Day, with a proposed Night colour" }); msg("Your Day colour is in place. Its proposed Night colour is beside it: check it by Night, and change it if you wish."); }
      return; }
    if (key === "size") { step({ t: "look", key: "size", value: (+t.value || 100) / 100, what: "Changed the size of the words to " + t.value + "%" }); return; }
    step({ t: "look", key: key, value: t.value, what: "Changed a font to " + t.value });
  }

  /* ---------- Page ---------- */
  function welcomeEl() { return hall.querySelector(".op-welcome[data-op]"); }
  function paintPage() {
    var w = welcomeEl(), md = document.querySelector('meta[name="description"]'), ll = $("oplLine");
    body.innerHTML = head("page") + mbox() +
      card("Words outside the page", '<label class="ops-field"><span>The title in the browser tab</span><input type="text" data-meta="title" value="' + esc(META.title || "The Offline Project") + '"></label>' +
        '<label class="ops-field"><span>The description in search results and link previews</span><textarea data-meta="description">' + esc(META.description || (md ? md.getAttribute("data-op0") || md.getAttribute("content") : "")) + "</textarea></label>" +
        '<label class="ops-field"><span>The words on the loading page</span><input type="text" data-meta="loading" value="' + esc(META.loading || (ll ? ll.getAttribute("data-op0") || ll.textContent : "")) + '"></label>',
        "Each version keeps its own. They are written into the page when it is saved or published.") +
      card("A welcome line", '<label class="ops-field"><span>Addressed to this version\u2019s reader, at the top of the page (leave it empty for none)</span><input type="text" id="opWelcome" value="' + esc(w ? snip(w, 400) : "") + '"></label>',
        "It sits above the opening line, in the page's own dress.");
  }
  function setWelcome(v) {
    var w = welcomeEl(); v = String(v || "").trim();
    if (w && !v) { step({ t: "del", el: opOf(w), what: "Took away the welcome line" }); return; }
    if (w && v !== snip(w, 400)) { step({ t: "html", el: opOf(w), html: esc(v), what: "Rewrote the welcome line" }); return; }
    if (!w && v) { var q = $("question"), c = q && q.querySelector(".caps[data-op]"); if (!c) { msg("The page has no place for a welcome line.", true); return; }
      var tp = named('<p class="op-welcome">' + esc(v) + "</p>"); step({ t: "ins", ref: opOf(c), pos: "before", html: tp.innerHTML, what: "Added a welcome line" }); }
  }

  /* ---------- Checks (her answer H7) ---------- */
  var US = [["color", "colour"], ["colors", "colours"], ["behavior", "behaviour"], ["favor", "favour"], ["favorite", "favourite"], ["honor", "honour"], ["labor", "labour"], ["neighbor", "neighbour"],
    ["humor", "humour"], ["center", "centre"], ["centers", "centres"], ["theater", "theatre"], ["analyze", "analyse"], ["analyzed", "analysed"], ["catalog", "catalogue"], ["defense", "defence"], ["offense", "offence"],
    ["traveled", "travelled"], ["traveling", "travelling"], ["modeling", "modelling"], ["modeled", "modelled"], ["labeled", "labelled"], ["canceled", "cancelled"], ["gray", "grey"], ["enrollment", "enrolment"],
    ["fulfill", "fulfil"], ["skillful", "skilful"], ["toward", "towards"], ["math", "maths"], ["program", "programme (unless it is a computer program)"], ["organize", "organise"], ["organization", "organisation"],
    ["recognize", "recognise"], ["realize", "realise"], ["emphasize", "emphasise"], ["summarize", "summarise"], ["prioritize", "prioritise"], ["characterize", "characterise"], ["minimize", "minimise"], ["apologize", "apologise"]];
  var CHK = null;
  function liveBlocks() { var out = []; [].forEach.call(hall.querySelectorAll("p,li,h1,h2,h3,h4,blockquote,td,th,figcaption,.caps,.title-line"), function (x) {
    if (!x.hasAttribute("data-op") || x.closest(".op-hid,.op-hid-app") || x.closest(PAINTED) || x.closest("ol.op-notes")) return; if (x.querySelector("p,li")) return; out.push(x); }); return out; }
  function words(s) { var m = String(s).match(/[A-Za-z\u00c0-\u024f0-9][\w\u00c0-\u024f'\u2019-]*/g); return m ? m.length : 0; }
  function runChecks() {
    if (hall.hidden) { go(""); setTimeout(runChecks, 80); return; }
    var r = { secs: [], total: 0, dash: [], long: [], spell: [], links: [], ext: 0 }, lb = liveBlocks();
    [].forEach.call(hall.children, function (s) { if (!s.hasAttribute("data-op") || s.classList.contains("op-hid")) return; var n = 0;
      lb.forEach(function (b) { if (s.contains(b)) n += words(textOf(b)); }); r.secs.push([snip(s.querySelector("h1,h2") || s, 40), n]); r.total += n; });
    lb.forEach(function (b) { var tx = textOf(b).replace(/\s+/g, " ").trim(); if (!tx) return;
      /* a span of numbers, such as pages 56 to 64 in a reference, is not a dash in the writing */
      if (/[\u2012\u2013\u2014\u2015]|\s-\s|--/.test(tx.replace(/(\d)\s?[\u2012\u2013]\s?(\d)/g, "$1$2"))) r.dash.push([opOf(b), tx]);
      tx.split(/(?:[.!?]["\u201d\u2019)]?)\s+/).forEach(function (sn) { if (words(sn) > 28) r.long.push([opOf(b), sn]); });
      US.forEach(function (u) { var re = new RegExp("\\b" + u[0] + "\\b", "i"); if (re.test(tx)) r.spell.push([opOf(b), u[0], u[1]]); }); });
    [hall, SURF.foot, SURF.nav].filter(Boolean).forEach(function (s) { [].forEach.call(s.querySelectorAll("a[href]"), function (a) { if (!a.hasAttribute("data-op") || a.closest(".op-hid,.op-hid-app")) return; var h = a.getAttribute("href") || "";
      if (/^https?:/i.test(h)) { r.ext++; return; } if (h.charAt(0) !== "#") return; var id = h.slice(1);
      if (!id) { r.links.push([opOf(a), snip(a, 40) || "A link", "goes nowhere yet"]); return; }
      if (id === "author" || BYSLUG[id] || document.getElementById(id)) return; r.links.push([opOf(a), snip(a, 40) || "A link", "points to #" + id + ", which is not on the page"]); }); });
    r.looks = bothLooks(); CHK = r; paintChecks();
  }
  function lum(c) { var m = String(c).match(/[\d.]+/g); if (!m) return null; var v = m.slice(0, 3).map(function (x) { x = +x / 255; return x <= .03928 ? x / 12.92 : Math.pow((x + .055) / 1.055, 2.4); }); return { l: .2126 * v[0] + .7152 * v[1] + .0722 * v[2], a: m[3] == null ? 1 : +m[3] }; }
  /* the colour behind a word: words over a picture or a gradient cannot be judged from colours alone, and are left to the eye */
  function bgOf(e) { for (var p = e; p && p.nodeType === 1; p = p.parentElement) { var cs = getComputedStyle(p); if (cs.backgroundImage && cs.backgroundImage !== "none") return null; var L = lum(cs.backgroundColor); if (L && L.a > .6) return L.l; } var b = lum(getComputedStyle(document.body).backgroundColor); return b ? b.l : 1; }
  function measure() { var bad = []; liveBlocks().forEach(function (b) { if (!b.getClientRects().length) return; var cs = getComputedStyle(b), f = lum(cs.color); if (!f || f.a < .5) return;
      var g = bgOf(b); if (g == null) return; var hi = Math.max(f.l, g), lo = Math.min(f.l, g), ratio = (hi + .05) / (lo + .05), fs = parseFloat(cs.fontSize), fw = cs.fontWeight === "bold" ? 700 : +cs.fontWeight;
      if (ratio < (fs >= 24 || (fs >= 18.6 && fw >= 600) ? 3 : 4.5)) bad.push([opOf(b), snip(b, 50), (Math.floor(ratio * 10) / 10).toFixed(1)]); }); return bad; }
  /* the page is read by Day and by Night in one moment: the other look is put on, read and taken off again before the screen is
     drawn, with every transition held still, so nothing flickers and the chosen look is not changed */
  function bothLooks() {
    var was = root.getAttribute("data-theme"), nt = night(), hold = document.createElement("style"), res = {};
    hold.textContent = "*,*::before,*::after{transition:none !important}"; document.head.appendChild(hold);
    try { res[nt ? "dark" : "light"] = measure(); root.setAttribute("data-theme", nt ? "light" : "dark"); res[nt ? "light" : "dark"] = measure(); }
    finally { if (was == null) root.removeAttribute("data-theme"); else root.setAttribute("data-theme", was); void getComputedStyle(document.body).color; document.head.removeChild(hold); }
    return res;
  }
  function hits(list, f) { return list.slice(0, 40).map(function (x) { return '<button type="button" class="ops-hit" data-show="' + esc(x[0]) + '">' + f(x) + "</button>"; }).join("") + (list.length > 40 ? '<p class="ops-muted">And ' + (list.length - 40) + " more.</p>" : ""); }
  function paintChecks() {
    var h = head("checks") + mbox() + '<div class="ops-row">' + K("run-checks", CHK ? "Check again" : "Run the checks", "pri") + "</div>";
    if (CHK) { var r = CHK, mins = Math.max(1, Math.round(r.total / 230));
      h += card("Words and reading time", '<table class="ops-tab">' + r.secs.map(function (s) { return "<tr><td>" + esc(s[0]) + '</td><td class="n">' + s[1] + "</td></tr>"; }).join("") +
        '<tr><td><b>The whole page</b></td><td class="n"><b>' + r.total + "</b></td></tr></table>" + '<p class="ops-muted">About ' + mins + (mins === 1 ? " minute" : " minutes") + " to read, at about 230 words a minute. Parts hidden in this version are not counted.</p>");
      h += card("Your writing rules", (r.dash.length ? "<p><em>Dashes</em></p>" + hits(r.dash, function (x) { return esc(x[1].slice(0, 120)); }) : '<p class="ops-good">No dashes.</p>') +
        (r.long.length ? "<p><em>Sentences over 28 words</em></p>" + hits(r.long, function (x) { return esc(x[1].slice(0, 140)) + " (" + words(x[1]) + " words)"; }) : '<p class="ops-good">Every sentence is 28 words or fewer.</p>'));
      h += card("British spelling", r.spell.length ? hits(r.spell, function (x) { return "<em>" + esc(x[1]) + "</em> could be <b>" + esc(x[2]) + "</b>"; }) : '<p class="ops-good">No American spellings found from the studio\u2019s list.</p>');
      h += card("Links", (r.links.length ? hits(r.links, function (x) { return esc(x[1]) + ": <em>" + esc(x[2]) + "</em>"; }) : '<p class="ops-good">Every link within the page finds its place.</p>') +
        '<p class="ops-muted">' + (r.ext ? r.ext + (r.ext === 1 ? " link leads" : " links lead") + " to other sites. A page cannot test other sites from here, so they will be checked when you publish." : "No links lead to other sites.") + "</p>");
      h += card("Both looks", ["light", "dark"].map(function (k) { var b = (r.looks || {})[k] || [];
        return "<p><b>" + (k === "light" ? "By Day" : "By Night") + "</b></p>" + (b.length ? hits(b, function (x) { return esc(x[1]) + " (contrast " + x[2] + " to 1)"; }) : '<p class="ops-good">Every word reads well.</p>'); }).join(""),
        "Words must stand clear of the colour behind them: 4.5 to 1 for text, 3 to 1 for large headings. The check reads plain colours; words over a picture are best checked by eye.");
    }
    h += card("Suggestions from Ingenium", '<p class="ops-muted">When the studio runs inside Ingenium, its models will offer suggestions here. Outside Ingenium, nothing leaves this device.</p>');
    body.innerHTML = h;
  }

  /* ---------- Change log and restore points ---------- */
  function points() { var p = sget("op:author:points", []); return Array.isArray(p) ? p : []; }
  function keepPoint(name, quiet) { var p = points(), v = LAYER.version(); p.push({ id: "p" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), name: name || "A restore point", when: new Date().toISOString(), v: v, steps: LAYER.local().slice() });
    var mine = p.filter(function (x) { return x.v === v; }); if (mine.length > 30) { var drop = mine[0].id; p = p.filter(function (x) { return x.id !== drop; }); }
    if (!sset("op:author:points", p)) { msg("This device's store is full: export your changes first.", true); return false; } if (!quiet) msg("Restore point kept: \u201c" + (name || "A restore point") + "\u201d."); return true; }
  function paintLog() {
    var v = LAYER.version(), loc = LAYER.local().slice().reverse(), b = v ? 0 : LAYER.baked().length, pts = points().filter(function (x) { return x.v === v; }).reverse();
    var h = head("log") + mbox();
    h += card("Restore points", '<label class="ops-field"><span>A name for this moment</span><input type="text" id="opPointName" placeholder="For example: before the new opening"></label>' +
      '<div class="ops-row">' + K("point-keep", "Keep a restore point", "pri") + "</div>" +
      (pts.length ? '<ul class="ops-log">' + pts.map(function (p) { var ask = A.ask && A.ask.point === p.id;
        return '<li><span class="when">' + esc(when(p.when)) + " \u00b7 " + p.steps.length + (p.steps.length === 1 ? " change" : " changes") + "</span>" + esc(p.name) +
          '<div class="ops-row">' + (ask ? '<span class="ops-muted">The page as it is now is kept as a point first.</span>' + K("point-yes:" + p.id, "Return to it", "pri") + K("point-no", "Not now") : K("point-go:" + p.id, "Return to this point")) + "</div></li>"; }).join("") + "</ul>" : '<p class="ops-muted">No restore points yet in this version.</p>'),
      "A restore point keeps this version as it is now, so that you can come back to it whatever you change next.");
    h += card("Changes in this version", (b ? '<p class="ops-muted">' + b + (b === 1 ? " change is" : " changes are") + " published inside this page and shown to every reader.</p>" : "") +
      (loc.length ? '<ul class="ops-log">' + loc.map(function (op) { var lost = LAYER.found(op.id) === false;
        return '<li class="' + (lost ? "lost" : "") + '"><span class="when">' + esc(when(op.when)) + "</span>" + esc(op.what || op.t) + (lost ? '<span class="lostnote">Its part is not on this page now, so this change waits. It is not lost.</span>' : "") +
          '<div class="ops-row">' + K("undo-one:" + op.id, "Undo this change") + "</div></li>"; }).join("") + "</ul>" : '<p class="ops-muted">No changes yet in this version on this device.</p>'));
    body.innerHTML = h;
  }

  /* ---------- Keep ---------- */
  var DL = null, DLP = null;
  function dlReady() { if (DLP) return DLP; DLP = Promise.resolve(null);
    try { if (window.claude && typeof window.claude.use === "function") DLP = Promise.resolve(window.claude.use("downloads")).then(function (d) { DL = d || null; return DL; }, function () { return null; }); } catch (e) {}
    return DLP; }
  /* where the page is shown inside Claude, files are saved through the page's download permission; elsewhere through the browser */
  function give(text, name, type) {
    if (DL) return DL.save({ filename: name, data: text }).then(function () { return "saved"; }, function (e) { return (e && e.code) || "unavailable"; });
    if (window.claude) return Promise.resolve("unavailable");
    try { var u = URL.createObjectURL(new Blob([text], { type: type })), a = document.createElement("a"); a.href = u; a.download = name; document.body.appendChild(a); a.click();
      setTimeout(function () { URL.revokeObjectURL(u); a.parentNode.removeChild(a); }, 1500); return Promise.resolve("saved"); } catch (e) { return Promise.resolve("unavailable"); }
  }
  /* every change in every version; passphrases stay on this device and are never written into the file */
  function allChanges() { var bk = LAYER.baked(), out = { format: "the-offline-project-changes", version: 2, saved: new Date().toISOString(), main: LAYER.stepsOf("").filter(function (o) { return bk.indexOf(o) < 0; }), versions: [] };
    vList().forEach(function (v) { var m = JSON.parse(JSON.stringify(v)); delete m.pass; out.versions.push({ meta: m, steps: LAYER.stepsOf(v.id) }); }); return JSON.stringify(out, null, 1); }
  function showOut(data) { var o = $("opOut"); if (o) { o.hidden = false; o.value = data; } }
  function copyAll() {
    var data = allChanges(); showOut(data);
    var fail = function () { var o = $("opOut"); if (o) { o.focus(); o.select(); } msg("Your browser did not let the page copy. The changes are chosen below: copy them with your keyboard.", true); };
    try { navigator.clipboard.writeText(data).then(function () { saved(); msg("All your changes, in every version, are copied as text. Paste them in Bring changes in, on any device."); }, fail); } catch (e) { fail(); }
  }
  function exportAll() {
    var data = allChanges(), name = "The Offline Project changes " + ymd(new Date()) + ".json"; showOut(data); msg("Preparing the file\u2026");
    give(data, name, "application/json").then(function (r) {
      if (r === "saved") { saved(); msg("Your changes, in every version, are in the file \u201c" + name + "\u201d. Passphrases stay on this device and are not in it."); }
      else if (r === "declined") msg("No file was saved. Your changes are below as text, ready to copy.");
      else msg("This window cannot save files. Your changes are below as text: press Copy all changes.", true); });
  }
  function readChanges(text, from) {
    var d = null; try { d = JSON.parse(text); } catch (e) {}
    var main = Array.isArray(d) ? d : d && (d.main || d.steps), vers = d && Array.isArray(d.versions) ? d.versions : [];
    if (!Array.isArray(main) && !vers.length) { msg(from === "file" ? "That file holds no changes the studio can read." : "That text holds no changes the studio can read.", true); return; }
    main = (main || []).filter(function (x) { return x && typeof x === "object" && typeof x.t === "string"; });
    A.pending = { main: main, vers: vers.filter(function (x) { return x && x.meta && x.meta.id && Array.isArray(x.steps); }) };
    var n = LAYER.stepsOf("").length - LAYER.baked().length, c = $("opConfirm"); if (!c) return; c.hidden = false;
    c.innerHTML = "<p>It holds " + main.length + (main.length === 1 ? " change" : " changes") + " to the main version" + (A.pending.vers.length ? " and " + A.pending.vers.length + (A.pending.vers.length === 1 ? " version" : " versions") : "") + ". " +
      (n ? "This device keeps " + n + (n === 1 ? " change" : " changes") + " to your main version." : "") + "</p>" +
      '<div class="ops-row">' + (n ? K("imp-add", "Add them after mine", "pri") + K("imp-replace", "Use them in the place of mine") : K("imp-replace", "Use them", "pri")) + K("imp-cancel", "Not now") + "</div>";
    msg("Choose what to do with them.");
  }
  function importFile(input) { var f = input.files && input.files[0]; if (!f) return; var fr = new FileReader();
    fr.onload = function () { readChanges(String(fr.result || ""), "file"); input.value = ""; }; fr.onerror = function () { msg("That file could not be read.", true); }; fr.readAsText(f); }
  function bringIn(how) {
    var P = A.pending, c = $("opConfirm"); A.pending = null; if (c) { c.hidden = true; c.innerHTML = ""; } if (!P) return;
    if (how === "cancel") { msg("Nothing was brought in."); return; }
    var here = LAYER.version(); if (here) LAYER.use("");
    keepPoint("Before changes were brought in", true);
    var old = LAYER.local().slice(); LAYER.replaceLocal(how === "add" ? old.concat(copySteps(P.main)) : P.main);
    var vs = vList(); P.vers.forEach(function (x) { var m = x.meta, id = m.id; if (vs.some(function (v) { return v.id === id; })) { if (how === "add") id = "v" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5); else vs = vs.filter(function (v) { return v.id !== id; }); }
      var mm = JSON.parse(JSON.stringify(m)); mm.id = id; mm.pass = ""; vs.push(mm); LAYER.setList(id, x.steps); });
    vSave(vs); A.redo = []; if (here && vGet(here)) LAYER.use(here); kept(true);
    msg("The changes are " + (how === "add" ? "added after yours" : "in place") + ". The main version as it was is kept as a restore point." + (P.vers.length ? " Versions bring no passphrase in a file: write them again in Versions." : ""));
  }
  function privateWords() { return String(sget("op:author:private", "") || "").split(/\n+/).map(function (x) { return x.trim(); }).filter(Boolean); }
  function namesPrivate() { var tx = (textOf(hall) + " " + (SURF.foot ? textOf(SURF.foot) : "") + " " + (META.title || "") + " " + (META.description || "") + " " + (META.loading || "")).toLowerCase();
    return privateWords().filter(function (w) { return tx.indexOf(w.toLowerCase()) >= 0; }); }
  /* a copy for readers leaves the studio out (her answer H2: absent from the public site; only her own copies carry it);
     a copy for herself keeps it */
  function saveCopy(forMe, force) {
    var bad = force ? [] : namesPrivate(), v = vGet(LAYER.version());
    if (bad.length) { A.ask = { copy: forMe ? "me" : "readers", words: bad }; paintPane(); msg("This version names words you keep private: " + bad.join(", ") + ".", true); return; }
    A.ask = null; var at = location.href.split("#")[0]; msg("Preparing your copy\u2026");
    fetch(at, { cache: "no-store" }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (src) {
      var data = JSON.stringify(LAYER.steps()).replace(/</g, "\\u003c"), OPEN = '<script id="op-layer" type="application/json">', mark = "<script>\nvar BUILD = ";
      var i = src.indexOf(mark); if (i < 0) throw new Error("place");
      /* a layer written by an earlier save sits just before the page's script, and only that one is replaced */
      var k = src.lastIndexOf(OPEN, i); if (k >= 0 && /^<script id="op-layer" type="application\/json">[^<]*<\/script>\s*$/.test(src.slice(k, i))) { src = src.slice(0, k) + src.slice(i); i = k; }
      if (!forMe) {
        var j0 = i + mark.length, j1 = src.indexOf(";\n(function () {", j0); if (j1 < 0) throw new Error("place");
        var B = JSON.parse(src.slice(j0, j1)); B.author = false; if (v && v.expires) B.expires = v.expires; else delete B.expires;
        src = src.slice(0, j0) + JSON.stringify(B).replace(/<\//g, "<\\/") + src.slice(j1);
        /* the markers are written in two halves here, so that this code never mistakes itself for them */
        var M0 = "/*@@AUTHOR-" + "START@@*/", M1 = "/*@@AUTHOR-" + "END@@*/", C0 = "/*@@AUTHOR-CSS-" + "START@@*/", C1 = "/*@@AUTHOR-CSS-" + "END@@*/";
        var s0 = src.indexOf(M0), s1 = src.indexOf(M1, s0); if (s0 < 0 || s1 < 0) throw new Error("studio");
        src = src.slice(0, s0) + src.slice(s1 + M1.length);
        var c0 = src.indexOf(C0), c1 = src.indexOf(C1, c0); if (c0 >= 0 && c1 > c0 && c1 < src.indexOf(mark)) src = src.slice(0, c0) + src.slice(c1 + C1.length);
      }
      /* the studio's styles stand before the script, so the place is found again once they are gone */
      i = src.indexOf(mark); if (i < 0) throw new Error("place");
      src = src.slice(0, i) + OPEN + data + "<\/script>\n" + src.slice(i);
      if (META.title) src = src.replace(/<title>[^<]*<\/title>/, "<title>" + esc(META.title) + "</title>");
      if (META.description) src = src.replace(/(<meta name="description" content=")[^"]*(")/, "$1" + esc(META.description) + "$2");
      if (META.loading) src = src.replace(/(id="oplLine">)[^<]*/, "$1" + esc(META.loading));
      var name = (v ? "The Offline Project, " + v.name.replace(/[\\\/:*?"<>|]+/g, " ") : "The Offline Project") + (forMe ? ", with the studio" : "") + ".html";
      return give(src, name, "text/html").then(function (r) {
        if (r === "saved") { saved(); msg(forMe ? "Your own copy is saved as \u201c" + name + "\u201d, with the studio inside." : "A copy for readers is saved as \u201c" + name + "\u201d, without the studio." + (v && v.lock && v.lock.on ? " It is not locked yet: the lock comes with publishing." : "")); }
        else if (r === "declined") msg("No copy was saved.");
        else msg("This window cannot save files. Use Copy all changes instead.", true); });
    }).catch(function () { msg("This page cannot read itself here, for example when it is opened as a file. Use Export all or Copy all changes instead.", true); });
  }
  function paintKeep() {
    var lockOn = !!sget("op:author:lock", null), askCopy = A.ask && A.ask.copy;
    body.innerHTML = head("keep") + mbox() +
      card("Your changes as a file", '<div class="ops-row">' + K("export", "Export all", "pri") + K("copyall", "Copy all changes") + "</div>" +
        '<textarea class="ops-text" id="opOut" hidden readonly aria-label="Your changes as text"></textarea>',
        "Every change, in every version, in one small file: to move to another device, to keep as a backup, or to send me. Copy gives the same as text.") +
      card("Bring changes in", '<div class="ops-field"><span>From a file</span><label class="ops-k ops-file"><input type="file" accept=".json,application/json" id="opImport">Choose a file</label></div>' +
        '<label class="ops-field"><span>Or paste them as text</span><textarea class="ops-text" id="opIn" placeholder="Paste the changes here"></textarea></label>' +
        '<div class="ops-row">' + K("readin", "Read the pasted changes") + '</div><div class="ops-chosen" id="opConfirm" hidden></div>') +
      card("Publish to your site", '<div class="ops-row">' + K("publish", "Publish this version", "pri") + "</div>" +
        '<p class="ops-muted">' + (window.claude ? "In this preview, publishing is switched off." : "Publishing with one key is being built. Until it is ready, save a copy for readers, or export your changes and send me the file.") + "</p>",
        "It will ask you first, show what changed, keep your last ten published versions, and warn you if a version names words you keep private.") +
      card("A copy of the page with this version inside", (askCopy ? '<div class="ops-ask"><p>This version names words you keep private: ' + esc(A.ask.words.join(", ")) + ". Save it all the same?</p>" +
          '<div class="ops-row">' + K("copy-anyway", "Save it all the same", "del") + K("copy-no", "Not now", "pri") + "</div></div>" : "") +
        '<div class="ops-row">' + K("savecopy", "Save a copy for readers") + K("savemine", "Save a copy for myself") + K("print", "Print it") + "</div>",
        "A copy for readers shows this version without the studio. A copy for yourself keeps the studio. Print gives a PDF from your browser\u2019s own print window.") +
      card("Words that must never be published", '<label class="ops-field"><span>One on each line. They stay on this device only.</span><textarea id="opPrivate">' + esc(sget("op:author:private", "")) + "</textarea></label>",
        "Before a copy is saved or published, the studio looks for them and warns you.") +
      card("Lock the studio", (lockOn ? '<p class="ops-muted">The studio asks for your passphrase before it opens on this device.</p><div class="ops-row">' + K("lock-off", "Take the lock away", "del") + "</div>"
        : '<label class="ops-field"><span>A passphrase</span><input type="password" id="opLock1" autocomplete="new-password"></label><label class="ops-field"><span>The same passphrase again</span><input type="password" id="opLock2" autocomplete="new-password"></label>' +
          '<div class="ops-row">' + K("lock-on", "Lock the studio") + "</div>"), "Only your own copies carry the studio. A passphrase keeps it closed on a shared device.") +
      card("Begin again", '<div class="ops-row">' + K("reset", "Reset all", "del") + "</div>", "Reset all sets this version back as it was built. A restore point keeps your changes, and Undo brings them back.");
  }
  function hashPass(p, salt) { if (!(window.crypto && crypto.subtle && window.TextEncoder)) return Promise.reject(new Error("no crypto"));
    var enc = new TextEncoder(); return crypto.subtle.importKey("raw", enc.encode(p), "PBKDF2", false, ["deriveBits"]).then(function (k) {
      return crypto.subtle.deriveBits({ name: "PBKDF2", salt: enc.encode(salt), iterations: 150000, hash: "SHA-256" }, k, 256); }).then(function (b) { return Array.prototype.map.call(new Uint8Array(b), function (x) { return ("0" + x.toString(16)).slice(-2); }).join(""); }); }

  /* ---------- presses ---------- */
  function press(e) {
    var b = e.target.closest ? e.target.closest("button") : null; if (!b || b.disabled) return;
    if (b.hasAttribute("data-tab")) { M.text = ""; M.warn = false; tab(b.getAttribute("data-tab")); return; }
    if (b.hasAttribute("data-room-k")) { A.roomK = b.getAttribute("data-room-k"); paintRooms(); tick(); return; }
    if (b.hasAttribute("data-room-l")) { A.roomL = b.getAttribute("data-room-l"); paintRooms(); tick(); return; }
    if (b.hasAttribute("data-lseg")) { var ps = b.getAttribute("data-lseg").split(":"); step({ t: "look", key: ps[0], value: ps[1], what: "Changed the " + { depth: "depth of the cards and keys", space: "spacing between sections", round: "corners of the cards" }[ps[0]] }); tick(); return; }
    if (b.hasAttribute("data-ground")) { var gn = b.getAttribute("data-ground"), g = GROUNDS.filter(function (x) { return x[0] === gn; })[0]; tick();
      if (!g[1]) { if (LAYER.look().paper) step({ t: "look", key: "paper", value: null, what: "Set the ground back as it was made" }); return; }
      step({ t: "look", key: "paper", value: { day: g[1][0], night: g[1][1] }, what: "Used the " + gn.toLowerCase() + " ground" }); return; }
    if (b.hasAttribute("data-screen")) { var a0 = BYK[A.roomK]; if (a0) step({ t: "app", k: a0.k, field: "screen", value: b.getAttribute("data-screen"), what: a0.name.en + " opens on a " + b.getAttribute("data-screen") }); tick(); return; }
    if (b.hasAttribute("data-seal-eye")) { var sk = b.getAttribute("data-seal-eye"), st = sealState(), i0 = st.hide.indexOf(sk); if (i0 >= 0) st.hide.splice(i0, 1); else st.hide.push(sk);
      step({ t: "seals", order: st.order, hide: st.hide, what: (i0 >= 0 ? "Showed " : "Hid ") + (NAMES[sk] || sk) + " in this version" }); tick(); return; }
    if (b.hasAttribute("data-seal-mv")) { var pm = b.getAttribute("data-seal-mv").split(":"), st2 = sealState(), ix = st2.order.indexOf(pm[0]), to = ix + (+pm[1]);
      if (ix < 0 || to < 0 || to >= st2.order.length) return; st2.order.splice(ix, 1); st2.order.splice(to, 0, pm[0]); step({ t: "seals", order: st2.order, hide: st2.hide, what: "Changed the order of the seals" }); tick(); return; }
    if (b.hasAttribute("data-eye")) { var ee = LAYER.find(b.getAttribute("data-eye")); if (ee) { var on = !ee.classList.contains("op-hid"); step({ t: "hide", el: opOf(ee), on: on, what: what(on ? "Hid, in this version," : "Showed again", ee) }); } tick(); return; }
    if (b.hasAttribute("data-mv")) { var li = b.closest("li"), id = li.getAttribute("data-id"); if (LAYER.find(id)) { A.selId = id; act(b.getAttribute("data-mv")); } tick(); return; }
    if (b.hasAttribute("data-show")) { var se = LAYER.find(b.getAttribute("data-show")); if (se) { try { se.scrollIntoView({ block: "center", behavior: reduced ? "auto" : "smooth" }); } catch (x2) {} A.selId = opOf(se); setTimeout(place, 350); } tick(); return; }
    var a = b.getAttribute("data-a"); if (!a) return; tick();
    if (a.indexOf("ready:") === 0) { var nm = a.slice(6), R = READY[nm];
      if (!R) { step({ t: "look", key: "*", value: null, what: "Set the look back as it was made" }); return; }
      var V = {}; Object.keys(R).forEach(function (k) { V[k] = { day: R[k][0], night: R[k][1] }; }); step({ t: "look", key: "set", value: V, what: "Used the look of " + nm }); return; }
    if (a.indexOf("undo-one:") === 0) { LAYER.remove(a.slice(9)); kept(false); return; }
    if (a.indexOf("vuse:") === 0) return useVersion(a.slice(5));
    if (a.indexOf("vren:") === 0) { A.renaming = a.slice(5); paintVersions(); return; }
    if (a === "vren-no") { A.renaming = ""; paintVersions(); return; }
    if (a.indexOf("vren-ok:") === 0) { var nn = ($("opRename").value || "").trim(); if (nn) vSet(a.slice(8), { name: nn }); A.renaming = ""; kept(false); paintVersions(); return; }
    if (a.indexOf("vdup:") === 0) { var src = a.slice(5), vs = vList(), base = vGet(src), nid = "v" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
      var meta = base ? JSON.parse(JSON.stringify(base)) : { reader: "other", lock: { on: true }, pass: "", expires: "" }; meta.id = nid; meta.name = (base ? base.name : "Main version") + ", a copy"; meta.created = new Date().toISOString(); meta.address = slug(meta.name) + "-" + Math.random().toString(36).slice(2, 6);
      vs.push(meta); vSave(vs); LAYER.setList(nid, copySteps(LAYER.stepsOf(src))); kept(false); paintVersions(); msg("\u201c" + meta.name + "\u201d is made. Press Edit it to work on it."); return; }
    if (a.indexOf("vdel:") === 0) { A.ask = { v: a.slice(5) }; paintVersions(); return; }
    if (a === "vdel-no") { A.ask = null; paintVersions(); return; }
    if (a.indexOf("vdel-yes:") === 0) { var dv = a.slice(9), dn = vName(dv); A.ask = null; if (LAYER.version() === dv) LAYER.use(""); vSave(vList().filter(function (v) { return v.id !== dv; })); LAYER.dropList(dv);
      sset("op:author:points", points().filter(function (p) { return p.v !== dv; })); kept(false); paintVersions(); msg("The version \u201c" + dn + "\u201d is deleted."); return; }
    if (a === "vnew") return newVersion();
    if (a === "vlockview") return lockView();
    if (a === "prop-all") return propagate(vList().map(function (v) { return v.id; }));
    if (a === "prop-choose") { A.propChoose = true; paintProp(); return; }
    if (a === "prop-chosen") return propagate([].map.call(box.querySelectorAll("[data-propv]:checked"), function (x) { return x.getAttribute("data-propv"); }));
    if (a === "prop-no") { A.prop = null; paintProp(); return; }
    if (a === "point-keep") { if (keepPoint((($("opPointName") || {}).value || "").trim() || "A restore point, " + when(new Date().toISOString()))) paintLog(); return; }
    if (a.indexOf("point-go:") === 0) { A.ask = { point: a.slice(9) }; paintLog(); return; }
    if (a === "point-no") { A.ask = null; paintLog(); return; }
    if (a.indexOf("point-yes:") === 0) { var pid = a.slice(10), pt = points().filter(function (x) { return x.id === pid; })[0]; A.ask = null; if (!pt) return;
      keepPoint("Before returning to \u201c" + pt.name + "\u201d", true); LAYER.replaceLocal(pt.steps); A.redo = []; kept(true); paintLog(); msg("Returned to \u201c" + pt.name + "\u201d. The page as it was is kept as a restore point."); return; }
    if (a === "run-checks") return runChecks();
    if (a === "export") return exportAll(); if (a === "copyall") return copyAll();
    if (a === "savecopy") return saveCopy(false, false); if (a === "savemine") return saveCopy(true, false);
    if (a === "copy-anyway") { var forMe = A.ask && A.ask.copy === "me"; return saveCopy(forMe, true); }
    if (a === "copy-no") { A.ask = null; paintKeep(); msg("No copy was saved."); return; }
    if (a === "print") { if (window.claude) { msg("This preview window cannot print. In your own copy, Print opens your browser\u2019s print window, where you can save a PDF."); return; } try { window.print(); } catch (x3) { msg("This window cannot print.", true); } return; }
    if (a === "publish") { msg(window.claude ? "In this preview, publishing is switched off. In your own copy this key will publish the version, after asking you first." : "Publishing with one key is being built. Until then, save a copy for readers, or export your changes.", !window.claude); return; }
    if (a === "readin") { var tin = $("opIn"); readChanges(tin ? tin.value : "", "text"); return; }
    if (a === "imp-add") return bringIn("add"); if (a === "imp-replace") return bringIn("replace"); if (a === "imp-cancel") return bringIn("cancel");
    if (a === "lock-on") { var p1 = $("opLock1").value, p2 = $("opLock2").value; if (p1.length < 6) { msg("Choose a passphrase of at least six characters.", true); return; } if (p1 !== p2) { msg("The two passphrases differ.", true); return; }
      var salt = Math.random().toString(36).slice(2) + Date.now().toString(36); hashPass(p1, salt).then(function (hsh) { sset("op:author:lock", { salt: salt, hash: hsh }); A.unlocked = true; paintKeep(); msg("The studio is locked. It will ask for the passphrase when it next opens on this device."); },
        function () { msg("This browser cannot keep a passphrase here.", true); }); return; }
    if (a === "lock-off") { sset("op:author:lock", null); paintKeep(); msg("The lock is taken away."); return; }
    if (a === "reset") { if (b.getAttribute("data-armed")) { keepPoint("Before Reset all", true); step({ t: "reset", what: "Reset all" }); msg("This version is as it was built. A restore point keeps your changes, and Undo brings them back."); return; }
      b.setAttribute("data-armed", "1"); b.textContent = "Press again to reset all"; setTimeout(function () { if (b.isConnected) { b.removeAttribute("data-armed"); b.textContent = "Reset all"; } }, 4000); return; }
    if (a === "pic-add") return addPicture(); if (a === "pic-cancel") { A.pick = ""; paintEdit(); return; }
    if (a === "room-open") { var r = BYK[A.roomK]; if (r && hasRoom(r.k)) go(r.slug); else msg("This app is hidden in this version, so its room is closed.", true); return; }
    act(a);
  }
  box.addEventListener("click", press); tools.addEventListener("click", press);
  tools.addEventListener("mousedown", function (e) { if (A.editId && e.target.closest("button")) e.preventDefault(); });
  box.addEventListener("change", function (e) {
    var t = e.target, a = BYK[A.roomK], L = A.roomL;
    if (t.hasAttribute("data-room-f") && a) { var f = t.getAttribute("data-room-f"), v = t.value, old = f === "date" ? a.date : f === "tries" ? (a.tries[L] || []).join("\n") : a[f][L];
      if (v !== old) step({ t: "app", k: a.k, field: f, lang: L, value: f === "tries" ? v.split(/\n+/).map(function (x) { return x.trim(); }).filter(Boolean) : v, what: "Changed " + a.name.en + "\u2019s " + (f === "tries" ? "Try this list" : f) + (L === "fr" ? " (French)" : "") }); return; }
    if (t.hasAttribute("data-room-label") && a) { var i = +t.getAttribute("data-room-label"); step({ t: "app", k: a.k, field: "label", i: i, lang: L, value: t.value, what: "Renamed an edition of " + a.name.en }); return; }
    if (t.hasAttribute("data-word")) { var key = t.getAttribute("data-word"); if (t.value !== W[L][key]) step({ t: "word", key: key, lang: L, value: t.value, what: "Changed the words \u201c" + String(W[L][key] || key).slice(0, 40) + "\u201d" }); return; }
    if (t.id === "opEd" && a) { step({ t: "edition", k: a.k, i: +t.value, only: !!EDITION_ONLY[a.k], what: a.name.en + " opens on another edition in this version" }); return; }
    if (t.id === "opEdOnly" && a) { step({ t: "edition", k: a.k, i: EDITION_OF[a.k] | 0, only: t.checked, what: a.name.en + (t.checked ? " shows one edition only" : " shows all its editions") }); return; }
    if (t.hasAttribute("data-look")) return lookChange(t);
    if (t.hasAttribute("data-meta")) { var mk = t.getAttribute("data-meta"); step({ t: "meta", key: mk, value: t.value, what: "Changed " + { title: "the tab title", description: "the description", loading: "the loading words" }[mk] }); return; }
    if (t.id === "opWelcome") return setWelcome(t.value);
    if (t.id === "opImport") return importFile(t);
    if (t.id === "opPrivate") { sset("op:author:private", t.value); msg("Kept on this device."); return; }
    var cv = LAYER.version(); if (!cv) return;
    if (t.id === "opVReader2") { vSet(cv, { reader: t.value }); kept(false); return; }
    if (t.id === "opVAddr") { vSet(cv, { address: slug(t.value) }); t.value = slug(t.value); msg("Its address will end in " + t.value + "."); return; }
    if (t.id === "opVLock") { vSet(cv, { lock: { on: t.checked } }); paintVersions(); msg(t.checked ? "It will be locked with its passphrase." : "It will open for anyone with its address."); return; }
    if (t.id === "opVPass") { vSet(cv, { pass: t.value }); msg("The passphrase is kept on this device."); return; }
    if (t.id === "opVExp") { vSet(cv, { expires: t.value }); paintVersions(); msg(t.value ? "It will disappear after " + day(t.value) + ": the page closes itself, and the next publish takes it away." : "It will stay until you take it away."); return; }
  });
  box.addEventListener("input", function (e) { if (e.target.getAttribute && e.target.getAttribute("data-look") === "size") { var s = $("opSizeV"); if (s) s.textContent = e.target.value + "%"; } });

  /* ---------- keys ---------- */
  document.addEventListener("keydown", function (e) {
    if (!A.open) return; var mod = e.metaKey || e.ctrlKey, k = (e.key || "").toLowerCase(), field = /^(input|textarea|select)$/i.test((e.target && e.target.tagName) || "");
    var lkv = $("opLock"); if (lkv && !lkv.hidden) { if (e.key === "Escape") lkv.hidden = true; return; }
    if (A.editId) { if (e.key === "Escape") { e.preventDefault(); stopEdit(false); } else if (mod && k === "enter") { e.preventDefault(); stopEdit(true); } return; }
    if (field) return;
    if (mod && k === "z") { e.preventDefault(); if (e.shiftKey) redo(); else undo(); return; }
    if (mod && k === "y") { e.preventDefault(); redo(); return; }
    if (mod && k === "s") { e.preventDefault(); exportAll(); return; }
    if (A.ask && e.key === "Escape") { A.ask = null; place(); paintPane(); return; }
    if (!chosen()) return;
    if (A.ask && A.ask.id === A.selId) return;
    if (mod && k === "c") { e.preventDefault(); act("copy"); } else if (mod && k === "x") { e.preventDefault(); act("cut"); } else if (mod && k === "v") { e.preventDefault(); act("paste-after"); }
    else if (mod && k === "d") { e.preventDefault(); act("dup"); } else if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); act("del"); }
    else if (e.key === "Escape") { choose(null); } else if (e.key === "Enter") { e.preventDefault(); act("rewrite"); }
    else if (e.altKey && e.key === "ArrowUp") { e.preventDefault(); act("up"); } else if (e.altKey && e.key === "ArrowDown") { e.preventDefault(); act("down"); }
  });

  /* ---------- after every drawing of the page ---------- */
  window.__opAfterRender = function () { if (!A.open) return; if (A.selId && !LAYER.find(A.selId)) A.selId = ""; place(); paintPane(); kept(false); };
  window.__opAfterWords = function () { if (A.open) paintPane(); };

  /* ---------- opening and closing; the studio's own passphrase (her answer H1) ---------- */
  function ask(then) {
    var d = $("opLockAsk"); if (!d) { d = el("div"); d.id = "opLockAsk"; d.setAttribute("role", "dialog"); d.setAttribute("aria-modal", "true"); d.setAttribute("aria-label", "The studio's passphrase"); document.body.appendChild(d); }
    d.innerHTML = "<h4>The Author Studio is locked</h4><p>Write your passphrase to open it.</p>" + '<input type="password" id="opAskIn" autocomplete="current-password" aria-label="Passphrase"><p class="ops-msg warn" id="opAskWhy"></p>' +
      '<div class="ops-row">' + K("ask-go", "Open the studio", "pri") + K("ask-no", "Not now") + "</div>";
    d.hidden = false; setTimeout(function () { try { $("opAskIn").focus(); } catch (e) {} }, 30);
    d.onclick = function (e) { var b = e.target.closest("button"); if (!b) return; tick(); if (b.getAttribute("data-a") === "ask-no") { d.hidden = true; return; } go1(); };
    d.onkeydown = function (e) { if (e.key === "Enter") go1(); if (e.key === "Escape") d.hidden = true; };
    function go1() { var L = sget("op:author:lock", null); if (!L) { d.hidden = true; then(); return; }
      hashPass($("opAskIn").value || "", L.salt).then(function (h) { if (h === L.hash) { A.unlocked = true; try { sessionStorage.setItem("op:author:open", "1"); } catch (e) {} d.hidden = true; then(); } else $("opAskWhy").textContent = "That passphrase does not open the studio."; },
        function () { $("opAskWhy").textContent = "This browser cannot check a passphrase here."; }); }
  }
  function open() {
    if (A.open) return;
    var L = sget("op:author:lock", null), ok = A.unlocked; try { ok = ok || sessionStorage.getItem("op:author:open") === "1"; } catch (e) {}
    if (L && !ok) { ask(open); return; }
    /* the studio follows the page's light: when the page follows the device, the light is written on the page so that the studio can follow it too */
    if (!root.getAttribute("data-theme")) root.setAttribute("data-theme", night() ? "dark" : "light");
    A.open = true; root.classList.add("op-authoring"); penOn(true); box.hidden = false; tab(A.tab); kept(false); dlReady(); paintProp();
    if (cur) go(""); setTimeout(function () { window.dispatchEvent(new Event("resize")); }, 60);
  }
  function penOn(on) { var p = document.querySelector(".minikeys .pen"); if (p) p.setAttribute("aria-pressed", on ? "true" : "false"); }
  function close() {
    if (A.editId) stopEdit(true); A.open = false; A.ask = null; root.classList.remove("op-authoring"); penOn(false); box.hidden = true; tools.hidden = true; selBox.style.display = hovBox.style.display = "none"; lift(null); mark(null);
    var lk = $("opLock"); if (lk) lk.hidden = true;
    if (location.hash === "#author") { try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {} }
    setTimeout(function () { window.dispatchEvent(new Event("resize")); }, 60);
  }
  window.__opAuthorOpen = open; window.__opAuthorClose = close;
  /* the pen key: in the author's own copy only (BUILD.author) */
  if (BUILD.author) { var mk = document.querySelector(".minikeys"); if (mk) { var pen = el("button", "key sm pen", svg(IC.edit) + '<span class="word">Author</span>');
    pen.type = "button"; pen.title = "Author Studio"; pen.setAttribute("aria-pressed", "false"); pen.addEventListener("click", function () { if (A.open) close(); else open(); }); mk.insertBefore(pen, mk.firstChild); } }
})();
