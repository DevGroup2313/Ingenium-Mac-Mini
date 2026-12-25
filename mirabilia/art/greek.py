"""Mirabilia: the builder's yard for Greece and Rome, and the pieces the ancient cities share."""
from lib import *
import lib


def marble(tone='#fbf3e4'):
    from real import marbled
    return marbled(tone)
def gold(c='#f2bd4b'): return M(c, metal=1, rough=.24, col2='#c9862c', scale=2, contrast=.1)
def paintm(c, r=.8): return M(c, rough=r, ao=.4, col2=mixc(c, '#2a1c18', .28), scale=5, contrast=.3, bump=.25, bscale=22)


def column(x, y, z, h, r, mat=None, style='doric', cap=None, trim=None, n=40, **k):
    mat = mat or marble(); cap = cap or mat
    if style == 'minoan':        # narrower at its foot, a red shaft and a black cushion
        lathe([(r * .74, 0), (r, h * .86)], trim or paintm('#b8371f'), (x, y, z), 32, **k); lathe([(r * 1.0, h * .86), (r * 1.42, h * .89), (r * 1.45, h * .93), (r * 1.05, h * .955)], paintm('#1d1a26', .35), (x, y, z), 32, **k)
        rbox((x, y, z + h * .955), (r * 3, r * 3, h * .045), paintm('#e2b04a'), .02, **k); lathe([(r * 1.1, 0), (r * 1.1, h * .03)], mat, (x, y, z), 32, **k); return
    b = 0
    if style != 'doric': lathe([(r * 1.3, 0), (r * 1.34, h * .015), (r * 1.18, h * .03), (r * 1.26, h * .045), (r * 1.02, h * .06)], cap, (x, y, z), 32, **k); b = h * .055
    P = [(r * (1 - .16 * t + .035 * math.sin(math.pi * t)), b + (h * .91 - b) * t) for t in [i / 10 for i in range(11)]]
    lathe(P, mat, (x, y, z), n, flute=.07, smooth=False, **k)
    if style == 'ionic':
        for s in (-1, 1): tube([(x + s * r * .95 + p[0] * s, y - r * .8, z + h * .935 + p[2]) for p in curl((0, 0, 0), r * .08, r * .44, 1.9, math.pi / 2)], r * .075, trim or cap, **k)
        rbox((x, y, z + h * .945), (r * 2.5, r * 1.7, h * .03), cap, .02, **k)
    else: lathe([(r * .86, h * .91), (r * .9, h * .925), (r * 1.3, h * .955), (r * 1.32, h * .965)], cap, (x, y, z), 40, **k)
    rbox((x, y, z + h * .965), (r * 2.75, r * 2.75, h * .035), cap, .02, **k)


def steps(x, y, z, sx, sy, n, h, d, mat, rz=0, **k):
    """n steps rising inward to the platform."""
    for i in range(n): rbox((x, y, z + i * h), (sx + 2 * d * (n - 1 - i), sy + 2 * d * (n - 1 - i), h), mat, .025, (0, 0, rz), 2, **k)


def meander(x0, x1, y, z, s, mat, d=.04, **k):
    """The Greek key, laid along a wall face."""
    b = Batch(); n = max(1, int((x1 - x0) / (s * 1.25))); w = (x1 - x0) / n; t = s * .13
    for i in range(n):
        x = x0 + i * w
        for (a, c, e, f) in ((0, 0, .8, 1), (0, 0, 1, .13), (.0, .87, .8, .13), (.67, .3, .13, .6), (.33, .3, .47, .13)):
            pass
        for (px, pz, sx, sz) in ((0, .0, w / s, .12), (0, .88, .82, .12), (.70, .3, .12, .7), (.3, .3, .5, .12), (.3, .3, .12, .3), (0, 0, .12, 1)):
            b.box(x + (px + sx / 2) * s, y, z + pz * s, sx * s, d, sz * s, '#ffffff')
    return obj('meander', mesh(np.concatenate(b.v), b.f), mat, **k)


