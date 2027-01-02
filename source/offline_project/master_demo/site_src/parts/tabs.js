/* THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.  NO LICENCE IS GRANTED. See LICENCE.txt.
   (9.19: the hall's own copy of the tabs, the-offline-project-app/tabs/op_tabs.js in the Offline Project's repository, 30 December 2026;
   carried in the hall itself, so the website, the apps and Ingenium's copy all wear them; its words in every language of the hall)
   ============ THE HALL'S PARTS AS TABS, IN ITS OWN DESIGN (30 December 2026) ============
   The names in the hall's top bar open each part alone (see op_tabs.css for her words). Every address the hall had still works
   (#argument opens the argument; #carpe-diem opens Carpe Diem's room); the references join the bar as its last tab; the Author
   Studio's changes are laid over each part as before, and the tabs are drawn again after them. */
(function () {
  "use strict";
  var D = document, WIN = window, H = WIN.__opHall, hall = D.getElementById("hall");
  if (!H || !hall || WIN.__opTabs) return;
  var PARTS = ["question", "argument", "study", "instruments", "principles", "demonstrations", "sources"];
  /* 9.19: the tabs' own words in every language of the hall (the names of the parts are the hall's own, in its language already) */
  var WORDS = { en: { before: "Before", after: "After", refs: "References" }, fr: { before: "Avant", after: "Apr\u00e8s", refs: "R\u00e9f\u00e9rences" },
    ht: { before: "Anvan", after: "Apre", refs: "Referans" }, es: { before: "Anterior", after: "Siguiente", refs: "Referencias" },
    pt: { before: "Anterior", after: "Pr\u00f3ximo", refs: "Refer\u00eancias" }, it: { before: "Prima", after: "Dopo", refs: "Bibliografia" },
    nl: { before: "Vorige", after: "Volgende", refs: "Literatuur" }, de: { before: "Zur\u00fcck", after: "Weiter", refs: "Literatur" } };
  function lang() { try { var l = H.lang(); return WORDS[l] ? l : "en"; } catch (e) { return "en"; } }
  function w(k) { return WORDS[lang()][k] || WORDS.en[k]; }
  function nameOf(id) {
    var a = D.querySelector('#nav a[href="#' + id + '"]'); if (a && a.textContent.trim()) return a.textContent.trim();
    var h = hall.querySelector("#" + id + " h2"); return h ? h.textContent.trim() : (id === "sources" ? w("refs") : id); }
  D.documentElement.classList.add("op-tabs");
  var cur = "question", turnEl = null;
  /* the references, the bar's last tab (drawn again whenever the studio lays its changes over the bar) */
  function refsTab() { var nav = D.getElementById("nav"); if (!nav || nav.querySelector('a[href="#sources"]')) return;
    var a = D.createElement("a"); a.href = "#sources"; a.setAttribute("data-opt", "1"); var h = hall.querySelector("#sources h2"); a.textContent = h ? h.textContent.trim() : w("refs"); nav.appendChild(a); }
  function marks() { [].forEach.call(D.querySelectorAll("#nav a"), function (a) { var on = !D.documentElement.classList.contains("in-room") && a.getAttribute("href") === "#" + cur;
    a.classList.toggle("on", on); if (on) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); }); }
  function turn(sec) {
    if (turnEl && turnEl.parentNode) turnEl.parentNode.removeChild(turnEl);
    var i = PARTS.indexOf(cur); if (i < 0 || !sec) return;
    turnEl = D.createElement("div"); turnEl.className = "opt-turn";
    function k2(id, dir) { var a = D.createElement("a"); a.className = "key" + (dir > 0 ? " nx" : ""); a.href = "#" + id;
      var lab = D.createElement("span"); lab.className = "k " + (dir < 0 ? "l" : "r"); lab.textContent = dir < 0 ? "\u2190 " + w("before") : w("after") + " \u2192";
      var nm = D.createElement("span"); nm.textContent = nameOf(id); if (dir < 0) { a.appendChild(lab); a.appendChild(nm); } else { a.appendChild(nm); a.appendChild(lab); } return a; }
    if (i > 0) turnEl.appendChild(k2(PARTS[i - 1], -1));
    if (i < PARTS.length - 1) turnEl.appendChild(k2(PARTS[i + 1], 1));
    sec.parentNode.insertBefore(turnEl, sec.nextSibling);
  }
  function show(id, keep) {
    if (PARTS.indexOf(id) < 0) id = "question"; cur = id; var sec = null;
    [].forEach.call(hall.children, function (s) { if (s.tagName !== "SECTION") return; var on = s.id === id; s.classList.toggle("opt-on", on); if (on) sec = s; });
    refsTab(); turn(sec); marks();
    if (!keep) { try { WIN.scrollTo(0, 0); } catch (e) {} }
    try { WIN.dispatchEvent(new Event("resize")); } catch (e) {}
  }
  function route() { var h = (location.hash || "").replace(/^#/, "");
    if (!h || h === "top") { show("question"); return; } if (PARTS.indexOf(h) >= 0) { show(h); return; } marks(); }
  WIN.addEventListener("hashchange", function () { setTimeout(route, 0); });
  WIN.addEventListener("popstate", function () { setTimeout(route, 0); });
  /* the hall takes a press on its names to scroll the long page, changing the address quietly; a press on a part's name (the bar's
     tabs, the brand, Before and After, Read the argument) now opens that part. While the Author Studio is open, a link inside the
     page is the studio's to rewrite; the bar's tabs and Before and After still lead. */
  D.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null; if (!a || e.defaultPrevented) return;
    var id = (a.getAttribute("href") || "").slice(1); if (id && id !== "top" && PARTS.indexOf(id) < 0) return;
    if (D.documentElement.classList.contains("op-authoring") && !a.closest("#nav") && !a.closest(".opt-turn")) return;
    e.preventDefault(); e.stopPropagation(); id = PARTS.indexOf(id) >= 0 ? id : "question";
    if (D.documentElement.classList.contains("in-room")) { location.hash = "#" + id; return; }
    try { history.pushState(null, "", "#" + id); } catch (x) {}
    show(id);
  }, true);
  /* the hall marks the part on the screen as it scrolls; with one part at a time, the tab open is the one marked */
  setInterval(function () { if (!D.documentElement.classList.contains("in-room")) { refsTab(); marks(); } }, 900);
  WIN.__opAfterRender = (function (prev) { return function () { try { if (prev) prev(); } catch (e) {} show(cur, true); }; })(WIN.__opAfterRender);
  WIN.__opTabs = { show: show, current: function () { return cur; } };
  route();
})();
