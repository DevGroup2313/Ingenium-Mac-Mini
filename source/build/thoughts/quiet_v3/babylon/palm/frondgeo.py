"""A date palm's frond as real geometry (the same modelling as frond.py, which renders it flat into the live city's atlas), for the
stills path-traced in Blender: every leaflet a folded strip standing at its own angle out of the rachis's plane, so the crown is
full and has depth from every side. No bpy here: numpy arrays out.

    build(variant, seed, nseg=6, nr=30) -> dict(v (N,3), f (M,4), col (N,3) linear, mat (M,) 0 leaflet 1 rachis 2 spine)

The cell: x across (-0.5 .. 0.5), y along the rachis (0 at the base .. 4.0 at the tip), z up from the leaf's upper side."""
import math, random
import numpy as np

W, L = 1.0, 4.0
VARIANTS = ['green', 'weathered', 'yellowing', 'dry']


def srgb(r, g, b):
    f = lambda c: (c / 255.0) / 12.92 if c / 255.0 <= 0.04045 else (((c / 255.0) + 0.055) / 1.055) ** 2.4
    return np.array((f(r), f(g), f(b)))


def _norm(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-12 else v


def build(var='green', seed=7, nseg=6, nr=30):
    R = random.Random(seed * 1000 + VARIANTS.index(var))
    LEAF = {'green': srgb(92, 112, 80), 'weathered': srgb(100, 114, 70), 'yellowing': srgb(150, 140, 76), 'dry': srgb(132, 104, 70)}[var]
    TIP_DRY = srgb(150, 122, 80)
    RACH0 = srgb(140, 112, 76) if var == 'dry' else srgb(168, 158, 104)
    RACH1 = srgb(124, 98, 66) if var == 'dry' else srgb(112, 124, 78)
    SPINE = srgb(150, 120, 82) if var == 'dry' else srgb(176, 162, 104)
    V, F, C, Mt = [], [], [], []

    def jitter(c, k):
        v = 1.0 + R.uniform(-k, k); h = R.uniform(-k, k) * 0.6
        return np.array((c[0] * v * (1 + h), c[1] * v, c[2] * v * (1 - h)))

    def quad_strip(rows, colours, mi):
        base = len(V)
        nc = len(rows[0])
        for row, cr in zip(rows, colours):
            for j, p in enumerate(row):
                V.append(p); C.append(cr[j] if isinstance(cr, list) else cr)
        for i in range(len(rows) - 1):
            for j in range(nc - 1):
                a = base + i * nc + j
                F.append((a, a + 1, a + nc + 1, a + nc)); Mt.append(mi)

    def rachis_half(s):
        return 0.5 * (0.075 * (1 - s) ** 0.85 + 0.006)

    # the rachis: flat-topped, rounded at its sides, tapering
    rows, cols = [], []
    for i in range(nr + 1):
        s = i / nr; y = 0.02 + s * (L - 0.06)
        half = rachis_half(s); hgt = 0.55 * half
        row = []
        for k in range(7):
            a = math.pi * k / 6.0
            x = -math.cos(a) * half
            z = math.sin(a) * hgt + 0.012 * (1 - s)
            if 2 <= k <= 4:
                z = hgt * 0.96 + 0.012 * (1 - s)
            row.append((x, y, z))
        rows.append(row); cols.append(RACH0 + (RACH1 - RACH0) * s ** 0.7)
    quad_strip(rows, cols, 1)

    def leaflet(s, side, length, ang, elev, width, fold, colour, torn=0.0, droop=0.0, curl=0.0, tipdry=0.0, mi=0):
        y0 = 0.02 + s * (L - 0.06)
        x0 = side * rachis_half(s) * 0.85
        base = np.array((x0, y0, 0.012 * (1 - s) + 0.01))
        d = _norm(np.array((side * math.sin(ang) * math.cos(elev), math.cos(ang) * math.cos(elev), math.sin(elev))))
        up = np.array((0.0, 0.0, 1.0))
        across = _norm(np.cross(d, up)) if abs(d[2]) < 0.98 else np.array((1.0, 0.0, 0.0))
        nrm = _norm(np.cross(across, d))
        if nrm[2] < 0:
            nrm = -nrm
        n = nseg
        if torn > 0:
            length *= (1.0 - torn)
        rows, cols = [], []
        for i in range(n + 1):
            t = i / n
            p = base + d * (length * t) - nrm * (droop * length * t * t)
            w = width * min(1.0, t * 9.0 + 0.15) * max(0.0, 1.0 - t ** 2.2) ** 0.6   # linear, then drawn to a sharp point
            if torn > 0 and i == n:
                w = width * 0.25
            f = fold + curl * t
            hw = 0.5 * w
            lx = across * (-hw * math.cos(f)) + nrm * (hw * math.sin(f))
            rx = across * (hw * math.cos(f)) + nrm * (hw * math.sin(f))
            rows.append([tuple(p + lx), tuple(p + nrm * 0.0008), tuple(p + rx)])
            c = colour + (TIP_DRY - colour) * max(0.0, (t - (1.0 - tipdry)) / max(tipdry, 1e-3)) if tipdry > 0 else colour
            mid = np.array((c[0] * 1.22, c[1] * 1.17, c[2] * 1.03))
            edge = c * 0.93
            cols.append([edge, mid, edge])
        quad_strip(rows, cols, mi)

    S_SP0, S_LF0 = 0.05, 0.22
    s = S_SP0
    while s < S_LF0:
        for side in (-1, 1):
            k = (s - S_SP0) / (S_LF0 - S_SP0)
            ln = 0.05 + 0.13 * k + R.uniform(-0.02, 0.02)
            leaflet(s + R.uniform(-0.004, 0.004), side, ln, math.radians(R.uniform(28, 55)), math.radians(R.uniform(-35, 45)),
                    0.006 + 0.008 * k, math.radians(70), jitter(SPINE, 0.08), mi=2)
        s += R.uniform(0.010, 0.016)
    dry = var == 'dry'
    s = S_LF0
    while s < 0.985:
        k = (s - S_LF0) / (1.0 - S_LF0)
        gsize = R.choice((2, 2, 3, 3, 4))
        tone = R.uniform(0.94, 1.06)
        for g in range(gsize):
            for side in (-1, 1):
                if var in ('weathered', 'dry') and R.random() < (0.05 if var == 'weathered' else 0.10):
                    continue
                length = (0.20 + 0.42 * math.sin(math.pi * min(1.0, k * 1.15) ** 0.75)) * R.uniform(0.92, 1.06)
                if k > 0.92:
                    length *= 1.0 - (k - 0.92) * 5.0
                ang = math.radians(R.uniform(36, 48) - 10 * k)
                elev = math.radians((35, -8, 14, -20)[g % 4] + R.uniform(-8, 8)) * (1.0 - 0.6 * k)
                width = 0.026 * (1.0 - 0.40 * k) * R.uniform(0.9, 1.1)
                fold = math.radians(R.uniform(28, 40) if not dry else R.uniform(45, 70))
                colour = jitter(LEAF, 0.07) * tone
                tipdry = 0.0
                if var == 'weathered' and R.random() < 0.22:
                    tipdry = R.uniform(0.08, 0.25)
                if var == 'yellowing':
                    colour = colour + (srgb(120, 124, 84) - colour) * R.uniform(0.0, 0.5) * (1 - k); tipdry = R.uniform(0.0, 0.3)
                torn = R.uniform(0.15, 0.5) if (var in ('weathered', 'dry') and R.random() < (0.06 if var == 'weathered' else 0.18)) else 0.0
                leaflet(s + g * 0.0045 + R.uniform(-0.002, 0.002), side, length, ang, elev, width, fold, colour, torn=torn,
                        droop=(0.10 if not dry else 0.22) * R.uniform(0.5, 1.2), curl=math.radians(25) if dry else 0.0, tipdry=tipdry)
        s += gsize * 0.0045 + R.uniform(0.010, 0.022) * (1.0 - 0.35 * k)
    for side in (-1, 1):
        leaflet(0.985, side, 0.16, math.radians(14), math.radians(8), 0.012, math.radians(34), jitter(LEAF, 0.05))
    return dict(v=np.array(V, dtype=np.float64), f=np.array(F, dtype=np.int64), col=np.array(C, dtype=np.float64),
                mat=np.array(Mt, dtype=np.int64))


if __name__ == '__main__':
    import time
    for var in VARIANTS:
        t0 = time.time(); g = build(var, 7)
        print(var, 'verts', len(g['v']), 'quads', len(g['f']), 'leaf quads', int((g['mat'] == 0).sum()), '%.2f s' % (time.time() - t0))
