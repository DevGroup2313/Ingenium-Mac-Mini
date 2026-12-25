"""Mirabilia: the houses, temples, stoas and walls, raised with arch.Build in scanned stone, plaster, wood and tile."""
import math, random
import numpy as np
from arch import *
from true import mat
import lib
from lib import M, lamp, rgb, mixc, obj

GOLD = '#d9a441'


def stuff(kind, **k):
    """The materials, each with its true colour. White marble is not white: about four fifths of the light comes back."""
    n = lib.NIGHT; LIME = ['#d9d0bd', '#cfc4ad', '#e2dac8', '#c4b698', '#d6cbb4', '#bfb39c', '#ddd2bc']; K = dict(
        marble=lambda: mat('marble_01', 2.6, '#e8e4da', .25, .9, .5, .45, tint=True, grime=('#7d705a', .6, .7), drip=.30, stain=('#cfc3a8', 5, .45), coat=.05),
        statue=lambda: mat('marble_01', 1.4, '#e9e5dc', .25, .9, .35, .5, grime=('#7d705a', .25, .75), drip=.35, stain=('#c9bc9e', 1.6, .4), coat=.05),
        ashlar=lambda: mat('large_sandstone_blocks_01', 7.5, '#d2c8b4', .85, 1.35, 1.6, .92, tint=True, coord='M', grime=('#6a5c46', 1.2, .7), drip=.55, stain=('#a08c6a', 9, .55), moss=('#6f7440', .55)),
        palace=lambda: mat('large_sandstone_blocks_01', 8.5, '#e3dccb', .6, 1.0, 1.4, .85, tint=True, coord='M', grime=('#7a6a50', 1.0, .55), drip=.40, stain=('#c2ad86', 9, .40), moss=('#7a7f4a', .25)),
        rough=lambda: mat('medieval_blocks_05', 5.0, '#c9b998', .85, 1.2, 1.6, .92, tint=True, coord='M', grime=('#5c4c36', 1.0, .7), drip=.45, stain=('#9a835e', 8, .5), moss=('#666d38', .5)),
        rubble=lambda: mat('yellow_stone_wall', 4.2, '#cdbb98', .85, 1.2, 1.6, .92, tint=True, coord='M', grime=('#5f4e36', 1.0, .7), drip=.4, stain=('#a48c64', 6, .5), moss=('#666d38', .4)),
        blocks=lambda: mat('marble_rock_01' if False else 'rock_boulder_dry', 3.4, '#d6ccb9', .4, 1.2, 1.1, .85, tint=True, coord='M', brick=(1.5, .62, .018, .16, LIME), grime=('#6a5c46', .9, .7), drip=.45, stain=('#a8946e', 8, .5), moss=('#6f7440', .35)),
        plaster=lambda: mat('red_plaster_weathered', 4.2, None, .25, 1.3, 1.2, .92, tint=True, coord='M', pal=['#efe8d8', '#e2c793', '#f0ebe0', '#dcb981', '#ece0bf', '#efeade', '#ebe0c8', '#e4ca92', '#d2a27c', '#efe9de', '#e8dab8', '#dfc498'], grime=('#6f583c', .9, .75), drip=.7, blotch=('#b99c74', 1.7, .6), stain=('#b79e78', 5, .5), vary=.06, under=('yellow_stone_wall', 3.0, '#bfa57c', .30)),
        tile=lambda: mat('clay_roof_tiles_02', 5.0, None, .15, .5, .15, .82, tint=True, pal=['#b4694a', '#a85c3c', '#c07a55', '#ad6846', '#bb7048', '#9f5638'], blotch=('#8c8a5c', 1.6, .5), vary=.08),
        mtile=lambda: mat('marble_01', 2.6, '#ddd0bb', .2, .8, .2, .6, tint=True, blotch=('#a89878', 1.6, .5)),
        wood=lambda: mat('weathered_brown_planks', 1.5, '#7a5638', .5, 1.1, 1.0, .8, tint=True),
        floor=lambda: mat('marble_01', 2.4, '#d6cfc0', .4, 1.3, .6, .42, tint=True, grime=('#5f5540', .10, .8), stain=('#a99a7c', 3.2, .75), blotch=('#c2b596', 1.1, .5), coat=.06),
        blue=lambda: mat('painted_plaster_wall', 2.2, '#33608f', .1, .9, .5, .75, tint=True, grime=('#5a4a3a', .4, .5), drip=.2),
        red=lambda: mat('painted_plaster_wall', 2.2, '#94392a', .1, .9, .5, .75, tint=True, grime=('#4a3a2a', .4, .5), drip=.2),
        gold=lambda: M(GOLD, rough=.27, metal=1, key='goldT'), bronze=lambda: M('#8a6234', rough=.42, metal=1, col2='#4f6a55', scale=5, key='bronzeT'),
        dark=lambda: M('#15110e', rough=1, key='darkT'), lit=lambda: M('#ffb45c', emit=9 if n else 0, ecol='#ff9a3c', rough=1, key='litT') if n else M('#1c1713', rough=1, key='darkT2'),
        shutter=lambda: mat('weathered_brown_planks', 1.2, None, .1, 1.0, .8, .75, tint=True, pal=['#3f6f86', '#5a7a5c', '#7a4f34', '#4f6f9a', '#8a3f2c', '#6b8a86']),
        cloth=lambda: mat('fabric_pattern_07' if False else 'rough_linen', 1.0, None, .1, 1.0, .5, .95, tint=True, pal=['#b8402f', '#d8a24a', '#e6dcc6', '#2f5d8c', '#8a3f5c']))
    return K[kind]()


