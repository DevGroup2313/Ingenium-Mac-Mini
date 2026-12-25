"""Mirabilia: the smith and the cobbler. Sandals, girdles, pins, hoops, bangles, beads, wreaths, crowns, helmets and what the hands hold.
Everything is measured on the figure in the pose the bones are drawn in. Each piece names its materials: 0 the main one, 1 and 2 others."""
import numpy as np, math, os, sys, time, pickle
from scipy.spatial import cKDTree
from make import *
from garments import Dummy, TAU, KEEP, ring, hoops
from hair import Head, frame, R_

E3 = np.eye(3)


class Piece:
    def __init__(s): s.V, s.F, s.uv, s.N, s.m, s.W, s.n = [], [], [], [], [], [], 0
    def add(s, V, F, uv=None, N=None, m=0, W=None):
        V = np.asarray(V, float).reshape(-1, 3); F = np.asarray(F, int)
        if F.shape[1] == 3: F = np.concatenate([F, F[:, 2:]], 1)
        s.V.append(V); s.F.append(F + s.n); s.uv.append(np.zeros((len(V), 2)) if uv is None else np.asarray(uv, float).reshape(-1, 2)); s.N.append(normals(V, tris(F)) if N is None else np.asarray(N, float).reshape(-1, 3)); s.m.append(np.full(len(V), m)); s.W.append(W); s.n += len(V); return s


def grid(P, closed=False, m=0, L=None, uvk=1.0, flip=False):
    """A sheet of corners P (rows, columns, 3) as faces, its places in metres."""
    P = np.asarray(P, float); a, b = P.shape[:2]
    if closed: P = np.concatenate([P, P[:, :1]], 1); b += 1
    u = np.concatenate([np.zeros((a, 1)), np.cumsum(np.linalg.norm(np.diff(P, axis=1), axis=2), 1)], 1); v = np.concatenate([np.zeros((1, b)), np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2), 0)], 0); j, i = np.meshgrid(np.arange(a - 1), np.arange(b - 1), indexing='ij'); F = np.stack([j * b + i, (j + 1) * b + i, (j + 1) * b + i + 1, j * b + i + 1], -1).reshape(-1, 4); F = F[:, ::-1] if flip else F; N = normals(P.reshape(-1, 3), tris(F))
    if closed: g = np.arange(a * b).reshape(a, b); n = N[g[:, 0]] + N[g[:, -1]]; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); N[g[:, 0]] = n; N[g[:, -1]] = n
    return P.reshape(-1, 3), F, np.stack([u.max(0)[None] * 0 + u, v], -1).reshape(-1, 2) * uvk, N


def sweep(C, sec, up=None, closed=True, m=0):
    """The outline sec (k, 2) carried along the line C; up: which way its second number points."""
    C = np.asarray(C, float); n = len(C); T = np.roll(C, -1, 0) - np.roll(C, 1, 0) if closed else np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); up = np.broadcast_to(up if up is not None else [0, 1, 0], C.shape).astype(float); up = up - (up * T).sum(1, keepdims=True) * T; up /= np.maximum(np.linalg.norm(up, axis=1, keepdims=True), 1e-9); a = np.cross(T, up); s = np.asarray(sec, float); s = np.concatenate([s, s[:1]]); P = C[None] + a[None] * s[:, 0][:, None, None] + up[None] * s[:, 1][:, None, None]; V, F, uv, N = grid(P, closed); return V, F, uv, N


def disc(k=8): t = np.linspace(0, TAU, k, endpoint=False); return np.stack([np.cos(t), np.sin(t)], 1)
def flat(w, h, r=.3): q = min(w, h) * r; return np.array([[w - q, -h], [w, -h + q], [w, h - q], [w - q, h], [-w + q, h], [-w, h - q], [-w, -h + q], [-w + q, -h]])


def ball(c, r, a=10, b=7, squash=(1, 1, 1)):
    t = np.linspace(0, math.pi, b); f = np.linspace(0, TAU, a, endpoint=False); d = np.stack([np.stack([np.sin(q) * np.cos(f), np.full(a, np.cos(q)), np.sin(q) * np.sin(f)], 1) for q in t]); V, F, uv, N = grid(np.asarray(c) + d * r * np.asarray(squash), True, flip=True); n = (V - c) / np.asarray(squash) ** 2; return V, F, uv, n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)


def lathe(prof, c=(0, 0, 0), k=24, axis=None):
    """A turned shape: prof (n, 2) = distance from the axis, place along it."""
    p = np.asarray(prof, float); f = np.linspace(0, TAU, k, endpoint=False); P = np.stack([np.stack([r * np.sin(f), np.full(k, y), r * np.cos(f)], 1) for r, y in p]); V, F, uv, N = grid(P, True, flip=False); n = (N * np.stack([V[:, 0], 0 * V[:, 0], V[:, 2]], 1)).sum()
    if n < 0: N = -N; F = F[:, ::-1]
    if axis is not None: a = np.asarray(axis, float); a /= np.linalg.norm(a); x, z = frame(a[None]); M = np.stack([x[0], a, z[0]], 1); V, N = V @ M.T, N @ M.T
    return V + c, F, uv, N


def leaf(at, d, n, long, wide, bend=.25, k=5):
    """One leaf that begins at `at`, points along d and faces n."""
    d = d / np.linalg.norm(d); n = n - (n @ d) * d; n /= np.linalg.norm(n); s = np.cross(d, n); t = np.linspace(0, 1, k); w = wide * .5 * np.sin(math.pi * np.minimum(1, t * .92 + .08)) ** .8 * (1 - .15 * t); c = at + d * (t * long)[:, None] + n * (np.sin(t * math.pi) * bend * long * .35)[:, None]; P = np.stack([c - s * w[:, None] + n * (w * .28)[:, None], c, c + s * w[:, None] + n * (w * .28)[:, None]], 1); return grid(P)


