"""despeckle.py PICTURE.png RENDER.png OUT.png : a night sky's stray specks taken out (Ingenium 9.16, 1 January 2027).

A long exposure of a moonlit sky keeps a few cloud edges burnt to pure white beside the moon; darkened to a true night they stand as small
white flecks. Each small, isolated bright blob in the sky (where the render is transparent), away from the moon's disk, takes the colour
of the clouds round it (their median); the moon, its aureole and everything on the land are left as they are."""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

src, rend, out = sys.argv[1:4]
im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32) / 255.0
alpha = np.asarray(Image.open(rend).convert("RGBA"))[..., 3].astype(np.float32) / 255.0
sky = alpha < 0.02
lum = im.mean(2)
med = np.asarray(Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(15))).astype(np.float32) / 255.0
lmed = med.mean(2)
# the moon: the largest bright blob in the sky; its disk and a margin round it are kept
bright = sky & (lum > 0.82)
lab, n = ndi.label(bright)
keep = np.zeros_like(sky)
if n:
    sizes = ndi.sum(bright, lab, range(1, n + 1)); big = int(np.argmax(sizes)) + 1
    cy, cx = ndi.center_of_mass(bright, lab, big); r = np.sqrt(sizes[big - 1] / np.pi)
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    keep = (yy - cy) ** 2 + (xx - cx) ** 2 < (r * 2.2 + 6) ** 2
    print("despeckle.py: the moon at %.0f, %.0f, radius %.0f px" % (cx, cy, r))
speck = sky & ~keep & (lum > lmed + 0.16)
lab2, n2 = ndi.label(ndi.binary_dilation(speck, iterations=2))
sizes2 = ndi.sum(speck, lab2, range(1, n2 + 1)) if n2 else []
small = np.isin(lab2, [i + 1 for i, s in enumerate(sizes2) if s <= 260]) & sky & ~keep
soft = ndi.gaussian_filter(small.astype(np.float32), 1.2)[..., None].clip(0, 1)
res = im * (1 - soft) + med * soft
Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8)).save(out)
print("despeckle.py: %d specks taken out of the sky" % sum(1 for s in sizes2 if s <= 260))