# ---------------------------------------------------------------- the orders
def column(b, x, y, z, h, r, m, order='doric', cap=None, trim=None, seg=None, c=1.0):
    """A true column: Doric with twenty sharp flutes, Ionic with a base and scrolls, Corinthian with two rows of leaves."""
    cap = cap or m; trim = trim or cap
    if order == 'doric':
        n = seg or 80; e = [(1 - .20 * t - .012 * math.sin(math.pi * t) * -1.6, t) for t in np.linspace(0, 1, 9)]; H = h - r * .98; b.lathe([(r * a, H * t) for a, t in e], m, x, y, z, n, flute=20, deep=.085, c=c); q = r * .80
        b.lathe([(q, 0), (q * 1.02, r * .04), (q * .98, r * .06), (q * 1.05, r * .10), (q * 1.32, r * .30), (q * 1.48, r * .44), (q * 1.50, r * .50), (q * 1.44, r * .54)], cap, x, y, z + H, 40, c=c); b.box(x, y, z + H + r * .54, r * 2.52, r * 2.52, r * .44, cap, bev=r * .04, c=c)
    else:
        n = seg or 72; b.box(x, y, z, r * 2.7, r * 2.7, r * .30, m, bev=r * .03, c=c); b.lathe([(r * 1.32, .30 * r), (r * 1.38, .40 * r), (r * 1.32, .52 * r), (r * 1.14, .58 * r), (r * 1.10, .70 * r), (r * 1.16, .78 * r), (r * 1.24, .86 * r), (r * 1.16, .96 * r), (r * 1.02, 1.0 * r), (r, 1.06 * r)], m, x, y, z, 48, c=c); z0 = z + r * 1.06
        if order == 'ionic':
            H = h - r * 1.06 - r * .86; b.lathe([(r * (1 - .15 * t ** 1.4), H * t) for t in np.linspace(0, 1, 7)], m, x, y, z0, n, flute=24, deep=.095, c=c); zc = z0 + H; b.lathe([(r * .87, 0), (r * .95, r * .06), (r * .88, r * .12), (r * 1.10, r * .30), (r * 1.02, r * .36)], trim, x, y, zc, 32); b.box(x, y, zc + r * .34, r * 2.1, r * 1.7, r * .24, cap, bev=r * .05, c=c); b.box(x, y, zc + r * .60, r * 2.25, r * 2.25, r * .16, cap, bev=r * .04, c=c)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    P = []; cx, cz = x + sx * r * 1.06, zc + r * .20; k = 26
                    for i in range(k): t = i / (k - 1); a = math.pi / 2 - sx * t * 2.4 * TAU; q = r * .40 * (1 - t) ** .8 + r * .045; P.append((cx + math.cos(a) * q, y + sy * r * .86, cz + math.sin(a) * q))
                    ribbon(b, P, r * .075, r * .10, cap, sy)
                b.lathe([(r * .30, -r * .82), (r * .24, -r * .3), (r * .22, 0), (r * .24, r * .3), (r * .30, r * .82)], cap, 0, 0, 0, 16) if False else None
                with b.at(np.array(Matrix.Translation((x + sx * r * 1.06, y, zc + r * .20)) @ Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4())): b.lathe([(.001, -r * .84), (r * .40, -r * .84), (r * .34, -r * .4), (r * .27, 0), (r * .34, r * .4), (r * .40, r * .84), (.001, r * .84)], cap, seg=20)
        else:
            H = h - r * 1.06 - r * 2.3; b.lathe([(r * (1 - .15 * t ** 1.4), H * t) for t in np.linspace(0, 1, 7)], m, x, y, z0, n, flute=24, deep=.095, c=c); zc = z0 + H; b.lathe([(r * .86, 0), (r * .94, r * .06), (r * .86, r * .12), (r * .84, r * 1.0), (r * 1.0, r * 1.7), (r * 1.22, r * 1.95)], cap, x, y, zc, 32, c=c)
            for row, (n_, z1, hh, w, o) in enumerate(((8, .10, .95, .62, 0), (8, .12, 1.55, .60, .5), (4, .9, 1.15, .5, .5))):
                for i in range(n_): a = (i + o) * TAU / n_ + (TAU / 8 if row == 2 else 0); leaf(b, x, y, zc + r * z1, r * (.88 if row < 2 else .92), a, r * hh, r * w, cap, r * (.34 if row < 2 else .62))
            for i in range(4): b.box(x, y, zc + r * 1.98, r * 2.35, r * 2.35, r * .26, cap, bev=r * .05, c=c) if i == 0 else None
    return b


def ribbon(b, P, w, d, m, side=-1):
    """A scroll's band: a narrow strip that stands proud of the face."""
    P = np.array(P); n = len(P); D = np.gradient(P, axis=0); D /= np.linalg.norm(D, axis=1)[:, None]; N = np.stack([-D[:, 2], 0 * D[:, 0], D[:, 0]], 1); e = np.array([0, side * d * .5, 0]); v = np.concatenate([P - N * w * .5 - e, P - N * w * .5 + e, P + N * w * .5 + e, P + N * w * .5 - e]); f = [(k * n + i, k * n + i + 1, ((k + 1) % 4) * n + i + 1, ((k + 1) % 4) * n + i) for k in range(4) for i in range(n - 1)]; b.add(v, f, m, 1.0, True); b.add(v, [q[::-1] for q in f], m, 1.0, True)