class Bench:
    def __init__(s, D): s.D, s.f, s.B = D, D.f, D.f.B; f = s.f; s.V, s.N, s.T, s.tr = f.V, f.N, f.T, f.tree; s.S = f.S; s.H = Head(f); s.tree = cKDTree(s.V)

    def near(s, P, k=6, only=None):
        """The bones that carry the skin nearest to P."""
        W0 = s.B.W[:s.f.n]; d, i = s.tree.query(P, k=k); w = 1 / (d + .004) ** 2; w /= w.sum(1, keepdims=True); W = np.einsum('nk,nkb->nb', w, W0[i])
        if only: m = np.array([b.startswith(only) for b in s.B.bones]); W = W * m
        return W / np.maximum(W.sum(1, keepdims=True), 1e-9)

    def bone(s, b, n): W = np.zeros((n, len(s.B.bones))); W[:, s.B.bones.index(b)] = 1; return W

    def loop(s, c, nrm, far=.10, k=48, off=.002, front=None):
        """A line laid round a limb: where the plane through c meets the skin."""
        from mathutils import Vector
        a, b = frame(np.asarray(nrm, float)[None] / np.linalg.norm(nrm)); a, b = a[0], b[0]; o = []; nn = []
        for t in np.linspace(0, TAU, k, endpoint=False):
            d = a * math.cos(t) + b * math.sin(t); h, n, _, _ = s.tr.ray_cast(Vector(c + d * far), Vector(-d), far)
            o.append(np.array(h) + d * off if h is not None else np.asarray(c) + d * .03); nn.append(d)
        o = np.array(o); return .5 * o + .25 * (np.roll(o, 1, 0) + np.roll(o, -1, 0)), np.array(nn)

    def band(s, p, c, nrm, w, th=.0016, m=0, far=.10, k=48, off=.0016):
        C, d = s.loop(c, nrm, far, k, off + th * .5); u = np.broadcast_to(np.asarray(nrm, float) / np.linalg.norm(nrm), C.shape); V, F, uv, N = sweep(C, flat(th, w * .5, .8), u); q = V - np.repeat(C.mean(0)[None], len(V), 0); N = np.where(((N * q).sum(1) < 0)[:, None] & (np.abs((N * u[0]).sum(1)) < .5)[:, None], -N, N); p.add(V, F, uv, N, m); return C


def sandals(b, laces=0, wings=False, slip=False):
    """A cut sole, a strap across the toes, thongs to the ankle, and laces up the calf if wanted."""
    p = Piece(); f = b.f
    for sd, x in (('l', 1), ('r', -1)):
        foot = [b.B.bones.index(q) for q in (f'foot_{sd}', f'ball_{sd}')]; m = b.B.W[:f.n][:, foot].sum(1) > .5; V = b.V[m]; low = V[V[:, 1] < .034]; from scipy.spatial import ConvexHull
        H = low[:, [0, 2]]; h = H[ConvexHull(H).vertices]; c = h.mean(0); t = np.linspace(0, TAU, 72, endpoint=False); d = np.stack([np.cos(t), np.sin(t)], 1); r = (h @ d.T - (c @ d.T)[None]).max(0) + .0035; O = []
        q = np.stack([np.cos(t), np.sin(t)], 1); dr = (np.roll(r, -1) - np.roll(r, 1)) / (t[1] * 2); O = c + q * r[:, None] + np.stack([-np.sin(t), np.cos(t)], 1) * dr[:, None]; rows = [(.90, .0015), (.985, .0015), (1.0, -.0005), (1.0, -.0085), (.985, -.0105), (.80, -.0105)]; P = np.stack([np.stack([c[0] + (O[:, 0] - c[0]) * k, np.full(72, y), c[1] + (O[:, 1] - c[1]) * k], 1) for k, y in rows]); mid = lambda y: np.array([[c[0], y, c[1]]] * 72); P = np.concatenate([mid(.0015)[None], P, mid(-.0105)[None]]); v, F, uv, N = grid(P, True, flip=True); p.add(v, F, uv, N, 1, b.near(v, 4, (f'foot_{sd}', f'ball_{sd}')))
        an, ba, to = b.S[f'foot_{sd}'][0], b.S[f'ball_{sd}'][0], b.S[f'ball_{sd}'][1]; fw = to - an; fw[1] = 0; fw /= np.linalg.norm(fw); up = E3[1]; sid = np.cross(up, fw)
        def strap(cn, nrm, w, m=0): C, d_ = b.loop(cn, nrm, .085, 56, .0019); keep = C[:, 1] > -.004; C[:, 1] = np.maximum(C[:, 1], .0005); n = np.asarray(nrm, float) / np.linalg.norm(nrm); v, F, uv, N = sweep(C, flat(.0011, w * .5, .8), np.broadcast_to(n, C.shape)); p.add(v, F, uv, N, m, b.near(v, 5, (f'foot_{sd}', f'ball_{sd}', f'calf_{sd}')))
        strap(ba + [0, .010, 0] + fw * .004, fw + sid * .22, .0135); strap(ba * .52 + an * .48 + [0, .006, 0], fw + up * .30, .0085); strap(an + [0, .012, 0] - fw * .002, up * .88 + fw * .30, .0095); strap(an + [0, .010, 0], up * .55 - fw * .75, .0085)
        if laces:
            kn = b.S[f'calf_{sd}'][0]; ax = kn - an; ax /= np.linalg.norm(ax)
            for i in range(laces): y = .050 + i * .040; cn = an + ax * y; strap(cn, ax * .86 + sid * .50, .0062); strap(cn, ax * .86 - sid * .50, .0062)
            strap(an + ax * (.050 + laces * .040 - .012), ax, .0085)
        if wings:
            for q in (1, -1):
                base = an + [0, .020, 0] + sid * q * .027 - fw * .016; o = sid * q
                for i in range(9): k = i / 8; d_ = up * (.95 - .75 * k) - fw * (.35 + .75 * k) + o * .30; v, F, uv, N = leaf(base - fw * .004 * i + up * .003 * (8 - i), d_, o, .078 - .040 * abs(k - .35), .017, .15); p.add(v, F, uv, N, 2, b.near(v * 0 + base, 4, (f'foot_{sd}', f'calf_{sd}')))
    return p, dict(low=-.0105)


