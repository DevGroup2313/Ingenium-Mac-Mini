"""A date palm's trunk for the web, made here (no photograph of one is free to use), and the doors' old planks.
- trunk.jpg, trunk_n.jpg: one turn round the trunk (2.9 m at the foot of babylon7's palm) by 2.9 m up. The cut bases of old fronds
  ("boots") stand in rows that cross in two spirals, twelve round the trunk; each narrows downward into the trunk and stands out most
  at its upper end, where it was cut, a paler face sloping up and out. Between them the brown fibre of the old leaf sheaths. No two
  bases alike in size, tilt or tone; a few have fallen away. Heights in metres, so the relief, the normal map and the ambient
  occlusion agree. The fine grain of the wood is Poly Haven's palm_bark (Charlotte Baglioni, CC0), turned to run along each base.
- wood.jpg, wood_n.jpg: Poly Haven's brown_planks_03 (Rob Tuytel, CC0, 1 m): old, dry, untreated planks for the doors.
A normal map keeps its x and y in red and green and the ambient occlusion in blue; x runs round the trunk, y up it.
usage: python3 -I prep_trunk.py <palm_bark dir> <brown_planks_03 dir> <out dir>"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
BARK, WOOD, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
N = 1024                 # pixels each way
C = 2.9                  # metres round (one turn) and metres up
PX = C / N
NB, R = 14, 30           # bases round the trunk, rows in one tile (even, so the rows' half-step offset tiles)
DX, DY = C / NB, C / R
rng = np.random.default_rng(20261219)


def save(a, name, q, sub=0):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB')
    im.save(os.path.join(OUT, name), quality=q, optimize=True, progressive=True, subsampling=sub)
    print(name, os.path.getsize(os.path.join(OUT, name)) // 1024, 'KB')


def tile_noise(n, cx, seed, cy=None):
    """smooth noise that tiles: random values on a cy x cx lattice (rows, columns), cubic-smoothed"""
    cy = cy or cx
    r = np.random.default_rng(seed).random((cy, cx))
    def axis(c):
        t = np.arange(n) * c / n
        i0 = np.floor(t).astype(int); f = t - i0
        return i0, (i0 + 1) % c, f * f * (3 - 2 * f)
    x0, x1, fx = axis(cx); y0, y1, fy = axis(cy)
    a = r[y0][:, x0] * (1 - fx)[None, :] + r[y0][:, x1] * fx[None, :]
    b = r[y1][:, x0] * (1 - fx)[None, :] + r[y1][:, x1] * fx[None, :]
    return a * (1 - fy)[:, None] + b * fy[:, None]


# arrays are y-up: row 0 is the lowest; flipped when saved (three lays an image's top row at v = 1)
yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) * PX
H = np.zeros((N, N), np.float32)          # height above the fibre, metres
S = np.full((N, N), -1.0, np.float32)     # where on its base a pixel lies: 0 at the lower tip, 1 at the cut
ID = np.full((N, N), -1, np.int32)
boots = []
for j in range(R):
    for i in range(NB):
        k = len(boots)
        cx = (i + 0.5 + 0.5 * (j % 2)) * DX + rng.normal(0, 0.07) * DX
        cy = (j + 0.5) * DY + rng.normal(0, 0.10) * DY
        b = dict(cx=cx, cy=cy, w=DX * rng.uniform(0.70, 0.88), h=2 * DY * rng.uniform(0.84, 1.0),
                 p=rng.uniform(0.030, 0.055), tilt=rng.normal(0, 0.06), gone=rng.random() < 0.04,
                 tone=rng.random(), grey=rng.random(), rag=rng.random() * 100, slant=rng.normal(0, 0.07))
        boots.append(b)
        if b['gone']:
            continue
        hb, ht = 0.60 * b['h'], 0.40 * b['h']
        x0, x1 = int((cx - b['w']) / PX), int((cx + b['w']) / PX) + 1
        y0, y1 = int((cy - hb * 1.1) / PX), int((cy + ht * 1.3) / PX) + 1
        ix = np.arange(x0, x1) % N; iy = np.arange(y0, y1) % N
        gx = (np.arange(x0, x1) * PX - cx)[None, :]; gy = (np.arange(y0, y1) * PX - cy)[:, None]
        ct, st = np.cos(b['tilt']), np.sin(b['tilt'])
        lx = gx * ct + gy * st; ly = -gx * st + gy * ct
        s = (ly + hb) / (hb + ht)
        # the cut: a little slanted, its edge rough but not toothed
        q = lx / b['w']
        top = 1.0 + b['slant'] * q * 2 + 0.018 * np.sin(q * 11 + b['rag']) + 0.010 * np.sin(q * 29 + b['rag'] * 1.7)
        # a trapezoid that narrows downward into the trunk (not to a point), with rounded shoulders under the cut
        sm = np.clip(s / 0.7, 0, 1); sm = sm * sm * (3 - 2 * sm)
        f = (0.45 + 0.55 * sm) * np.where(s > 0.86, 1 - 0.32 * np.clip((s - 0.86) / 0.14, 0, 1) ** 2, 1.0)
        # the sides frayed a little, as old wood splits along its fibres
        fray = 1 + 0.07 * np.sin(s * 23 + b['rag'] * 0.3 + np.sign(lx) * 1.3) + 0.04 * np.sin(s * 61 + b['rag'])
        hw = 0.5 * b['w'] * np.maximum(f, 1e-4) * fray
        inside = (np.abs(lx) <= hw) & (s >= 0) & (s <= top)
        u = np.clip(lx / hw, -1, 1)
        lo = np.clip(s / 0.35, 0, 1); lo = lo * lo * (3 - 2 * lo)
        rise = lo * (0.25 + 0.75 * np.clip(s / 0.86, 0, 1) ** 1.2)
        cut = np.clip((s - 0.86) / np.maximum(top - 0.86, 1e-3), 0, 1)
        prof = np.where(s < 0.86, rise, 1.0 - 0.5 * cut)
        h = b['p'] * prof * (1 - 0.45 * u * u)
        sub_h = H[np.ix_(iy, ix)]
        win = inside & (h > sub_h)
        sub_h[win] = h[win]; H[np.ix_(iy, ix)] = sub_h
        sub_s = S[np.ix_(iy, ix)]; sub_s[win] = np.minimum(s[win] / np.maximum(top[win], 1e-3), 1.0); S[np.ix_(iy, ix)] = sub_s
        sub_i = ID[np.ix_(iy, ix)]; sub_i[win] = k; ID[np.ix_(iy, ix)] = sub_i

# the fibre between the bases: strands crossing at about forty-five degrees, drawn on a layer that wraps
fib = Image.new('L', (N, N), 0)
dr = ImageDraw.Draw(fib)
for _ in range(9000):
    x, y = rng.random() * N, rng.random() * N
    a = np.radians(rng.choice([1, -1]) * rng.uniform(35, 62))
    ln = rng.uniform(0.03, 0.08) / PX
    v = int(rng.uniform(90, 255))
    w = 1 if rng.random() < 0.7 else 2
    for ox in (-N, 0, N):
        for oy in (-N, 0, N):
            dr.line([(x + ox, y + oy), (x + ox + np.cos(a) * ln, y + oy + np.sin(a) * ln)], fill=v, width=w)
fib = np.asarray(fib.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255.0
H += np.where(ID < 0, fib * 0.006, 0.0)

# the wood's grain, along each base: the photograph's fine relief turned a quarter, its mean taken away
bk = Image.open(os.path.join(BARK, 'palm_bark_diff_2k.jpg')).convert('L').resize((N, N), Image.LANCZOS).rotate(90)
bk = np.asarray(bk, np.float32) / 255.0
bk_lo = np.asarray(Image.fromarray((bk * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12)), np.float32) / 255.0
grain = np.clip((bk - bk_lo) * 3.4, -1, 1)
# splits in the old wood: a few dark cracks down from each cut, along the grain
crk = Image.new('L', (N, N), 0)
cd = ImageDraw.Draw(crk)
for b in boots:
    if b['gone']:
        continue
    for _ in range(rng.integers(0, 3)):
        x = (b['cx'] + rng.uniform(-0.3, 0.3) * b['w']) / PX
        y1 = (b['cy'] + 0.38 * b['h']) / PX
        y0 = y1 - rng.uniform(0.25, 0.65) * b['h'] / PX
        pts = [(x + rng.normal(0, 1.2) + ox, y + oy) for y in np.linspace(y1, y0, 6) for ox, oy in [(0, 0)]]
        for ox in (-N, 0, N):
            for oy in (-N, 0, N):
                cd.line([(px_ + ox, py_ + oy) for px_, py_ in pts], fill=255, width=1)
crack = np.asarray(crk.filter(ImageFilter.GaussianBlur(0.5)), np.float32) / 255.0
H += np.where(ID >= 0, grain * 0.0028 - crack * 0.004, 0.0)

# normals from the heights (the tile wraps both ways)
gx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) / (2 * PX)
gy = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) / (2 * PX)
nz = 1.0 / np.sqrt(1 + gx * gx + gy * gy)
nx, ny = -gx * nz, -gy * nz

# ambient occlusion: how much of the sky each point sees past the bases round it, the light from above weighted most
steps = [1, 2, 3, 5, 7, 10, 14, 19, 25]
ao = np.zeros((N, N), np.float32); wsum = 0.0
for d in range(16):
    a = 2 * np.pi * d / 16
    ddx, ddy = np.cos(a), np.sin(a)
    w = 1.0 + 0.9 * ddy
    best = np.zeros((N, N), np.float32)
    for st in steps:
        sx, sy = int(round(ddx * st)), int(round(ddy * st))
        if sx == 0 and sy == 0:
            continue
        dist = np.hypot(sx, sy) * PX
        best = np.maximum(best, (np.roll(np.roll(H, -sy, 0), -sx, 1) - H) / dist)
    ao += w * (1 - best / np.sqrt(1 + best * best)); wsum += w
ao = np.clip(ao / wsum, 0, 1) ** 1.6

# colour (sRGB): grey-brown weathered wood on the bases, paler on the cut faces, dark fibre between
lo1 = tile_noise(N, 6, 3); lo2 = tile_noise(N, 23, 5)
streak = tile_noise(N, 40, 11, cy=4)           # rain stains running down the trunk: fine across, long up
tone = np.array([b['tone'] for b in boots] + [0.5], np.float32)[ID]
grey = np.array([b['grey'] for b in boots] + [0.5], np.float32)[ID]
wood_a = np.array([118, 104, 88], np.float32); wood_g = np.array([126, 121, 112], np.float32); wood_b = np.array([110, 90, 70], np.float32)
wc = np.where((grey > 0.55)[..., None], wood_a * 0.5 + wood_g * 0.5, wood_a * 0.55 + wood_b * 0.45)
wc = wc * (0.86 + 0.26 * tone)[..., None]
cutc = np.array([150, 133, 108], np.float32)
cutw = np.clip((S - 0.87) / 0.05, 0, 1)
# the cut face: the ends of the wood's fibres, dark specks in the pale
speck = np.asarray(Image.fromarray(((rng.random((N, N)) < 0.07) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255.0
cutc = cutc[None, None] * (1 - 0.35 * speck)[..., None]
sm2 = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
bootc = wc * (0.80 + 0.20 * sm2(0.2, 0.8, S))[..., None]
bootc = bootc * (1 - cutw[..., None]) + cutc * cutw[..., None]
bootc *= (1 + 0.42 * grain - 0.45 * crack)[..., None]
fibc = np.array([66, 52, 38], np.float32)[None, None] * (0.75 + 0.6 * fib)[..., None]
# the old sheath's fibres still wrap the foot of each base
low = (1 - sm2(0.04, 0.42, S)) * 0.8
bootc = bootc * (1 - low[..., None]) + fibc * low[..., None]
col = np.where((ID >= 0)[..., None], bootc, fibc)
col *= (0.88 + 0.22 * lo1 + 0.08 * lo2)[..., None]
col *= (0.93 + 0.07 * streak)[..., None]
col *= (0.55 + 0.45 * ao)[..., None]

flip = lambda a: a[::-1]
save(flip(col), 'trunk.jpg', 86, sub=2)
nrm = np.stack([(nx * 0.5 + 0.5) * 255, (ny * 0.5 + 0.5) * 255, ao * 255], -1)
save(flip(nrm), 'trunk_n.jpg', 90)

# the doors' planks, at 512 (a door is small): colour, and the normal with the ambient occlusion in blue
w = os.path.join(WOOD, 'brown_planks_03_%s_2k.jpg')
save(np.asarray(Image.open(w % 'diff').convert('RGB').resize((512, 512), Image.LANCZOS), np.float32), 'wood.jpg', 86)
wn = np.asarray(Image.open(w % 'nor_gl').convert('RGB').resize((512, 512), Image.LANCZOS)).copy()
wn[:, :, 2] = np.asarray(Image.open(w % 'ao').convert('L').resize((512, 512), Image.LANCZOS))
save(wn.astype(np.float32), 'wood_n.jpg', 88)