def leaf(b, x, y, z, r, a, h, w, m, out):
    """One acanthus leaf, lobed, curling over at its tip."""
    nx, ny = 7, 9; v = []; c, s = math.cos(a), math.sin(a)
    for j in range(ny):
        t = j / (ny - 1); o = r + .02 * h + out * max(0, t - .45) ** 1.6 * 2.2; zz = z + h * (t if t < .86 else .86 - (t - .86) * 1.4); ww = w * .5 * (math.sin(math.pi * min(1, .12 + t * .88)) ** .6) * (1 + .16 * math.sin(t * 22))
        for i in range(nx): u = i / (nx - 1) * 2 - 1; q = o - .10 * w * u * u + .05 * w * (1 - abs(u)) ** 3; v.append((x + c * q - s * u * ww, y + s * q + c * u * ww, zz))
    f = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]; b.add(v, f, m, 1.0, True)


def crown(b, pts, z, h, m, closed=True, trim=None):
    """A cornice: fillet, hollow, dentils' shelf, drip and lip, along a path of corners."""
    q = h; b.run([(-.4 * q, 0), (0, 0), (.05 * q, .10 * q), (.16 * q, .22 * q), (.20 * q, .34 * q), (.46 * q, .40 * q), (.52 * q, .44 * q), (.52 * q, .66 * q), (.60 * q, .72 * q), (.72 * q, .92 * q), (.72 * q, 1.0 * q), (-.4 * q, 1.0 * q)], [(x, y, z) for x, y in pts], m, closed)
    return b


def entab(b, w, d, z, D, m, order='doric', bays=(6, 13), frieze=None, metope=None, trim=None, shields=False):
    """Architrave, frieze and cornice round a colonnade w by d; D is the column's diameter. Returns the height it reaches."""
    x, y = w / 2, d / 2; A = D * .74; F = D * .78; R = [(-x, -y), (x, -y), (x, y), (-x, y)]; o = D * .46
    if order == 'doric':
        for zz, hh, q in ((z, A, o), (z + A, D * .09, o + D * .07)):
            for (cx, cy, ww, dd) in ((0, -y, w + 2 * q, 2 * q), (0, y, w + 2 * q, 2 * q), (-x, 0, 2 * q, d - 2 * q), (x, 0, 2 * q, d - 2 * q)): b.box(cx, cy, zz, ww, dd, hh, m, bev=D * .012)
        z1 = z + A + D * .09
        for (cx, cy, ww, dd) in ((0, -y, w + 2 * o - .06, 2 * o - .06), (0, y, w + 2 * o - .06, 2 * o - .06), (-x, 0, 2 * o - .06, d - 2 * o), (x, 0, 2 * o - .06, d - 2 * o)): b.box(cx, cy, z1, ww, dd, F, metope or m)
        for side in range(4):
            n = (bays[0], bays[1], bays[0], bays[1])[side]; L = (w, d, w, d)[side]
            with b.at(0, 0, z1, side * math.pi / 2):
                yy = -((y, x, y, x)[side]) - o + .03
                for i in range(2 * (n - 1) + 1):
                    u = -L / 2 + i * L / (2 * (n - 1)); u = max(-L / 2 - o + D * .28, min(L / 2 + o - D * .28, u)) if i in (0, 2 * (n - 1)) else u
                    for k in (-1, 0, 1): b.box(u + k * D * .175, yy - D * .035, 0, D * .13, D * .10, F * .88, frieze or m, bev=D * .025)
                    b.box(u, yy - D * .02, 0, D * .54, D * .05, F, frieze or m); b.box(u, yy - D * .045, F * .88, D * .56, D * .12, F * .12, m); b.box(u, yy - D * .10 + .03, -D * .16, D * .54, D * .10, D * .05, m); [b.lathe([(D * .022, 0), (D * .032, -D * .05), (.001, -D * .05)], m, u + (g - 2.5) * D * .088, yy - D * .08, -D * .16, 6) for g in range(6)]
                    if shields and i < 2 * (n - 1) and trim: disc_(b, u + L / (4 * (n - 1)), yy, F * .47, D * .26, trim, side)
        z2 = z1 + F
        for side in range(4):                                             # the slabs under the cornice
            n = 4 * ((bays[0], bays[1], bays[0], bays[1])[side] - 1) + 1; L = (w, d, w, d)[side]
            with b.at(0, 0, z2, side * math.pi / 2):
                for i in range(n): b.box(-L / 2 + i * L / (n - 1), -((y, x, y, x)[side]) - o - D * .20, -.0 * D, D * .40, D * .34, D * .055, frieze or m)
        q = o; crown(b, [(-x - q, -y - q), (x + q, -y - q), (x + q, y + q), (-x - q, y + q)], z2 + D * .04, D * .58, m); return z2 + D * .62
    for k, (hh, q) in enumerate(((D * .26, o - .05), (D * .26, o), (D * .28, o + .05))):
        for (cx, cy, ww, dd) in ((0, -y, w + 2 * q, 2 * q), (0, y, w + 2 * q, 2 * q), (-x, 0, 2 * q, d - 2 * q), (x, 0, 2 * q, d - 2 * q)): b.box(cx, cy, z + [0, .26, .52][k] * D, ww, dd, hh, m, bev=D * .01)
    z1 = z + D * .80; F = D * .72
    for (cx, cy, ww, dd) in ((0, -y, w + 2 * o, 2 * o), (0, y, w + 2 * o, 2 * o), (-x, 0, 2 * o, d - 2 * o), (x, 0, 2 * o, d - 2 * o)): b.box(cx, cy, z1, ww, dd, F, frieze or m)
    z2 = z1 + F
    for side in range(4):
        L = (w, d, w, d)[side] + 2 * o; n = int(L / (D * .30))
        with b.at(0, 0, z2, side * math.pi / 2):
            for i in range(n): b.box(-L / 2 + (i + .5) * L / n, -((y, x, y, x)[side]) - o - D * .08, 0, L / n * .58, D * .18, D * .16, m)
    crown(b, [(-x - o, -y - o), (x + o, -y - o), (x + o, y + o), (-x - o, y + o)], z2 + D * .14, D * .52, m); return z2 + D * .66