def girdle(b, y=1.095, w=.024, out=.0125, m=0, wear=None):
    """The belt that draws in the blouse: laid round the waist in the dressing pose and carried back."""
    D = b.D; a, R, c = ring(D.torso, y, 96, out, D.calm); C = np.stack([c[0] + np.sin(a) * R, np.full(96, y), c[1] + np.cos(a) * R], 1); C = .5 * C + .25 * (np.roll(C, 1, 0) + np.roll(C, -1, 0)); V, F, uv, N = sweep(C, flat(.0022, w * .5, .9), [0, 1, 0]); q = V - [c[0], 0, c[1]]; o = (N * q).sum(1); N = np.where((o < 0)[:, None] & (np.abs(N[:, 1]) < .5)[:, None], -N, N); d, i = cKDTree(D.V).query(V, k=8); W0 = b.B.W[:b.f.n].copy(); W0[:, [k for k, q_ in enumerate(b.B.bones) if q_.startswith(('upper', 'lower', 'hand', 'clav'))]] = 0; W0 /= np.maximum(W0.sum(1, keepdims=True), 1e-9); g = 1 / (d + .01) ** 2; g /= g.sum(1, keepdims=True); W = np.einsum('nk,nkb->nb', g, W0[i]); X = unskin(D.M, W, V + [0, D.low, 0]); Nr = np.einsum('nij,nj->ni', np.einsum('nb,bij->nij', W, D.M)[:, :, :3].transpose(0, 2, 1), N); p = Piece(); p.add(X, F, uv, Nr, m, W); return p, {}


def pins(b, x=.114):
    """The two round brooches on the shoulders."""
    p = Piece(); D = b.D
    for s in (1, -1):
        t = D.top(s * x) + [0, .0085, .004]; v, F, uv, N = lathe([(0, .0042), (.004, .0040), (.0075, .0026), (.0105, .0030), (.0125, .0018), (.0128, 0), (0, -.001)], (0, 0, 0), 20, [s * .22, .92, .32]); V = v + t; d, i = cKDTree(D.V).query(t[None], k=6); W = np.repeat(b.B.W[:b.f.n][i[0]].mean(0)[None], len(V), 0); X = unskin(D.M, W, V + [0, D.low, 0]); p.add(X, F, uv, N, 0, W)
    return p, {}


def lobes(b):
    V = b.V; o = []
    for s in (1, -1): q = (V[:, 0] * s > .064) & (V[:, 1] < b.f.eye_y - .02) & (V[:, 1] > b.f.eye_y - .10) & (V[:, 2] > -.01) & (V[:, 2] < .085); i = np.where(q)[0]; o.append(V[i[np.argsort(V[i, 1])[:6]]].mean(0) + [s * .002, .003, .001])
    return o


def ears(b, kind='hoop'):
    p = Piece()
    for l, s in zip(lobes(b), (1, -1)):
        if kind == 'hoop': r = .0185; t = np.linspace(0, TAU, 40, endpoint=False); C = l + np.stack([s * (.002 + .003 * np.cos(t)), -r + r * np.cos(t), r * np.sin(t)], 1); v, F, uv, N = sweep(C, disc(8) * .00135, [s, 0, 0]); p.add(v, F, uv, N, 0)
        elif kind == 'drop':
            v, F, uv, N = ball(l + [s * .001, -.002, .001], .0028); p.add(v, F, uv, N, 0); t = np.linspace(0, TAU, 14, endpoint=False); C = l + np.stack([0 * t + s * .002, -.0075 + .0035 * np.cos(t), .0035 * np.sin(t)], 1); v, F, uv, N = sweep(C, disc(6) * .0006, [1, 0, 0]); p.add(v, F, uv, N, 0); v, F, uv, N = lathe([(0, 0), (.0016, -.003), (.0036, -.008), (.0048, -.0125), (.0042, -.0165), (.0022, -.0190), (0, -.0196)], l + [s * .002, -.011, 0], 14); p.add(v, F, uv, N, 1); v, F, uv, N = lathe([(0, .001), (.0022, 0), (.0024, -.0028), (.0016, -.0034)], l + [s * .002, -.0105, 0], 12); p.add(v, F, uv, N, 0)
        else: v, F, uv, N = ball(l + [s * .002, 0, .001], .0044, 14, 9); p.add(v, F, uv, N, 1)
    return p, dict(bone='head')


def bangles(b, n=3, w=.0030, cuff=False, both=True):
    p = Piece()
    for sd in ('l', 'r') if both else ('l',):
        a, h = b.S[f'lowerarm_{sd}'][0], b.S[f'hand_{sd}'][0]; ax = (h - a) / np.linalg.norm(h - a)
        for i in range(1 if cuff else n):
            c = h - ax * (.034 + .0095 * i + (.014 if cuff else 0)); C, d = b.loop(c, ax, .07, 48, .0036 if not cuff else .0024); m_ = C.mean(0); C = m_ + (C - m_) * .5 + d * np.linalg.norm(C - m_, axis=1).mean() * .5; v, F, uv, N = sweep(C, flat(.0012, .017, .6) if cuff else disc(8) * w * .55, np.broadcast_to(ax, C.shape)); q = v - m_; N = np.where(((N * q).sum(1) < 0)[:, None] & bool(cuff), -N, N); p.add(v, F, uv, N, 0 if cuff else i % 3, b.near(v * 0 + c, 4, (f'lowerarm_{sd}',)))
    return p, {}


def neckline(b, drop=.055, out=.004, k=64, up=.0):
    """A line that lies round the neck and dips in front."""
    n0 = b.S['neck_01'][0]; from mathutils import Vector
    o = []
    for t in np.linspace(0, TAU, k, endpoint=False):
        d = np.array([math.sin(t), 0, math.cos(t)]); f = (1 + math.cos(t)) / 2; y = n0[1] + .030 + up - (drop + .012) * f ** 1.6; c = np.array([0, y, n0[2] + .012]); h, n, _, _ = b.tr.ray_cast(Vector(c + d * .20), Vector(-d), .2); o.append(np.array(h) + np.array(n) * out if h is not None else c + d * .06)
    o = np.array(o)
    for _ in range(3): o = .5 * o + .25 * (np.roll(o, 1, 0) + np.roll(o, -1, 0))
    return o


