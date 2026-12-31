"""vesta_sky.py: the Night sky Vesta's head is lit and seen under (31 December 2026).

Poly Haven's Solitude Night (CC0, solitude_night.jpg, turned round as the other heads turn it: solitude_night_mirror.jpg) is a long exposure
taken on a hill, so its palace, trees and lamps stand above its horizon. The other heads read the photograph a few degrees higher than the
camera looks (../forum/compose3.py, DE); Vesta's lake mirrors its sky, so the photograph itself is read higher here, once: each elevation e
above the horizon shows the photograph at DE + e (90 - DE) / 90 (DE 21.8 degrees, as the other heads), so only its sky stands above the
horizon; below it, the horizon's own colour, darkened (the land and the lake cover it).
    python3 vesta_sky.py /home/user/tools/assets/skies/solitude_night_mirror.jpg /home/user/tools/assets/skies/solitude_night_sky.jpg"""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, out_path = sys.argv[1:3]
DE = 21.8
im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
H, W = im.shape[:2]
e = (0.5 - (np.arange(H) + 0.5) / H) * 180.0
e2 = np.where(e >= 0, DE + e * (90.0 - DE) / 90.0, DE + e * 0.15)
out = im[np.clip(((0.5 - e2 / 180.0) * H - 0.5).round().astype(int), 0, H - 1)]
out[H // 2:] = out[H // 2 - 2].mean(0) * 0.6
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(out_path, quality=92)
print("vesta_sky.py:", out_path)
