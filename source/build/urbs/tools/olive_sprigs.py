"""Olive sprigs for the live city's olives (Urbs).

The header's olive is Poly Haven's island_tree (CC0): a fine gnarled trunk, but broad leaves that, at the size the city plants it, are
about 20 cm long. A real olive (Olea europaea) has narrow, lance-shaped leaves of 4 to 8 cm, set in opposite pairs along thin twigs,
dark grey-green above and silvery below. So the crown is made of sprigs instead: each picture a short twig with its pairs of narrow
leaves, drawn here from the scan's own leaf photographs (each leaf narrowed to an olive leaf's proportions and given an olive's two
colours). Several sprigs share one sheet.

Writes, into TEX: olive_sprig.jpg (colour, the leaves' colour carried under the cut-away parts) and olive_sprig_a.png (the cut), and
prints each sprig's place on the sheet. Read as a library only: nothing in the downloaded files runs.
python -I olive_sprigs.py LEAF_DIFF LEAF_ALPHA TEX_DIR
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

DIFF, ALPHA, TEX = (sys.argv[1:4] + [None, None, None])[:3] if __name__ == '__main__' else (None, None, None)
if TEX:
    os.makedirs(TEX, exist_ok=True)
TW, TH = 256, 512            # one sprig: a twig about 32 cm long, its base at the bottom middle
COLS, ROWS = 4, 2             # eight sprigs on a sheet of 1024 x 1024
NARROW = 0.50                 # an olive leaf is five to seven times as long as it is wide; the scan's leaves about two and a half
UPPER = np.array([0.315, 0.355, 0.255])   # an olive leaf's upper side (linear-ish 0..1 of sRGB): dark grey-green
UNDER = np.array([0.505, 0.535, 0.465])   # its under side: silvery (in the shade of the crown most of it is)


def leaves():
    """the scan's leaves, each turned upright (stalk down) and cut out: a list of RGBA arrays"""
    rgb = np.asarray(Image.open(DIFF).convert('RGB')).astype(np.float64)
    a = np.asarray(Image.open(ALPHA).convert('L')).astype(np.float64)
    a[rgb.min(axis=2) > 200] = 0                               # the sheet's stray white marks
    lab, n = ndimage.label(a > 128)
    out = []
    for k in range(1, n + 1):
        ys, xs = np.nonzero(lab == k)
        if len(xs) < 3000:
            continue
        sat = (rgb[ys, xs].max(1) - rgb[ys, xs].min(1)).mean()
        if sat < 25:                                           # grey or white: not a leaf
            continue
        cx, cy = xs.mean(), ys.mean()
        cov = np.cov(np.c_[xs - cx, ys - cy].T)
        w, v = np.linalg.eigh(cov)
        ax = v[:, 1]                                           # the long axis
        ang = math.degrees(math.atan2(ax[1], ax[0]))
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        pad = 30
        box = (max(0, x0 - pad), max(0, y0 - pad), min(a.shape[1], x1 + pad), min(a.shape[0], y1 + pad))
        m = (lab[box[1]:box[3], box[0]:box[2]] == k)
        m = ndimage.binary_dilation(m, iterations=2)
        im = np.dstack([rgb[box[1]:box[3], box[0]:box[2]], a[box[1]:box[3], box[0]:box[2]] * m])
        pim = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8), 'RGBA')
        # turn so the long axis is upright
        pim = pim.rotate(ang - 90, resample=Image.BICUBIC, expand=True)
        arr = np.asarray(pim).astype(np.float64)
        al = arr[..., 3]
        ys2, xs2 = np.nonzero(al > 60)
        arr = arr[ys2.min():ys2.max() + 1, xs2.min():xs2.max() + 1]
        # the stalk end is the narrower one: measure the width near each end
        al = arr[..., 3] > 60
        h = al.shape[0]
        top_w = al[:max(4, h // 8)].sum(1).mean(); bot_w = al[-max(4, h // 8):].sum(1).mean()
        if top_w < bot_w:                                      # the stalk is at the top: turn it over
            arr = arr[::-1, ::-1]
        out.append(arr)
    return out


def olive_colour(arr, under, rng):
    """the leaf in an olive's colour: its own light and shade kept, its hue that of the olive's upper or under side"""
    rgb = arr[..., :3] / 255.0
    lum = rgb @ np.array([0.30, 0.59, 0.11])
    m = arr[..., 3] > 128
    ref = np.median(lum[m]) if m.any() else 0.4
    rel = np.clip(lum / max(ref, 1e-3), 0.55, 1.45)
    rel = 1.0 + (rel - 1.0) * 0.55                             # the scan's blotches softened, its veins and edges kept
    base = (UNDER if under else UPPER) * rng.uniform(0.92, 1.08) * np.array([rng.uniform(0.97, 1.03), 1.0, rng.uniform(0.96, 1.04)])
    col = rel[..., None] * base[None, None, :]
    return np.dstack([np.clip(col * 255, 0, 255), arr[..., 3:4]])


def narrow(arr):
    """the leaf made lance-shaped: its width drawn in, its length kept"""
    h, w = arr.shape[:2]
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGBA')
    nw = max(6, int(round(w * NARROW)))
    return np.asarray(im.resize((nw, h), Image.LANCZOS)).astype(np.float64)


def paste(dst, src, cx, cy, ang, length, shade=1.0):
    """a leaf laid on the sprig: its stalk at (cx, cy), pointing at ang degrees from upright (clockwise), scaled to length px"""
    h, w = src.shape[:2]
    s = length / h
    im = Image.fromarray(np.clip(src * np.array([shade, shade, shade, 1.0]), 0, 255).astype(np.uint8), 'RGBA')
    im = im.resize((max(2, int(round(w * s))), max(2, int(round(h * s)))), Image.LANCZOS)
    W2, H2 = im.size
    # pad so the stalk end (bottom middle) is the centre, then turn about it
    big = Image.new('RGBA', (W2 * 2 + H2 * 2, H2 * 2 + 4), (0, 0, 0, 0))
    ox, oy = big.size[0] // 2 - W2 // 2, big.size[1] // 2 - H2
    big.paste(im, (ox, oy))
    big = big.rotate(-ang, resample=Image.BICUBIC, center=(big.size[0] // 2, big.size[1] // 2))
    bx, by = int(round(cx - big.size[0] // 2)), int(round(cy - big.size[1] // 2))
    tile = Image.fromarray(dst.astype(np.uint8), 'RGBA')
    layer = Image.new('RGBA', tile.size, (0, 0, 0, 0))
    layer.paste(big, (bx, by), big)
    out = Image.alpha_composite(tile, layer)
    dst[...] = np.asarray(out).astype(np.float64)


def sprig(rng, src):
    """one sprig: a thin twig, gently bent, with pairs of leaves on it, the youngest at its tip"""
    tile = np.zeros((TH, TW, 4))
    twig = Image.new('RGBA', (TW, TH), (0, 0, 0, 0))
    d = ImageDraw.Draw(twig)
    bend = rng.uniform(-0.25, 0.25)
    top = TH * rng.uniform(0.10, 0.18)
    pts = []
    for i in range(41):
        t = i / 40
        y = TH - 4 - t * (TH - 4 - top)
        x = TW / 2 + bend * 70 * t * t + rng.normal(0, 0.3)
        pts.append((x, y))
    for i in range(40):
        wdt = 5.2 * (1 - i / 40) + 1.8
        c = rng.uniform(0.85, 1.0)
        d.line([pts[i], pts[i + 1]], fill=(int(96 * c), int(88 * c), int(72 * c), 255), width=int(round(wdt)))
    tile = np.asarray(Image.alpha_composite(Image.fromarray(tile.astype(np.uint8), 'RGBA'), twig)).astype(np.float64)
    # leaf pairs: opposite, each pair turned a quarter from the last (seen as alternating long and short), up the twig
    nodes = rng.integers(8, 11)
    items = []
    for j in range(nodes):
        t = 0.10 + 0.84 * (j / (nodes - 1)) ** 0.95
        i = min(40, int(round(t * 40)))
        x, y = pts[i]
        young = t > 0.85
        L = (rng.uniform(112, 142) if not young else rng.uniform(78, 100))
        spread = rng.uniform(30, 50) if not young else rng.uniform(14, 24)
        fore = (j % 2 == 1)                                    # every other pair is turned toward the eye: seen shorter
        for side in (-1, 1):
            ang = side * (spread + rng.normal(0, 6)) + bend * 25 * t
            under = rng.random() < 0.30
            leaf = narrow(src[rng.integers(len(src))])
            leaf = olive_colour(leaf, under, rng)
            items.append((0 if fore else 1, x, y, ang, L * (0.72 if fore else 1.0), 0.86 if fore else 1.0, leaf))
    xt, yt = pts[-1]
    leaf = olive_colour(narrow(src[rng.integers(len(src))]), False, rng)
    items.append((1, xt, yt + 4, bend * 20 + rng.normal(0, 6), rng.uniform(60, 80), 1.0, leaf))
    items.sort(key=lambda q: q[0])                             # the turned pairs first, so the flat ones lie over them
    for _, x, y, ang, L, shade, leaf in items:
        paste(tile, leaf, x, y, ang, L, shade)
    return tile


def fill(rgb, a):
    """the leaves' colour carried under the cut-away parts (pull, then push), from solid texels only, so no edge goes pale"""
    m = (a > 200).astype(np.float64)
    c = rgb.astype(np.float64) * m[..., None]; w = m
    levels = [(c, w)]
    while min(c.shape[:2]) > 1:
        H, W = c.shape[:2]
        c = c.reshape(H // 2, 2, W // 2, 2, 3).sum((1, 3)); w = w.reshape(H // 2, 2, W // 2, 2).sum((1, 3))
        levels.append((c, w))
    col = levels[-1][0] / np.maximum(levels[-1][1], 1e-9)[..., None]
    for c, w in reversed(levels[:-1]):
        up = np.repeat(np.repeat(col, 2, 0), 2, 1)
        col = np.where((w > 0)[..., None], c / np.maximum(w, 1e-9)[..., None], up)
    return np.clip(np.round(col), 0, 255).astype(np.uint8)


def make(diff, alpha, tex):
    global DIFF, ALPHA, TEX
    DIFF, ALPHA, TEX = diff, alpha, tex
    os.makedirs(TEX, exist_ok=True)
    return main()


def main():
    src = leaves()
    print('leaves found on the sheet:', len(src), [s.shape[:2] for s in src])
    rng = np.random.default_rng(31)
    sheet = np.zeros((TH * ROWS, TW * COLS, 4))
    tiles = []
    for r in range(ROWS):
        for c in range(COLS):
            t = sprig(rng, src)
            sheet[r * TH:(r + 1) * TH, c * TW:(c + 1) * TW] = t
            tiles.append([c * TW / (TW * COLS), 1 - (r + 1) * TH / (TH * ROWS), (c + 1) * TW / (TW * COLS), 1 - r * TH / (TH * ROWS)])
    rgb = sheet[..., :3]; a = sheet[..., 3]
    col = fill(rgb, a)
    Image.fromarray(col).save(os.path.join(TEX, 'olive_sprig.jpg'), 'JPEG', quality=90, optimize=True)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(TEX, 'olive_sprig_a.png'), 'PNG', optimize=True)
    json.dump({'tiles': tiles, 'aspect': TW / TH}, open(os.path.join(TEX, 'olive_sprig.json'), 'w'))
    print('olive_sprig.jpg and olive_sprig_a.png written:', len(tiles), 'sprigs')
    return {'olive_sprig': 'olive_sprig.jpg', 'olive_sprig_a': 'olive_sprig_a.png'}, tiles


if __name__ == '__main__':
    main()
