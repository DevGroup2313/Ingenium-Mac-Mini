"""Quick looks at an upper-half sky array: the sun's place, and a tone-mapped picture.

python3 -I peek.py UP.npy OUT.png [EXPOSURE]
"""
import sys, math
import numpy as np
from PIL import Image

a = np.load(sys.argv[1]).astype(np.float32)
ex = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
H, W, _ = a.shape
L = a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
j, i = np.unravel_index(np.argmax(L), L.shape)
el = 90.0 * (1 - (j + 0.5) / H)
az = 360.0 * (i + 0.5) / W
print('sun at column %d row %d: azimuth %.2f (of the picture), elevation %.2f; peak %.0f' % (i, j, az, el, L[j, i]))
v = a * ex
v = v / (1 + v)                                            # a plain Reinhard look, only to see
v = np.clip(v, 0, 1) ** (1 / 2.2)
im = Image.fromarray((v * 255 + 0.5).astype(np.uint8))
im = im.resize((W // 4, H // 4), Image.LANCZOS)
im.save(sys.argv[2])
