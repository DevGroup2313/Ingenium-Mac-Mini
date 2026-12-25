"""Kleos: the Greek places. Olympus is a mountain of real stone under a hard blue sky; by night, deep blue and lamplight."""
from real import *
import lib
from greek import *
from props import *
from places import place

DAY = dict(expo=.95, sat=1.22, contrast=1.14, shade='#233f78', light='#ffe2a8', split=.12)
NIT = dict(expo=1.5, sat=1.2, contrast=1.12, shade='#0c1f5c', light='#ffc070', split=.16, glow=.35, glowsize=5, glowat=.8)
SKY_D = dict(stops=[(0, '#1f63c4'), (.4, '#3f8ade'), (.7, '#7db8ee'), (1, '#b9dcf5')], brush=0)
SKY_N = dict(stops=[(0, '#071232'), (.45, '#0d2352'), (.8, '#1a3d78'), (1, '#275190')], stars=700, brush=0)


def daylight(night, az=125, el=40, e=5.2, fill=1.0, warm='#fff0d2'):
    sky('#4f8fe0' if not night else '#1a3f9a', '#cfe4f6' if not night else '#1c3a78', fill if not night else .5, '#8a8472' if not night else '#0e1a34')
    sun(az, el, e if not night else 1.7, warm if not night else '#9ec4ff', .5)


lamps = flame_lamps
GRASS = ('aerial_grass_rock', 6, .54, .66, dict(tint='#d4f0a4', sat=1.25, val=1.25))


def haze(night): return '#8fbdea' if not night else '#16306a'


@place('kl_mount', day=dict(DAY), night=dict(NIT), sky=dict(day=SKY_D, night=SKY_N), fore=False, spp=48)
def mount(night):
    daylight(night, 118, 42, 5.6, .95); rockm = S('marble_cliff_03', 9, '#fff0da', .62, 1.75, 1.1, 1.0, .95, top=('aerial_grass_rock', 9, .54, .66, dict(tint='#d4f0a4', sat=1.25, val=1.25)), mottle=('#a39c90', .12, .5), ao=2.2)
    F = [(-1, 5, 5.0, 34), (-19, 3, 5.4, 21), (21, 6, 5.6, 15.5), (3, -11, 8.0, 12), (-17, -17, 7.5, 1), (23, -13, 9.5, -2.5), (8, 0, 4, 21), (-9, -4, 3.4, 16)]
    L = Land([(-1, 5, 34, 44, 1.15), (-18, 1, 28, 30, 1.0), (19, 3, 30, 25, 1.0), (2, -12, 32, 21, .9), (-15, -18, 26, 8, .8), (22, -14, 26, 4, .8)], F, 62, 1300, -34, 6.5, .82, 2.6, .085, 3, rockm, .5)
    st = S('white_sandstone_blocks_02', 5, '#fff2dc', .55, 1.5, 1.05, .9, .8, ao=.8); T = sk('temple'); P = sk('painted', drop=('plane', 'water', 'stone', 'tree', 'leaf', 'pot', 'grass')); g = gold()
    # the summit: the great temple on its wall, and the water that falls from it
    lathe([(5.2, 24), (5.2, 34.2), (5.5, 34.2), (5.5, 34.8), (.001, 34.8)], st, (-1, 5, 0), 14, smooth=False); stamp(T, -1, 5.4, 34.8, 0, 6.4); lamps([(-1 + 5.1 * math.cos(a), 5 + 5.1 * math.sin(a), 35.1) for a in np.linspace(math.pi * 1.08, math.pi * 1.92, 8)])
    fall([(4.0, .9, 34.4), (4.3, .3, 33.6), (4.4, -.2, 21.2)], (1.5, 1.6, 2.2)); spray(4.4, -.6, 21.2, 1.8); lathe([(3.4, 0), (3.7, .5), (3.3, .5), (3.3, .2), (.001, .2)], st, (6, -1, 20.9), 40, (1, .8, 1)); w = M('#2f9fd2' if not night else '#1f5f9f', rough=.10, coat=.6, emit=.12 if not night else .05, bump=.6, bscale=1.8)
    disc(6, -1, 21.25, 3.3, w, (1, .8)); fall([(5.4, -3.5, 21.3), (5.4, -4.4, 20.6), (5.6, -5.4, 12.4)], (2.0, 2.2, 3.0), seed=2); spray(5.6, -5.8, 12.4, 2.2, seed=2)
    # the aqueduct, the round temples, the terraces
    arcade(-10.4, 3.4, 16.5, 11.6, 9.4, 3, 1.5, st, .26, .52, cap=.35); arcade(-10.4, 3.4, 9, 11.6, 7.4, 3, 1.4, st, .3, .4); lamps([(-15.6 + i * 1.75, 2.6, 26.6) for i in range(7)])
    R0 = bake(lambda: rotunda(2.0, 3.2, 12, None, S('clay_roof_tiles_02', 2.4, '#ffd9b0', .9, 1.3), lit=True)); stamp(R0, -19, 3, 21, 0, 1.35, lights=1.6 if night else 0); stamp(R0, 27, 9, 15.6, 0, .8, lights=1.6 if night else 0)
    lathe([(5.5, 12), (5.5, 21.1), (5.8, 21.1), (5.8, 21.6), (5.4, 21.6), (5.4, 21.1), (.001, 21.1)], st, (-19, 3, 0), 20, smooth=False); stamp(P, 20, 6.5, 15.6, -.25, 4.2); stamp(T, 12.6, 7.4, 21.0, -.2, 2.8)
    rbox((3, -11, 4), (13, 10, 8.1), st, .1); rbox((3, -15.9, 12.1), (13.2, .3, .6), st, .05); rbox((3, -11, 12.08), (12.4, 9.4, .05), S('stadium_limestone_gravel_floor', 3, '#fff4e0', .5, 1.4), .02); rbox((5.6, -9.4, 12.1), (4.4, 5.6, .34), st, .06); rbox((5.6, -9.4, 12.3), (4.0, 5.2, .18), w, .02)
    fall([(6.6, -12.3, 12.4), (7.0, -16.3, 12.2), (7.4, -17.3, 11.4), (9.5, -18.0, -2.4)], (2.4, 2.6, 2.8, 4.4), seed=3); spray(9.6, -18.6, -2.2, 3.2, seed=3); stamp(T, -.4, -10.4, 12.1, .0, 3.0); lamps([(-2.8 + i * 1.9, -15.6, 12.9) for i in range(5)])
    for (x, y, z, rz, s) in ((-6.8, -7.4, 12.0, .5, 1.6), (13.5, -8.4, 9.6, -.6, 1.7)): stamp(P, x, y, float(L.at(x, y)) + .1, rz, s * 1.25)
    # the great basin on the right, spilling from its curved dam
    dam = lambda r0, r1, z0, z1, a0, a1, m: sheet_ring(23, -13, r0, r1, z0, z1, a0, a1, m); dam(8.6, 9.8, -16, -1.2, -2.7, .4, st); rbox((23, -13, -2.6), (17, 17, .2), st, .02); disc(23, -13, -1.8, 8.75, w)
    for a, q in ((-1.35, 4.6), (-.35, 2.6)): fall([(23 + 8.7 * math.cos(a), -13 + 8.7 * math.sin(a), -1.6), (23 + 10.2 * math.cos(a), -13 + 10.2 * math.sin(a), -2.4), (23 + 10.8 * math.cos(a), -13 + 10.8 * math.sin(a), -24)], (q, q * 1.05, q * 1.5), seed=int(q))
    lamps([(23 + 9.2 * math.cos(a), -13 + 9.2 * math.sin(a), -.9) for a in np.linspace(-2.6, .3, 8)])
    # the little theatre and the walls below on the left
    for i in range(7): q = 2.2 + i * .62; sheet_ring(-17, -15.5, q, q + .62, 1.0, 1.35 + i * .36, -.1, math.pi + .1, st)
    disc(-17, -15.5, 1.16, 2.3, S('sand_01', 2, '#fff0d8', .8, 1.5)); arcade(-17, -24.6, -8.5, 15, 9.6, 5, 1.4, st, .3, .5, cap=.3); lamps([(-23.4 + i * 2.1, -25.5, 1.6) for i in range(7)]); lamps([(-17 + 2.4 * math.cos(a), -15.5 + 2.4 * math.sin(a) * -1, 1.4) for a in (.4, 1.5, 2.6)])
    fall([(-22.4, -4.0, 17.8), (-22.9, -5.2, 17.0), (-23.4, -7.0, 1.6)], (1.3, 1.4, 2.4), seed=5); fall([(-24.6, -13.5, .8), (-25.2, -15.4, .0), (-25.8, -17.0, -22)], (1.5, 1.6, 3), seed=6)
    # stairs from ledge to ledge
    for (a, b) in (((-9, -3.4, 12.2), (-14.6, 1.2, 20.8)), ((-4.0, -13.6, 11.9), (-12.0, -14.6, 1.2)), ((11.0, -2.0, 20.8), (17.0, 3.6, 15.7)), ((14.0, -10.0, 9.4), (9.0, -12.6, 12.0))): stair(a, b, 1.5, st)
    C = sk('cypress'); K = sk('cherry', only=None, unit='h'); B = shrubs(5); r = random.Random(6)
    for i, (x, y, z) in enumerate(L.spots(620, 4, .75, (-40, 42, -34, 22), (-20, 34), [(p[0], p[1], p[2] * (.8 if p[0] < 22.5 else 1.12)) for p in F])): stamp(B[i % 5], x, y, z - .15, r.uniform(0, 6), r.uniform(.7, 1.9))
    for i, (x, y, z) in enumerate(L.spots(130, 8, .8, (-36, 40, -32, 20), (-16, 34), [(p[0], p[1], p[2] * (.7 if p[0] < 22.5 else 1.12)) for p in F])): stamp(C, x, y, z - .1, r.uniform(0, 6), r.uniform(1.8, 3.3))
    for x, y in ((-2.6, -14.4), (-1.0, -14.6), (.6, -14.7), (2.2, -14.7), (3.6, -7.0), (8.6, -7.0), (-3.4, -7.2)): stamp(C, x, y, 12.1, r.uniform(0, 6), 2.4)
    cloudbank([(520, -70, 170, 520, 10, .62), (380, -84, 150, 390, 10, .5), (270, -92, 130, 290, 10, .36), (190, -92, 110, 210, 9, .24), (124, -88, 90, 150, 8, .12), (76, -82, 74, 112, 8, .05), (40, -76, 58, 92, 8, 0), (8, -70, 46, 78, 8, 0)], night, 4, far='#8fbdea' if not night else '#16306a')
    cloudbank([(-26, -44, 22, 46, 5, 0), (-40, -42, 18, 40, 5, 0), (-52, -39, 14, 34, 6, 0)], night, 9, kinds=('b',)); board('h2', -96, 150, -34, 92, night, far='#8fbdea' if not night else '#16306a', amt=.12); board('h4', 92, 140, -40, 100, night, None, True, '#8fbdea' if not night else '#16306a', .10)
    for (x, y, r, h, sd) in ((-250, 430, 95, 62, 1), (-150, 470, 80, 44, 2), (190, 450, 90, 58, 3), (330, 420, 100, 50, 4)):
        Land([(x, y, r, h, 1.25), (x + r * .5, y - 20, r * .8, h * .7, 1.2)], (), 240, 300, -60, 14, .45, 8, .02, sd, S('rock_face_03', 60, '#a9bfe2' if not night else '#4a62a0', .35, 1.6), .2, y - 130, y + 130, carve=lambda X, Y, H: H).o.location = (0, 0, 0)
    cam((2, -112, 40), (1.5, 0, 12.5), 37, mist=(120, 700))