def disc_(b, u, y, z, r, m, side=0):
    with b.at(np.array(Matrix.Translation((u, y, z)) @ Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4())): b.lathe([(r, 0), (r, r * .10), (r * .88, r * .13), (r * .84, r * .08), (r * .4, r * .20), (.001, r * .30)], m, seg=28)


def steps_(b, w, d, z, n, rise, tread, m, c=1.0):
    for i in range(n): k = (n - 1 - i) * tread * 2; b.box(0, 0, z + i * rise, w + k, d + k, rise, m, bev=.02, c=c)
    return z + n * rise


def temple(cols=(6, 11), D=1.0, order='doric', seed=0, roofm='tile', ratio=None, gap=None, door=True, paint=True, shields=False, base=3, statues=(), figs=None, rise=.34, cella=True, acro=True, link=False):
    """A peripteral temple with its front to the south. D is the lower diameter of a column; everything follows from it."""
    b = Build(seed); m = stuff('marble'); g = stuff('gold'); H = D * (ratio or (5.7 if order == 'doric' else 9.2 if order == 'ionic' else 9.8)); s = D * (gap or 2.35); w, d = s * (cols[0] - 1), s * (cols[1] - 1); bl, rd = (stuff('blue'), stuff('red')) if paint else (m, m); z = steps_(b, w + D * 1.5, d + D * 1.5, 0, base, D * rise, D * .42, m)
    for i in range(cols[0]):
        for j in range(cols[1]):
            if i in (0, cols[0] - 1) or j in (0, cols[1] - 1): column(b, -w / 2 + i * s, -d / 2 + j * s, z, H, D / 2, m, order, None, g if order != 'doric' and paint else None, seg=None if j < 3 else 40, c=b.r.uniform(.93, 1.05))
    if cella:
        cw, cd = w - s * 1.5, d - s * 2.4; a = stuff('ashlar') if False else m; b.box(0, 0, z, cw + D * .3, cd + D * .3, D * .3, m, bev=.02); dw, dh = cw * .30, H * .72
        with b.at(0, -cd / 2, z + D * .3): b.wall(cw, H - D * .3, a, [(0, dw, 0, dh)], D * .5, stuff('lit')); [b.box(sx * (dw / 2 + D * .16), -.06, 0, D * .32, D * .22, dh + D * .1, m, bev=.02) for sx in (-1, 1)]; b.box(0, -.08, dh, dw + D * .9, D * .34, D * .34, m, bev=.03); (([b.box(sx * dw * .30, D * .30, 0, dw * .40, D * .08, dh, stuff('bronze'), bev=.02, rz=sx * .0) for sx in (-1, 1)]) if door else None)
        with b.at(0, cd / 2, z + D * .3, math.pi): b.wall(cw, H - D * .3, a)
        for sg in (-1, 1):
            with b.at(sg * cw / 2, 0, z + D * .3, sg * math.pi / 2): b.wall(cd, H - D * .3, a)
        for x in (-cw * .5 + D * .5, -cw * .17, cw * .17, cw * .5 - D * .5): column(b, x, -cd / 2 - s * .62, z + D * .3, H - D * .3, D * .44, m, order, None, None)
    b.box(0, 0, z + H - D * .05, w, d, D * .12, stuff('wood') if False else m); zt = entab(b, w, d, z + H, D, m, order, cols, bl if order == 'doric' else bl, rd, g, shields); o = D * (.46 + .42); P = .25; W2 = w / 2 + o; ped = W2 * P; rf = stuff(roofm); rise_ = ped
    for sg in (-1, 1):                                                    # the pediments
        with b.at(0, sg * (d / 2 + o), zt, 0 if sg < 0 else math.pi):
            b.add([(-W2 + D * .5, D * .62, 0), (W2 - D * .5, D * .62, 0), (0, D * .62, ped - D * .12)], [(0, 1, 2)], bl); b.box(0, D * .45, 0, 2 * W2, D * .9, D * .10, m, bev=.02)
            for q in (-1, 1):
                L = math.hypot(W2, ped); a = math.atan2(ped, W2)
                with b.at(np.array(Matrix.Translation((q * W2, D * .32, D * .06)) @ Euler((0, q * a * 1, 0)).to_matrix().to_4x4())): b.box(-q * L / 2, 0, 0, L, D * .78, D * .20, m, bev=.02); b.box(-q * L / 2, -D * .10, D * .20, L + D * .1, D * .86, D * .14, m, bev=.03)
            if acro: palmette(b, 0, D * .1, ped + D * .38, D * 1.5, g); [palmette(b, q * (W2 - D * .1), D * .1, D * .30, D * .95, g) for q in (-1, 1)]
    for sg in (-1, 1): L = d + 2 * o - D * .3; l = math.hypot(W2, ped); b.slope((sg * W2, -L / 2 if sg > 0 else L / 2, zt + D * .30), (0, sg, 0), np.array([-sg * W2, 0, ped]) / l, L, lambda u: l, rf, D * .56, D * .95); b.add([(sg * W2, -L / 2, zt + D * .26), (sg * W2, L / 2, zt + D * .26), (0, L / 2, zt + ped + D * .26), (0, -L / 2, zt + ped + D * .26)], [(0, 1, 2, 3) if sg > 0 else (3, 2, 1, 0)], m); [palmette(b, sg * W2, -L / 2 + (i + .5) * D * 1.12, zt + D * .26, D * .34, m, sg * math.pi / 2) for i in range(int(L / (D * 1.12)))]
    b.ridge((0, -d / 2 - o, zt + ped + D * .38), (0, d / 2 + o, zt + ped + D * .38), rf, D * .24, D * .95)
    if lib.NIGHT: b.lights += [((s * 2.2, 0), (0, -cd / 2 - s * .4 if cella else 0, z + H * .55))]
    b.meta = dict(z=z, H=H, w=w, d=d, zt=zt, ped=ped, W2=W2, D=D); return b if link is None else b.done('temple', link)