def temple(x, y, z, w=8, cols=6, h=4.2, depth=10, side=9, rz=0, mat=None, style='doric', roof='#c9603f', frieze='#2f5e9e', met='#b43a2c', trim='#f2bd4b', stepn=3, door=True, lit=False):
    """A temple front with its depth, built at the origin and then turned: colour on its frieze as the Greeks had it."""
    ob0 = set(bpy.data.objects); m = mat or marble(); r = w / cols * .19; g = gold(trim); sh = .22
    steps(0, 0, 0, w + .9, depth + .9, stepn, sh, .28, m); b = stepn * sh; sp = (w - 2 * r) / (cols - 1); ys = -depth / 2 + r * 1.2
    for i in range(cols):
        column(-w / 2 + r + i * sp, ys, b, h, r, m, style, None, g if style == 'ionic' else None)
    sp2 = (depth - 2.4 * r) / (side - 1)
    for j in range(1, side):
        for s in (-1, 1): column(s * (w / 2 - r), ys + j * sp2, b, h, r, m, style, None, None, 20)
    rbox((0, .6, b), (w - 4.2 * r, depth - 3.2, h), M(mixc('#efe0cc', roof, .12), rough=.8, ao=.8), .02)
    if door:
        rbox((0, ys + 1.85 - .05 + .3, b), (w * .23, .1, h * .8), g, .03); rbox((0, ys + 1.78 + .3, b), (w * .19, .1, h * .76), lamp('#ffb14a', .25, 7) if lit else M('#3a2130', rough=.5), .02)
    e = b + h; rbox((0, 0, e), (w + .14, depth + .1, h * .085), m, .015); rbox((0, 0, e + h * .085), (w + .06, depth + .02, h * .1), paintm(frieze), .01)
    n = cols * 2 - 1
    for i in range(n):
        px = -w / 2 + r + i * (w - 2 * r) / (n - 1); rbox((px, -depth / 2 - .02, e + h * .085), (r * .95, .1, h * .1), m, .008)
        if i < n - 1: rbox((px + (w - 2 * r) / (n - 1) / 2, -depth / 2 - .0, e + h * .1), (r * .7, .06, h * .07), g if i % 2 else paintm(met), .01)
    q = e + h * .185; rbox((0, 0, q), (w + .5, depth + .5, h * .035), m, .015); q += h * .035; ph = w * .15
    extrude([(-w / 2 - .25, 0), (w / 2 + .25, 0), (0, ph)], .1, paintm(frieze), (0, -depth / 2 + .1, q))
    for s in (-1, 1):
        a = math.atan2(ph, w / 2 + .25); L = math.hypot(ph, w / 2 + .25); rbox((s * (w / 4 + .12), 0, q + ph / 2 - .02), (L + .12, depth + .5, .11), M(roof, rough=.7, ao=.5, wave=(3.2, 0), col2=mixc(roof, '#5a2020', .4), scale=1.5), .01, (0, s * a, 0)); rbox((s * (w / 4 + .12), -depth / 2 - .2, q + ph / 2 + .0), (L + .16, .16, .15), m, .02, (0, s * a, 0))
    lathe([(.001, 0), (.2, .02), (.26, .16), (.12, .3), (.05, .45), (.001, .7)], g, (0, -depth / 2 - .1, q + ph + .06), 20, w * .08)
    for s in (-1, 1): tube([(s * (w / 2 + .1) + s * p[0], -depth / 2 - .1, q + .32 * w * .08 + p[2]) for p in curl((0, 0, 0), .02, w * .035, 1.5, -math.pi / 2)], w * .008, g)
    sphere((0, -depth / 2 + .02, q + ph * .42), ph * .27, g, (1, .25, 1), 32)
    for i in range(12): a = i * TAU / 12; rbox((math.cos(a) * ph * .4, -depth / 2 + .02, q + ph * .42 + math.sin(a) * ph * .4 - .03), (ph * .12, .05, .05), g, .01, (0, -a, 0))
    T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z')
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - ob0: o.matrix_world = T @ o.matrix_world


