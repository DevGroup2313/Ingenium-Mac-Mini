# Adamas's textures, from Poly Haven (public domain, CC0), 1k JPG: diffuse, normal (OpenGL) and roughness.
# Snow, rock faces, aerial rock and dark coastal sand for the glacier lagoon and its beach of ice.
import json, os, urllib.request
OUT = "/home/user/tools/assets/tex"
UA = {"User-Agent": "asset-fetch/1.0"}
def get(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 1000: return
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(path, "wb") as f: f.write(r.read())
    print("got", os.path.basename(path), os.path.getsize(path))
for aid in ["snow_02", "rock_face_03", "aerial_rocks_02", "coast_sand_05", "gravelly_sand"]:
    f = json.load(urllib.request.urlopen(urllib.request.Request("https://api.polyhaven.com/files/" + aid, headers=UA), timeout=60))
    for key, name in (("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough")):
        if key in f: get(f[key]["1k"]["jpg"]["url"], os.path.join(OUT, "%s_%s.jpg" % (aid, name)))
        else: print("no", key, "for", aid)
print("adamas assets done")
