"""Mirabilia: the clothes. Each is cut and hung by cloth.py on the standing figure, then given its bones, its shade and its hems."""
import numpy as np, math, os, sys, time
from make import *
from cloth import *

ARMS = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb'); HOOPS = 8


class Dummy:
    """The figure standing to be dressed: with her arms, and without them for cloth that hangs beside them."""
    def __init__(s, f):
        s.f = f; B = f.B; s.M = standing(B, f.S); W = B.W[:f.n]; V = skin(s.M, W, f.V); s.low = V[:, 1].min(); s.V = V - [0, s.low, 0]; s.N = normals(s.V, f.T); s.J = {b: np.array([s.M[i, :, :3] @ q + s.M[i, :, 3] for q in f.S[b]]) - [0, s.low, 0] for i, b in enumerate(B.bones)}
        a = W[:, [i for i, b in enumerate(B.bones) if b.startswith(ARMS)]].sum(1); s.arm = a; out = np.abs(s.V[:, 0]) > np.abs(s.J['upperarm_l'][0][0]) + .035; keep = ~((a > .6) & ((s.V[:, 1] < s.J['upperarm_l'][0][1] - .055) | out)); T = f.T[keep[f.T].all(1)]; u = np.unique(T); m = -np.ones(f.n, int); m[u] = np.arange(len(u)); s.torso = Form(s.V[u], m[T], s.N[u]); s.whole = None; s.calm = a[u] < .5
        s.tree = tree(s.V, f.T)

    def full(s): s.whole = s.whole or Form(s.V, s.f.T, s.N); return s.whole

    def top(s, x, z=0.0): q = (np.abs(s.V[:, 0] - x) < .012) & (np.abs(s.V[:, 2] - z) < .03); return s.V[np.where(q)[0][s.V[q, 1].argmax()]]


def ramp(x, *pts): p = np.array(pts, float); t = np.interp(x, p[:, 0], p[:, 1]); return t


def relax(P, closed, n=1, k=.5):
    """A light ironing: only what is finer than a fold goes."""
    for _ in range(n):
        q = P.copy(); q[1:-1] += (P[:-2] + P[2:]) * k / 2 - P[1:-1] * k
        if closed: q += (np.roll(P, 1, 1) + np.roll(P, -1, 1)) * k / 2 - P * k
        else: q[:, 1:-1] += (P[:, :-2] + P[:, 2:]) * k / 2 - P[:, 1:-1] * k
        P = q
    return P


def hoops(y, th, ys):
    """Which hoops of the skirt a corner hangs from: between two of the eight uprights, and between two of their joints."""
    c = (th / TAU * HOOPS) % HOOPS; a = np.floor(c).astype(int); t = c - a; t = t * t * (3 - 2 * t); b = (a + 1) % HOOPS; n = len(y); S = np.zeros((n, 4)); m = .05 * (ys[0] - ys[-1]) + .012          # shares of: hips, first, second, third joint
    s1, s2, s3 = [1 / (1 + np.exp((y - q) / m * 1.6)) for q in (ys[0], ys[1], ys[2])]; S[:, 0] = 1 - s1; S[:, 1] = s1 * (1 - s2); S[:, 2] = s1 * s2 * (1 - s3); S[:, 3] = s1 * s2 * s3; return a, b, t, S


