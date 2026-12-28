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
PH = re.compile(r"\{(?:[#nsqdtwlr]\d*|\d+)\}")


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


# 8.91 (26 December 2026): an edition without Lector (the gift and the demo, editions.has_lector) says "Reader" for every "Lector" in
# its code (editions.strip, tools/strip_comments.js --word Lector=Reader), so its page shows "Reader" where the files' lines say
# "Lector". Until 8.90 each such line was left out of that edition's languages (Lector is in WATCH, and the page names it nowhere), so
# 34 lines of What is new read in English in the gift and demo editions, in every language, and so did a key or two of the page's own.
# The owner's word (25 December 2026): "please make sure that everything in the apps are fully translated in all 8 languages". Such a
# line now travels as the page shows it: Lector is Reader in its English and in its words, as the edition renames it, nothing else.
RENAMED = ("Lector", "Reader")


def said_for(page):
    """how the page says a line of the files: as written, or, in a page that names no Lector, with Reader for Lector"""
    a, b = RENAMED
    if a in _named(page):
        return lambda t: t
    return lambda t: t.replace(a, b)


# 8.80 (24 December 2026): a line of What is new (modules/r222.js) that a page does not show is left out of that page's languages.
# Since 8.79 What is new reads in every language, and the lines for her master alone (marked "master", which
# editions._no_master_news takes out of the other editions' pages) travelled, unseen, in the full, gift and demo editions: 35 of
# them in each of the seven languages in the full edition, 26 in the gift and the demo (none named her). Phaistos, which shows a What
# is new of its own, carried some 50 of Ingenium's lines unseen in each language (make_phaistos.put_languages asks unseen_news too).
# A line is left out only when the page holds its words nowhere, in any form the page could write them, so a line whose words are
# also a label elsewhere keeps its translation.
_NEWS_LINE = re.compile(r'\[\s*"\d+\.\d+(?:\.\d+)?"\s*,\s*"((?:[^"\\]|\\.)*)"')
_NEWS = None


def news():
    """Ingenium's What is new, line by line: (its words, its words as modules/r222.js writes them)"""
    global _NEWS
    if _NEWS is None:
        src = open(os.path.join(HERE, "modules", "r222.js"), encoding="utf-8").read()
        i = src.find("var NEW=[")
        j = src.find("];", i)
        if i < 0 or j < 0:
            sys.exit("lang_build: What is new (var NEW=[ in modules/r222.js) was not found")
        _NEWS = [(json.loads('"%s"' % m.group(1)), m.group(1)) for m in _NEWS_LINE.finditer(src[i:j])]
        if not _NEWS:
            sys.exit("lang_build: What is new (modules/r222.js) has no line")
    return _NEWS


def unseen_news(page, said=None, only=None):
    """the lines of What is new whose words the page holds nowhere, each in the words the page would say it in (said: Phaistos says
    "Phaistos" where Ingenium says "Ingenium"); only: the lines worth asking about (those a language file translates)"""
    said = said or (lambda t: t)
    out = set()
    for words, raw in news():
        w = said(words)
        if only is not None and words not in only and w not in only:
            continue
        if not any(f in page for f in (w, said(raw), json.dumps(w)[1:-1], json.dumps(w, ensure_ascii=False)[1:-1])):
            out.add(w)
    return out


def data_for(code, page, edition="master", unseen=None, said=None):
    d = load(code)
    if d is None:
        return None
    check(code, d)
    absent = [w for w in WATCH if w not in _named(page)]
    mine = edition == "master"
    said = said or said_for(page)
    if unseen is None:
        unseen = unseen_news(page, said=said, only=set(d.get("x") or {}))

    def kept(part, extra=lambda k: True):
        """the part's lines as the page says them; a line the page says as written stands over one renamed to the same English"""
        out = {}
        for renamed in (False, True):
            for k, v in (d.get(part) or {}).items():
                k2, v2 = said(k), said(v)
                if (k2 != k) != renamed or k2 in out:
                    continue
                if _keep(k2 + v2, absent) and (mine or not OWNER.search(k2)) and extra(k2):
                    out[k2] = v2
        return out
    pats, seen = [], set()
    for renamed in (False, True):
        for pr in d.get("p") or []:
            k2, v2 = said(pr[0]), said(pr[1])
            if (k2 != pr[0]) != renamed or k2 in seen:
                continue
            if _keep(k2 + v2, absent) and (mine or not OWNER.search(k2)):
                pats.append([k2, v2])
                seen.add(k2)
    out = {"x": kept("x", lambda k: k not in unseen), "g": kept("g"), "p": pats}
    # 8.99: "semi" too, the semicolon as the language writes it between the parts of a line (French puts a space before it); the
    # French file had it, and no page received it until now
    for k in ("num", "time", "dates", "pad", "elide", "dnum", "and", "andBefore", "semi"):
        if k in d:
            out[k] = d[k]
    return out