def along(C, n, closed=True):
    P = np.concatenate([C, C[:1]]) if closed else C; s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = np.linspace(0, s[-1], n, endpoint=not closed); return np.stack([np.interp(t, s, P[:, i]) for i in range(3)], 1), s[-1]


def beads(b, r=.0042, drop=.05, pendant=None):
    p = Piece(); C = neckline(b, drop, r * .9); _, ln = along(C, 2)
    if r > 0:
        P, _ = along(C, int(ln / (r * 2.02)))
        for i, c in enumerate(P): v, F, uv, N = ball(c, r, 9, 6); p.add(v, F, uv, N, 0)
    else: v, F, uv, N = sweep(along(C, 72)[0] + [0, .0012, 0], disc(6) * .0009, [0, 1, 0]); p.add(v, F, uv, N, 1)
    i = C[:, 2].argmax(); c = C[i]
    if pendant == 'sun':
        v, F, uv, N = lathe([(0, .0030), (.0045, .0026), (.0068, .0012), (.0085, .0020), (.0100, .0006), (.0102, -.0004), (0, -.001)], c + [0, -.0125, .002], 24, [0, .22, 1]); p.add(v, F, uv, N, 1)
        for k in range(14): t = k / 14 * TAU; d = np.array([math.cos(t), math.sin(t), -.2 * math.sin(t)]); v, F, uv, N = leaf(c + [0, -.0125, .002] + d * .0095, d, np.array([0, .2, 1.]), .0065, .0030, .0, 4); p.add(v, F, uv, N, 1)
    elif pendant == 'drop': v, F, uv, N = lathe([(0, 0), (.0028, -.004), (.0060, -.011), (.0072, -.0165), (.0060, -.0215), (.003, -.0245), (0, -.0252)], c + [0, -.002, .004], 16); p.add(v, F, uv, N, 2); v, F, uv, N = lathe([(0, .0015), (.0030, 0), (.0034, -.0035), (.0024, -.0044)], c + [0, -.002, .004], 12); p.add(v, F, uv, N, 1)
    elif pendant == 'moon':
        t = np.linspace(.45, TAU - .45, 26); C2 = c + [0, -.0125, .003] + np.stack([.0095 * np.sin(t + math.pi), .0095 * np.cos(t + math.pi) * 1, 0 * t], 1) * [1, 1, 1]; w = np.sin((t - .45) / (TAU - .9) * math.pi) * .0042 + .0004; ang = np.arctan2(C2[:, 1] - c[1] + .0125, C2[:, 0] - c[0]); O = np.stack([np.cos(ang), np.sin(ang), 0 * ang], 1); P = np.stack([C2 - O * w[:, None], C2 + [0, 0, .0022], C2 + O * w[:, None]]); v, F, uv, N = grid(P); p.add(v, F, uv, N, 1)
    elif pendant == 'heart':
        t = np.linspace(0, TAU, 40, endpoint=False); x = 16 * np.sin(t) ** 3; y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t); O = np.stack([x, y, 0 * t], 1) * .00062; q = c + [0, -.0135, .003]; P = np.stack([q + O * k + [0, 0, z] for k, z in ((1, -.0012), (1.02, .0006), (.82, .0030), (.45, .0042), (0, .0045))]); v, F, uv, N = grid(P, True, flip=False); p.add(v, F, uv, N, 1)
    return p, {}


def collar(b, r0=.0, w=.085):
    """The broad collar: rows of beads that lie on the shoulders."""
    p = Piece(); n0 = b.S['neck_01'][0]; from mathutils import Vector; k = 96; rows = []
    base = neckline(b, .030, .003, k, -.004); c = base.mean(0)
    for j in range(9):
        q = j / 8; o = []
        for i in range(k):
            d = base[i] - c; d[1] = 0; l = np.linalg.norm(d); d /= l; x = c + d * (l + w * q); h, n, _, _ = b.tr.ray_cast(Vector([x[0], n0[1] + .14, x[2]]), Vector([0, -1, 0]), .4); o.append([x[0], (h[1] if h is not None and h[1] > n0[1] - .17 else base[i][1] - w * q * .9) + .0055, x[2]])
        rows.append(o)
    P = np.array(rows); P[0] = base
    for _ in range(4): P[1:-1] = .5 * P[1:-1] + .25 * (P[:-2] + P[2:]); P = .5 * P + .25 * (np.roll(P, 1, 1) + np.roll(P, -1, 1))
    v, F, uv, N = grid(P, True, flip=False); N = np.where((N[:, 1:2] < 0), -N, N); uv = np.stack([np.tile(np.arange(k + 1) / k, 9), np.repeat(np.arange(9) / 8, k + 1)], 1); p.add(v, F, uv, N, 0); e = P[-1]; q, _ = along(e, 60)
    for x in q: v, F, uv, N = lathe([(0, .001), (.0020, -.001), (.0034, -.006), (.0030, -.0095), (0, -.0115)], x + [0, .001, 0], 8); p.add(v, F, uv, N, 1)
    return p, {}


def headring(b, tilt=.10, y=.060, k=72, off=.006):
    """The line on which a fillet, a wreath or a crown sits: over the brow, above the ears, round the back."""
    H = b.H; c = np.array([0, b.f.eye_y + y, H.c[2]]); n = np.array([0, 1, tilt]); n = n / np.linalg.norm(n); a, z = np.array([1., 0, 0]), np.cross([1., 0, 0], n); o = []; d = []
    from mathutils import Vector
    for t in np.linspace(0, TAU, k, endpoint=False): q = a * math.sin(t) + z * math.cos(t) * (1 if z[2] > 0 else -1); h, _, _, _ = H.tr.ray_cast(Vector(c + q * .3), Vector(-q), .3); o.append(np.array(h) + q * off); d.append(q)
    o = np.array(o)
    for _ in range(4): o = .5 * o + .25 * (np.roll(o, 1, 0) + np.roll(o, -1, 0))
    return o, np.array(d), n


