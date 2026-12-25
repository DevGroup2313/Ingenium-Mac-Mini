"""Mirabilia: clouds as light through water drops. A cloud is a heap whose surface is broken by rounds upon rounds of noise,
dense enough to have an edge; each point is lit by the sun through the cloud before it, by the sky above and by the white
below. The scene's own depth is respected, so that a mountain stands in its clouds. Written for numba."""
import math, os
import numpy as np
from numba import njit, prange

N = 256
_T = None


@njit(parallel=True, fastmath=True, cache=True)
def _worley(n, cells, pts):
    o = np.zeros((n, n, n), np.float32); s = n / cells
    for i in prange(n):
        for j in range(n):
            for k in range(n):
                x, y, z = i / s, j / s, k / s; a, b, c = int(x), int(y), int(z); d = 9.0
                for p in range(-1, 2):
                    for q in range(-1, 2):
                        for r in range(-1, 2):
                            u, v, w = (a + p) % cells, (b + q) % cells, (c + r) % cells; dx = a + p + pts[u, v, w, 0] - x; dy = b + q + pts[u, v, w, 1] - y; dz = c + r + pts[u, v, w, 2] - z; e = dx * dx + dy * dy + dz * dz
                            if e < d: d = e
                o[i, j, k] = 1 - min(1.0, math.sqrt(d) * 1.05)
    return o


def tiles():
    """Two blocks of tiling noise: rounds of one size in three octaves, for shape and for detail."""
    global _T
    if _T is None:
        p = os.path.join(os.environ.get('MIRABILIA_CACHE', '/tmp/mirabilia-cache'), 'cloudnoise256.npy')
        if os.path.exists(p): _T = np.load(p); return _T
        r = np.random.default_rng(5); W = lambda c: _worley(N, c, r.random((c, c, c, 3)).astype(np.float32)); a = W(5); b = W(11); c = W(23); s = .62 * a + .26 * b + .12 * c; _T = ((s - s.mean()) / s.std() * .5).astype(np.float32); os.makedirs(os.path.dirname(p), exist_ok=True); np.save(p, _T)
    return _T


@njit(fastmath=True, cache=True, inline='always')
def tri(T, x, y, z):
    x *= 256.0; y *= 256.0; z *= 256.0; fx, fy, fz = math.floor(x), math.floor(y), math.floor(z); i, j, k = int(fx) & 255, int(fy) & 255, int(fz) & 255; u, v, w = x - fx, y - fy, z - fz; a, b, c = (i + 1) & 255, (j + 1) & 255, (k + 1) & 255
    return ((T[i, j, k] * (1 - u) + T[a, j, k] * u) * (1 - v) + (T[i, b, k] * (1 - u) + T[a, b, k] * u) * v) * (1 - w) + ((T[i, j, c] * (1 - u) + T[a, j, c] * u) * (1 - v) + (T[i, b, c] * (1 - u) + T[a, b, c] * u) * v) * w


@njit(fastmath=True, cache=True)
def field(T, x, y, z, P, B, oct_):
    """How deep inside a cloud a point is, in metres (less than nought is outside). P: sea level, swell, ...; B: heaps."""
    d = -1e9
    if P[0] > -1e8:
        h = P[0] + P[1] * (tri(T, x / P[2], y / P[2], .37) * .8 + .5 * tri(T, x / (P[2] * .37), y / (P[2] * .37), .71))
        if P[4] > 0:                                                   # a hollow round the mountain
            q = math.sqrt((x - P[5]) ** 2 + ((y - P[6]) * P[8]) ** 2); h -= P[4] * max(0.0, 1 - q / P[7]) ** 1.0
        d = (h - z) * .85
    for i in range(B.shape[0]):
        bx = (x - B[i, 0]) / B[i, 3]; by = (y - B[i, 1]) / B[i, 4]; bz = (z - B[i, 2]) / B[i, 5]
        if bz < 0: bz *= B[i, 6]                                       # flat below
        e = (1 - math.sqrt(bx * bx + by * by + bz * bz)) * min(B[i, 3], B[i, 5])
        if e > d - 14: k = 14.0; g = max(0.0, k - abs(d - e)) / k; d = max(d, e) + g * g * k * .25
    if d < -P[9]: return d + P[9] * .75
    L = P[10]; A = P[9]
    for o in range(oct_):
        d += A * tri(T, x / L + o * .37, y / L + o * .61, z / L * 1.05 + o * .13); L *= .36; A *= .355
        if d < -A * 3.2: break
    return d


