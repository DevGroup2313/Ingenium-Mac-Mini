"""The Offline Project's hall in every language her apps speak (her words, 29 December 2026: "translate the Offline Project apps into
all 8 languages that the apps are available in as well as both American English and British English for full parity and consistency").

  python3 lang_tool.py mark    gives each block of words in the hall's parts a key of its own (data-t), made from its English words,
                               and writes lang/en.json, the English of every block (British English: the hall's own)
  python3 lang_tool.py build   checks each language's file against the English (every key there, the same marks inside each block)
                               and writes parts/lang.js, which assemble.py puts into the page

A block is a heading, a paragraph, a list item, a caption, a table cell, a small capital line, a key or a role name that holds words and
holds no other block; its words may carry marks (emphasis, a link, a note). A block painted from the table of words (data-i18n) is left
to that table. English (US) is made from the English by the spelling list below, unless lang/en-US.json gives a block its own words."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = ["hall.html", "body_top.html", "body_bottom.html"]
LANGS = ["en", "en-US", "fr", "ht", "es", "pt", "it", "nl", "de"]
UNIT = re.compile(r"<(h1|h2|h3|h4|p|li|figcaption|th|td|summary|q|blockquote|a|span|b|div)\b([^>]*)>", re.I)
BLOCKY = {"h1", "h2", "h3", "h4", "p", "li", "figcaption", "th", "td", "summary", "q", "blockquote"}  # 9.19: and the quotations
SMALL_CLASS = re.compile(r'class="[^"]*\b(caps|role|key|title-line|eyebrow|lede|sub|kicker|tag|chip|note|cap)\b')


def fnv(s):
    h = 2166136261
    for ch in s.encode("utf-8"):
        h ^= ch
        h = (h * 16777619) & 0xFFFFFFFF
    out, n = "", h
    while True:
        n, r = divmod(n, 36)
        out = "0123456789abcdefghijklmnopqrstuvwxyz"[r] + out
        if n == 0:
            return out


def norm(inner):
    return re.sub(r"\s+", " ", inner).strip()


def blocks(src):
    """each block: (start of its opening tag, end of its opening tag, end of its inner words, tag, attributes)"""
    out = []
    for m in UNIT.finditer(src):
        tag, attrs = m.group(1).lower(), m.group(2)
        if tag not in BLOCKY and not SMALL_CLASS.search(attrs):
            continue
        if "data-i18n" in attrs or re.search(r'\bid="(roomTitle|roomAbout|roomLine|roomDate|veilTitle|veilLine|builds)"', attrs):
            continue  # painted from the table of words, or by the script (each room's own name and words)
        # the matching close tag, counting nested tags of the same name
        depth, i = 1, m.end()
        pat = re.compile(r"<(/?)%s\b[^>]*>" % tag, re.I)
        while depth:
            n = pat.search(src, i)
            if not n:
                break
            depth += -1 if n.group(1) else 1
            i = n.end()
        if depth:
            continue
        close = src.rfind("</", 0, i)
        inner = src[m.end():close]
        if not re.search(r"[A-Za-zÀ-ÿ]{2}", html.unescape(re.sub(r"<[^>]+>", " ", inner))):
            continue
        if re.search(r"<(h1|h2|h3|h4|p|li|figcaption|th|td|div|ul|ol|section|table)\b", inner, re.I):
            continue  # holds other blocks: its children are the blocks
        if re.search(r'data-i18n="', inner):
            continue
        out.append((m.start(), m.end(), close, tag, attrs, inner))
    # a block inside another block (a key inside a paragraph): the outer one is the block
    keep = []
    for b in out:
        if any(o[1] <= b[0] and b[2] <= o[2] and o is not b for o in out):
            continue
        keep.append(b)
    return keep


def mark():
    en = {}
    for name in PARTS:
        p = os.path.join(HERE, "parts", name)
        src = open(p, encoding="utf-8").read()
        edits = []
        for (a, b, c, tag, attrs, inner) in blocks(src):
            key = "t" + fnv(norm(inner))
            en[key] = norm(inner)
            m = re.search(r'\sdata-t="([^"]*)"', attrs)
            if m and m.group(1) == key:
                continue
            new_attrs = re.sub(r'\sdata-t="[^"]*"', "", attrs) + ' data-t="%s"' % key
            open_tag = src[a:b]
            edits.append((a, b, open_tag[:len(tag) + 1] + new_attrs + ">"))
        for a, b, t in sorted(edits, reverse=True):
            src = src[:a] + t + src[b:]
        open(p, "w", encoding="utf-8").write(src)
        print("%-18s %3d blocks, %d keyed now" % (name, len(blocks(src)), len(edits)))
    json.dump(en, open(os.path.join(HERE, "lang", "en.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    print("lang/en.json:", len(en), "blocks,", sum(len(v) for v in en.values()), "characters")


NATIVE = {"en": "English (UK)", "en-US": "English (US)", "fr": "Français", "ht": "Kreyòl", "es": "Español", "pt": "Português", "it": "Italiano",
          "nl": "Nederlands", "de": "Deutsch"}
TAG = {"en": "en-GB", "en-US": "en-US", "fr": "fr", "ht": "ht", "es": "es", "pt": "pt-BR", "it": "it", "nl": "nl", "de": "de"}
# English (US) is made from the hall's own British English: these words, wherever they stand as words, in the words of the page and never
# inside a mark or a reference (a work's title keeps its own spelling)
US = [("characterised", "characterized"), ("characterise", "characterize"), ("judgement", "judgment"), ("modelling", "modeling"),
      ("colours", "colors"), ("colour", "color"), ("behaviour", "behavior"), ("centre", "center"), ("favourite", "favorite"),
      ("organise", "organize"), ("organised", "organized"), ("recognise", "recognize"), ("recognised", "recognized"),
      ("analyse", "analyze"), ("catalogue", "catalog"), ("programme", "program"), ("programmes", "programs"), ("licence", "license"),
      ("travelling", "traveling"), ("cancelled", "canceled"), ("labelled", "labeled"), ("grey", "gray"), ("practise", "practice"),
      ("emphasise", "emphasize"), ("prioritise", "prioritize"), ("summarise", "summarize"), ("realise", "realize"), ("optimise", "optimize"),
      ("customise", "customize"), ("customisable", "customizable"), ("visualise", "visualize"), ("minimise", "minimize"),
      ("maximise", "maximize"), ("specialised", "specialized"), ("personalised", "personalized"), ("dialogue", "dialog"),
      ("enrol", "enroll"), ("fulfil", "fulfill"), ("towards", "toward"), ("whilst", "while"), ("learnt", "learned")]
KEEP_NAMES = {"Carpe Diem", "Inkwell", "Clavis", "Ingenium", "The Forge"}
REF = re.compile(r"^[A-ZÀ-ÖØ-Þ][\w'\-]+(?: [A-Z][\w'\-]+)?, .*?\. (19|20)\d\d\. ")


def tags(h):
    return sorted(re.findall(r"<(/?[a-z0-9]+)((?:\s+class=\"[^\"]*\")?)", h, re.I))


def build():
    en = json.load(open(os.path.join(HERE, "lang", "en.json"), encoding="utf-8"))
    keep = sorted(k for k, v in en.items() if REF.search(re.sub(r"<[^>]+>", "", v)) or re.sub(r"<[^>]+>", "", v).strip() in KEEP_NAMES
                  or re.fullmatch(r"[A-Za-z]+\.(ink|com)(<span[^>]*>.*</span>)?", v))
    TR, WM, APP, LAB, bad = {}, {"en": {}, "fr": {}}, {}, {}, []
    # the six words added in 9.19 for English and French (the other words of both live in the page's own table)
    WM["en"].update({"bCdCommittee": "its Committee demo", "bCdSample": "its Public sample", "bForge": "its demonstration",
                     "bIngenium": "its demo edition", "fireUp": "upright", "fireSide": "sideways"})
    WM["fr"].update({"bCdCommittee": "sa démo du comité", "bCdSample": "son échantillon public", "bForge": "sa démonstration",
                     "bIngenium": "son édition de démonstration", "fireUp": "debout", "fireSide": "à l’horizontale"})
    for l in LANGS:
        if l in ("en", "en-US"):
            continue
        p = os.path.join(HERE, "lang", l + ".json")
        if not os.path.exists(p):
            bad.append("%s: no file" % l)
            continue
        d = json.load(open(p, encoding="utf-8"))
        hall = d.get("hall", {})
        for k, v in hall.items():
            if k not in en:
                bad.append("%s: %s is not a block of the hall (its English changed?)" % (l, k))
            elif tags(v) != tags(en[k]):
                bad.append("%s: %s does not carry the same marks as the English" % (l, k))
        missing = [k for k in en if k not in hall and k not in keep]
        if missing:
            bad.append("%s: %d blocks have no words yet: %s" % (l, len(missing), ", ".join(missing[:6])))
        TR[l] = {k: v for k, v in hall.items() if k in en}
        if d.get("words"):
            WM.setdefault(l, {}).update(d["words"])
        for ak, fields in (d.get("apps") or {}).items():
            for f, v in fields.items():
                APP.setdefault(ak, {}).setdefault(f, {})[l] = v
        for en_label, v in (d.get("labels") or {}).items():
            LAB.setdefault(en_label, {})[l] = v
    if bad:
        print("\n".join("  " + b for b in bad))
        raise SystemExit("lang_tool.py build: fix the lines above first")
    out = ("/* ============ THE HALL IN EVERY LANGUAGE (9.19: lang_tool.py writes this part from lang/*.json; change those, then run\n"
           "   python3 lang_tool.py build, then python3 assemble.py) ============\n"
           "   Her words (29 December 2026): \"translate the Offline Project apps into all 8 languages that the apps are available in as well as\n"
           "   both American English and British English for full parity and consistency.\" The hall's own English is British; English (US) is\n"
           "   made from it (US_SPELL), its references and names kept as they are; the other languages give each block its own words. */\n")
    out += "var LANG_ORDER = %s, LANG_TAG = %s, LANG_NATIVE = %s;\n" % (json.dumps(LANGS), json.dumps(TAG), json.dumps(NATIVE, ensure_ascii=False))
    out += "var TR = %s;\n" % json.dumps(TR, ensure_ascii=False, sort_keys=True)
    out += "var W_MORE = %s;\n" % json.dumps(WM, ensure_ascii=False, sort_keys=True)
    out += "var APP_TR = %s;\n" % json.dumps(APP, ensure_ascii=False, sort_keys=True)
    out += "var LABEL_TR = %s;\n" % json.dumps(LAB, ensure_ascii=False, sort_keys=True)
    out += "var KEEP_T = %s;\n" % json.dumps({k: 1 for k in keep}, sort_keys=True)
    out += "var US_SPELL = %s;\n" % json.dumps(US)
    out += ("/* British to American, in the words only: never inside a mark (<...>); each word kept in its own case */\n"
            "function usSpell(s) { if (typeof s !== \"string\" || !s) return s; return s.replace(/(<[^>]*>)|([^<]+)/g, function (m, tag, txt) { if (tag) return tag;\n"
            "  for (var i = 0; i < US_SPELL.length; i++) { var a = US_SPELL[i][0], b = US_SPELL[i][1]; txt = txt.replace(new RegExp(\"\\\\b\" + a + \"\\\\b\", \"gi\"), function (w) {\n"
            "    return w === w.toUpperCase() && w.length > 1 ? b.toUpperCase() : w.charAt(0) === w.charAt(0).toUpperCase() ? b.charAt(0).toUpperCase() + b.slice(1) : b; }); }\n"
            "  return txt; }); }\n"
            "function langFam(l) { return l === \"en-US\" ? \"en\" : l; }\n"
            "function langOk(l) { return LANG_ORDER.indexOf(l) >= 0 ? l : \"en\"; }\n"
            "/* the table of words in every language: the words added for all, then English (US) made from English */\n"
            "(function () { Object.keys(W_MORE).forEach(function (l) { var o = W[l] || (W[l] = {}); Object.keys(W_MORE[l]).forEach(function (k) { o[k] = W_MORE[l][k]; }); });\n"
            "  var us = W[\"en-US\"] = {}; Object.keys(W.en).forEach(function (k) { var v = W.en[k]; us[k] = Array.isArray(v) ? v.map(usSpell) : usSpell(v); }); })();\n")
    open(os.path.join(HERE, "parts", "lang.js"), "w", encoding="utf-8").write(out)
    print("parts/lang.js: %d languages with their own words (%s), %d blocks kept as they are (references, names, addresses), %d bytes"
          % (len(TR), ", ".join(sorted(TR)), len(keep), len(out.encode("utf-8"))))


if __name__ == "__main__":
    {"mark": mark, "build": build}[sys.argv[1]]()