def fillet(b, w=.013, sun=False, wings=False, y=.060):
    C, d, n = headring(b, y=y); p = Piece(); v, F, uv, N = sweep(C, flat(.0014, w * .5, .8), np.broadcast_to(n, C.shape)); q = v - C.mean(0); N = np.where(((N * q).sum(1) < 0)[:, None] & (np.abs(N @ n) < .5)[:, None], -N, N); p.add(v, F, uv, N, 0); f = C[0]
    if sun:
        v, F, uv, N = lathe([(0, .0036), (.0060, .0030), (.0090, .0010), (.0110, .0020), (.0125, .0004), (0, 0)], f + d[0] * .002, 24, d[0]); p.add(v, F, uv, N, 1)
        for k in range(16): t = k / 16 * TAU; e = np.array([1., 0, 0]) * math.cos(t) + n * math.sin(t); v, F, uv, N = leaf(f + d[0] * .002 + e * .0115, e, d[0], .010 if k % 2 else .006, .0036, 0, 4); p.add(v, F, uv, N, 1)
    if wings:
        for s in (1, -1):
            i = np.argmin(np.abs(C[:, 0] - s * np.abs(C[:, 0]).max()) + np.abs(C[:, 2] - b.H.c[2]) * .3); at = C[i] + d[i] * .003
            for k in range(10): t = k / 9; e = np.array([s * .28, .95 - .62 * t, -.35 - .75 * t]); v, F, uv, N = leaf(at + np.array([0, .004 * (4 - k) * .5, -.0025 * k]), e, d[i], .092 - .05 * abs(t - .3), .019, .2); p.add(v, F, uv, N, 2)
    return p, dict(bone='head', ring=1)


