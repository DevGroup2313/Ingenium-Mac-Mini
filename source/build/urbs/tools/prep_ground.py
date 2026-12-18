"""The city's floors for the web, each from its own photograph (Poly Haven, CC0): the limestone paving of the walks and squares
(floor_tiles_04, 4 m), the packed earth of the streets and courts (dry_ground_rocks, 4 m), and the gardens' earth (forest_ground_06,
2.11 m) with its low green cover (leafy_grass, 2 m). A normal map keeps its x and y in red and green; the paving's blue holds its
ambient occlusion (the joints), the others' blue is left as it came.
usage: python3 -I prep_ground.py <dl_tex dir> <out dir>"""
import os, sys
import numpy as np
from PIL import Image
SRC, OUT = sys.argv[1:3]
os.makedirs(OUT, exist_ok=True)


def load(p, size):
    im = Image.open(p).convert('RGB')
    return im if im.size[0] == size else im.resize((size, size), Image.LANCZOS)


def save(im, name, q):
    im.save(os.path.join(OUT, name), quality=q, optimize=True, progressive=True, subsampling=0)


save(load(f'{SRC}/floor_tiles_04/floor_tiles_04_diff_2k.jpg', 1024), 'pave.jpg', 86)
n = np.asarray(load(f'{SRC}/floor_tiles_04/floor_tiles_04_nor_gl_2k.jpg', 1024)).copy()
ao = np.asarray(load(f'{SRC}/floor_tiles_04/floor_tiles_04_ao_2k.jpg', 1024).convert('L'))
n[:, :, 2] = ao
save(Image.fromarray(n, 'RGB'), 'pave_n.jpg', 90)
save(load(f'{SRC}/dry_ground_rocks/dry_ground_rocks_diff_1k.jpg', 1024), 'earth.jpg', 84)
save(load(f'{SRC}/dry_ground_rocks/dry_ground_rocks_nor_gl_1k.jpg', 512), 'earth_n.jpg', 90)
save(load(f'{SRC}/forest_ground_06/forest_ground_06_diff_1k.jpg', 1024), 'soil.jpg', 84)
save(load(f'{SRC}/forest_ground_06/forest_ground_06_nor_gl_1k.jpg', 512), 'soil_n.jpg', 90)
save(load(f'{SRC}/leafy_grass/leafy_grass_diff_1k.jpg', 512), 'grass.jpg', 84)
for f in ('pave.jpg', 'pave_n.jpg', 'earth.jpg', 'earth_n.jpg', 'soil.jpg', 'soil_n.jpg', 'grass.jpg'):
    print('%-12s %6.0f KB' % (f, os.path.getsize(os.path.join(OUT, f)) / 1024))
