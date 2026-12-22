"""The date palm's generator (frond strips over the atlas, trunk, frond bases, spring strands), shared by palm.py (export for the
live city) and the scenes rendered in Blender. Units: metres, y up (three.js's axes)."""
import math, random
from mathutils import Vector, Quaternion
GOLD = math.radians(137.507764)
COLS = 4                                   # atlas columns: 0 green, 1 weathered, 2 yellowing, 3 dry


class Mesh:
    def __init__(self):
        self.p, self.n, self.uv, self.part, self.ph, self.al, self.idx = [], [], [], [], [], [], []

    def vert(self, p, n, uv, part, ph=0.0, al=0.0):
        self.p.append(tuple(p)); self.n.append(tuple(n.normalized() if n.length > 1e-9 else Vector((0, 1, 0))))
        self.uv.append(tuple(uv)); self.part.append(part); self.ph.append(ph); self.al.append(al)
        return len(self.p) - 1

    def tri(self, a, b, c):
        self.idx += [a, b, c]


def trunk(m, R, H, lean, base_r, top_r):
    """the trunk: rings up a gently curved line; returns the frame at its top (position, up)"""
    sides, rings = 20, 44
    az = R.uniform(0, 2 * math.pi)
    lean_dir = Vector((math.cos(az), 0, math.sin(az)))
    pts = []
    for i in range(rings + 1):
        t = i / rings
        # leaning out, then curving back towards the sky near the top (palms grow towards the light)
        off = lean_dir * (math.sin(lean) * H * (t ** 1.4) * (1.0 - 0.35 * t))
        pts.append(Vector((0, H * t, 0)) + off)
    rows = []
    for i, c in enumerate(pts):
        t = i / rings
        tan = (pts[min(i + 1, rings)] - pts[max(i - 1, 0)]).normalized()
        side = tan.cross(Vector((0, 0, 1))).normalized()
        if side.length < 0.5:
            side = Vector((1, 0, 0))
        fwd = side.cross(tan).normalized()
        r = base_r * (1.0 + 0.35 * max(0.0, 0.12 - t) / 0.12) * (1 - t) + top_r * t       # a flare at the foot
        r *= 1.0 + 0.04 * math.sin(t * 23.0 + az)                                            # uneven growth
        row = []
        for k in range(sides + 1):
            a = 2 * math.pi * k / sides
            nrm = side * math.cos(a) + fwd * math.sin(a)
            row.append(m.vert(c + nrm * r, nrm, (k / sides, c.y), 0))
        rows.append(row)
    for i in range(rings):
        for k in range(sides):
            a, b, c2, d = rows[i][k], rows[i][k + 1], rows[i + 1][k + 1], rows[i + 1][k]
            m.tri(a, b, c2); m.tri(a, c2, d)
    top = pts[-1]; up = (pts[-1] - pts[-3]).normalized()
    return top, up


