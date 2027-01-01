# Vesta's head: a round temple across its lake (made 31 December 2026)

Her words (31 December 2026): "The Vesta page is far too plain and must also be included"; then "Give Vesta one", and of the two kinds
offered, both. Of the first preview (a far shore laid on the pool, its left end fading into the water): "I hate everything about the
Vesta preview, it is just plain ugly and crappy. I HAVE TOLD YOU THAT I HATE THE HALF FADED 3D CARD LOOK! I HATE IT!", and "I truly hate
the half shading of the 3D header cards, I want you to stop applying them to the 3D header cards when you are redesigning them."

So Vesta's head is one whole scene, clear across the card, with no fade, veil or shading anywhere:

- `vesta.py`: the scene (Blender, Cycles; it reads the Forum's kit, `../forum`, as Delphi and Ephesus do). A round temple in the manner
  of the Temple of Vesta at Tivoli (eighteen Corinthian columns round a round cella, on a podium, under a low conical roof with a bronze
  finial) on a quay of dressed stone, its steps going down into the water; stone pines and cypresses round it, an open lawn on the left
  (behind the words, where no tree stands), wooded hills and far mountains. By Day the afternoon sun under Poly Haven's
  `kloofendal_48d_partly_cloudy_puresky` (CC0); by Night the moon behind the eye under `solitude_night` (CC0), read higher by
  `vesta_sky.py` so only its sky stands above the horizon, the hearth's fire glowing in the temple's door and torches on the quay. The
  lake is a still mirror. The eye is the pool's own (modules/r291.js), its frame wider than any card (from -1.25 to 0.60 across and -0.32
  to 0.29 up, in the pool camera's tangents at the card's base framing), so the card reads the picture by direction however it is framed.
  Beside the picture it writes `<out>_mist.png` (each point's distance) and `<out>_lake.png` (the lake shining pure green).
  `blender -b -P vesta.py -- out.png 3134 1033 48 day` (64 samples by Night; `LAKEONLY=1` writes the lake's outline alone).
- `vesta_compose.py`: the far land in its haze, the sky drawn a little toward Ingenium's pastel by Day (as `../forum/compose2.py`), the
  lake's reflection of each the same; and the land's outline beside the lake (white where the picture is drawn as it is).
- `patch_r291.py`: the pool draws the picture when one is given: the picture by direction, the pool's own water where the picture shows
  its lake (it ripples the picture's own reflection, more gently than before), the stones as before; no fog, no darkening under the
  words, the drifting mist lighter. With no picture the pool draws exactly as before.
- `make_r471.py`: writes `source/build/modules/r471.js` (the two pictures as WebP, the land's outline as PNG, the frame, and the words'
  rules: the darkest ink with a white halo by Day, a light ink with a dark halo by Night, as on Lector's card).

The temple is a reconstruction in spirit only: no measured temple is copied and the sizes are approximate. The skies, the rock, the
stone and the trees' pictures are from Poly Haven (CC0).

## The crisp sky (1 January 2027, Ingenium 9.18)

Her words (1 January 2027): "The Vesta page has the weird blurry clouds that I dislike, please fix it." The approved picture (the render
`v4`, composed by `vesta_compose.py`) was rendered under an 8K photograph of the sky read about 1.7 times enlarged across the card, and by
Night under Solitude Night, a long exposure whose clouds smear. The scene script has changed since v4, so the render is kept and only its
sky is taken anew (`vesta_recrisp.py`): each pixel's direction from the pool's eye; the photograph's turn found by matching the render's
own sky (151.7 degrees by Day, r 0.994; 298.7 by Night, r 0.999); the render's colours matched to the photograph's by a table learned in
the open sky (error under 0.3%); then the sky read from the 16K photograph of the same sky (`kloofendal_16k.jpg`), 1.6 times wider so
that its clouds are never enlarged, turned to 31.7 degrees (her clouds, well formed with open blue between them); by Night the same
clouds moonlit (`vesta_night_sky16.py`, in the very colours of the night it replaces, measured height by height). The lake's mirror of
the sky is taken the same way; the mirror of the land is kept. At the trees' edges the render's own sky beside them is what is taken away,
and by Night (KEY=1) the sky's share of each edge pixel is read from its brightness, so no light rim is left round the trees.
    SKYK=1.6 ABSTH=31.7 python3 vesta_recrisp.py v4_day.png v4_day_mist.png v4_day_lake.png kloofendal_48d_partly_cloudy_puresky.jpg kloofendal_16k.jpg v4c_day.png
    KEY=1 SKYK=1.6 ABSTH=31.7 python3 vesta_recrisp.py v4_night.png v4_night_mist.png v4_night_lake.png solitude_night_sky.jpg night16.jpg v4c_night.png
    python3 vesta_compose.py v4c_day.png v4_day_mist.png v4_day_lake.png v4cday day 0.6640   (and the Night)
    WEBPQ=80 python3 make_r471.py v4cday.png v4cnight.png v4cday_land.png ../../../build/modules/r471.js
Live preview 35 (`vesta_card_live.py`). The land outline and every other part of the module are as they were.

## The hourglass (1 January 2027, Ingenium 9.18)

Her words: "The sand from the hourglass and the hourglass 3D instrument itself looks fake and not realistic at all"; then "I want you to make
the sand inside of the hourglass purple, and make it the default look but keep the natural sand colour look as an alternate option for me to
choose from. The hourglass only looks good in gold, it looks too pale and faded in silver"; and of live previews 37 and 37b: "I approve of the
Vesta hourglass previews, please build them all into the app".

- `hourglass_real.py` (Blender, Cycles; the instruments' kit `../../previews/ing_common.py`): the glass one smooth blown double bulb (a
  Catmull-Rom profile turned and given a wall), turned collars, three straight turned posts (none before the neck), the plates with the rope
  edge and the violet band, Ingenium's star engraved in the top. The sand's shape at each moment is worked out from its volume: in the top
  bulb a funnel opens over the neck while the level falls; in the bottom bulb a cone grows at sand's angle of rest (about 32 degrees).
  Two modes: `base` (the whole instrument, the glass empty) and `states N` (the glass and sand only, the frame hidden and the front posts
  held out, first `empty` and then N moments, with `meta_states.json`).
    `ING_METAL=gold blender -b -P hourglass_real.py -- r/base_gold_day day 900 128 base` (and `night`)
    `HGSILVER=rich HGSK=0.78 HGSR=0.10 HGCARDS=1.4 blender -b -P hourglass_real.py -- r/base_silverR_day day 900 128 base`: the silver
    polished and deeper, mirroring dark cards (seen in the metal, never by the camera), so it is no longer pale
    `SAND=purple PURPLEV=3 ING_METAL=gold blender -b -P hourglass_real.py -- r/day_purple day 900 128 states 24` (and `night`), and
    without `SAND` for the natural sand (`r/day`, `r/night`)
- `make_r472.py ... r` then lays them into `modules/r472.js` (16 of the 24 moments of each sand, by Day and by Night; the sand alone is
  taken where a moment differs from the empty glass). `patch_r459_extra.py` gives the customising panel a page's own row, for the sand.
