"""Thistledown: the fairy glen, seen from a fairy's height."""
from lib import *
import lib
from greek import *
from places import place

DAY = dict(expo=.82, sat=1.18, contrast=1.16, shade='#1f4f86', light='#ffe49a', split=.22, brush=4, glow=.42, glowat=.78)
NIT = dict(expo=1.15, sat=1.25, contrast=1.14, shade='#1b3f9a', light='#ffd08a', split=.24, brush=4, glow=.85, glowat=.55)
WOOD_D = dict(stops=[(0, '#b9dc9a'), (.3, '#93c88c'), (.65, '#5fa98a'), (1, '#3a8484')], bokeh=(46, .075, ['#fff6b0', '#d9ff9a', '#9fe8c0']), band=.12, brush=0)
WOOD_N = dict(stops=[(0, '#12305e'), (.4, '#17507a'), (.75, '#1c6f86'), (1, '#0f3a58')], bokeh=(46, .06, ['#7fe8ff', '#9a8bff', '#ffd98a']), band=.12, brush=0)


def light(night, az=28, el=42, e=3.9, fill=.85):
    sky('#bfe6ff' if not night else '#2b5bd0', '#d6f0a6' if not night else '#2a6f9a', fill if not night else .42, '#4a6a3a' if not night else '#123a4a')
    sun(az, el, e if not night else 1.25, '#fff0b8' if not night else '#8fc0ff', 3)


def lampflower(x, y, z, s=.5, col='#ffd27a', stem=1.6, lean=.4, bell='#7f8cf0', **k):
    """A bluebell with a light in it, on a bowed stem."""
    top = (x + lean, y, z + stem); tube([(x, y, z), (x - lean * .15, y, z + stem * .6), (x + lean * .45, y, z + stem * 1.12), top], [.05 * s * 2, .04 * s * 2, .03 * s * 2, .02 * s * 2], M('#4f8a3f', thin=.1), **k)
    v, f = leaf_vf(1, .8, .3, .3, 5, 0); obj('bell', many(v, f, [np.array(Matrix.Rotation(i * TAU / 6, 4, 'Z') @ Matrix.Rotation(-1.12, 4, 'X') @ Matrix.Scale(s * .72, 4)) for i in range(6)], [rgb(bell)] * 6, True), M(vcol=True, rough=.4, thin=.5, key='petal'), top, **k)
    sphere((top[0], top[1], top[2] - s * .42), s * .2, lamp(col, 1.2, 16), seg=16, **k); point((top[0], top[1] - .1, top[2] - s * .5), (60 if lib.NIGHT else 5) * s * s * 4, col, .1)


def rounddoor(x, y, z, r, col='#d9822b', face=-1, lit=True):
    """A round door with its frame, a knob and a little pane."""
    torus((x, y, z), r * 1.1, r * .16, M('#6d4a30', rough=.8, bump=.6), (math.pi / 2, 0, 0)); lathe([(r, 0), (r, .1), (.001, .1)], M(col, rough=.6, wave=(1.2 / r, 1), ao=.3), (x, y, z), 48, rot=(math.pi / 2, 0, 0))
    lathe([(r * .28, 0), (r * .28, .14), (.001, .14)], lamp('#ffd070', 1.4, 12), (x, y, z + r * .35), 32, rot=(math.pi / 2, 0, 0)); torus((x, y - .14, z + r * .35), r * .3, r * .05, gold(), (math.pi / 2, 0, 0)); sphere((x + r * .6, y - .16, z - r * .1), r * .09, gold(), seg=16)
    if lit: point((x, y - .8, z + r * .3), 60 if lib.NIGHT else 4, '#ffb95e', .3)


def pane(x, y, z, r, rot=(math.pi / 2, 0, 0)):
    lathe([(r, 0), (r, .05), (.001, .05)], lamp('#ffcf6e', 1.2, 13), (x, y, z), 32, rot=rot); torus((x, y - .04, z), r * 1.08, r * .15, M('#6d4a30', rough=.8), rot)
    for a in (0, math.pi / 2): rbox((x, y - .07, z - (r if a == 0 else r * .05)), (r * .09 if a == 0 else r * 2, .04, r * 2 if a == 0 else r * .09), M('#6d4a30', rough=.8), .005)
    if lib.NIGHT: point((x, y - .6, z), 26 * r * 3, '#ffb95e', .2)


def undergrowth(pts, seed=0, cols=('#2f7a3a', '#a6d95c'), **k):
    r = random.Random(seed)
    for i, (x, y, z, s) in enumerate(pts): fern(x, y, z, s, r.randint(8, 12), cols, seed * 31 + i, **k)


