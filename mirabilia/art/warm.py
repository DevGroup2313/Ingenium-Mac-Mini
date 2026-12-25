"""Compile the numba parts on their own, before Blender's module is loaded beside them."""
import numpy as np, noise as nz, paint, cloud
a = np.random.rand(20, 20); nz.fbm(a, a, a); nz.ridge(a, a, a); nz.billow(a, a, a); nz.cells(a, a, a); paint.strokes(np.random.rand(40, 40, 4).astype(np.float32), 2.5, 8, 14, smooth=1.4); print('warm')