def fire(x, y, z, s=1.0, col='#ffa53d', e=None, **k):
    """Flames: nested tongues of light, and the lamp they cast."""
    on = 1 if lib.NIGHT else .45
    for i, (c, q, w) in enumerate((('#ff5a1c', 1.0, 7), ('#ff9d2e', .72, 12), ('#ffe08a', .42, 22))):
        lathe([(.001, 0), (.2 * q, .05), (.27 * q, .2), (.2 * q, .45), (.08 * q, .75), (.001, 1.0 * (q + .1))], M(c, emit=w * on, rough=1), (x + (i - 1) * .02, y - i * .04, z), 18, s, **k)
        if i < 2: lathe([(.001, 0), (.1 * q, .05), (.13 * q, .16), (.07 * q, .4), (.001, .62 * q)], M(c, emit=w * on, rough=1), (x + .13 * s, y - i * .04, z), 14, s, **k); lathe([(.001, 0), (.1 * q, .05), (.12 * q, .14), (.06 * q, .34), (.001, .52 * q)], M(c, emit=w * on, rough=1), (x - .13 * s, y - i * .04, z), 14, s, **k)
    point((x, y - .15 * s, z + .7 * s), e if e is not None else (420 if lib.NIGHT else 40) * s * s, col, .25 * s)


def tripod(x, y, z, s=1.0, lit=True, **k):
    """The golden tripod."""
    g = gold(); 
    for i in range(3): a = i * TAU / 3 + .5; tube([(x + math.cos(a) * .42 * s, y + math.sin(a) * .42 * s, z), (x + math.cos(a) * .24 * s, y + math.sin(a) * .24 * s, z + .5 * s), (x + math.cos(a) * .36 * s, y + math.sin(a) * .36 * s, z + 1.1 * s)], .035 * s, g, **k)
    torus((x, y, z + .55 * s), .25 * s, .02 * s, g, **k); lathe([(.05, .9), (.3, .95), (.46, 1.08), (.5, 1.2), (.44, 1.2), (.3, 1.06), (.001, 1.02)], g, (x, y, z), 40, s, **k)
    if lit: fire(x, y, z + 1.1 * s, s * .9)


def amphora(x, y, z, s=1.0, clay='#c8622f', fig='#1f1518', seed=0, **k):
    P = [(.001, 0), (.13, 0), (.1, .05), (.2, .25), (.33, .55), (.35, .75), (.27, .95), (.12, 1.08), (.1, 1.25), (.17, 1.32), (.17, 1.36), (.1, 1.36)]
    lathe(P, M(clay, rough=.35, coat=.3), (x, y, z), 40, s, **k)
    for a, b in ((.18, .24), (.5, .82), (1.1, 1.2)): lathe([(np.interp(t, [p[1] for p in P[1:]], [p[0] for p in P[1:]]) + .004, t) for t in np.linspace(a, b, 8)], M(fig, rough=.3, coat=.4), (x, y, z), 40, s, **k)
    for t in (.61, .71): torus((x, y, z + t * s), .352 * s, .009 * s, M(clay, rough=.4), **k)
    for q in (-1, 1): tube([(x + q * .28 * s, y, z + .92 * s), (x + q * .38 * s, y, z + 1.15 * s), (x + q * .24 * s, y, z + 1.3 * s), (x + q * .12 * s, y, z + 1.28 * s)], .025 * s, M(fig, rough=.3, coat=.4), **k)


def house(b, x, y, z, w, d, h, wall, roof, rz=0, kind='gable', win=None, lit=.5, r=None, floors=1):
    """One small house into a Batch; its lit windows into another."""
    r = r or random; b.box(x, y, z, w, d, h, wall, rz)
    if kind == 'gable': b.gable(x, y, z + h, w, d, d * .42, roof, rz, w * .06)
    elif kind == 'hip': b.pyr(x, y, z + h, w * 1.12, d * 1.12, w * .4, roof, rz, .15)
    elif kind == 'dome': b.dome(x, y, z + h, min(w, d) * .46, min(w, d) * .46, roof, 12, 4)
    elif kind == 'spire': b.pyr(x, y, z + h, w * 1.1, d * 1.1, h * 1.1, roof, rz, 0)
    else: b.box(x, y, z + h, w * 1.05, d * 1.05, h * .06, roof, rz)
    if win is not None:
        for fl in range(floors):
            for i in range(max(1, int(w / .32))):
                if r.random() > lit: continue
                n = max(1, int(w / .32)); u = (i + .5) / n * w - w / 2; zz = z + h * (fl + .42) / floors; c, s = math.cos(rz), math.sin(rz); v = -d / 2 - .012
                win.box(x + u * c - v * s, y + u * s + v * c, zz, w / n * .36, .02, h / floors * .36, '#ffffff', rz)
