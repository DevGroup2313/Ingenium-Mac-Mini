# The Forum's textures, from Poly Haven (public domain, CC0), 1k JPG: diffuse, normal (OpenGL) and roughness.
import json, os, sys, urllib.request
OUT = "/home/user/tools/assets/tex"
UA = {"User-Agent": "asset-fetch/1.0"}
def get(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 1000: return
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(path, "wb") as f: f.write(r.read())
    print("got", os.path.basename(path), os.path.getsize(path))
for aid in ["marble_01", "white_sandstone_blocks_02", "large_sandstone_blocks", "stone_tiles", "clay_roof_tiles", "large_red_bricks"]:
    f = json.load(urllib.request.urlopen(urllib.request.Request("https://api.polyhaven.com/files/" + aid, headers=UA), timeout=60))
    for key, name in (("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough")):
        if key in f: get(f[key]["1k"]["jpg"]["url"], os.path.join(OUT, "%s_%s.jpg" % (aid, name)))
        else: print("no", key, "for", aid)
print("forum assets done")
