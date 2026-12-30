"""Poly Haven models (CC0) for Babylon's gardens and roofs: each .blend with the textures it names, at 1k."""
import json, os, sys, urllib.request
OUT = "/home/user/tools/assets/models"
H = {"User-Agent": "asset-fetch/1.0"}
def get(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 500: return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=180) as r, open(path, "wb") as f: f.write(r.read())
for aid in sys.argv[1:]:
    f = json.load(urllib.request.urlopen(urllib.request.Request("https://api.polyhaven.com/files/" + aid, headers=H), timeout=60))
    b = f["blend"]["1k"]["blend"]; d = os.path.join(OUT, aid)
    get(b["url"], os.path.join(d, aid + ".blend"))
    for rel, inc in (b.get("include") or {}).items(): get(inc["url"], os.path.join(d, rel))
    print(aid, "ok", sum(os.path.getsize(os.path.join(r, x)) for r, _, fs in os.walk(d) for x in fs) // 1024, "KB")