def finish(D, name, P, U, L, closed=True, sway=None, trunk=True, neck=None, rows=None, hems=(True, True), hem_e=None, sleeve=False, pose=True, cover=True, meta={}):
    """From fallen cloth to a garment: fewer rows, turned hems, bones, shade. P (nv, nu, 3) in the dressing pose."""
    t0 = time.time(); f, B = D.f, D.f.B; nv, nu = P.shape[:2]; U = np.broadcast_to(U, (nv, nu)); L = np.broadcast_to(np.asarray(L).reshape(nv, -1), (nv, nu)); P = relax(P, closed, 1, .35)
    if rows is not None: P, U, L = P[rows], U[rows], L[rows]; nv = len(rows); hem_e = hem_e[rows] if hem_e is not None and np.ndim(hem_e) == 2 else hem_e
    E = np.broadcast_to(hem_e, (nv, nu)) if hem_e is not None else L[-1] - L; band = np.zeros((nv, nu))
    if neck is not None: q = L < neck; E = np.where(q, L, E); band = np.where(q, 1., 0.)
    if closed: P = np.concatenate([P, P[:, :1]], 1); k = U[:, -1:] * 2 - U[:, -2:-1]; U = np.concatenate([U, k], 1); L, E, band = [np.concatenate([q, q[:, :1]], 1) for q in (L, E, band)]; nu += 1
    F = quads(nv, nu, False); n0 = normals(P.reshape(-1, 3), tris(F))
    if closed: G = np.arange(nv * nu).reshape(nv, nu); m = n0[G[:, 0]] + n0[G[:, -1]]; m /= np.maximum(np.linalg.norm(m, axis=1, keepdims=True), 1e-9); n0[G[:, 0]] = m; n0[G[:, -1]] = m
    n1 = n0.reshape(nv, nu, 3); out = np.sign(((P - P.mean((0, 1))) * n1).sum(-1).mean()); n1 = n1 * out; F = F if out > 0 else F[:, ::-1]
    def turn(i, j, up):                                                  # the hem turned in: a rounded edge with cloth behind it
        a = P[i] - n1[i] * .0022; d = P[j] - P[i]; d = d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); return [a + d * .0006, a + d * .014 - n1[i] * .0015]
    parts, Us, Ls, Es, Bs = [P], [U], [L], [E], [band]
    if hems[1]: a, b = turn(-1, -2, 1); parts += [a[None], b[None]]; Us += [U[-1:], U[-1:]]; Ls += [L[-1:], L[-1:]]; Es += [np.full((1, nu), 9.)] * 2; Bs += [band[-1:]] * 2
    if hems[0]: a, b = turn(0, 1, 0); parts = [b[None], a[None]] + parts; Us = [U[:1], U[:1]] + Us; Ls = [L[:1], L[:1]] + Ls; Es = [np.full((1, nu), 9.)] * 2 + Es; Bs = [band[:1]] * 2 + Bs
    P, U, L, E, band = [np.concatenate(q) for q in (parts, Us, Ls, Es, Bs)]; nv = len(P); F = quads(nv, nu, False); F = F if out > 0 else F[:, ::-1]; V = P.reshape(-1, 3); T = tris(F); N = normals(V, T)
    # bones: from the body beneath, evened out along the cloth
    W0 = B.W[:f.n].copy(); arm = [i for i, b in enumerate(B.bones) if b.startswith(ARMS)]; fore = [i for i in arm if not B.bones[i].startswith('upperarm')]; use = np.arange(f.n)
    if not sleeve: use = np.where(D.arm < .75)[0]; W0[:, fore] = 0
    W0 = W0 / np.maximum(W0.sum(1, keepdims=True), 1e-9); d, i = cKDTree(D.V[use]).query(V, k=10); w = 1 / (d + .012) ** 2; w /= w.sum(1, keepdims=True); W = np.einsum('nk,nkb->nb', w, W0[use][i]); g = W.reshape(nv, nu, -1)
    for _ in range(14):
        q = g.copy(); q[1:-1] = .5 * g[1:-1] + .25 * (g[:-2] + g[2:]); g = q; q = g.copy(); q[:, 1:-1] = .5 * g[:, 1:-1] + .25 * (g[:, :-2] + g[:, 2:])
        if closed: e = .5 * g[:, 0] + .25 * (g[:, 1] + g[:, -2]); q[:, 0] = e; q[:, -1] = e
        g = q
    W = g.reshape(nv * nu, -1); nb = len(B.bones); swayed = {}
    if sway:
        ys, mid = sway['y'], np.array(sway.get('mid', (0, .02))); th = np.arctan2(V[:, 0] - mid[0], V[:, 2] - mid[1]) % TAU; a, b, t, S = hoops(V[:, 1], th, ys); pel = B.bones.index('pelvis'); full = np.zeros((len(V), nb + 2 + HOOPS * 3)); legs = [B.bones.index(q) for q in ('thigh_l', 'thigh_r', 'calf_l', 'calf_r', 'foot_l', 'foot_r', 'ball_l', 'ball_r')]; W[:, pel] += W[:, legs].sum(1); W[:, legs] = 0; full[:, :nb] = W * S[:, :1]
        for j in range(3):
            k = S[:, j + 1]; np.add.at(full, (np.arange(len(V)), nb + 2 + a * 3 + j), k * (1 - t)); np.add.at(full, (np.arange(len(V)), nb + 2 + b * 3 + j), k * t)
        W = full; R = []                                                 # where the eight uprights stand at each joint
        for y in ys:
            q = np.abs(V[:, 1] - y) < .03; r = []
            for h in range(HOOPS): c = np.abs((th - h * TAU / HOOPS + math.pi) % TAU - math.pi) < .30; m = q & c; r.append(float(np.hypot(V[m, 0] - mid[0], V[m, 2] - mid[1]).mean()) if m.any() else float(np.hypot(V[q, 0], V[q, 2]).mean()) if q.any() else .2)
            R.append([round(x, 3) for x in r])
        swayed = dict(sway=dict(y=[round(float(q), 3) for q in ys], mid=[float(q) for q in mid], r=R))
    # back to the pose the bones are drawn in
    X = V + [0, D.low, 0]; BW = W[:, :nb]; rest = BW.sum(1); Q = X.copy(); q = rest > .02; Mx = np.concatenate([D.M, np.tile(np.eye(4)[:3][None], (0, 1, 1))]); X1 = X.copy()
    if pose: T4 = np.einsum('nb,bij->nij', BW, D.M) + (1 - rest)[:, None, None] * np.eye(4)[:3][None]; X1 = np.einsum('nij,nj->ni', np.linalg.inv(T4[:, :, :3]), X - T4[:, :, 3])
    me = tree(V, T); ao = shade(V, N, [me, D.tree], far=.22, n=72); ao = np.minimum(ao, shade(V + N * .001, N, [me], far=.06, n=40) * .35 + .65); hide = covered(D, V, T) if cover else np.zeros(f.n, bool); i, q = four(W)
    g = np.stack([U.reshape(-1), L.reshape(-1)], 1); print(f'{name}: {len(V)} corners, {len(T)} faces, hides {int(hide.sum())}, {time.time() - t0:.0f} s', flush=True)
    return dict(V=X1, F=F, uv=g, e=E.reshape(-1), band=band.reshape(-1), i=i, q=q, ao=ao, hide=hide, meta={**swayed, **meta}, sim=V)


