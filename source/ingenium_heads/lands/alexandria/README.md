# Alexandria: the Library and its lighthouse, for the head of Mentes (a preview, not in the app)

Her choice (30 December 2026): "Mentes next", of the proposal: Mentes before the Library of Alexandria and its lighthouse.

- `alexandria.py`: the scene in Blender 4.5 (Cycles). It reads the Forum's kit (`../forum/forum2.py`, `../forum/forum2_rest.py`): the
  photographed stone laid in courses, the swept mouldings, the fluted columns and their capitals, the tiles, the figures. It adds the
  Pharos in its three stages on its walled court, the Museion's Ionic temple front between its stoas on a quay running out into the
  harbour, two red granite obelisks, statues, people, the harbour's water (mirroring the very photographed sky composed behind it), ships
  with shaped hulls, masts, yards, sails and stays, a galley with its oars, rowing boats, whitewashed houses, the Serapeum on its height,
  the island's shore of tumbled stone, date palms (the palm of `b7lib.py`) and cypresses.
  `blender -b -P alexandria.py -- out.png 2254 1048 64 day` (and `... 96 night`). The camera stands on the water at 7 m, looking north
  with a 6 degree tilt and a 54 degree field, so the Library and the Pharos stand in the open strip of the Mentes card between its words
  and its turret.
- The skies: by Day `../forum/compose2.py out.png out_mist0001.png <kloofendal_48d_partly_cloudy_puresky.jpg> day ing_day 150 54 6`;
  by Night `MOONR=150 MIRROR=1 CLARITY=2.2 NEXP=0.5 python3 ../forum/compose3.py out.png out_mist0001.png <solitude_night.jpg> night
  297.4 54 6 23.76` (Poly Haven, CC0). The scene's world is the same photograph turned the same way (by Night mirrored, read 23.76
  degrees higher, the moon kept bright), so the water mirrors the sky that stands behind it.
- `card_mock_mentes.js`: the picture on the real Mentes card by Day or by Night, with no veil (a halo round the letters only), the
  turret a little smaller and further right (80 px, 0.84), the small eyebrow darker by Day; given a pack of the turret's pictures, the
  turret in gold (`ING_METAL=gold ING_CRISP=120 ING_CRISP2=70 blender -b -P ../../previews/ing_layers.py -- turret <dir> both 1100`).
- `build_preview_mentes.py`: the preview page sent to her (under 1 MB, opening by Day).
A reconstruction: the places are drawn closer together than they stood; the shapes follow common reconstructions.
