"""Mirabilia: the hairdresser. Afro, puffs, coils, braids, locs, twists, cornrows and knots are made here strand by strand; the
straight and waved styles are free models fitted to our heads. Hair sheets hold light in the colour and cover in the alpha."""
import numpy as np, math, os, sys, time, pickle, io, base64
import cv2
from PIL import Image
from make import *
from cloth import *
from cloth import _links, _rest, _apart, _tri

HX = os.environ['MIRABILIA_HUMANS']; R_ = np.random.default_rng


# ---- the sheets ----
def soft(a, sx, sy=0):
    """A blur that runs on over the edges, for sheets that repeat."""
    sy = sy or sx; p = int(max(sx, sy) * 3) + 2; a = np.asarray(a, np.float32); p = min(p, min(a.shape) - 1); return cv2.GaussianBlur(np.pad(a, p, mode='wrap'), (0, 0), sx, sigmaY=sy)[p:-p, p:-p]


def _strokes(paths, size, k=4):
    """Paints strands from back to front: each a line with its own light. paths: (points in 0..1, width in px, light 0..1 per point)."""
    n = size * k; L = np.zeros((n, n), np.float32); A = np.zeros((n, n), np.float32)
    for p, w, l in paths:
        q = (np.asarray(p) * n); l = np.broadcast_to(l, len(q))
        for i in range(len(q) - 1):
            a, b = tuple((q[i] * 16).astype(int).tolist()), tuple((q[i + 1] * 16).astype(int).tolist()); t = max(1, int(round(w * k))); cv2.line(A, a, b, 1., t, cv2.LINE_AA, 4); cv2.line(L, a, b, float(l[i]) * .55, t, cv2.LINE_AA, 4); cv2.line(L, a, b, float(l[i]), max(1, int(round(t * .5))), cv2.LINE_AA, 4)
    f = lambda x: cv2.resize(x, (size, size), interpolation=cv2.INTER_AREA); return f(L), f(A)


def coils(size=512, seed=4):
    """Sixteen little tufts of tight coils."""
    r = R_(seed); P = []
    for c in range(16):
        ox, oy = c % 4, c // 4; items = []
        for s in range(26):
            a = r.uniform(-1.25, 1.25); d = np.array([math.sin(a), -math.cos(a)]); e = np.array([d[1], -d[0]]); L = r.uniform(.50, .92) * (.95 - .22 * abs(a)); rad = r.uniform(.036, .058); turns = L / r.uniform(.048, .066); t = np.linspace(0, 1, int(turns * 13)); ph = r.uniform(0, 6.28); th = t * turns * TAU + ph; grow = np.minimum(1, t * 5) * (1 - .35 * t); w = np.sin(t * 3 + ph) * .035
            p = np.array([.5, .97])[None] + d[None] * (t * L)[:, None] + e[None] * ((np.cos(th) * rad * grow + w)[:, None]) + d[None] * (np.sin(th) * rad * .42)[:, None]; p = np.clip(p, .02, .985); z = np.sin(th); l = .30 + .50 * (z * .5 + .5) + .16 * r.uniform(-1, 1) * 1 + .12 * t; items.append((r.uniform(), (np.stack([(p[:, 0] + ox) / 4, (p[:, 1] + oy) / 4], 1), 1.15, np.clip(l, .08, 1))))
        P += [q for _, q in sorted(items, key=lambda x: x[0])]
    return _strokes(P, size)


def plait(size=512, kind='braid', seed=2):
    """A strand that repeats along its length: three-strand braid, two-strand twist, or a loc. Around it: left to right."""
    n = size; y, x = np.mgrid[0:n, 0:n] / n; r = R_(seed); fine = soft(r.normal(0, 1, (n, n)).astype(np.float32), 1.1); fine /= fine.std()
    if kind == 'braid':
        rep = 8; u = (x * 2) % 1; v = y * rep; s = np.where(u < .5, 1, -1); d = np.abs(u - .5) * 2; f = (v + d * .85 + (s > 0) * .5) % 1; body = np.sin(f * math.pi) ** .55; line = .5 + .5 * np.sin((v * 1.0 - d * 1.35 * 1.0 + (s > 0) * .5) * TAU * 3.0 + fine * .7); L = (.16 + .84 * body) * (.62 + .38 * line) * (.55 + .45 * np.cos((u - .5) * math.pi) ** .5)
    elif kind == 'twist':
        rep = 7; f = (y * rep + x * 2) % 1; body = np.sin(f * math.pi) ** .6; line = .5 + .5 * np.sin((y * rep * .4 - x * 9) * TAU + fine * 1.1); L = (.14 + .86 * body) * (.66 + .34 * line)
    else:
        a = soft(r.normal(0, 1, (n, n)).astype(np.float32), 9, 5); a /= a.std(); line = .5 + .5 * np.sin((y * 11 + x * 3 + a * .16) * TAU); b = .5 + .5 * np.sin((x * 14 + a * .5 + y * 5) * TAU + fine); L = (.40 + .32 * line + .28 * b) * (1 + .16 * a)
    L = np.clip(L * (1 + fine * .07), .03, 1); return L.astype(np.float32), np.ones_like(L, np.float32)