def ground(fn, night, col='#6fa544', col2='#3f7a45', y1=40, w=30, gr=9000, h=.42, seed=0, clear=None, blade=('#3c8a3a', '#b6e06a'), y0=-9):
    terrain(fn, -w, w, y0, y1, 90, 80, M(col, rough=.95, col2=col2, scale=.8, contrast=.2, bump=.6, bscale=5)); r = random.Random(seed); P = []
    while len(P) < gr:
        y = y0 + (y1 - y0) * r.random() ** 2.0; x = r.uniform(-1, 1) * min(w, 7 + (y - y0) * .75)
        if clear and clear(x, y) and r.random() > .04: continue
        P.append((x, y, fn(x, y) - .02))
    grass(P, h, .045, blade, seed)


def backwood(seed, night, cols=('#6b5a48', '#2f3a3a'), y=16, n=11, leaf=('#3f8f4a', '#b9e36a')):
    """The trunks and leaves standing far behind, half lost in the light."""
    r = random.Random(seed)
    for i in range(n): x = (i - n / 2 + .5) * 5.4 + r.uniform(-1.6, 1.6); bigtrunk(x, y + r.uniform(0, 16), r.uniform(.8, 2.0), 22, i + seed, cols[0], cols[1], moss=None, n=40, m=20, flare=.9)
    canopy([(r.uniform(-24, 24), y + r.uniform(2, 14), r.uniform(8.5, 14), r.uniform(2, 4)) for _ in range(12)], 1.0, 5, cols=leaf, seed=seed)


