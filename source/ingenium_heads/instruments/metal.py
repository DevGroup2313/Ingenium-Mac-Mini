"""metal.py OUT_DIR : every instrument in one gold, or every one in silver, with a key on each head (Ingenium 9.18, 1 January 2027).

The owner's words (1 January 2027): "All of the instruments need to match and have the same gold colour and be changeable from gold to
silver on the 3D header card. Right now only some are in gold and the rest are in silver and that is no okay."

Run by port_inst_img.py on the engine it has written (ing_inst3d.js and ing_inst3d.css in OUT_DIR):

- two sets of the approved pictures: the gold one in the page's block ing-scene-instruments, the silver one in
  ing-scene-instruments-silver (build_page.py fills both, in every edition); the set of the metal chosen is fetched first, the other
  only when it is chosen;
- a key with a small coin in each head's corner well, beside the instruments' key, and alone in the corners of the heads whose
  instrument is drawn live (Vocatio's compass, Opes's astrolabe, Fabrica's tree); one press turns every instrument to the other metal,
  so that they always match;
- the lines drawn live over the pictures (the orrery's arms, the star chart's lines and stars) in the gold of the same brightness, by
  Day and by Night (GRAMP, measured from a gold sphere and a silver sphere rendered with the pictures' own two recipes, ing_matcap.py);
- the descriptions that name a metal, told in the metal shown, in eight languages.

The choice is kept with the app's other choices (state.ingMetal) and on this device (localStorage "ing-metal"); the heads drawn live
hear it by the event "ing-metal" and read it from the attribute data-ing-metal on the page's root, or from W.IngMetal."""
import json, os, re, sys

out = sys.argv[1]
p = os.path.join(out, "ing_inst3d.js"); s = open(p, encoding="utf-8").read()
c = os.path.join(out, "ing_inst3d.css"); css = open(c, encoding="utf-8").read()


def cut(a, b, new=""):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]


def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)


# ---------- the gold of the same brightness (gold_ramp.py) ----------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gold_ramp import GRAMP

# ---------- the words of the key, in the eight languages ----------
KEYW = {
    "en": ("Instruments in gold: press for silver", "Instruments in silver: press for gold", "In gold", "In silver"),
    "fr": ("Instruments en or\u00a0: appuyez pour l\u2019argent", "Instruments en argent\u00a0: appuyez pour l\u2019or", "En or", "En argent"),
    "ht": ("Enstriman yo an l\u00f2: peze pou ajan", "Enstriman yo an ajan: peze pou l\u00f2", "An l\u00f2", "An ajan"),
    "es": ("Instrumentos en oro: pulsa para plata", "Instrumentos en plata: pulsa para oro", "En oro", "En plata"),
    "pt": ("Instrumentos em ouro: toque para prata", "Instrumentos em prata: toque para ouro", "Em ouro", "Em prata"),
    "it": ("Strumenti in oro: premi per l\u2019argento", "Strumenti in argento: premi per l\u2019oro", "In oro", "In argento"),
    "nl": ("Instrumenten in goud: druk voor zilver", "Instrumenten in zilver: druk voor goud", "In goud", "In zilver"),
    "de": ("Instrumente in Gold: dr\u00fcck f\u00fcr Silber", "Instrumente in Silber: dr\u00fcck f\u00fcr Gold", "In Gold", "In Silber"),
}

