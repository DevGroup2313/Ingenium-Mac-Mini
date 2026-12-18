# Urbs: Babylon, live

Urbs is the walkable Babylon opened by Walk in Babylon on the Quiet Screen (Ingenium 8.60, Phaistos 3.54). It replaced the street of
8.54 to 8.59 at the owner's words: "its really hard to navigate the city of Babylon, it is super glitchy and keeps on freezinf and is
very slow. Also, the city looks super basic and plain."

## What is here

- `web/src/urbs.js`: the city, drawn live with three.js (r187): walking and looking, the Places, Day and Night keys, the photographed
  sky and its clouds, the trees moving in the wind, the Day and Night looks, and the grade with no purple for Phaistos
  (`window.STREET_GRADE = "nopurple"`).
- `tools/babylon7.py`, `tools/b7lib.py`: the city built in Blender (run inside Blender or with Blender as a Python module).
- `tools/export_city.py`, `tools/prep_*.py`: the city, its ground, its textures and its trees made ready for the web.
- `tools/sky/`: the photographed sky (an HDR photograph of a real sky, CC0) cut into a sky dome and cloud light maps.
- `tools/pack_urbs.py`: packs the city as a folder of files (`--mode files`) or as one file for the apps (`--mode app`), with the
  Day and Night stills shown where 3D cannot be drawn.
- `check/`: the checks run in a browser (Playwright): views by Day and by Night, the stills, and the city opened in a frame the way the
  apps open it (`embed_test.js`).

## Making it

The pictures and models it is made from (Poly Haven, CC0) are not kept here; `tools/fetch_ph.py` fetches them into `assets/`.

```
cd web && npm install
./node_modules/.bin/esbuild src/urbs.js --bundle --format=iife --minify --target=es2020 --outfile=dist/urbs.js
cd .. && python3 -I tools/pack_urbs.py --mode app --out appout --stills check/stills
python3 -I tools/pack_urbs.py --mode app --out appout --stills check/stills_np --grade nopurple --np ../phaistos
```

The first file becomes `apps/builtin/scene_babylon.html.gz` (Ingenium, master edition), the second `phaistos/scenes/babylon.html.gz`
(Phaistos), each named with its size and SHA-256 in the json beside it.
