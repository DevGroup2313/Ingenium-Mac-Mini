"""Mirabilia: the dressmaker. Cloth is cut to a measure, hung on the figure and left to fall: it stretches hardly at all, bends a
little, slides on the body, is drawn in by its girdle, and keeps its pleats. What comes out is a garment with real folds."""
import numpy as np, math
from numba import njit, prange
from scipy.spatial import cKDTree

TAU = math.tau


# ---- the figure as cloth feels it ----
class Form:
    """Distances to the figure's skin on a fine grid, for cloth to rest upon."""
    def __init__(s, V, T, N, cell=.008, pad=.05):
        s.V, s.T, s.N = V, T, N; P = [V]; Q = [N]                         # corners, middles of edges and of faces
        for w in ((.5, .5, 0), (0, .5, .5), (.5, 0, .5), (1 / 3, 1 / 3, 1 / 3)): P.append(sum(V[T[:, i]] * w[i] for i in range(3))); Q.append(sum(N[T[:, i]] * w[i] for i in range(3)))
        P = np.concatenate(P); Q = np.concatenate(Q); s.lo = V.min(0) - pad; hi = V.max(0) + pad; s.c = cell; s.sh = np.ceil((hi - s.lo) / cell).astype(int) + 1
        g = np.stack(np.meshgrid(*[np.arange(n) for n in s.sh], indexing='ij'), -1).reshape(-1, 3) * cell + s.lo; d, i = cKDTree(P).query(g, k=4, workers=-1); r = g[:, None] - P[i]; w = 1 / (d + 1e-4) ** 2; sg = ((r * Q[i]).sum(-1) * w).sum(1); s.D = (np.where(sg >= 0, 1, -1) * d[:, 0]).reshape(s.sh).astype(np.float32)

    def at(s, P): return _sdf(s.D, s.lo, s.c, np.asarray(P, float))


@njit(cache=True)
def _tri(D, lo, c, x, y, z):
    a, b, e = (x - lo[0]) / c, (y - lo[1]) / c, (z - lo[2]) / c; i, j, k = int(math.floor(a)), int(math.floor(b)), int(math.floor(e))
    if i < 0 or j < 0 or k < 0 or i >= D.shape[0] - 1 or j >= D.shape[1] - 1 or k >= D.shape[2] - 1: return 1.0
    u, v, w = a - i, b - j, e - k
    return ((D[i, j, k] * (1 - u) + D[i + 1, j, k] * u) * (1 - v) + (D[i, j + 1, k] * (1 - u) + D[i + 1, j + 1, k] * u) * v) * (1 - w) + ((D[i, j, k + 1] * (1 - u) + D[i + 1, j, k + 1] * u) * (1 - v) + (D[i, j + 1, k + 1] * (1 - u) + D[i + 1, j + 1, k + 1] * u) * v) * w


@njit(cache=True, parallel=True)
def _sdf(D, lo, c, P):
    o = np.empty(len(P))
    for i in prange(len(P)): o[i] = _tri(D, lo, c, P[i, 0], P[i, 1], P[i, 2])
    return o


@njit(cache=True)
def _links(P, A, B, L, K, W):
    """Threads that keep their length. K: 1 stiff, less gives."""
    for q in range(len(A)):
        a, b = A[q], B[q]; w = W[a] + W[b]
        if w == 0: continue
        x, y, z = P[b, 0] - P[a, 0], P[b, 1] - P[a, 1], P[b, 2] - P[a, 2]; d = math.sqrt(x * x + y * y + z * z) + 1e-9; k = K[q]
        if k < 0:                                                       # a tie that only holds, never pushes
            if d <= L[q]: continue
            k = -k
        s = (d - L[q]) / d / w * k; P[a, 0] += x * s * W[a]; P[a, 1] += y * s * W[a]; P[a, 2] += z * s * W[a]; P[b, 0] -= x * s * W[b]; P[b, 1] -= y * s * W[b]; P[b, 2] -= z * s * W[b]


