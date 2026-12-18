# The Citadelle on its real mountain (Quiet Screen 4.5)

The Citadelle Laferrière, as the far shore of the Quiet Screen, drawn on the real ground of Bonnet à l'Évêque and its hills.
Made on 18 December 2026 in Blender 4.5 LTS (Cycles), after a first version on an invented mountain that looked false.

## What is real and what is brought together

* The ground: NASA's SRTM survey at one arc second (public domain), the tile N19W073 as served by the AWS Terrain Tiles
  "skadi" set: https://s3.amazonaws.com/elevation-tiles-prod/skadi/N19/N19W073.hgt.gz
  (11,472,304 bytes; SHA-256 c47491004d9008a51656855c55e0e6f7a16af86de4f7fc26416e28990f176059). `dem.py` reads it, unzipped,
  from `../../dem/N19W073.hgt` (or from the path in DEM_TILE). The tile is not kept here.
* Brought together for the view (terrain_real.py says where): the bay in front of the eye (its level, 120 m in the survey's
  heights, is invented), and the palace of Sans-Souci on its far shore.
* The fortress (place_citadelle_real.py): its great masses after plans and photographs: the prow toward the north, about 40 m
  of wall over the rock with rows of gun ports, the enclosure behind it, two rounded bastions and the roofless quarters. At the
  eye's distance (4.6 km) a wall's stones are far under a pixel, so the walls carry only their weathering: grey-brown stone,
  blackened by rain in long streaks.
* The plants: a closed forest, thickest in the ravines and hollows of the real ground; shrubs on the steepest faces, rock only
  on the steepest of all; gardens and bananas about Milot; palms and sea grapes along the beach.

## Making it

    blender -b -P place_citadelle_real.py -- <out_dir> 1.0 48 night,lamps,day,sway
    NIGHT=moonlit python3 export_band.py <out_dir> citadelle <lands_dir> citadelle 15 282,30

The first renders the band by night (moonlit), its lamps, by day (the morning sun from the left, 30 degrees high) and how
much each point bends in the wind; about 13 minutes on four processors. The second makes the screen's files
(`citadelle_land.jpg`, `_lights.jpg`, `_mask.png`, `_glow.jpg`, `_day_land.jpg`, `_sway.png` and their measures), with a
haze of 1 minus exp(minus the distance over 15 km).

`BORDER=x0,x1,y0,y1` renders one part of the band only (a check, not for the screen); `CAMTEST=x,y,z` looks at the fortress
from near.

## The fourth test (18 December 2026)

Measured in the render, the fortress's sunlit face came out twice as bright as the brightest hundredth of the land and its
shaded face brighter than the forest in the sun, so both read near white, as a pale box. The stone was made about 45 per
cent darker with deeper rain streaks; the levelled summit about it became grass over old stone instead of a pale pavement;
the steepest faces kept more shrubs and darker rock (they had drawn pale streaks down the forest).
