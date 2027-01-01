# The Quiet Screen 5.1: all round, with spots (Ingenium 9.05)

What turned the Quiet Screen's lake all round, kept beside the screen's sources:

- `patch_qs51_ring.py`: the screen turns the whole way round where a place's land is all round (`thoughts/quiet_screen.html`).
- `patch_qs51_spots.py`: a place's spots: a small light on the water toward each other spot, which takes the boat there.
- `spots_places.py`: the lake's three spots in `places.py` (the middle of the lake, by the island, by the wooded point).
- `patch_places_webp.py`: every place's pictures carried as WebP, which leaves room in the editions (GitHub keeps no file over 100 MiB).
- `scale_ring.py`: the rings (rendered 16384 wide by `../ring`) scaled to 8192 wide for the page, Day and Night on the same rows.

They were applied once, for 9.05; they are kept here, apart from `../ring`, so that keeping them never restarts the ring's renders.