@njit(cache=True, parallel=True)
def _rest(P, O, W, D, lo, c, thick, mu, floor):
    """Out of the body, with the drag of cloth on skin."""
    e = c * .75
    for i in prange(len(P)):
        if W[i] == 0: continue
        x, y, z = P[i, 0], P[i, 1], P[i, 2]; d = _tri(D, lo, c, x, y, z)
        if d < thick[i]:
            a = _tri(D, lo, c, x + e, y, z) - _tri(D, lo, c, x - e, y, z); b = _tri(D, lo, c, x, y + e, z) - _tri(D, lo, c, x, y - e, z); g = _tri(D, lo, c, x, y, z + e) - _tri(D, lo, c, x, y, z - e); l = math.sqrt(a * a + b * b + g * g)
            if l < 1e-6: continue
            a /= l; b /= l; g /= l; m = min(thick[i] - d, .02); P[i, 0] += a * m; P[i, 1] += b * m; P[i, 2] += g * m
            u, v, w = P[i, 0] - O[i, 0], P[i, 1] - O[i, 1], P[i, 2] - O[i, 2]; n = u * a + v * b + w * g; P[i, 0] -= (u - n * a) * mu; P[i, 1] -= (v - n * b) * mu; P[i, 2] -= (w - n * g) * mu
        if P[i, 1] < floor: P[i, 1] = floor; P[i, 0] = O[i, 0]; P[i, 2] = O[i, 2]


@njit(cache=True)
def _apart(P, W, ids, r, near):
    """Cloth does not pass through cloth: corners that are not neighbours keep a little distance."""
    n = len(P); c = r * 1.01; lo = np.array([P[:, 0].min(), P[:, 1].min(), P[:, 2].min()]); H = 1 << 16; head = np.full(H, -1, np.int64); nxt = np.full(n, -1, np.int64); K = np.empty((n, 3), np.int64)
    for i in range(n):
        for k in range(3): K[i, k] = int((P[i, k] - lo[k]) / c)
        h = (K[i, 0] * 73856093 ^ K[i, 1] * 19349663 ^ K[i, 2] * 83492791) & (H - 1); nxt[i] = head[h]; head[h] = i
    for i in range(n):
        for a in range(-1, 2):
            for b in range(-1, 2):
                for g in range(-1, 2):
                    h = ((K[i, 0] + a) * 73856093 ^ (K[i, 1] + b) * 19349663 ^ (K[i, 2] + g) * 83492791) & (H - 1); j = head[h]
                    while j >= 0:
                        if j > i and (abs(ids[i, 0] - ids[j, 0]) > near or abs(ids[i, 1] - ids[j, 1]) > near):
                            x, y, z = P[j, 0] - P[i, 0], P[j, 1] - P[i, 1], P[j, 2] - P[i, 2]; d2 = x * x + y * y + z * z
                            if 1e-12 < d2 < r * r:
                                w = W[i] + W[j]
                                if w > 0:
                                    d = math.sqrt(d2); s = (r - d) / d / w * .5; P[i, 0] -= x * s * W[i]; P[i, 1] -= y * s * W[i]; P[i, 2] -= z * s * W[i]; P[j, 0] += x * s * W[j]; P[j, 1] += y * s * W[j]; P[j, 2] += z * s * W[j]
                        j = nxt[j]