def slick(size=512, seed=6, wisps=False):
    """Combed hair: fine lines along the way it is combed. With wisps: loose waved strands that thin out to a point."""
    n = size; r = R_(seed)
    if not wisps:
        a = r.normal(0, 1, (n // 8, n)).astype(np.float32); a = cv2.resize(soft(a, .9, 2.2), (n, n), interpolation=cv2.INTER_CUBIC); b = soft(r.normal(0, 1, (n, n)).astype(np.float32), 5, 50); L = .52 + .15 * a / a.std() + .13 * b / b.std(); return np.clip(L, .05, 1).astype(np.float32), np.ones((n, n), np.float32)
    P = []
    for c in range(4):
        for s in range(74):
            x0 = r.uniform(.14, .86); e = r.uniform(.62, .985); t = np.linspace(0, 1, 60); ph = r.uniform(0, 6.28) * .25 + c; am = r.uniform(.018, .040); x = x0 + (.5 - x0) * .35 * t ** 1.6 + am * np.sin(t * TAU * r.uniform(1.6, 2.2) + ph) * t ** .6; z = .5 + .5 * np.cos(t * TAU * 1.9 + ph); P.append((r.uniform(), (np.stack([(np.clip(x, .02, .98) + c) / 4, .004 + t * e], 1), r.uniform(1.0, 1.7), np.clip(.30 + .42 * z + r.uniform(-.14, .22), .06, 1))))
    return _strokes([q for _, q in sorted(P, key=lambda x: x[0])], n)


def keep_sheet(st, name, L, A, quality=80):
    im = Image.fromarray(np.rint(np.clip(np.dstack([L, L, L, A]), 0, 1) * 255).astype(np.uint8), 'RGBA'); b = io.BytesIO(); im.save(b, 'WEBP', quality=quality, alpha_quality=80, method=6); st.h.setdefault('sheets', {})[name] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(); return len(b.getvalue()) // 1024


# ---- the head ----
class Head:
    def __init__(s, f):
        s.f = f; s.V, s.T = f.V, f.T; s.N = normals(s.V, s.T); s.scalp = f.P[:, 4]; s.J = f.S['head']; h = s.V[s.scalp > .5]; s.c = np.array([0, h[:, 1].max() - .118, (h[:, 2].min() + h[:, 2].max()) / 2 + .004]); s.tr = tree(s.V, s.T); m = s.scalp[s.T].min(1) > .45; s.ST = s.T[m]; a = s.V[s.ST]; s.area = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1); s.form = None; s.top = h[:, 1].max(); s.idh = f.B.bones.index('head')

    def shape(s): s.form = s.form or Form(s.V, s.T, s.N, .006, .06); return s.form

    def roots(s, n, seed=1, near=None):
        """Places on the scalp, evenly strewn."""
        r = R_(seed); m = n * 12; t = r.choice(len(s.ST), m, p=s.area / s.area.sum()); u, v = r.uniform(0, 1, (2, m)); k = u + v > 1; u[k], v[k] = 1 - u[k], 1 - v[k]; A = s.ST[t]; w = np.stack([1 - u - v, u, v], 1); P = (s.V[A] * w[..., None]).sum(1); N = (s.N[A] * w[..., None]).sum(1); N /= np.linalg.norm(N, axis=1, keepdims=True); pick = [int(r.integers(m))]; d = np.linalg.norm(P - P[pick[0]], axis=1)
        for _ in range(n - 1): i = int(d.argmax()); pick.append(i); d = np.minimum(d, np.linalg.norm(P - P[i], axis=1))
        return P[pick], N[pick]

    def cast(s, d, start=None, far=.4):
        """From the middle of the head outwards to the skin."""
        from mathutils import Vector
        o = np.zeros((len(d), 3)); c = Vector(s.c if start is None else start)
        for i, q in enumerate(d):
            p = Vector(s.c + np.asarray(q) * far); h, n, _, _ = s.tr.ray_cast(p, Vector(-np.asarray(q)), far); o[i] = h if h is not None else s.c + np.asarray(q) * .09
        return o


def frame(N, r=None, up=(0, 1, 0)):
    """Two directions across each N."""
    N = np.atleast_2d(N); u = np.broadcast_to(np.asarray(up, float), N.shape); a = np.cross(u, N); k = np.linalg.norm(a, axis=1) < .15; a[k] = np.cross(N[k], [1, 0, 0]); a /= np.linalg.norm(a, axis=1, keepdims=True); b = np.cross(N, a)
    if r is not None: t = r.uniform(0, TAU, len(N))[:, None]; a, b = a * np.cos(t) + b * np.sin(t), b * np.cos(t) - a * np.sin(t)
    return a, b


class Lock:
    """Pieces of one hairstyle, gathered: corners, faces, sheet places, and the way the hair faces the light."""
    def __init__(s): s.V, s.F, s.uv, s.N, s.ao, s.sheet, s.tan, s.n = [], [], [], [], [], [], [], 0
    def add(s, V, F, uv, N, ao, sheet, tan=None): V = np.asarray(V, float); s.V.append(V); s.F.append(np.asarray(F) + s.n); s.uv.append(uv); s.N.append(N); s.ao.append(np.broadcast_to(ao, len(V)).astype(float)); s.sheet.append(np.full(len(V), sheet, float)); s.tan.append(np.broadcast_to([0, 1, 0], V.shape).astype(float) if tan is None else tan); s.n += len(V)
    def all(s): return [np.concatenate(q) for q in (s.V, s.F, s.uv, s.N, s.ao, s.sheet, s.tan)]


def cards(P, D, size, r, cells=4, wide=1.0, bend=0):
    """Small sheets of hair that stand on P along D. Returns corners, faces, places on the sheet."""
    n = len(P); a, b = frame(D, r); size = np.broadcast_to(size, n)[:, None]; w = a * size * wide * .5; h = D * size; V = np.stack([P - w, P + w, P + w + h, P - w + h], 1).reshape(-1, 3); F = np.arange(n * 4).reshape(n, 4); c = r.integers(0, cells * cells, n); x, y = c % cells, c // cells; fl = r.uniform(size=n) < .5; e = .004; x0 = np.where(fl, x + 1 - e * cells, x + e * cells) / cells; x1 = np.where(fl, x + e * cells, x + 1 - e * cells) / cells; y0 = (y + 1 - e * cells) / cells; y1 = (y + e * cells) / cells; uv = np.stack([np.stack([x0, y0], 1), np.stack([x1, y0], 1), np.stack([x1, y1], 1), np.stack([x0, y1], 1)], 1).reshape(-1, 2); return V, F, uv


def puff(L, c, rad, r, n, size, out=1.0, squash=(1, 1, 1), sheet=0, hull=True, body=None, keep=None, lift=0.0):
    """A cloud of coils round c: rad gives the outline for each direction."""
    d = rays(n) + r.normal(0, .035, (n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); R = rad(d) if callable(rad) else np.full(n, rad); lay = r.uniform(0, 1, n) ** .7; k = .66 + .34 * lay; P = c + d * (R * k)[:, None] * squash; D = d * .72 + r.normal(0, .42, (n, 3)) + np.array([0, lift, 0]); D /= np.linalg.norm(D, axis=1, keepdims=True); sz = size * r.uniform(.8, 1.2, n); P = P - D * sz[:, None] * .45
    if keep is not None: q = keep(P + D * sz[:, None] * .5); P, D, d, R, k, sz = P[q], D[q], d[q], R[q], k[q], sz[q]
    V, F, uv = cards(P, D, sz, r); q = V - c; far = np.linalg.norm(q / squash, axis=1); N = q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9); Rn = np.repeat(R, 4); ao = np.clip(.16 + .84 * ((far / Rn - .50) / .56), .10, 1) ** 1.3; L.add(V, F, uv, N, ao, sheet, np.repeat(D, 4, 0))
    if hull:
        m = rays(420); Rm = (rad(m) if callable(rad) else np.full(len(m), rad)) * .80; from_ = c + m * Rm[:, None] * squash
        if keep is not None: from_ = c + m * (Rm * np.where(keep(c + m * (Rm[:, None] + .012) * squash), 1, .52))[:, None] * squash
        from scipy.spatial import ConvexHull
        t = ConvexHull(m).simplices; t = np.where((np.einsum('ij,ij->i', np.cross(m[t[:, 1]] - m[t[:, 0]], m[t[:, 2]] - m[t[:, 0]]), m[t[:, 0]]) > 0)[:, None], t, t[:, ::-1]); L.add(from_, np.concatenate([t, t[:, 2:]], 1), np.stack([m[:, 0] * .5 + .5, m[:, 1] * .5 + .5], 1), m, .16, 9)


def tubes(L, C, rad, sheet, sides=6, rep=.055, ao=None, flat=1.0, normal=None, tip=.55, turn=0.0, ends=True):
    """Round strands along the lines C (n, m, 3). rep: how long one repeat of the sheet is, in metres."""
    n, m = C.shape[:2]; T = np.gradient(C, axis=1); T /= np.maximum(np.linalg.norm(T, axis=2, keepdims=True), 1e-9); A = np.zeros_like(C); a = normal if normal is not None else np.cross(T[:, 0], [0.31, .2, .93]); a = a - (a * T[:, 0]).sum(1, keepdims=True) * T[:, 0]; a /= np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-9)
    for j in range(m): a = a - (a * T[:, j]).sum(1, keepdims=True) * T[:, j]; a = a / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-9); A[:, j] = a
    B = np.cross(T, A); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C.mean(0) if n < 3 else C[0], axis=0), axis=1))]); ln = np.concatenate([np.zeros((n, 1)), np.cumsum(np.linalg.norm(np.diff(C, axis=1), axis=2), 1)], 1); rr = np.broadcast_to(np.asarray(rad, float), (n, m)).copy()
    if ends: rr[:, -1] *= .25; rr[:, -2] *= tip ** .3
    th = np.linspace(0, TAU, sides + 1); c, z = np.cos(th), np.sin(th); O = A[:, :, None] * c[None, None, :, None] * flat + B[:, :, None] * z[None, None, :, None]; V = C[:, :, None] + O * rr[:, :, None, None]; N = A[:, :, None] * c[None, None, :, None] / flat + B[:, :, None] * z[None, None, :, None]; N /= np.linalg.norm(N, axis=-1, keepdims=True); uv = np.stack([np.broadcast_to(np.arange(sides + 1) / sides, (n, m, sides + 1)), np.broadcast_to((ln / rep / 8)[..., None], (n, m, sides + 1))], -1); k = sides + 1; j, i = np.meshgrid(np.arange(m - 1), np.arange(sides), indexing='ij'); f = np.stack([j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i], -1).reshape(-1, 4); F = (f[None] + (np.arange(n) * m * k)[:, None, None]).reshape(-1, 4)
    a = np.ones((n, m)) if ao is None else np.broadcast_to(ao, (n, m)); L.add(V.reshape(-1, 3), F, uv.reshape(-1, 2), N.reshape(-1, 3), np.repeat(a.reshape(-1), k), sheet, np.repeat(T.reshape(-1, 3), k, 0))


