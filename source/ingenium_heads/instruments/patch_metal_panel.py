"""patch_metal_panel.py R459.js : the Gold and Silver choice folded into the card's own customising panel (Ingenium 9.18, 1 January 2027).

Her words (1 January 2027), of the live preview of every instrument in one gold with a Gold and Silver key: "I approve of the previews but
the Gold/Silver toggle needs to be folded into the existing customising panel for the 3D instruments and landscape background."
So the metal's own key (the small coin of metal.py) is no longer put in the corner: the choice is the first row of the customising panel,
"Every instrument in: Gold | Silver", the metal chosen marked; one press turns every instrument of the app, those drawn live too (the same
metal, state.ingMetal and "ing-metal", as metal.py keeps it). The heads whose instrument is not this engine's (Vocatio, Opes, Fabrica,
Vesta) have no customising panel of their own: each gets the same round key in its corner and the same panel, with the same row; a page
may add its own choices to it (window.IngHeadOpts[page]: list, chosen, choose, title, hint), as Vesta's instruments do."""
import re, sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
assert "ihx-ic-metal" not in s, "already folded"
# 1. the row's look: as the panel's own options, gold and silver each in its metal when chosen
once('.ihx-ic-list{display:flex;flex-direction:column;gap:7px;margin-top:2px}',
     '.ihx-ic-list{display:flex;flex-direction:column;gap:7px;margin-top:2px}\n'
     '/* 9.18: every instrument in gold or in silver, the first row of the customising panel (her words: "folded into the existing customising panel") */\n'
     '.ihx-ic-metal{display:grid;grid-template-columns:1fr auto auto;align-items:center;gap:6px;margin:2px 0 2px;padding:8px 10px;border-radius:14px;'
     'border:1px solid rgba(184,141,62,.35);background:rgba(255,255,255,.7);box-shadow:0 1px 0 rgba(255,255,255,.9) inset,0 1px 2px rgba(18,38,66,.08)}\n'
     'html body[data-theme="night"] .ihx-ic-metal{background:rgba(20,36,64,.75);border-color:rgba(232,196,121,.28);box-shadow:0 1px 0 rgba(255,255,255,.05) inset}\n'
     '.ihx-ic-metal b{font:600 12.5px/1.25 var(--px-sans,"Inter",system-ui,sans-serif)}\n'
     'html body .ihx-ic-mt:not(#ihx-z){-webkit-appearance:none;appearance:none;border:1px solid rgba(110,80,180,.22);border-radius:999px;padding:6px 13px;cursor:pointer;'
     'font:600 12px/1 var(--px-sans,"Inter",system-ui,sans-serif);color:inherit;background:transparent;transition:transform .2s ease,box-shadow .2s ease}\n'
     'html body .ihx-ic-mt:not(#ihx-z):hover{transform:translateY(-1px);box-shadow:0 4px 10px rgba(18,38,66,.14)}\n'
     'html body .ihx-ic-mt:not(#ihx-z):active{transform:translateY(.5px) scale(.97)}\n'
     'html body .ihx-ic-mt.is-now.ihx-ic-mt-gold:not(#ihx-z){background:linear-gradient(180deg,#e9c06a,#b98425);border-color:transparent;color:#2a1a04;box-shadow:0 0 0 1.5px rgba(201,164,86,.45)}\n'
     'html body .ihx-ic-mt.is-now.ihx-ic-mt-silver:not(#ihx-z){background:linear-gradient(180deg,#f3f4f8,#b9bcc8);border-color:transparent;color:#22202c;box-shadow:0 0 0 1.5px rgba(150,150,170,.5)}\n'
     'html body .ihx-ic-mt:focus-visible{outline:2px solid #8f6ad0;outline-offset:2px}\n'
     'html body[data-motion="minimal"] .ihx-ic-mt:not(#ihx-z){transition:none}')
