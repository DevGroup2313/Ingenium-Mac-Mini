"""Phaistos (28 November 2026): her app for her parents, made from Ingenium's Gift edition.

Her words: "I want to make a simplified version of Ingenium for my parents that contains less features and pages and just has the chat
pages and the mentes and possibly the Concordia page"; "Phastos is the baby of Ingenium. It is a lighter and much more simplified and
user-friendly version"; "I don't want any mention of Ingenium, this is an entirely new app with its own look and identity"; "I want for
Phaistos to have a sign-in/sign-out system that Ingenium has but redesigned and repurposed for Phaistos. Please give me full and exact
parity with Ingenium"; "it needs its own unique sign-in page that is not the same Orbit as Ingenium".

The Gift edition carries nothing of its owner's (no plans, rules, devices, apps or owner functions), so Phaistos carries nothing of hers
either. What this adds, at build time and nothing more:
  - its colours: the white and lemon mist she loved, a true soft yellow (look.css; every purple of the page moved to that palette by its
    lightness, the lettering a plain dark grey), by day and by night;
  - its name, its icons and its layered 3D logo (logos3.json, phl.js), its wordmark (wordmark.svg);
  - its pages (Chat and Code, Mentes and Concordia, the Guide and Settings; the Guide's chapters its own), its welcome words;
  - its own sign-in, the Courtyard (court.css): the same sign-in, sign-out, profiles, guest, record and second person as Ingenium's,
    drawn as Phaistos's own; window.ING_ORBIT_ADD gives the second person's tablet.

  - no purple anywhere (2): her words, "I don't want to see any purple inside of Phaistos, please take this seriously!"
    no_purple.py reads every colour the page writes, in every notation, and every picture it carries, and moves each purple to
    Phaistos's palette; guard.js does the same for what is drawn on a canvas as the app runs; the build stops if a purple is left;
  - its logo wherever the page it is made from showed its own seal (2): the first picture while the app opens, the window's icons
    by day and by night, the seals drawn on canvases, the layered seal and the flat crest; all from icons/<logo>/ (make_icons.js).

    python3 make_phaistos.py <ingenium_gift.html> <phaistos.html> [logo key, default tripod]
"""
import base64, hashlib, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import no_purple as NP  # noqa: E402
VERSION = "2"
LEDE = "Your quiet place on this device to talk, write code and choose the minds that help you."
INK, INK2, INK3, SHADE = "#2a251c", "#5f574a", "#8f8575", "110,80,16"
# her words (28 November): "gold to match the logo colour with some light pastel yellow colour accents and white acrylic design weaved into it":
# a warm white ground, white acrylic surfaces, pastel yellow accents, and the logo's own polished gold (logos3.py's GOLD_FLAT)
# (the pastel is champagne, cut from the logo's own gold hue, so every yellow agrees with the gold; by night, black lacquer)
P = dict(bg="#fbf8f0", side="#ffffff", top="#ffffff", card="#ffffff", key="#fbefd0", edge="#d8ae48", gold="#b8892a", deep="#8a6214")


def rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def rgbs(h):
    return "%d,%d,%d" % rgb(h)
def mix(a, b, t):
    a, b = rgb(a), rgb(b); return "#%02x%02x%02x" % tuple(max(0, min(255, round(a[i] + (b[i] - a[i]) * t))) for i in range(3))