def palmette(b, x, y, z, s, m, rz=0):
    """The fan of leaves that stands on a roof's corners and along its eaves."""
    with b.at(x, y, z, rz):
        b.box(0, 0, 0, s * .5, s * .22, s * .12, m)
        for i in range(7):
            a = (i - 3) * .42; L = s * (.95 - .10 * abs(i - 3)); c, q = math.cos(a), math.sin(a); w = s * .10; P = [(-w * .3, 0), (w * .3, 0), (w, L * .7), (w * .5, L * .95), (0, L), (-w * .5, L * .95), (-w, L * .7)]; b.poly([(px * c + pz * q, -px * q + pz * c + s * .08) for px, pz in P], s * .10, m)


# ---------------------------------------------------------------- houses
def window(b, u, y, z, w, h, r, kind=0, arch=False, trim=None, shut=None):
    """What stands round and in an opening: lintel, sill, frame, bars, shutters thrown open against the wall."""
    trim = trim or stuff('ashlar'); wd = stuff('wood'); sh = shut or stuff('shutter')
    if not arch: b.box(u, y - .03, z + h, w + .36, .16, .17, trim, bev=.02)
    b.box(u, y - .07, z - .10, w + .30, .26, .10, trim, bev=.02)
    if kind != 3: [b.box(u + s * (w / 2 - .03), y + .14, z, .06, .07, h - (w / 2 if arch else 0), wd) for s in (-1, 1)]; b.box(u, y + .14, z, .05, .06, h, wd); b.box(u, y + .14, z + h * .52, w, .06, .05, wd); (b.box(u, y + .14, z + h - .06, w, .07, .06, wd) if not arch else None)
    if kind in (1, 2) and not arch:
        for s in (-1, 1):
            a = r.choice((0, 0, .25, .5)) if kind == 1 else r.choice((0, .9)); L = w / 2
            with b.at(u + s * w / 2, y - .02, z, 0 if s > 0 else math.pi):
                with b.at(0, 0, 0, -a if s > 0 else a):
                    sd = -1 if s > 0 else 1; yy = sd * .035; [b.box(L * q, yy, 0, .06, .05, h, sh) for q in (.06, .94)]; [b.box(L / 2, yy, h * q, L * .9, .05, .07, sh) for q in (.0, .47, .93)]; n = max(4, int(h / .11)); [b.box(L / 2, yy, h * (i + .5) / n, L * .84, .035, h / n * .62, sh, c=.86 + .14 * (i % 2)) for i in range(n)]


def doorway(b, u, y, z, w, h, r, grand=0):
    """A plank door in a stone frame, on its step; grand gives it a little porch."""
    t = stuff('ashlar'); wd = stuff('shutter'); [b.box(u + s * (w / 2 + .11), y - .05, z, .24, .24, h, t, bev=.02) for s in (-1, 1)]; b.box(u, y - .06, z + h, w + .62, .28, .24, t, bev=.03); b.box(u, y - .28, z - .16, w + .7, .62, .16, t, bev=.03); b.box(u, y - .58, z - .32, w + 1.1, .62, .16, t, bev=.03); n = max(3, int(w / .24))
    for i in range(n): b.box(u - w / 2 + (i + .5) * w / n, y + .16, z, w / n - .015, .06, h, wd, c=r.uniform(.82, 1.12))
    for q in (.16, .52, .86): b.box(u, y + .12, z + h * q, w * .96, .04, .09, stuff('bronze'))
    if grand == 1:                                                       # a tiled hood on brackets
        b.roof(u, y - .42, z + h + .42, w + 1.0, .85, 'lean', stuff('tile'), stuff('wood'), .38, .12, gap=.24); [b.poly([(0, 0), (.0, -.62), (.12, -.62), (.70, 0)], .10, stuff('wood'), u + s * (w / 2 + .32), y - .02, z + h + .42, rz=-math.pi / 2) for s in (-1, 1)]
    if grand == 2:                                                       # two columns and a pediment
        m = stuff('marble'); D = .36; ww = w + 1.5; [column(b, u + s * ww / 2, y - 1.35, z - .32, h + .55, D / 2, m, 'doric', seg=40) for s in (-1, 1)]; b.box(u, y - .72, z - .48, ww + .9, 1.9, .16, t, bev=.03); b.box(u, y - .72, z + h + .23, ww + .5, 1.8, .30, m, bev=.02); b.box(u, y - .72, z + h + .53, ww + .8, 2.0, .10, m, bev=.02); b.roof(u, y - .72, z + h + .60, ww + .6, 1.75, 'gable', stuff('tile'), m, .36, .10, axis='y', gable=stuff('plaster'), gap=.24)