def fall(form, C, rad, steps=170, sub=5, pull=None, stiff=.10, hold=2, mu=.30, apart=None):
    """Strands that hang: they keep their length, lie on the head and the shoulders, and make room for each other."""
    n, m = C.shape[:2]; g = np.arange(n * m).reshape(n, m); P = C.reshape(-1, 3).copy(); O = P.copy(); seg = np.linalg.norm(np.diff(C, axis=1), axis=2); A = np.concatenate([g[:, :-1].reshape(-1), g[:, :-2].reshape(-1)]); B = np.concatenate([g[:, 1:].reshape(-1), g[:, 2:].reshape(-1)]); R = np.concatenate([seg.reshape(-1), (seg[:, :-1] + seg[:, 1:]).reshape(-1)]); K = np.concatenate([np.ones(seg.size), np.full(n * (m - 2), stiff)]); W = np.ones(n * m); W[g[:, :hold].reshape(-1)] = 0; ids = np.stack(np.meshgrid(np.arange(n) * 9, np.arange(m), indexing='ij'), -1).reshape(-1, 2); th = np.full(n * m, rad * 1.02); dt = 1 / 60 / sub
    for t in range(steps):
        for _ in range(sub):
            v = (P - O) * .990; l = np.linalg.norm(v, axis=1, keepdims=True); v *= np.minimum(1, .010 / np.maximum(l, 1e-9)); O[:] = P; P += v * W[:, None]; P[:, 1] -= 9.8 * dt * dt * W
            if pull is not None and t < steps * .6: P += pull(P, g) * dt * dt * W[:, None]
            _links(P, A, B, R, K, W); _links(P, A[::-1], B[::-1], R[::-1], K[::-1], W)
            if apart: _apart(P, W, ids, apart, 4)
            _rest(P, O, W, form.D, form.lo, form.c, th, mu, -1.)
    return P.reshape(n, m, 3)