# ---------- the descriptions that name a metal, in the other metal ----------
# "gold": the words of the instruments first described in silver, told in gold; "silver": Lector's seven, first described in gilt, told
# in silver. Each pair is (the words as they are, the words in the other metal); each must be found once in its description.
TMR = {
 "en": {"gold": {"valves": [("on a silver chassis", "on a gilt chassis")], "forks": [("Two silver forks", "Two gilt forks")],
                 "drum": [("The silver drum", "The gilt drum")], "hcradle": [("in silver and violet enamel", "in gold and violet enamel")],
                 "starchart": [("in its silver ring", "in its gilt ring")]},
        "silver": {"lens": [("in a gilt rim", "in a silver rim"), ("on a gilt stand", "on a silver stand")],
                   "lectern": [("A turned gilt stand", "A turned silver stand")],
                   "quill": [("a beaded gilt stand", "a beaded silver stand"), ("a gilt pen", "a silver pen")],
                   "cipher": [("a gilt index", "a silver index")], "binding": [("a jewelled gold cover", "a jewelled silver cover")],
                   "rdial": [("a gilt frame", "a silver frame")], "rscroll": [("two gilt rollers", "two silver rollers")]}},
 "fr": {"gold": {"valves": [("sur un ch\u00e2ssis d\u2019argent", "sur un ch\u00e2ssis dor\u00e9")],
                 "forks": [("Deux diapasons d\u2019argent", "Deux diapasons dor\u00e9s")],
                 "drum": [("Le tambour d\u2019argent", "Le tambour dor\u00e9")],
                 "hcradle": [("en argent et \u00e9mail violet", "en or et \u00e9mail violet")],
                 "starchart": [("dans son anneau d\u2019argent", "dans son anneau dor\u00e9")]},
        "silver": {"lens": [("dans un cercle dor\u00e9", "dans un cercle d\u2019argent"), ("sur un support dor\u00e9", "sur un support d\u2019argent")],
                   "lectern": [("Un f\u00fbt dor\u00e9 tourn\u00e9", "Un f\u00fbt d\u2019argent tourn\u00e9")],
                   "quill": [("dans un support dor\u00e9 perl\u00e9", "dans un support d\u2019argent perl\u00e9"), ("un stylo dor\u00e9", "un stylo d\u2019argent")],
                   "cipher": [("un index dor\u00e9", "un index d\u2019argent")],
                   "binding": [("une couverture d\u2019or orn\u00e9e", "une couverture d\u2019argent orn\u00e9e")],
                   "rdial": [("dans un cadre dor\u00e9", "dans un cadre d\u2019argent")],
                   "rscroll": [("deux cylindres dor\u00e9s", "deux cylindres d\u2019argent")]}},
 "ht": {"gold": {"valves": [("sou yon chasi ajan", "sou yon chasi dore")], "forks": [("De dyapazon ajan", "De dyapazon dore")],
                 "drum": [("Tanbou ajan an", "Tanbou dore a")], "hcradle": [("an ajan ak emay vyol\u00e8t", "an l\u00f2 ak emay vyol\u00e8t")],
                 "starchart": [("nan bag ajan li", "nan bag dore li")]},
        "silver": {"lens": [("nan yon s\u00e8k dore", "nan yon s\u00e8k ajan"), ("sou yon sip\u00f2 dore", "sou yon sip\u00f2 ajan")],
                   "lectern": [("Yon pye dore tounen", "Yon pye ajan tounen")],
                   "quill": [("nan yon sip\u00f2 dore ak ti p\u00e8l", "nan yon sip\u00f2 ajan ak ti p\u00e8l"), ("yon plim dore", "yon plim ajan")],
                   "cipher": [("yon endis dore", "yon endis ajan")], "binding": [("yon kouv\u00e8ti l\u00f2 ak bijou", "yon kouv\u00e8ti ajan ak bijou")],
                   "rdial": [("yon ankadreman dore", "yon ankadreman ajan")], "rscroll": [("de silenn dore", "de silenn ajan")]}},
 "es": {"gold": {"valves": [("sobre un chasis de plata", "sobre un chasis dorado")], "forks": [("Dos diapasones de plata", "Dos diapasones dorados")],
                 "drum": [("El tambor de plata", "El tambor dorado")], "hcradle": [("en plata y esmalte violeta", "en oro y esmalte violeta")],
                 "starchart": [("en su anillo de plata", "en su anillo dorado")]},
        "silver": {"lens": [("en un aro dorado", "en un aro de plata"), ("en un soporte dorado", "en un soporte de plata")],
                   "lectern": [("Un pie dorado torneado", "Un pie de plata torneado")],
                   "quill": [("en un soporte dorado con perlas", "en un soporte de plata con perlas"), ("una pluma dorada", "una pluma de plata")],
                   "cipher": [("un \u00edndice dorado", "un \u00edndice de plata")], "binding": [("una cubierta de oro", "una cubierta de plata")],
                   "rdial": [("en un marco dorado", "en un marco de plata")], "rscroll": [("dos rodillos dorados", "dos rodillos de plata")]}},
 "pt": {"gold": {"valves": [("num chassi de prata", "num chassi dourado")], "forks": [("Dois diapas\u00f5es de prata", "Dois diapas\u00f5es dourados")],
                 "drum": [("O tambor de prata", "O tambor dourado")], "hcradle": [("em prata e esmalte violeta", "em ouro e esmalte violeta")],
                 "starchart": [("em seu anel de prata", "em seu anel dourado")]},
        "silver": {"lens": [("num aro dourado", "num aro de prata"), ("num suporte dourado", "num suporte de prata")],
                   "lectern": [("Um p\u00e9 dourado torneado", "Um p\u00e9 de prata torneado")],
                   "quill": [("num suporte dourado com p\u00e9rolas", "num suporte de prata com p\u00e9rolas"), ("uma caneta dourada", "uma caneta de prata")],
                   "cipher": [("um \u00edndice dourado", "um \u00edndice de prata")], "binding": [("numa capa de ouro", "numa capa de prata")],
                   "rdial": [("numa moldura dourada", "numa moldura de prata")], "rscroll": [("dois cilindros dourados", "dois cilindros de prata")]}},
 "it": {"gold": {"valves": [("su un telaio d\u2019argento", "su un telaio dorato")], "forks": [("Due diapason d\u2019argento", "Due diapason dorati")],
                 "drum": [("Il tamburo d\u2019argento", "Il tamburo dorato")], "hcradle": [("in argento e smalto viola", "in oro e smalto viola")],
                 "starchart": [("nel suo anello d\u2019argento", "nel suo anello dorato")]},
        "silver": {"lens": [("in una cornice dorata", "in una cornice d\u2019argento"), ("su un supporto dorato", "su un supporto d\u2019argento")],
                   "lectern": [("Un fusto dorato tornito", "Un fusto d\u2019argento tornito")],
                   "quill": [("in un supporto dorato perlinato", "in un supporto d\u2019argento perlinato"), ("una penna dorata", "una penna d\u2019argento")],
                   "cipher": [("un indice dorato", "un indice d\u2019argento")], "binding": [("una coperta d\u2019oro", "una coperta d\u2019argento")],
                   "rdial": [("in una cornice dorata", "in una cornice d\u2019argento")], "rscroll": [("due rulli dorati", "due rulli d\u2019argento")]}},
 "nl": {"gold": {"valves": [("op een zilveren chassis", "op een verguld chassis")], "forks": [("Twee zilveren stemvorken", "Twee vergulde stemvorken")],
                 "drum": [("De zilveren trommel", "De vergulde trommel")], "hcradle": [("in zilver en violet email", "in goud en violet email")],
                 "starchart": [("in zijn zilveren ring", "in zijn vergulde ring")]},
        "silver": {"lens": [("in een vergulde rand", "in een zilveren rand"), ("op een vergulde standaard", "op een zilveren standaard")],
                   "lectern": [("Een gedraaide vergulde standaard", "Een gedraaide zilveren standaard")],
                   "quill": [("in een vergulde standaard met parelrand", "in een zilveren standaard met parelrand"), ("een vergulde pen", "een zilveren pen")],
                   "cipher": [("een vergulde wijzer", "een zilveren wijzer")], "binding": [("in een gouden band", "in een zilveren band")],
                   "rdial": [("in een vergulde lijst", "in een zilveren lijst")], "rscroll": [("twee vergulde rollen", "twee zilveren rollen")]}},
 "de": {"gold": {"valves": [("auf einem silbernen Chassis", "auf einem vergoldeten Chassis")], "forks": [("Zwei silberne Stimmgabeln", "Zwei vergoldete Stimmgabeln")],
                 "drum": [("Die silberne Trommel", "Die vergoldete Trommel")], "hcradle": [("in Silber und violettem Email", "in Gold und violettem Email")],
                 "starchart": [("in ihrem Silberring", "in ihrem Goldring")]},
        "silver": {"lens": [("in einer vergoldeten Fassung", "in einer silbernen Fassung"), ("auf einem vergoldeten St\u00e4nder", "auf einem silbernen St\u00e4nder")],
                   "lectern": [("Ein gedrechselter vergoldeter St\u00e4nder", "Ein gedrechselter silberner St\u00e4nder")],
                   "quill": [("in einem vergoldeten St\u00e4nder mit Perlrand", "in einem silbernen St\u00e4nder mit Perlrand"), ("ein vergoldeter Stift", "ein silberner Stift")],
                   "cipher": [("ein vergoldeter Zeiger", "ein silberner Zeiger")], "binding": [("in einem goldenen Einband", "in einem silbernen Einband")],
                   "rdial": [("in einem vergoldeten Rahmen", "in einem silbernen Rahmen")], "rscroll": [("zwei vergoldeten Walzen", "zwei silbernen Walzen")]}},
}

