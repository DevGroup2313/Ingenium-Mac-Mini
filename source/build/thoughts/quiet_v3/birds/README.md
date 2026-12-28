# The birds of the Quiet Screen (4.4)

By day, small flights of gulls cross the sky of the Quiet Screen. Since 4.4 each gull is drawn from pictures rendered
from a real three dimensional model, in place of the drawn birds of 4.3, which still fly when these pictures are absent.

## Credit

The gull is made from "Seagull" by Dayvable, published on Sketchfab under the Creative Commons Attribution 4.0 licence
(CC BY 4.0, http://creativecommons.org/licenses/by/4.0/):
https://sketchfab.com/3d-models/seagull-dc42ffc81c86480e9e7f7752fa134174

Changes made here: the model's wing beat was made gentler (each key brought 15 per cent of the way towards its gliding
pose), and the bird was rendered from fifteen views as grey pictures with their facing and sky light, as described below.
The model's own textures are not carried; only these renders are.

## How the pictures are made

1. `atlas_bird.py` (run in Blender 4.5, with `gull_spec.json`) renders the bird from five bearings (50 to 130 degrees off
   the bill) and three heights (4, 14 and 26 degrees below it), at twelve steps of one wing beat and once gliding: 195
   pictures, each with its colour, cover, facing and the light reaching it from the sky.
2. `pack_atlas.py` packs them into two WebP pictures: `gull_c.webp` (lightness and cover) and `gull_n.webp` (facing,
   sky light and where the bill is yellow, at half size), with `gull.json` (where each picture lies). Both pictures are
   grey, so that Phaistos's guard against purple has nothing to change; the bill's yellow is kept as a number in
   `gull.json`.
3. `embed_birds.py` puts them into `quiet_screen.html` (the block `qsc-bird-data`).

The screen lights each picture by the hour of the day it shows (sun, sky and haze), turns it to the bird's heading and
bank, and mirrors it for birds seen from their left side.