def covered(D, V, T, n=64):
    """Which corners of the body no one can see when this is worn. Nobody looks up from under the floor, so only the rays that go up or level count."""
    from mathutils import Vector
    t = tree(V, T); rn = rays(n); rn = rn[rn[:, 1] > -.22]; R = [Vector(q) for q in rn]; out = np.zeros(len(D.V), bool)
    for i in range(len(D.V)):
        c = rn @ D.N[i]; p = Vector(D.V[i] + D.N[i] * .001); seen = tot = 0.
        for k in np.where(c > .08)[0]:
            tot += c[k]
            if t.ray_cast(p, R[k], 1.2)[0] is None: seen += c[k]
        out[i] = seen <= .02 * tot
    F = D.f.F; keep = ~out                                               # a border stays, so that no gap opens at a hem when the body moves
    for _ in range(3): m = keep[F].any(1); keep[F[m].reshape(-1)] = True
    return ~keep


def chiton(D, name='chiton', top=1.26, body=1.40, skirt=(1.36, 1.95, 2.25), length=1.475, belt=.440, waist=1.095, nu=184, nv=118, folds=23, f1=.122, f2=.376, px=.114, seed=3, steps=240, meta={}, rows=54, neck=.02, over=0, ys=None, one=False, gather=.98, amp=.8, high=1.292):
    """Two widths of linen, gathered on the shoulders, drawn in by a girdle with a blouse above it, in pleats to the ankle. one: only the left shoulder is pinned."""
    F = D.torso; L = np.linspace(0, length, nv); W = ramp(L, (0, top), (.16, body), (belt - .10, body), (belt - .02, gather), (belt + .03, gather), (belt + .12, skirt[0]), (belt + .42, skirt[1]), (belt + 1.1, skirt[2])); u = np.arange(nu) / nu; U = W[:, None] * u[None]; pl = D.top(px, .0); pr = D.top(-px, .0); tp = pl[1]
    yy = np.where(L < belt, tp + .01 - (tp + .01 - waist) * L / belt, waist - (L - belt)); P = pleated(F, yy, W, folds, D.calm, .016, nu, shape=amp, seed=seed); f = (u + .5) % 1 - .5; s = np.sign(f); a = np.abs(f); A = np.zeros((nu, 3))
    for i in range(nu):
        p = pl if s[i] > 0 else pr
        if a[i] < f1: k = a[i] / f1; A[i] = [p[0] * k, tp - .055 * (1 - k * k), .062 * (1 - k ** 3) + p[2] * k + .03]
        elif a[i] < f2: k = (a[i] - f1) / (f2 - f1); q = math.sin(k * math.pi); A[i] = [p[0] + s[i] * .050 * q, tp - .118 * q, p[2] + .040 * math.cos(k * math.pi) * q]
        else: k = (.5 - a[i]) / (.5 - f2); A[i] = [p[0] * k, tp - .02 * (1 - k * k), -.075 * (1 - k ** 3) + p[2] * k - .01]
    if one: free, A = slope(D, u, f1, f2, pl, high, .009, A)
    for j in np.where(L < .16)[0]: k = smooth(L[j], 0, .16); P[j] = A * (1 - k) + P[j] * k; P[j, :, 1] = A[:, 1] * (1 - k) + yy[j] * k
    c = Cloth(P, U, L, True, 1.0, .30, .10, .0055, .30); g = c.g; bunch = .021
    for s0, p in ((1, pl), (-1, pr)):
        if one and s0 < 0: continue
        for fc, zz in ((f1, .008), (f2, -.008)):
            q = np.where(np.abs(f * s0 - fc) < bunch)[0]; o = (np.abs(f[q]) - fc) / bunch
            for row in (0, 1): c.pin(g[row, q], np.stack([p[0] + s0 * (o * .011) * (1 if zz > 0 else -1), np.full(len(q), p[1] + .006 - row * .004), p[2] + zz * (1 + row * .6) + .002 * np.cos(o * 9)], 1))
    jb = np.where(np.abs(L - belt) < .014)[0]; th = u * TAU; ang, R, mid = ring(F, waist, 96, .0065, D.calm); r = np.interp(th, np.append(ang, TAU), np.append(R, R[0])) + .0022 * (1 + np.cos(np.arange(nu) * math.pi)); X = mid[0] + np.sin(th) * r; Z = mid[1] + np.cos(th) * r; b0 = jb[len(jb) // 2]; c.hang(b0, range(b0 + 8, nv, 7)); c.hang(b0, [nv - 1])
    def draw(cl, t):
        if one: cl.P[cl.g[0, free]] += (A[free] - cl.P[cl.g[0, free]]) * .45; cl.P[cl.g[1, free]] += (A[free] - [0, W[0] * 0 + L[1], 0] - cl.P[cl.g[1, free]]) * .25
        k = smooth(t, .04, .30) * .5
        for j in jb: i = cl.g[j]; cl.P[i, 0] += (X - cl.P[i, 0]) * k; cl.P[i, 2] += (Z - cl.P[i, 2]) * k; cl.P[i, 1] += (waist - (L[j] - belt) - cl.P[i, 1]) * k
    c.fall(F, steps, 6, damp=.972, apart=.0066, floor=.004, each=draw); G = c.grid(); hem = float(np.median(G[-1, :, 1])); print(name, 'hem', G[-1, :, 1].min().round(3), round(hem, 3), G[-1, :, 1].max().round(3)); r = np.unique(np.concatenate([np.round(np.linspace(0, nv - 1, rows)).astype(int), jb]).astype(int))
    y0 = .955; e = max(.05, hem); ys = (y0, y0 - (y0 - e) * .36, y0 - (y0 - e) * .70, e); return finish(D, name, G, U, L, True, dict(y=ys), neck=neck, rows=r, meta=meta)


def tucked(D, V, T, far=.030):
    """Skin that lies right under this cloth: it is drawn in a little, so that it can never show through."""
    from mathutils import Vector
    t = tree(V, T); o = np.zeros(len(D.V), bool)
    for i in range(len(D.V)): h = t.ray_cast(Vector(D.V[i] - D.N[i] * .006), Vector(D.N[i]), far + .006); o[i] = h[0] is not None
    F = D.f.F; keep = ~o; keep[F[keep[F].any(1)].reshape(-1)] = True; return ~keep


def slope(D, u, f1, f2, pin, high, out, A):
    """The upper edge that runs from the left shoulder across the chest to the right side at the height high, and up the back again."""
    f = (u + .5) % 1 - .5; free = np.where(~((f > f1 - .012) & (f < f2 + .012)))[0]; A = A.copy(); rings = {}
    def spot(th, y):
        k = round(y / .02); 
        if k not in rings: rings[k] = ring(D.torso, k * .02, 96, 0, D.calm)
        a, R, c = rings[k]; r = np.interp(th % TAU, np.append(a, TAU), np.append(R, R[0])) + out; return np.array([c[0] + math.sin(th) * r, y, c[1] + math.cos(th) * r])
    for i in free:
        g = f[i] if f[i] < f1 else f[i] - 1                              # from the shoulder in front (f1) down to the side (-.25) and up behind (f2 - 1)
        if g > -.25: k = (f1 - g) / (f1 + .25); s = 1
        else: k = (g - (f2 - 1)) / (-.25 - (f2 - 1)); s = -1
        y = pin[1] + (high - pin[1]) * k ** .85; th = math.radians(24 - 114 * k) if s > 0 else math.radians(156 + 114 * k); q = spot(th, min(y, 1.355)); q[1] = y; p = np.array([pin[0], pin[1] + .004, pin[2] + s * .020]); e = smooth(k, .02, .42); A[i] = p * (1 - e) + q * e; A[i, 1] = p[1] * (1 - min(1, k * 1.1)) + y * min(1, k * 1.1)
    return free, A


def wrap(D, name='wrap', high=1.055, hem=.40, wide=(1.18, 1.62, 1.86), nu=176, nv=96, f1=.128, f2=.372, px=.108, thick=.020, steps=250, seed=4, folds=9, meta={}):
    """The himation: one great cloth round the body, up over the left shoulder, open on the right."""
    F = D.torso; u = np.arange(nu) / nu; f = (u + .5) % 1 - .5; a = np.abs(f); s = np.sign(f); pl = D.top(px); tp = pl[1]; A = np.zeros((nu, 3))
    for i in range(nu):
        if f1 < f[i] < f2: k = (f[i] - f1) / (f2 - f1); q = math.sin(k * math.pi); A[i] = [pl[0] + .072 * q, tp + .012 - .24 * q, pl[2] + .075 * math.cos(k * math.pi) * q]
        else: A[i] = pl
    free, A = slope(D, u, f1, f2, pl + [0, .010, 0], high, thick + .004, A); v = np.linspace(0, 1, nv); L = v[:, None] * (A[:, 1] - hem)[None] * 1.0; W = np.interp(v, [0, .4, 1], wide); U = W[:, None] * u[None]; low = pleated(F, np.maximum(A[:, 1].min(), hem) - v * 0, W, folds, D.calm, thick + .012, nu, seed=seed); P = np.zeros((nv, nu, 3)); ys = A[None, :, 1] - L
    base = pleated(F, np.linspace(1.2, hem, 25), np.interp(np.linspace(1.2, hem, 25), [hem, .9, 1.2], [wide[2], wide[1], wide[0]]), folds, D.calm, thick + .010, nu, shape=.8, seed=seed); yb = np.linspace(1.2, hem, 25)
    for i in range(nu):
        for k in (0, 2): P[:, i, k] = np.interp(-ys[:, i], -yb, base[:, i, k])
        e = smooth(L[:, i], 0, .22); P[:, i] = A[i] * (1 - e)[:, None] + P[:, i] * e[:, None]
    P[..., 1] = ys; c = Cloth(P, U, L, True, 1.0, .30, .12, thick, .32); g = c.g; bunch = .024
    for fc, zz in ((f1, .015), (f2, -.015)):
        q = np.where(np.abs(f - fc) < bunch)[0]; o = (f[q] - fc) / bunch
        for row in (0, 1): c.pin(g[row, q], np.stack([pl[0] + (o * .016) * (1 if zz > 0 else -1), np.full(len(q), tp + .018 - row * .004), pl[2] + zz * (1 + row * .6) + .003 * np.cos(o * 9)], 1))
    def draw(cl, t): cl.P[cl.g[0, free]] += (A[free] - cl.P[cl.g[0, free]]) * .40; cl.P[cl.g[1, free]] += (A[free] - np.stack([0 * L[1, free], L[1, free], 0 * L[1, free]], 1) - cl.P[cl.g[1, free]]) * .2
    c.hang(1, range(9, nv, 9)); c.hang(1, [nv - 1]); c.fall(F, steps, 6, damp=.972, apart=.0070, floor=.004, each=draw); G = c.grid(); print(name, 'hem', G[-1, :, 1].min().round(3), G[-1, :, 1].max().round(3)); y0 = .93; e = hem; return finish(D, name, G, U, L, True, dict(y=(y0, y0 - (y0 - e) * .36, y0 - (y0 - e) * .70, e)), neck=.018, rows=np.round(np.linspace(0, nv - 1, 50)).astype(int), meta=dict(over=1, **meta), cover=False)


def ready(D, name, folder, hide=False, meta={}, pick=None):
    """A free model of something to wear, fitted to the figure. Its places are given in metres so that every weave has its true size."""
    import glob
    f, B = D.f, D.f.B; p = sorted(glob.glob(os.path.join(os.environ['MIRABILIA_HUMANS'], '*', '*', folder, '*.mhclo')) + glob.glob(os.path.join(os.environ['MIRABILIA_HUMANS'], 'sys', '*', folder, '*.mhclo')), key=len)[0]; c = mhclo(p); v, t, F, ft, g, gn = readobj(c['obj']); V = worn(c, f.ref); k = {}; F2 = np.array([[-1 if a < 0 else k.setdefault((a, b), len(k)) for a, b in zip(r, r2)] for r, r2 in zip(F, ft)]); K = np.array(list(k)); W = np.einsum('nk,nkb->nb', np.abs(c['W']) / np.abs(c['W']).sum(1, keepdims=True), B.W[c['I']]); T0 = tris(F); N0 = normals(V, T0); V, W, N, uv = V[K[:, 0]], W[K[:, 0]], N0[K[:, 0]], t[K[:, 1]]; T = tris(F2); a3 = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1); e = uv[T[:, 1]] - uv[T[:, 0]]; h = uv[T[:, 2]] - uv[T[:, 0]]; a2 = np.abs(e[:, 0] * h[:, 1] - e[:, 1] * h[:, 0]); k = np.sqrt(np.median(a3[a2 > 0] / a2[a2 > 0])); uv = uv * k; X = V; ao = shade(X, N, [tree(X, T), f.tree], far=.10, n=60); hd = np.zeros(f.n, bool)
    if hide: q = np.array(c['hide'], int); hd[q[q < f.n]] = True
    i, q = four(W); print(f'{name}: {len(V)} corners, {len(T)} faces, hides {int(hd.sum())}, low {X[:, 1].min():.3f}', flush=True); return dict(V=X, F=np.where(F2 < 0, F2[:, 2:3], F2), uv=uv, e=np.full(len(V), .5), band=np.zeros(len(V)), i=i, q=q, ao=ao, hide=hd, meta=dict(low=round(float(X[:, 1].min()), 4), **meta), sim=skin(D.M, W, V) - [0, D.low, 0])