# ---- the styles ----
def scalpcap(H, L, off, sheet, uvf, ao=.75, cut=.42):
    """The combed hair that lies on the head itself."""
    V, T, N = H.V, H.T, H.N; m = H.scalp > cut; t = T[m[T].all(1)]; u = np.unique(t); k = -np.ones(len(V), int); k[u] = np.arange(len(u)); e = smooth(H.scalp[u], cut, .95); L.add(V[u] + N[u] * (off * e[:, None] + .0006), np.concatenate([k[t], k[t][:, 2:]], 1), uvf(V[u]), N[u], ao * (.7 + .3 * e), sheet)


def outline(H, rad, front=.0, low=-.62, lowr=.75):
    """How far an afro reaches in each direction: full above, drawn in at the nape and off the face."""
    def f(d): y, z = d[:, 1], d[:, 2]; r = rad * (1 + .05 * y); r = r * (1 - .20 * smooth(z, .35, 1.0) * smooth(-y, -.55, .10)); return r * (1 - (1 - lowr) * smooth(-y, .15, .75))
    return f


def off_face(H, brow=.0):
    J = H.f.S['head']; ey = H.f.eye_y
    def keep(p): x, y, z = p[:, 0], p[:, 1] - ey, p[:, 2] - H.c[2]; face = (z > .040 + .035 * smooth(np.abs(x), .05, .09)) & (y < .052 + brow - .012 * (np.abs(x) / .07) ** 2) ; neck = (y < -.085) | ((y < -.045) & (z > -.01)); return ~(face | neck)
    return keep


