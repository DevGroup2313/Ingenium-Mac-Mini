# Babylon about 575 BC: the stills of the visit (stage 1, sources)

These scripts build the scenes of the Babylon visit in Blender 4.5 (Cycles) and render them by Day and by Night. They are the sources
only: the pictures join the apps once they are approved.

## What each part does

- `scene/bridge_scene.py`: the whole scene and its views (`quay`, `bridge`, `river`, `river_ne`, `boat`, `street`, `tower`).
  Run: `blender --background --factory-startup --python scene/bridge_scene.py -- OUT.png WIDTH HEIGHT SAMPLES day|night VIEW`.
- `scene/water.py`: the river's surface, a mesh laid round the camera with wind waves, slicks, the piers' wakes and foam.
- `scene/surfaces.py`: photographed surfaces (brick, plaster, earth, paving) with weathering.
- `scene/city.py`: the river walls with their gates, the houses of the west bank on their grid, the precinct's gateways.
- `palm/palmlib.py`, `palm/frondgeo.py`: date palms with modelled fronds and leaflets.
- `people/mpfbkit.py`, `people/boatmen.py`, `people/townsfolk.py`: the people, on MPFB 2 bodies, dressed and posed.

## Sources

- K: Robert Koldewey, The Excavations at Babylon, tr. Agnes S. Johns (London: Macmillan, 1914).
- H: Herodotus, Histories, tr. A. D. Godley (Loeb, 1920), book 1.

What follows K or H says so in the code; what is a reconstruction says so too. Among the reconstructions: the river walls' height,
towers, battlements and arches; the houses' plans and plaster; the tower's stages and its shrine's form (K doubts the measures of
seven stages); the colours of the woollen tunics, the cut of the mantle, the women's and the workers' dress; the lamps by the doors.

## Assets (not in this repository)

- Poly Haven (CC0): brown_brick_02 and brown_mud_dry (Rob Tuytel); clay_block_wall, clay_plaster and damaged_plaster (Amal Kumar);
  clay_floor_001 (Dimitrios Savva, photography; Rico Cilliers, processing); the sky "Kloofendal 48d Partly Cloudy" (Greg Zaal,
  Jarod Guest).
- "Donkey in Profile" by iRahulRajput, CC BY 4.0: https://sketchfab.com/3d-models/donkey-in-profile-258569ef657b48e597ca0a167642b512
- "Seagull" by Dayvable, CC BY 4.0: https://sketchfab.com/3d-models/seagull-dc42ffc81c86480e9e7f7752fa134174
- MPFB 2 and the MakeHuman system assets (CC0): bodies, skins, hair, eyebrows, eyelashes and eyes.