@njit(parallel=True, fastmath=True, cache=True)
def march(T, W, H, eye, fw, rt, up, tx, ty, depth, P, B, sun, S, Q, spp, far, seed):
    """Q: density, edge, sun's colour (3), sky's colour (3), bounce colour (3), far colour (3), far distance, near."""
    out = np.zeros((H, W, 4), np.float32); ex = np.array([1.5, 3.5, 7.0, 13.0, 24.0, 42.0, 72.0, 120.0])
    for j in prange(H):
        for i in range(W):
            zmax = depth[j, i]
            if zmax < 0: continue
            R = 0.0; G = 0.0; Bl = 0.0; Al = 0.0
            for s in range(spp):
                h = (i * 73856093) ^ (j * 19349663) ^ ((s + seed) * 83492791); h = (h ^ (h >> 13)) * 1274126177 & 0x7fffffff; r1 = (h & 1023) / 1023.0; r2 = ((h >> 10) & 1023) / 1023.0; r3 = ((h >> 20) & 1023) / 1023.0
                u = ((i + r1) / W * 2 - 1) * tx; v = (1 - (j + r2) / H * 2) * ty; dx = fw[0] + rt[0] * u + up[0] * v; dy = fw[1] + rt[1] * u + up[1] * v; dz = fw[2] + rt[2] * u + up[2] * v; n = math.sqrt(dx * dx + dy * dy + dz * dz); dx /= n; dy /= n; dz /= n; tm = min(far, zmax * n); t = Q[15] + r3 * 2; Tr = 1.0; cr = 0.0; cg = 0.0; cb = 0.0; it = 0
                while t < tm and Tr > .01 and it < 900:
                    it += 1; x = eye[0] + dx * t; y = eye[1] + dy * t; z = eye[2] + dz * t; px = t * tx * 2 / W; oc = 6
                    if px > .08: oc = 5
                    if px > .22: oc = 4
                    if px > .62: oc = 3
                    if px > 3: oc = 2
                    d = field(T, x, y, z, P, B, oc)
                    if d <= 0:
                        if B.shape[0] == 0 and z > P[0] + P[1] * 1.6 + P[9] * 1.5 and dz >= 0: break
                        t += max(.30 + px * .5, -d * .40); continue
                    ds = max(.55, px * 1.0) * (.75 + .5 * (((i * 7 + j * 13 + s * 31 + it * 17) & 63) / 63.0)); den = min(1.0, d / Q[1]) * Q[0]; a = 1 - math.exp(-den * ds); tau = 0.0; last = 0.0
                    for e in range(8):                                 # what stands between here and the sun
                        q = ex[e] * (1 + .25 * r3); dd = field(T, x + sun[0] * q, y + sun[1] * q, z + sun[2] * q, P, B, 5 if e < 2 else (4 if e < 4 else 3)); tau += min(1.0, max(0.0, dd) / Q[1]) * Q[0] * (q - last); last = q
                        if tau > 60: break
                    ms = .46 * math.exp(-tau * .8) + .32 * math.exp(-tau * .20) + .16 * math.exp(-tau * .05) + .06 * math.exp(-tau * .012); o1 = max(0.0, field(T, x, y, z + 9.0, P, B, 3)); o2 = max(0.0, field(T, x, y, z + 34.0, P, B, 2)); sk = math.exp(-o1 * .055 - o2 * .018); o3 = max(0.0, field(T, x - dx * 7, y - dy * 7, z - dz * 7, P, B, 4)); sk *= math.exp(-o3 * .05); pw = 1 - .30 * math.exp(-d * .9)
                    lr = Q[2] * ms * pw + Q[5] * sk + Q[8]; lg = Q[3] * ms * pw + Q[6] * sk + Q[9]; lb = Q[4] * ms * pw + Q[7] * sk + Q[10]; f = 1 - math.exp(-(t / Q[14]) ** 1.5); lr = lr * (1 - f) + Q[11] * f; lg = lg * (1 - f) + Q[12] * f; lb = lb * (1 - f) + Q[13] * f
                    cr += Tr * a * lr; cg += Tr * a * lg; cb += Tr * a * lb; Tr *= 1 - a; t += ds
                R += cr; G += cg; Bl += cb; Al += 1 - Tr
            out[j, i, 0] = R / spp; out[j, i, 1] = G / spp; out[j, i, 2] = Bl / spp; out[j, i, 3] = Al / spp
    return out