def afro(H, rad=.172, n=3000, size=.036, seed=1, brow=.004):
    L = Lock(); r = R_(seed); puff(L, H.c + [0, .008, -.010], outline(H, rad), r, n, size, keep=off_face(H, brow)); P, N = H.roots(420, seed); D = N + r.normal(0, .3, N.shape); D /= np.linalg.norm(D, axis=1, keepdims=True); V, F, uv = cards(P, D, .026, r); L.add(V, F, uv, np.repeat(N, 4, 0), np.tile([.25, .25, .8, .8], len(P)), 0, np.repeat(D, 4, 0)); return L, .35


def coilcap(H, size=.022, n=2600, thick=.012, seed=3, top=None):
    """Short natural hair that follows the head."""
    L = Lock(); r = R_(seed); P, N = H.roots(n, seed); h = np.ones(n) if top is None else top(P); D = N + r.normal(0, .38, N.shape); D /= np.linalg.norm(D, axis=1, keepdims=True); q = h > .12; P, N, D, h = P[q], N[q], D[q], h[q]; lay = r.uniform(.0, 1, len(P)) * thick * h; V, F, uv = cards(P + N * (lay - .002)[:, None], D, size * np.sqrt(h) * r.uniform(.8, 1.2, len(P)), r); a = np.repeat(np.clip(.25 + .75 * lay / max(thick, 1e-6), .2, 1), 4) * np.tile([.5, .5, 1, 1], len(P)); L.add(V, F, uv, np.repeat(N, 4, 0), a, 0, np.repeat(D, 4, 0)); return L, 1.0


def puffs(H, seed=5):
    L = Lock(); r = R_(seed); at = [H.cast(np.array([[s * .60, .74, -.28]]) / np.linalg.norm([.60, .74, .28]))[0] for s in (1, -1)]
    def uvf(V): s = (V[:, 0] < 0).astype(int); c = np.array(at)[s]; d = V - c; return np.stack([np.arctan2(d[:, 2], d[:, 1]) / TAU * 5, np.linalg.norm(d, axis=1) * 3], 1)
    scalpcap(H, L, .004, 4, uvf, .8)
    for c, s in zip(at, (1, -1)): d = np.array([s * .60, .74, -.28]); puff(L, c + d * .058, .074, r, 900, .031)
    return L, 1.0


def topknot(H, seed=6, rad=.082):
    """One high puff."""
    L = Lock(); r = R_(seed); d = np.array([0, .86, -.50]); d /= np.linalg.norm(d); c = H.cast(d[None])[0]
    def uvf(V): q = V - c; a, b = frame(d); return np.stack([np.arctan2(q @ a[0], q @ b[0]) / TAU * 10, np.linalg.norm(q, axis=1) * 3], 1)
    scalpcap(H, L, .004, 4, uvf, .8); puff(L, c + d * .066, rad, r, 1300, .034); return L, 1.0


def hanging(H, n, rad, length, sheet, rep, seed, seg=.017, sides=6, spread=.35, vary=.05, face=True, lift=.6, steps=170, stiff=.10):
    """Strands from all over the head that fall round it: box braids, twists, locs."""
    r = R_(seed); P, N = H.roots(n, seed); m = int(length / seg) + 1; ln = length * (1 + r.uniform(-vary, vary, n)); s = np.linspace(0, 1, m); D = N.copy(); x = P[:, 0]; z = P[:, 2] - H.c[2]; fr = smooth(z, .0, .07); side = np.where(np.abs(x) < .006, np.where(r.uniform(size=n) < .5, 1, -1), np.sign(x)); D = D * lift + np.stack([side * (.55 + .35 * fr), .10 + 0 * x, -.55 * fr - .10], 1); D /= np.linalg.norm(D, axis=1, keepdims=True); up = np.zeros((n, m, 3)); g = np.minimum(1, s * m / 4)[None, :, None]; dirn = N[:, None] * (1 - g) + D[:, None] * g; dirn = dirn / np.linalg.norm(dirn, axis=2, keepdims=True); st = (ln / (m - 1))[:, None, None]; C = P[:, None] + np.cumsum(np.concatenate([np.zeros((n, 1, 3)), dirn[:, 1:]], 1), 1) * st + N[:, None] * rad * .6; ey = H.f.eye_y
    def pull(Q, g_): q = Q; f = np.zeros_like(q); y, zz = q[:, 1] - ey, q[:, 2] - H.c[2]; a = (zz > .02) & (np.abs(q[:, 0]) < .098) & (y < .06) & (y > -.17); f[a, 0] = np.sign(q[a, 0] + 1e-6) * 11; f[a, 2] = -5; f[:, 2] -= 1.4 * (y < -.02); return f
    C = fall(H.shape(), C, rad, steps, 5, pull if face else None, stiff, 2, .30, rad * 1.95); L = Lock(); d = np.linalg.norm((C - H.c) * [1, .8, 1], axis=2); lay = H.shape().at(C.reshape(-1, 3)).reshape(n, m); ao = np.clip(.42 + lay / (rad * 5), .35, 1) * np.clip(.45 + s * 6, 0, 1)[None]; tubes(L, C, rad, sheet, sides, rep, ao); return L, 1.0


