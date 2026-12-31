# Delphi, the head of Vocatio (made 31 December 2026)

Her words (31 December 2026): "The Vocatio 3D instrument needs to be made gold and it needs its own 3D landscape". Of the places
shown to her for each page: "Approve these places (Recommended)", Delphi for Vocatio. Phaistos has no Vocatio page, so this head is
Ingenium's alone.

The sanctuary of Apollo at Delphi, made in Blender (Cycles) for Vocatio's head, by Day and by Night:

- `delphi.py`: the scene. The Temple of Apollo on its terrace above the polygonal wall, the Stoa of the Athenians, the Altar of the
  Chians, the Athenian Treasury on the Sacred Way, the theatre above; the Phaedriades behind them (the two cliffs of Mount Parnassus,
  the Castalian cleft between), shaped by value noise so that no fissure, ledge or crest repeats, and streaked with ochre, rust and
  dark water marks in their own material (`cliffface`); scree and boulders at their foot; pines, cypresses, olives and maquis; the
  far ridges in broad patches with no near grain. By Day the sun from the east-south-east, raking across the cliffs, and pilgrims on
  the Sacred Way; by Night the moon from the south-west, lighting the cliffs softly, and the altar's fire, braziers and torches lit.
  It reads the Forum's kit (`../forum`), as Ephesus does. Run as Ephesus is:
  `PYTHONPATH=<pillow for Blender> blender -b --python-use-system-env -P delphi.py -- out.png 2254 940 64 day` (96 samples by Night).
- The sky is left clear and set afterwards from a real photographed sky: `../forum/compose2.py` by Day (azimuth 60, field 64,
  pitch 7.9) and `../forum/compose3.py` by Night (azimuth 298.3, field 64, pitch 7.9, raised 21.8, `HAZEK=0.22 MOONDISK=54 MIRROR=1
  CLARITY=2.2 NEXP=0.5`), so that the photograph's moon stands above the temple, between the words and the compass.
- `card_vocatio.js`: lays a picture (or the module itself, with `MODCSS=r470.js`) on the real Vocatio head of a page, by Day or by
  Night, an invented person only, for the previews.
- `build_preview_vocatio.py`: the preview page (the head by Day and by Night, the compass in silver before and in gold now, and Delphi).
- `make_r470.py`: writes `source/build/modules/r470.js` from the two composed pictures (2254 by 940, WebP quality 80): the picture
  behind Vocatio's head, the words in the darkest ink with a full white halo by Day and in a light ink with a dark halo by Night, no
  veil and no panel, and the compass set a little further right on a wide window so the temple stands clear.

The compass itself is gilt in `source/build/modules/r290.js` (its polished parts reflect the room in gold, warm by Day and deeper by
Night; the dial's pearl warmer by Day; its rims, walls and medallion sides in gold; the violet enamel kept).

The buildings and their places are drawn from general descriptions of the sanctuary: their sizes and positions are approximate, and
the hillside is simplified. The skies (kloofendal_48d_partly_cloudy_puresky by Day, solitude_night by Night), the rock (rock_face_03,
aerial_rocks_02, dry_ground_rocks) and the trees are from Poly Haven (CC0).