class Clouds:
    """Where the cloud lies and how the light falls on it. sea=(height, swell, width of the swell); hollow=(depth, x, y, radius,
    stretch); heaps=[(x, y, z, rx, ry, rz, flatness below), ...]; lump=(height, size) of the largest rounds."""
    def __init__(s, sea=None, hollow=None, heaps=(), lump=(26, 210), dens=.55, edge=3.0, sun=(118, 30), scol=(1, .90, .72), power=1.0, sky=(.13, .20, .36), low=(.045, .055, .075), farcol=(.50, .64, .86), fardist=5200, near=4):
        P = np.zeros(11); P[0], P[1], P[2] = sea if sea else (-1e9, 0, 100); P[9], P[10] = lump
        if hollow: P[4:9] = hollow
        a, e = math.radians(sun[0]), math.radians(sun[1]); s.sun = np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)]); s.P = P; s.B = np.array(heaps, float).reshape(-1, 7); s.Q = np.array([dens, edge, *[c * power for c in scol], *sky, *low, *farcol, fardist, near], float)

    def over(s, rgb, alpha, z, cam, bg, spp=4, far=9000):
        """Lay the clouds into a render: rgb premultiplied, alpha, depth along the view, camera as (eye, forward, right, up, tan x, tan y); bg is the sky behind."""
        T = tiles(); H, W = alpha.shape; eye, fw, rt, up, tx, ty = cam; a = lambda q: np.asarray(q, float); solid = alpha > .004; clear = alpha < .996; F = lambda d, q: march(T, W, H, a(eye), a(fw), a(rt), a(up), tx, ty, d.astype(np.float64), s.P, s.B, s.sun, None, s.Q, q, float(far), 1)
        full = F(np.where(clear, 1e9, -1.0), spp); front = F(np.where(solid, z, -1.0), spp); A = alpha[..., None]; col = rgb / np.maximum(A, 1e-4)
        import cv2                                                     # where near and far meet in one point of the picture, the cloud's edge is shared out between them
        zz = np.where(solid, z, 1e6).astype(np.float32); k = np.ones((3, 3), np.uint8); rim = cv2.dilate(((cv2.dilate(zz, k) > cv2.erode(zz, k) * 1.12) & solid).astype(np.uint8), k)[..., None].astype(np.float32); sw = cv2.GaussianBlur(solid.astype(np.float32), (0, 0), .8)[..., None]; front = front * (1 - rim) + rim * cv2.GaussianBlur(front, (0, 0), .8) / np.maximum(sw, 1e-3)
        back = full[..., :3] + (1 - full[..., 3:]) * bg; fore = front[..., :3] + (1 - front[..., 3:]) * col; s.full, s.front = full, front; return (fore * A + back * (1 - A)).astype(np.float32)


def camera():
    """The scene's camera, as the clouds need it."""
    import bpy
    sc = bpy.context.scene; c = sc.camera; m = np.array(c.matrix_world); f = c.data.view_frame(scene=sc); tr, br, bl, tl = [np.array(v) for v in f]; d = -tr[2]; assert abs(tr[0] + tl[0]) < 1e-4, 'the camera is shifted'
    return m[:3, 3], -m[:3, 2], m[:3, 0], m[:3, 1], tr[0] / d, tr[1] / d