@place('kl_olympos', day=dict(DAY), night=dict(NIT), sky=dict(day=SKY_D, night=SKY_N), spp=48)
def olympos(night):
    daylight(night, 122, 40, 5.0, .95); mb = marbled(); st = S('white_sandstone_blocks_02', 5, '#fff4e2', .5, 1.6, 1.05, .9, .8, ao=.8); fl = S('marble_01', 5.2, '#fff6e8', .5, 1.35, 1.0, .5, .32, coat=.12); g = gold(); w = M('#38a6d8' if not night else '#1f66b0', rough=.05, coat=.8, emit=.07 if not night else .03, bump=.35, bscale=3.2)
    rockm = S('marble_cliff_03', 9, '#fff0da', .62, 1.75, 1.1, 1.0, .95, top=('aerial_grass_rock', 6, .54, .66, dict(tint='#d4f0a4', sat=1.25, val=1.25)), mottle=('#a39c90', .12, .5), ao=2); C = sk('cypress'); T = sk('temple'); K = sk('cherry')
    rbox((0, -4, -1.2), (24, 23, 1.2), st, .05); rbox((0, -4, -.02), (23.4, 22.4, .04), fl, .01)
    for (x, y, sx, sy) in ((0, 1.2, 23.4, .09), (0, -14.6, 23.4, .09), (-2.9, -6.8, .09, 16), (2.9, -6.8, .09, 16)): rbox((x, y, .012), (sx, sy, .02), g, .004)
    P = lambda r, a: (r * math.cos(a), -7.2 + r * math.sin(a), .03); B = Batch()
    for i in range(16): a = i * TAU / 16; B.quad([P(.7, a - .17), P(2.5 if i % 2 == 0 else 1.75, a), P(.7, a + .17)], '#ffffff')
    obj('sun', mesh(np.concatenate(B.v), B.f), g); torus((0, -7.2, .015), 2.66, .035, g, n=96); lathe([(.6, 0), (.6, .02), (.001, .02)], g, (0, -7.2, .02), 48)
    for s in (-1, 1):                                       # the long pools, their cypresses and flowers
        x = s * 5.6; rbox((x, -5.6, 0), (3.0, 12.4, .42), mb, .05); rbox((x, -5.6, .30), (2.4, 11.8, .125), w, .005)
        for i in range(4): y = -10.4 + i * 3.4; stamp(C, s * 7.9, y, 0, i, 4.4 + (i % 2) * .5); lathe([(.42, 0), (.52, .1), (.5, .5), (.56, .56), (.44, .56), (.40, .5), (.001, .48)], mb, (s * 7.9, y, 0), 28)
        for i in range(3): lilypad(x + (.3, -.5, .4)[i], -9.6 + i * 3.6, .46, i, '#4d9a4a', .435); lotus((x + (.3, -.5, .4)[i], -9.4 + i * 3.6, .46), .34, '#f27ab0', '#fff2ea', 4, 9, .3)
        brazier(s * 3.6, -12.6, 0, 1.0, mb, 2.0); brazier(s * 3.6, 1.0, 0, 1.0, mb, 2.6)
    for i in range(8): rbox((0, 3.2 + i * .55, i * .27 - .02), (10.6 - i * .16, 6.4 - i * .1, .28), st, .025)
    rbox((0, 12.4, 0), (26, 9, 2.15), st, .04); stamp(T, 0, 15.0, 2.15, 0, 10.4); balustrade(-13, 8.0, -5.6, 8.0, 2.15, mb); balustrade(5.6, 8.0, 13, 8.0, 2.15, mb); ivy(-12.8, -5.8, 7.86, 2.2, 1.9, 34, 1); ivy(5.8, 12.8, 7.86, 2.2, 1.9, 34, 2)
    if night: point((0, 8.6, 5.0), 900, '#ffb35c', .5); point((0, 12.4, 6.4), 500, '#ffb35c', .5); point((-9.2, 7.4, 4.6), 260, '#ffb35c', .3)
    zs = sk('zeus'); grey(zs[0], S('marble_rock_02', 1.2, '#fff8ea', .2, 1.7, 1, .2, .4)); rbox((-10.0, 10.2, 2.15), (3.4, 3.4, 1.3), mb, .06); stamp(zs, -10.0, 10.2, 3.45, .22, 5.6)
    for i, kd in enumerate((1, 0)): cloth((-1.0, 1.0)[i] * 6.7, 7.72, 9.0, 1.5, 6.2, banner(kind=kd), 0, .12, i)
    for s in (-1, 1): column(s * 6.7, 8.6, 2.15, 6.8, .36, mb, 'ionic', None, g); rbox((s * 6.7, 7.9, 8.95), (1.9, .10, .10), g, .03); stamp(sk('apollo'), s * 6.7, 8.6, 8.95, 0, 1.7)
    # the cliff at the left with its blossom and its springs; the crag at the right with a temple on it
    L = Land([(-24, 10, 26, 30, .9), (-33, 24, 30, 44, 1.0), (-19, -6, 14, 6, .8)], ((-16.5, -2.5, 3.0, 1.4),), 60, 1000, -30, 5, .8, 1.9, .12, 5, rockm, .5, -30, 60, carve=lambda X, Y, H: np.where((X > -12.4) & (Y < 18), -30, H)); stamp(K, -16.0, -1.8, 1.3, .4, 6.6); stamp(K, -14.6, 7.2, float(L.at(-14.6, 7.2)) - .2, 2, 5.2)
    fall([(-15.2, 7.0, 15.5), (-14.7, 5.9, 14.8), (-14.3, 5.2, .6)], (1.5, 1.6, 2.4), seed=1); fall([(-13.3, 9.4, 12.2), (-13.0, 8.7, 11.6), (-12.8, 8.2, 2.2)], (.8, .9, 1.4), seed=2); spray(-14.3, 5.0, .6, 1.4)
    R = Land([(33, 52, 26, 34, 1.0), (24, 44, 18, 14, .9), (46, 60, 26, 20, 1.0)], ((33, 52, 5, 30), (24.6, 43, 4, 11.5)), 90, 900, -46, 7, .8, 2.6, .07, 8, rockm, .5, 10, 100); stamp(T, 33, 51, 30, -.15, 8.4); stamp(bake(lambda: rotunda(2, 3.2, 12, None, S('clay_roof_tiles_02', 2.4, '#ffd9b0', .9, 1.3))), 24.6, 43, 11.6, 0, 1.5, lights=5 if night else 0); fall([(29.4, 46.4, 29.6), (28.8, 45, 28.6), (28.0, 43.4, -30)], (2.6, 2.8, 6), seed=3); lamps([(28.4 + i * 1.6, 47.3 - .1 * i, 30.6) for i in range(6)], 60, .16)
    Bh = shrubs(5); r = random.Random(3)
    for i, (x, y, z) in enumerate(L.spots(260, 2, .8, (-34, -12.6, -8, 30), (-4, 40), [(-16.5, -2.5, 2.4)])): stamp(Bh[i % 5], x, y, z - .15, r.uniform(0, 6), r.uniform(.6, 1.9))
    for i, (x, y, z) in enumerate(R.spots(240, 2, .8, (8, 70, 20, 60), (-20, 32), [(33, 52, 5), (24.6, 43, 3.6)])): (stamp(Bh[i % 5], x, y, z - .15, r.uniform(0, 6), r.uniform(1.0, 2.4)) if i % 3 else stamp(C, x, y, z - .1, 0, r.uniform(3, 5)))
    balustrade(11.8, -15, 11.8, 7.6, 0, mb); balustrade(-11.8, -15, -11.8, -5.4, 0, mb); ivy(-11.9, -11.6, -9, .95, .6, 10, 4)
    for i, (x, y, c) in enumerate(((-10.2, -11.8, '#c8622f'), (-9.4, -12.4, '#1f1518'), (10.2, -11.6, '#c8622f'))): amphora(x, y, 0, 1.0 - i * .1, c, '#1f1518' if c != '#1f1518' else '#c8622f')
    far = '#8fbdea' if not night else '#16306a'; cloudbank([(330, -60, 130, 330, 9, .5), (240, -48, 100, 250, 9, .36), (170, -44, 80, 180, 9, .2), (110, -42, 60, 110, 7, .08), (76, -40, 44, 80, 6, 0), (26, -20, 20, 0, 0, 0)], night, 14, far=far); board('h3', 74, 130, -22, 84, night, far=far, amt=.06); board('h1', -20, 170, -12, 96, night, None, True, far, .14); board('b1', 30, 26, -21, 26, night); board('b2', 26, 12, -17, 20, night, None, True)
    cam((0, -21.2, 5.0), (0, 4, 4.3), 27, mist=(60, 500))


@place('kl_troy', day=dict(DAY), night=dict(NIT), sky=dict(day=dict(stops=[(0, '#2a6cc8'), (.5, '#5fa2e4'), (.8, '#b4d6f0'), (1, '#f2e2c2')], brush=0), night=SKY_N), spp=48)
def troy(night):
    daylight(night, 235, 34, 5.0, .95, '#ffe6bc'); st = sandstone('#ffdfb0', 5, 1.5, .8); st2 = sandstone('#ffe9c8', 3.4, 1.55, .7); r = random.Random(5); sand = S('coast_sand_01', 4, '#ffe6bc', .9, 1.5, 1.05, .9, .95, top=('withered_grass', 5, .74, .92, dict(tint='#ffeeb8', val=1.2)))
    X = lambda x, y: .22 * fbm(x, y, .16) + .02 * max(0, y - 8) + max(0, x - 4) * .02 - 1.5 * max(0, min(1, (-x - 17) / 9)); terrain(X, -60, 90, -24, 90, 170, 150, sand)
    wall([(-3, 25), (7, 19), (11.5, 18.2)], 9.5, 3.0, st, .16, 1.0); wall([(18.6, 18.2), (30, 21), (48, 34)], 9.5, 3.0, st, .16, 1.0); wall([(-3, 25), (-9, 40), (-4, 60)], 9.0, 3, st, .16, 1.0); tower(9.8, 17.6, 5.0, 14.5, st2); tower(20.2, 17.6, 5.0, 14.5, st2); tower(-3.2, 25.4, 5.6, 13, st2, rz=.5); tower(35, 24, 5.2, 13, st2, rz=.3)
    gate(15, 15.6, 4.2, 7.6, st2, bronze('#a87434', .45), d=2.4); wall([(12.2, 17), (17.8, 17)], 3.2, 2.6, st2, 0, 1.0, 8.6); shield(15, 14.3, 8.5, 1.25, 0, 0, 0, '#d8a040', '#7a1f18')
    for s, kd in ((-1, 0), (1, 1)): cloth(15 + s * 5.0, 14.7, 12.6, 1.7, 7.0, banner('#8f2a22', '#e8b84a', '#4f1512', kd), 0, .14, kd)
    B = Batch(); W = Batch(); sp = [(r.uniform(-1, 46), r.uniform(27, 62)) for _ in range(150)]; H = lambda x, y: 4 + max(0, 20 - math.hypot(x - 22, y - 52) * .62); houses(B, W, sorted([(x, y, H(x, y)) for x, y in sp], key=lambda p: -p[1]), ['#e8d2a8', '#dcbf90', '#f0dfbe', '#d3ae7c', '#e2c69a'], ['#c9a06a', '#d8b886', '#b98a58'], 7, (2.4, 4.2), (2.4, 5)); B.build(citymat()); W.build(winmat())
    Land([(22, 54, 40, 25, .8)], ((22, 54, 9, 22),), 60, 500, -4, 6, .8, 1.2, .09, 3, S('marble_cliff_03', 9, '#fff0da', .6, 1.6, top=GRASS), .4, 24, 90); stamp(sk('temple'), 22, 54, 22, 0, 12.5); wall([(10, 46), (22, 42), (35, 46)], 7, 2, st, .1, 1.0, 14)
    hs, _ = sk('horse', turn=(0, 0, math.pi * .5)); grey(hs, S('weathered_brown_planks', .28, '#ffdcae', 1.0, 1.5, 1.15, 1.0, .85, ao=.05)); stamp((hs, []), -6.2, 8.6, .1, .5, 9.6)
    tr = sk('trireme'); stamp(tr, -27, 26, -1.2, .35, 9.0); stamp(tr, -36, 44, -1.4, .3, 9.5); stamp(tr, -43, 64, -1.4, .3, 9.5); sea(-.75, '#1f82bc', '#0d447e', 240, .12, .5, ('#5fc4d0', 6, 34), -26, .6, 620, (-150, 0)); shorefoam([(-22, -24), (-21, -8), (-20.5, 8), (-20.8, 26), (-22, 48), (-26, 80)], -.62, 1.0)
    for (x, y, q, a, c) in ((-14.2, 2.4, 1.15, .5, '#a8382c'), (-18.6, 9.6, 1.2, .3, '#2f5d8c'), (-13.4, 14.5, 1.1, .1, '#a8382c'), (14.6, 4.6, 1.15, -.5, '#8a6a2a')): tent(x, y, 3.8 * q, 4.6 * q, 3.1 * q, '#ecdcb8', c, a, X(x, y))
    brazier(-9.4, -4.6, X(-9.4, -4.6), 1.1); brazier(7.6, -3.4, X(7.6, -3.4), 1.1); brazier(11.0, 14.2, .5, 1.3); brazier(19.0, 14.2, .5, 1.3)
    for i, (x, y, a) in enumerate(((-8.4, -5.8, .3), (-7.4, -6.2, .1), (8.0, -5.8, -.3), (9.0, -5.2, -.4))): shield(x, y, X(x, y), .62, a, -.3, i % 4, ('#c08a34', '#2c1d18', '#b8862f', '#d8c49a')[i], ('#7a1f18', '#c98a34', '#1f3f6a', '#5a1a16')[i])
    spears(-9.4, -5.2, 0, 5, 3.3, 1); spears(9.9, -4.6, 0, 5, 3.3, 2); amphora(-10.4, -4.4, 0, 1.1); amphora(10.6, -5.6, .1, .9, '#1f1518', '#c8622f'); sh = shrubs(9, ('#5a5a2a', '#a8a04a'), 3)
    for i in range(60): x, y = r.uniform(-16, 40), r.uniform(-8, 16); (stamp(sh[i % 3], x, y, X(x, y) - .05, i, r.uniform(.25, .7)) if abs(x - 1) > 9 or y > 10 else None)
    flame_lamps([(x, y, z) for (x, y, z) in ((9.8, 14.8, 12.6), (20.2, 14.8, 12.6), (-3, 22.4, 11.5), (4, 19.6, 10.6), (25, 18.4, 10.6), (30, 19.6, 10.6))], 60, .16); point((15, 12.5, 4), 700 if night else 0, LAMP, .4); far = haze(night); cloudbank([(230, -6, 90, 240, 6, .3), (150, 2, 60, 150, 4, .1)], night, 5, far=far); board('h0', -52, 160, 2, 74, night, far=far, amt=.1)
    cam((1.0, -19.5, 4.6), (1.4, 6, 5.0), 26, mist=(60, 500))


