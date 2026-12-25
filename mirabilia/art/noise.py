"""Mirabilia: fast noise over whole arrays, for rock, land and clouds (numba)."""
import math
import numpy as np
from numba import njit, prange

_p = np.random.default_rng(7).permutation(256).astype(np.int64); PERM = np.concatenate([_p, _p, _p]); _g = np.random.default_rng(8).normal(size=(256, 3)); GRAD = (_g / np.linalg.norm(_g, axis=1, keepdims=True)).astype(np.float64)


@njit(fastmath=True, cache=True)
def _n3(x, y, z, P, G):
    xi, yi, zi = math.floor(x), math.floor(y), math.floor(z); x -= xi; y -= yi; z -= zi; X, Y, Z = int(xi) & 255, int(yi) & 255, int(zi) & 255
    u, v, w = x * x * x * (x * (x * 6 - 15) + 10), y * y * y * (y * (y * 6 - 15) + 10), z * z * z * (z * (z * 6 - 15) + 10); r = 0.0
    for i in range(2):
        for j in range(2):
            for k in range(2):
                g = P[P[P[X + i] + Y + j] + Z + k]; d = G[g, 0] * (x - i) + G[g, 1] * (y - j) + G[g, 2] * (z - k); r += d * (u if i else 1 - u) * (v if j else 1 - v) * (w if k else 1 - w)
    return r * 1.55


@njit(parallel=True, fastmath=True, cache=True)
def _run(p, s, o, kind, P, G):
    n = p.shape[0]; out = np.empty(n)
    for i in prange(n):
        x, y, z = p[i, 0] * s, p[i, 1] * s, p[i, 2] * s; a = 1.0; t = 0.0; tot = 0.0; w = 1.0
        for k in range(o):
            v = _n3(x, y, z, P, G)
            if kind == 1: v = 1 - abs(v) * 2; v = v * v * w; w = min(1.0, max(0.0, v * 1.8))          # ridges
            elif kind == 2: v = abs(v) * 2                                                             # billows
            t += v * a; tot += a; a *= .5; x = x * 2.03 + 17.1; y = y * 2.03 - 4.7; z = z * 2.03 + 9.3
        out[i] = t / tot
    return out


@njit(parallel=True, fastmath=True, cache=True)
def _cell(p, s, P):
    n = p.shape[0]; out = np.empty((n, 3))
    for i in prange(n):
        x, y, z = p[i, 0] * s, p[i, 1] * s, p[i, 2] * s; X, Y, Z = math.floor(x), math.floor(y), math.floor(z); a = 9.0; b = 9.0; c = 0.0
        for u in range(-1, 2):
            for v in range(-1, 2):
                for w in range(-1, 2):
                    h = P[P[P[int(X + u) & 255] + (int(Y + v) & 255)] + (int(Z + w) & 255)]; fx, fy, fz = P[h] / 255.0, P[h + 60] / 255.0, P[h + 120] / 255.0
                    d = (X + u + fx - x) ** 2 + (Y + v + fy - y) ** 2 + (Z + w + fz - z) ** 2
                    if d < a: b = a; a = d; c = h / 255.0
                    elif d < b: b = d
        out[i, 0] = math.sqrt(a); out[i, 1] = math.sqrt(b); out[i, 2] = c
    return out


def _pts(*a):
    a = np.broadcast_arrays(*[np.asarray(q, float) for q in a]); return np.stack([q.reshape(-1) for q in a], 1), a[0].shape

def fbm(x, y, z=0.0, s=1.0, o=5): p, h = _pts(x, y, z); return _run(p, s, o, 0, PERM, GRAD).reshape(h)
def ridge(x, y, z=0.0, s=1.0, o=5): p, h = _pts(x, y, z); return _run(p, s, o, 1, PERM, GRAD).reshape(h)
def billow(x, y, z=0.0, s=1.0, o=4): p, h = _pts(x, y, z); return _run(p, s, o, 2, PERM, GRAD).reshape(h)
def cells(x, y, z=0.0, s=1.0): p, h = _pts(x, y, z); r = _cell(p, s, PERM); return r[:, 0].reshape(h), r[:, 1].reshape(h), r[:, 2].reshape(h)
def ss(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