def boots(m, R, top, up, r0):
    """the bases of the fronds at the crown: a sleeve of fibrous sheaths a little wider than the trunk, and around it the cut stumps
    of old fronds in spiral rows, each a short wedge pointing out and up (a date palm's crown, not a swelling)"""
    sides, rings = 16, 6
    side = up.cross(Vector((0, 0, 1))).normalized(); fwd = side.cross(up).normalized()
    rows = []
    for i in range(rings + 1):
        t = i / rings
        c = top + up * (t * 1.05 - 0.30)
        r = r0 * (0.95 + 0.22 * math.sin(math.pi * min(1.0, t * 1.2)) - 0.25 * t * t)
        row = []
        for k in range(sides + 1):
            a = 2 * math.pi * k / sides
            nrm = side * math.cos(a) + fwd * math.sin(a)
            jag = 1.0 + 0.06 * math.sin(a * 7 + t * 11) + 0.04 * math.sin(a * 13 - t * 5)
            row.append(m.vert(c + nrm * r * jag, nrm, (k / sides, t * 1.05), 2))
        rows.append(row)
    for i in range(rings):
        for k in range(sides):
            a_, b_, c2, d = rows[i][k], rows[i][k + 1], rows[i + 1][k + 1], rows[i + 1][k]
            m.tri(a_, b_, c2); m.tri(a_, c2, d)
    # the stumps: three spiral rows below the living fronds
    n_st = R.randint(26, 38)
    for j in range(n_st):
        t = j / n_st
        a = j * GOLD + R.uniform(-0.2, 0.2)
        h = -0.30 + 0.75 * t
        dirh = side * math.cos(a) + fwd * math.sin(a)
        base = top + up * h + dirh * (r0 * 0.95)
        tilt = math.radians(R.uniform(35, 65))
        d = (up * math.cos(tilt) + dirh * math.sin(tilt)).normalized()
        ln = R.uniform(0.18, 0.36); w = R.uniform(0.06, 0.10)
        acr = d.cross(dirh).normalized() if abs(d.dot(dirh)) < 0.99 else up.cross(dirh).normalized()
        nrm = acr.cross(d).normalized()
        p0, p1, p2, p3 = base - acr * w, base + acr * w, base + d * ln + acr * w * 0.35, base + d * ln - acr * w * 0.35
        i0 = m.vert(p0, nrm, (0, 0), 2); i1 = m.vert(p1, nrm, (1, 0), 2); i2 = m.vert(p2, nrm, (1, 1), 2); i3 = m.vert(p3, nrm, (0, 1), 2)
        m.tri(i0, i1, i2); m.tri(i0, i2, i3)
    return top + up * 0.75


def frond(m, R, base, up, azim, incl, length, col, phase, droop, fold, roll):
    """a frond as a strip folded along its rachis: three columns of points (left edge, rachis, right edge) down its length; its
    width is the atlas cell's (1.0 m) scaled with its length (the cell is 4.0 m long)"""
    segs = 14
    k = length / 4.0
    width = 1.0 * k
    side0 = Vector((math.cos(azim), 0, math.sin(azim)))
    # the direction it leaves the crown: inclined from the trunk's line by incl, towards its azimuth
    d0 = (up * math.cos(incl) + side0 * math.sin(incl)).normalized()
    across = d0.cross(up).normalized() if abs(d0.dot(up)) < 0.999 else side0.cross(up).normalized()
    pts, dirs = [base], [d0]
    p, d = base.copy(), d0.copy()
    step = length / segs
    down = Vector((0, -1, 0))
    for i in range(segs):
        t = (i + 1) / segs
        # bending under its own weight, more towards the tip
        d = (d + down * (droop * step * (0.4 + 1.6 * t))).normalized()
        p = p + d * step
        pts.append(p.copy()); dirs.append(d.copy())
    u0 = col / COLS; u1 = (col + 1) / COLS
    rows = []
    for i, (c, d) in enumerate(zip(pts, dirs)):
        t = i / segs
        a = across - d * across.dot(d); a.normalize()
        nrm = a.cross(d).normalized()
        if nrm.dot(Vector((0, 1, 0))) < 0 and incl < math.radians(100):
            nrm = -nrm; a = -a
        # roll a little along its length, then the fold: each half lifted by the fold angle
        q = Quaternion(d, roll * t)
        a2 = q @ a; n2 = q @ nrm
        f = fold * (1.0 - 0.3 * t)
        half = 0.5 * width
        L_ = c - a2 * (half * math.cos(f)) + n2 * (half * math.sin(f))
        R_ = c + a2 * (half * math.cos(f)) + n2 * (half * math.sin(f))
        nL = (n2 * math.cos(f) + a2 * math.sin(f)).normalized()
        nR = (n2 * math.cos(f) - a2 * math.sin(f)).normalized()
        v = t
        rows.append((m.vert(L_, nL, (u0, v), 1, phase, t), m.vert(c, n2, ((u0 + u1) / 2, v), 1, phase, t),
                     m.vert(R_, nR, (u1, v), 1, phase, t)))
    for i in range(segs):
        for j in range(2):
            a, b, c2, d = rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]
            m.tri(a, b, c2); m.tri(a, c2, d)


