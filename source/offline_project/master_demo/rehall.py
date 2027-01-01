"""Lays a new hall into a website of the Offline Project that is already built (Ingenium 9.19, 1 January 2027).

Since build 5 (30 December 2026) the website's apps are brought up to date in place (apps/, each wrapped with the parts of
build_master_demo.py) and the hall's record (BUILD) follows them; the hall itself was not made again. This makes the hall again from
site.html (the template site_src/assemble.py writes: every block of words in every language, the tabs, the studio's engine) and keeps
everything the website already holds: its head, its record of the apps it carries, the loading page's shields by Day and by Night,
its icons. Every app's page (apps/) and every other file is left as it is. The website carries no Author Studio (her answer H2:
"Absent; only my own copies carry it"): the packer of her apps lays it in (the-offline-project-app/pack_site.py).

usage: python3 rehall.py SITE_PAGE [SITE_PAGE ...]      (for example index.html and without-inkwell/index.html)
Each page is checked before it is written: one record, both shields, its title, its head; or nothing is written."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "site.html")
SHIELDS = re.compile(r'var s=dark\?("(?:[^"\\]|\\.)*"):"";document\.getElementById\("oplSeal"\)\.src=s\|\|("(?:[^"\\]|\\.)*");')
START = '<meta charset="utf-8">\n<title>The Offline Project</title>'


def rehall(path, template):
    cur = open(path, encoding="utf-8").read()
    b = re.findall(r"\nvar BUILD = (\{.*?\});\n", cur)
    if len(b) != 1:
        raise SystemExit("%s: the hall's record was not found once" % path)
    build = json.loads(b[0])
    if build.get("author"):
        raise SystemExit("%s: a website's hall carries no Author Studio, and this one says it does" % path)
    m = SHIELDS.findall(cur)
    if len(m) != 1:
        raise SystemExit("%s: the loading page's shields were not found once" % path)
    shield_night, shield_day = m[0]
    if cur.count(START) != 1:
        raise SystemExit("%s: the hall's start was not found once" % path)
    head = cur[:cur.index(START)]
    t0 = cur.index("<title>The Offline Project</title>") + len("<title>The Offline Project</title>")
    t1 = cur.index('\n<meta name="claude:viewport-fit-sides"', t0)
    icons = cur[t0:t1]
    site = template
    for m0, m1 in (("/*@@AUTHOR-START@@*/", "/*@@AUTHOR-END@@*/"), ("/*@@AUTHOR-CSS-START@@*/", "/*@@AUTHOR-CSS-END@@*/")):
        if site.count(m0) != 1 or site.count(m1) != 1:
            raise SystemExit("site.html: the Author Studio's markers (%s) are not there exactly once" % m0)
        i0 = site.index(m0)
        site = site[:i0] + site[site.index(m1, i0) + len(m1):]
    for mark in ("/*@@BUILD@@*/{}", '/*@@LOADSEAL@@*/""', '/*@@LOADSEALN@@*/""', "<title>The Offline Project</title>", '<div id="app">'):
        if site.count(mark) != 1:
            raise SystemExit("site.html: %r is not there exactly once" % mark)
    site = site.replace("/*@@BUILD@@*/{}", json.dumps(build, ensure_ascii=False).replace("</", "<\\/"))
    site = site.replace('/*@@LOADSEAL@@*/""', shield_day).replace('/*@@LOADSEALN@@*/""', shield_night)
    site = site.replace("<title>The Offline Project</title>", "<title>The Offline Project</title>" + icons, 1)
    page = head + site.replace('<div id="app">', '</head>\n<body>\n<div id="app">', 1).rstrip("\n") + "\n</body>\n</html>\n"
    open(path, "w", encoding="utf-8").write(page)
    print("%s: %d bytes, the hall made again; its record kept (%s)" % (path, len(page.encode("utf-8")), build.get("line", "")))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    tpl = open(TEMPLATE, encoding="utf-8").read()
    for p in sys.argv[1:]:
        rehall(os.path.abspath(p), tpl)