# 2. its words, in the eight languages (after each language's words of the metal)
W = {"en": ("Every instrument in", "Gold", "Silver", "Customise this card", "This card", "Its instrument in gold or in silver: every instrument of the app follows, so they always match."),
     "fr": ("Tous les instruments en", "Or", "Argent", "Personnaliser cette carte", "Cette carte", "Son instrument en or ou en argent\u00a0: tous les instruments de l\u2019app suivent, ils sont toujours assortis."),
     "ht": ("Tout enstriman yo an", "L\u00f2", "Ajan", "Chwazi pou kat sa a", "Kat sa a", "Enstriman li an l\u00f2 oswa an ajan: tout enstriman app la swiv, yo toujou mache ansanm."),
     "es": ("Todos los instrumentos en", "Oro", "Plata", "Personalizar esta tarjeta", "Esta tarjeta", "Su instrumento en oro o en plata: todos los instrumentos de la app lo siguen, siempre a juego."),
     "pt": ("Todos os instrumentos em", "Ouro", "Prata", "Personalizar este cart\u00e3o", "Este cart\u00e3o", "Seu instrumento em ouro ou em prata: todos os instrumentos do app acompanham, sempre combinando."),
     "it": ("Tutti gli strumenti in", "Oro", "Argento", "Personalizza questa scheda", "Questa scheda", "Il suo strumento in oro o in argento: tutti gli strumenti dell\u2019app seguono, sempre in armonia."),
     "nl": ("Alle instrumenten in", "Goud", "Zilver", "Deze kaart aanpassen", "Deze kaart", "Het instrument in goud of in zilver: elk instrument van de app volgt, zodat ze altijd passen."),
     "de": ("Alle Instrumente in", "Gold", "Silber", "Diese Karte anpassen", "Diese Karte", "Das Instrument in Gold oder Silber: jedes Instrument der App folgt, sodass sie immer zusammenpassen.")}
def js(x): return x.replace("\\", "\\\\").replace('"', '\\"')
occ = [m for m in re.finditer(r'(\n\s*mtGold: "[^"]*", mtSilver: "[^"]*", inGold: "[^"]*", inSilver: "[^"]*",)', s)]
assert len(occ) == 8, len(occ)
order = ["en", "fr", "ht", "es", "pt", "it", "nl", "de"]
for lg, m in reversed(list(zip(order, occ))):
    w = W[lg]; add = ' finish: "%s", gold: "%s", silver: "%s", ckey: "%s", ctitle: "%s", chint: "%s",' % tuple(js(v) for v in w)
    s = s[:m.end()] + add + s[m.end():]
assert s.count('finish: "Every instrument in"') == 1 and s.count('finish: "Alle Instrumente in"') == 1
# 3. the coin no longer in the corner's well; the adopt step left as it is (it moves the coin only if there is one)
once('H.head.appendChild(panel); H.key = key; H.panel = panel; H.mkey = metalKey(well, H);', 'H.head.appendChild(panel); H.key = key; H.panel = panel;')
# 4. the row, first in each head's panel
once('''    H.panel.appendChild(mk("div", "ihx-ic-title", t(PAGES[H.pg].kind === "holder" ? "holdTitle" : "title"))); H.panel.appendChild(mk("div", "ihx-ic-hint", t("hint")));
    var list = mk("div", "ihx-ic-list"); H.panel.appendChild(list);''',
'''    H.panel.appendChild(mk("div", "ihx-ic-title", t(PAGES[H.pg].kind === "holder" ? "holdTitle" : "title"))); H.panel.appendChild(mk("div", "ihx-ic-hint", t("hint")));
    H.panel.appendChild(metalRow());
    var list = mk("div", "ihx-ic-list"); H.panel.appendChild(list);''')
