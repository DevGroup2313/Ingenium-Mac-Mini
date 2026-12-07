"""The heat probe's candidate (Ingenium 8.39): the page built from this commit's sources, as the repositories keep it (its tail blocks
back in place, the apps it carries beside it, carried.py), so the probe can count the page as released and the page as it will be on
the same Mac, one after the other.

    python make_page.py <out folder>
"""
import os, sys, subprocess, re, json
H = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
sys.path.insert(0, H)
import tail, carried
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
raw = os.path.join(out, "raw.html")
subprocess.run([sys.executable, os.path.join(H, "build_page.py"), raw], check=True, env=dict(os.environ, ING_EDITION="master"))
pg = tail.untail(open(raw, encoding="utf-8").read())
vj = json.load(open(os.path.join(H, "version.json")))
pg, n = re.subn(r'var ING_VERSION="[0-9.]+",ING_PAGE_DATE="[^"]*";', 'var ING_VERSION="%s",ING_PAGE_DATE="%s";' % (vj["v"], vj["date"]), pg)
pg, side = carried.split(pg, os.path.join(H, "apps", "builtin"))
open(os.path.join(out, "ingenium.html"), "w", encoding="utf-8").write(pg)
carried.write(out, side)
os.remove(raw)
print("test page:", len(pg.encode()), "bytes;", len(side), "files beside it")
