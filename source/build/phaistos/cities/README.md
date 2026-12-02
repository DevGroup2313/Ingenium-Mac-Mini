# The ancient cities for Phaistos's page headers (work in progress)

Each city is a real 3D model built by a script in Blender and rendered with Cycles, a renderer that traces light physically. The page
shows the finished still picture, so the detail costs the devices nothing.

- `tex_gen.py`: the textures no library has (the Ishtar Gate's glazed brick with its bulls, dragons and rosettes; a date palm's frond and bark).
  `python3 tex_gen.py tex`
- `babylon.py`: Babylon for the Mentes header (the Ishtar Gate, the walls and moat, the Processional Way, courtyard houses, palms, the
  terraced gardens, Etemenanki, the Euphrates). `blender -b -P babylon.py -- out.png 2560 692 160 day`
- `make_preview.py`: a one-file preview page of a render. `python3 make_preview.py out.png preview.html`

Needs Blender 4.5 LTS (download.blender.org, blender-4.5.17-linux-x64) and these Poly Haven assets (public domain, CC0) in
`/home/user/tools/assets`: textures clay_block_wall, clay_plaster, brown_mud_dry, coast_sand_01 (1k JPG: diff, nor_gl, rough, saved as
`<name>_diff.jpg`, `<name>_nor.jpg`, `<name>_rough.jpg` under `tex/`), and the sky kloofendal_48d_partly_cloudy_puresky (2k HDR).
These are reconstructions: where no source records a detail, they follow common reconstructions.