# 5. the other heads: the same round key and the same panel, in place of the coin alone in their corner
once('''  function metalCorners() { MCORN.forEach(function (x) {''', '''  /* 9.18: the row of the metal, the same in every panel; a press turns every instrument of the app */
  function metalRow() { var row = mk("div", "ihx-ic-metal"); row.setAttribute("role", "group"); row.setAttribute("aria-label", t("finish")); row.appendChild(mk("b", null, t("finish")));
    ["gold", "silver"].forEach(function (m) { var on = metal() === m, b = mk("button", "ihx-ic-mt ihx-ic-mt-" + m + (on ? " is-now" : ""), t(m)); b.type = "button"; b.setAttribute("aria-pressed", on ? "true" : "false");
      b.addEventListener("click", function (e) { e.stopPropagation(); if (metal() !== m) { snd(); setMetal(m); } }); row.appendChild(b); });
    return row; }
  /* the heads whose instrument is drawn live, not by this engine (and Vesta's): the same round key and panel as every head's; a page may add
     its own choices to the panel (window.IngHeadOpts[page] = { list(), chosen(), choose(id), title(), hint() }) */
  MCORN.push(["focus", "section.skh"]);
  var CPANELS = [];
  function copen(C, v) { C.panel.hidden = !v; C.key.setAttribute("aria-expanded", v ? "true" : "false"); C.key.classList.toggle("is-on", !!v);
    if (v) { var c = C.key.getBoundingClientRect(), P = C.head.getBoundingClientRect(); C.panel.style.top = Math.round(c.bottom - P.top + 8) + "px"; C.panel.__k = ""; paintCustom(C);
      C.panel.classList.remove("ihx-ic-unfold"); void C.panel.offsetWidth; C.panel.classList.add("ihx-ic-unfold"); var f = C.panel.querySelector("button.is-now") || C.panel.querySelector("button"); if (f) setTimeout(function () { f.focus(); }, 30); } }
  function paintCustom(C) { var O = (W.IngHeadOpts || {})[C.pg], k = lang() + "|" + metal() + "|" + (O && O.chosen ? O.chosen() : ""); C.key.setAttribute("aria-label", t("ckey")); C.key.title = t("ckey");
    if (C.panel.__k === k) return; C.panel.__k = k; C.panel.innerHTML = ""; C.panel.setAttribute("aria-label", t("ckey"));
    C.panel.appendChild(mk("div", "ihx-ic-title", O && O.title ? O.title() : t("ctitle"))); C.panel.appendChild(mk("div", "ihx-ic-hint", O && O.hint ? O.hint() : t("chint")));
    C.panel.appendChild(metalRow());
    if (O && O.list) { var list = mk("div", "ihx-ic-list"); C.panel.appendChild(list);
      O.list().forEach(function (it) { var now = it.id === O.chosen(), b = mk("button", "ihx-ic-opt" + (now ? " is-now" : "")); b.type = "button";
        b.appendChild(mk("b", null, it.name)); b.appendChild(mk("span", null, it.desc)); if (now) { b.setAttribute("aria-current", "true"); b.appendChild(mk("em", null, t("now"))); }
        b.addEventListener("click", function (e) { e.stopPropagation(); if (it.id !== O.chosen()) { O.choose(it.id); snd(); } C.panel.__k = ""; paintCustom(C); }); list.appendChild(b); }); } }
  function customCorner(x) { var page = D.getElementById("page-" + x[0]), head = page && page.querySelector(x[1]); if (!head || head.querySelector(":scope > .ihx-cu-corner")) return;
    var corner = mk("div", "ihx-ic-corner ihx-mt-corner ihx-cu-corner ihx-mt-at-" + x[0]), well = mk("div", "ihx-ic-well"), key = mk("button", "ihx-ic-ck ihx-cu-ck"), panel = mk("div", "ihx-ic-panel ihx-cu-panel");
    key.type = "button"; key.innerHTML = GLYPH; key.setAttribute("aria-expanded", "false"); key.setAttribute("aria-haspopup", "true"); panel.hidden = true; panel.setAttribute("role", "dialog");
    well.appendChild(key); corner.appendChild(well); head.appendChild(corner); head.appendChild(panel);
    var C = { pg: x[0], head: head, key: key, panel: panel }; CPANELS.push(C); paintCustom(C);
    key.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); copen(C, panel.hidden); });
    D.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { copen(C, false); key.focus(); } });
    D.addEventListener("pointerdown", function (e) { if (!panel.hidden && !panel.contains(e.target) && e.target !== key && !key.contains(e.target)) copen(C, false); }, true); }
  function repaintCustom() { CPANELS.forEach(function (C) { C.panel.__k = ""; if (!C.panel.hidden) paintCustom(C); else paintCustom(C); }); }
  W.IngHeadPanels = { repaint: repaintCustom, open: function (pg, v) { CPANELS.forEach(function (C) { if (C.pg === pg) copen(C, v !== false); }); } };
  function metalCorners() { MCORN.forEach(customCorner); }
  function metalCornersOld() { MCORN.forEach(function (x) {''')
once('''  W.addEventListener("ing-metal", function () { MKEYS.forEach(paintMetalKey);''', '''  W.addEventListener("ing-metal", function () { MKEYS.forEach(paintMetalKey); repaintCustom();''')
once('''  W.addEventListener("ing-lang", function () { MKEYS.forEach(paintMetalKey); });''', '''  W.addEventListener("ing-lang", function () { MKEYS.forEach(paintMetalKey); repaintCustom(); });''')
open(p, "w", encoding="utf-8").write(s)
print("r459: the metal folded into every customising panel; the other heads' key and panel")
