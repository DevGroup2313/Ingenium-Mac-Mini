# The Quiet Screen all round (version 5.1, 29 December 2026)

Her answer (29 December 2026), of how the Quiet Screen's places become navigable: "Views first, then 3D". So each place is
rendered all round, by Day and by Night, from more than one spot on the water: the eye can turn and look every way, and step from
one spot to another. The sky, the water, the moon, the stars, the birds and the lantern stay the screen's own, drawn live as before.

This folder is Ingenium's own copy of the tools that make a place all round. The scenes are Blender 5.3 scenes (used as a Python
module: `pip install bpy==5.3.1 numpy scipy pillow`), lit by Cycles; the photo scans they use come from Poly Haven (CC0) and are not
kept here (`tools/fetch_assets.sh` and `tools/fetch_hidden.py` fetch them, each file's MD5 checked against Poly Haven's list).

| File | What it does |
| --- | --- |
| `land_lake360.py` | the lake of the four quiet scenes, its shores carried all the way round the boat (made from `land_lake.py`) |
| `land_export360.py` | the screen's pictures from a render all round: the land, its lights, its mask and its glow, and their note |
| `land_lib.py` | the camera (`LAND_AZ=180`: all round; `LAND_EYE=x,y`: where the boat stands, in metres), the render, the channels |
| `land_real.py`, `land_wild.py`, `land_kit.py`, `land_tone.py` | the realism kit, the trees and rocks, the shapes, the film's curve |

## Making a spot of the lake

```bash
LAND_AZ=180 LAND_RES=1 LAND_EYE=0,0 LAND_ASSETS=./assets python land_lake360.py out/a final
python land_export360.py out/a/channels.npz exp/lake_a land_top=13
LAND_DAY=1 LAND_AZ=180 LAND_RES=1 LAND_EYE=0,0 LAND_ASSETS=./assets python land_lake360.py out/a_day final
python land_export360.py out/a_day/channels.npz exp/lake_a land_top=13 day=1
```

A ring is 16384 by 1024 points at `LAND_RES=1` (the same angle for each point as the screen's band), rendered in tiles of 2048 so
that it fits in a machine's memory. The workflow `.github/workflows/quiet-ring-render.yml` renders the spots on GitHub's machines,
each spot and look a job of its own, and keeps their pictures as the run's artifacts; nothing is released by it.

The spots of the lake (metres; x to the right of the first view, y straight ahead from it):

| Spot | Where | Eye |
| --- | --- | --- |
| a | the middle of the lake, the screen's own view | 0, 0 |
| b | near the island of granite and its firs | 20, 170 |
| c | by the wooded point and its reeds | -69, 98 |
