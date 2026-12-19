# Urbs: Babylon, live

Urbs is the walkable Babylon opened by Walk in Babylon on the Quiet Screen (Ingenium 8.60, Phaistos 3.54). It replaced the street of
8.54 to 8.59 at the owner's words: "its really hard to navigate the city of Babylon, it is super glitchy and keeps on freezinf and is
very slow. Also, the city looks super basic and plain."

Ingenium 8.61 and Phaistos 3.55 bring: the Golden Tripod of Phaistos's Home card in place of the braziers (the gate and the top of
Etemenanki), with Phaistos's living fire, which the torches now burn with too, at the owner's words (19 December 2026): "The tripod
furnace looks fake, I want you to reuse the one from Phaistos home welcome 3D card instead"; a body under every lamp (a pole, a stand,
a bracket); palm trunks with their cut frond bases; wooden doors; windows set deep in the wall; the shade where things meet on a
computer (N8AO); a calm river and steady lamps by Night; the night horizon no longer blue; a finer picture on phones and tablets; and
the Places, Day and Night keys in one small capsule.

Ingenium 8.62 and Phaistos 3.56 (19 December 2026): the city is drawn on Apple's devices again. Its one material read 21 textures, and Apple's graphics chips give a material 16, so on a Mac, an iPhone or an iPad the material could not be made and the ground, the walls and the houses were not drawn (the owner saw only the water, the palms and the lamps). Eight of its surfaces now stand in one stack of pictures (a `DataArrayTexture`, its layers `L_PLA` to `L_WOOD`) and their normal maps in a second; the glazed brick keeps its own picture at full size. The material reads 8, and looks the same (checked against 8.61 from the same place: the paving, drawn wholly from the stacks, is the same to the pixel). If any of the city's materials still cannot be made on a device, its still picture is shown instead of a city with parts missing. Check any change for this: no material may read more than 16 textures.

## What is here

- `web/src/urbs.js`: the city, drawn live with three.js (r187): walking and looking, the Places, Day and Night keys, the photographed
  sky and its clouds, the trees moving in the wind, the Day and Night looks, and the grade with no purple for Phaistos
  (`window.STREET_GRADE = "nopurple"`).
- `tools/babylon7.py`, `tools/b7lib.py`: the city built in Blender (run inside Blender or with Blender as a Python module).
- `tools/export_city.py`, `tools/prep_*.py`: the city, its ground, its textures and its trees made ready for the web
  (`prep_trunk.py`: the palm trunk and the doors' planks; `prep_walls.py`: the lime wash and the paving).
- `tools/torch_stands.py`: what holds each lamp (a pole, a stand, a bracket, or the tripod); `tools/mark_windows.py`: each window's own
  frame, so the wall's thickness is drawn round it.
- `tools/sky/`: the photographed sky (an HDR photograph of a real sky, CC0) cut into a sky dome and cloud light maps.
- `tools/pack_urbs.py`: packs the city as a folder of files (`--mode files`) or as one file for the apps (`--mode app`), with the
  Day and Night stills shown where 3D cannot be drawn.
- `check/`: the checks run in a browser (Playwright): views by Day and by Night (`shot_real.js`, served by `serve2.sh` from the page
  `mk_test2.py` makes), the stills, and the city opened in a frame the way the apps open it (`embed_test.js`).

## Making it

The pictures and models it is made from (Poly Haven, CC0) are not kept here; `tools/fetch_ph.py` fetches them into `assets/`.

```
cd web && npm install
./node_modules/.bin/esbuild src/urbs.js --bundle --format=iife --minify --target=es2020 --alias:postprocessing=./src/pp_stub.js --outfile=dist/urbs.js
cd .. && python3 -I tools/pack_urbs.py --mode app --out appout --stills check/stills
python3 -I tools/pack_urbs.py --mode app --out appout --stills check/stills_np --grade nopurple --np ../phaistos
```

The first file becomes `apps/builtin/scene_babylon.html.gz` (Ingenium, master edition), the second `phaistos/scenes/babylon.html.gz`
(Phaistos), each named with its size and SHA-256 in the json beside it.

N8AO asks for the package `postprocessing` only for a pass this city does not use; `src/pp_stub.js` stands in its place, so the bundle
carries three.js, three-mesh-bvh, fflate and N8AO alone.