# ---------- the descriptions as the engine holds them: each language's block, each instrument's name and description ----------
LANGS = ("en", "fr", "ht", "es", "pt", "it", "nl", "de")
starts = {k: s.index("    %s: { key:" % k) for k in LANGS}
order = sorted(LANGS, key=lambda k: starts[k])
ENTRY = re.compile(r'^ {10}(\w+): \["((?:[^"\\]|\\.)*)", "((?:[^"\\]|\\.)*)"\],?$', re.M)


def js_text(q):
    return json.loads('"' + q.replace("\\'", "'") + '"')


DESC = {}
for n, k in enumerate(order):
    a = starts[k]; b = starts[order[n + 1]] if n + 1 < len(order) else s.index("\n  };", a)
    DESC[k] = {m.group(1): js_text(m.group(3)) for m in ENTRY.finditer(s[a:b])}
TM = {}
for k in LANGS:
    TM[k] = {}
    for mt, items in TMR[k].items():
        TM[k][mt] = {}
        for iid, pairs in items.items():
            d = DESC[k][iid]
            for old, new in pairs:
                assert d.count(old) == 1, (k, iid, old, d)
                d = d.replace(old, new)
            TM[k][mt][iid] = d
# no description may still name the other metal (a word the table above does not know of)
METALWORD = {"en": r"\b(silver|gilt|gold|golden)\b", "fr": r"(argent|dor\u00e9|\bor\b|d\u2019or)", "ht": r"\b(ajan|dore|l\u00f2)\b",
             "es": r"\b(plata|dorad[oa]s?|oro)\b", "pt": r"\b(prata|dourad[oa]s?|ouro)\b", "it": r"(argento|dorat[oiae]|\boro\b|d\u2019oro)",
             "nl": r"\b(zilver\w*|vergulde?|goud\w*)\b", "de": r"(silbern\w*|Silber\w*|vergoldet\w*|golden\w*|Gold\w*)"}