@place('kl_sea', day=dict(DAY), night=dict(NIT), sky=dict(day=SKY_D, night=SKY_N), spp=48)
def sealand(night):
    daylight(night, 128, 36, 5.2, .95); r = random.Random(2); rk = S('marble_cliff_03', 8, '#fff0da', .6, 1.75, 1.1, 1.0, .95, top=GRASS, ao=2, low=('#3a3128', -1.0, .9, .8)); sand = S('coast_sand_01', 4, '#fff0cf', .7, 1.75, 1.0, .8, .95)
    sea(-.35, '#17a0c0', '#0c4f92', 300, .13, .5, ('#7fe0d8', 3, 22), -26, .8, 760); X = lambda x, y: .9 - .13 * (y + 6 + 2.0 * math.sin(x * .22) + max(0, -x - 2) * .55 - max(0, x - 5) * 1.5) + .06 * fbm(x, y, .4); terrain(X, -40, 40, -24, 30, 150, 110, sand)
    P = []
    for i in range(70): x = -26 + i * .62; y = next((q for q in np.arange(-24, 30, .1) if X(x, q) < -.30), 30); P.append((x, y))
    shorefoam(P, -.22, .9, 1); shorefoam([(x, y + 1.6) for x, y in P], -.24, .4, 5)
    L = Land([(24, 16, 24, 20, .8), (33, 34, 30, 32, .9), (15, 12, 9, 8, .8)], ((18.2, 9.4, 5.0, 6.2), (26, 20, 5, 14)), 70, 1000, -6, 4.6, .82, 1.7, .11, 4, rk, .5, -6, 70, carve=lambda X, Y, H: np.where(X + Y * .3 < 9.5, -6, H)); mb = marbled(); T = sk('painted', drop=('plane', 'water', 'stone', 'tree', 'leaf', 'pot', 'grass')); stamp(T, 18.6, 10.6, 6.2, -.35, 4.6); stamp(sk('tholos', only=('column', 'dome', 'temple', 'roof', 'step', 'tholos', 'marble')) if False else bake(lambda: rotunda(2, 3.2, 10, None, tiles())), 26, 20, 14, 0, 1.2, lights=2 if night else 0)
    stair((10.6, 2.4, .4), (15.4, 6.2, 6.0), 2.0, sandstone('#fff0d8', 3)); balustrade(12.8, 6.2, 17, 4.8, 6.2, mb); ivy(13, 17, 5.6, 6.3, 2.4, 26, 3); K = sk('cherry'); stamp(K, 22.6, 6.6, float(L.at(22.6, 6.6)) - .2, 1, 5.0); C = sk('cypress'); Bh = shrubs(3)
    for i, (x, y, z) in enumerate(L.spots(240, 5, .8, (9, 60, -2, 60), (1.4, 32), [(18.2, 9.4, 4.4), (26, 20, 4)])): (stamp(Bh[i % 5], x, y, z - .1, i, r.uniform(.6, 1.9)) if i % 4 else stamp(C, x, y, z - .1, i, r.uniform(2.4, 4.4)))
    for (x, y, s, h) in ((-34, 70, 12, 26), (-12, 96, 10, 18), (-58, 110, 18, 34), (12, 130, 14, 20)): Land([(x, y, s, h, .55), (x + s * .5, y + 4, s * .7, h * .55, .6)], (), s * 2 + 60, 420, -6, 6, .8, 2.6, .07, int(s), rk, .5, y - s * 1.6, y + s * 1.6)
    stamp(sk('trireme'), -7.4, 21.5, -1.7, .32, 12.0); arcs = Land([(-26, 34, 10, 13, .5)], (), 60, 500, -6, 4, .8, 1.8, .12, 8, rk, .5, 20, 50)
    for (x, y, z, s) in ((-13.5, -3.2, .8, 1.3), (-15.6, -1.0, .4, 1.8), (-12.0, -.8, .3, .7), (12.6, -5.4, 1.0, 1.1), (14.4, -4.4, 1.0, 1.7)): put('namaqualand_boulder_02' if s > 1.2 else 'rock_07', (x, y, z - .3), s * (.8 if s > 1.2 else 1), x)
    lathe([(.5, 0), (.62, .1), (.72, .4), (.66, .72), (.74, .8), (.62, .8), (.5, .5), (.001, .45)], bronze('#8a5a2a'), (7.4, -4.6, X(7.4, -4.6)), 40); disc(7.4, -4.6, X(7.4, -4.6) + .66, .6, M('#8a3fc0', rough=.1, emit=.5 if not night else 3)); point((7.4, -5, 2.2), 0 if not night else 130, '#b070ff', .3); rbox((9.4, -3.9, X(9.4, -3.9) - .05), (1.9, .8, .9), sandstone(), .04); amphora(8.8, -3.9, X(9.4, -3.9) + .85, .5); amphora(9.5, -4.0, X(9.4, -3.9) + .85, .42, '#1f1518', '#c8622f'); scrolls(10.1, -3.9, X(9.4, -3.9) + .85, 4)
    for i in range(46): x, y = r.uniform(5, 15), r.uniform(-8, 1); (flower((x, y, X(x, y) + r.uniform(.2, .45)), r.uniform(.12, .2), r.choice(['#7a4fc8', '#ffffff', '#c04a9a', '#f0c8f0']), '#ffd84a', 6, 1, .25, stem=.4) if y < -6.2 or x > 11 else None)
    ln, _ = sk('lion') if os.path.exists(__import__('models').path('lion')) else (None, 0); (stamp((ln, []), 4.6, -.6, X(4.6, -.6), .9, 1.6) if ln else None); shield(-9.6, -6.6, X(-9.6, -6.6), .6, .4, -.35, 2); tube([(-10.6, -6.0, X(-10.6, -6) + .05), (-8.0, -7.6, X(-8, -7.6) + .06)], .06, wood('#e8c89a')); far = haze(night)
    cloudbank([(330, -20, 130, 330, 7, .35), (220, -8, 80, 210, 5, .15)], night, 21, far=far); board('h1', -70, 240, 6, 120, night, far=far, amt=.12); flame_lamps([(12.8, 3.6, 4.6), (15.6, 6.0, 7.4), (17, 5, 7.6), (21, 7, 7.0)], 26, .1); cam((0, -20.2, 5.0), (.4, 6, 3.7), 26, mist=(60, 500))


def worldmap(d, w, h, im):
    """The round world of Herodotus' neighbours: Europe above, Asia and Libya below, Ocean running round."""
    d.ellipse([0, 0, w, h], fill='#1d3f66'); q = w * .055; d.ellipse([q, q, w - q, h - q], fill='#e8d2a0'); c = w / 2
    sea_ = '#2f6f9e'; d.polygon([(w * .10, h * .47), (w * .30, h * .43), (w * .40, h * .47), (w * .47, h * .40), (w * .55, h * .38), (w * .60, h * .30), (w * .74, h * .25), (w * .80, h * .30), (w * .66, h * .37), (w * .60, h * .43), (w * .62, h * .50), (w * .70, h * .55), (w * .58, h * .58), (w * .42, h * .56), (w * .28, h * .57), (w * .12, h * .53)], fill=sea_)
    d.line([(w * .56, h * .57), (w * .57, h * .70), (w * .53, h * .80), (w * .56, h * .93)], fill=sea_, width=int(w * .012)); d.ellipse([w * .78, h * .36, w * .90, h * .42], fill=sea_); d.polygon([(w * .74, h * .66), (w * .80, h * .74), (w * .86, h * .90), (w * .80, h * .93), (w * .70, h * .70)], fill=sea_); d.polygon([(w * .44, h * .24), (w * .50, h * .36), (w * .47, h * .40), (w * .43, h * .32)], fill=sea_)
    for (x, y, r) in ((.50, .47, .012), (.54, .45, .009), (.47, .51, .02), (.35, .49, .018), (.30, .46, .012)): d.ellipse([w * (x - r), h * (y - r * .6), w * (x + r), h * (y + r * .6)], fill='#e8d2a0')
    for i in range(48): a = i * TAU / 48; x, y = c + math.cos(a) * w * .472, c + math.sin(a) * h * .472; d.arc([x - q * .3, y - q * .3, x + q * .3, y + q * .3], int(math.degrees(a)) + 90, int(math.degrees(a)) + 300, fill='#8fc0dc', width=int(w * .006))
    for (x, y) in ((.24, .3), (.34, .22), (.62, .18), (.76, .55), (.66, .62), (.3, .7), (.4, .78)): d.polygon([(w * x, h * (y - .03)), (w * (x - .03), h * (y + .015)), (w * (x + .03), h * (y + .015))], fill='#a87a44')


def hoplites(d, w, h, im, ground='#c65f2e', ink='#1c1214', kind=0):
    """A frieze in the potters' manner: shields and crests, or ships on the swell."""
    d.rectangle([0, 0, w, h], fill=ground); e = h * .10; d.rectangle([0, 0, w, e], fill=ink); d.rectangle([0, h - e, w, h], fill=ink); key(d, 0, e * .2, w, e * .6, ground, max(2, int(e * .11))); runwave(d, 0, h - e * .85, w, e * .7, ground)
    if kind == 0:
        n = 9
        for i in range(n):
            x = w * (i + .5) / n; f = 1 if i < n / 2 else -1; b = h - e * 1.05; H = h * .70; d.polygon([(x - f * H * .02, b - H * .45), (x + f * H * .22, b), (x + f * H * .15, b), (x - f * H * .02, b - H * .30), (x - f * H * .20, b), (x - f * H * .27, b), (x - f * H * .12, b - H * .45)], fill=ink); d.polygon([(x - H * .11, b - H * .42), (x + H * .11, b - H * .42), (x + H * .10, b - H * .76), (x - H * .10, b - H * .76)], fill=ink); d.ellipse([x - H * .07 + f * H * .03, b - H * .93, x + H * .07 + f * H * .03, b - H * .76], fill=ink); d.chord([x - H * .17, b - H * 1.06, x + H * .13, b - H * .78], 180, 360, fill=ink); d.arc([x - H * .15, b - H * 1.03, x + H * .10, b - H * .80], 190, 350, fill=ground, width=int(H * .012))
            d.line([(x - f * H * .42, b - H * .62), (x + f * H * .46, b - H * .74)], fill=ink, width=int(H * .02)); d.ellipse([x - H * .20 + f * H * .06, b - H * .74, x + H * .20 + f * H * .06, b - H * .34], fill=ink); d.ellipse([x - H * .165 + f * H * .06, b - H * .705, x + H * .165 + f * H * .06, b - H * .375], outline=ground, width=int(H * .012)); q = (x + f * H * .06, b - H * .54)
            for j in range(3 + i % 4): a = j * TAU / (3 + i % 4); d.polygon([(q[0] + math.cos(a - .35) * H * .03, q[1] + math.sin(a - .35) * H * .03), (q[0] + math.cos(a) * H * .13, q[1] + math.sin(a) * H * .13), (q[0] + math.cos(a + .35) * H * .03, q[1] + math.sin(a + .35) * H * .03)], fill=ground)
    else:
        n = 4
        for i in range(n):
            x = w * (i + .5) / n; b = h - e * 2.1; L = w / n * .42; d.polygon([(x - L, b - h * .16), (x - L * .8, b), (x + L * .85, b), (x + L * 1.15, b - h * .03), (x + L * .9, b - h * .12), (x + L * .95, b - h * .2), (x + L * .8, b - h * .12), (x - L * .75, b - h * .10), (x - L * .95, b - h * .33), (x - L * 1.05, b - h * .30)], fill=ink); d.line([(x, b - h * .1), (x, h * .16)], fill=ink, width=int(h * .012)); d.polygon([(x - L * .62, h * .20), (x + L * .62, h * .20), (x + L * .5, h * .50), (x, h * .55), (x - L * .5, h * .50)], fill=ink); d.ellipse([x + L * .72, b - h * .10, x + L * .80, b - h * .065], fill=ground)
            for j in range(9): u = x - L * .6 + j * L * .15; d.line([(u, b - h * .05), (u - L * .12, b + h * .07)], fill=ink, width=int(h * .008))
            for j in range(4): u = x - L * .45 + j * L * .3; d.line([(u, h * .21), (u, h * .49)], fill=ground, width=int(h * .005))