def overfold(D, name='overfold', width=1.30, drop=.40, nu=168, nv=44, folds=17, f1=.137, f2=.368, px=.114, seed=7, steps=200, flare=1.62, thick=.017, meta={}, neck=0):
    """The fold of a peplos: the top of the cloth turned down over the chest and back, hanging free to the hip."""
    F = D.torso; L = np.linspace(0, drop, nv); W = ramp(L, (0, width), (.12, width * 1.06), (drop, flare)); u = np.arange(nu) / nu; U = W[:, None] * u[None]; pl = D.top(px); pr = D.top(-px); tp = pl[1]; yy = tp + .012 - L * .98; P = pleated(F, yy, W, folds, D.calm, .032, nu, shape=.8, seed=seed); f = (u + .5) % 1 - .5; s = np.sign(f); a = np.abs(f); A = np.zeros((nu, 3))
    for i in range(nu):
        p = pl if s[i] > 0 else pr
        if a[i] < f1: k = a[i] / f1; A[i] = [p[0] * k, tp - .055 * (1 - k * k), .075 * (1 - k ** 3) + p[2] * k + .035]
        elif a[i] < f2: k = (a[i] - f1) / (f2 - f1); q = math.sin(k * math.pi); A[i] = [p[0] + s[i] * .068 * q, tp - .110 * q, p[2] + .050 * math.cos(k * math.pi) * q]
        else: k = (.5 - a[i]) / (.5 - f2); A[i] = [p[0] * k, tp - .02 * (1 - k * k), -.085 * (1 - k ** 3) + p[2] * k - .012]
    for j in np.where(L < .14)[0]: k = smooth(L[j], 0, .14); P[j] = A * (1 - k) + P[j] * k; P[j, :, 1] = A[:, 1] * (1 - k) + yy[j] * k
    c = Cloth(P, U, L, True, 1.0, .30, .12, thick, .25); g = c.g; bunch = .022
    for s0, p in ((1, pl), (-1, pr)):
        for fc, zz in ((f1, .013), (f2, -.013)):
            q = np.where(np.abs(f * s0 - fc) < bunch)[0]; o = (np.abs(f[q]) - fc) / bunch
            for row in (0, 1): c.pin(g[row, q], np.stack([p[0] + s0 * (o * .013) * (1 if zz > 0 else -1), np.full(len(q), p[1] + .0115 - row * .004), p[2] + zz * (1 + row * .6) + .002 * np.cos(o * 9)], 1))
    c.fall(F, steps, 6, damp=.972, apart=.0066, floor=.004); G = c.grid(); print(name, 'hem', G[-1, :, 1].min().round(3), G[-1, :, 1].max().round(3)); return finish(D, name, G, U, L, True, None, neck=neck or None, rows=np.round(np.linspace(0, nv - 1, 30)).astype(int), meta=meta, cover=False)


