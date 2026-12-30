# The Roman Forum with the Temple of Concord, for Concordia's head (a preview, 29 December 2026)

Her words (29 December 2026): "Please build the Roman Forum with the Temple of Concord. Please show me the previews first before building
them into the app". Not in the app yet: the preview was sent to her for her approval.

A real 3D model, built by a script in Blender 4.5 (Cycles): the west end of the Forum as it may have looked about AD 200, seen from the
square. The Temple of Concord in the middle, the Temple of Vespasian and Titus and the Temple of Saturn to its left, the Rostra before
them, the Arch of Septimius Severus and the Basilica Aemilia to its right, the Tabularium and the Capitoline (the Temple of Jupiter
Optimus Maximus, the Arx, a portico and shrines, cypresses, pines and scanned trees) behind. Sizes follow common reconstructions and are
approximate. By Day: a low morning sun on the marble. By Night: the moon, braziers on the temple stairs, the doors open on their lamps,
lamps in the Tabularium's arcade.

- `forum1.py`: the scene. `blender -b -P forum1.py -- out.png 2254 940 64 day` (or `... 96 night`); the sky is left clear and a mist
  pass is written beside the picture.
- `compose.py`: lays the render over Ingenium's own sky (`ing_day`: lilac; `ing_night`: violet, with stars) with the haze.
- `build_preview.py`: the one-file preview (Concordia's head by Day and by Night, and the whole picture).
- `haze.py`: the same laying-over, with the sky's colours given on the command line (for trials).
- `b7lib.py`: Ingenium's own copy of the material and plant helpers (they began in the Babylon scripts made for Phaistos).
- `get_forum_assets.py`: the textures (Poly Haven, public domain, CC0, 1k): marble_01, white_sandstone_blocks_02, large_sandstone_blocks,
  stone_tiles, clay_roof_tiles, large_red_bricks, saved as `<name>_diff.jpg`, `_nor.jpg`, `_rough.jpg` in /home/user/tools/assets/tex;
  clay_plaster and clay_block_wall come from the same place. The scanned trees and bushes (island_tree_01, island_tree_02,
  searsia_burchellii; Poly Haven, CC0) are .blend files in /home/user/tools/assets/models/<name>/ (`get_models.py`).

## The second making (29 December 2026, built into Ingenium 9.08)

Her words of the first: "The Roman forum looks poorly, the trees ... look marshmallow-like ... The buildings looks legos-like"; of the
night sky: "there are no clouds, the stars still look super fake and there is no moon". She asked for it to be built into the app.
- `forum2.py` and `forum2_rest.py`: the scene again, every moulding a swept profile, fluted columns, Corinthian and Ionic capitals made
  once and repeated, roofs of real cover tiles, stone in courses with rounded edges and weather, statues modelled, the hill's ground a
  photographed ground (aerial_grass_rock, dry_ground_rocks), the trees of thousands of foliage cards (`foliage_tex.py` makes the sprays)
  with scanned olives and bushes. The head's view: `CAMX=-6 CAMY=25 CAMZ=2 PITCH=20 blender -b -P forum2.py -- h_day.png 2254 940 64 day`
  (and `... 96 night`).
- `compose2.py`: by Day, the render over the real photographed sky (kloofendal_48d_partly_cloudy_puresky, azimuth 150) softened toward
  Ingenium's pastel. `compose3.py`: by Night, the render over a real photographed moonlit sky (solitude_night: the moon among fair clouds
  that it lights), turned round so its moonlit streaks stand beside the moon, read 13.95 degrees higher so the moon stands above the
  temples, its over-exposed moon drawn in toward its centre (nothing painted), darkened to a true night and drawn a little toward
  Ingenium's indigo. `MIRROR=1 CLARITY=2.2 NEXP=0.5 python3 compose3.py h_night.png h_night_mist0001.png <solitude_night.jpg> out 291.5 54 20 13.95`
  (A first Night sky, a drawn moon over the Day's clouds, had a drawn edge to its clouds and was not used.)
- The pictures, as WebP, are carried by `source/build/modules/r465.js` (the card: no veil, halos round the letters, the movement in gold
  a little smaller and further right).

## The moon set right (30 December 2026, Ingenium 9.10)

Her words: "The moon is still wrong and looks smudged"; and of the first answer: "There is still this weird circle effect around the
moon, please fix it". The night photograph's own moon was blown out by its long exposure into a glare some seventeen degrees across,
clipped to white for about a hundred pixels round it. The first answer cut a hole in the glare and filled it with dim sky: the
brightest place became a dark disc, and the clouds outside kept their glare as an arc. Now `compose3.py` with `MOONDISK=<diameter px>`
calls `moon_disk.flatten_glare`: the glare is measured ring by ring round the moon (each ring's middle value, per colour), smoothed,
kept falling outward, and taken away whole before the night's grade, so the clouds keep their own grain; where the photograph holds
no grain (clipped to white) the grain fades out smoothly. After the grade the moon's light is laid back as a smooth glow of the
photograph's own shape (MOONWIDE), a narrow soft bloom (MOONGLOW, MOONAUR), and the clouds near the moon a little brighter (MOONLIFT):
each a smooth curve of the distance, so nothing shows a ring. Measured on the result: going outward from the moon the light never
rises again. Then `moon_disk.moon` sets the Moon itself there, drawn from NASA's photographic colour map of the Moon
(`lroc_color_2k.jpg`, NASA's Scientific Visualization Studio, CGI Moon Kit, https://svs.gsfc.nasa.gov/4720, from the Lunar
Reconnaissance Orbiter's camera; public domain, credited in THIRD_PARTY_NOTICES.txt), north up and turned a little, its seas and
craters crisp. Concordia's Night: `MOONDISK=54 MIRROR=1 CLARITY=2.2 NEXP=0.5 python3 compose3.py h_night.png h_night_mist0001.png
<solitude_night.jpg> out 291.5 54 20 13.95`.
