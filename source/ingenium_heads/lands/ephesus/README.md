# Ephesus, the head of Lector (in the app from Ingenium 9.11)

The Library of Celsus at the foot of Curetes Street, made in Blender (Cycles) for Lector's head, by Day and by Night.

- `ephesus.py`: the first making (30 December 2026), the classic long view down the street.
- `ephesus2.py`: the second making, after her words of the first: "Also the city landscape looks bad and not up to standards at all."
  The Library nearer and the picture's subject; every statue a scanned marble statue; people only far off; the Temple of Hadrian and
  the Octagon added; pines and cypresses; real scanned marble slabs on the street; the near left opened so the words read by Day;
  by Night the Library lit from below, its doors closed, its windows faintly lit.
- `build_preview_lector4.py`: the preview page (Ephesus and the seven designs for Lector's instrument, gold with silver beside).
- `card_batch_lector.js`: lays each design on the real Lector head of the page, by Day or by Night, for the preview.

Both scenes read the Forum's kit (the photographed stone, mouldings, columns and capitals of the Forum's second making). The sky is
left clear and set afterwards from a real photographed sky (`../forum/compose2.py` by Day, `../forum/compose3.py` by Night).
The Library as reconstructed after V. M. Strocka and the Kunsthistorisches Museum, Vienna; sizes approximate, the street drawn
straight and shorter than it runs.

## In the app (Ingenium 9.11, 30 December 2026)

Her words of the seven designs in the fuller gold: "The gold however, looks much improved and I approve of them, please build
them into the app"; and of the card: "The text is ineligible on the Lector page, especially on Day mode, please fix it".
`ephesus2.py` now keeps the hillside behind the words free of near trees (`behind_words`), so they stand on the sky and the far
hill. `make_r468.py` writes `source/build/modules/r468.js` from the two composed pictures (2254 by 940, WebP quality 80): the
picture behind Lector's head once its instrument stands in it, and the words in the darkest ink with a full white halo by Day, a
light ink with a dark halo by Night, the lede and the four steps a little bolder; no veil and no panel. The seven designs (the
reading glass first) are rendered in layers by `../../previews/ing_layers.py` (`ING_METAL=gold`, the fuller gold of
`ing_common.py`) and stand on the head's chooser (`../../instruments/port_inst_img.py`). The credits are number 27 of
THIRD_PARTY_NOTICES.txt.
