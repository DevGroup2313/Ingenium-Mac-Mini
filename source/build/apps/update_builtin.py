# R120: the copies of The Forge and Inkwell that Ingenium carries inside it; R122 (18 October 2026) adds Carpe Diem; 6.55 (7 November
# 2026) adds Lakay, her store's app, at her word: "I want its latest build embedded into Ingenium just like my other apps so that I can
# continue working on it and developing it further."
# Usage:  python3 -I update_builtin.py path/to/a_page.html [more pages ...]
# Each page is recognised as The Forge, Inkwell, Carpe Diem, Lakay, Phaistos or Lares (Nexus until 8.51; key nexus) (8.36: the last two, with --date key=YYYY-MM-DD,
# since their pages name no date) (in any order, any of them); for each one given, writes beside this
# file builtin/<key>.html.gz (the page exactly as given, compressed) and its line in builtin/builtin.json (its version, build, date, size,
# SHA-256 fingerprint and file name). The copies not given stay as they are. Lakay's latest page is app/Lakay.html in its repositories
# (Lakay-Windows, Lakay-Mac, Lakay-Apps); its mark's layers come from apps/lakay_mark.py.
# build_page.py embeds them (the master edition alone); modules/r120.js keeps them in the app library on first start, checked against
# the fingerprint, and never puts them over a newer copy she added herself.
# 8.55 (17 December 2026): a page given in the form its repositories keep it, with what it carries in files beside it (carried.py:
# data-side; Phaistos 3.47 keeps its street of Babylon so), is carried whole: each file put back in its place, checked first by its
# length and fingerprint, so the copy in the app library is the page as its apps carry it.
import gzip, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "builtin")
os.makedirs(OUT, exist_ok=True)
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
MONTHS = ["IANUARII", "FEBRUARII", "MARTII", "APRILIS", "MAII", "IUNII", "IULII", "AUGUSTI", "SEPTEMBRIS", "OCTOBRIS", "NOVEMBRIS", "DECEMBRIS"]


def roman(s):
    n = 0
    for a, b in zip(s, s[1:] + " "):
        v = ROMAN[a]
        n += -v if b != " " and ROMAN.get(b, 0) > v else v
    return n


def title(text):
    """6.56: the page's own title (The Forge and Carpe Diem both carry a Forge section and their build stamp past the first
    400,000 characters, so neither says which app a page is: its title does)"""
    m = re.search(r"<title>([^<]*)</title>", text[:2000000])
    return m.group(1).strip() if m else ""


def forge(text):
    m = re.search(r'window\.CD_BUILD=\{date:"([^"]*)",pass:"(\d+)",stamp:"([^"]*)"', text)
    if not m or 'id="section-forge"' not in text or not title(text).startswith("The Forge"):
        sys.exit("this does not look like The Forge's page (no build stamp, no Forge section, or another title)")
    return {"key": "forge", "title": "The Forge", "version": m.group(2), "build": m.group(3), "date": m.group(1)}


def carpediem(text):
    m = re.search(r'window\.CD_BUILD=\{date:"([^"]*)",pass:"(\d+)",stamp:"([^"]*)"', text)
    if not m or not title(text).startswith("Carpe Diem"):
        sys.exit("this does not look like Carpe Diem's page (no build stamp, or no Carpe Diem title)")
    return {"key": "cd", "title": "Carpe Diem", "version": m.group(2), "build": m.group(3), "date": m.group(1)}


def inkwell(text):
    m = re.search(r"const BUILD='\s*([\d.]+)((?:\s*·\s*[A-Z]+){3})?", text)
    if not m or not re.search(r"<title>Inkwell\b", text[:20000]):
        sys.exit("this does not look like Inkwell's page (no BUILD line, or no Inkwell title)")
    date = ""
    if m.group(2):
        d, mo, y = [p.strip() for p in m.group(2).split("·")[1:]]
        if mo in MONTHS:
            date = "%04d-%02d-%02d" % (roman(y), MONTHS.index(mo) + 1, roman(d))
    return {"key": "inkwell", "title": "Inkwell", "version": m.group(1), "build": "", "date": date}


def lakay(text):
    m = re.search(r'<meta name="lakay-build" content="(\d+)"', text[:40000])
    if not m or not re.search(r"<title>Lakay\b", text[:40000]):
        sys.exit("this does not look like Lakay's page (no lakay-build line, or no Lakay title)")
    d = re.search(r"Build \d+ \((\d{4}-\d{2}-\d{2})\)", text[:40000])
    c = re.search(r"--pri:\s*(#[0-9a-fA-F]{6})", text)
    return {"key": "lakay", "title": "Lakay", "version": m.group(1), "build": "", "date": d.group(1) if d else "", "color": c.group(1).lower() if c else ""}


def phaistos(text):
    """8.36: Phaistos, her app made from Ingenium's Gift edition (make_phaistos.py), known by its phaistos-build line and its title.
    Its page names no date of its own: the date is given (--date phaistos=YYYY-MM-DD, its release's)"""
    m = re.search(r'<meta name="phaistos-build" content="([\d.]+)"', text[:400000])
    if not m or not re.search(r"<title>\s*Phaistos\b", text[:400000]):
        sys.exit("this does not look like Phaistos's page (no phaistos-build line, or no Phaistos title)")
    return {"key": "phaistos", "title": "Phaistos", "version": m.group(1), "build": "", "date": "", "color": "#a8843e"}