def cornrows(H, n=11, rad=.0052, seed=1, tail=.0):
    """Close to the head from the brow to the nape, with the parting showing between."""
    L = Lock(); A = np.radians(np.linspace(-78, 78, n)); m = 46; C = []
    for a in A:
        ax = np.array([math.sin(a), math.cos(a), 0]); t0, t1 = math.radians(64 - 10 * abs(math.sin(a))), math.radians(-52 + 20 * abs(math.sin(a))); t = np.linspace(t0, t1, m); d = np.stack([ax * math.cos(q) + np.array([0, 0, 1]) * math.sin(q) for q in t]); d = d / np.linalg.norm(d, axis=1, keepdims=True); p = H.cast(d); C.append(p)
    C = np.array(C); C[:, 1:-1] = C[:, 1:-1] * .5 + (C[:, :-2] + C[:, 2:]) * .25; from_ = C - H.c; N = from_ / np.linalg.norm(from_, axis=2, keepdims=True); C = C + N * rad * .55; tubes(L, C, rad, 1, 7, .036, .95, normal=N[:, 0], ends=False); return L, .62


def knots(H, seed=2, n=13):
    """Bantu knots: the hair parted into fields, each wound on itself."""
    L = Lock(); P, N = H.roots(n, seed);
    for p, nn in zip(P, N):
        a, b = frame(nn); a, b = a[0], b[0]; t = np.linspace(0, 1, 58); th = t * TAU * 3.6; q = .0265 * (1 - t) ** .75 + .0045; h = .004 + .034 * t; C = p + (a * np.cos(th)[:, None] + b * np.sin(th)[:, None]) * q[:, None] + nn * h[:, None]; tubes(L, C[None], (.0088 * (1 - .35 * t))[None], 2, 7, .040, (.55 + .45 * t)[None])
    def uvf(V): d = np.linalg.norm(V[:, None] - P[None], axis=2); i = d.argmin(1); q = V - P[i]; a, b = frame(N[i]); return np.stack([np.arctan2((q * a).sum(1), (q * b).sum(1)) / TAU * 4, d.min(1) * 3], 1)
    scalpcap(H, L, .0025, 4, uvf, .7); return L, 1.0