@place('kl_stoa', day=dict(DAY), night=dict(NIT), sky=dict(day=SKY_D, night=SKY_N), spp=48)
def stoa(night):
    daylight(night, 58, 38, 5.0, 1.0); r = random.Random(4); mb = marbled(); st = sandstone('#fff0d8', 5, 1.55, .6); fl = S('marble_01', 4.2, '#fff6e8', .5, 1.35, 1.0, .5, .3, coat=.15); red = paintm('#a8341f'); blue = paintm('#24568f'); g = gold(); rbox((0, -2, -1), (30, 30, 1), st, .05); rbox((0, -2, -.02), (29, 29, .04), fl, .01)
    # the painted hall on the left, open to the harbour on the right
    for i in range(6): y = -12.5 + i * 4.3; column(-6.2 + 0 * i, y, 0, 6.6, .46, mb, 'doric'); lathe([(.475, 0), (.47, 1.7)], red, (-6.2, y, .02), 40)
    rbox((-6.2, -1.5, 6.6), (1.1, 27, .7), mb, .03); rbox((-6.2, -1.5, 7.3), (1.0, 27, .75), blue, .02); rbox((-6.2, -1.5, 8.05), (1.3, 27.3, .3), mb, .03); rbox((-10.2, -1.5, 8.2), (9.4, 27.6, .35), tiles(), .05, (0, -.10, 0)); rbox((-13.6, -1.5, 0), (.6, 27, 8), plaster('#f3d9b0'), .02); rbox((-10, -1.5, 7.9), (7.4, 27, .16), wood('#d8a878', 2.4), .01)
    for i in range(14): rbox((-6.2, -13.4 + i * 1.86, 7.36), (1.08, .62, .62), mb, .02)
    panel(-13.25, -6.0, 2.4, 9.6, 3.6, picmat(picture('hop0', 1500, 560, lambda d, w, h, im: hoplites(d, w, h, im)), .85), math.pi / 2); panel(-13.25, 5.4, 2.4, 9.6, 3.6, picmat(picture('hop1', 1500, 560, lambda d, w, h, im: hoplites(d, w, h, im, '#d8b070', '#1f2f4a', 1)), .85), math.pi / 2)
    for yy in (-11.0, -.9, .4, 10.4): rbox((-13.2, yy, 2.2), (.12, .16, 4.0), g, .02)
    W = 5.0; me = mesh([(math.cos(i * TAU / 72) * W, math.sin(i * TAU / 72) * W, 0) for i in range(72)], [tuple(range(72))]); u = me.uv_layers.new(name='uv')
    for l in me.loops: v = me.vertices[l.vertex_index].co; u.data[l.index].uv = (.5 + v.x / W / 2, .5 + v.y / W / 2)
    obj('worldmap', me, picmat(picture('worldmap', 1500, 1500, worldmap), .45), (1.4, -6.6, .03)); torus((1.4, -6.6, .02), W + .1, .09, g, n=128)
    # the writing table, the shelves, the clay lamps
    rbox((-3.0, 3.6, .92), (3.6, 1.5, .12), wood('#d8a878', 1.6), .03); [rbox((-3.0 + a * 1.55, 3.6 + b * .55, 0), (.16, .16, .92), wood('#b88858', 1.2), .02) for a in (-1, 1) for b in (-1, 1)]; scrolls(-3.8, 3.5, 1.04, 7, 1); scrolls(-2.2, 3.8, 1.04, 5, 2); amphora(-1.6, 3.4, 1.04, .42); shelf(-10.8, 10.6, 0, 3.6, 3.4, 5, 0, 2); shelf(-7.6, 11.4, 0, 2.4, 3.4, 5, 0, 5)
    balustrade(8.6, 12.6, 14.6, 12.6, 0, mb); balustrade(-5, 12.6, 6.2, 12.6, 0, mb); balustrade(14.6, -16, 14.6, 12.6, 0, mb)
    for x, y in ((6.9, 12.2), (14.2, 11.8), (-5.0, 12.2)): column(x, y, 0, 3.0, .34, mb, 'ionic', None, g)
    ow, _ = sk('poseidon'); grey(ow, S('marble_rock_02', 1.2, '#fff8ea', .2, 1.7, 1, .2, .4)); stamp((ow, []), 6.9, 12.2, 3.0, .3, 3.0); brazier(14.2, 11.8, 3.0, .8); brazier(-5, 12.2, 3.0, .8); amphora(11.6, 3.6, 0, 1.5); amphora(12.8, 4.4, 0, 1.2, '#1f1518', '#c8622f'); amphora(12.0, 5.2, 0, 1.0); bench(6.4, 4.0, 0, 2.6, mb, .2); K = sk('cypress'); [(stamp(K, 13.4, y, 0, y, 4.2), lathe([(.5, 0), (.6, .1), (.58, .55), (.64, .6), (.5, .6), (.45, .5), (.001, .5)], mb, (13.4, y, 0), 28)) for y in (-3.6, 8.6)]
    # Piraeus: the ship sheds, the moles, the fleet, the Long Walls to the city and its rock
    sea(-9, '#1c86bd', '#0d4a86', 300, .10, .5, None, 12, .6, 640); tr = sk('trireme')
    for (x, y, a, s) in ((8, 44, .5, 10), (26, 60, .4, 11), (-8, 74, .5, 10), (44, 92, .3, 11), (14, 104, .4, 10)): stamp(tr, x, y, -10.4, a, s)
    B = Batch(); Wn = Batch(); L = Land([(-34, 130, 60, 6, .5), (60, 150, 70, 6, .5), (8, 210, 60, 26, .35), (-60, 260, 90, 40, 1.1), (90, 280, 100, 46, 1.1)], ((8, 206, 16, 24),), 180, 700, -14, 7, .7, 2.5, .04, 6, S('marble_cliff_03', 14, '#fff0da', .6, 1.7, top=('aerial_grass_rock', 12, .5, .64, dict(tint='#d4f0a4', sat=1.1, val=1.2))), .3, 84, 330)
    sp = [(x, y, z) for x, y, z in L.spots(520, 3, .8, (-90, 110, 88, 200), (-8.6, 12))]; houses(B, Wn, sorted(sp, key=lambda p: -p[1]), ['#f2e6cc', '#ead6b0', '#f6eedc', '#e0c49a'], ['#c8643a', '#b8552f', '#d47a4a'], 5, (3.0, 5.5), (2.6, 5), 'gable'); B.build(citymat()); Wn.build(winmat()); T = sk('temple'); stamp(T, 8, 206, 24, .1, 17); stamp(T, 24, 200, 21, .2, 9); far = haze(night)
    if night: point((8, 192, 32), 9000, LAMP, 2); point((-9.5, 1, 6.6), 500, LAMP, .3); point((-9.5, -8, 6.6), 400, LAMP, .3)
    cloudbank([(420, -10, 150, 420, 8, .3)], night, 3, far=far); board('h2', 88, 340, 20, 150, night, far=far, amt=.1); board('h4', -30, 360, 34, 130, night, None, True, far, .16); cam((1.6, -19.4, 4.9), (.6, 6, 3.5), 25, mist=(60, 500))


@place('kl_thebes', day=dict(DAY), night=dict(NIT), sky=dict(day=SKY_D, night=SKY_N), spp=48)
def theatre(night):
    daylight(night, 222, 40, 5.2, .95); r = random.Random(3); mb = marbled(); st = sandstone('#fff2de', 4, 1.6, .5); L = Land([(0, 46, 46, 22, .55), (-44, 40, 40, 18, .7), (46, 44, 40, 20, .7), (-70, 120, 80, 48, 1.0), (30, 160, 100, 60, 1.0), (96, 130, 80, 40, 1.0)], ((0, 2, 21.5, 0),), 110, 1000, -2, 4, .6, 1.2, .08, 8, S('marble_cliff_03', 9, '#fff0da', .6, 1.7, top=('aerial_grass_rock', 7, .46, .62, dict(tint='#e0f0a8', sat=1.15, val=1.25))), .3, -30, 180, carve=lambda X, Y, H: np.where(np.hypot(X, Y - 2) < 30, np.minimum(H, np.maximum(0, (np.hypot(X, Y - 2) - 8.5) * .54)), H))
    for i in range(24): q = 8.6 + i * .86 + (1.2 if i > 12 else 0); sheet_ring(0, 2, q, q + .88, -1, .42 + i * .46, .10, math.pi - .10, st, 72)
    for i in range(9): a = .12 + i * (math.pi - .24) / 8; stair((8.4 * math.cos(a), 2 + 8.4 * math.sin(a), 0), (30.2 * math.cos(a), 2 + 30.2 * math.sin(a), 11.4), .95, mb, .23, False)
    disc(0, 2, .02, 8.3, S('stadium_limestone_gravel_floor', 3, '#ffeccc', .7, 1.35)); rbox((0, -14, -.5), (60, 22, .5), S('stadium_limestone_gravel_floor', 3, '#ffeccc', .7, 1.35), .02); torus((0, 2, .03), 8.25, .10, mb, n=128); torus((0, 2, .02), 4.0, .035, gold(), n=96)
    for i in range(16): a = i * TAU / 16; q = 3.9; tube([(math.cos(a) * 1.0, 2 + math.sin(a) * 1.0, .03), (math.cos(a) * q, 2 + math.sin(a) * q, .03)], .02, gold(), 2, kind='POLY')
    lathe([(.9, 0), (1.0, .1), (.8, .2), (.72, .9), (.9, 1.0), (.95, 1.1), (.001, 1.1)], mb, (0, 2, 0), 48); flames(0, 2, 1.1, .8)
    for s in (-1, 1):          # the stage's own columns and painted panels, left and right; the masks hang on them
        for i in range(3): column(s * (8.6 + i * 2.7), -4.2 - i * 1.9, 0, 6.2, .40, mb, 'ionic', None, gold())
        rbox((s * 11.3, -6.1, 6.2), (7.4, 1.0, .55), mb, .03, (0, 0, -s * .613)); rbox((s * 11.3, -6.1, 6.75), (7.2, .9, .6), paintm('#8f2a1c'), .02, (0, 0, -s * .613)); rbox((s * 11.3, -6.1, 7.35), (7.7, 1.2, .22), mb, .03, (0, 0, -s * .613))
        cloth(s * 9.95, -5.35, 5.9, 1.9, 4.4, banner('#8f2a22' if s < 0 else '#1f4f9c', '#e8b84a', '#4f1512' if s < 0 else '#12305f', 2), -s * .613, .1, s); brazier(s * 6.9, -5.2, 0, 1.15, mb, 1.5)
    # the Sphinx on her crag
    rk = S('marble_cliff_03', 6, '#fff0da', .6, 1.7, top=GRASS, ao=1.5); Land([(-9.2, 8.6, 6.2, 9.6, .42)], ((-9.2, 8.6, 1.9, 6.6),), 24, 420, -3, 2.4, .8, .8, .24, 5, rk, .5, -4, 22); q, _ = sk('gsphinx'); grey(q, S('marble_rock_02', 1.2, '#ffe6bc', .6, 1.6, 1, .2, .5)); stamp((q, []), -9.2, 8.4, 6.55, .62, 4.6)
    for i, (kd, x, y, z) in enumerate(((0, 13.9, -8.3, 3.2), (1, -13.9, -8.3, 3.2))): mask(x, y, z, 1.0, kd, -.5 if x > 0 else .5)
    Pn = sk('pine') if os.path.exists(__import__('models').path('pine')) else sk('cypress'); C = sk('cypress'); Bh = shrubs(3); n = 0
    for i, (x, y, z) in enumerate(L.spots(420, 5, .9, (-90, 90, 26, 120), (6, 50))): (stamp(Bh[i % 5], x, y, z - .15, i, r.uniform(1.0, 2.8)) if i % 3 else stamp((C, Pn)[i % 2], x, y, z - .15, i, r.uniform(4, 8)))
    T = sk('temple'); stamp(T, 21, 40, float(L.at(21, 40)) - .3, -.3, 9); flame_lamps([(math.cos(a) * 19.6, 2 + math.sin(a) * 19.6, 6.4) for a in np.linspace(.2, math.pi - .2, 15)] + [(math.cos(a) * 30.4, 2 + math.sin(a) * 30.4, 12.2) for a in np.linspace(.25, math.pi - .25, 17)], 60, .15); far = haze(night)
    cloudbank([(330, 20, 130, 330, 7, .3)], night, 8, far=far); board('h3', -56, 230, 34, 100, night, far=far, amt=.08); board('h0', 60, 260, 40, 120, night, None, True, far, .1); cam((0, -21.5, 5.6), (0, 8, 4.6), 25, mist=(60, 500))


