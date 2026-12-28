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

Ingenium 8.76 and Phaistos 3.70 (23 December 2026): the river, the palms and the sky by Night made real (the code's comments call this work 8.75, the number it was made for; another working session released 8.75 first, and the work shipped as 8.76). The owner's words (19 December
2026): "The water for the river looks really fake and synthetic, it does not look like real water with natural movement ... Please make
the river look like a real moving river"; of the first answer, which made the water silty with scum by the quays: "The river just looks
gross and dirty now, not better and more realistic. I am not a fan"; "The trees and trunk also look really fake and crappy and need to be
fixed as well, not just the river"; and "The night sky looks a bit fake, please fix it."

- The river: clean, clear water, its ripples a spectrum of wind-blown waves (Phillips's spectrum, as Tessendorf lays it out in
  "Simulating Ocean Water", 2001) that tiles without a seam and holds no one wave the eye could pick out; it moves in gusts. Where the
  river wets the quay, its steps, the boats and the far bank, they are simply darker, up to an uneven line, with no green and no slime.
- The far bank: Babylon's western half behind its own quay, seen across the water through the haze (houses, a few windows lit by
  Night, palms on the walk and in groves beyond, the far wall with its towers).
- The palms: a real date palm, PlantCatalog's "Realistic HD Date palm (16/78)" (Sketchfab, CC BY 4.0, credited in the notices),
  made ready by `tools/palm_plantcatalog.py`: a round trunk after the model's own girth at four heights, its bark laid as the model
  lays it; the crown in three copies, every leaflet near at hand, a little over half of them across a square, one in seven far off
  (in the two farther copies each leaflet one flat quad, 1.6 and 4.2 times as wide, so a crown across the river keeps its fullness).
  The far palms out of view are not drawn. The palm crown's material reads four pictures and the trunk's two (with the shadows'
  maps, well under sixteen); their shadows follow the sway.
- The sky by Night (`tools/sky/night_sky.py`): every star a real one, from the Yale Bright Star Catalogue, with its own brightness and
  colour; NASA's Milky Way (Deep Star Maps 2020) and moon (CGI Moon Kit); all set as they stood over the city about 575 BC. The night is
  darkest overhead and blue-grey toward the horizon, the air round the moon holds its light, and a faint warmth from the lamps lies low
  over the city.
- The fires: iron fire baskets (cressets) on posts, fire bowls of fired clay, heavier brackets; a torch now lights the wall beside it
  as a torch does, without the white disc its old strength burnt into the wall.
- Cloth: awnings, bales and sails as linen and wool, the blues undyed linen and the reds and yellows faded.
- No face of the city longer than 40 m: the quay and the riverside walk were laid as strips 2.3 km long in two faces each, and along
  the quay's four-centimetre bevel the graphics chip placed them with too little precision, drawing a thin magenta line the river's
  length. The viewer now halves such faces as it loads (`splitLong`), sharing each new point between the faces on either side.

Ingenium 8.77 and Phaistos 3.70 (23 December 2026): the walls and the fires. The owner's words (19 December 2026): "The walls and the
city overall still looks really rough and is not quite up to standards yet"; and "the buildings and houses as well as the lit fires and
holders looks crappy, please fix that."

- Baked brick: the photograph of rough clay blocks is kept only as the bricks' grain, at a third of its contrast and relief (`qn_bg`
  0.35); at full strength it stood up from the walls in puffed cells, as crumpled paper. Over it the shader lays the courses as Babylon
  laid them: bricks a foot square (about 33 cm, 8 cm high in the face), each course offset by half a brick, set in bitumen with dark
  joints (Herodotus 1.179), each brick a little paler or warmer from its firing and a few dark and over-fired, each arris rounded down
  into its joint in the normals so the courses read in the light. Where the courses grow too fine to draw, the wall keeps their mean, so
  it neither shimmers nor pales with distance.
- Mud plaster and lime wash: the relief calmer, the lime wash most of all (`qn_mn` 0.55, `qn_ln` 0.30). The foot of every wall, brick
  or plaster, is darkened by splashed rain, rising damp and the street's dust up to a ragged line about knee high, and the washed walls
  carry faint streaks where rain ran down from the roof's edge.
