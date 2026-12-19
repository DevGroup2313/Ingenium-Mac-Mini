"""The weathered lime wash and the paving for the web (Poly Haven, CC0).
- lime.jpg, lime_n.jpg: cracked_concrete_wall (Dimitrios Savva, 1 m): an old whitewash, cracked and stained, flaked where the coat
  under it shows. Laid on the pale houses in place of an even white.
- pave.jpg, pave_n.jpg: red_sandstone_pavement (Amal Kumar, 2.15 m), in place of floor_tiles_04.
A normal map keeps its x and y in red and green and the photograph's ambient occlusion in blue.
usage: python3 -I prep_walls.py <dl_walls dir> <dl_pave2 dir> <out dir>"""
import os, sys
import numpy as np
from PIL import Image
WALLS, PAVE, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)


def load(p, size):
    im = Image.open(p).convert('RGB')
    return im if im.size[0] == size else im.resize((size, size), Image.LANCZOS)


def save(im, name, q):
    im.save(os.path.join(OUT, name), quality=q, optimize=True, progressive=True, subsampling=0)
    print(name, os.path.getsize(os.path.join(OUT, name)) // 1024, 'KB')


def pack_n(nor, ao, size):
    n = np.asarray(load(nor, size)).copy()
    n[:, :, 2] = np.asarray(load(ao, size).convert('L'))
    return Image.fromarray(n, 'RGB')


c = os.path.join(WALLS, 'cracked_concrete_wall', 'cracked_concrete_wall_%s_2k.jpg')
save(load(c % 'diff', 1024), 'lime.jpg', 86)
save(pack_n(c % 'nor_gl', c % 'ao', 1024), 'lime_n.jpg', 88)
p = os.path.join(PAVE, 'red_sandstone_pavement_%s_2k.jpg')
save(load(p % 'diff', 1024), 'pave.jpg', 86)
save(pack_n(p % 'nor_gl', p % 'ao', 1024), 'pave_n.jpg', 90)