seen = []
for k in LANGS:
    for iid, d in DESC[k].items():
        words = re.findall(METALWORD[k], d, re.I)
        if words and iid not in TM[k]["gold"] and iid not in TM[k]["silver"]:
            seen.append((k, iid, words))
assert not seen, seen

JS_METAL = r"""
  /* ---------- the metal (9.18, 1 January 2027): every instrument in one gold, or every one in silver ----------
     Her words: "All of the instruments need to match and have the same gold colour and be changeable from gold to silver on the 3D
     header card." One choice for every head: kept with the app's choices and on this device; told to the heads drawn live (Adamas's
     drum, Vocatio's compass, Opes's astrolabe, Fabrica's tree) by the event "ing-metal" and the attribute data-ing-metal. */
  var MKEEP = "ing-metal";
  function metal() { var m = null; try { if (W.state && W.state.ingMetal) m = W.state.ingMetal; } catch (e) {} if (!m) { try { m = localStorage.getItem(MKEEP); } catch (e) {} }
    return m === "silver" ? "silver" : "gold"; }
  function other(m) { return m === "gold" ? "silver" : "gold"; }
  function tellMetal(m) { try { D.documentElement.setAttribute("data-ing-metal", m); } catch (e) {} try { W.dispatchEvent(new CustomEvent("ing-metal", { detail: { metal: m } })); } catch (e) {} }
  function setMetal(m) { m = m === "silver" ? "silver" : "gold"; try { localStorage.setItem(MKEEP, m); } catch (e) {}
    try { if (W.state) { W.state.ingMetal = m; if (typeof W.saveState === "function") W.saveState(); } } catch (e) {} tellMetal(m); }
  function checkMetal() { var m = metal(); if (D.documentElement.getAttribute("data-ing-metal") !== m) tellMetal(m); }   /* (the app's choices may come after this script) */
  try { D.documentElement.setAttribute("data-ing-metal", metal()); } catch (e) {}
  /* the gold of the same brightness, by Day and by Night (metal.py: measured from the two recipes' spheres) */
  var GRAMP = %(GRAMP)s;
  function goldOf(r, g, b, nt) { var R = GRAMP[nt ? "n" : "d"], L = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255, x = Math.max(0, Math.min(1, L)) * (R.length - 1), i = Math.min(R.length - 2, Math.floor(x)), f = x - i, A = R[i], B = R[i + 1];
    return [A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, A[2] + (B[2] - A[2]) * f]; }
  var MCC = {};
  function mc(s, H) { if (!H || H.mt !== "gold") return s; var k = (H.nt ? "n" : "d") + s; if (MCC[k]) return MCC[k];
    var m = /rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)/.exec(s); if (!m) return s; var c = goldOf(+m[1], +m[2], +m[3], H.nt);
    return (MCC[k] = "rgba(" + Math.round(c[0]) + "," + Math.round(c[1]) + "," + Math.round(c[2]) + "," + (m[4] != null ? m[4] : "1") + ")"); }
  W.IngMetal = { get: metal, set: setMetal, toggle: function () { setMetal(other(metal())); }, goldOf: goldOf };
  /* the two sets of pictures: given whole (a trial), or in the page's own blocks, kept beside the page and fetched once (ingFill), each only
     when its metal is chosen; until then, the set already here */
  var SETS = { gold: null, silver: null }, SWAIT = {}, SBLK = { gold: "ing-scene-instruments", silver: "ing-scene-instruments-silver" };
  function setOf(m) {
    if (SETS[m]) return SETS[m]; var given = m === "silver" ? W.ING_INST_IMG_SILVER : W.ING_INST_IMG; if (given) { SETS[m] = given; return given; }
    var el = D.getElementById(SBLK[m]); if (!el) return null;
    var txt = (el.textContent || "").trim(); if (txt.length > 16 && txt.charAt(0) === "{") { try { SETS[m] = JSON.parse(txt); } catch (e) { SETS[m] = null; } return SETS[m]; }
    if (!SWAIT[m] && typeof W.ingFill === "function" && el.getAttribute("data-defer")) {
      SWAIT[m] = W.ingFill(SBLK[m]).then(function () { var s2 = (el.textContent || "").trim(); if (s2.charAt(0) === "{") { try { SETS[m] = JSON.parse(s2); } catch (e) {} }
        if (SETS[m] && makeAll()) Object.keys(HEADS).forEach(function (pg) { var H = HEADS[pg], was = H.mt; build(H); if (H.mt !== was) fadeIn(H); wake(H); }); }, function () {}); }
    return null; }
  function setNow() { var m = metal(); if (setOf(m)) return m; return SETS[other(m)] ? other(m) : m; }
  function imgs() { return SETS[setNow()] || null; }
  function lookOf(id, nt) { var S = imgs(), a = S && S[id]; return a ? (a[nt ? "night" : "day"] || a.day || null) : null; }
  /* the descriptions that name a metal, in the metal chosen */
  var TM = %(TM)s;
  function tw(id) { var w = t(id), L = TM[lang()] || TM.en, m = metal(), alt = L && L[m] && L[m][id]; return alt ? [w[0], alt] : w; }
  function fadeIn(H) { if (!H || !H.stage || still()) return; H.stage.classList.remove("ihx-mt-in"); void H.stage.offsetWidth; H.stage.classList.add("ihx-mt-in"); }
""" % {"GRAMP": json.dumps(GRAMP, separators=(",", ":")), "TM": json.dumps(TM, ensure_ascii=True, separators=(",", ":"))}