def variables(p):
    W, bg, card, key, edge, gold, deep = "#ffffff", p["bg"], p["card"], p["key"], p["edge"], p["gold"], p["deep"]
    d = {"serif": "-apple-system,BlinkMacSystemFont,\"Segoe UI\",Inter,\"Helvetica Neue\",Arial,sans-serif", "accent": deep, "accent-deep": "#6f4e0e", "accent-bright": gold,
         "accent-soft": "rgba(242,210,122,0.32)", "accent-softer": "rgba(242,210,122,0.16)", "accent-line-rgb": rgbs(edge),
         "fill-hi": "#fff6d6", "fill-mid": "#f2d27a", "fill-lo": edge,
         "bg": bg, "bg-2": "#f6f1e3", "card": card, "card-hi": W, "card-lo": "#fbf8ef", "cl-solid": "#fffdf8",
         "ink-1": INK, "ink-2": INK2, "ink-3": INK3, "ink-body": INK, "hairline": "rgba(150,112,30,0.14)", "hairline-soft": "rgba(150,112,30,0.08)",
         "glass": "rgba(255,255,255,0.74)", "glass-strong": "rgba(255,255,255,0.92)", "glass-border": "rgba(150,112,30,0.12)",
         "input-bg": "rgba(255,255,255,0.8)", "input-bg-hi": W, "face-a": W, "face-b": "#fdfaf1",
         "rim-a": "rgba(255,255,255,.95)", "rim-m": "rgba(150,112,30,.10)", "rim-b": "rgba(150,112,30,.18)", "glint": "rgba(255,255,255,.95)",
         "glint-lo": "rgba(150,112,30,.05)", "well-a": "rgba(150,112,30,.08)", "well-b": "rgba(255,255,255,.8)", "cast-rgb": SHADE, "fam-rgb": SHADE,
         "jewel-a": "#fff6d6", "jewel-m": "#f2d27a", "jewel-b": gold, "jewel-rim-a": "rgba(255,255,255,.9)", "jewel-rim-b": "rgba(110,80,16,.35)",
         "gold-ink": deep, "gold-line": edge, "gold-ring": "rgba(216,174,72,.45)", "gold-soft": "rgba(242,210,122,.25)",
         "ph-key": key, "ph-keyhi": "#fff8dc", "ph-keylo": "#fde9a6", "ph-edge": "#c99a33", "ph-keyink": "#3d2c06", "ph-word": INK, "ph-acc": deep,
         "ph-top": "rgba(255,255,255,.78)", "ph-side": "rgba(255,255,255,.62)"}
    nbg = "#13110d"
    n = {"accent": "#f2d27a", "accent-deep": edge, "accent-bright": "#fff1bd", "accent-soft": "rgba(242,210,122,0.18)", "accent-softer": "rgba(242,210,122,0.09)",
         "accent-line-rgb": "242,210,122", "fill-hi": "#fff1bd", "fill-mid": "#f2d27a", "fill-lo": edge, "bg": nbg, "bg-2": "#1d1a13", "card": "#221f17",
         "card-hi": "#2a261c", "card-lo": "#1a1812", "cl-solid": "#24211a", "ink-1": "#f6efd9", "ink-2": "#d8cfb6", "ink-3": "#a89e86", "ink-body": "#efe7cf",
         "hairline": "rgba(242,210,122,0.14)", "hairline-soft": "rgba(242,210,122,0.08)", "glass": "rgba(36,32,24,0.74)", "glass-strong": "rgba(36,32,24,0.94)",
         "glass-border": "rgba(242,210,122,0.14)", "input-bg": "rgba(0,0,0,0.3)", "input-bg-hi": "rgba(0,0,0,0.4)", "face-a": "#2a261c", "face-b": "#211e16",
         "cast-rgb": "0,0,0", "ph-key": "#3a321d", "ph-keyhi": "#4a3f22", "ph-keylo": "#3a321d", "ph-edge": "#8a6214", "ph-keyink": "#fff1c2",
         "ph-word": "#f6efd9", "ph-acc": "#f2d27a", "ph-top": "rgba(28,25,18,.8)", "ph-side": "rgba(32,29,21,.68)"}
    return d, n


def fixed(p):
    """the purples the page uses most, moved first: its jewel purple to the logo's deep gold, its purple-tinted shades to warm ones,
    its pale lilacs to white and pastel yellow"""
    W, key, edge, bg, card, gold, deep = "#ffffff", p["key"], p["edge"], p["bg"], p["card"], p["gold"], p["deep"]
    return [("#6a3fb5", deep), ("#6A3FB5", deep), ("106,63,181", rgbs(edge)), ("106, 63, 181", rgbs(edge)), ("#4e2c8a", "#6f4e0e"), ("#8a63d2", gold),
            ("#7348be", gold), ("#5d37a1", deep), ("#4b2a86", "#6f4e0e"), ("#3a2070", "#4a3510"), ("#9a7ddc", "#e2bd62"),
            ("#7a56c8", gold), ("179,155,234", rgbs("#f2d27a")), ("#b39bea", "#f2d27a"), ("42,20,80", SHADE), ("40,22,68", SHADE), ("34,26,46", SHADE),
            ("60,30,110", SHADE), ("59,32,102", SHADE), ("71,43,127", SHADE), ("#221a2e", INK), ("#2b2438", INK), ("#4a4358", INK2), ("#6c6579", INK3),
            ("#f5f3f7", bg), ("#efeaf4", "#f6f1e3"), ("#faf8fc", card), ("#eee8f4", "#fbf8ef"), ("#f4f0fa", card), ("#f9f7fc", "#fffdf8"),
            ("#fbfafd", W), ("#efe9f7", key), ("#f3eefb", "#fffaea")]