def cape(D, name, wide=1.35, long=1.15, pins=((.128, .030, .10), (-.128, .030, .10)), nu=112, nv=74, spread=.24, seed=1, steps=230, back=-.10, flare=1.5, thick=.022, meta={}, cover=False, gather=.46):
    """A cloak that hangs from the shoulders down the back."""
    F = D.full(); L = np.linspace(0, long, nv); u = np.linspace(-.5, .5, nu); W = ramp(L, (0, wide), (long, wide * flare)); U = W[:, None] * (u[None] + .5); r = np.random.default_rng(seed); pl, pr = [D.top(q[0]) + [0, .008, q[1] * 0] for q in pins]; n = 9; wv = .5 + .5 * np.cos((u + .5) * TAU * n + r.uniform(0, 1)); P = np.zeros((nv, nu, 3)); a = u * 2                                             # -1 .. 1, right to left
    x0 = np.interp(a, [-1, 0, 1], [pr[0], 0, pl[0]]); y0 = np.interp(np.abs(a), [0, .5, .86, 1], [pl[1] - .035, pl[1] - .008, pl[1] + .004, pl[1] - .012]); z0 = np.interp(np.abs(a), [0, .45, .86, 1], [back, back + .035, pl[2] - .012, pl[2] + pins[0][1]])
    for j in range(nv):
        k = L[j] / long; g = smooth(L[j], 0, .30); x = x0 * (1 - g) + a * (spread + .10 * k) * g; P[j] = np.stack([x, y0 - L[j] * (1 - .02 * np.abs(a)), (z0 - .02 * g) * (1 - g) + g * (back - .035 - .05 * k + .035 * np.abs(a) ** 2) - wv * .030 * g], 1)
    c = Cloth(P, U, L, False, 1.0, .30, .12, thick, .25); q = np.where(np.abs(a) > .80)[0]; m = np.where(np.abs(a) <= .80)[0][::3]
    for row in (0, 1): c.pin(c.g[row, q], np.stack([x0[q], y0[q] - row * .006, z0[q] + .004 * np.cos(q * 1.7)], 1)); c.pin(c.g[row, m], P[row, m], .25)
    c.hang(1, range(9, nv, 8)); c.hang(1, [nv - 1]); c.fall(F, steps, 6, damp=.972, apart=.0070, floor=.004); G = c.grid(); print(name, 'hem', G[-1, :, 1].min().round(3), G[-1, :, 1].max().round(3)); return drape(D, name, G, U, L, long, meta, cover)