# 8.99 (28 December 2026): American English. Her words (28 December 2026): "British English and American English in every app's
# language chooser". Ingenium is written in British English, and English (UK) is the language chosen until a person chooses another.
# English (US) is a language file of its own kind (lang/en-US.json, "us": 1): it holds the spellings that differ (spell, whole words
# only), a few words the United States says otherwise (phrases) and the American forms of a date. Its lines are made here, from the
# lines the other languages' files know for this page, each written in American English; only those that change are kept, with the
# lines that write a date ({d}). So, as in every other language, only the app's own lines change: what a person writes, a model's
# reply, a file's name and code are never read, and a quotation keeps the spelling of the one quoted.
_US_WORD = re.compile(r"[A-Za-z]+")
_US_KEEP = re.compile(r"\u201c[^\u201d]*\u201d|\"[^\"\n]*\"|https?://\S+|\{[^{}]*\}")


def _us_part(s, spell, phrases):
    for a, b in phrases:
        s = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(a), lambda m, b=b: b, s)

    def one(m):
        w, a, b = m.group(0), m.start(), m.end()
        before, after = (s[a - 1] if a else ""), (s[b] if b < len(s) else "")
        # a word of a file's name, an address or code keeps its spelling (colour.css, LICENCE, user_colour, #grey)
        if before and before in "/\\_@#.=" or after and after in "/\\_@=":
            return w
        if after == "." and b + 1 < len(s) and s[b + 1].isalpha():
            return w
        if len(w) > 1 and w.isupper():
            return w
        v = spell.get(w.lower())
        if v is None:
            return w
        if w == w.lower():
            return v
        if w == w[0] + w[1:].lower():
            return v[0].upper() + v[1:]
        return w
    return _US_WORD.sub(one, s)


def us_text(t, spell, phrases):
    """a line of the app in American English; a quotation, an address and a placeholder keep their words as written"""
    out, last = [], 0
    for m in _US_KEEP.finditer(t):
        out.append(_us_part(t[last:m.start()], spell, phrases))
        out.append(m.group(0))
        last = m.end()
    out.append(_us_part(t[last:], spell, phrases))
    return "".join(out)


def us_data(d, xs, gs, ps):
    """English (US) for a page: its lines made from the lines the page's other languages know (xs, gs: their English; ps: their
    patterns' English), each in American English"""
    spell, phrases = d.get("spell") or {}, [tuple(x) for x in d.get("phrases") or []]
    x, g, p = {}, {}, []
    for k in xs:
        k = k.split("|", 1)[1] if k.startswith(("page|", "key|")) else k
        v = us_text(k, spell, phrases)
        if v != k:
            x.setdefault(k, v)
    for k in gs:
        v = us_text(k, spell, phrases)
        if v != k:
            g[k] = v
    for k in ps:
        v = us_text(k, spell, phrases)
        if v != k or "{d" in k:
            p.append([k, v])
    out = {"us": 1, "x": x, "g": g, "p": p}
    if d.get("dates"):
        out["dates"] = d["dates"]
    return out


def _strip_comments(js):
    return re.sub(r"/\*(?!ING_)[\s\S]*?\*/", "", js)


def insert(page, edition):
    langs = languages()
    offer, blocks = [], []
    # the lines of What is new this page does not show, asked once for every language (each file is read again by data_for)
    asked = set()
    for L in langs:
        d = load(L["c"]) if L["c"] != "en" else None
        asked |= set((d or {}).get("x") or {})
    said = said_for(page)
    unseen = unseen_news(page, said=said, only=asked)
    made, xs, gs, ps = {}, {}, {}, {}
    for L in langs:
        if L["c"] == "en":
            continue
        raw = load(L["c"])
        if raw is None or raw.get("us"):
            continue
        dd = data_for(L["c"], page, edition, unseen, said)
        if dd is None:
            continue
        made[L["c"]] = dd
        for k in dd["x"]:
            xs.setdefault(k, 1)
        for k in dd["g"]:
            gs.setdefault(k, 1)
        for pr in dd["p"]:
            ps.setdefault(pr[0], 1)
    # English (US), from the lines the other languages know on this page
    for L in langs:
        raw = load(L["c"]) if L["c"] != "en" else None
        if raw and raw.get("us"):
            made[L["c"]] = us_data(raw, xs, gs, ps)
    for L in langs:
        if L["c"] == "en":
            offer.append(L)
            continue
        dd = made.get(L["c"])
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