def beard(H, seed=1, long=.035, n=900, wide=.55, down=.9, cut=.5):
    """Waved strands along the jaw and the lip."""
    f = H.f; b = f.P[:, 7]; m = b[H.T].min(1) > cut * .6; T = H.T[m]; a = H.V[T]; ar = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1); r = R_(seed); t = r.choice(len(T), n, p=ar / ar.sum()); u, v = r.uniform(0, 1, (2, n)); k = u + v > 1; u[k], v[k] = 1 - u[k], 1 - v[k]; w = np.stack([1 - u - v, u, v], 1); P = (H.V[T[t]] * w[..., None]).sum(1); N = (H.N[T[t]] * w[..., None]).sum(1); N /= np.linalg.norm(N, axis=1, keepdims=True); ey = f.eye_y; lip = (P[:, 1] > ey - .083) & (np.abs(P[:, 0]) < .032); chin = smooth(-(P[:, 1] - ey), .085, .125) * smooth(-np.abs(P[:, 0]), -.075, -.02); ln = np.where(lip, .020, long * (.42 + .58 * chin)) * r.uniform(.8, 1.15, n); D = N * .55 + np.stack([np.where(lip, np.sign(P[:, 0]) * .9, 0), np.full(n, -down), np.full(n, .05)], 1) + r.normal(0, .16, (n, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); L = Lock(); s = 4; c = r.integers(0, 4, n); V = []; wv = np.cross(D, N); wv /= np.maximum(np.linalg.norm(wv, axis=1, keepdims=True), 1e-9)
    for j in range(s):
        q = j / (s - 1); d = D * (1 - q * .45) + np.array([0, -1, .02]) * q * .45; c0 = P - N * .0015 + d * (ln * q)[:, None] + N * (.006 * math.sin(q * math.pi))[None] if False else P - N * .0015 + d * (ln * q)[:, None] + N * (.006 * math.sin(q * math.pi)); hw = np.maximum(.008, ln * wide * .5)[:, None] * (1 - .25 * q); V += [c0 - wv * hw, c0 + wv * hw]
    V = np.stack(V, 1); k = s * 2; F = np.concatenate([np.stack([np.arange(n) * k + 2 * j, np.arange(n) * k + 2 * j + 1, np.arange(n) * k + 2 * j + 3, np.arange(n) * k + 2 * j + 2], 1) for j in range(s - 1)]); uv = np.stack([np.stack([(c + e) / 4, np.full(n, .02 + .96 * j / (s - 1))], 1) for j in range(s) for e in (.03, .97)], 1).reshape(-1, 2); NN = np.repeat(N, k, 0); ao = np.tile(np.repeat(np.linspace(.45, 1, s), 2), n); L.add(V.reshape(-1, 3), F, uv, NN, ao, 5, np.repeat(D, k, 0)); return L, 0


# ---- the free models ----
BOUGHT = dict(long=('sys/hair/long01/long01', 'MakeHuman team', 'CC0'), pony=('sys/hair/ponytail01/ponytail01', 'MakeHuman team', 'CC0'), pixie=('sys/hair/short03/short03', 'MakeHuman team', 'CC0'), short=('sys/hair/short02/short02', 'MakeHuman team', 'CC0'), crop=('sys/hair/short04/short04', 'MakeHuman team', 'CC0'), plait=('sys/hair/braid01/braid01', 'MakeHuman team', 'CC0'),
    wavy=('elvs_hazel_hair', 'Elvaerwyn', 'CC BY'), bob=('elvs_short_daisy_hair', 'Elvaerwyn', 'CC BY'), curls=('punkduck_alpha7_curly2', 'punkduck', 'CC BY'), flow=('punkduck_alpha7_long2', 'punkduck', 'CC BY'), bun=('rehmanpolanski_hair_bun_brown', 'Rehman Polanski', 'CC BY'), crown=('elvs_reverse_french_braid_bun', 'Elvaerwyn', 'CC BY'))


def find(name):
    import glob
    if name.startswith('sys/'): return os.path.join(HX, name + '.mhclo')
    c = [p for p in glob.glob(os.path.join(HX, '*', '*', name, '*.mhclo')) + glob.glob(os.path.join(HX, '*', '*', '*', name, '*.mhclo'))]; return sorted(c, key=len)[0]


def bought(H, key):
    """A free model, laid on our head, with its sheet turned to light and cover."""
    f = H.f; p = find(BOUGHT[key][0]); c = mhclo(p); v, t, F, ft, g, gn = readobj(c['obj']); V = worn(c, f.ref); k = {}; F2 = np.array([[-1 if a < 0 else k.setdefault((a, b), len(k)) for a, b in zip(r, r2)] for r, r2 in zip(F, ft)]); K = np.array(list(k)); V = V[K[:, 0]]; uv = t[K[:, 1]].copy(); d = os.path.dirname(p); tex = None
    mt = os.path.join(d, c['mat'] or '-')
    for l in open(mt, errors='replace') if os.path.exists(mt) else []:
        if l.startswith('diffuseTexture'): tex = os.path.join(d, l.split(None, 1)[1].strip())
    im = np.asarray(Image.open(tex).convert('RGBA').resize((512, 512), Image.LANCZOS)).astype(np.float32) / 255; l = im[..., :3] @ [.3, .55, .15]; a = im[..., 3]; m = a > .3; lo, hi = np.percentile(l[m], [3, 97]); l = np.clip((l - lo) / (hi - lo + 1e-6), 0, 1) ** .9 * .86 + .08
    b = cv2.GaussianBlur(l * m, (0, 0), 3) / np.maximum(cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3), 1e-3); l = np.where(m, l, b); F3 = np.where(F2 < 0, F2[:, 2:3] if F2.shape[1] > 3 else F2, F2); uv[:, 1] = 1 - uv[:, 1]; return V, F3, uv, l, a


def off_scalp(H, V, e=.0025):
    """Nothing of the hair may sink into the head."""
    F = H.shape(); d = F.at(V); g = np.stack([F.at(V + q) - F.at(V - q) for q in np.eye(3) * .004], 1); g /= np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-9); return V + g * np.clip(e - d, 0, .02)[:, None]