- Doorways and arches: the far wall within is lit most low down, by the light the ground throws in, and least toward its head; and the
  whole opening takes one shade (a seed from each point's own cell had split an arch down its middle where two cells met).
- The fires that stand free: their light is reckoned 0.55 m over the flame, so the rim of the bowl or the ring of the basket is lit
  orange and not burnt white; the bowls on their posts along the river walk light the walk round them (target 40, reach 22 m), the
  baskets on the posts of the Processional Way, close to its walls, a little less (14, reach 18 m), so the wall beside each is lit warm
  and not pale. The torches on the walls keep their strength.
- The posts under the bowls (tools/babylon7.py makes them squares of sawn timber 12 cm across and 2.2 m tall, which by Day read as
  planks on end) are dressed as logs of date palm, the timber of the Babylonian plain (`palmLog`): 23 cm across at the foot and 19 at
  the head, thirty-two sides and a ring every 7 cm where the old leaves were cut, fibrous streaks, damp and darker low down, blackened
  under the fire, an iron band below the head, standing on two courses of stone. The holders' material is matte (roughness 0.9).
- The jars and pots: sixteen sides, drawn smooth with a material of their own, where twelve flat facets made each look cut from card.
- The stills are shot with `check/stills.js` (1920 by 1080, every key and panel hidden) from still_day and still_night.

Ingenium 8.81 and Phaistos 3.78 (24 December 2026): the trees of the Hanging Gardens (the code's comments call this work 8.80, the
number it was made for). The owner's words (19 December 2026): "The trees
and trunk also look really fake and crappy and need to be fixed as well, not just the river." The palms have been a real date palm since
8.76; the gardens' other trees were still stand-ins made from Poly Haven's scans: island trees given olive sprigs for leaves, and a
succulent (Othonna cerarioides) standing for cypresses.

- In their places now, from PlantCatalog's models on Sketchfab (CC BY 4.0, credited in the notices), made ready by
  `tools/trees_plantcatalog.py` with the functions of `tools/prep_trees.py`: where babylon7 planted olives, tamarisks ("Realistic HD
  French tamarisk" 15/20 and 20/20, Tamarix gallica), standing some 5.2 to 7.3 m as planted; where it planted cypresses, poplars
  ("Realistic HD Lombardy poplar" 2/75 and "Realistic HD Black poplar" 2/105, Populus nigra), some 7 to 10 m. The bushes (searsia,
  Poly Haven) are kept as they were.
- Why these trees: Herodotus writes (1.193, in G. C. Macaulay's translation) that the Babylonian land "does not even attempt to bear"
  trees, "either fig or vine or olive", and that its people use "no oil of olives, but only that which they make of sesame seed". The
  Euphrates poplar (Populus euphratica) is in the Flora of Iraq, and an Akkadian poem of the eighteenth century BC, "Tamarisk and Palm",
  sets the tamarisk beside the date palm. The scans are of their relatives, so no exact species is claimed.
- Each leaf (a poplar's) or spray (a tamarisk's) is a card in its own plane, cut to its own box on its picture, in a random order, the
  first part of them drawn further off, each grown so the crown stays as full; each knows how open it is to the sky through its own
  crown; the bark is thinned in three levels. Each kind's leaf pictures stand side by side in one sheet, their colour turned a little
  (`prep_trees.greener`): the poplars' yellow olive to a deeper living green, the tamarisks' grey green kept cool.
- `check/shot_real.js` and `__urbs.go` take a field of view (`fov`), for checks only, so that the terraces can be photographed close.
- The stills (the gate seen from its square) hold no tree of the gardens; they are shot again all the same, with `?strong` in the
  address (`check/stills.js`): a machine with four processors or fewer counts as weak, and a weak one draws no shade where things
  meet (N8AO), which the stills have always had.

## What is here

- `web/src/urbs.js`: the city, drawn live with three.js (r187): walking and looking, the Places, Day and Night keys, the photographed
  sky and its clouds, the trees moving in the wind, the Day and Night looks, and the grade with no purple for Phaistos
  (`window.STREET_GRADE = "nopurple"`).
- `tools/babylon7.py`, `tools/b7lib.py`: the city built in Blender (run inside Blender or with Blender as a Python module).
- `tools/export_city.py`, `tools/prep_*.py`: the city, its ground, its textures and its trees made ready for the web
  (`prep_trunk.py`: the palm trunk and the doors' planks; `prep_walls.py`: the lime wash and the paving).
- `tools/torch_stands.py`: what holds each lamp (a pole, a stand, a bracket, or the tripod); `tools/mark_windows.py`: each window's own
  frame, so the wall's thickness is drawn round it.
- `tools/sky/`: the photographed sky (an HDR photograph of a real sky, CC0) cut into a sky dome and cloud light maps. `tools/sky/night_sky.py`
  (8.75): the stars, the Milky Way and the moon as they stood over Babylon about 575 BC.
- `tools/palm_plantcatalog.py` (8.75): the date palm (PlantCatalog, CC BY 4.0) made ready for the web, in place of `lod_palms.py`.
- `tools/pack_urbs.py`: packs the city as a folder of files (`--mode files`) or as one file for the apps (`--mode app`), with the
  Day and Night stills shown where 3D cannot be drawn.
- `check/`: the checks run in a browser (Playwright): views by Day and by Night (`shot_real.js`, served by `serve2.sh` from the page
  `mk_test2.py` makes), the stills, and the city opened in a frame the way the apps open it (`embed_test.js`).

## Making it

Ingenium 8.91 and Phaistos 3.85 (26 December 2026): the city in eight languages. The owner's word (25 December 2026): "please make sure that everything in the apps are fully translated in all 8 languages".

- `web/src/words.js` holds the city's words in English, French, Haitian Creole, Spanish, Portuguese, Italian, Dutch and German: the veil, the keys (Back, Places, Day, Night), the two hints, the steps while the city opens, the names of the places and the lines under them, and the line shown with the still picture. `tools/pack_urbs.py` sets it as a plain script before the city's data, so the veil reads in the app's language from the first frame; `src/urbs.js` asks it for the rest (`say(key, English)`).
- The language comes from the app that opens the city (`STREET_EMBED.lang`, which Ingenium's modules/r447.js now gives), else from `?lang=` in the address, else from the browser; any other language reads in English.
- On a phone or a tablet the hint stands above the walking pad, as wide as the screen allows (before, the two overlapped).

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