# the pictures' old reader gives way to the two sets
cut("  var IMG = null;\n  var IMGWAIT = null;\n  function imgs() {", "  function cross(a, b) {", JS_METAL.lstrip("\n"))
# a head is drawn again when its metal changes, as when the theme does
once("var id = chosen(H.pg), nt = night(); if (H.inst && H.id === id && H.nt === nt) return;\n    H.id = id; H.nt = nt;",
     "var id = chosen(H.pg), nt = night(), mt = setNow(); if (H.inst && H.id === id && H.nt === nt && H.mt === mt) return;\n    H.id = id; H.nt = nt; H.mt = mt;")
# the lines drawn live over the pictures: in the gold of the same brightness
once('gr.addColorStop(0, H.nt ? "rgba(150,146,170,.9)" : "rgba(236,234,244,.95)"); gr.addColorStop(1, H.nt ? "rgba(96,92,114,.9)" : "rgba(176,172,190,.95)");',
     'gr.addColorStop(0, mc(H.nt ? "rgba(150,146,170,.9)" : "rgba(236,234,244,.95)", H)); gr.addColorStop(1, mc(H.nt ? "rgba(96,92,114,.9)" : "rgba(176,172,190,.95)", H));')
once('g.strokeStyle = H.nt ? "rgba(178,172,200,1)" : "rgba(244,243,250,1)";', 'g.strokeStyle = mc(H.nt ? "rgba(178,172,200,1)" : "rgba(244,243,250,1)", H);')
once('else { gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.6, H.nt ? "rgba(150,146,170,1)" : "rgba(214,211,226,1)"); gr.addColorStop(1, H.nt ? "rgba(70,66,86,.9)" : "rgba(128,124,146,.95)"); }',
     'else { gr.addColorStop(0, mc("rgba(255,255,255,1)", H)); gr.addColorStop(0.6, mc(H.nt ? "rgba(150,146,170,1)" : "rgba(214,211,226,1)", H)); gr.addColorStop(1, mc(H.nt ? "rgba(70,66,86,.9)" : "rgba(128,124,146,.95)", H)); }')