class Cloth:
    """A sheet of nu by nv corners. closed: its sides are sewn to a tube. U, L: where each corner lies on the flat cloth, in metres."""
    def __init__(s, P, U, L, closed=True, stiff=1.0, shear=.35, bend=.05, thick=.004, mu=.35):
        s.nv, s.nu = P.shape[:2]; s.P = P.reshape(-1, 3).astype(float).copy(); s.O = s.P.copy(); s.W = np.ones(len(s.P)); s.closed = closed; s.thick = np.full(len(s.P), thick) if np.isscalar(thick) else np.asarray(thick, float).reshape(-1); s.mu = mu; s.pins = {}; s.extra = []
        nu, nv = s.nu, s.nv; g = np.arange(nu * nv).reshape(nv, nu); s.g = g; U = np.broadcast_to(U, (nv, nu)); L = np.broadcast_to(np.asarray(L).reshape(nv, -1), (nv, nu)); s.U, s.L = U, L; A, B, R, K = [], [], [], []; w = np.zeros(nv) if not closed else None
        def link(a, b, k, len_): A.append(a.reshape(-1)); B.append(b.reshape(-1)); R.append(len_.reshape(-1)); K.append(np.full(a.size, k))
        def side(d):                                                     # neighbours d columns on, round the seam if there is one
            if closed: return g, np.roll(g, -d, 1)
            return g[:, :-d], g[:, d:]
        def du(d):
            if closed: q = np.roll(U, -d, 1) - U; q = np.where(q < 0, q + s.round_[:, None], q); return q
            return U[:, d:] - U[:, :-d]
        s.round_ = (2 * U[:, -1] - U[:, -2] - U[:, 0]) if closed else None
        a, b = side(1); link(a, b, stiff, du(1)); link(g[:-1], g[1:], stiff, np.abs(np.diff(L, axis=0))); d1 = du(1); dl = np.abs(np.diff(L, axis=0))
        if closed: r = np.roll(g, -1, 1); link(g[:-1], r[1:], shear, np.hypot(d1[:-1], dl)); link(r[:-1], g[1:], shear, np.hypot(d1[1:], dl))
        else: link(g[:-1, :-1], g[1:, 1:], shear, np.hypot(d1[:-1], dl[:, 1:])); link(g[:-1, 1:], g[1:, :-1], shear, np.hypot(d1[1:], dl[:, 1:]))
        a, b = side(2); link(a, b, bend, du(2)); link(g[:-2], g[2:], bend, np.abs(L[2:] - L[:-2])); s.A, s.B, s.R, s.K = [np.concatenate(q) for q in (A, B, R, K)]; s.A = s.A.astype(np.int64); s.B = s.B.astype(np.int64); p = np.random.default_rng(1).permutation(len(s.A)); s.A, s.B, s.R, s.K = s.A[p], s.B[p], s.R[p], s.K[p]; s.ids = np.stack(np.meshgrid(np.arange(nv), np.arange(nu), indexing='ij'), -1).reshape(-1, 2)

    def pin(s, ids, to, ease=1.0):
        """Held where they are told to be; ease: how much of the way there in each step."""
        for i, t in zip(np.atleast_1d(ids), np.atleast_2d(to)): s.pins[int(i)] = (np.asarray(t, float), ease)
        return s

    def tie(s, a, b, length, k=-1.0): s.extra.append((int(a), int(b), length, k)); return s

    def hang(s, top, rows, slack=1.004):
        """Long threads from one row down to others, so that heavy cloth does not stretch under its own weight."""
        A, B, R = [], [], []
        for r in rows: A.append(s.g[top]); B.append(s.g[r]); R.append(np.abs(s.L[r] - s.L[top]) * slack)
        A, B, R = [np.concatenate(q) for q in (A, B, R)]; s.A = np.concatenate([s.A, A.astype(np.int64)]); s.B = np.concatenate([s.B, B.astype(np.int64)]); s.R = np.concatenate([s.R, R]); s.K = np.concatenate([s.K, np.full(len(A), -1.)]); return s

    def fall(s, form, steps=240, sub=6, g=-9.8, damp=.985, apart=.0, floor=-1.0, each=None, near=2, wind=None):
        dt = 1 / 60 / sub; A, B, R, K = s.A, s.B, s.R, s.K
        if s.extra: e = s.extra; A, B, R, K = np.concatenate([A, [q[0] for q in e]]).astype(np.int64), np.concatenate([B, [q[1] for q in e]]).astype(np.int64), np.concatenate([R, [q[2] for q in e]]), np.concatenate([K, [q[3] for q in e]])
        pi = np.array(list(s.pins), np.int64); pt = np.array([v[0] for v in s.pins.values()]).reshape(-1, 3); pe = np.array([v[1] for v in s.pins.values()]); W = s.W.copy()
        if len(pi): W[pi[pe >= 1]] = 0
        P, O = s.P, s.O; q = damp ** (1 / sub)
        for t in range(steps):
            for _ in range(sub):
                v = (P - O) * q; m = np.linalg.norm(v, axis=1, keepdims=True); v *= np.minimum(1, .010 / np.maximum(m, 1e-9)); O[:] = P; P += v * W[:, None]; P[:, 1] += g * dt * dt * W
                if wind is not None: P += np.asarray(wind) * dt * dt * W[:, None]
                if len(pi): P[pi] += (pt - P[pi]) * np.where(pe >= 1, .12, pe)[:, None]
                _links(P, A, B, R, K, W); _links(P, A[::-1], B[::-1], R[::-1], K[::-1], W)
                if each: each(s, t / steps)
                if apart: _apart(P, W, s.ids, apart, near)
                _rest(P, O, W, form.D, form.lo, form.c, s.thick, s.mu, floor)
        s.O[:] = P; return s

    def grid(s): return s.P.reshape(s.nv, s.nu, 3)