@place('th_pond', day=dict(DAY, mist='#86c4a4', mistamt=.74, ray=dict(src=(.66, -.08), col='#fff0b8', amount=.34, length=1.4, spread=.34)), night=dict(NIT, mist='#1f7f9a', mistamt=.72), sky=dict(day=WOOD_D, night=WOOD_N))
def pond(night):
    light(night, 24, 40, 4.2); water(0, 70, '#1b8d9a' if not night else '#0c5a86', '#0a4f78' if not night else '#0a2f66', .04, .22, 1.3); r = random.Random(3)
    g = lambda x, y: .75 * max(0, min(1, (y - 9 - 1.4 * math.sin(x * .35)) / 4)) + .25 * fbm(x, y, .3) - .35 + .8 * max(0, (abs(x) - 9.5) * .35); terrain(g, -32, 32, -6, 44, 90, 70, M('#5d9a46', col2='#2f6a48', rough=.95, scale=.8, bump=.5)); P = [(r.uniform(-20, 20), r.uniform(9.5, 22)) for _ in range(5200)]; grass([(x, y, g(x, y)) for x, y in P if g(x, y) > .02], .5, .035, ('#2f8a40', '#c2e86a'), 3)
    backwood(2, night)
    st = M('#8a8f86', rough=.9, col2='#4f6a5a', scale=1.6, bump=.8, gz=('#4f7a3f', .0, 1.3))
    for i, (x, y, z, s) in enumerate(((.6, 12.4, .5, 1.5), (3.4, 12.6, .6, 1.7), (2.0, 13.6, 1.9, 1.8), (.2, 14.2, 2.6, 1.6), (4.2, 14.2, 2.4, 1.8), (-1.9, 11.6, .1, 1.0), (5.8, 11.6, .2, 1.1))): rock((x, y, z), s, st, i, 4, .4)
    w = M('#eafcff', emit=.7 if not night else 1.1, rough=.4, ecol='#c9f4ff')
    for x, y, z0, z1, q in ((2.0, 11.75, 0, 2.3, .62), (1.25, 11.9, 0, 1.7, .25), (2.75, 11.9, 0, 1.9, .3), (2.1, 12.7, 1.9, 4.2, .5)): extrude([(-q, 0), (q, 0), (q * .7, (z1 - z0) * .6), (q * .85, z1 - z0), (-q * .85, z1 - z0), (-q * .75, (z1 - z0) * .5)], .12, w, (x, y, z0))
    for i in range(9): puffs((2 + r.uniform(-1.6, 1.6), 11.2, .0), (.55, .5, .3), 9, w, i)
    for i in range(26): x, y = r.uniform(-9, 9), r.uniform(-3.6, 8.5); s = r.uniform(.35, .95); (lilypad(x, y, s, r.uniform(0, 6), r.choice(['#4f9a48', '#3f8a52', '#7fb04a', '#8a6a5a']), .03 + i * .002) if abs(x) > 1.4 or y > 2 else None)
    lilypad(-4.5, -1.2, 1.75, .6, '#4f9f4c'); lilypad(4.9, .3, 1.9, 2.6, '#3f8f55'); lilypad(1.6, -2.7, 1.15, 4, '#6cab4a'); lilypad(-1.6, 2.8, 1.3, 1.2, '#4a9650')
    tube([(-4.9, -.6, -.3), (-5.3, -.5, .9), (-4.7, -.7, 1.55)], .09, M('#6a9a4a', thin=.1)); lotus((-4.7, -.75, 1.55), 1.35, '#ee4f98', '#ffe9da', 5, 10, .32, (.32, .1, 0)); lotus((-6.6, 2.2, .75), .8, '#f58ab8', '#fff4ea', 4, 9, .5, (.2, .2, 0))
    lotus((5.4, .7, .2), 1.05, '#fff6ff', '#fff0cc', 5, 10, .2, (.25, -.12, 0), '#ffc23a'); lotus((2.6, 5.0, .1), .7, '#c98cf0', '#fff0f6', 4, 9, .3); lotus((-1.7, 3.0, .12), .62, '#ff8f9e', '#fff3da', 4, 9, .3)
    for i in range(7): x = 7.0 + r.uniform(-.8, 1.4); y = 4.6 + r.uniform(-1, 1.4); h = r.uniform(2.2, 3.6); tube([(x, y, 0), (x + .1, y, h * .6), (x + r.uniform(-.2, .3), y, h)], .035, M('#7a9a4a')); lathe([(.001, 0), (.09, .03), (.1, .1), (.1, .5), (.001, .56)], M('#7a4326', rough=.95, bump=.5), (x + .1, y, h - .1), 14)
    grass([(7.6 + r.gauss(0, 1.1), 5 + r.gauss(0, .9), 0) for _ in range(150)], 2.6, .07, ('#3f8a44', '#cfe06a'), 5, .35); grass([(-9 + r.gauss(0, 1.0), 4 + r.gauss(0, 1), 0) for _ in range(150)], 2.4, .07, ('#2f8a54', '#a8dc6a'), 6, .35)
    undergrowth([(-9.6, 1.2, .1, 2.5), (9.8, .6, .1, 2.6), (-7.6, 10.4, .3, 2.2), (8.6, 10.6, .3, 2.4), (-3.6, 11.6, .4, 1.8)], 4)
    for (x, y, h, q, c) in ((-6.6, 9.6, 1.5, .75, '#e2583c'), (-5.7, 9.9, 1.0, .5, '#f08a4a'), (-7.5, 10.2, 1.9, .9, '#d8432f')): mushroom((x, y, .3), h, q, c, glowing=0 if not night else .8)
    lampflower(8.2, 2.6, 0, .55, stem=2.9, lean=-1.0); lampflower(-8.4, 7.4, .2, .5, stem=2.6, lean=.9, bell='#c08cf0'); point((0, 6, 2.5), 150 if night else 1, '#6fe0ff', 1)
    for (x, y, z, L, W, rot, c) in ((-7.0, -6.4, -.6, 4.4, 1.9, (.95, -.3, -.55), '#1f6a4a'), (-5.0, -6.9, -1.2, 3.6, 1.5, (.9, .2, -.1), '#2a7a4a'), (7.2, -6.4, -.7, 4.4, 1.9, (.95, .3, .6), '#1c6450'), (5.3, -7.0, -1.3, 3.4, 1.4, (.85, -.2, .15), '#2c7f4c')): bigleaf((x, y, z), L, W, c, '#8fd07a', rot, fore=True)
    cam((0, -10.4, 2.9), (0, 1.8, 1.55), 30, 11, .22, mist=(13, 26))


