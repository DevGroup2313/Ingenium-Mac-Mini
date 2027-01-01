"""exr2npy.py IN.exr OUT.npy : a linear OpenEXR read (by Blender's own image reader) into a float array, rows from the top"""
import sys
import numpy as np
import bpy
im = bpy.data.images.load(sys.argv[1])
w, h = im.size
a = np.empty(w * h * 4, np.float32)
im.pixels.foreach_get(a)
np.save(sys.argv[2], a.reshape(h, w, 4)[::-1, :, :3].copy())