def mask(x, y, z, s=1.0, kind=0, rz=0, col='#f0dcc0'):
    """The two masks of the stage: one weeps, one laughs."""
    n = 44; m = 34; X = np.zeros((m, n)); Y = X.copy(); Z = X.copy(); C = np.zeros((m, n, 4), np.float32); a = np.array(rgb(col)); k = np.array(rgb('#241216')); rd = np.array(rgb('#b0402c'))
    for j in range(m):
        for i in range(n):
            u, v = i / (n - 1) * 2 - 1, j / (m - 1) * 2 - 1; w = .62 * math.sqrt(max(0, 1 - (abs(v) ** 2.4) * .92)) * (1 - .12 * v); X[j, i] = u * w; Z[j, i] = -v * .82; Y[j, i] = -.42 * math.sqrt(max(0, 1 - u * u * .96)) * math.sqrt(max(0, 1 - v * v * .8)); Y[j, i] -= .13 * math.exp(-(u / .16) ** 2 - ((v - .10) / .22) ** 2); px, pz = u * w, -v * .82; c = a.copy()
            for q in (-1, 1):
                e = ((px - q * .24) / .15) ** 2 + ((pz - .20 - q * px * (.25 if kind == 0 else -.1)) / .075) ** 2
                if e < 1: c = k
                br = abs(pz - (.40 + (.10 if kind == 0 else -.02) - (abs(px) - .05) * (.5 if kind == 0 else -.25) * 1.0 - (abs(px) - .26) ** 2 * 1.6))
                if br < .028 and .07 < abs(px) < .44: c = k
            my = -.36 + ((px / .30) ** 2 * (-.16 if kind == 0 else .20)); th = .085 * math.sqrt(max(0, 1 - (px / .32) ** 2)) + .012
            if abs(px) < .32: c = k if abs(pz - my) < th else (rd if abs(pz - my) < th + .035 else c)
            C[j, i] = c
    obj('mask', sheetmesh(X * s, Y * s, Z * s, cols=C.reshape(-1, 4)), M(vcol=True, rough=.55, bump=.15, bscale=20, key='mask'), (x, y, z), (0, 0, rz))
    for i in range(15): t = -1.25 + i * 2.5 / 14; sphere((x + math.sin(t) * .60 * s * math.cos(rz), y + math.sin(t) * .60 * s * math.sin(rz) - .06, z + (math.cos(t) * .80 + .04) * s), .12 * s, paintm('#5a2a1a' if kind == 0 else '#c98a2e'), seg=14)


@place('kl_agora', day=dict(DAY), night=dict(NIT), sky=dict(day=SKY_D, night=SKY_N), spp=48)
def agora(night):
    daylight(night, 138, 40, 5.2, .95); r = random.Random(6); mb = marbled(); st = sandstone('#ffefd4', 4, 1.6, .6); gr = S('stadium_limestone_gravel_floor', 3.2, '#ffe8c4', .8, 1.35, 1, .8, .95); L = Land([(16, 96, 62, 40, .34), (-60, 150, 90, 42, 1.0), (110, 170, 90, 50, 1.0), (-40, 60, 30, 9, .6)], ((16, 92, 26, 34),), 130, 1000, 0, 9, .8, 2.4, .05, 4, S('marble_cliff_03', 10, '#fff0da', .6, 1.7, 1.1, top=('aerial_grass_rock', 8, .52, .66, dict(tint='#dcf0a8', sat=1.15, val=1.25))), .5, -26, 220, carve=lambda X, Y, H: np.where(Y < 26, 0, H)); terrain(lambda x, y: .05 + .06 * fbm(x, y, .3), -60, 60, -26, 34, 90, 60, gr)
    # the rock of Athena
    temple(20, 88, 34, 21, 8, 9.2, 30, 9, -.32, None, 'doric', '#e8d8c0', '#2f5e9e', '#a8341f', stepn=3, door=True, lit=True); wall([(-8, 78), (6, 68), (30, 67), (42, 78)], 7, 2, st, .12, 1.0, 28, False); T = sk('temple'); stamp(T, -1, 82, 33, .3, 11); at, _ = sk('athena') if os.path.exists(__import__('models').path('athena')) else sk('apollo'); grey(at, bronze('#c08a3a', .35)); rbox((8, 74, 33), (3, 3, 2.4), st, .05); stamp((at, []), 8, 74, 35.4, .1, 9.5)
    # the stoas on either side, the plane trees, the stalls
    for s in (-1, 1):
        for i in range(9): column(s * 13.4, -9 + i * 4.0, 0, 5.4, .38, mb, 'doric' if s < 0 else 'ionic', None, gold() if s > 0 else None)
        rbox((s * 13.4, 7, 5.4), (.9, 34, .55), mb, .02); rbox((s * 13.4, 7, 5.95), (.84, 34, .6), paintm('#24568f' if s < 0 else '#a8341f'), .02); rbox((s * 13.4, 7, 6.55), (1.2, 34.4, .22), mb, .02); rbox((s * 17.2, 7, 6.7), (8.6, 34.6, .3), tiles(), .04, (0, s * .12, 0)); rbox((s * 20.4, 7, 0), (.5, 34, 6.6), plaster('#f3d9b0'), .02)
        for i in range(17): rbox((s * 13.4 - s * .02, -9.6 + i * 2.06, 6.0), (.92, .6, .5), mb, .02)
    oak = sk('oak', only=None); O = bake(lambda: (trunk([(0, 0, -.2), (.15, 0, 1.6), (-.1, .1, 3.0), (.1, 0, 4.4)], [.55, .40, .34, .22], '#8a7a66', '#5a4a3c'), [trunk([(0, 0, 2.6), (math.cos(a) * 1.1, math.sin(a) * 1.1, 3.8), (math.cos(a) * 2.3, math.sin(a) * 2.3, 4.6)], [.26, .17, .06], '#8a7a66', '#5a4a3c') for a in (0, 1.3, 2.6, 3.9, 5.1)], canopy([(math.cos(a) * d, math.sin(a) * d, 5.0 + z, q) for a, d, z, q in [(i * 1.1, r.uniform(.4, 2.4), r.uniform(-.5, 1.4), r.uniform(.9, 1.4)) for i in range(13)]], .24, 95, cols=('#3f6a24', '#a4c84a'), seed=3)))
    for x, y, s in ((-8.6, 9.5, 1.15), (9.0, 14, 1.25), (-4.2, 24, 1.1), (3.6, 27, 1.0)): stamp(O, x, y, 0, x, s); lathe([(1.2, 0), (1.3, 0), (1.3, .5), (1.05, .5), (1.05, .3), (.001, .3)], st, (x, y, 0), 28, smooth=False)
    stall(-9.0, -2.6, 3.6, '#b8402f', rz=.5, goods=0, seed=1); stall(-10.4, 3.6, 3.4, '#2f5d8c', rz=.9, goods=1, seed=2); stall(9.2, -2.2, 3.6, '#c98a2e', rz=-.5, goods=2, seed=3); stall(10.4, 4.4, 3.4, '#5e7a3a', rz=-.9, goods=3, seed=4)
    lathe([(1.5, 0), (1.5, .25), (1.2, .25), (1.2, .5), (.8, .5), (.72, 1.5), (.9, 1.6), (.9, 1.75), (.001, 1.75)], mb, (0, 11.5, 0), 48, smooth=False); ap = sk('apollo'); stamp(ap, 0, 11.5, 1.75, 0, 4.0); bench(-3.6, 6.4, 0, 2.4, mb, .5); bench(3.6, 6.4, 0, 2.4, mb, -.5); amphora(-6.4, -5.2, 0, 1.2); amphora(-5.6, -5.8, 0, .9, '#1f1518', '#c8622f'); brazier(-12.0, -8.6, 0, 1.0, mb, 1.6); brazier(12.0, -8.6, 0, 1.0, mb, 1.6)
    B = Batch(); Wn = Batch(); sp = [(x, y, z) for x, y, z in L.spots(420, 9, .9, (-90, 100, 34, 110), (.5, 20), [(16, 92, 28)])]; houses(B, Wn, sorted(sp, key=lambda p: -p[1]), ['#f2e6cc', '#ead6b0', '#f6eedc', '#e0c49a'], ['#c8643a', '#b8552f', '#d47a4a'], 5, (3.0, 5.0), (2.6, 4.6), 'gable'); B.build(citymat()); Wn.build(winmat()); C = sk('cypress'); Bh = shrubs(3)
    for i, (x, y, z) in enumerate(L.spots(260, 15, .9, (-90, 100, 30, 120), (.5, 40), [(16, 92, 27)])): (stamp(Bh[i % 5], x, y, z - .15, i, r.uniform(1.2, 3.0)) if i % 3 else stamp(C, x, y, z - .15, i, r.uniform(4, 8)))
    if night: [point((s * 16.6, y, 4.6), 260, LAMP, .3) for s in (-1, 1) for y in (-5, 5, 15)]; point((16, 66, 40), 16000, LAMP, 2); point((-8.6, -4, 2.4), 60, LAMP, .1); point((9, -4, 2.4), 60, LAMP, .1)
    far = haze(night); cloudbank([(420, 10, 150, 420, 8, .3)], night, 13, far=far); board('h2', -40, 300, 40, 130, night, far=far, amt=.08); board('h3', 96, 320, 36, 140, night, None, True, far, .1); cam((0, -21, 4.9), (.8, 8, 5.2), 26, mist=(60, 500))


def shadowplay(d, w, h, im):
    """What the prisoners see: a jar, a horse, a bird, a tree, a man with a load."""
    k = (18, 10, 12, 235)
    def P(cx, cy, s, pts): d.polygon([(cx + x * s, cy + y * s) for x, y in pts], fill=k)
    P(w * .10, h * .9, h * .7, [(-.10, 0), (.10, 0), (.07, -.06), (.20, -.38), (.20, -.52), (.08, -.68), (.09, -.80), (.14, -.84), (-.14, -.84), (-.09, -.80), (-.08, -.68), (-.20, -.52), (-.20, -.38), (-.07, -.06)]); d.arc([w * .10 - h * .22, h * .30, w * .10 - h * .02, h * .52], 100, 290, fill=k, width=int(h * .02)); d.arc([w * .10 + h * .02, h * .30, w * .10 + h * .22, h * .52], 250, 80, fill=k, width=int(h * .02))
    P(w * .33, h * .9, h * .8, [(-.42, -.62), (-.36, -.70), (-.32, -.80), (-.24, -.66), (-.10, -.56), (.22, -.54), (.34, -.50), (.42, -.30), (.38, -.28), (.32, -.42), (.30, -.28), (.34, 0), (.27, 0), (.22, -.26), (.14, -.30), (-.10, -.28), (-.14, 0), (-.21, 0), (-.20, -.30), (-.26, -.42), (-.30, -.52), (-.38, -.54)])
    P(w * .56, h * .9, h * .8, [(-.05, 0), (.05, 0), (.04, -.34), (.18, -.40), (.30, -.52), (.26, -.66), (.30, -.80), (.14, -.90), (0, -.98), (-.14, -.90), (-.30, -.82), (-.26, -.66), (-.32, -.52), (-.18, -.40), (-.04, -.34)])
    P(w * .76, h * .72, h * .8, [(-.30, -.10), (-.10, -.22), (.0, -.50), (.12, -.60), (.10, -.24), (.22, -.22), (.32, -.16), (.40, -.14), (.32, -.10), (.20, -.04), (.02, 0), (-.16, -.02)])
    P(w * .92, h * .9, h * .8, [(-.10, 0), (-.03, 0), (.0, -.26), (.05, 0), (.12, 0), (.07, -.36), (.06, -.60), (.18, -.66), (.18, -.72), (.05, -.70), (.05, -.78), (.16, -.80), (.16, -.98), (-.16, -.98), (-.16, -.80), (-.05, -.80), (-.06, -.70), (-.10, -.60), (-.06, -.34)])


