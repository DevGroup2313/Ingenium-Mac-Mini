"""vesta_photo_compose.py OUT_BASE LOOK : Vesta's picture from a photographed lake, the temple laid on it (Ingenium 9.15, 31 December 2026).

Her words (31 December 2026), of the scene round the temple: "The landscape looks crappy!", after "more texture, more definition and depth,
it needs to look polished, refined, sharpened and crisp ... more realistic and lifelike". vesta.py, with PHOTO set, draws the temple on its
round island of stone lit by a photographed lake's own light (<base>.png, on a clear ground), the photograph itself in the pool's frame
(<base>_photo.png) and the water's outline (<base>_lake.png). Here the temple is laid on the photograph (<base>c.png, the picture), and
the land's outline is written beside it (<base>c_land.png: white where the picture is drawn as it is, the sky, the far shore, the temple
and its island; black where the card's own water is drawn, reflecting the picture). Then make_r471.py."""
import sys
import numpy as np
from PIL import Image, ImageFilter

base, look = sys.argv[1:3]
tm = Image.open(base + ".png").convert("RGBA")
ph = Image.open(base + "_photo.png").convert("RGBA")
pic = ph.copy(); pic.alpha_composite(tm)
lk = np.asarray(Image.open(base + "_lake.png").convert("RGB")).astype(np.float32) / 255.0
lake = (lk[..., 1] > 0.25) & (lk[..., 1] > lk[..., 0] * 2.0)
a = np.asarray(tm)[..., 3].astype(np.float32) / 255.0
land = np.clip((~lake).astype(np.float32) + a, 0.0, 1.0)
land_im = Image.fromarray((land * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
pic.convert("RGB").save(base + "c.png"); land_im.save(base + "c_land.png")
print("vesta_photo_compose.py: %sc.png (%dx%d), the water %.1f%% of the frame" % (base, pic.size[0], pic.size[1], 100.0 * lake.mean()))
