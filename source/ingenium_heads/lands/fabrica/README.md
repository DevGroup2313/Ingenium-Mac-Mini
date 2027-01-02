# Fabrica's instruments (Ingenium 9.18)

The owner's words (1 January 2027): "I approve of all the previews for Fabrica's 3D instruments, I want you to build the loom, the hand
press, and the tower of floors into the app in addition to the Fabrica tree. Please build them into the app and commit and push them
everywhere and continue working on my list of requests." And the same day: "I want all of the 3D instruments to be interactive and
clickable everywhere and animated and responsive to clicks and hovers"; and "All of the instruments need to match and have the same gold
colour and be changeable from gold to silver on the 3D header card."

Fabrica's head card holds one of four instruments, chosen in the head's customising panel: the tree of your versions (modules/r294.js, as
before, and still the first choice), the loom, the hand press and the tower of floors (modules/r473.js). The choice is kept with the
app's choices (`state.fabricaInst`) and on the device (`localStorage` "ing-fabrica-inst"). While the loom, the press or the tower is
chosen, the tree is hidden and draws nothing; chosen again, it is woken and turns as before.

## How the three behave

- Pressed (a click, a tap, Enter or Space), each plays once with the keys' sound: the loom's shuttle runs across the warp and back and
  its newest row lights; the press's bar is pulled, the platen comes down over a sheet printed with Ingenium's star and rises again,
  the star lit as it meets the paper; the tower's crane lets its newest floor down and draws it up again, the floors' lamps lit in turn.
- Under the pointer each lifts a little and leans toward it, and its lights (the row, the star, the lamps) brighten; when the pointer
  leaves, it returns exactly to its resting picture.
- Each sways very slowly, and not at all when motion is set to minimal or the device asks for less motion, while the app is at rest, or
  while the head is scrolled away.
- Each is drawn only when something changes, and on the densest screens at no more than two device pixels to a point.
- Each comes in the one gold and in silver, following the app's Gold and Silver choice (`window.IngMetal`), and has its own pictures by
  Day and by Night, rendered for each look.
- The silver is polished and deeper, at her word of the silver previews (1 January 2027): "I approve the gold previews of the Fabrica
  page's 3D instruments but the silver ones look too pale and faded, please fix that". It is the recipe she approved for Vesta's
  hourglass for the same words (`../vesta/hourglass_real.py`, HGSILVER=rich): every silver a shade deeper and sharper, and dark cards
  round the instrument, seen in the metal and never by the camera, so that every part shows a dark band beside its bright edge. The
  tree, drawn live, takes the same deeper silver (`patch_r294_rich.py`); the gold of all four is as she approved it.
- The card's hint line speaks of the instrument chosen (the tree keeps its own line).

## Files

- `../../previews/fabrica_layers.py`: each instrument rendered in Blender in layers, exactly as in the previews she approved
  (`previews/ing_fabrica.py`), by Day and by Night:
  `ING_METAL=gold ING_THREADS=3 blender -b -P fabrica_layers.py -- OUT_DIR [1600]`, then again without `ING_METAL` for silver
  (the deeper silver by default; `FAB_SILVER=plain` gives the silver of the first previews).
- `make_r473.py GOLD_DIR SILVER_DIR OUT.js`: packs the layers into `modules/r473.js` from `r473_template.html` (each picture cut to
  what it holds, as WebP), with its words in the eight languages.
- `patch_r294_choice.py [r294.js]`: the tree rests while another instrument is chosen and wakes when it is chosen again.
- `patch_r294_rich.py [r294.js]`: the tree's silver polished and deeper, as the three instruments' (its gold, made from the silver by
  `IngMetal.goldOf`, is left as it was).
- `whatsnew_918_fabrica.py`: the line of What is new for 9.18, in the eight languages, shown only where Fabrica is.
- `../../../rig/t_918_fabrica.js URL OUT [master|full|gift|demo]`: the checks (the panel, the choice kept, the tree stilled, hover,
  press, Enter, the four looks, minimal motion, rest, languages, reload, the tree again; in Gift and Demo, that none of it is there).

## Editions

Fabrica is the master's and the Full edition's (`editions.has_fabrica`); `r473.js` is left out of the Gift and Demo editions
(`editions.py`), which have no Fabrica page. The tree's code (`r294.js`) stays in them unseen, as the rest of Fabrica's code does
(`editions.py`, its notes on the public editions).
