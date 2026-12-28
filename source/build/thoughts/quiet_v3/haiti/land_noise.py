"""The noise and the small measures every place's land is made with: plain numpy, usable without Blender (13 December 2026)."""
import numpy as np


def _hash(ix, iy, seed):
    h = (ix * 374761393 + iy * 668265263 + seed * 2147483647) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFFFF) / float(0xFFFFFF)


def value_noise(x, y, seed=0):
    ix, iy = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    fx, fy = x - ix, y - iy
    ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = _hash(ix, iy, seed), _hash(ix + 1, iy, seed)
    c, d = _hash(ix, iy + 1, seed), _hash(ix + 1, iy + 1, seed)
    return (a + (b - a) * ux) * (1 - uy) + (c + (d - c) * ux) * uy


def fbm(x, y, octaves=6, seed=0, lac=2.03, gain=0.5):
    s, amp, f, norm = np.zeros_like(x, dtype=np.float64), 1.0, 1.0, 0.0
    for o in range(octaves):
        s += amp * (value_noise(x * f, y * f, seed + o * 17) * 2 - 1); norm += amp
        amp *= gain; f *= lac
    return s / norm


def ridged(x, y, octaves=6, seed=0, lac=2.05, gain=0.5):
    s, amp, f, w, norm = np.zeros_like(x, dtype=np.float64), 1.0, 1.0, 1.0, 0.0
    for o in range(octaves):
        n = 1.0 - np.abs(value_noise(x * f, y * f, seed + o * 31) * 2 - 1)
        n = n * n * w; w = np.clip(n * 2.0, 0, 1)
        s += amp * n; norm += amp; amp *= gain; f *= lac
    return s / norm


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)


def slope(Z, step):
    gy, gx = np.gradient(Z, step, step)
    return np.degrees(np.arctan(np.hypot(gx, gy)))
