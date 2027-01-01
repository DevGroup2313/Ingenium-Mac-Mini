# The elven valley's two great arcades: the tall arches made real windows (in preparation, 1 January 2027)

The owner's words (1 January 2027), in order: through the tall arches, "windows filled with rocks, they look like fake and play house";
of them painted dark, "The arches just looked fake with no texture, definition or depth. They looked too clean and painted on and not
real at all."; of a gallery built behind them, "They are floating on air and thick stony walls inside of the would-be windows, these are
just not correct." So each arch is made a real window of the hall, built and lit in 3D, and set into the valley's picture only inside the
arches' openings. Nothing of the apps changes until she approves live preview 20.

| File | What it does |
| --- | --- |
| `spec.py LANDS OUT.json` | measures both arcades in the valley's picture (their columns, their arches' springing and apex, the row they stand on): `arcades.json` |
| `window_plate.py SPEC ARCADE MODE OUT.exr` | the windows in Blender 5.3 (as a Python module): a solid sill wall and sill course, plate tracery (frame, mullion, two lancets with transoms, a round light), about fourteen thousand small diamond panes of old glass each set a little askew, lead behind them, the hall dark within; the valley's own sun (azimuth 139, elevation 15) and moon (125, 30); MODE day_sun, day_sky, moon_sun, moon_sky or lamps (three of the left's windows and two of the right's lit by Night) |
| `exr2npy.py IN.exr OUT.npy` | reads a render into an array |
| `compose.py LANDS_IN SPEC PLATES LANDS_OUT` | tones each render as the valley's pictures are (the sun's gain per colour fitted to the stone above the arches, the sky's one gain), sets it only inside the openings, adds the lit windows in the city's own window colour, and takes away the old lamps' light from the lower storeys and the rock below them |
| `valley_arches20.py NEW NOW OUT.html` | the live preview: the whole valley with the middle falls moving, both arcades close up, the windows against the arches as they are now, by Day and by Night |

Renders: `SS=3 SPP=128 PH_TEX=<the Poly Haven scans, see ../../../../quiet_screen_v3 README> python3 window_plate.py arcades.json 0 day_sun a0_day_sun.exr`, and so
for each arcade (0, 1) and each MODE; then `exr2npy.py` on each, and `SS=3 compose.py <the valley's lands> arcades.json <plates> <out>`.
