# The waterfalls of the Quiet Screen (4.4)

The falls of the elven valley are drawn from film: a real waterfall, filmed, steadied, its water lifted off the rock
behind it, looped, and laid over each fall of the land, as tall as the fall.

## Credit

The film is "Mt Nimrod Scenic Reserve - Waterfall on Nimrod Stream (video).webm", by David Nind (24 August 2025),
published on Wikimedia Commons and given to the public domain under the Creative Commons CC0 1.0 dedication:
https://commons.wikimedia.org/wiki/File:Mt_Nimrod_Scenic_Reserve_-_Waterfall_on_Nimrod_Stream_(video).webm

CC0 asks for no credit; it is given here all the same. The copy used is the one Wikimedia Commons serves at 1080p
(608 by 1080 points, 60 frames a second). Only the water, as grey frames, is carried; the film itself is not.

## How it is made

1. `make_film.py` (with `film_spec.json`) reads the film at 30 frames a second, steadies it on the rock round the fall,
   finds the water's column row by row, lifts the water off the rock (how much water covers each point, from how far its
   brightness lies from the rock's towards full water), sets the column upright at the film's own proportions, makes a
   loop of 64 frames (2.13 seconds) whose end leads into its start, and keeps the frames as one grey WebP picture,
   `falls.webp` (grey, so that Phaistos's guard against purple has nothing to change), with their measures in
   `falls.json`.
2. `embed_falls.py` puts them into `quiet_screen.html` (the block `qsc-falls-data`).
3. `clean_lands.py` was run once on the valley's pictures of 4.3 (in this repository's history before 4.4): it takes the
   still halo of light round each fall out of `vale_lights.jpg` (the town's lamps are kept) and the still mist beside and
   below each fall's foot out of `vale_land.jpg`.
4. `upright_vale.py` was run once (31 December 2026) on the valley's pictures in `../lands`: the elven valley's middle fall
   (filmed at Yosemite's Upper Falls, laid in by `blender/land_falls.py`) ran down on a slant of about 18 degrees, beside the
   cliff's wet streak; it now falls straight down that streak, its flow straight down, hidden behind the bridge, the gorge's
   rocks and the plants at its foot where they stand in front of it. The owner's words (27 December 2026): "The middle
   waterfall reads really akwardly, please fix it. The direction of the waterfall and basically how it looks overall is
   really off putting a little bit."

The screen draws each fall over the rock beside it, brought across from either side, and lays the film over it: its
colour is the picture's own falling water (silver by night, white by day), never darker than white water would be in
the light on the rock beside it; each fall's film is mirrored and started at its own moment; between two frames, each is
moved down by as far as the water falls in that time, so that the water flows on smoothly; nothing moves in Still mode.