# the key: in the well beside the instruments' key, moved with it when the key joins another well
once("    H.head.appendChild(panel); H.key = key; H.panel = panel;\n", "    H.head.appendChild(panel); H.key = key; H.panel = panel; H.mkey = metalKey(well, H);\n")
once("w.insertBefore(key, w.firstChild); if (oc) oc.remove();", "w.insertBefore(key, w.firstChild); if (H.mkey) w.insertBefore(H.mkey, key.nextSibling); if (oc) oc.remove();")
# the chooser's descriptions in the metal chosen, and drawn again when it changes
once('var key = lang() + "|" + chosen(H.pg);', 'var key = lang() + "|" + chosen(H.pg) + "|" + metal();')
once("PAGES[H.pg].list.forEach(function (id) { var w = t(id),", "PAGES[H.pg].list.forEach(function (id) { var w = tw(id),")
JS_KEY = r"""
  /* ---------- the metal's key: a small coin, gold or silver as the instruments are; a press turns every instrument to the other metal ---------- */
  var MKEYS = [];
  function paintMetalKey(b) { var m = metal(), w = t(m === "gold" ? "mtGold" : "mtSilver"); if (b.getAttribute("data-metal") !== m) b.setAttribute("data-metal", m);
    if (b.getAttribute("aria-label") !== w) { b.setAttribute("aria-label", w); b.title = w; } }
  function metalKey(well, H) { var b = mk("button", "ihx-mt-ck"), c = mk("span", "ihx-mt-coin"); b.type = "button"; c.setAttribute("aria-hidden", "true"); b.appendChild(c); well.appendChild(b); paintMetalKey(b); MKEYS.push(b);
    b.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); var m = other(metal()); c.classList.remove("ihx-mt-flip"); void c.offsetWidth; c.classList.add("ihx-mt-flip"); snd(); setMetal(m);
      if (H && H.ctx) H.ctx.say(t(m === "gold" ? "inGold" : "inSilver")); });
    return b; }
  /* the heads whose instrument is drawn live, not by this engine: the key alone in a corner of its own */
  var MCORN = [["career", "section.skh"], ["instrumenta", "section.skh.oa-head"], ["fabrica", "section.skh"]];
  function metalCorners() { MCORN.forEach(function (x) { var page = D.getElementById("page-" + x[0]), head = page && page.querySelector(x[1]); if (!head || head.querySelector(".ihx-mt-ck")) return;
      var corner = mk("div", "ihx-ic-corner ihx-mt-corner ihx-mt-at-" + x[0]), well = mk("div", "ihx-ic-well"); corner.appendChild(well); head.appendChild(corner); metalKey(well, null); }); }
  W.addEventListener("ing-metal", function () { MKEYS.forEach(paintMetalKey); Object.keys(HEADS).forEach(function (pg) { var H = HEADS[pg], was = H.mt; build(H); if (H.panel) { H.panel.__k = ""; paintPicker(H); } if (H.mt !== was) fadeIn(H); wake(H); }); });
  W.addEventListener("ing-lang", function () { MKEYS.forEach(paintMetalKey); });
"""
once("  /* ---------- making a head's instrument, when its page is first shown ---------- */\n",
     JS_KEY.lstrip("\n") + "\n  /* ---------- making a head's instrument, when its page is first shown ---------- */\n")