def strands(m, R, base, up, azim, length, phase):
    """a flowering bunch: a stalk out of the crown and a spray of thin strands hanging from it, each a narrow ribbon"""
    side0 = Vector((math.cos(azim), 0, math.sin(azim)))
    stalk_end = base + side0 * 0.30 + up * 0.05 + Vector((0, -0.20, 0))
    n_str = R.randint(8, 13)
    for s in range(n_str):
        a = azim + R.uniform(-0.7, 0.7)
        dirh = Vector((math.cos(a), 0, math.sin(a)))
        ln = length * R.uniform(0.6, 1.0)
        segs = 5
        prev = None
        across = dirh.cross(Vector((0, 1, 0))).normalized()
        w = 0.012
        rows = []
        for i in range(segs + 1):
            t = i / segs
            p = stalk_end + dirh * (0.10 + 0.18 * t) + Vector((0, -ln * t, 0)) + dirh * (0.05 * math.sin(t * 3 + s))
            nrm = dirh
            rows.append((m.vert(p - across * w, nrm, (0.0, t), 3, phase, t), m.vert(p + across * w, nrm, (1.0, t), 3, phase, t)))
        for i in range(segs):
            a1, b1 = rows[i]; a2, b2 = rows[i + 1]
            m.tri(a1, b1, b2); m.tri(a1, b2, a2)


def palm(seed):
    R = random.Random(seed)
    m = Mesh()
    H = R.uniform(8.5, 15.5)
    top, up = trunk(m, R, H, math.radians(R.uniform(1.0, 7.0)), R.uniform(0.21, 0.25), R.uniform(0.17, 0.20))
    crown = boots(m, R, top, up, 0.30)
    n = R.randint(64, 84)                        # a full crown: a grown date palm holds about a hundred leaves
    az0 = R.uniform(0, 2 * math.pi)
    reach = 0.0
    for i in range(n):
        t = i / (n - 1)                          # 0: the youngest, in the middle; 1: the oldest, outermost
        incl = math.radians(12 + 98 * t ** 0.85 + R.uniform(-6, 6))
        length = R.uniform(3.2, 4.2) * (0.78 + 0.22 * math.sin(math.pi * min(1, t * 1.6)))
        col = 0 if t < 0.55 else (1 if t < 0.85 else (2 if R.random() < 0.6 else 1))
        if t > 0.97 and R.random() < 0.35:
            col = 3; incl = math.radians(150 + R.uniform(-10, 10))   # one that has died and hangs, not yet cut
        droop = 0.08 + 0.22 * t
        base = crown + up * (0.30 - 1.25 * t)
        frond(m, R, base, up, az0 + i * GOLD, incl, length, col, R.uniform(0, 6.283), droop,
              math.radians(R.uniform(24, 34)), math.radians(R.uniform(-25, 25)))
        reach = max(reach, length * math.sin(min(incl, math.pi / 2)))
    if R.random() < 0.85:                        # spring: flowering bunches below the crown
        for j in range(R.randint(3, 7)):
            strands(m, R, crown + up * -0.30, up, az0 + j * 1.9 + R.uniform(-0.3, 0.3), R.uniform(0.25, 0.45), R.uniform(0, 6.283))
    return m, H, reach