def nexus(text):
    """8.36: Nexus, her app, known by its title and the version its page names (<meta name="version">); its date is given, as Phaistos's.
    8.51 (14 December 2026): the app is called Lares from its version 0.11, at her word: "Lares needs to replace the Nexus app name
    everywhere." Its page is known by either title, and is carried under its new name; its key stays "nexus", the one her app library,
    Ingenia's folders and its logos already keep it under, so that her kept copies and folders stay where they are"""
    m = re.search(r'<meta name="version" content="([\d.]+)"', text[:400000])
    if not m or not re.search(r"<title>\s*(?:Lares|Nexus)\s*</title>", text[:400000]):
        sys.exit("this does not look like Lares's page (no version line, or no Lares title)")
    return {"key": "nexus", "title": "Lares", "version": m.group(1), "build": "", "date": "", "color": "#2d4cab"}


def which(text):
    head = text[:400000]
    if re.search(r'<meta name="phaistos-build"', head):
        return phaistos
    if re.search(r"<title>\s*(?:Lares|Nexus)\s*</title>", head) and re.search(r'<meta name="version"', head):
        return nexus
    if re.search(r'<meta name="lakay-build"', head[:40000]):
        return lakay
    if re.search(r"<title>Inkwell\b", head[:20000]):
        return inkwell
    if "window.CD_BUILD" in text and title(text).startswith("The Forge"):
        return forge
    if "window.CD_BUILD" in text and title(text).startswith("Carpe Diem"):
        return carpediem
    sys.exit("this page is none of The Forge, Inkwell, Carpe Diem, Lakay, Phaistos or Lares")


meta = {}
try:
    meta = json.load(open(os.path.join(OUT, "builtin.json")))
except (OSError, ValueError):
    pass
args, dates = sys.argv[1:], {}
while "--date" in args:  # 8.36: --date key=YYYY-MM-DD, for a page that names no date of its own (Phaistos, and Lares under its key nexus)
    i = args.index("--date")
    k, _, d = args[i + 1].partition("=")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        sys.exit("--date wants key=YYYY-MM-DD")
    dates[k] = d
    del args[i:i + 2]
if not args:
    sys.exit("usage: python3 -I update_builtin.py [--date key=YYYY-MM-DD ...] path/to/a_page.html [more pages ...]")
for path in args:
    raw = open(path, "rb").read()
    if b' data-side="' in raw:
        sys.path.insert(0, os.path.dirname(HERE))
        import carried
        _page = raw.decode("utf-8")
        _n = len(carried.names(_page))
        if _n:
            raw = carried.whole(_page, os.path.dirname(os.path.abspath(path))).encode("utf-8")
            print("%s made whole again from the %d files beside it" % (os.path.basename(path), _n))
    text = raw.decode("utf-8", errors="replace")
    info = which(text)(text)
    if info["key"] in dates:
        info["date"] = dates[info["key"]]
    info.update(size=len(raw), sha256=hashlib.sha256(raw).hexdigest(), name=os.path.basename(path))
    gz = gzip.compress(raw, compresslevel=9, mtime=0)
    # 8.77 (23 December 2026): GitHub keeps no file over 100 MiB, and Phaistos 3.69's copy was one file of 101,314,105 bytes (96.6 per
    # cent of it). A copy longer than carried.py's LIMIT is written in parts, <key>.html.gz.1, .2 and on, each at most LIMIT bytes;
    # carried.library() joins them for build_page.py and carried.py. Whichever form is written, the other is taken away.
    sys.path.insert(0, os.path.dirname(HERE))
    import carried
    target = os.path.join(OUT, info["key"] + ".html.gz")
    old = [target] + sorted(p for p in (os.path.join(OUT, f) for f in os.listdir(OUT)) if re.fullmatch(re.escape(target) + r"\.\d+", p))
    for p in old:
        if os.path.isfile(p):
            os.remove(p)
    if len(gz) > carried.LIMIT:
        n = (len(gz) + carried.LIMIT - 1) // carried.LIMIT
        for i in range(n):
            open("%s.%d" % (target, i + 1), "wb").write(gz[i * carried.LIMIT:(i + 1) * carried.LIMIT])
        if carried.library(OUT, info["key"] + ".html.gz") != gz:
            sys.exit("%s: its parts do not join again into the compressed page" % info["key"])
        print("%s is kept in %d parts (%s.html.gz.1 to .%d), each at most %d bytes" % (info["key"], n, info["key"], n, carried.LIMIT))
    else:
        open(target, "wb").write(gz)
    meta[info["key"]] = info
    print("%s %s (%s) %s: %d bytes, %d compressed" % (info["title"], info["version"], info["build"] or "-", info["date"] or "no date", len(raw), len(gz)))
open(os.path.join(OUT, "builtin.json"), "w").write(json.dumps(meta, indent=1) + "\n")
