"""Puts the birds' pictures (quiet_v3/birds/<kind>_c.webp, <kind>_n.webp and <kind>.json, made by atlas_bird.py and
pack_atlas.py) into the Quiet Screen's file, as its block "qsc-bird-data" at the end of thoughts/quiet_screen.html (replacing the
block already there). Every app that carries the screen carries its birds with it.
    python3 embed_birds.py [kind ...]        (default: every kind whose three files are here)"""
import base64, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
QS = os.path.join(HERE, "..", "..", "quiet_screen.html")
START, END = "<!-- qsc-bird-data: the birds' pictures (quiet_v3/birds/embed_birds.py) -->", "<!-- /qsc-bird-data -->"
kinds = sys.argv[1:] or sorted(k for k in ("gull", "egret") if all(os.path.exists(os.path.join(HERE, k + s)) for s in ("_c.webp", "_n.webp", ".json")))
data = {}
for k in kinds:
    m = json.load(open(os.path.join(HERE, k + ".json")))
    data[k] = {"c": "data:image/webp;base64," + base64.b64encode(open(os.path.join(HERE, k + "_c.webp"), "rb").read()).decode("ascii"),
               "n": "data:image/webp;base64," + base64.b64encode(open(os.path.join(HERE, k + "_n.webp"), "rb").read()).decode("ascii"), "m": m}
js = json.dumps(data, separators=(",", ":"))
if "</" in js:
    raise SystemExit("embed_birds: the block would close itself")
block = START + '\n<script type="application/json" id="qsc-bird-data">' + js + "</script>\n" + END
s = open(QS, encoding="utf-8").read()
if START in s:
    s = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, s, count=1, flags=re.S)
else:
    s = s.rstrip("\n") + "\n" + block + "\n"
open(QS, "w", encoding="utf-8").write(s)
print("quiet_screen.html: birds %s, block %d KB" % (", ".join(kinds), len(block) // 1024))