def quads(nv, nu, closed=True):
    j, i = np.meshgrid(np.arange(nv - 1), np.arange(nu if closed else nu - 1), indexing='ij'); k = (i + 1) % nu; return np.stack([j * nu + i, (j + 1) * nu + i, (j + 1) * nu + k, j * nu + k], -1).reshape(-1, 4)


def ring(form, y, n=96, out=.0, arms=None):
    """How far the body reaches at height y, seen from its middle: a taut string round it. Returns angles and radii, and the middle."""
    V = form.V; q = np.abs(V[:, 1] - y) < .012
    if arms is not None: q &= arms
    p = V[q][:, [0, 2]]; c = np.array([0, (p[:, 1].min() + p[:, 1].max()) / 2]); a = np.linspace(0, TAU, n, endpoint=False); d = np.stack([np.sin(a), np.cos(a)], 1); h = ((p - c) @ d.T).max(0)
    # from support to radius: the hull's own outline
    from scipy.spatial import ConvexHull
    H = p[ConvexHull(p).vertices]; r = np.zeros(n)
    for i, u in enumerate(d):
        best = 0
        for k in range(len(H)):
            A, B = H[k] - c, H[(k + 1) % len(H)] - c; e = B - A; den = u[0] * e[1] - u[1] * e[0]
            if abs(den) < 1e-12: continue
            t = (A[0] * e[1] - A[1] * e[0]) / den; w = (A[0] * u[1] - A[1] * u[0]) / den
            if t > 0 and -1e-9 <= w <= 1 + 1e-9: best = max(best, t)
        r[i] = best
    return a, r + out, c


def pleated(form, ys, width, folds, arms=None, out=.015, nu=192, amp=None, shape=1.0, seed=1, start=None):
    """Rows of a tube round the figure at the heights ys, gathered into folds so that each row is width metres round."""
    r = np.random.default_rng(seed); th = np.linspace(0, TAU, nu, endpoint=False); ph = np.cumsum(1 + .5 * r.uniform(-1, 1, folds)); ph = np.concatenate([[0], ph / ph[-1]]); f = np.interp(th / TAU, ph, np.arange(folds + 1)); w = np.cos(f * TAU); w = np.sign(w) * np.abs(w) ** shape; q = r.uniform(-1, 1, folds + 1); q[-1] = q[0]; am = 1 + .35 * np.interp(th / TAU, np.linspace(0, 1, folds + 1), q); P = np.zeros((len(ys), nu, 3))
    for j, y in enumerate(ys):
        a, R, c = ring(form, min(max(y, .30), 1.30), 96, out, arms); base = np.interp(th, np.append(a, TAU), np.append(R, R[0])); W = width[j] if np.ndim(width) else width; lo, hi = 0, .5
        def line(A): q = base + A * (w * am + 1) * .5 * 2; return np.stack([c[0] + np.sin(th) * q, np.full(nu, y), c[1] + np.cos(th) * q], 1)
        def long(p): return np.linalg.norm(np.roll(p, -1, 0) - p, axis=1).sum()
        for _ in range(24):
            m = (lo + hi) / 2
            if long(line(m)) < W: lo = m
            else: hi = m
        P[j] = line(lo)
    return P
