"""Mirabilia: real cumulus, grown as a volume and lit by marching light through it, kept as pictures with hard edges.
python cloud.py makes the set once: for each cloud, how much sun it holds, how much sky, and its outline."""
import math, os, sys, random
import numpy as np
from numba import njit, prange
import noise as nz
CACHE = os.environ.get("MIRABILIA_CACHE", "/tmp/mirabilia-cache"); D = os.path.join(CACHE, 'cloud')


@njit(parallel=True, fastmath=True, cache=True)
def _light(V, sx, sy, sz, ext, steps):
    X, Y, Z = V.shape; T = np.empty((X, Y, Z), np.float32)
    for i in prange(X):
        for j in range(Y):
            for k in range(Z):
                if V[i, j, k] <= 0: T[i, j, k] = 1; continue
                s = 0.0; d = 1.2; t = 1.2
                for n in range(steps):
                    a, b, c = i + sx * t, j + sy * t, k + sz * t; A, B, C = int(a), int(b), int(c)
                    if A < 0 or B < 0 or C < 0 or A >= X or B >= Y or C >= Z: break
                    s += V[A, B, C] * d; d *= 1.22; t += d
                T[i, j, k] = .72 * math.exp(-s * ext) + .28 * math.exp(-s * ext * .18)
    return T


@njit(parallel=True, fastmath=True, cache=True)
def _march(V, T, w, h, ext):
    X, Y, Z = V.shape; out = np.zeros((h, w, 3), np.float32)
    for y in prange(h):
        for x in range(w):
            a = (x + .5) / w * (X - 1.01); c = (1 - (y + .5) / h) * (Z - 1.01); A, C = int(a), int(c); u, v = a - A, c - C; tr = 1.0; L = 0.0; H = 0.0
            for j in range(Y):
                d = (V[A, j, C] * (1 - u) + V[A + 1, j, C] * u) * (1 - v) + (V[A, j, C + 1] * (1 - u) + V[A + 1, j, C + 1] * u) * v
                if d <= .003: continue
                s = (T[A, j, C] * (1 - u) + T[A + 1, j, C] * u) * (1 - v) + (T[A, j, C + 1] * (1 - u) + T[A + 1, j, C + 1] * u) * v; q = 1 - math.exp(-d * ext); L += tr * q * s * (1 - .45 * math.exp(-d * 3)); H += tr * q; tr *= 1 - q
                if tr < .01: break
            out[y, x, 0] = L; out[y, x, 1] = H; out[y, x, 2] = 1 - tr
    return out


def grow(seed, kind='heap', X=340, Y=190, Z=230, sun=(.62, -.52, .59), ext=.5):
    r = random.Random(seed); B = []
    if kind == 'heap':
        for i in range(9): a = i / 8 * 2 - 1; q = (.13 + .17 * (1 - a * a) * r.uniform(.6, 1.2)); B.append((.5 + a * .34, r.uniform(.4, .6), .10 + q * .72 + r.uniform(0, .42) * (1 - a * a) ** 1.4, q))
        for i in range(5): B.append((.5 + r.uniform(-.15, .15), .5, r.uniform(.45, .72), r.uniform(.12, .19)))
    elif kind == 'bank':
        for i in range(17): a = i / 16 * 2 - 1; q = r.uniform(.09, .17) * (1.1 - a * a * .5); B.append((.5 + a * .41, r.uniform(.35, .65), .12 + q * .6 + r.uniform(0, .16) * (1 - a * a), q))
    else:
        for i in range(7): B.append((.5 + r.gauss(0, .13), r.uniform(.42, .58), .30 + r.uniform(-.06, .2), r.uniform(.07, .15)))
    x, y, z = np.meshgrid(np.arange(X) / X, np.arange(Y) / Y, np.arange(Z) / Z, indexing='ij'); asp = (1.0, Y / X, Z / X); F = np.full(x.shape, -9.0, np.float32)
    for (a, b, c, q) in B: F = np.maximum(F, 1 - np.sqrt(((x - a) * asp[0]) ** 2 + ((y - b) * asp[1]) ** 2 + ((z - c) * asp[2]) ** 2) / q)
    m = F > -.55; px, py, pz = x[m] * asp[0] + seed * 3.1, y[m] * asp[1], z[m] * asp[2]; w = nz.fbm(px, py, pz, 7, 3) * .035; px, py, pz = px + w, py + w, pz - w; n = 0
    for s, a in ((9, .5), (20, .27), (44, .15), (92, .08)): n = n + a * (1 - np.clip(nz.cells(px, py, pz, s)[0], 0, 1))
    n = n + .10 * nz.fbm(px, py, pz, 30, 4); V = np.zeros(x.shape, np.float32); f = F[m] - (1 - n) * 1.05 + .30; f = f - .9 * np.clip(.115 - z[m], 0, 1) * 9; V[m] = np.clip(f * 9, 0, 1); return V


def make(k, seed, kind):
    p = f'{D}/{k}.npy'
    if os.path.exists(p): return
    V = grow(seed, kind); s = np.array([.80, -.22, .56]); s = s / np.linalg.norm(s); T = _light(V, *s, .075, 22); w, h = 1360, 920; im = _march(V, T, w, h, .55); a = im[..., 2]; ys, xs = np.where(a > .02); im = im[max(0, ys.min() - 4):ys.max() + 4, max(0, xs.min() - 4):xs.max() + 4]; os.makedirs(D, exist_ok=True); np.save(p, im.astype(np.float16)); print(k, im.shape, flush=True)


SET = [('h%d' % i, 11 + i, 'heap') for i in range(5)] + [('b%d' % i, 31 + i, 'bank') for i in range(4)] + [('p%d' % i, 51 + i, 'puff') for i in range(3)]


def srgb(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def one(a):
    """Only the cloud itself, without the stray crumbs round it."""
    import cv2
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .2).astype('uint8'), 8); big = [i for i in range(1, n) if st[i, 4] > .03 * st[1:, 4].max()]; m = np.isin(lab, big).astype('uint8'); return cv2.dilate(m, np.ones((7, 7), 'uint8')).astype(np.float32)


def paint(k, lit='#ffffff', mid='#b9cfe8', low='#6f8fbd', far=None, amt=0, flip=False, width=None, contrast=1.0):
    """The cloud k in colours: lit where the sun falls, mid in the sky's light, low beneath. RGBA, 0 to 1."""
    im = np.load(f'{D}/{k}.npy').astype(np.float32); im = im * one(im[..., 2])[..., None]; a = np.clip(im[..., 2:3], 0, 1); L = im[..., 0:1] / np.maximum(a, .02); h = np.linspace(1, 0, im.shape[0], dtype=np.float32)[:, None, None]; p, q = np.percentile(L[a > .9], (4, 93)); t = np.clip((L - p) / (q - p), 0, 1) ** (1.15 / contrast); base = srgb(low) * (1 - h * .9) + srgb(mid) * h * .9; c = base * (1 - t) + srgb(lit) * t
    if far: c = c * (1 - amt) + srgb(far) * amt
    al = np.clip((a - .12) / .62, 0, 1); o = np.concatenate([np.broadcast_to(c, im.shape[:2] + (3,)), al], -1)
    if flip: o = o[:, ::-1]
    if width: import cv2; o = cv2.resize(o, (width, max(1, int(o.shape[0] * width / o.shape[1]))), interpolation=cv2.INTER_AREA)
    return np.clip(o, 0, 1)


if __name__ == '__main__':
    for q in SET: make(*q)