@place('kl_cave', day=dict(DAY, expo=1.35), night=dict(NIT, expo=1.6), sky=dict(day=dict(stops=[(0, '#9fd0f4'), (1, '#e8f4fb')], brush=0), night=dict(stops=[(0, '#0d2352'), (1, '#275190')], stars=500, brush=0)), spp=64)
def cave(night):
    sky('#1c2430' if not night else '#0a1024', '#241c18' if not night else '#0c1022', .35); r = random.Random(4); rk = S('rock_face_03', 7, '#ffdcb8', .8, 1.5, 1.15, 1.2, .95, ao=2.5); fl = S('stadium_limestone_gravel_floor', 3.2, '#e8c8a0', .8, .95, 1.1, 1, .95)
    n, m = 620, 420; U, V = np.meshgrid(np.linspace(-.12, math.pi + .12, n), np.linspace(-24, 26, m)); R0 = 15 + 1.5 * np.sin(V * .2) - 5.5 * nz.ss(14, 26, V); X, Z = np.cos(U) * R0 * 1.08, np.sin(U) * R0 * .82 - 1.2; Y = V; o = nz.ridge(X, Y, Z, .10, 6) * 3.4 + nz.billow(X, Y, Z, .3, 4) * 1.0 + (nz.cells(X, Y, Z, .28)[1] - nz.cells(X, Y, Z, .28)[0]) * -1.1; X2, Z2 = X * (1 - o / R0 * .9), Z - np.sin(U) * o * .9; Y2 = Y + nz.fbm(X, Y, Z, .2, 3) * 1.4; me = sheetmesh(X2, Y2, Z2); obj('cavern', me, rk); terrain(lambda x, y: .14 * fbm(x, y, .35) + .03 * max(0, y - 8) ** 1.5 * .6, -20, 20, -26, 30, 120, 160, fl)
    # the end wall on the left holds the shadows; the way up is on the right
    Xw, Zw = np.meshgrid(np.linspace(-19, 6.4, 420), np.linspace(-1, 15, 260)); Yw = 15.6 + nz.ridge(Xw, 0 * Xw, Zw, .14, 6) * -1.6 + nz.fbm(Xw, 0 * Xw, Zw, .5, 4) * .5 + nz.ss(-4, 6.4, Xw) * 3; obj('endwall', sheetmesh(Xw, Yw, Zw), S('rock_face_03', 7, '#ffe2bc', .7, 1.9, 1.05, .8, .95))
    pm = picmat(picture('shadowplay', 1800, 640, shadowplay), 1); p = panel(-7.6, 13.0, 3.3, 15.4, 5.4, pm); p.visible_shadow = False; spot((-6.6, 3.8, 2.6), (-7.6, 14.5, 6.0), 5200, '#ff9a3c', 92, .5, .25)
    rbox((-7.4, 7.4, 0), (13.5, .7, 1.5), sandstone('#e8c8a0', 3, 1.1), .06); rbox((-7.4, 3.6, 0), (4.2, 2.0, .5), sandstone('#d8b890', 3, 1.0), .06); flames(-7.6, 3.6, .55, 1.9, 18, 3, 900); [tube([(-8.5 + i * .34, 3.1 + (i % 2) * .5, .55), (-7.0 - i * .1, 4.0 - (i % 3) * .4, .8)], .10, S('bark_brown_02', 1, None, 1, 1.0)) for i in range(5)]
    for i, (x, y) in enumerate(((-11.6, -1.2), (-8.6, -1.9), (-5.6, -1.6))): bench(x, y, 0, 2.0, sandstone('#d8b890', 3, 1.05), .1 * (i - 1)); torus((x - .3, y - .5, .32), .17, .03, M('#5a5450', metal=1, rough=.6), (1.2, 0, .3)); torus((x + .1, y - .56, .2), .17, .03, M('#5a5450', metal=1, rough=.6), (.3, .4, .3))
    # the climb into the light
    Ls = Land([(17.5, 24, 13, 13, .7)], (), 40, 460, -2, 1.6, .85, 1.0, .2, 6, rk, .5, 8, 34); a, b = Vector((8.0, 6.0, .1)), Vector((12.2, 20.5, 6.6)); stair(a, b, 3.0, sandstone('#ffe8c8', 3, 1.5), .26, False)
    lit = '#fff4d8' if not night else '#a9c8ff'; e = 1 if not night else .22; q = extrude([(math.cos(t) * 3.4 * (1 + .12 * math.sin(t * 5)), 3.4 + math.sin(t) * 3.9 * (1 + .10 * math.sin(t * 3 + 1))) for t in np.linspace(0, TAU, 40)[:-1]], .05, M('#000000', emit=0), (12.4, 25.6, 5.6)); q.hide_render = True; spot((13.6, 27.5, 18.5), (8.0, 4.0, 0), 26000 * e, lit, 58, .35, .5); area((12.6, 23.8, 10.6), (9.0, 6, 1), 5, 2600 * e, lit); point((12.4, 21, 9.5), 1500 * e, lit, .6)
    X3 = np.cos(U); ivy(9.2, 15.6, 21.2, 12.6, 3.4, 26, 5, ('#2f5a22', '#8fc24a'), .22); C = parts('fern_02')
    for i in range(16): x, y = r.uniform(5.2, 13.5), r.uniform(4, 15); (obj('fern', C[i % len(C)][0], None, (x, y, .2 + max(0, (y - 6) * .4) * (1 if 7 < x < 12.5 else .2)), (0, 0, i), (2.2,) * 3) if abs(x - (8 + (y - 6) * .29)) > 1.7 else None)
    for i in range(60): a = r.uniform(.5, 2.6); y = r.uniform(-8, 14); L_ = r.uniform(.6, 2.6); x, z = math.cos(a) * 12.6, math.sin(a) * 10.4; (lathe([(L_ * .16, 0), (L_ * .10, -L_ * .4), (.001, -L_)], rk, (x, y, z), 9) if z > 7 else None)
    amphora(4.4, 3.0, 0, 1.2); amphora(5.2, 3.8, 0, .9, '#1f1518', '#c8622f'); scrolls(2.6, 2.2, .5, 5); rbox((2.6, 2.2, 0), (1.3, .8, .5), sandstone('#d8b890', 3, 1.05), .05); brazier(13.2, -4.4, 0, 1.0); [put('rock_07', (x, y, -.1), s, x) for x, y, s in ((-13.4, -6.4, 1.3), (12.0, 1.0, 1.4), (-13.0, 9.4, 1.2))]
    cam((0, -17.5, 4.2), (.8, 6, 4.5), 23, mist=(60, 500))


@place('kl_lyceum', day=dict(DAY), night=dict(NIT), sky=dict(day=SKY_D, night=SKY_N), spp=48)
def lyceum(night):
    daylight(night, 230, 42, 5.2, .95); r = random.Random(8); mb = marbled(); st = sandstone('#ffefd4', 4, 1.6, .6); G = lambda x, y: .10 * fbm(x, y, .3) + .02 * max(0, y - 6); terrain(G, -60, 60, -26, 70, 120, 110, S('aerial_grass_rock', 6, '#d8f0a4', 1.15, 1.35, 1, .9, .95)); path = S('stadium_limestone_gravel_floor', 3.2, '#ffe8c4', .8, 1.4)
    P = lambda t: (1.6 * math.sin(t * .22), -22 + t * 1.0); b = Batch(); v = []
    for i in range(60): x, y = P(i); v += [(x - 2.6, y, G(x - 2.6, y) + .05), (x + 2.6, y, G(x + 2.6, y) + .05)]
    obj('path', mesh(v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(59)], True), path); on = lambda x, y: abs(x - 1.6 * math.sin((y + 22) * .22)) < 2.75
    # the covered walk that gave the school its name
    for i in range(9):
        y = -11 + i * 3.7
        for x in (-12.6, -8.4): column(x, y, 0, 4.9, .34, mb, 'ionic', None, gold())
    for x in (-12.6, -8.4): rbox((x, 3.8, 4.9), (.8, 32, .5), mb, .02); rbox((x, 3.8, 5.4), (.76, 32, .45), paintm('#24568f'), .02)
    rbox((-10.5, 3.8, 5.85), (5.6, 32.6, .2), mb, .02)
    for s in (-1, 1): rbox((-10.5 + s * 1.5, 3.8, 6.35), (3.3, 32.8, .22), tiles(), .03, (0, s * .32, 0))
    rbox((-10.5, 3.8, -.02), (5.2, 32.4, .14), S('marble_01', 4.2, '#fff6e8', .5, 1.35, 1, .5, .3), .02); ivy(-8.6, -8.2, -9, 4.8, 2.2, 10, 2)
    # the pool, the beds, the collections he set the world to bring him
    lathe([(3.6, 0), (3.8, 0), (3.8, .5), (3.4, .5), (3.4, .3), (.001, .3)], mb, (8.4, 5.4, 0), 64, smooth=False); disc(8.4, 5.4, .4, 3.42, M('#2f9fc0' if not night else '#1f5f9f', rough=.05, coat=.8, bump=.3, bscale=3)); lathe([(.5, 0), (.34, .3), (.3, 1.2), (1.2, 1.5), (1.3, 1.62), (1.1, 1.62), (.3, 1.5), (.2, 2.1), (.6, 2.3), (.001, 2.3)], mb, (8.4, 5.4, .3), 40); [fall([(8.4 + math.cos(a) * 1.2, 5.4 + math.sin(a) * 1.2, 1.9), (8.4 + math.cos(a) * 1.5, 5.4 + math.sin(a) * 1.5, 1.7), (8.4 + math.cos(a) * 1.7, 5.4 + math.sin(a) * 1.7, .4)], .34, seed=int(a * 9), threads=0) for a in (3.6, 4.4, 5.2, 6.0)]
    for i, (x, y) in enumerate(((7.0, 3.6), (9.8, 4.0), (10.4, 6.8))): lilypad(x, y, .5, i, '#4d9a4a', .42); lotus((x, y, .45), .34, ('#ffffff', '#f27ab0', '#c9a8f0')[i], '#fff2ea', 4, 9, .3)
    rbox((-4.8, 1.6, .9), (3.6, 1.5, .12), wood('#d8a878', 1.6), .03, (0, 0, .15)); [rbox((-4.8 + a * 1.5, 1.6 + b * .5 + a * .22, 0), (.15, .15, .9), wood('#b88858', 1.2), .02) for a in (-1, 1) for b in (-1, 1)]; scrolls(-5.8, 1.4, 1.02, 6, 3); sh = parts('lambis_shell'); obj('shell', sh[0][0], None, (-4.6, 1.5, 1.05), (0, 0, .6), (1.6,) * 3); [torus((-3.7, 1.8, 1.36), .30, .022, gold(), q) for q in ((math.pi / 2, 0, 0), (0, .4, 0), (math.pi / 2, 0, 1.2))]; tube([(-3.7, 1.8, 1.02), (-3.7, 1.8, 1.1)], .06, gold()); shelf(-11.4, 12.4, .1, 3.0, 3.2, 5, 0, 4)
    ob, _ = sk('zeus'); hd = put('marble_bust_01', (5.2, -2.2, 1.35), 2.2, .5); column(5.2, -2.2, 0, 1.35, .34, mb); ol = sk('olive') if os.path.exists(__import__('models').path('olive')) else None
    for i, (x, y, h) in enumerate(((12.6, 11, 6.4), (15.6, 1.0, 6.0), (4.6, 17, 6.6), (-3.6, 20, 6.4), (12, 23, 7))): (stamp(ol, x, y, G(x, y) - .1, i * 1.3, h) if ol else olive(x, y, G(x, y), h * .8, seed=i))
    C = sk('cypress'); [stamp(C, 17.5 + (i % 2) * 1.5, -4 + i * 4.2, 0, i, 7.5) for i in range(8)]; [stamp(C, -6 + i * 3.4, 34 + (i % 2) * 2, .5, i, 8.5) for i in range(10)]; Bh = shrubs(3)
    for i in range(60): x, y = r.uniform(-6, 17), r.uniform(-4, 30); (stamp(Bh[i % 5], x, y, G(x, y) - .06, i, r.uniform(.4, 1.0)) if not on(x, y) and math.hypot(x - 8.4, y - 5.4) > 4.6 and abs(x + 4.8) > 2.4 else None)
    Gs = [(x, y, G(x, y)) for x, y in ((r.uniform(-7.6, 17), -14 + 40 * r.random() ** 1.6) for _ in range(9000)) if not on(x, y) and math.hypot(x - 8.4, y - 5.4) > 4.0]; grass(Gs, .26, .035, ('#4f8a2e', '#b8dc62'), 5)
    for i in range(190): x, y = r.uniform(-7.4, 15), r.uniform(-8, 16); (flower((x, y, G(x, y) + r.uniform(.22, .42)), r.uniform(.08, .14), r.choice(['#ffffff', '#f2c230', '#d8408a', '#7a5fd0', '#e8542f']), '#ffd84a', 7, 1, .2, stem=.32) if not on(x, y) and math.hypot(x - 8.4, y - 5.4) > 4.4 and math.hypot(x + 4.8, y - 1.6) > 2.6 else None)
    tor = G(1.8, -3.4) + .05; sphere((3.0, -4.6, tor + .22), .40, S('dry_riverbed_rock', 1.0, '#c8b070', 1, 1.2), (1.15, .85, .62), 28); [sphere((3.0 + a, -4.6 + b, tor + .06), .10, M('#8a7a4a', rough=.9)) for a in (-.3, .3) for b in (-.28, .22)]; sphere((3.5, -4.7, tor + .24), .13, M('#8a7a4a', rough=.9), (1.3, .9, .9), 16)
    L = Land([(40, 120, 60, 46, .9), (-50, 150, 80, 36, 1.1), (110, 170, 90, 40, 1.1)], ((40, 118, 6, 42),), 150, 700, -2, 8, .75, 2.4, .05, 5, S('marble_cliff_03', 10, '#fff0da', .6, 1.7, top=('aerial_grass_rock', 9, .48, .62, dict(tint='#dcf0a8', sat=1.15, val=1.2))), .4, 60, 230); stamp(sk('temple'), 40, 118, 42, -.2, 11); brazier(-6.6, -7.4, 0, 1.0, mb, 1.5); brazier(6.8, -7.0, 0, 1.0, mb, 1.5); bench(4.0, 1.6, 0, 2.4, mb, -.3)
    if night: [point((-10.5, y, 4.3), 170, LAMP, .2) for y in (-8, 0, 8, 16)]; point((8.4, 3.4, 1.4), 60, '#8fd0ff', .3)
    far = haze(night); cloudbank([(330, 0, 130, 330, 7, .3)], night, 30, far=far); board('h1', -30, 260, 30, 110, night, far=far, amt=.08); board('h4', 90, 280, 36, 110, night, None, True, far, .1); cam((0, -20.5, 4.7), (.6, 6, 3.9), 26, mist=(60, 500))


