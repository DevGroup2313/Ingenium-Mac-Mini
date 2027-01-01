# The townspeople of the live city: how they are made

Held work (31 December 2026): none of these people are in the apps. The city is packed without them unless `tools/pack_urbs.py` is
given `--people DIR`, and they go in only once the owner has approved how they look. They were made in another working session and
are kept here, joined with the newest city, so that the work is not lost.

Each townsperson of Urbs is one GLB file (the figure, its skeleton and its loops of movement) with a JSON note beside it (each
loop's length and, for the walks, the pace the feet keep). The figures are not kept in this folder. The scripts here make them from
downloaded scans, and `tools/pack_urbs.py --people DIR` carries them inside the page at release, when their makers are credited in
THIRD_PARTY_NOTICES. `web/src/people.js` loads, plays and shades them in the city.

## Sources

- Figures: scans of real people by Renderpeople, shared on Sketchfab under CC BY 4.0 ("Eric Rigged 001" first; each figure is named
  in the notices when it is carried).
- Skeleton: MPFB 2's default skeleton (MakeHuman, CC0).
- Movement: the CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu; the database was created with funding from NSF
  EIA-0196217), in Bruce Hahne's BVH conversion, read by `mocapkit.py` and `bvhpose.py` in
  `source/build/thoughts/quiet_v3/babylon/people/`.
- Cloth: Poly Haven's "Terlenka" (photography by colormass, processing by Rico Cilliers) and "Brown Leather" (Rob Tuytel); ambientCG's
  "Fabric 019" and "Fabric 032". All CC0.
- Dress: Herodotus 1.195 (Godley 1920): a linen tunic to the feet, a woollen tunic over it, a small white cloak. The cloak's cut,
  length and drape and the woven band at the hem are interpretation, not attested.

## Steps (Blender 4.5, in the background)

1. `dress.py OUTDIR WHO`: the scan stood and scaled; where a garment will cover it, its own modern clothes are cut away; what is left
   (face, neck, hands, feet) is baked to a picture of its own.
2. `rig_scan.py OUTDIR WHO`: MPFB's skeleton fitted to the figure, its skin weights carried over, and each recorded loop baked onto
   it (rotations carried across, gaze levelled, soles on the ground).
3. `cloth.py OUTDIR WHO still|full`: the tunics cut flat as woven cloth is cut, sewn by the cloth simulation, belted and carried into
   the person's stance; the cloak let fall onto the shoulders. The feet are planted (each ankle held to its place by a knee and hip
   turn, the stance drawn in to 22 cm); each layer is settled under the one above it. `still` renders working checks of the stance;
   `full` bakes the cloth through each loop and writes `WHO_robed.glb` and `.json`. Settings are read from `CLOTH_*` variables
   (for example `CLOTH_CLIPS=idle,talk`, `CLOTH_REUSE=A1,A2,B`).
4. Packing: `gltf-transform prune`, then `gltf-transform meshopt --quantization-volume scene` (the page decodes it with the
   meshoptimizer decoder carried in three.js, MIT).

`guard.sh` runs a command and stops it if its memory passes `LIMIT_MB`. The folder names at the top of `dress.py`, `rig_scan.py` and
`cloth.py` point to the working folder they were written in: set them to your own before running.

## Checks

Run on a baked `.blend` with `blender --background --factory-startup FILE --python checks/NAME.py -- ARGS`:

- `feet2.py clip step`: each foot's lowest point, heel and toe above the ground, frame by frame (in mm).
- `stance.py clip step`: each ankle's offset from its hip and the distance between the feet.
- `flecks2.py clip frames yaw inner outer`: where an inner layer shows through the outer one, seen from the front turned by yaw.
- `wing_bones.py clip frames`: how far the cloak stands off the arms, at five heights below its top (in cm).
- `self_x.py clip frames [object]`: where the cloak passes through itself.
- `backface.py clip frame yaw out.png`: the cloak drawn flat, its outside white and its inside magenta.
- `still_wing.py`, `still_linen.py`, `feet_still.py`: the same measures on the still stance.
- `crumple_full.py`, `blend_bones.py`, `glb_feet.py`, `look_any.py`: crumpling, bone positions, the packed file's feet, and a
  render from any side.

`shot_people.js` photographs a check page of the city (built from the bundle with `mkpage.py`) with people placed as a JSON
description gives them (in the `SPEC` variable), by Day or by Night.
