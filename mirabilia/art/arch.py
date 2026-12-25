"""Mirabilia: the builder's yard. Houses, temples, stoas, walls and stairs made as a mason would: walls with real openings,
frames, sills and shutters, roofs laid tile by tile, columns with their flutes, mouldings run along their profile. A Build
gathers everything into one mesh with several materials, so that a house can stand a hundred times at little cost."""
import math, random
import numpy as np
import bpy
from mathutils import Matrix, Vector, Euler
import lib
from lib import rgb, mixc, TAU, obj


def T(x=0, y=0, z=0, rz=0, s=1.0, rx=0, ry=0):
    return np.array(Matrix.Translation((x, y, z)) @ Euler((rx, ry, rz)).to_matrix().to_4x4() @ Matrix.Diagonal((*((s,) * 3 if not hasattr(s, '__len__') else s), 1)))


class Build:
    """Faces by the thousand, each with its material and its own shade. Everything is given in the building's own metres."""
    def __init__(s, seed=0): s.V = []; s.F = []; s.K = []; s.C = []; s.S = []; s.n = 0; s.mats = []; s.M = np.eye(4); s.r = random.Random(seed); s.lights = []; s.spots = []

    def at(s, *a, **k):
        """Work in a turned frame:  with b.at(x, y, z, rz): ..."""
        m = a[0] if len(a) == 1 and hasattr(a[0], 'shape') else T(*a, **k); b = s
        class C:
            def __enter__(q): q.o = b.M; b.M = b.M @ m; return b
            def __exit__(q, *e): b.M = q.o
        return C()

    def add(s, v, f, mat, c=1.0, smooth=False):
        v = np.asarray(v, np.float64).reshape(-1, 3); v = v @ s.M[:3, :3].T + s.M[:3, 3]; f = np.asarray(f, np.int64)
        if np.linalg.det(s.M[:3, :3]) < 0: f = f[:, ::-1]
        if f.shape[1] == 3: f = np.concatenate([f, f[:, 2:3]], 1)
        if mat not in s.mats: s.mats.append(mat)
        c = np.asarray(c, np.float32); c = np.broadcast_to(c.reshape(-1, 1) if c.ndim == 1 and len(c) == len(v) and len(v) != 3 else (c if c.ndim == 2 else np.full((1, 1), c) if c.ndim == 0 else c[None]), (len(v), 3))
        s.V.append(v); s.F.append(f + s.n); s.K.append(np.full(len(f), s.mats.index(mat), np.int32)); s.C.append(c); s.S.append(np.full(len(f), smooth)); s.n += len(v); return s

    def box(s, x, y, z, w, d, h, mat, rz=0, bev=.0, taper=1.0, c=1.0):
        """A block standing on z, centred on x, y; bev softens its edges so that they catch the light."""
        a, b = w / 2, d / 2; t = taper
        if bev:
            e = min(bev, a * .49, b * .49, h * .49); L = []
            for zz, k, i in ((0, 1, e), (e, 1, 0), (h - e, t, 0), (h, t, e)): A, B = a * k - i, b * k - i; q = e if i == 0 else 0; L += [(-A + q, -B, zz), (A - q, -B, zz), (A, -B + q, zz), (A, B - q, zz), (A - q, B, zz), (-A + q, B, zz), (-A, B - q, zz), (-A, -B + q, zz)]
            f = [(j * 8 + i, j * 8 + (i + 1) % 8, j * 8 + 8 + (i + 1) % 8, j * 8 + 8 + i) for j in range(3) for i in range(8)] + [(24, 25, 26, 27), (24, 27, 28, 31), (28, 29, 30, 31), (3, 2, 1, 0), (7, 4, 3, 0), (7, 6, 5, 4)]; v = np.array(L)
        else: v = np.array([(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a * t, -b * t, h), (a * t, -b * t, h), (a * t, b * t, h), (-a * t, b * t, h)]); f = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        cs, sn = math.cos(rz), math.sin(rz); v = np.stack([v[:, 0] * cs - v[:, 1] * sn + x, v[:, 0] * sn + v[:, 1] * cs + y, v[:, 2] + z], 1); return s.add(v, f, mat, c)

    def lathe(s, prof, mat, x=0, y=0, z=0, seg=24, k=1.0, c=1.0, smooth=True, a0=0, a1=TAU, flute=0, deep=.0):
        """Turn a profile [(radius, height), ...]; flute=n cuts n flutes, deep as a share of the radius."""
        p = np.array(prof, float) * k; full = abs(a1 - a0 - TAU) < 1e-6; n = seg if full else seg + 1; a = a0 + (a1 - a0) * np.arange(n) / seg; R = np.ones(n)
        if flute: R = 1 - deep * np.abs(np.sin(a * flute / 2)) ** .75 if False else 1 - deep * (1 - np.abs(((a * flute / TAU) % 1) * 2 - 1) ** 2.2)
        X = p[:, 0:1] * R * np.cos(a) + x; Y = p[:, 0:1] * R * np.sin(a) + y; Z = np.repeat(p[:, 1:2], n, 1) + z; m = len(p); j, i = np.meshgrid(np.arange(m - 1), np.arange(seg), indexing='ij'); i2 = (i + 1) % n; f = np.stack([j * n + i, j * n + i2, j * n + n + i2, j * n + n + i], -1).reshape(-1, 4); return s.add(np.stack([X, Y, Z], -1), f, mat, c, smooth)

    def run(s, prof, pts, mat, closed=False, c=1.0, smooth=False):
        """Run a moulding's profile [(out, up), ...] along a path of corners [(x, y, z), ...], mitred; out is to the path's right."""
        P = np.array(pts, float); n = len(P); q = np.array(prof, float); V = []
        for i in range(n):
            d0 = P[i] - P[i - 1] if (i or closed) else P[1] - P[0]; d1 = P[(i + 1) % n] - P[i] if (i < n - 1 or closed) else d0; d0 = d0[:2] / max(1e-9, np.linalg.norm(d0[:2])); d1 = d1[:2] / max(1e-9, np.linalg.norm(d1[:2])); a, b = np.array([d0[1], -d0[0]]), np.array([d1[1], -d1[0]]); m = a + b; m = m / max(1e-9, np.linalg.norm(m)); m = m / max(.3, m @ a); V += [(P[i][0] + m[0] * o, P[i][1] + m[1] * o, P[i][2] + u) for o, u in q]
        k = len(q); N = n if closed else n - 1; f = [(((i + 1) % n) * k + j, ((i + 1) % n) * k + (j + 1) % k, i * k + (j + 1) % k, i * k + j) for i in range(N) for j in range(k)]
        if not closed: f += [tuple([0] + [j, j + 1] + [j + 1]) for j in range(1, k - 1)] + [tuple([(n - 1) * k, (n - 1) * k + j + 1, (n - 1) * k + j, (n - 1) * k + j]) for j in range(1, k - 1)]
        return s.add(V, f, mat, c, smooth)

    def poly(s, pts, d, mat, x=0, y=0, z=0, c=1.0, rz=0):
        """An upright plate cut to an outline [(x, z), ...] (counter-clockwise), d thick, its face to the south."""
        from mathutils.geometry import tessellate_polygon
        n = len(pts); t = tessellate_polygon([[Vector((p[0], p[1], 0)) for p in pts]]); v = [(p[0], -d / 2, p[1]) for p in pts] + [(p[0], d / 2, p[1]) for p in pts]; f = []
        for a in t:
            q = [pts[i] for i in a]; ar = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]); a = a if ar > 0 else a[::-1]; f += [(a[0], a[1], a[2], a[2]), (a[2] + n, a[1] + n, a[0] + n, a[0] + n)]
        f += [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
        with s.at(x, y, z, rz): s.add(v, f, mat, c)
        return s

    # ------------------------------------------------------------ walls with real openings
    def wall(s, w, h, mat, holes=(), depth=.30, back=None, c=1.0, z=0):
        """A wall's face, w wide and h high, standing on the south side of y=0 from x=-w/2. holes: (u, width, sill, height, arch)."""
        D0 = depth; U = sorted({-w / 2, w / 2, *[q for o in holes for q in (o[0] - o[1] / 2, o[0] + o[1] / 2)]}); Z = sorted({0, h, *[q for o in holes for q in (o[2], o[2] + o[3])]}); v = []; f = []
        def quad(a, b, c_, d): n = len(v); v.extend([a, b, c_, d]); f.append((n, n + 1, n + 2, n + 3))
        for i in range(len(U) - 1):
            for j in range(len(Z) - 1):
                m, k = (U[i] + U[i + 1]) / 2, (Z[j] + Z[j + 1]) / 2
                if any(abs(m - o[0]) < o[1] / 2 and o[2] < k < o[2] + o[3] for o in holes): continue
                quad((U[i], 0, Z[j]), (U[i + 1], 0, Z[j]), (U[i + 1], 0, Z[j + 1]), (U[i], 0, Z[j + 1]))
        for o in holes:
            depth = o[5] if len(o) > 5 and o[5] else D0; u0, u1, z0, z1 = o[0] - o[1] / 2, o[0] + o[1] / 2, o[2], o[2] + o[3]; ar = len(o) > 4 and o[4]; zs = z1 - (o[1] / 2 if ar else 0)
            quad((u0, 0, z0), (u0, 0, zs), (u0, depth, zs), (u0, depth, z0)); quad((u1, 0, zs), (u1, 0, z0), (u1, depth, z0), (u1, depth, zs)); quad((u1, 0, z0), (u0, 0, z0), (u0, depth, z0), (u1, depth, z0))
            if ar:
                q = [(o[0] - math.cos(math.pi * t / 12) * o[1] / 2, zs + math.sin(math.pi * t / 12) * o[1] / 2) for t in range(13)]
                for t in range(12): a, b = q[t], q[t + 1]; quad((a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], 0, z1), (a[0], 0, z1)); quad((a[0], 0, a[1]), (a[0], depth, a[1]), (b[0], depth, b[1]), (b[0], 0, b[1]))
            else: quad((u0, 0, z1), (u1, 0, z1), (u1, depth, z1), (u0, depth, z1))
        with s.at(0, 0, z):
            s.add(v, f, mat, c)
            if back:
                for o in holes: depth = o[5] if len(o) > 5 and o[5] else D0; s.add([(o[0] - o[1] / 2, depth, o[2]), (o[0] + o[1] / 2, depth, o[2]), (o[0] + o[1] / 2, depth, o[2] + o[3]), (o[0] - o[1] / 2, depth, o[2] + o[3])], [(0, 1, 2, 3)], o[6] if len(o) > 6 else back(o) if callable(back) else back)
        return s

    # ------------------------------------------------------------ roofs, tile by tile
    def slope(s, o, ex, up, L, run, mat, gap=.30, step=.42, shade=(.62, 1.25), pan=None, flat=False):
        """Lay one slope: o its lower left corner, ex along the eave, up along the fall line (unit vectors), L the eave's length,
        run(u) how far up the tiles go at u. Covers are half round, pans lie flat between them."""
        o, ex, up = (np.asarray(q, float) for q in (o, ex, up)); nn = np.cross(ex, up); nn /= np.linalg.norm(nn); n = max(2, int(round(L / gap))); g = L / n; rng = np.random.default_rng(s.r.randrange(1 << 30)); V = []; F = []; C = []; tot = 0; k = 5; a = np.linspace(0, math.pi, k + 1); ca, sa = -np.cos(a), np.sin(a)
        for i in range(n + 1):
            u = min(L - 1e-3, max(1e-3, i * g)); R = run(u); m = max(1, int(math.ceil(R / step)))
            if R < .05: continue
            j = np.arange(m); t0 = j * step - .05; t1 = np.minimum((j + 1) * step, R); r0, r1 = g * .33, g * .25; h0, h1 = g * .20 + .035, g * .20; w = (rng.random(m) - .5) * .02
            P0 = o + ex * (u + w[:, None, None] + (ca * r0)[None, :, None]) + up * t0[:, None, None] + nn * ((sa * r0 * 1.15 + h0 * .5)[None, :, None]); P1 = o + ex * (u + w[:, None, None] + (ca * r1)[None, :, None]) + up * t1[:, None, None] + nn * ((sa * r1 * 1.15 + h1 * .4)[None, :, None]); v = np.concatenate([P0, P1], 1).reshape(-1, 3); b = (tot + j * 2 * (k + 1))[:, None] + np.arange(k)[None]
            F.append(np.stack([b + 1, b, b + k + 1, b + k + 2], -1).reshape(-1, 4)); e = tot + j * 2 * (k + 1); F.append(np.stack([e, e + 1, e + k - 1, e + k], -1)); F.append(np.stack([e + 1, e + 2, e + k - 2, e + k - 1], -1)); V.append(v); q = rng.uniform(*shade, m) * (1 + .18 * (rng.random(m) > .93) - .22 * (rng.random(m) > .92)); hue = rng.normal(0, .06, m); C.append(np.repeat(np.stack([q * (1 + hue * .3), q * (1 - hue * .6), q * (1 - hue)], -1), 2 * (k + 1), 0)); tot += len(v)
            if i < n:                                                    # the pans between, each course a little proud of the next
                um = u + g / 2; R2 = min(run(max(1e-3, um - g * .3)), run(min(L - 1e-3, um + g * .3))); m2 = max(1, int(math.ceil(R2 / step)))
                if R2 > .05: j = np.arange(m2); t0 = j * step - .02; t1 = np.minimum((j + 1) * step + .03, R2); A = o + up * t0[:, None] + nn * .03; B = o + up * t1[:, None] + nn * .002; v = np.stack([A + ex * (um - g * .42), A + ex * (um + g * .42), B + ex * (um + g * .42), B + ex * (um - g * .42), A + ex * (um - g * .42) - nn * .05, A + ex * (um + g * .42) - nn * .05], 1).reshape(-1, 3); b = tot + j * 6; F.append(np.stack([b, b + 1, b + 2, b + 3], -1)); F.append(np.stack([b + 4, b + 5, b + 1, b], -1)); q = rng.uniform(shade[0] * .75, shade[1] * .8, m2); C.append(np.repeat(np.stack([q, q, q], -1), 6, 0)); V.append(v); tot += len(v)
        if V: s.add(np.concatenate(V), np.concatenate(F), mat, np.clip(np.concatenate(C), .2, 1.7), True)
        return s

    def ridge(s, a, b, mat, r=.15, step=.42):
        """The row of round tiles that closes a ridge or a hip."""
        a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; e = np.cross((0, 0, 1), d); e /= max(1e-6, np.linalg.norm(e)); u = np.cross(d, e); n = max(1, int(L / step)); st = L / n
        for i in range(n):
            q = s.r.uniform(.7, 1.2); A = a + d * (i * st - .03); B = a + d * ((i + 1) * st); t = np.linspace(-.25, math.pi + .25, 8); v = np.concatenate([A + np.outer(np.cos(t) * r * 1.08, e) + np.outer(np.sin(t) * r * 1.08, u), B + np.outer(np.cos(t) * r * .92, e) + np.outer(np.sin(t) * r * .92, u)]); s.add(v, [(j + 1, j, j + 8, j + 9) for j in range(7)] + [(0, 1, 6, 7), (1, 2, 5, 6), (2, 3, 4, 5)], mat, q, True)
        return s

    def roof(s, x, y, z, w, d, kind, mat, under, pitch=.42, over=.45, axis='x', gable=None, gap=.30, trim=None):
        """A tiled roof over a block w by d whose walls end at z. kind: gable, hip, lean (falling to the south)."""
        rot = math.pi / 2 if axis == 'y' else 0; W, D = (d, w) if axis == 'y' else (w, d)
        with s.at(x, y, z, rot):
            a, b = W / 2 + over * (1 if kind != 'gable' else .75), D / 2 + over; h = b * pitch; l = math.hypot(b, h); up = lambda sx, sy: np.array([sx * b, sy * b, h]) / l; e = -over * pitch * .0
            if kind == 'gable':
                for sg in (-1, 1): s.slope((-a if sg < 0 else a, sg * b, e), (1 if sg < 0 else -1, 0, 0), up(0, -sg), 2 * a, lambda u: l, mat, gap)
                s.ridge((-a - .05, 0, h + .06), (a + .05, 0, h + .06), mat)
                for sg in (-1, 1): s.add([(sg * W / 2, -D / 2, 0), (sg * W / 2, D / 2, 0), (sg * W / 2, 0, D / 2 * pitch * b / b)], [(0, 1, 2) if sg > 0 else (2, 1, 0)], gable or under); s.add([(sg * (a - .05), -b, e - .10), (sg * (a - .05), 0, h - .10), (sg * (a - .05), 0, h + .06), (sg * (a - .05), -b, e + .06), (sg * (a - .05), b, e - .10), (sg * (a - .05), b, e + .06)], [(0, 1, 2, 3), (1, 4, 5, 2), (3, 2, 1, 0), (2, 5, 4, 1)], under)
                s.add([(-a, -b, e - .03), (a, -b, e - .03), (a, 0, h - .03), (-a, 0, h - .03), (-a, b, e - .03), (a, b, e - .03)], [(3, 2, 1, 0), (4, 5, 2, 3)], under)
            elif kind == 'hip':
                for sg in (-1, 1):
                    s.slope((-a if sg < 0 else a, sg * b, e), (-sg, 0, 0), up(0, -sg), 2 * a, lambda u: l * min(1, u / b, (2 * a - u) / b), mat, gap); s.slope((sg * a, -b if sg > 0 else b, e), (0, sg, 0), up(-sg, 0), 2 * b, lambda u: l * min(1, u / b, (2 * b - u) / b), mat, gap)
                    if a > b: pass
                    for q in (-1, 1): s.ridge((sg * a, q * b, e + .05), (sg * (a - b), 0, h + .05), mat)
                if a - b > .1: s.ridge((-(a - b), 0, h + .06), (a - b, 0, h + .06), mat)
                s.add([(-a, -b, e - .03), (a, -b, e - .03), (a, b, e - .03), (-a, b, e - .03), (-(a - b), 0, h - .03), (a - b, 0, h - .03)], [(4, 5, 1, 0), (5, 2, 1, 1), (3, 2, 5, 4), (4, 0, 3, 3)][::1], under)
                s.add([(-a, -b, e - .035), (a, -b, e - .035), (a, b, e - .035), (-a, b, e - .035)], [(3, 2, 1, 0)], under)
            else:
                D2 = D + over; H = D2 * pitch; l2 = math.hypot(D2, H); s.slope((-a, -D / 2 - over, -over * pitch), (1, 0, 0), np.array([0, D2, H]) / l2, 2 * a, lambda u: l2, mat, gap); s.add([(-a, -D / 2 - over, -over * pitch - .03), (a, -D / 2 - over, -over * pitch - .03), (a, D / 2, H - over * pitch - .03), (-a, D / 2, H - over * pitch - .03)], [(3, 2, 1, 0), (0, 1, 2, 3)], under)
            if kind != 'lean':                                          # rafters' ends under the eaves
                n = int(2 * a / .62)
                for i in range(n + 1):
                    for sg in (-1, 1): s.box(-a + .12 + i * (2 * a - .24) / n, sg * (b - over * .55), e - .13, .09, over * .95, .10, under, c=.8)
        return s

    def done(s, name='build', link=False):
        V = np.concatenate(s.V).astype(np.float32); F = np.concatenate(s.F); K = np.concatenate(s.K); C = np.concatenate(s.C); Sm = np.concatenate(s.S); tri = F[:, 2] == F[:, 3]; ln = np.where(tri, 3, 4); keep = np.ones(F.shape, bool); keep[tri, 3] = False; loops = F[keep]; st = np.concatenate([[0], np.cumsum(ln)[:-1]])
        me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.reshape(-1)); me.loops.add(len(loops)); me.loops.foreach_set('vertex_index', loops.astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', st.astype(np.int32))
        try: me.polygons.foreach_set('loop_total', ln.astype(np.int32))
        except Exception: pass
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1), np.float32)], 1).astype(np.float32).reshape(-1))
        for m in s.mats: me.materials.append(m)
        q = V[F]; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); n[tri] = np.cross(q[tri, 1] - q[tri, 0], q[tri, 2] - q[tri, 0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); flat = np.abs(n[:, 2]) > .8; h = np.maximum(np.hypot(n[:, 0], n[:, 1]), 1e-6); t = np.stack([-n[:, 1] / h, n[:, 0] / h, np.zeros(len(n))], 1); t[flat] = (1, 0, 0); bt = np.cross(n, t); bt[flat] = (0, 1, 0); uv = np.stack([(q * t[:, None]).sum(-1), (q * bt[:, None]).sum(-1)], -1)[keep]
        me.polygons.foreach_set('material_index', K); me.polygons.foreach_set('use_smooth', Sm); u_ = me.uv_layers.new(name='M'); u_.data.foreach_set('uv', uv.astype(np.float32).reshape(-1)); me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('material_index', K) if len(me.polygons) == len(K) else None
        return (me, [(l, np.array(p)) for l, p in s.lights]) if not link else obj(name, me)