@place('kl_styx', day=dict(DAY, expo=1.25, sat=1.25), night=dict(NIT, expo=1.6), sky=dict(day=dict(stops=[(0, '#0e2a36'), (.5, '#1c5a5e'), (1, '#6fb0a0')], brush=0), night=dict(stops=[(0, '#060d1c'), (.5, '#0d2a44'), (1, '#1f5a72')], brush=0)), spp=64)
def styx(night):
    sky('#4f9a94' if not night else '#1a4a72', '#3a6a62' if not night else '#143450', .55 if not night else .3, '#1a2a2c'); r = random.Random(9); rk = S('dark_rock_02', 8, '#c8d8d4', .5, 2.6, 1.15, 1.1, .95, ao=2.5, top=('aerial_grass_rock', 6, .62, .8, dict(tint='#a8d0b8', sat=.7, val=1.0))); mb = marbled('#e4ece4'); sun(152, 52, 2.6 if not night else .5, '#d8f4e0' if not night else '#86b8ff', 1)
    sea(-.55, '#1a8f8c' if not night else '#1b5f86', '#083a44' if not night else '#06203a', 160, .06, .6, None, -26, .35, 560); G = lambda x, y: .55 - .30 * max(0, y + 3.5 + 1.8 * math.sin(x * .3) - .5 * max(0, abs(x) - 7)) + .10 * fbm(x, y, .4); terrain(G, -30, 30, -26, 12, 130, 90, S('rocks_ground_02', 4, '#b8c4b0', .6, 1.2, 1.1, 1, .95, top=('aerial_grass_rock', 5, .66, .84, dict(tint='#c0e0b8', sat=.8, val=1.1))))
    Land([(-22, 22, 15, 30, .42), (-32, 44, 24, 44, .5), (24, 24, 16, 34, .42), (36, 48, 26, 46, .5), (0, 78, 34, 22, .5)], ((0, 72, 14, 3.0),), 70, 1100, -5, 5, .8, 2.4, .10, 6, rk, .6, 4, 110)
    n, m = 420, 300; X, Y = np.meshgrid(np.linspace(-46, 46, n), np.linspace(-14, 80, m)); Zr = 23 + .012 * X * X * -1 - nz.ridge(X, Y, 0, .10, 6) * 9 - nz.ss(.55, .92, nz.billow(X, Y, 3, .28, 2)) * 3.4 + nz.ss(6, 0, np.hypot(X - 9, Y - 34) * .8) * 10; obj('roof', sheetmesh(X, Y, Zr), rk)
    for i in range(80): x, y = r.uniform(-24, 24), r.uniform(4, 50); L = r.uniform(1.6, 7); lathe([(L * .15, 0), (L * .10, -L * .3), (L * .05, -L * .7), (.001, -L)], rk, (x, y, 17.5 - .012 * x * x), 10)
    # the gate of the house below, with its blue fires
    for i, x in enumerate((-9, -5.4, 5.4, 9)): column(x, 58, 1.6, 14, 1.0, S('dark_rock_02', 5, '#aab8c8', .4, 2.4, 1, .6, .6), 'doric')
    bk = S('dark_rock_02', 6, '#aab8c8', .4, 2.3, 1, .8, .7); rbox((0, 58, 15.6), (22, 3, 1.6), bk, .1); rbox((0, 58, 17.2), (21, 2.8, 1.8), paintm('#5a1f2a'), .05); extrude([(-11.4, 0), (11.4, 0), (0, 4.2)], 2.8, bk, (0, 58, 19.0)); rbox((0, 59.6, 1.6), (9.4, .5, 14), bronze('#7a6a4a', .5), .05); steps(0, 58, -1, 24, 6, 5, .6, .9, bk)
    for s in (-1, 1): lathe([(.5, 0), (.9, .3), (.5, .7), (1.5, 1.5), (1.7, 2.0), (.001, 1.9)], bk, (s * 13.4, 53, 1.0), 32, 1.2); bflame(s * 13.4, 53, 3.3, 3.2); (point((s * 13.4, 50, 6), 5200 if night else 2400, '#5fc4ff', .6))
    # the ferryman's boat, the lantern, the obol jar
    hull = []; nb, mb_ = 44, 13; Xb = np.zeros((mb_, nb)); Yb = Xb.copy(); Zb = Xb.copy()
    for i in range(nb):
        t = i / (nb - 1) * 2 - 1; w = 1.05 * (1 - abs(t) ** 2.6) + .03; up = 1.7 * abs(t) ** 3.6
        for j in range(mb_): a = math.pi * j / (mb_ - 1); Xb[j, i] = t * 4.4; Yb[j, i] = -math.cos(a) * w; Zb[j, i] = .75 - math.sin(a) * .95 * (1 - .4 * abs(t)) + up
    wd = S('weathered_brown_planks', 1.6, '#8a7a6a', .7, 1.0, 1.1, 1, .8); bo = obj('boat', sheetmesh(Xb, Yb, Zb), wd, (5.6, 5.4, -.62), (0, 0, .38)); sm = bo.modifiers.new('s', 'SOLIDIFY'); sm.thickness = .09
    T = Matrix.Translation((5.6, 5.4, -.62)) @ Matrix.Rotation(.38, 4, 'Z'); W = lambda x, y, z: tuple(T @ Vector((x, y, z))); [tube([W(s * 4.4, 0, 2.3)] + [W(s * (4.4 + math.sin(q) * .5 * (1 - i / 16)), 0, 2.3 + .5 - math.cos(q) * .5 * (1 - i / 16)) for i, q in enumerate(np.linspace(0, 6, 14))], .08, wd) for s in (-1, 1)]; [rbox(W(x, 0, .55), (.4, 1.6, .07), wd, .02, (0, 0, .38)) for x in (-1.8, .4, 2.2)]
    tube([W(-3.6, 0, 1.4), W(-3.7, 0, 3.7), W(-3.2, 0, 4.1), W(-2.9, 0, 3.8)], .05, bronze('#7a6a4a', .5)); lathe([(.05, .5), (.24, .4), (.26, 0), (.05, -.08)], lamp('#8fe0ff', 5, 12), W(-2.9, 0, 3.25), 12); point(W(-2.9, -.6, 3.3), 130 if not night else 260, '#8fe0ff', .15); tube([W(1.2, .9, .3), W(3.4, 2.2, 4.8)], .05, wood('#c8b090'))
    # the golden bough on its dark tree
    bx, by = -6.6, 5.6; Land([(bx, by, 5, 2.4, .5)], ((bx, by, 2.0, 1.1),), 20, 300, -3, 2, .7, .5, .3, 2, rk, .4, -4, 16); tr = '#4a3a34'
    trunk([(bx, by, .8), (bx + .3, by, 2.2), (bx - .2, by, 3.8), (bx + .3, by, 5.4)], [.62, .42, .36, .22], tr, '#1f1816'); GB = []
    for i in range(11):
        a = i * 2.4; z0 = 2.8 + i * .26; L = r.uniform(1.4, 2.6); p = [(bx + .1, by, z0), (bx + math.cos(a) * L * .5, by + math.sin(a) * L * .4, z0 + .7), (bx + math.cos(a) * L, by + math.sin(a) * L * .7, z0 + 1.1 + r.uniform(0, .5))]; trunk(p, [.15, .09, .035], tr, '#1f1816'); GB.append((*p[2], r.uniform(.5, .8)))
    canopy(GB[:9], .22, 85, cols=('#16342c', '#3f6a4a'), seed=4); q = GB[9]; g = M('#ffc63a', metal=1, rough=.28, emit=.5 if not night else 1.1, ecol='#ffae2a'); c = (bx + 1.5, by - 1.3, 3.5); trunk([(bx + .2, by, 3.2), (bx + .9, by - .7, 3.7), c], [.12, .07, .03], '#c8902a', '#7a5a1a'); canopy([(c[0], c[1], c[2], .62), (c[0] + .5, c[1] - .1, c[2] - .3, .42), (c[0] - .3, c[1], c[2] + .4, .4)], .24, 60, g, seed=2, W=.36); point((c[0], c[1] - .8, c[2]), 210, '#ffc04a', .3)
    for i in range(220): x, y = r.uniform(-15, 15), r.uniform(-11, 4); h = r.uniform(.4, .95); (asphodel(x, y, G(x, y), h, r) if G(x, y) > .08 and not (abs(x) < 4.6 and y < -2) else None)
    Gs = [(x, y, G(x, y)) for x, y in ((r.uniform(-16, 16), r.uniform(-16, 4)) for _ in range(5200)) if G(x, y) > .02 and abs(x) > 1.5]; grass(Gs, .34, .035, ('#2f5a4a', '#9ac8a0'), 5)
    for i in range(6): brazier_blue(((-9.4, -4.4), (9.6, -4.0))[i % 2][0], ((-9.4, -4.4), (9.6, -4.0))[i % 2][1], G(9, -4)) if i < 2 else None
    fall([(16.2, 22, 15.5), (15.8, 20.2, 14.6), (15.4, 19, -.4)], (1.8, 1.9, 2.6), fallmat('#3f9a9c', '#e4fbf4', .25), seed=4); fall([(-15.0, 24, 12), (-14.6, 22, 11), (-14.2, 21, -.4)], (1.3, 1.4, 2.0), fallmat('#3f9a9c', '#e4fbf4', .25), seed=5); spot((9, 34, 30), (4, 8, 0), 26000 if not night else 5000, '#d8fff0' if not night else '#8fc0ff', 26, .5, .6)
    cam((0, -20, 4.8), (0, 8, 5.4), 26, mist=(60, 500))


