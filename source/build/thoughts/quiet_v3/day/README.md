# The Quiet Screen's ancient cities by Day

Seven of the Quiet Screen's places (Alexandria, Thebes, Babylon, Tenochtitlan, Angkor, a Minoan town and Númenor) were rendered by
Night only, so by Day the screen showed them in the night's shadow under a day sky. These are the tools that render them by Day.

- `land_ancient.py CITY OUT final`: the city's own scene in Blender. With `LAND_DAY=1` it is lit by the sun (from the moon's bearing)
  and the sky's light, with no lamp; `LAND_RES=1` renders it at the size of its Night picture.
- `land_explore.py`: what `land_ancient.py` reads to place its parts.
- `land_export.py OUT/channels.npz DEST day=1`: the screen's Day picture (`DEST_day_land.jpg`, `DEST_day.json`), laid on the very
  rows of the Night picture when `DEST.json` (the Night picture's note, from `../lands`) is beside it.

They read the shared parts in `../ring` (`land_lib.py`, `land_kit.py`, `land_real.py`, `land_tone.py`) and the photo scans that
`../ring/tools/fetch_assets.sh` brings (all CC0, from Poly Haven). This folder is apart from `../ring` so that a change here never
restarts the renders of the screen all round.

`.github/workflows/quiet-day-render.yml` renders the seven cities on GitHub's machines, one job each, and keeps each city's two files
as an artifact named `quiet-day-<city>`. Nothing is built or released there.