once("function makeAll() { if (!imgs()) return false;", "function makeAll() { checkMetal(); metalCorners(); if (!imgs()) return false;")
once("W.IngInst3D = { hold: HOLDAPI, make: makeAll,", "W.IngInst3D = { hold: HOLDAPI, make: makeAll, metal: metal, setMetal: setMetal,")
# the key's words, in each language's block
for k, (g, sv, ig, isv) in KEYW.items():
    i = s.index("    %s: { key:" % k); j = s.index("movement: [", i); e = s.index("\n", j)
    s = s[:e] + "\n          mtGold: %s, mtSilver: %s, inGold: %s, inSilver: %s," % tuple(json.dumps(x, ensure_ascii=True) for x in (g, sv, ig, isv)) + s[e:]
assert "THREE." not in s.replace("var THREE = null;", "")
open(p, "w", encoding="utf-8").write(s)

css += """
/* 9.18 (1 January 2027): the metal's key, a small coin beside the instruments' key, gold or silver as every instrument is; raised a
   little under the pointer, pressed in on a press, turned once like a coin when it changes (never at rest, never with Minimal motion) */
html body .ihx-mt-ck:not(#ihx-z){-webkit-appearance:none;appearance:none;width:30px;height:28px;margin:0;padding:0;border:0;border-radius:999px;display:grid;place-items:center;cursor:pointer;background:transparent;perspective:140px;transition:transform .25s ease}
html body .ihx-mt-ck:not(#ihx-z):hover{transform:translateY(-1px)}
html body .ihx-mt-ck:not(#ihx-z):active{transform:translateY(.5px) scale(.96)}
html body .ihx-mt-ck:focus-visible{outline:2px solid #8f6ad0;outline-offset:3px}
html body .ihx-mt-ck .ihx-mt-coin:not(#ihx-z){display:block;position:relative;width:15px;height:15px;border-radius:50%;
  background:radial-gradient(circle at 34% 30%,#fffaf0 0%,#ecd6b0 22%,#c9a16a 55%,#a07840 85%,#7d5a2c 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,246,222,.55),inset 0 -1px 1.5px rgba(70,44,12,.35),0 1px 1.6px rgba(46,23,100,.3)}
html body .ihx-mt-ck .ihx-mt-coin:not(#ihx-z)::after{content:"";position:absolute;inset:3.2px;border-radius:50%;border:1px solid rgba(255,244,214,.5)}
html body[data-theme="night"] .ihx-mt-ck .ihx-mt-coin:not(#ihx-z){background:radial-gradient(circle at 34% 30%,#fff8ec 0%,#e4cfb3 20%,#bb9972 52%,#8f6b40 84%,#5f4322 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,240,210,.35),inset 0 -1px 1.5px rgba(30,16,4,.45),0 1px 1.8px rgba(0,0,0,.45)}
html body[data-theme="night"] .ihx-mt-ck .ihx-mt-coin:not(#ihx-z)::after{border-color:rgba(255,236,200,.38)}
html body .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z){background:radial-gradient(circle at 34% 30%,#ffffff 0%,#eceaf2 22%,#c4c1cf 55%,#9a96a8 85%,#77738a 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,255,255,.6),inset 0 -1px 1.5px rgba(40,36,70,.3),0 1px 1.6px rgba(46,23,100,.3)}
html body .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z)::after{border-color:rgba(255,255,255,.55)}
html body[data-theme="night"] .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z){background:radial-gradient(circle at 34% 30%,#f6f4fb 0%,#cfcbdc 20%,#9d99b0 52%,#6f6b85 84%,#4d4960 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,255,255,.32),inset 0 -1px 1.5px rgba(8,6,20,.45),0 1px 1.8px rgba(0,0,0,.45)}
html body[data-theme="night"] .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z)::after{border-color:rgba(240,236,255,.36)}
html body .ihx-mt-ck .ihx-mt-coin.ihx-mt-flip:not(#ihx-z){animation:ihxMtFlip .46s cubic-bezier(.3,.7,.3,1)}
@keyframes ihxMtFlip{0%{transform:rotateY(0)}50%{transform:rotateY(90deg) scale(.92)}100%{transform:rotateY(0)}}
html body .ihx-i3-stage.ihx-mt-in{animation:ihxMtIn .38s ease}
@keyframes ihxMtIn{from{opacity:.15}to{opacity:1}}
html body[data-motion="minimal"] .ihx-mt-ck .ihx-mt-coin.ihx-mt-flip:not(#ihx-z),html body[data-motion="minimal"] .ihx-i3-stage.ihx-mt-in{animation:none}
@media (prefers-reduced-motion:reduce){html body .ihx-mt-ck .ihx-mt-coin.ihx-mt-flip:not(#ihx-z),html body .ihx-i3-stage.ihx-mt-in{animation:none}}
"""
open(c, "w", encoding="utf-8").write(css)
print("metal.py: %d descriptions in the other metal, %d key words; %s %d bytes" % (sum(len(v) for k in TM for v in TM[k].values()), len(KEYW) * 4, os.path.basename(p), len(s)))
