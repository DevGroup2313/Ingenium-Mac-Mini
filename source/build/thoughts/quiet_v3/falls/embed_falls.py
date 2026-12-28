"""Puts the waterfalls' film (quiet_v3/falls/falls.webp and falls.json, made by make_film.py) into the Quiet Screen's file, as
its block "qsc-falls-data" at the end of thoughts/quiet_screen.html (replacing the block already there). Every app that
carries the screen carries the film with it.
    python3 -I embed_falls.py"""
import base64, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
QS = os.path.join(HERE, "..", "..", "quiet_screen.html")
START, END = "<!-- qsc-falls-data: the waterfalls' film (quiet_v3/falls/embed_falls.py) -->", "<!-- /qsc-falls-data -->"
m = json.load(open(os.path.join(HERE, "falls.json")))
data = {"a": "data:image/webp;base64," + base64.b64encode(open(os.path.join(HERE, "falls.webp"), "rb").read()).decode("ascii"),
        "m": {k: m[k] for k in ("n", "ac", "ar", "cw", "ch", "loop", "hc", "fw", "dv")}}
js = json.dumps(data, separators=(",", ":"))
if "</" in js:
    raise SystemExit("embed_falls: the block would close itself")
block = START + '\n<script type="application/json" id="qsc-falls-data">' + js + "</script>\n" + END
s = open(QS, encoding="utf-8").read()
if START in s:
    s = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda x: block, s, count=1, flags=re.S)
else:
    s = s.rstrip("\n") + "\n" + block + "\n"
open(QS, "w", encoding="utf-8").write(s)
print("quiet_screen.html: the falls' film, block %d KB" % (len(block) // 1024))