def pots(b, x, y, z, r, n=2, leaf_=True):
    t = mat('worn_plaster_wall', 1.4, '#b06a48', .15, .8, .4, .85, tint=True, grime=('#4a3322', .25, .5)); g = M('#4f7a34', rough=.75, thin=.25, vcol=False, col2='#86a84a', scale=9, key='potleaf'); fl = [M(c, rough=.7, thin=.3, key='potfl' + c) for c in ('#c8385a', '#f2f0ea', '#e0762c', '#8a5ac0')]
    for i in range(n):
        s = r.uniform(.26, .46); X, Y = x + r.uniform(-.35, .35) + i * .5, y + r.uniform(-.12, .12); b.lathe([(.001, 0), (.52, 0), (.62, .08), (.80, .62), (.92, .92), (1.0, .96), (1.0, 1.08), (.86, 1.08), (.80, .92), (.001, .9)], t, X, Y, z, 18, s * .55, c=r.uniform(.8, 1.15))
        if leaf_:
            q = r.choice(fl); V = []; F = []
            for k in range(70):
                a, e = r.uniform(0, TAU), r.uniform(.15, 1.5); L = s * r.uniform(.5, 1.15); p = np.array([X + math.cos(a) * math.cos(e) * L * .8, Y + math.sin(a) * math.cos(e) * L * .8, z + s * .58 + math.sin(e) * L]); d = np.array([math.cos(a + 1.5), math.sin(a + 1.5), .3]) * .06; u_ = np.array([math.cos(a) * .7, math.sin(a) * .7, r.uniform(.2, .9)]) * .09; j = len(V); V += [p - d, p - u_ * .2, p + d, p + u_ * 1.4]; F.append((j, j + 1, j + 2, j + 3))
            b.add(V[:4 * 50], F[:50], g); W = [np.array(v) for v in V[4 * 50:]]; b.add(W, [(4 * i_, 4 * i_ + 1, 4 * i_ + 2, 4 * i_ + 3) for i_ in range(len(W) // 4)], q)


def pergola(b, x, y, z, w, d, h, r, vine=True):
    """A frame of beams for a vine, on a roof or before a door."""
    wd = stuff('wood'); nx = max(2, int(w / 1.8) + 1)
    for i in range(nx):
        for s in (-1, 1): b.box(x - w / 2 + i * w / (nx - 1), y + s * d / 2, z, .13, .13, h, wd)
    for s in (-1, 1): b.box(x, y + s * d / 2, z + h, w + .5, .13, .15, wd)
    n = int(w / .42)
    for i in range(n + 1): b.box(x - w / 2 + i * w / n, y, z + h + .15, .08, d + .7, .10, wd, c=r.uniform(.8, 1.1))
    if vine: leaves(b, [(x + r.uniform(-w / 2, w / 2), y + r.uniform(-d / 2 - .3, d / 2 + .3), z + h + r.uniform(.05, .45) - (r.random() < .18) * r.uniform(.2, .9)) for _ in range(int(w * d * 75))], r, .13)


def leaves(b, P, r, s=.12, cols=('#3f6a2a', '#86a848'), key='vine'):
    """Loose leaves at the points P, each turned its own way."""
    g = M('#ffffff', rough=.7, thin=.28, vcol=True, key='vineleaf'); P = np.array(P); n = len(P); rng = np.random.default_rng(r.randrange(1 << 30)); d = rng.normal(0, 1, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; e = np.cross(d, rng.normal(0, 1, (n, 3))); e /= np.linalg.norm(e, axis=1)[:, None]; q = s * rng.uniform(.6, 1.3, n)[:, None]; v = np.stack([P - d * q, P + e * q * .62 - d * q * .15, P + d * q, P - e * q * .62 - d * q * .15], 1).reshape(-1, 3); t = rng.random(n)[:, None]; c = np.array(rgb(cols[0])[:3]) * (1 - t) + np.array(rgb(cols[1])[:3]) * t; b.add(v, np.arange(n * 4).reshape(-1, 4), g, np.repeat(c, 4, 0))


def climber(b, u0, u1, y, z0, z1, r, n=900, cols=('#35602a', '#7fa644'), bloom=None):
    """Ivy or bougainvillea on a wall face at y, thick where it starts and ragged at its edge."""
    P = []; A = [(r.uniform(u0, u1), r.uniform(z0, z1), r.uniform(.3, 1.0)) for _ in range(9)] + [((u0 + u1) / 2, z0 + (z1 - z0) * q, .55) for q in (.05, .25, .45, .65, .85)]
    for _ in range(n): a = r.choice(A); P.append((a[0] + r.gauss(0, a[2] * .55), y - abs(r.gauss(0, .10)) - .02, max(.02, a[1] + r.gauss(0, a[2] * .55))))
    leaves(b, P[:int(n * (.4 if bloom else 1))], r, .11, cols)
    if bloom: leaves(b, P[int(n * .4):], r, .09, bloom)


def awning(b, u, y, z, w, d, r, cols=None):
    """Striped cloth on two poles."""
    n = 8; c = stuff('cloth'); wh = mat('rough_linen', 1.0, '#e8ddc6', .1, 1, .5, .95, tint=True); dz = d * .30
    for i in range(n): x0 = u - w / 2 + i * w / n; q = w / n; sg = .05; P = [(x0 + q * k, y - d * t, z - dz * t - sg * math.sin(math.pi * t)) for t in (0, .33, .66, 1) for k in (0, 1)]; f = [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(3)]; b.add(P, f, c if i % 2 else wh); b.add([(x0, y - d, z - dz), (x0 + q, y - d, z - dz), (x0 + q, y - d, z - dz - .20), (x0 + q / 2, y - d, z - dz - .28), (x0, y - d, z - dz - .20)], [(0, 1, 2, 3), (0, 3, 4, 4)], c if i % 2 else wh)
    [b.box(u + s * w * .47, y - d, 0, .06, .06, z - dz, stuff('wood')) for s in (-1, 1)]


def block(b, x, y, z, w, d, fl, r, roof='hip', front='plain', fh=3.0, night=False, wall_=None, plinth=.7, sides=True, axis='x', door=0, pitch=.42, winkind=1, quoin=True, foot=0):
    """One mass of a house: four walls with their openings, plinth, corners, courses, cornice and roof."""
    P = wall_ or stuff('plaster'); t = stuff('ashlar'); H = fl * fh + .25; lit = stuff('lit'); dk = stuff('dark'); back = lambda o: lit if night and r.random() < .55 else dk
    if foot: b.box(x, y, z - foot, w + .1, d + .1, foot + .02, stuff('rough'), taper=1.0)
    for side in range(4):
        L = (w, d, w, d)[side]; off = (d, w, d, w)[side] / 2; holes = []; after = []; n = max(1, int((L - 1.0) / 2.3)); bay = L / n
        for f in range(fl):
            z0 = f * fh + .25
            for i in range(n):
                u = -L / 2 + (i + .5) * bay + (r.uniform(-.12, .12))
                if side == 0 and f == 0 and door and i == (n // 2 if n % 2 else r.randrange(n)) and not any(q[0] == 'door' for q in after): holes.append((u, 1.15, .32 if plinth else .02, 2.2)); after.append(('door', u)); continue
                if side == 2 and r.random() < .5: continue
                if side == 0 and front == 'loggia' and f == fl - 1 and fl > 1: holes.append((u, min(1.7, bay * .78), z0 + .65, 1.95, True, 1.5, P)); after.append(('logg', u, min(1.7, bay * .78), z0 + .65)); continue
                if not sides and side in (1, 3): continue
                if r.random() < (.30 if f == 0 else .10): continue
                if f == 0: a = (u, .62, z0 + 1.35, .72); holes.append(a); after.append(('win', *a[:4], 0 if r.random() < .6 else 1))
                else: h = r.choice((1.15, 1.25, 1.45)); a = (u, r.choice((.78, .86, .95)), z0 + .85, h); holes.append(a); after.append(('win', *a[:4], winkind if r.random() < .8 else 0))
        # one door only on the front
        if side == 0 and door and not any(q[0] == 'door' for q in after): holes = [o for o in holes if abs(o[0]) > 1.2 or o[2] > fh]; after = [q for q in after if not (q[0] == 'win' and abs(q[1]) <= 1.2 and q[3] < fh)]; holes.append((0, 1.15, .32, 2.2)); after.append(('door', 0))
        with b.at(x, y, z, side * math.pi / 2):
            with b.at(0, -off, 0):
                b.wall(L, H, P, holes, .32, back, c=r.uniform(.96, 1.04))
                for q in after:
                    if q[0] == 'win': window(b, q[1], 0, q[3], q[2], q[4], r, q[5])
                    elif q[0] == 'door': doorway(b, q[1], 0, .32, 1.15, 2.2, r, max(0, door - 1))
                    else: b.box(q[1] + .05, 1.46, q[3] - .5, q[2] * .5, .06, 1.9, lit if night and r.random() < .75 else stuff('shutter')); [b.box(q[1] + (k - 2.5) * q[2] / 6, .12, q[3], .05, .05, .78, stuff('wood')) for k in range(6)]; b.box(q[1], .12, q[3] + .78, q[2], .09, .07, stuff('wood')); b.box(q[1], -.07, q[3] - .10, q[2] + .25, .24, .10, t, bev=.02)
                gaps = sorted([q[1] for q in after if q[0] == 'door']); cut = [(-L / 2 - .06, (gaps[0] - .8) if gaps else L / 2 + .06)] + ([(gaps[0] + .8, L / 2 + .06)] if gaps else [])
                if plinth: [b.box((p + q) / 2, -.03, 0, q - p, .20, plinth, stuff('rough'), bev=.03) for p, q in cut if q - p > .1]
                for f in range(1, fl): b.box(0, -.02, f * fh + .12, L + .10, .14, .16, t, bev=.03)
                b.box(0, -.04, H - .16, L + .16, .20, .16, t, bev=.03); b.box(0, -.09, H, L + .30, .30, .10, t, bev=.03)
                if quoin: [b.box(s * (L / 2 - (.18 if k % 2 else .13)), -.012, plinth + k * .36, .36 if k % 2 else .26, .07, .33, t, bev=.02, c=r.uniform(.88, 1.08)) for s in (-1, 1) for k in range(int((H - plinth - .2) / .36))]
    top = z + H + .10
    if roof in ('gable', 'hip', 'lean'): b.roof(x, y, top, w, d, roof, stuff('tile'), stuff('wood'), pitch, .48, axis=axis, gable=P)
    else:                                                                # a terrace with a parapet
        b.box(x, y, top - .1, w, d, .12, stuff('floor')); q = .9
        for side in range(4):
            L = (w, d, w, d)[side]; off = (d, w, d, w)[side] / 2
            with b.at(x, y, top, side * math.pi / 2): b.box(0, -off + .12, 0, L, .24, q * .8, P, c=1.0); b.box(0, -off + .12, q * .8, L + .12, .38, .10, t, bev=.03)
        if roof == 'vine' and min(w, d) > 3: pergola(b, x, y + d * .05, top, w * .72, d * .62, 2.3, r); [pots(b, x + s * w * .36, y - d * .34, top, r, 2) for s in (-1, 1)]
        elif roof == 'flat': pots(b, x + r.uniform(-w * .3, w * .3), y - d * .3, top, r, 2)
    return top


def house(seed=0, kind=None, link=None, foot=5.0):
    """One of many houses: a main mass, wings, a porch or a tower, stairs, vines, awnings and pots. Its door looks south."""
    r = random.Random(seed * 7919 + 13); b = Build(seed); n = lib.NIGHT; kind = kind if kind is not None else seed % 8; w, d = r.uniform(7.0, 9.6), r.uniform(6.2, 7.8); wk = r.choice((1, 1, 2)); kw = dict(night=n, winkind=wk, foot=foot)
    if kind == 0:                                                        # tall, hipped, with a lean-to
        block(b, 0, 0, 0, w, d, 3, r, 'hip', 'loggia', door=2, **kw); block(b, w / 2 + 1.7, .5, 0, 3.4, d * .8, 1, r, 'lean', quoin=False, **kw); climber(b, -w / 2 + .3, -w / 2 + 2, -d / 2, .3, 6, r)
    elif kind == 1:                                                      # low wings round a court with a colonnade
        block(b, 0, 2.6, 0, w + 3, 5.4, 2, r, 'gable', 'loggia', door=2, **kw); [block(b, s * (w / 2 + .2), -2.8, 0, 4.0, 5.8, 1, r, 'gable', axis='y', **kw) for s in (-1, 1)]; m = stuff('marble'); [column(b, (i - 1.5) * 1.5, -.9, 0, 2.7, .15, m, 'doric', seg=20) for i in range(4)]; b.roof(0, -.45, 2.95, w - 3.4, 1.5, 'lean', stuff('tile'), stuff('wood'), .36, .3, gap=.28); b.box(0, -.9, 2.7, w - 3.6, .3, .24, stuff('wood')); pots(b, -1.6, -3.4, 0, r, 3)
    elif kind == 2:                                                      # a tower beside a gabled house
        block(b, -1.2, 0, 0, w, d, 2, r, 'gable', door=2, **kw); t = block(b, w / 2 + 1.0, .4, 0, 4.4, 4.4, 4, r, 'hip', 'loggia', pitch=.5, **kw); climber(b, w / 2 - .8, w / 2 + 2.6, -1.8, .2, 7, r, 1100, bloom=('#b02a6a', '#e05aa0') if r.random() < .5 else None)
    elif kind == 3:                                                      # a flat roof with a vine, stairs up the side
        block(b, 0, 0, 0, w, d, 2, r, 'vine', door=1, **kw); st = stuff('ashlar'); [b.box(w / 2 + .65, -d / 2 + .4 + i * .30, 0, 1.3, .32, .28 * (i + 1), st, bev=.02) for i in range(int(6.2 / .28)) if .4 + i * .30 < d + 1.2]; awning(b, -w * .12, -d / 2, 2.75, w * .5, 1.7, r)
    elif kind == 4:                                                      # a grand front with columns
        block(b, 0, 0, 0, w + 1.5, d, 2, r, 'hip', door=3, **kw); block(b, 0, .4, 6.3, w * .5, d * .62, 1, r, 'hip', 'loggia', plinth=0, night=n, winkind=wk)
    elif kind == 5:                                                      # stepped: a tall back, a terrace before it
        block(b, 0, 2.0, 0, w, 5.0, 3, r, 'gable', 'loggia', **kw); block(b, .4, -2.8, 0, w * .86, 5.0, 1, r, 'vine', door=1, **kw)
    elif kind == 6:                                                      # narrow, three floors, a balcony
        t = block(b, 0, 0, 0, 5.4, 7.0, 3, r, 'gable', door=2, axis='y', **kw); wd = stuff('wood'); z = 6.2; b.box(0, -4.1, z, 4.2, 1.3, .14, wd); [b.box((i - 7) * .29, -4.7, z + .14, .05, .05, .85, wd) for i in range(15)]; b.box(0, -4.7, z + .98, 4.3, .10, .08, wd); [b.poly([(0, 0), (0, -.8), (.12, -.8), (.95, 0)], .14, wd, s * 1.7, -3.55, z, rz=-math.pi / 2) for s in (-1, 1)]; pots(b, -1.6, -4.35, z + .14, r, 2)
    else:                                                                # two houses that share a wall
        block(b, -w * .32, 0, 0, w * .62, d, 2, r, 'gable', door=2, axis='y', **kw); block(b, w * .34, .8, 0, w * .70, d * .9, 3, r, 'gable', 'loggia', door=1, axis='x', **kw); climber(b, w * .05, w * .7, -d * .45 + .8, .3, 5, r, 900)
    if n: b.lights = []
    return b.done('house%d' % seed) if link is None else b