# ------------------------------------------------------------------ the crown with real leaves (stills path-traced in Blender)
def bend_frond(g, base, up, azim, incl, length, droop, roll, segs=16):
    """a frond from frondgeo (cell: x across, y along 0..4, z up) laid along its arched path out of the crown: the same path and
    frames as frond()'s strip, so its leaflets keep their own angles about the rachis. Returns the points (N, 3), y up."""
    import numpy as np
    k = length / 4.0
    side0 = Vector((math.cos(azim), 0, math.sin(azim)))
    d0 = (up * math.cos(incl) + side0 * math.sin(incl)).normalized()
    across = d0.cross(up).normalized() if abs(d0.dot(up)) < 0.999 else side0.cross(up).normalized()
    pts, dirs = [base.copy()], [d0.copy()]
    p, d = base.copy(), d0.copy()
    step = length / segs
    down = Vector((0, -1, 0))
    for i in range(segs):
        t = (i + 1) / segs
        d = (d + down * (droop * step * (0.4 + 1.6 * t))).normalized()
        p = p + d * step
        pts.append(p.copy()); dirs.append(d.copy())
    A, N = [], []
    for i, dd in enumerate(dirs):
        t = i / segs
        a = across - dd * across.dot(dd); a.normalize()
        nrm = a.cross(dd).normalized()
        if nrm.dot(Vector((0, 1, 0))) < 0 and incl < math.radians(100):
            nrm = -nrm; a = -a
        q = Quaternion(dd, roll * t)
        A.append(tuple(q @ a)); N.append(tuple(q @ nrm))
    P = np.array([tuple(x) for x in pts]); A = np.array(A); N = np.array(N)
    v = g['v']
    s = np.clip(v[:, 1] / 4.0 * segs, 0.0, segs - 1e-6)
    i0 = s.astype(np.int64); f = (s - i0)[:, None]
    c = P[i0] * (1 - f) + P[i0 + 1] * f
    a = A[i0] * (1 - f) + A[i0 + 1] * f
    n = N[i0] * (1 - f) + N[i0 + 1] * f
    return c + a * (v[:, 0:1] * k) + n * (v[:, 2:3] * k)


def palm3d(seed, FG):
    """a whole date palm for the stills: trunk, frond bases and spring strands as palm() makes them, and a full crown of real
    fronds (FG: variant -> list of frondgeo geometries). Date palm fronds are stiff: the young stand up in the middle, the older
    spread, only the oldest bend down; a dead one may hang. Returns (Mesh, height, fronds [(points, geometry)])."""
    R = random.Random(seed)
    m = Mesh()
    H = R.uniform(8.5, 15.5)
    top, up = trunk(m, R, H, math.radians(R.uniform(1.0, 7.0)), R.uniform(0.21, 0.25), R.uniform(0.17, 0.20))
    crown = boots(m, R, top, up, 0.30)
    n = R.randint(92, 116)                      # a grown date palm in a garden: about a hundred green leaves
    az0 = R.uniform(0, 2 * math.pi)
    fronds = []
    for i in range(n):
        t = i / (n - 1)
        incl = math.radians(8 + 100 * t ** 0.9 + R.uniform(-6, 6))
        length = R.uniform(3.6, 5.0) * (0.76 + 0.24 * math.sin(math.pi * min(1, t * 1.6)))
        var = 'green' if t < 0.6 else ('weathered' if t < 0.88 else ('yellowing' if R.random() < 0.6 else 'weathered'))
        if t > 0.97 and R.random() < 0.35:
            var = 'dry'; incl = math.radians(150 + R.uniform(-10, 10))
        droop = 0.03 + 0.22 * t
        base = crown + up * (0.30 - 1.25 * t)
        g = R.choice(FG[var])
        pts = bend_frond(g, base, up, az0 + i * GOLD, incl, length, droop, math.radians(R.uniform(-20, 20)))
        fronds.append((pts, g))
    if R.random() < 0.85:
        for j in range(R.randint(3, 7)):
            strands(m, R, crown + up * -0.30, up, az0 + j * 1.9 + R.uniform(-0.3, 0.3), R.uniform(0.25, 0.45), R.uniform(0, 6.283))
    return m, H, fronds