def wreath(b, rows=2, n=34, long=.042, wide=.0165, seed=2, berries=True, flowers=False):
    C, d, nn = headring(b, y=.066, off=.007); p = Piece(); r = R_(seed); v, F, uv, N = sweep(C, disc(6) * .0021, np.broadcast_to(nn, C.shape)); p.add(v, F, uv, N, 1); K = len(C)
    if not flowers:
        for side in (1, -1):
            for i in range(n // 2 + 1):
                t = (i + .15) / (n / 2 + .4) * .5; x = ((side * t) % 1) * K; a = int(x) % K; c = C[a] + (C[(a + 1) % K] - C[a]) * (x % 1); tg = C[(a + side) % K] - C[a]; tg /= np.linalg.norm(tg); tg = -tg                  # leaves point to the brow
                for q in range(rows): u = nn * (1 if q % 2 == 0 else -1); e = tg * .80 + u * (.50 + r.uniform(-.1, .1)) + d[a] * .24; v, F, uv, N = leaf(c + u * .001, e, d[a] + u * .35, long * r.uniform(.85, 1.12), wide * r.uniform(.9, 1.1), .35); p.add(v, F, uv, N, 0)
                if berries and i % 3 == 1: v, F, uv, N = ball(c + d[a] * .005 + nn * r.uniform(-.006, .006), .0034, 8, 6); p.add(v, F, uv, N, 2)
    else:
        for i in range(17):
            x = (i / 17) * K; a = int(x) % K; c = C[a] + d[a] * .004 + nn * r.uniform(-.003, .004); big = r.uniform(.8, 1.15); f0 = d[a] + nn * r.uniform(.0, .5); f0 /= np.linalg.norm(f0); e1, e2 = frame(f0[None]); e1, e2 = e1[0], e2[0]
            for k in range(9 if i % 2 else 6): t = k / (9 if i % 2 else 6) * TAU; e = e1 * math.cos(t) + e2 * math.sin(t) + f0 * .30; v, F, uv, N = leaf(c + f0 * .003, e, f0, (.0125 if i % 2 else .0150) * big, (.0062 if i % 2 else .0115) * big, .3, 4); p.add(v, F, uv, N, 0 if i % 2 else 3)
            v, F, uv, N = ball(c + f0 * .0045, .0040 * big, 9, 6, (1, 1, 1)); p.add(v, F, uv, N, 2)
            for s in (1, -1): e = np.cross(d[a], nn) * s + nn * r.uniform(-.7, .5) + d[a] * .15; v, F, uv, N = leaf(c - f0 * .001, e, d[a], .026, .010, .3); p.add(v, F, uv, N, 1)
    return p, dict(bone='head', ring=1)


def crown(b, n=9, h=.050, ball_=True, rays_=False):
    C, d, nn = headring(b, y=.072, off=.008); p = Piece(); K = len(C); v, F, uv, N = sweep(C, flat(.0016, .0075, .8), np.broadcast_to(nn, C.shape)); q = v - C.mean(0); N = np.where(((N * q).sum(1) < 0)[:, None], -N, N); p.add(v, F, uv, N, 0)
    for i in range(n * 2):
        a = i / (n * 2) * K; k = int(a) % K; c = C[k]; H = h * (1 if i % 2 == 0 else .55); e = nn + d[k] * .16; v, F, uv, N = leaf(c + nn * .006, e, d[k], H, .0165 if not rays_ else .0075, .0, 6); p.add(v, F, uv, N, 0)
        if ball_: v, F, uv, N = ball(c + nn * .006 + e / np.linalg.norm(e) * H, .0036, 9, 6); p.add(v, F, uv, N, 1)
    return p, dict(bone='head', ring=1)


def helmet(b, plume=True):
    """An Attic helmet, open at the face: bowl, brow, neck guard, cheek pieces, and a crest of horsehair."""
    H = b.H; ey = b.f.eye_y; c = H.c + [0, .000, .002]; p = Piece(); K, M = 64, 22; P = np.zeros((M, K, 3)); th = np.linspace(0, TAU, K, endpoint=False)
    for j in range(M):
        for i, t in enumerate(th):
            f = math.cos(t); brow = ey + .042 + .012 * abs(math.sin(t)) ** 3; back = ey - .070; low = brow * (.5 + .5 * f) + back * (.5 - .5 * f) if abs(f) > .35 else np.interp(f, [-.35, .0, .35], [back * .675 + brow * .325, ey + .018, brow * .675 + back * .325]); a0 = math.asin(np.clip((low - c[1]) / .135, -1, 1)); a = math.pi / 2 - (math.pi / 2 - a0) * (j / (M - 1)); r = np.array([.104, .134, .124]); P[j, i] = c + np.array([math.sin(t) * math.cos(a) * r[0], math.sin(a) * r[1], f * math.cos(a) * r[2] - .004]);
            if f < -.2 and j > M - 6: P[j, i, 2] -= .010 * (j - (M - 6)) / 5 * -f;
    v, F, uv, N = grid(P, True, flip=True); q = v - c; N = np.where(((N * q).sum(1) < 0)[:, None], -N, N); p.add(v, F, uv, N, 0); e = P[-1]; v, F, uv, N = sweep(e, disc(8) * .0032, np.broadcast_to([0, 1., 0], e.shape)); p.add(v, F, uv, N, 1)
    fr = np.linspace(-1.05, 1.05, 40); O = np.array([c + [math.sin(t) * .1065, 0, math.cos(t) * .1265 - .002] for t in fr]); O[:, 1] = ey + .058 + .030 * np.clip(1 - (fr / .95) ** 2, 0, 1); v, F, uv, N = sweep(O, disc(6) * .0024, np.broadcast_to([0, 1., 0], O.shape), False); p.add(v, F, uv, N, 1)
    for s in (1, -1):                                                    # the cheek pieces, on hinges
        g = np.zeros((8, 6, 3))
        for j in range(8):
            for i in range(6): y = ey + .022 - j / 7 * .100; w = np.interp(j / 7, [0, .35, .75, 1], [.046, .052, .036, .006]); z = c[2] + .018 + .052 * smooth(np.array(j / 7.), 0, 1) * 1 + (i / 5 - .5) * w; zz = (z - c[2]) / .115; g[j, i] = [s * (.0985 * math.sqrt(max(.05, 1 - min(.93, zz * zz * .9))) - .006 * j / 7 + .004), y, z]
        v, F, uv, N = grid(g); N = np.where((N[:, :1] * s < 0), -N, N); p.add(v, F, uv, N, 0); ed = np.concatenate([g[:, 0], g[-1, 1:-1], g[::-1, -1]]); v, F, uv, N = sweep(ed, disc(6) * .0016, np.broadcast_to([s, 0, 0.], ed.shape), False); p.add(v, F, uv, N, 1)
    if plume:
        t = np.linspace(-.62, 2.55, 34); ar = np.stack([0 * t, np.cos(t) * .139, np.sin(-t) * .130 + 0 * t], 1); C = c + ar; C[:, 2] = c[2] - np.sin(t) * .130; hol = np.stack([0 * t, np.cos(t), -np.sin(t)], 1); v, F, uv, N = sweep(C + hol * .006, flat(.0050, .0075, .5), hol, False); p.add(v, F, uv, N, 1); r = R_(3)
        for k in range(5):
            x = (k - 2) * .0030; hh = np.interp(np.linspace(0, 1, 34), [0, .12, .5, 1], [.030, .058, .066, .075]) * (1 - .06 * abs(k - 2)); P = np.stack([C + hol * .010 + [x, 0, 0], C + hol * (.010 + hh * .55)[:, None] + [x * 1.5, 0, 0], C + hol * (.010 + hh)[:, None] + [x * 1.9, 0, 0] + np.array([0, 0, -.008])]); v, F, uv, N = grid(P); uv = np.stack([np.tile(np.linspace(0, 3.4, 34), 3), np.repeat([.97, .45, .02], 34)], 1); N = np.repeat(np.array([[(k - 2) * .4 + .001, 0, 0]]), len(v), 0) + np.tile(hol, (3, 1)); N /= np.linalg.norm(N, axis=1, keepdims=True); p.add(v, F, uv, N, 2)
    return p, dict(bone='head', covers=1)


def petasos(b, wings=False):
    """The traveller's broad felt hat."""
    H = b.H; c = np.array([0, b.f.eye_y + .070, H.c[2] - .004]); K = 56; th = np.linspace(0, TAU, K, endpoint=False); prof = [(0, .078), (.030, .077), (.058, .069), (.080, .050), (.094, .022), (.099, .004), (.112, -.004), (.140, -.010), (.170, -.012), (.186, -.008), (.187, -.004), (.170, -.007), (.140, -.004), (.112, .001)]; P = np.stack([np.stack([r * np.sin(th) * .96, y + .016 * (r / .187) ** 2 * np.cos(2 * th) - .006 * (r / .187) * np.cos(th), r * np.cos(th) * 1.06], 1) + c for r, y in prof]); P[:, :, 1] -= (P[:, :, 2] - c[2]) * -.10; v, F, uv, N = grid(P, True, flip=True); p = Piece(); q = v - c + [0, .02, 0]; m = np.repeat(np.arange(len(prof)) < 9, K + 1)[:, None]; N = np.where((N[:, 1:2] < 0) & m, -N, N); p.add(v, F, uv, N, 0); C = P[5] + [0, .006, 0]; C = c + (C - c) * [1.02, 1, 1.02]; v, F, uv, N = sweep(C, flat(.0016, .0065, .8), np.broadcast_to([0, 1., 0], C.shape)); q = v - c; N = np.where(((N * q).sum(1) < 0)[:, None] & (np.abs(N[:, 1]) < .5)[:, None], -N, N); p.add(v, F, uv, N, 1)
    if wings:
        for s in (1, -1):
            at = c + [s * .098, .018, .004]; o = np.array([s, .1, 0.])
            for k in range(10): t = k / 9; e = np.array([s * .30, .95 - .60 * t, -.30 - .75 * t]); v, F, uv, N = leaf(at + np.array([0, .002 * (4 - k), -.0025 * k]), e, o, .100 - .05 * abs(t - .3), .020, .2); p.add(v, F, uv, N, 2)
    return p, dict(bone='head', covers=1)


# ---- what a hand can hold: drawn upright, with the grip at 0; the engine puts it in the fist ----
def held(b, kind):
    p = Piece(); A = lambda q, m=0: p.add(q[0], q[1], q[2], q[3], m); up = np.array([0, 1., 0]); m = {}
    if kind == 'spear': A(lathe([(.0001, -1.02), (.006, -.97), (.0105, -.90), (.0110, -.88)], k=12), 1); A(lathe([(.0105, -.89), (.0115, 0), (.0105, .86)], k=14), 0); A(lathe([(.0110, .85), (.0125, .87), (.0100, .93), (.0060, .96)], k=14), 1); g = np.stack([[[-w, y, 0], [0, y, .0045 * (w > .001)], [w, y, 0]] for y, w in ((.94, .004), (.965, .016), (.99, .021), (1.04, .016), (1.10, .007), (1.135, .0003))]); A(grid(g), 1); g2 = g * [1, 1, -1]; q = grid(g2, flip=True); A(q, 1); m = dict(y=1.0, ground=1)
    elif kind in ('kerykeion', 'staff'):
        A(lathe([(.0001, -.62), (.0065, -.615), (.0080, -.59), (.0085, .40), (.0075, .44)], k=14), 0)
        if kind == 'kerykeion':
            for s in (1, -1): t = np.linspace(0, 1, 60); a = t * math.pi * 2.6; C = np.stack([s * np.sin(a) * (.036 - .012 * t), .10 + .30 * t, np.cos(a) * .014 * (1 - .3 * t)], 1); A(sweep(C, disc(8) * .0042, np.broadcast_to([0, .2, 1.], C.shape), False), 1); A(ball(C[-1] + [0, .004, 0], .0070, 10, 7, (1, .8, 1.3)), 1)
            A(ball([0, .452, 0], .0135, 14, 9), 1)
            for s in (1, -1):
                for k in range(8): t = k / 7; A(leaf(np.array([s * .008, .425 - .004 * k, 0]), np.array([s, .72 - .85 * t, 0]), np.array([0, 0, 1.]), .098 - .055 * t, .017, .15), 2)
        else: A(ball([0, .455, 0], .018, 16, 10), 1)
        m = dict(y=.62, ground=1)
    elif kind == 'trident': A(lathe([(.0001, -.98), (.0095, -.97), (.0110, .70), (.0100, .74)], k=14), 0); [A(lathe([(.0075, y), (.0070, y + .05), (.010, y + .055), (.0002, y + .10)], (x, 0, 0), 10), 1) for x, y in ((-.062, .84), (0, .82), (.062, .84))]; t = np.linspace(-1, 1, 26); C = np.stack([t * .062, .745 + .10 * np.abs(t) ** 2.4, 0 * t], 1); A(sweep(C, disc(8) * .0070, np.broadcast_to([0, 0, 1.], C.shape), False), 1); A(lathe([(.0072, .72), (.0072, .84)], k=10), 1); m = dict(y=.97, ground=1)
    elif kind == 'scroll':
        t = np.linspace(0, TAU * 3.2, 70); r = .0085 + .0028 * t / TAU; P = np.stack([np.stack([r * np.cos(t), np.full(70, y), r * np.sin(t)], 1) for y in np.linspace(-.115, .115, 5)]); q = grid(P); A((q[0], q[1], q[2], q[3] * np.sign(((q[3] * q[0] * [1, 0, 1]).sum()))), 0); [A(lathe([(.0001, s * .135), (.0065, s * .134), (.0075, s * .127), (.0045, s * .120), (.0045, 0)][::s], k=12), 1) for s in (1, -1)]; A(lathe([(.0200, -.006), (.0208, 0), (.0200, .006)], k=20), 2); m = dict(y=0)
    elif kind == 'torch': A(lathe([(.0001, -.17), (.0085, -.165), (.0120, .06), (.0150, .13), (.0240, .19), (.0290, .235), (.0250, .240), (.0001, .225)], k=18), 0); A(lathe([(.0165, .125), (.0180, .132), (.0165, .140)], k=18), 1); A(lathe([(.0262, .20), (.0300, .212), (.0290, .224)], k=18), 1); m = dict(y=.0, flame=[0, .27, 0])
    elif kind == 'lyre':
        t = np.linspace(0, 1, 26)
        for s in (1, -1): C = np.stack([s * (.060 + .075 * np.sin(t * math.pi * .78) - .035 * t), -.02 + t * .30, .0 * t], 1); A(sweep(C, disc(10) * .0085, np.broadcast_to([0, 0, 1.], C.shape), False), 0); A(ball(C[-1], .0125, 12, 8), 1)
        y = .245; C = np.stack([np.linspace(-.115, .115, 12), np.full(12, y), 0 * np.arange(12)], 1); A(sweep(C, disc(10) * .0062, np.broadcast_to([0, 0, 1.], C.shape), False), 1); A(ball([0, -.055, 0], 1, 22, 12, (.098, .070, .030)), 0); A(lathe([(0, .0055), (.060, .0045), (.064, .001), (.064, 0)], (0, -.052, .026), 26, (0, 0, 1)), 2)
        for i in range(7): x = (i - 3) * .0125; C = np.stack([[x * .75, -.075, .034], [x, y, .008]]); A(sweep(np.linspace(C[0], C[1], 4), disc(5) * .0007, np.broadcast_to([1., 0, 0], (4, 3)), False), 1)
        m = dict(y=.10, side=1)
    elif kind == 'shield': A(lathe([(0, .052), (.06, .050), (.12, .043), (.17, .032), (.205, .018), (.215, .012), (.243, .012), (.248, .008), (.243, .003), (.21, .002)], k=56, axis=(0, 0, 1)), 0); A(lathe([(.2125, .0135), (.219, .0175), (.2255, .0135)], k=56, axis=(0, 0, 1)), 1); [A(leaf(np.array([math.cos(t) * .052, math.sin(t) * .052, .0515]), np.array([math.cos(t), math.sin(t), -.10]), np.array([0, 0, 1.]), .115 if k % 2 else .070, .024, .05), 1) for k, t in enumerate(np.linspace(0, TAU, 16, endpoint=False))]; A(lathe([(0, .0085), (.020, .0075), (.038, .0030), (.040, 0)], (0, 0, .0505), 28, (0, 0, 1)), 1); m = dict(y=0, arm=1)
    elif kind == 'basket': A(lathe([(0, 0), (.070, .001), (.078, .010), (.094, .060), (.104, .098), (.100, .098), (.088, .058), (.070, .012), (0, .010)], k=34), 0); t = np.linspace(0, math.pi, 24); C = np.stack([.100 * np.cos(t), .096 + .125 * np.sin(t), 0 * t], 1); A(sweep(C, disc(8) * .0052, np.broadcast_to([0, 0, 1.], C.shape), False), 0); r = R_(4); [A(ball([.052 * math.cos(q) * w, .088 + .012 * r.uniform() + (.022 if w < .5 else 0), .052 * math.sin(q) * w], .026 * r.uniform(.85, 1.1), 14, 9), 1 + i % 2) for i, (q, w) in enumerate([(q, 1.05) for q in np.linspace(0, TAU, 7, endpoint=False)] + [(.4, .2), (2.6, .35)])]; m = dict(y=.214, hang=1)
    elif kind == 'wand': A(lathe([(.0001, -.11), (.0050, -.105), (.0042, .20), (.0030, .22)], k=10), 0); q = np.array([[math.cos(t) * r, math.sin(t) * r + .245, z] for i, t in enumerate(np.linspace(math.pi / 2, math.pi / 2 + TAU, 10, endpoint=False)) for r, z in [(.034 if i % 2 == 0 else .0145, 0)]]); P = np.stack([np.repeat([[0, .245, .010]], 10, 0), q, np.repeat([[0, .245, -.010]], 10, 0)]); A(grid(P, True), 1); m = dict(y=0, glow=[0, .245, 0])
    elif kind == 'book': [A((v := ball([0, 0, 0], 1, 4, 3))[0:0] or grid(np.array([[[-.052, y, z], [.052, y, z]] for y in (-.076, .076)]), flip=z < 0), 0) for z in (-.0125, .0125)]; P = [[[-.0535, y, -.0125], [-.0555, y, 0], [-.0535, y, .0125]] for y in (-.076, .076)]; A(grid(np.array(P)), 0); P = np.array([[[x, y, -.0105], [x, y, .0105]] for x, y in ((-.05, .072), (.049, .072), (.049, -.072), (-.05, -.072))]); A(grid(P), 1); m = dict(y=0, side=1)
    return p, dict(hold=m)


THINGS = dict(sandals=lambda b: sandals(b, 0), sandalslaced=lambda b: sandals(b, 4), sandalswing=lambda b: sandals(b, 2, True), girdle=girdle, sash=lambda b: girdle(b, w=.052, out=.0135), girdlelow=lambda b: girdle(b, w=.020, out=.012), pins=pins, hoops=lambda b: ears(b), drops=lambda b: ears(b, 'drop'), studs=lambda b: ears(b, 'stud'), bangles=lambda b: bangles(b), cuff=lambda b: bangles(b, cuff=True), beads=lambda b: beads(b), pearls=lambda b: beads(b, .0036, .035), pendsun=lambda b: beads(b, 0, .075, 'sun'), penddrop=lambda b: beads(b, 0, .070, 'drop'), pendmoon=lambda b: beads(b, 0, .070, 'moon'), pendheart=lambda b: beads(b, 0, .062, 'heart'), collar=collar, fillet=fillet, filletsun=lambda b: fillet(b, sun=True), filletwing=lambda b: fillet(b, wings=True), headband=lambda b: fillet(b, w=.030, y=.078), laurel=wreath, flowers=lambda b: wreath(b, flowers=True), crown=crown, suncrown=lambda b: crown(b, 13, .064, False, True), helmet=helmet, petasos=lambda b: petasos(b), petasoswing=lambda b: petasos(b, True), **{'hold_' + k: (lambda k: lambda b: held(b, k))(k) for k in ('spear', 'kerykeion', 'staff', 'trident', 'scroll', 'torch', 'lyre', 'shield', 'basket', 'wand', 'book')})


def things(f, D, redo=()):
    _b = []; made = []
    def b():
        if not _b: _b.append(Bench(D()))
        return _b[0]
    for k, fn in THINGS.items():
        p = f'{KEEP}/thing_{k}.pkl'
        if not os.path.exists(p) or k in redo or 'all' in redo:
            try: q, meta = fn(b())
            except Exception as e:
                if __name__ != '__main__': raise
                import traceback; print('FAILED', k, repr(e)[:200], traceback.extract_tb(e.__traceback__)[-1].lineno, traceback.extract_tb(e.__traceback__)[-2].lineno); continue
            V, F, uv, N, m = [np.concatenate(a) for a in (q.V, q.F, q.uv, q.N, q.m)]; nb = len(f.B.bones)
            if meta.get('bone') or meta.get('hold') is not None: W = b().bone(meta.get('bone', 'hand_r'), len(V))
            else: W = np.concatenate([w if w is not None else b().near(v, 6) for v, w in zip(q.V, q.W)])
            i, w = four(W); hold = meta.get('hold') is not None; ao = shade(V, N, [tree(V, tris(F))] + ([] if hold else [f.tree]), far=.05, n=36, off=.0008); pickle.dump(dict(V=V, F=F, uv=uv, N=N, m=m, i=i, q=w, ao=ao, meta=meta), open(p, 'wb')); made.append(f'{k} {len(V)}')
        o = pickle.load(open(p, 'rb')); f.put('t_' + k, o['V'], o['F'], o['uv'], i=o['i'], q=o['q'], ao=o['ao'], reg=o['m'][:, None].astype(int), **o['meta']); f.st.put('g_t_' + k + '_n', np.rint(o['N'] * 127))
    if made: print('made:', ', '.join(made), flush=True)


if __name__ == '__main__':
    t = time.time(); f = Folk(Base()); f.body(quick=True); d = Dummy(f); things(f, lambda: d, sys.argv[1:] or ['all']); print(round(time.time() - t), 's')
