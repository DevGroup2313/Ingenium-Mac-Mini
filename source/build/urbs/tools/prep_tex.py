"""The city's textures for the web: the same Poly Haven plaster and brick (CC0) and the Ishtar Gate's tile (tex7.py) that babylon7.py
lays in Cycles, sized for a page, and a normal map for the gate made from its height map (the relief of its animals).
usage: python3 -I prep_tex.py <qs3 tex dir> <tex7 dir> <out dir>"""
import os, sys
import numpy as np
from PIL import Image
TEX, T7, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
def jpg(src, dst, size, q):
    im = Image.open(src).convert('RGB')
    if im.size[0] != size: im = im.resize((size, size), Image.LANCZOS)
    im.save(os.path.join(OUT, dst), quality=q, optimize=True, progressive=True)
jpg(f'{TEX}/clay_plaster/clay_plaster_diff_1k.jpg', 'plaster.jpg', 1024, 84)
jpg(f'{TEX}/clay_plaster/clay_plaster_nor_gl_1k.jpg', 'plaster_n.jpg', 512, 90)
jpg(f'{TEX}/clay_block_wall/clay_block_wall_diff_1k.jpg', 'brick.jpg', 1024, 82)
jpg(f'{TEX}/clay_block_wall/clay_block_wall_nor_gl_1k.jpg', 'brick_n.jpg', 512, 90)
Image.open(f'{T7}/ishtar_col.png').convert('RGB').save(os.path.join(OUT, 'ishtar.png'), optimize=True)
# the gate's relief: Cycles bumps it by 2 cm for the map's full range at strength 0.5 on a 12 m tile (mat_glaze)
h = np.asarray(Image.open(f'{T7}/ishtar_h.png').convert('L'), dtype=np.float32) / 255.0
px = 12.0 / h.shape[0]
k = 0.02 * 0.5 / px
dc = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 0.5      # along the columns: u
dr = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 0.5      # down the rows: v runs up, so its slope is minus this
nx, ny, nz = -k * dc, k * dr, np.ones_like(h)
l = np.sqrt(nx * nx + ny * ny + nz * nz)
n = np.stack([nx / l, ny / l, nz / l], -1)
im = Image.fromarray(np.clip((n * 0.5 + 0.5) * 255 + 0.5, 0, 255).astype(np.uint8), 'RGB').resize((1024, 1024), Image.LANCZOS)
im.save(os.path.join(OUT, 'ishtar_n.png'), optimize=True)
for f in sorted(os.listdir(OUT)):
    print('%-14s %7.0f KB' % (f, os.path.getsize(os.path.join(OUT, f)) / 1024))