def by_lightness(p, L):
    """a purple of this lightness, in Phaistos's palette: white, then pastel yellow, then the logo's gold, then its deep gold, then the ink"""
    W = "#ffffff"
    if L >= 0.92: return mix("#fffdf8", W, min(1, (L - 0.92) / 0.08))
    if L >= 0.80: return mix(p["key"], "#fffdf8", (L - 0.80) / 0.12)
    if L >= 0.62: return mix("#e2bd62", p["key"], (L - 0.62) / 0.18)
    if L >= 0.42: return mix(p["deep"], "#e2bd62", (L - 0.42) / 0.20)
    if L >= 0.25: return mix("#4a3510", p["deep"], (L - 0.25) / 0.17)
    return mix("#16130d", INK, L / 0.25)


def once(s, old, new, what):
    n = s.count(old)
    if n != 1:
        sys.exit("make_phaistos.py: %s: found %d times, not once" % (what, n))
    return s.replace(old, new)


def in_head(s, old, new, what):
    """once, in the page's own head (the same line can stand again further on, inside a copy the page keeps of itself)"""
    k = s.find("</head>")
    n = s[:k].count(old)
    if n != 1:
        sys.exit("make_phaistos.py: %s: found %d times in the head, not once" % (what, n))
    return s[:k].replace(old, new) + s[k:]


def pictures_of(key):
    """Phaistos's own pictures for this logo, at the sizes the page needs (from icons/<key>/, made by make_icons.js)"""
    from PIL import Image
    d = os.path.join(HERE, "icons", key)
    for f in ("icon_1024.png", "logo_1024.png"):
        if not os.path.exists(os.path.join(d, f)):
            sys.exit("make_phaistos.py: icons/%s/%s is missing: run  node make_icons.js %s" % (key, f, key))
    icon = Image.open(os.path.join(d, "icon_1024.png")).convert("RGBA")
    logo = Image.open(os.path.join(d, "logo_1024.png")).convert("RGBA")

    def url(im, n, kind="PNG"):
        b = io.BytesIO()
        x = im.resize((n, n), Image.LANCZOS)
        # its own pictures too are read for purple: an edge where the gold meets nothing can leave a stray tinted pixel
        import numpy as np
        clean = NP.recolour_array(np.asarray(x.convert("RGBA")).copy())
        if clean is not None:
            x = Image.fromarray(clean, "RGBA")
        if kind == "PNG":
            x.save(b, "PNG", optimize=True)
        else:
            x.save(b, "WEBP", lossless=True, quality=100, method=6)
        return "data:image/%s;base64,%s" % (kind.lower(), base64.b64encode(b.getvalue()).decode("ascii"))
    return dict(icon64=url(logo, 64), icon180=url(icon, 180), icon512=url(logo, 512), logo208=url(logo, 208), logo512=url(logo, 512),
                logo700=url(logo, 700, "WEBP"), tile512=url(icon, 512))


B64 = r"[A-Za-z0-9+/]+={0,2}"


def swap(s, rx, new, what, log):
    """Ingenium's own picture of itself, given way to Phaistos's: every place it stands (the page keeps copies of some parts)"""
    s, n = re.subn(rx, new, s)
    log("  %-58s %d" % (what, n))
    if n == 0:
        sys.exit("make_phaistos.py: %s: not found" % what)
    return s


def own_pictures(s, pic, log):
    log("Phaistos's logo in the places Ingenium's seal stood:")
    s = swap(s, r'var I=\{"day": \["data:image/png;base64,' + B64 + r'", "data:image/png;base64,' + B64 + r'"\], "night": \["data:image/png;base64,'
             + B64 + r'", "data:image/png;base64,' + B64 + r'"\]\}',
             lambda m: 'var I=' + json.dumps({"day": [pic["icon64"], pic["icon180"]], "night": [pic["icon64"], pic["icon180"]]}),
             "the window's first icons, by day and by night", log)
    s = swap(s, r'(<img alt="" width="104" height="104" src=")data:image/png;base64,' + B64 + r'(" data-night=")data:image/png;base64,' + B64 + '"',
             lambda m: m.group(1) + pic["logo208"] + m.group(2) + pic["logo208"] + '"', "the picture while the app opens", log)
    s = swap(s, r'var ICON=\{"day": "data:image/png;base64,' + B64 + r'", "night": "data:image/png;base64,' + B64 + r'"\}',
             lambda m: 'var ICON=' + json.dumps({"day": pic["logo512"], "night": pic["logo512"]}), "the seal drawn on canvases (and the window's icons)", log)
    for k in ("ingenium", "ingeniumN"):
        s = swap(s, r'"%s":\[\{"z":0,"src":"data:image/png;base64,' % k + B64 + r'"\}(?:,\{"z":[0-9.]+,"src":"data:image/png;base64,' + B64 + r'"\})*\]',
                 lambda m: '"%s":[{"z":0,"src":"%s"}]' % (k, pic["logo512"]), "the layered seal (%s)" % k, log)
        s = swap(s, r'"%s":"data:image/webp;base64,' % k + B64 + '"', lambda m: '"%s":"%s"' % (k, pic["logo700"]), "the flat crest (%s)" % k, log)
    return s


