"""a check of the objects as the screen will lay them: the reflection, turned over, under the waterline (its anchor on the
sprite's), a little of it shown over flat water; the sprite over it; under the water (below the front waterline) hidden.
    python3 composite.py <dir> <out.png> lily,float,boat"""
import json, sys, math
import numpy as np
from PIL import Image
D, OUT, IDS = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
EL = math.radians(10)
tiles = []
for oid in IDS:
    m = json.load(open("%s/%s.json" % (D, oid)))
    row = []
    for look, water in (("day", (0.42, 0.55, 0.66)), ("night", (0.05, 0.06, 0.11))):
        S = m[look]; R = m[look + "_r"]
        sp = np.asarray(Image.open("%s/%s_%s.png" % (D, oid, look)).convert("RGBA")).astype(np.float32) / 255
        rf = np.asarray(Image.open("%s/%s_%s_r.png" % (D, oid, look)).convert("RGBA")).astype(np.float32) / 255
        rf = rf[::-1]                                                            # turned over
        H, W = sp.shape[:2]; scale = W / S["w"]                                  # pixels per metre
        # the canvas: the sprite's size, and below the anchor as much again
        ay_px = (1 - S["ay"]) * H; ax_px = S["ax"] * W
        CH = int(H + R["h"] * scale) + 10; CW = W
        cv = np.zeros((CH, CW, 3), np.float32) + np.array(water, np.float32)
        # the reflection, scaled to the same metres per pixel, its anchor on the sprite's
        rw, rh = int(round(R["w"] * scale)), int(round(R["h"] * scale))
        rfi = np.asarray(Image.fromarray((rf * 255).astype(np.uint8)).resize((rw, rh), Image.LANCZOS)).astype(np.float32) / 255
        ox = int(round(ax_px - R["ax"] * rw)); oy = int(round(ay_px - (1 - R["ay"]) * rh))
        # hide what is under the water in the reflection (above its front waterline, once turned over)
        wlr = np.array(R["wl"]); cols = np.clip((np.arange(rw) / rw * 64).astype(int), 0, 63)
        t_up = 1 - (np.arange(rh) + 0.5) / rh
        z0 = (wlr[cols][None, :] - t_up[:, None]) * R["h"] / math.cos(EL)
        keep = (z0 >= 0).astype(np.float32)
        a = rfi[..., 3] * keep * 0.55
        y0, y1 = max(0, oy), min(CH, oy + rh); x0, x1 = max(0, ox), min(CW, ox + rw)
        sub = cv[y0:y1, x0:x1]; aa = a[y0 - oy:y1 - oy, x0 - ox:x1 - ox, None]
        cv[y0:y1, x0:x1] = sub * (1 - aa) + rfi[y0 - oy:y1 - oy, x0 - ox:x1 - ox, :3] * aa
        # the sprite, under the water hidden (below its front waterline)
        wl = np.array(S["wl"]); cols = np.clip((np.arange(W) / W * 64).astype(int), 0, 63)
        t_up = 1 - (np.arange(H) + 0.5) / H
        z0 = (t_up[:, None] - wl[cols][None, :]) * S["h"] / math.cos(EL)
        keep = (z0 >= 0).astype(np.float32)
        a = (sp[..., 3] * keep)[..., None]
        cv[:H] = cv[:H] * (1 - a) + sp[..., :3] * a
        row.append(Image.fromarray((np.clip(cv, 0, 1) * 255).astype(np.uint8)))
    tiles.append(row)
TW = max(t.width for r in tiles for t in r); TH = [max(t.height for t in r) for r in tiles]
sheet = Image.new("RGB", (TW * 2 + 30, sum(TH) + 10 * (len(tiles) + 1)), (247, 244, 238))
y = 10
for r, h in zip(tiles, TH):
    for i, t in enumerate(r):
        sheet.paste(t, (10 + i * (TW + 10), y))
    y += h + 10
sheet.save(OUT); print(OUT, sheet.size)
