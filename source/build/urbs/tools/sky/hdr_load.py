"""Read a Radiance .hdr sky (equirectangular) through Blender and keep its upper half as float32, row 0 at the zenith.

bpyenv/bin/python -I hdr_load.py IN.hdr OUT.npy
"""
import sys
import numpy as np
import bpy

src, out = sys.argv[1], sys.argv[2]
im = bpy.data.images.load(src)
w, h = im.size
px = np.empty(w * h * 4, dtype=np.float32)
im.pixels.foreach_get(px)
px = px.reshape(h, w, 4)[:, :, :3]          # Blender: row 0 at the bottom
up = px[h // 2:][::-1]                       # the upper half, row 0 at the zenith, the last row at the horizon
np.save(out, up.astype(np.float32))
print('read %dx%d; kept %s; max %.1f; mean %s' % (w, h, up.shape, float(up.max()), np.round(up.reshape(-1, 3).mean(axis=0), 4)))