def bflame(x, y, z, s): return blueflames(x, y, z, s)


def blueflames(x, y, z, s=1.0):
    r = random.Random(int(x * 7 + y)); 
    for k, (c, q, w) in enumerate((('#1f6fff', 1.0, 2.4), ('#4fc0ff', .74, 3.4), ('#d8f8ff', .46, 5))):
        for i in range(8): a = r.uniform(0, TAU); d = r.uniform(0, .2) * q; h = r.uniform(.5, 1.1) * q; lathe([(.001, 0), (.10 * q, h * .2), (.08 * q, h * .5), (.001, h)], M('#000000', emit=w, ecol=c, rough=1, key='bf%d' % k), (x + math.cos(a) * d * s, y + math.sin(a) * d * s - k * .03, z), 10, s)


def brazier_blue(x, y, z): brazier(x, y, z, 1.1, None, 0, False); blueflames(x, y, z + .4, .9); point((x, y - .3, z + 1.0), 160 if not lib.NIGHT else 260, '#5fc4ff', .2)


def asphodel(x, y, z, h, r):
    """The pale flower of the meadows below."""
    k = ('asph', 0)
    if k not in lib._ph:
        def make():
            q = random.Random(1); tube([(0, 0, 0), (.02, 0, .5), (0, 0, 1)], .012, M('#7a9a7a', key='asphst'), 3); v, f = leaf_vf(1, .42, .2, .1, 3); ms = []; cs = []
            for i in range(20):
                t = i / 20; a = i * 2.4; c = Vector((math.cos(a) * .06 * (1.2 - t), math.sin(a) * .06 * (1.2 - t), .52 + t * .5)); s = .10 * (1.15 - t * .75)
                for j in range(6): ms.append(np.array(Matrix.Translation(c) @ facing((math.cos(a), math.sin(a), .35), j * TAU / 6) @ Matrix.Rotation(.35, 4, 'X') @ Matrix.Scale(s, 4))); cs.append(mixc('#ffffff', '#e6d8f0', q.random()))
            obj('fl', many(v, f, ms, cs), M(vcol=True, rough=.6, thin=.4, emit=.12, key='asphfl'))
        lib._ph[k] = bake(make)
    stamp(lib._ph[k], x, y, z, r.uniform(0, 6), h)


@place('kl_rome', day=dict(DAY), night=dict(NIT), sky=dict(day=dict(stops=[(0, '#2566c4'), (.5, '#5a9ee2'), (.82, '#c8def0'), (1, '#f6dcae')], brush=0), night=SKY_N), spp=48)
def rome(night):
    daylight(night, 236, 32, 5.0, .95, '#ffe4b4'); r = random.Random(12); mb = marbled(); st = sandstone('#ffe8c8', 4, 1.55, .7); g = gold(); red = paintm('#8f2a22'); import models
    have = lambda n: os.path.exists(models.path(n))
    rbox((0, -4, -1.2), (30, 23, 1.2), st, .05); B = Batch(); cs = ['#f2e8d8', '#b86a4a', '#6a7a5a', '#e2b878', '#8a3a30']
    for i in range(-9, 9):
        for j in range(-9, 5):
            x, y = i * 1.6 + .8, j * 1.6 - 2.4; B.box(x, y, -.02, 1.58, 1.58, .03, cs[0]); q = (i * 7 + j * 3) % 4; c = cs[1 + q]
            if (i + j) % 2 == 0: B.cyl(x, y, .006, .62, .008, c, 40); B.cyl(x, y, .010, .40, .008, cs[0], 40); B.box(x, y, .016, .40, .40, .006, cs[1 + (q + 2) % 4], math.pi / 4)
            else: B.box(x, y, .006, 1.1, 1.1, .008, c, math.pi / 4 * 0); B.box(x, y, .012, .74, .74, .008, cs[0], math.pi / 4)
    B.build(citymat('marble_01', 3.2, .5, .3), rot=(0, 0, 0)); [o for o in ()]
    balustrade(-14.4, 6.8, -4.4, 6.8, 0, mb); balustrade(4.4, 6.8, 14.4, 6.8, 0, mb); [stair((x, 6.6, 0), (x, 11.6, -3.2), 3.0, st) for x in (-2.8, 0, 2.8)]
    for s in (-1, 1):
        for i in range(3): column(s * (9.4 + 0 * i), -7.6 + i * 6.8, 0, 6.4, .44, mb, 'ionic', None, g)
        rbox((s * 9.4, -.8, 6.4), (1.0, 15.6, .55), mb, .02); rbox((s * 9.4, -.8, 6.95), (.94, 15.6, .6), red, .02); rbox((s * 9.4, -.8, 7.55), (1.3, 16.0, .22), mb, .02)
        cloth(s * 9.36, -4.2, 6.35, 4.6, 5.0, picmat(picture('romecloth', 700, 760, romecloth), .9, weave=.5, sheen=.4), s * -math.pi / 2, .22, s); lathe([(.5, 0), (.6, .1), (.58, .55), (.64, .6), (.5, .6), (.45, .5), (.001, .5)], mb, (s * 7.6, 5.6, 0), 28); stamp(sk('cypress'), s * 7.6, 5.6, .45, s, 4.0)
    # the desk where the emperor writes to himself at night
    ob = set(bpy.data.objects); rbox((0, 0, .95), (3.4, 1.4, .12), wood('#b87848', 1.4), .03); [lathe([(.09, 0), (.06, .2), (.10, .5), (.07, .8), (.11, .95)], bronze(), (a * 1.45, b * .5, 0), 16) for a in (-1, 1) for b in (-1, 1)]; scrolls(-1.0, .1, 1.07, 6, 4); rbox((.25, -.15, 1.07), (.9, .6, .02), linen('#f4ead0'), .005); [tube([(-.17 + a * .84, -.45, 1.10), (-.17 + a * .84, .15, 1.10)], .05, linen('#e4cf9c')) for a in (0, 1)]; lathe([(.10, 0), (.16, .04), (.18, .1), (.10, .15), (.001, .15)], bronze('#c08a3a'), (1.15, .1, 1.07), 24); flames(1.32, .1, 1.18, .2, 9, 2, 1500); tube([(.55, -.1, 1.1), (.75, .1, 1.5)], .012, linen('#ffffff')); torus((-1.45, .3, 1.12), .17, .035, g, (0, .2, 0)); bpy.context.view_layer.update(); T = Matrix.Translation((-4.6, .6, 0)) @ Matrix.Rotation(.18, 4, 'Z')
    for o in set(bpy.data.objects) - ob: o.matrix_world = T @ o.matrix_world
    tube([(5.6, 1.6, 0), (5.6, 1.6, 4.0)], .06, wood('#7a4a2a')); rbox((5.6, 1.6, 3.1), (.9, .06, .62), red, .02); [torus((5.6, 1.54, 2.5 - i * .5), .2, .04, g, (math.pi / 2, 0, 0), 24, 8) for i in range(3)]; eagle(5.6, 1.6, 4.05, .8, g); bench(-4.4, 3.0, 0, 2.0, mb, .1); brazier(-7.4, -6.6, 0, 1.0, mb, 1.4); brazier(7.4, -6.6, 0, 1.0, mb, 1.4); shield(6.9, .6, 0, .6, -.5, -.3, 0)
    # the city: forum, arch, amphitheatre, hills of roofs, umbrella pines
    L = Land([(-70, 80, 60, 14, .5), (76, 96, 66, 18, .5), (0, 170, 90, 16, .5), (-120, 260, 120, 40, 1.0), (130, 280, 120, 46, 1.0)], ((44, 78, 19, -1), (0, 44, 26, -4.4), (-34, 74, 13, 9)), 170, 900, -5, 6, .6, 1.6, .035, 7, S('aerial_grass_rock', 9, '#e0f0a8', 1.1, 1.3), .2, 8, 330)
    rbox((0, 40, -4.6), (44, 54, .4), S('large_grey_tiles' if False else 'marble_01', 6, '#ffeed8', .6, 1.25), .02); T_ = sk('temple'); co = sk('colosseum') if have('colosseum') else None
    if co: grey(co[0], S('sandstone_blocks_05', .10, '#ffe2b8', .7, 1.55)) if len(co[0].materials) == 0 else None; stamp(co, 44, 78, -1.2, .4, 17)
    ar = sk('arch') if have('arch') else None; (grey(ar[0], S('marble_rock_02', .4, '#fff4e0', .4, 1.6)), stamp(ar, 3.0, 62, -4.4, 0, 14)) if ar else None
    for (x, y, rz, s) in ((-17, 38, .5, 11), (-20, 56, .4, 10), (17, 40, -.5, 11)): stamp(T_, x, y, -4.3, rz, s)
    stamp(T_, -34, 74, 9, .2, 15); stamp(bake(lambda: rotunda(2, 3.2, 14, None, tiles())), 11, 27, -4.4, 0, 1.6, lights=3 if night else 0); [(column(x, 25 + i * 6, -4.4, 9, .55, mb, 'ionic'), stamp(sk('apollo'), x, 25 + i * 6, 4.6, 0, 3)) for i in range(3) for x in (-7, 7.6)]
    H = Batch(); Wn = Batch(); sp = [(x, y, z) for x, y, z in L.spots(900, 9, 1.2, (-130, 140, 40, 210), (-4.9, 26), [(44, 78, 21), (0, 44, 27), (-34, 74, 13)])]; houses(H, Wn, sorted(sp, key=lambda p: -p[1]), ['#f0d8b0', '#e4c090', '#f4e4c4', '#d8a878', '#e8b088'], ['#c8643a', '#b8552f', '#d47a4a'], 5, (3.4, 6.4), (3.2, 7), 'gable', (1, 4)); H.build(citymat()); Wn.build(winmat()); C = sk('cypress'); Pn = sk('pine') if have('pine') else C
    for i, (x, y, z) in enumerate(L.spots(170, 15, 1.1, (-110, 120, 24, 190), (-4.9, 30), [(44, 78, 20), (0, 44, 24)])): stamp((Pn, C)[i % 3 == 0], x, y, z - .15, i, r.uniform(7, 12))
    if night: [point(p, e, LAMP, 1) for p, e in (((3, 56, 4), 3000), ((-17, 32, 2), 1800), ((17, 34, 2), 1800), ((44, 58, 8), 5000), ((-34, 66, 16), 3000), ((44, 78, 6), 6000))]
    far = haze(night); cloudbank([(430, -6, 150, 430, 8, .3)], night, 17, far=far); board('h0', -84, 320, 24, 130, night, far=far, amt=.08); board('h2', 66, 330, 28, 140, night, None, True, far, .1); cam((0, -20.5, 5.0), (.2, 8, 3.7), 26, mist=(60, 500))


def romecloth(d, w, h, im):
    d.rectangle([0, 0, w, h], fill='#8f2a22'); g = '#e0b04a'
    for a, b in ((.03, .012), (.055, .006)): d.rectangle([w * a, h * a, w * (1 - a), h * (1 - a)], outline=g, width=int(w * b))
    cx, cy, R = w / 2, h * .46, w * .27
    for s in (-1, 1):
        for i in range(12): a = math.pi / 2 + s * (.25 + i * .235); x, y = cx + math.cos(a) * R, cy + math.sin(a) * R; q = R * .19; t = a + s * 1.0; d.polygon([(x + math.cos(t) * q * 1.5, y + math.sin(t) * q * 1.5), (x + math.cos(t + 1.57) * q * .42, y + math.sin(t + 1.57) * q * .42), (x - math.cos(t) * q * .7, y - math.sin(t) * q * .7), (x - math.cos(t + 1.57) * q * .42, y - math.sin(t + 1.57) * q * .42)], fill=g)
    key(d, w * .08, h * .84, w * .92, w * .07, g, int(w * .011))


def eagle(x, y, z, s, m):
    sphere((x, y, z + .28 * s), .17 * s, m, (1, .8, 1.5), 20); sphere((x, y - .06 * s, z + .62 * s), .10 * s, m, (1, 1, 1.1), 16); lathe([(.05, 0), (.001, .13)], m, (x + .06 * s, y - .08 * s, z + .61 * s), 8, s, rot=(0, 1.8, 0))
    for q in (-1, 1): extrude([(0, 0), (q * .30, .46), (q * .62, .74), (q * .60, .50), (q * .66, .46), (q * .54, .28), (q * .58, .20), (q * .40, .08), (q * .16, -.10)][::q], .05 * s, m, (x + q * .08 * s, y, z + .28 * s), scale=s)
