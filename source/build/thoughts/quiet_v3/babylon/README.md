# Babylon about 575 BC: the stills of the visit (stage 2, the realism pass, sources)

These scripts build the scenes of the Babylon visit in Blender 4.5 (Cycles) and render them by Day and by Night. They are the sources
only: the pictures join the apps once they are approved.

Held work (31 December 2026): kept here, joined with the newest sources, so that it is not lost. No build of an app reads this folder.

## What each part does

- `scene/bridge_scene.py`: the whole scene and its views (`quay`, `bridge`, `river`, `river_ne`, `boat`, `street`, `tower`).
  Run: `blender --background --factory-startup --python scene/bridge_scene.py -- OUT.png WIDTH HEIGHT SAMPLES day|night VIEW`.
  A check: with `BAB_DEBUG_RAYS="x,y;x,y"` it prints what the camera sees through those pixels of an 1100 x 688 picture (the
  object, its material and the place in the street grid's u and v).
  By Day and by Night the city is the same city: every number that lays it out is drawn in both, whatever is shown (the bridge's
  logs are drawn by Night too, though by Night they are taken up).
- `scene/water.py`: the river's surface, a mesh laid round the camera with wind waves, slicks, the piers' wakes and foam.
- `scene/surfaces.py`: photographed surfaces (brick, plaster, gypsum wash, earth, paving, rough wood, stone) with weathering. The
  earthen plasters are laid large and calm, their colour held near the clay's own and their relief raised, so that a wall seen
  along the street shows a hand-laid surface catching the light, not a painted one; the river walls and towers carry stronger
  stains and rain streaks; each log of the bridge has its own tone, grime in the gaps between them. Corners are worn pale within
  24 cm, but within 4 cm on a piece no thicker than 55 cm (the thickness soften.py records), so a tooth's narrow face keeps its
  colour.
- `scene/city.py`: the river walls with their gates, the houses of the west bank on their grid, their walls on the street in teeth
  about a metre wide, each standing a little further out than the one before (K, Merkes), the doors arched in the advanced faces,
  shut or open on dark rooms, their thresholds below the risen street; the precinct's gateways.
- `scene/soften.py`: the walls as hands made them: near the camera every wall is rebuilt finer, its edges rounded, its faces
  bulging and sagging a little, its tops worn and its foot eaten; further off the edges are only rounded. A piece no thicker than
  55 cm (a tooth of a street front, a parapet, a jamb) keeps crisp corners and flat faces, so its step reads as a step.
- `palm/palmlib.py`, `palm/frondgeo.py`: date palms with modelled fronds and leaflets.
- `people/mpfbkit.py`, `people/boatmen.py`, `people/townsfolk.py`: the people, on MPFB 2 bodies, dressed and posed.
- `people/bvhpose.py`, `people/mocapkit.py`: the townspeople's poses taken from recorded human movement (below): each limb is
  given the turn it made in the recording away from the recording's own rest pose; the feet set on the ground; the tunics and
  skirts then fall and settle as cloth over each body (Blender's cloth simulation), the woollen tunic and the linen one below it
  one cloth with a rolled hem between; the mantle is laid over the body, its edge evened and rolled, its folds falling from the
  shoulders; the women's veils fall from the crown past the cheeks to the shoulders and close on the breast, open at the face and
  the throat, hanging straight down from the breast and never drawn in under it.

## Sources

- K: Robert Koldewey, The Excavations at Babylon, tr. Agnes S. Johns (London: Macmillan, 1914).
- H: Herodotus, Histories, tr. A. D. Godley (Loeb, 1920), book 1.
- Strabo, Geography xvi.1.5, as K quotes it in Greek (the translation in the code is mine): palm wood for beams and pillars, and
  the doors smeared with asphalt. Strabo wrote some five centuries after the city shown here.

What follows K or H says so in the code; what is a reconstruction says so too. Among the reconstructions: the river walls' height,
towers, battlements and arches; the houses' plans and plaster; the tower's stages and its shrine's form (K doubts the measures of
seven stages); the colours of the woollen tunics, the cut of the mantle, the women's and the workers' dress; which houses are washed
with gypsum; the lamps on the door jambs, in the river gates, at the foot of the tower's stair and in its shrine (H 1.193: the
Babylonians' only oil was made from sesame); the wood of the bridge's logs and the stone of the piers' caps. In stage 2 also: the
teeth's size and the doors' arches (judged from K's reconstruction drawing of the Great House in Merkes and his photograph of a
house front there, looked at for proportion only); how many doors stand open; the pegs where lamps stand by the doors and the
lamps on the roofs (K: "The evenings and nights were spent on the flat roofs"); the jars, baskets of dates and sacks of grain by
the doors (H 1.193), the dates on the nearest heaps drawn one by one; the litter, dung and hollows in the street (K: the streets "usually unpaved", the street a "depository of all
sorts of rubbish", one steps down into an old house), gathered along the walls; who does what in the street; the ass's baskets;
the washing on lines on some roofs (the linen and the wool of H 1.195); the thin smoke of cooking fires rising from the courts by
Day (K: business carried on "in the open air, in the courts"); a few reed stalks and bits of straw afloat near the camera, as if
lost from the round boats' filling of reeds (H 1.194: the boats are filled with reeds, sold at Babylon with their frames); by Day
the dung of the asses, straw and chaff on the bridge's logs, most of it pushed to the sides and lodged in the gaps; by Night a watch lamp in a crenel of every other tower of
the river walls (no source tells of them).

## Assets (not in this repository)

- Poly Haven (CC0): brown_brick_02 and brown_mud_dry (Rob Tuytel); clay_block_wall, clay_plaster and damaged_plaster (Amal Kumar);
  clay_floor_001 (Dimitrios Savva, photography; Rico Cilliers, processing); rough_wood and large_sandstone_blocks (Rob Tuytel; of
  the latter, its band of plain blocks only); the sky "Kloofendal 48d Partly Cloudy" (Greg Zaal, Jarod Guest).
- "Donkey in Profile" by iRahulRajput, CC BY 4.0: https://sketchfab.com/3d-models/donkey-in-profile-258569ef657b48e597ca0a167642b512
- "Seagull" by Dayvable, CC BY 4.0: https://sketchfab.com/3d-models/seagull-dc42ffc81c86480e9e7f7752fa134174
- MPFB 2 and the MakeHuman system assets (CC0): bodies, skins, hair, eyebrows, eyelashes and eyes.
- Motion capture: the CMU Graphics Lab Motion Capture Database, in the BVH conversion by Bruce Hahne ("CMU places no restrictions
  on the use of the original dataset, and I (Bruce) place no additional restrictions on the use of this particular BVH
  conversion"). As CMU asks: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with
  funding from NSF EIA-0196217." Recordings used: 07_01, 08_01, 13_23, 13_27, 16_15, 17_08, 18_08, 19_08, 69_70, 70_04, 77_01,
  77_02, 79_89, 82_05, 91_10, 91_29, 93_07, 104_19.
