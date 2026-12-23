"""8.36 (LINGUA, 5 December 2026): the languages, written into the page (lang/lingua.js, lang/<code>.json, modules/r434.js).

Her words (5 December 2026): "I want Ingenium and Phaistos to be translated to French, Haitian Creole, Spanish, Portuguese, Italian,
Dutch and German. I want to add more languages down the line."

lang/languages.json names every language the app may speak; a language is offered once its file lang/<code>.json is there, so
adding one is one more file. Each file holds its lines keyed by the English line, as Clavis keeps its Kreyòl:
  x      the lines, whole: {"Settings": "Réglages"}
  g      sentences drawn in pieces, each piece in its place: {"Press {1} to keep it.": "Appuyez sur {1} pour la garder."}
  p      lines with changing parts: [["Part {#} of {#}", "Partie {#} sur {#}"]]; {#} a number as written, {n} a quantity (written as the
         language writes numbers), {s} words (translated when they are a line of their own), {q} words in quotes, {d} a date and {t} a
         time (both written as the language writes them), {l} a list of names (8.37: each name read as a line of its own, the
         last two joined by the file's "and"); two of a kind are numbered ({s1}, {s2}) and may change places
  and    the word that joins the last two names of a list ("et", "ak")
  andBefore  (8.69) another word for it before some sounds, each [the start of the last name, as a pattern; the word]: Spanish "e"
         before an i sound, Italian "ed" before an e
  num    how numbers are written (dec, grp, four: whether a four-figure number is grouped)
  time   how a time is written ({H}:{M})
  dates  the months, the days and the forms of a date ({W} {D} {M} {Y})
insert(page, edition) puts each language's file into the page, then lingua.js, right after the loading page, so even the loading
page speaks the language chosen. An edition that does not name a thing (Lector, Clavis, the owner's apps) carries no line that names
it. The build stops on a line whose placeholders do not match its English."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LANG = os.path.join(HERE, "lang")
# names some editions do not carry: a line that names one is left out of an edition whose page does not name it
WATCH = ["Lector", "Clavis", "Carpe Diem", "The Forge", "Forge", "Inkwell", "Lakay", "Tabula", "Abacus", "Imago", "Scriba", "Fontes",
         "Vocatio", "Fabrica", "Career Studio", "Author Studio", "Phaistos", "Lares", "Nexus", "Yannie", "Offline Project"]  # 8.51: Lares, the name Nexus has had since its 0.11
# 8.39 (8 December 2026): and in every edition but the master, no line that names her own devices or her Offline Project's apps, even
# where the edition's page names them otherwise: until 8.39 the master's lines "Pair your Mac mini (and your other computers) ..." and
# the like travelled, unseen, in the French and Kreyol of the full, gift and demo editions (editions._HER_DEVICES words them for others)
OWNER = re.compile(r"\b[Yy]our (?:Mac mini|MacBook|HP laptop|Fire tablet)\b|on the HP laptop|Offline Project's apps")
PH = re.compile(r"\{(?:[#nsqdtwl]\d*|\d+)\}")


def languages():
    return json.load(open(os.path.join(LANG, "languages.json"), encoding="utf-8"))


def load(code):
    p = os.path.join(LANG, code + ".json")
    if not os.path.exists(p):
        return None
    d = json.load(open(p, encoding="utf-8"))
    return d


# 8.74 (23 December 2026): her own list of ways of working (modules/r327.js, HERS and LATER) is hers alone. It is seeded in her master
# copy only and stays in her own words, so no language file may hold a line of it. In 8.73 ten of its lines came into the seven files
# with the rest of a batch, and so travelled into the full, gift and demo editions and into Phaistos. The list is read from r327 itself,
# so this file never repeats it, and the build stops on any line of it.
def _her_ways():
    p = os.path.join(HERE, "modules", "r327.js")
    if not os.path.exists(p):
        return set()
    src = open(p, encoding="utf-8").read()
    # a line that is also, word for word, in a line of What is new (modules/r222.js) is the app's own public text, not hers alone:
    # one line of her list opens the What is new line of 7.53, which every edition has carried since 7.53
    q = os.path.join(HERE, "modules", "r222.js")
    wn = open(q, encoding="utf-8").read() if os.path.exists(q) else ""
    out = set()
    for name, at in (("HERS", 0), ("LATER", 1)):
        i = src.find("var %s=" % name)
        if i < 0:
            continue
        j = src.find("];", i)
        body = re.sub(r"/\*[\s\S]*?\*/", "", src[i + len(name) + 5:j + 1])
        for row in json.loads(body):
            t = re.sub(r"\s+", " ", str(row[at])).strip()
            if len(t) >= 12 and t not in wn and json.dumps(t, ensure_ascii=False)[1:-1] not in wn:
                out.add(t)
    return out


_HER_WAYS = None


def check(code, d):
    global _HER_WAYS
    if _HER_WAYS is None:
        _HER_WAYS = _her_ways()
    bad = []
    keys = list((d.get("x") or {}).keys()) + list((d.get("g") or {}).keys()) + [pr[0] for pr in d.get("p") or [] if isinstance(pr, list) and pr]
    hers = [k for k in keys if re.sub(r"\s+", " ", k).strip() in _HER_WAYS]
    if hers:
        bad.append("%d line(s) of her own list of ways of working (modules/r327.js): her list stays in her master, in her words" % len(hers))
    for k, v in (d.get("x") or {}).items():
        if not isinstance(v, str) or not v.strip():
            bad.append("x %r: empty" % k)
    for k, v in (d.get("g") or {}).items():
        a, b = re.findall(r"\{\d+\}", k), re.findall(r"\{\d+\}", v)
        if a != b:
            bad.append("g %r: its pieces {1}, {2} ... must stand in the same order in %r" % (k, v))
    for pr in d.get("p") or []:
        if not (isinstance(pr, list) and len(pr) == 2):
            bad.append("p %r: not a pair" % (pr,))
            continue
        a, b = sorted(PH.findall(pr[0])), sorted(PH.findall(pr[1]))
        if a != b:
            bad.append("p %r: its parts %s are not those of %r (%s)" % (pr[0], a, pr[1], b))
        for nm in set(PH.findall(pr[0])):
            if PH.findall(pr[0]).count(nm) > 1 and not re.search(r"\d\}$", nm):
                bad.append("p %r: %s twice; number them ({s1}, {s2})" % (pr[0], nm))
    if bad:
        sys.exit("lang/%s.json:\n  " % code + "\n  ".join(bad[:40]))


def _named(page):
    bare = re.sub(r'(<script type="(?:text/plain|ingenium/[\w-]+|application/json)"[^>]*>)(.*?)(</script>)', r"\1\3", page, flags=re.S)
    return {w for w in WATCH if w in bare}


def _keep(text, absent):
    return not any(w in text for w in absent)


def data_for(code, page, edition="master"):
    d = load(code)
    if d is None:
        return None
    check(code, d)
    absent = [w for w in WATCH if w not in _named(page)]
    mine = edition == "master"
    out = {"x": {k: v for k, v in (d.get("x") or {}).items() if _keep(k + v, absent) and (mine or not OWNER.search(k))},
           "g": {k: v for k, v in (d.get("g") or {}).items() if _keep(k + v, absent) and (mine or not OWNER.search(k))},
           "p": [pr for pr in (d.get("p") or []) if _keep(pr[0] + pr[1], absent) and (mine or not OWNER.search(pr[0]))]}
    for k in ("num", "time", "dates", "pad", "elide", "dnum", "and", "andBefore"):
        if k in d:
            out[k] = d[k]
    return out


def _strip_comments(js):
    return re.sub(r"/\*(?!ING_)[\s\S]*?\*/", "", js)


def insert(page, edition):
    langs = languages()
    offer, blocks = [], []
    for L in langs:
        if L["c"] == "en":
            offer.append(L)
            continue
        dd = data_for(L["c"], page, edition)
        if dd is None:
            continue
        offer.append(L)
        j = json.dumps(dd, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\u0021--")
        blocks.append('<script type="application/json" id="ing-lang-%s">%s</script>' % (L["c"], j))
    js = open(os.path.join(LANG, "lingua.js"), encoding="utf-8").read()
    if "</script" in js.lower() or "<!--" in js:
        sys.exit("lang/lingua.js: it must not hold </script or <!--")
    if js.count("/*ING_LANGS*/[]") != 1:
        sys.exit("lang/lingua.js: its place for the languages is not there once")
    js = js.replace("/*ING_LANGS*/[]", json.dumps(offer, ensure_ascii=False, separators=(",", ":")))
    if edition != "master":
        js = _strip_comments(js)
    # the loading page (boot/splash.html) is the first thing in the body; its own script is its last part
    if page.count('<div id="ing-boot"') != 1:
        sys.exit("lang_build: the loading page is not in the page once")
    b = page.find('<div id="ing-boot"')
    e = page.find("</script>", b)
    # its seal's two pictures are written inside it, so it is some 120 KB; its one script is the first to close after it
    if e < 0 or e - b > 400000 or page[b:e].count("<script") != 1:
        sys.exit("lang_build: the loading page's script was not found")
    e += len("</script>")
    add = "\n" + "\n".join(blocks) + ("\n" if blocks else "") + '<script id="ing-lingua">' + js + "</script>\n"
    return page[:e] + add + page[e:], [L["c"] for L in offer]