SWAY = dict(braids=1, locs=1, twists=0, long=1, wavy=1, curls=1, flow=1, pony=0, plait=0)
STYLES = dict(afro=lambda H: afro(H), halo=lambda H: afro(H, .215, 3600, .042, 4), coils=lambda H: coilcap(H, .030, 2300, .026), fade=lambda H: coilcap(H, .013, 2300, .006, 4, lambda P: smooth(P[:, 1], H.c[1] - .01, H.c[1] + .055)), puffs=puffs, topknot=topknot, braids=lambda H: hanging(H, 104, .0046, .50, 1, .040, 3), locs=lambda H: hanging(H, 66, .0068, .40, 3, .060, 5, stiff=.16), twists=lambda H: hanging(H, 112, .0058, .235, 2, .034, 7, stiff=.2), rows=cornrows, knotted=knots, beard=lambda H: beard(H), beardlong=lambda H: beard(H, 2, .105, 1000, .30), beardshort=lambda H: beard(H, 3, .013, 1100, 1.1, .5))


def hairs(f, redo=()):
    _h = []
    def H():
        if not _h: _h.append(Head(f))
        return _h[0]
    B = f.B; nb = len(B.bones); head = B.bones.index('head'); kb = {}
    for i, (n, (L, A)) in enumerate(dict(coil=coils(), braid=plait(), twist=plait(kind='twist'), loc=plait(kind='loc'), slick=slick(), wisp=slick(wisps=True)).items()): kb[n] = keep_sheet(f.st, n, L, A)
    for k in list(STYLES) + list(BOUGHT):
        p = f'{KEEP}/hair_{k}.pkl'
        if not os.path.exists(p) or k in redo or 'all' in redo:
            t = time.time(); h = H()
            if k in STYLES: L, sc = STYLES[k](h); V, F, uv, N, ao, sheet, tan = L.all(); o = dict(V=V, F=F, uv=uv, N=N, ao=ao, sheet=sheet, tan=tan, scalp=sc)
            else:
                V, F, uv, l, a = bought(h, k); V = off_scalp(h, V); T = tris(np.where(F[:, 3:] == F[:, 2:3], F[:, :1], F)) if F.shape[1] == 4 else F; N = normals(V, T); q = V - (h.c + [0, -.03, -.01]); N = np.where((N * q).sum(1, keepdims=True) < 0, -N, N); ao = shade(V, N, [tree(V, T), h.tr], far=.07, n=48); ao = np.clip(ao * 1.25, .1, 1); d = h.shape().at(V); ao *= np.clip(.45 + d / .02, 0, 1); o = dict(V=V, F=F if F.shape[1] == 4 else np.concatenate([F, F[:, 2:]], 1), uv=uv, N=N, ao=ao, sheet=np.full(len(V), 8.), tan=None, scalp=.8, l=l, a=a)
            y = o['V'][:, 1]; W = np.zeros((len(y), nb + 2 + HOOPS * 3)); W[:, head] = 1; sway = None
            if SWAY.get(k) and y.min() < 1.40:
                e = y.min() + .02; y0 = f.eye_y - .085; ys = (y0, y0 - (y0 - e) * .36, y0 - (y0 - e) * .70, e); mid = (0, h.c[2] - .01); th = np.arctan2(o['V'][:, 0] - mid[0], o['V'][:, 2] - mid[1]) % TAU; a, b, t2, S = hoops(y, th, ys); W[:, head] = S[:, 0]
                for j in range(3): q = S[:, j + 1]; np.add.at(W, (np.arange(len(y)), nb + 2 + a * 3 + j), q * (1 - t2)); np.add.at(W, (np.arange(len(y)), nb + 2 + b * 3 + j), q * t2)
                R = []
                for yy in ys:
                    q = np.abs(y - yy) < .04; r = []
                    for g in range(HOOPS): m = q & (np.abs((th - g * TAU / HOOPS + math.pi) % TAU - math.pi) < .4); r.append(round(float(np.hypot(o['V'][m, 0] - mid[0], o['V'][m, 2] - mid[1]).mean()) if m.any() else .10, 3))
                    R.append(r)
                sway = dict(y=[round(float(q), 3) for q in ys], mid=[float(q) for q in mid], r=R)
            o['i'], o['q'] = four(W); o['sway'] = sway; pickle.dump(o, open(p, 'wb')); print(f'{k}: {len(V)} corners, {len(F)} faces, {time.time() - t:.0f} s', flush=True)
        o = pickle.load(open(p, 'rb'))
        if o.get('l') is not None: kb[k] = keep_sheet(f.st, k, o['l'], o['a'], 76)
        f.put('h_' + k, o['V'], o['F'], o['uv'], i=o['i'], q=o['q'], ao=o['ao'], reg=o['sheet'][:, None].astype(int), scalp=o['scalp'], **({'sway': o['sway']} if o['sway'] else {}), **({'by': BOUGHT[k][1], 'terms': BOUGHT[k][2]} if k in BOUGHT else {})); f.st.put('g_h_' + k + '_n', np.rint(o['N'] * 127))
    print('sheets KB', kb)


from garments import hoops, HOOPS, TAU
if __name__ == '__main__':
    t = time.time(); f = Folk(Base()); f.body(quick=True); hairs(f, sys.argv[1:]); print(round(time.time() - t), 's')
