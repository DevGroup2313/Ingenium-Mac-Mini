"""Views of a keyed sky through a camera, to judge the cut and the drift as the eye will see them.

python3 -I look.py KEYDIR UP.npy OUT.png 'views json'
views: [{"yaw": deg (picture azimuth), "pitch": deg, "fov": deg (vertical), "mode": "photo"|"key"|"over"|"cover",
          "shift": [east, north] metres at the cloud base, "base": metres, "ex": exposure}]
photo: the photograph itself; key: clouds over the clear sky (shifted); over: clouds over flat grey; cover: the cover in grey.
"""
import json, math, sys
import numpy as np
from PIL import Image

kd, up, outp, views = sys.argv[1], sys.argv[2], sys.argv[3], json.loads(sys.argv[4])
P = np.load(up, mmap_mode='r')
A = np.load(kd + '/a.npy', mmap_mode='r')
C = np.load(kd + '/C.npy', mmap_mode='r')
import os
S = np.load(kd + '/Sq.npy') if os.path.exists(kd + '/Sq.npy') else np.load(kd + '/S.npy')
H, W = A.shape
h, w = S.shape[:2]
VW, VH = 640, 360


def sample(img, el, az, nearest=False):
    """bilinear lookup in an upper-half equirectangular array by height and azimuth (degrees)"""
    hh, ww = img.shape[:2]
    y = (1 - el / 90.0) * hh - 0.5
    x = (az / 360.0) * ww - 0.5
    y = np.clip(y, 0, hh - 1.001)
    y0 = np.floor(y).astype(int); ty = (y - y0)[..., None]
    x0 = np.floor(x).astype(int); tx = (x - x0)[..., None]
    x0 %= ww; x1 = (x0 + 1) % ww; y1 = np.minimum(y0 + 1, hh - 1)
    im = img if img.ndim == 3 else img[..., None]
    v = (np.asarray(im[y0, x0], np.float32) * (1 - tx) + np.asarray(im[y0, x1], np.float32) * tx) * (1 - ty) + \
        (np.asarray(im[y1, x0], np.float32) * (1 - tx) + np.asarray(im[y1, x1], np.float32) * tx) * ty
    return v if img.ndim == 3 else v[..., 0]


def tone(x, ex):
    x = x * ex
    a, b, c, d, e = 2.51, 0.03, 2.43, 0.59, 0.14                      # the usual ACES fit, only to see
    y = np.clip((x * (a * x + b)) / (x * (c * x + d) + e), 0, 1)
    return np.where(y <= 0.0031308, 12.92 * y, 1.055 * np.power(y, 1 / 2.4) - 0.055)


tiles = []
for v in views:
    yaw, pit, fov = math.radians(v['yaw']), math.radians(v['pitch']), math.radians(v.get('fov', 60))
    t = math.tan(fov / 2)
    xs = (np.arange(VW) + 0.5) / VW * 2 - 1
    ys = 1 - (np.arange(VH) + 0.5) / VH * 2
    X, Yv = np.meshgrid(xs * t * VW / VH, ys * t)
    d = np.stack([X, Yv, -np.ones_like(X)], -1)
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    cp, sp = math.cos(pit), math.sin(pit)
    # pitch about x (up is positive), then yaw about up so that straight ahead is azimuth yaw (x = sin az east, z = -cos az)
    dy = d[..., 1] * cp - d[..., 2] * sp
    dz1 = d[..., 1] * sp + d[..., 2] * cp
    dx1 = d[..., 0]
    cy, sy = math.cos(yaw), math.sin(yaw)
    wx = dx1 * cy - dz1 * sy
    wz = dx1 * sy + dz1 * cy
    D = np.stack([wx, dy, wz], -1)
    el = np.degrees(np.arcsin(np.clip(D[..., 1], -1, 1)))
    az = np.degrees(np.arctan2(D[..., 0], -D[..., 2])) % 360
    mode, ex = v.get('mode', 'key'), v.get('ex', 1.0)
    sky = el > 0.05
    if mode == 'photo':
        col = sample(P, np.maximum(el, 0.05), az)
    else:
        sh = v.get('shift', [0, 0]); base = v.get('base', 2000.0)
        e2, a2 = el, az
        if sh[0] or sh[1]:
            yy = np.maximum(D[..., 1], 0.003)
            px = D[..., 0] / yy * base - sh[0]
            pz = D[..., 2] / yy * base + sh[1]
            n = np.sqrt(px * px + base * base + pz * pz)
            e2 = np.degrees(np.arcsin(base / n))
            a2 = np.degrees(np.arctan2(px / n, -pz / n)) % 360
        e2 = np.maximum(e2, 0.05)
        al = sample(A, e2, a2)
        cc = sample(C, e2, a2)
        if mode == 'cover':
            col = np.repeat(al[..., None], 3, -1) / max(ex, 1e-6)
        else:
            bg = sample(S, np.maximum(el, 0.05), az) if mode == 'key' else np.full(el.shape + (3,), 0.12, np.float32)
            col = bg * (1 - al[..., None]) + cc
            if mode == 'key' and os.path.exists(kd + '/glare.npy'):
                info = json.load(open(kd + '/sun.json'))
                se, sa = math.radians(info['sun_el']), math.radians(info['sun_az_picture'])
                sv = np.array([math.cos(se) * math.sin(sa), math.sin(se), -math.cos(se) * math.cos(sa)])
                g = np.degrees(np.arccos(np.clip(D @ sv, -1, 1)))
                gl = np.load(kd + '/glare.npy')
                gi = np.clip((g / 0.1).astype(int), 0, len(gl) - 1)
                col = col + al[..., None] * gl[gi] * (g < 12)[..., None]
    col = np.where(sky[..., None], col, np.array([0.05, 0.045, 0.04], np.float32))
    img = (tone(col, ex) * 255 + 0.5).astype(np.uint8)
    tiles.append(Image.fromarray(img))
cols = 2
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new('RGB', (cols * VW + (cols - 1) * 6, rows * VH + (rows - 1) * 6), (255, 255, 255))
for k, tl in enumerate(tiles):
    sheet.paste(tl, ((k % cols) * (VW + 6), (k // cols) * (VH + 6)))
sheet.save(outp)
print('saved', outp, sheet.size)