def drape(D, name, G, U, L, long, meta, cover=False, rows=42, mid=(0, .02), y0=1.20):
    """The cloak's own way of swaying: from the shoulder blades down."""
    nv = len(L); hem = float(np.median(G[-1, :, 1])); e = max(.05, hem); W = np.broadcast_to(U, G.shape[:2]); E = np.minimum(np.minimum(L[:, None], L[-1] - L[:, None]), np.minimum(W, W[:, -1:] - W)); return finish(D, name, G, U, L, False, dict(y=(y0, y0 - (y0 - e) * .36, y0 - (y0 - e) * .70, e), mid=mid), rows=np.round(np.linspace(0, nv - 1, rows)).astype(int), hem_e=E, meta=dict(cloak=1, **meta), cover=cover)


def keep(name, fn, D, redo=False):
    """Made once, then kept."""
    import pickle
    p = f'{KEEP}/wear_{name}.pkl'
    if os.path.exists(p) and not redo: return pickle.load(open(p, 'rb'))
    o = fn(D()); pickle.dump(o, open(p, 'wb')); return o


WEAR = dict(
    chiton=lambda D: chiton(D, 'chiton'),
    tunic=lambda D: chiton(D, 'tunic', length=.985, skirt=(1.30, 1.72, 1.90), nv=88, rows=44, folds=21, seed=5),
    exomis=lambda D: chiton(D, 'exomis', top=1.06, body=1.22, length=.96, skirt=(1.28, 1.70, 1.88), nv=86, rows=43, folds=20, seed=8, one=True),
    gown=lambda D: chiton(D, 'gown', top=1.06, body=1.24, length=1.475, skirt=(1.40, 2.10, 2.60), folds=25, seed=11, one=True),
    overfold=lambda D: overfold(D),
    cloak=lambda D: cape(D, 'cloak'),
    chlamys=lambda D: cape(D, 'chlamys', long=.86, wide=1.15),
    plain=lambda D: chiton(D, 'plain', top=1.12, body=1.10, skirt=(1.40, 2.0, 2.3), belt=.350, length=1.388, gather=.92, folds=22, seed=9),
    wrap=lambda D: wrap(D),
    sandals=lambda D: ready(D, 'sandals', 'dressupdoc_sandals1', meta=dict(by='dressupdoc', terms='CC BY')))


def wardrobe(f, redo=()):
    _d = []; M_ = standing(f.B, f.S); f.st.h['low'] = round(float(skin(M_, f.B.W[:f.n], f.V)[:, 1].min()), 4)
    def D():
        if not _d: _d.append(Dummy(f))
        return _d[0]
    for k, fn in WEAR.items():
        o = keep(k, fn, D, k in redo or 'all' in redo)
        if 'tuck' not in o: import pickle; o['tuck'] = tucked(D(), o['sim'], tris(o['F'])); pickle.dump(o, open(f'{KEEP}/wear_{k}.pkl', 'wb'))
        f.st.put('g_' + k + '_t', np.packbits(o['tuck'].astype(np.uint8))[:, None], delta=False); f.put(k, o['V'], o['F'], o['uv'], i=o['i'], q=o['q'], ao=o['ao'], edge=o['e'], paint=o['band'][:, None], hide=o['hide'], **o['meta'])


if __name__ == '__main__':                                               # python garments.py NAME ... : cuts these again
    t = time.time(); f = Folk(Base()); d = Dummy(f); [keep(k, WEAR[k], lambda: d, True) for k in sys.argv[1:] if k in WEAR]; print(round(time.time() - t), 's')