@place('th_tree', day=dict(DAY, mist='#8cc8a0', mistamt=.72, ray=dict(src=(.74, -.05), col='#fff0b8', amount=.34, length=1.4, spread=.34)), night=dict(NIT, mist='#1d6f96', mistamt=.7), sky=dict(day=WOOD_D, night=WOOD_N))
def heartwood(night):
    light(night, 34, 44, 4.0); g = lambda x, y: .22 * fbm(x, y, .25) + .03 * abs(x) + (.05 * max(0, y - 6)) - .1; path = lambda x, y: abs(x - .9 * math.sin(y * .5)) < 1.5 - y * .06 and y < 5.2; ground(g, night, clear=path, gr=11000, seed=2); backwood(5, night, y=20); r = random.Random(8)
    for i in range(24): y = -8 + i * .56; x = .9 * math.sin(y * .5) + (i % 3 - 1) * .7 + r.uniform(-.15, .15); sphere((x, y, g(x, y) + .0), r.uniform(.3, .48), M('#c9b99a', rough=.8, col2='#8f9a86', scale=2, bump=.3), (1, .8, .16), 24)
    bigtrunk(0, 9.2, 3.1, 24, 3, '#8a6044', '#432b33', 7, '#5f8a3a', 2.0, 1.15, .32, phase=math.pi * 4.5)
    f = -math.pi / 2; lathe([(1.15, 0), (1.15, .12), (.001, .12)], lamp('#ffc65e', .9, 6), (0, 5.72, 1.75), 48, rot=(math.pi / 2, 0, 0)); torus((0, 5.65, 1.75), 1.28, .2, M('#6d4a30', rough=.8, bump=.8), (math.pi / 2, 0, 0)); point((0, 4.6, 1.8), 420 if night else 60, '#ffc05a', .8)
    for i in range(3): rbox((0, 5.0 - i * .45, .55 - i * .24), (2.6 + i * .4, .8, .22), M('#a47a52', rough=.8, wave=(1.4, 2)), .06)
    for (x, z, q) in ((-1.75, 4.5, .42), (1.55, 5.3, .5), (-.35, 6.9, .4), (2.05, 3.0, .3), (-2.2, 2.6, .28)): pane(x, 9.2 - math.sqrt(max(.2, 2.95 ** 2 - x * x)) - .1 + z * .03, z, q)
    for i in range(12): a = -2.75 + i * .27; z = 1.4 + i * .52; R0 = 2.95 - z * .03; sphere((math.cos(a) * R0, 9.2 + math.sin(a) * R0, z), .8, M('#e8a65c', rough=.6, col2='#c96f3a', scale=3, sss=.2), (1, 1, .22), 28)
    for s in (-1, 1):
        tube([(s * 1.4, 8.8, 7.5), (s * 4, 7.0, 9.2), (s * 7.4, 5.0, 8.6), (s * 10.5, 3.0, 9.6)], [1.1, .8, .5, .3], M('#7a553d', rough=.9, col2='#432b33', bump=1.2, stretch=(.3, 1, 1), scale=2)); canopy([(s * r.uniform(4, 11), r.uniform(1, 8), r.uniform(8.4, 11.5), r.uniform(1.3, 2.3)) for _ in range(9)], .62, 16, cols=('#3f8f3f', '#c4ea6a'), seed=int(4 + s))
        for i in range(4): x = s * (3.6 + i * 1.75); y = 6.4 - i * 1.0; L = 1.6 + (i * 37 % 5) * .38; tube([(x, y, 8.8), (x, y, 8.8 - L)], .02, M('#4f7a3a'), 2, kind='POLY'); q = 8.8 - L; lathe([(.02, .5), (.26, .32), (.3, .1), (.2, -.1), (.02, -.16)], lamp(['#ffd27a', '#ff9fc4', '#9fe8c8', '#c9a8ff'][(i + (s > 0)) % 4], 1.5, 13), (x, y, q), 20); lathe([(.001, .6), (.2, .48), (.31, .34), (.27, .33)], M('#6d4a30', rough=.9), (x, y, q), 20); (point((x, y - .3, q), 70, '#ffc27a', .2) if night else None)
    for (x, y, h, q, c) in ((-6.2, 4.4, 2.1, 1.05, '#e2583c'), (-7.4, 3.2, 1.3, .7, '#f0964a'), (-5.1, 3.6, .9, .45, '#e2583c'), (6.4, 5.0, 2.3, 1.15, '#8f6ad0'), (7.7, 4.0, 1.4, .72, '#c48af0'), (5.3, 4.1, .8, .42, '#8f6ad0'), (9, 6, 2.8, 1.3, '#e2583c')): mushroom((x, y, g(x, y)), h, q, c, glowing=0 if not night else .9, tilt=-.06)
    undergrowth([(-9, 1.4, .2, 2.4), (9.4, 1.2, .2, 2.4), (-4.4, 7.2, .3, 1.7), (4.6, 7.4, .3, 1.8), (-11, 6, .4, 2.7), (11.4, 5.4, .4, 2.8)], 7)
    for i in range(60): x = r.uniform(-9.5, 9.5); y = r.uniform(-4.5, 6); (flower((x, y, g(x, y) + r.uniform(.16, .4)), r.uniform(.1, .19), r.choice(['#ffffff', '#ffd0e4', '#a9c4ff', '#ffe27a', '#d6a8ff']), petals=6, cup=.25, rot=(r.uniform(-.1, .5), r.uniform(-.3, .3), 0), stem=.3) if not path(x, y) else None)
    lampflower(-3.3, 1.2, 0, .5, stem=2.1, lean=.75); lampflower(3.7, .6, 0, .5, stem=2.2, lean=-.8, bell='#e88ab8'); fern(-7.6, -5.2, -.9, 2.6, 10, ('#174a34', '#3f8a4a'), 91, fore=True); fern(7.9, -5.4, -.9, 2.7, 10, ('#174a34', '#3f8a4a'), 92, fore=True)
    cam((0, -10.8, 2.7), (0, 4, 3.05), 27, 14.5, .3, mist=(17, 28))
