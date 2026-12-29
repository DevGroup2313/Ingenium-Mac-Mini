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