# words that speak of purple, and names of purple things, where Phaistos shows them
WORDS = [("Not sure what to do? Press the large purple key.", "Not sure what to do? Press the large yellow key."),
         ('OWN=["Trained in Mentes","Amethyst",', 'OWN=["Trained in Mentes","Onyx",'),
         ('["DeepSeek","Indigo",', '["DeepSeek","Slate",')]
# colours chosen one by one, where moving by lightness alone would lose a difference that matters
CHOSEN = [('color:"#708"', 'color:"#1e3a8a"'),                     # the code's keywords: navy (CodeMirror's own were purple)
          ('color:"#219"', 'color:"#8a6100"'),                     # its atoms, true and false, links: dark gold
          ('color:"#30a"', 'color:"#0b5d7a"'),                     # its local names: dark sea blue
          ('backgroundColor:"#ff00ff8a"', 'backgroundColor:"#f2c94c8a"'),   # the chosen search match: gold, not magenta
          ('background:"#75d"', 'background:"#d4a62a"'),           # a changed line's mark
          ('.ic-ingenium .tok-propertyName{color:#8b2f6f}', '.ic-ingenium .tok-propertyName{color:#8a4b14}'),
          ('.ic-ingenium.ic-dark .tok-propertyName{color:#f0a6d8}', '.ic-ingenium.ic-dark .tok-propertyName{color:#f0c08a}'),
          ('["#f3c9d6","#d9a2c9","#5b2147"]', '["#f6d5c6","#e2a98c","#6b301a"]'),   # a profile's colour: terracotta for mauve
          ('["#b0578f","#f0b3d8"]', '["#b8693a","#f3c9a6"]')]                       # copper for berry


def replace_each(s, pairs, what, log):
    for a, b in pairs:
        n = s.count(a)
        if n:
            s = s.replace(a, b)
        log("  %s: %-60s %d" % (what, a[:60], n))
    return s


