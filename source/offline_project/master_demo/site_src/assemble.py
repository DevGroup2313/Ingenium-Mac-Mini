"""Join the parts of the Offline Project's page into ../site.html, the template that build_master_demo.py fills.

Run it after changing anything in this folder:  python3 assemble.py   (it writes ../site.html beside the builder).

The rooms' machinery (loading an app, its parts, its vendor files, the frame's readiness, the tour, the screen widths) and the
crest are taken unchanged from the page as it was (site_orig.html), so that what already works keeps working. The words, the
hall, the seal keys, the way between hall and rooms, the light and the Author Studio's layer are new (parts/).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "parts") + os.sep
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "site.html")

orig = open(os.path.join(HERE, "site_orig.html"), encoding="utf-8").read().split("\n")


def L(a, b):
    """lines a to b of the original page, both included, counted from 1"""
    return "\n".join(orig[a - 1:b])


# the anchors in the original page: if the original changes, stop rather than cut in the wrong place
checks = {424: "var APPS = [", 456: "var WITHOUT", 471: "var BYSLUG", 482: "function night()", 484: "/* ============================== the crest",
          600: "/* a seal on its own", 628: "function lone(", 630: "function master(", 713: "var VENDOR_TAG", 848: "var fitT = 0;"}
for n, s in checks.items():
    if not orig[n - 1].startswith(s):
        raise SystemExit("site_orig.html line %d is not %r" % (n, s))
if orig[650] != "}" or orig[598] != "}":
    raise SystemExit("site_orig.html: the crest does not end where expected")

apps, without, helpers = L(424, 455), L(456, 470), L(471, 482)
crest = L(484, 599) + "\n" + L(628, 651)
if crest.count('bk.href = "#four"') != 1:
    raise SystemExit("the crest's book door was not found")
crest = crest.replace('bk.href = "#four"', 'bk.href = "#instruments"')
room = L(713, 848)
# a fault of the page as it was: an app that finishes opening after its visitor has gone back to the hall found no room
if room.count("  var started = Date.now(), app = cur, seq = loadSeq;") != 1:
    raise SystemExit("the frame's readiness wait was not found")
room = room.replace("  var started = Date.now(), app = cur, seq = loadSeq;", "  if (!cur) return;\n  var started = Date.now(), app = cur, seq = loadSeq;")

script = open(P + "script.js", encoding="utf-8").read()
author_js = open(P + "author.js", encoding="utf-8").read() if os.path.exists(P + "author.js") else ""
for k, v in [("/*@@APPS@@*/", apps), ("/*@@APPS-WITHOUT@@*/", without), ("/*@@HELPERS@@*/", helpers), ("/*@@CREST@@*/", crest),
             ("/*@@ROOM-LOADING@@*/", room), ("/*@@AUTHOR-JS@@*/", "/*@@AUTHOR-START@@*/\n" + author_js + "\n/*@@AUTHOR-END@@*/"),
             ("/*@@LANG@@*/", open(P + "lang.js", encoding="utf-8").read().rstrip("\n"))]:  # 9.19: every language (lang_tool.py build writes lang.js)
    if script.count(k) != 1:
        raise SystemExit("script.js: %s is not there exactly once" % k)
    script = script.replace(k, v)
if "</script" in script.replace("<\\/script", ""):
    raise SystemExit("script.js would close its own script element")

css = open(os.path.join(HERE, "site.css"), encoding="utf-8").read()
css = re.sub(r"@font-face\{[^}]*\}\n", "", css)
css = css.replace('"OP Text"', 'var(--ft)').replace('"OP Caps"', 'var(--fc)').replace('"OP Display"', 'var(--fd)')
css = ':root{--fd:"Cormorant";--ft:"Gelasio";--fc:"Cinzel"}\n' + css
if "assets/fonts" in css:
    raise SystemExit("site.css still names a font file")
css += "\n" + open(P + "site_extra.css", encoding="utf-8").read()
if os.path.exists(P + "signature.css"):
    css += "\n" + open(P + "signature.css", encoding="utf-8").read()
if os.path.exists(P + "author.css"):
    css += "\n/*@@AUTHOR-CSS-START@@*/\n" + open(P + "author.css", encoding="utf-8").read() + "\n/*@@AUTHOR-CSS-END@@*/"

head = """<meta charset="utf-8">
<title>The Offline Project</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="The Offline Project: a doctoral project on reading, attention and artificial intelligence, and the apps built as its instruments, each with its live demonstration.">
<meta name="color-scheme" content="light dark">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600&family=Cormorant:ital,wght@0,500;0,600;0,700;1,500&family=Gelasio:ital,wght@0,400;0,700;1,400&display=swap">
<style>
"""
body = (open(P + "body_top.html", encoding="utf-8").read().rstrip("\n") + "\n" + open(P + "hall.html", encoding="utf-8").read().rstrip("\n") + "\n" +
        open(P + "body_bottom.html", encoding="utf-8").read().rstrip("\n"))
page = head + css.rstrip("\n") + "\n</style>\n\n" + body + "\n<script>\n" + script.rstrip("\n") + "\n</script>\n"
# 9.19: the hall's parts as tabs (her approval of 30 December 2026), carried by the hall itself (the packer of her apps lays them in only
# for a hall without them, id="opt-js")
tabs_css, tabs_js = open(P + "tabs.css", encoding="utf-8").read(), open(P + "tabs.js", encoding="utf-8").read()
if "</style" in tabs_css or "</script" in tabs_js:
    raise SystemExit("the tabs hold a closing tag")
page += '<style id="opt-css">\n' + tabs_css.rstrip("\n") + '\n</style>\n<script id="opt-js">\n' + tabs_js.rstrip("\n") + "\n</script>\n"

for k, n in [("/*@@BUILD@@*/{}", 1), ('/*@@LOADSEAL@@*/""', 1), ('/*@@LOADSEALN@@*/""', 1), ("<title>The Offline Project</title>", 1), ('<div id="app">', 1)]:
    if page.count(k) != n:
        raise SystemExit("site.html: %s appears %d times, not %d" % (k, page.count(k), n))
for bad in ["color-mix(", ":has(", "replaceChildren", "aspect-ratio", "\u2014"]:
    if bad in page:
        print("note: the page contains", repr(bad))
open(OUT, "w", encoding="utf-8").write(page)
print("site.html", len(page.encode("utf-8")), "bytes ->", OUT)