def build(gift, out, key="tripod", log=print):
    s = open(gift, encoding="utf-8").read()
    m = re.search(r'var ING_EDITION="(\w+)"', s)
    if not m or m.group(1) != "gift":
        sys.exit("make_phaistos.py: Phaistos is made from the Gift edition alone (this page is %r)" % (m.group(1) if m else None))
    v = re.search(r'var ING_VERSION="([0-9.]+)"', s).group(1)
    if "ING_ORBIT_ADD" not in s:
        print("make_phaistos.py: this Gift edition (%s) is older than 8.13: no tablet for a second person yet" % v)
    logos = json.load(open(os.path.join(HERE, "logos3.json"), encoding="utf-8"))
    if key not in logos:
        sys.exit("make_phaistos.py: no logo named %r (%s)" % (key, ", ".join(logos)))
    pic = pictures_of(key)
    # its own pictures first, then its words, then every colour and every picture moved off purple
    s = own_pictures(s, pic, log)
    # the window's icons stay the ones set in its head (the logo alone; the tile only for an iPhone or iPad's home screen): the page's own
    # redrawing of them, at each change of theme, stands aside in Phaistos
    n = s.count("function ingSyncIcons(){try{")
    if not n:
        sys.exit("make_phaistos.py: the page's icon redrawing was not found")
    s = s.replace("function ingSyncIcons(){try{", 'function ingSyncIcons(){if(window.ING_APP==="phaistos")return;try{')
    log("  the icons kept as set (the page's redrawing stands aside)        %d" % n)
    s = replace_each(s, WORDS, "words", log)
    s = replace_each(s, CHOSEN, "colours", log)
    for a, b in fixed(P):
        s = s.replace(a, b)
    pal = NP.Palette(lambda L: by_lightness(P, L))
    s = NP.text(s, pal)
    s, changed = NP.pictures(s, pal, log)
    log("pictures moved off purple: %d SVG, %d PNG/WebP/JPEG" % tuple(changed))
    d, n = variables(P)
    css = "html:root{" + ";".join("--%s:%s" % kv for kv in d.items()) + "}" + 'html body[data-theme="night"]{' + ";".join("--%s:%s" % kv for kv in n.items()) + "}"
    look = open(os.path.join(HERE, "look.css"), encoding="utf-8").read()
    court = open(os.path.join(HERE, "court.css"), encoding="utf-8").read()
    L = logos[key]
    word = open(os.path.join(HERE, "wordmark.svg"), encoding="utf-8").read().strip()
    phl = open(os.path.join(HERE, "phl.js"), encoding="utf-8").read()
    run = open(os.path.join(HERE, "runtime.js"), encoding="utf-8").read()
    emb = json.load(open(os.path.join(HERE, "emblems.json"), encoding="utf-8"))
    design = open(os.path.join(HERE, "design.css"), encoding="utf-8").read()
    run = (run.replace("/*PHX_LOGO*/null", json.dumps(L)).replace('/*PHX_WORD*/""', json.dumps(word)).replace('/*PHX_LEDE*/""', json.dumps(LEDE))
           .replace("/*PHX_EMB*/null", json.dumps(emb, separators=(",", ":"))))
    # its name, its icons, its colour in the window's frame
    s = once(s, "document.write('<link rel=\"icon\" type=\"image/png\" sizes=\"64x64\" href=\"'+I[0]+'\"><link rel=\"apple-touch-icon\" sizes=\"180x180\" href=\"'+I[1]+'\">');",
             "", "Ingenium's own icons")
    icons = ('<link rel="icon" type="image/png" sizes="64x64" href="%s"><link rel="icon" type="image/png" sizes="512x512" href="%s">'
             '<link rel="apple-touch-icon" sizes="180x180" href="%s">' % (pic["icon64"], pic["icon512"], pic["icon180"]))
    k = s.find("</head>")
    head, n = re.subn(r'<meta name="theme-color" content="[^"]*">', '<meta name="theme-color" content="%s">' % P["bg"], s[:k])
    if n != 1:
        sys.exit("make_phaistos.py: the window's colour: found %d times in the head, not once" % n)
    s = head + s[k:]
    s = in_head(s, '<meta name="apple-mobile-web-app-title" content="Ingenium">', '<meta name="apple-mobile-web-app-title" content="Phaistos">', "the home screen's name")
    s = in_head(s, '<meta name="application-name" content="Ingenium">', '<meta name="application-name" content="Phaistos">', "the app's name")
    s = in_head(s, "<title>Ingenium</title>", "<title>Phaistos</title>", "the title")
    s = in_head(s, '<meta name="ingenium-build" content="">',
             '<meta name="ingenium-build" content=""><meta name="version" content="%s"><meta name="phaistos-build" content="%s">' % (VERSION, VERSION) + icons, "the build's mark")
    # before anything of the page runs: what it is, and that it asks for the second person's tablet
    stops = json.dumps([by_lightness(P, i / 100) for i in range(101)])
    guard = open(os.path.join(HERE, "guard.js"), encoding="utf-8").read().replace("/*PHX_STOPS*/[]", stops)
    s = in_head(s, '<meta charset="utf-8">', '<meta charset="utf-8">\n<script id="phaistos-boot">window.ING_APP="phaistos";window.ING_ORBIT_ADD=true;\n'
                + guard.replace("</script", "<\\/script") + '</script>', "the page's first line")
    i = s.find("</head>")
    s = s[:i] + '<style id="phaistos-look">' + css + "\n" + look + "\n" + court + "</style>\n" + s[i:]
    i = s.rfind("</body>")
    s = (s[:i] + '<style id="phaistos-design">' + design + '</style>\n<script id="phaistos-phl">' + phl.replace("</", "<\\/") + "</script>\n<script id=\"phaistos-run\">"
         + run.replace("</script", "<\\/script") + "</script>\n" + s[i:])
    left = NP.check(s)
    if left:
        for what, at in left[:40]:
            log("  purple left: %s at %d: %s" % (what, at, re.sub(B64, "<b64>", s[max(0, at - 80):at + 60]).replace("\n", " ")[:200]))
        sys.exit("make_phaistos.py: %d purples left; Phaistos is not written" % len(left))
    log("no purple left: every colour written and every picture read again")
    open(out, "w", encoding="utf-8").write(s)
    h = hashlib.sha256(s.encode("utf-8")).hexdigest()
    print("Phaistos %s from the Gift edition of Ingenium %s: %s, %d bytes, sha256 %s, logo %s" % (VERSION, v, out, len(s.encode("utf-8")), h, L["name"]))
    return h


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "tripod")
