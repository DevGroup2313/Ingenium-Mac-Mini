"""Far Shores: the cities reached by boat, real and storied. Each has its own flower and its own light."""
from real import *
import lib, models
from greek import *
from props import *
from kleos import DAY, NIT, SKY_D, SKY_N, GRASS, daylight, haze
from places import place

have = lambda n: os.path.exists(models.path(n))
TROPIC_D = dict(stops=[(0, '#1f6fd0'), (.45, '#4a9ce6'), (.8, '#a8dcf4'), (1, '#d8f2f4')], brush=0)
WARM_D = dict(stops=[(0, '#2566c4'), (.5, '#5a9ee2'), (.82, '#c8def0'), (1, '#f6dcae')], brush=0)
lamps = flame_lamps


def far_hills(L, night, seed=0, tex='rock_face_03', green=True, y=(140, 330), foot=-20, tint=None):
    """Distant ridges, blue with distance but sharp."""
    return Land(L, (), max(abs(l[0]) + l[2] for l in L), 620, foot, 12, .5, 7, .02, seed, S(tex, 40, tint or ('#c2cfe0' if not night else '#50649a'), .55, 1.5, top=('aerial_grass_rock', 30, .40, .62, dict(tint='#b8d8b0' if not night else '#5a78a8', sat=.9, val=1.1)) if green else None), .2, *y)


@place('fs_atlantis', day=dict(DAY), night=dict(NIT), sky=dict(day=TROPIC_D, night=SKY_N), spp=48)
def atlantis(night):
    daylight(night, 132, 44, 5.2, .95); r = random.Random(3); mb = marbled(); st = sandstone('#fff4e4', 5, 1.65, .35); g = gold('#f0b640'); ori = M('#d8703a', metal=1, rough=.32, bump=.2, bscale=14); tin = M('#c8d4dc', metal=1, rough=.3); teal = paintm('#1a8f96'); Z = -15.0; cx, cy = 3, 74
    rbox((0, -6, -1.4), (28, 21, 1.4), st, .06); rbox((0, -6, -.02), (27.4, 20.4, .04), S('marble_01', 4.6, '#f4fbf6', .3, 1.45, 1, .5, .28, coat=.15), .01); [torus((0, -8.2, .012), q, w, m, n=128) for q, w, m in ((4.6, .07, g), (4.2, .16, teal), (2.9, .06, g), (2.5, .16, teal), (1.1, .06, g))]; trident(0, -8.2, .03, 1.0, g)
    balustrade(-13.4, 4.2, -2.6, 4.2, 0, mb); balustrade(2.6, 4.2, 13.4, 4.2, 0, mb); [stair((x, 4.0, 0), (x, 13.5, -5.4), 2.4, st) for x in (-1.2, 1.2)]
    # the rings of land and water round the god's hill
    sea(Z - .4, '#14a0b8', '#0a5f9a', 320, .10, .45, ('#46d0c8', 30, 118), 8, .5, 760); R = ((0, 13, 3.2, None), (19.5, 27.5, 1.8, tin), (35, 45, 1.2, ori)); G_ = S('aerial_grass_rock', 8, '#d8f0a8', 1.1, 1.3)
    for (a, b, h, w) in R:
        if a: sheet_ring(cx, cy, a, b, Z - 4, Z + h, 0, TAU, st, 150); sheet_ring(cx, cy, b - .9, b + .2, Z + h, Z + h + 2.4, 0, TAU, w, 150); sheet_ring(cx, cy, a - .2, a + .5, Z + h, Z + h + 1.0, 0, TAU, mb, 150)
        else: lathe([(b + 1, Z - 4), (b, Z + h), (.001, Z + h)], st, (cx, cy, 0), 96, smooth=False); sheet_ring(cx, cy, b - .6, b + .3, Z + h, Z + h + 2.4, 0, TAU, g, 96); lathe([(8.4, 0), (8.2, 3.2), (6.8, 3.2), (6.6, 6.2), (.001, 6.2)], st, (cx, cy, Z + h), 64, smooth=False)
        if a: [tower(cx + math.cos(t) * (b - .4), cy + math.sin(t) * (b - .4), 2.2, 4.4, st, Z + h, t, round_=True) for t in np.arange(9) * TAU / 9 + .2]
    B = Batch(); W = Batch(); sp = []
    for (a, b, h, w) in R[1:]:
        for k in range(int((b - a) * a * .62)): t = r.uniform(0, TAU); q = r.uniform(a + 1.3, b - 2.0); sp.append((cx + math.cos(t) * q, cy + math.sin(t) * q, Z + h))
    for k in range(46): t = r.uniform(0, TAU); q = r.uniform(9.2, 11.4); sp.append((cx + math.cos(t) * q, cy + math.sin(t) * q, Z + 3.2))
    sp = [p for p in sp if not (abs(p[0] - cx) < 2.2 and p[1] < cy)]; houses(B, W, sorted(sp, key=lambda p: -p[1]), ['#fff8ec', '#f4ece0', '#fbf0dc', '#eef4f2'], ['#1f8f9a', '#2a7ab0', '#38b0a8', '#e8a83a', '#d8784a'], 5, (1.7, 3.0), (2.0, 4.6), 'mix', (1, 3), face=lambda x, y: math.atan2(y - cy, x - cx) + math.pi / 2); B.build(citymat()); W.build(winmat())
    T = sk('temple'); stamp(T, cx, cy, Z + 9.4, 0, 13); rd = bake(lambda: rotunda(2, 3.2, 12, None, M('#1f9aa0', metal=.6, rough=.35))); [stamp(rd, cx + x, cy + y, Z + z, 0, s, lights=3 if night else 0) for x, y, z, s in ((-9, -7, 3.2, 1.0), (9.5, -6.4, 3.2, 1.0), (-23, 2, 1.8, 1.1), (24, 4, 1.8, 1.1), (-38, -10, 1.2, 1.2), (39, -10, 1.2, 1.2), (30, -27, 1.2, 1.2), (-27, -28, 1.2, 1.2))]
    if night: point((cx, cy - 9, Z + 16), 9000, LAMP, 1); point((cx, cy - 4, Z + 14), 3000, LAMP, 1)
    # the great canal straight to the sea, its bridges and its ships
    for q0, q1, h in ((13, 19.5, 2.4), (27.5, 35, 1.6)): [arcade(cx + math.cos(t) * (q0 + q1) / 2, cy + math.sin(t) * (q0 + q1) / 2, Z - .6, q1 - q0 + 3.4, h + 1.2, 3, 2.4, st, .2, .3, t, .3) for t in (-2.5, -.65, .5, 2.64)]
    for (a, b, h, w) in R[1:]: rbox((cx, cy - (a + b) / 2, Z - .35), (4.4, b - a + 1.6, h + 3.4), M('#14a0b8' if not night else '#0c3f6a', rough=.08, coat=.6, bump=.3, bscale=2), .01); [tower(cx + s * 3.4, cy - b + .4, 2.6, h + 5.6, st, Z, 0) for s in (-1, 1)]
    ps, _ = sk('poseidon'); grey(ps, M('#d8a43c', metal=1, rough=.34)); [(lathe([(3.0, -4), (2.6, 3.6), (3.0, 4.0), (3.0, 4.6), (.001, 4.6)], st, (cx + s * 13, 21, Z), 32, smooth=False), stamp((ps, []), cx + s * 13, 21, Z + 4.6, -s * .3, 12)) for s in (-1, 1)]
    lb = sk('trireme'); [stamp(lb, x, y, Z - 1.4, a, s) for x, y, a, s in ((cx - 4, 27, 1.35, 7), (-24, 25, .3, 7), (36, 24, 2.8, 7), (46, 44, .5, 7), (-46, 40, .8, 7))]; C = sk('cypress'); [stamp(C, cx + math.cos(t) * q, cy + math.sin(t) * q, Z + h, t, r.uniform(2.6, 4.2)) for t, q, h in [(r.uniform(0, TAU), r.choice((20.6, 26, 36, 43.4)), 1.5) for _ in range(150)]]
    for s in (-1, 1): column(s * 12.6, 3.6, 0, 5.2, .42, mb, 'ionic', None, g); sphere((s * 12.6, 3.6, 5.75), .5, lamp('#6ff0ff', 1.2, 5)); (point((s * 12.6, 3.0, 5.6), 240, '#6ff0ff', .3) if night else None); column(s * 8.4, 3.6, 0, 5.2, .42, mb, 'ionic', None, g); sphere((s * 8.4, 3.6, 5.75), .5, lamp('#6ff0ff', 1.2, 5)); cloth(s * 10.5, 3.6, 4.9, 2.4, 3.9, picmat(picture('atl', 620, 1000, wavecloth), .85, weave=.4, sheen=.3), 0, .13, s); rbox((s * 10.5, 3.6, 4.95), (4.4, .1, .1), g, .02); lathe([(1.4, 0), (1.5, 0), (1.5, .5), (1.2, .5), (1.2, .35), (.001, .35)], mb, (s * 9.2, -4.6, 0), 48, smooth=False); disc(s * 9.2, -4.6, .42, 1.22, M('#20b8c0', rough=.05, coat=.8, bump=.3, bscale=3)); dolphin(s * 9.2, -4.6, .4, 1.15, s, g); [lilypad(s * 9.2 + a, -4.6 + b, .3, a, '#3f9a5a', .44) for a, b in ((.7, -.5), (-.8, .3))]
    far_hills([(-190, 250, 110, 66, 1.1), (-60, 290, 90, 44, 1.2), (120, 280, 100, 54, 1.1), (230, 260, 90, 38, 1.1)], night, 5); far = haze(night); cloudbank([(420, -26, 150, 420, 8, .3)], night, 41, far=far); board('h1', 70, 260, 6, 110, night, far=far, amt=.06); board('h3', -96, 270, 0, 110, night, None, True, far, .08); cam((0, -21.5, 5.6), (.8, 10, .7), 26, mist=(60, 500))


def trident(x, y, z, s, m):
    """Laid flat into the floor."""
    rbox((x, y - .35 * s, z), (.10 * s, 1.5 * s, .02), m, .004)
    for a in (-.36, 0, .36): rbox((x + a * s, y + .62 * s, z), (.08 * s, .62 * s, .02), m, .004); extrude([(-.14 * s, 0), (.14 * s, 0), (0, .3 * s)], .02, m, (x + a * s, y + .92 * s, z + .01), (-math.pi / 2, 0, 0))
    rbox((x, y + .33 * s, z), (.80 * s, .08 * s, .02), m, .004)


def dolphin(x, y, z, s, f, m):
    P = [(-1.0, .1), (-.72, .62), (-.2, 1.0), (.3, 1.02), (.72, .72), (.95, .42)]; tube([(x + f * a * s * .8, y, z + b * s + .2) for a, b in P], [s * q for q in (.05, .13, .21, .22, .16, .05)], m, 8); extrude([(-.18, 0), (.14, 0), (-.16, .34)], .05, m, (x - f * .05 * s, y, z + 1.4 * s), scale=(f * s, 1, s)); [extrude([(0, 0), (-.36, .22 * q), (-.30, -.02 * q)][::int(q)], .05, m, (x - f * .78 * s, y, z + .32 * s), scale=(f * s, 1, s)) for q in (-1, 1)]; tube([(x, y, z), (x - f * .3 * s, y, z + .9 * s)], .05, m)


def wavecloth(d, w, h, im):
    d.rectangle([0, 0, w, h], fill='#0f6f86'); g = '#f0c25a'; d.rectangle([w * .03, h * .02, w * .97, h * .98], outline=g, width=int(w * .014))
    for i in range(3): runwave(d, w * .06, h * (.70 + i * .085), w * .94, w * .12, ('#38c0c0', g, '#8fe8e0')[i])
    cx, cy = w / 2, h * .36
    for k in range(3): q = w * (.36 - k * .11); d.ellipse([cx - q, cy - q, cx + q, cy + q], outline=g, width=int(w * .02))
    d.rectangle([cx - w * .012, cy - w * .26, cx + w * .012, cy + w * .26], fill=g); d.line([(cx - w * .10, cy - w * .20), (cx - w * .10, cy - w * .08), (cx + w * .10, cy - w * .08), (cx + w * .10, cy - w * .20)], fill=g, width=int(w * .022)); [d.polygon([(cx + a * w - w * .03, cy - w * .19), (cx + a * w + w * .03, cy - w * .19), (cx + a * w, cy - w * .27)], fill=g) for a in (-.10, 0, .10)]


def broadleaf(seed=0, cols=('#1f4f22', '#7fb03a'), n=9, L=1.0, W=.5):
    """A clump of large tropical leaves, one unit tall."""
    def make():
        r = random.Random(seed)
        for i in range(n): a = i * TAU / n + r.uniform(-.2, .2); t = r.uniform(.35, 1.0); st_ = Vector((math.cos(a) * .22, math.sin(a) * .22, .35 + .3 * r.random())); tube([(0, 0, 0), tuple(st_ * .6), tuple(st_)], .018, M('#4f7a30', key='stemm'), 3); bigleaf(tuple(st_), L * r.uniform(.5, .8), W * r.uniform(.6, .9), '#%02x%02x%02x' % tuple(int(255 * (c / 12.92 if False else (c ** (1 / 2.2)))) for c in mixc(cols[0], cols[1], r.uniform(.1, .7))[:3]), '#cfe88a', (t * .9, 0, a - math.pi / 2), .5, .16, seed + i)
    return bake(make)


def ceiba(seed=0, h=9, cols=('#1f5222', '#86b83e')):
    def make():
        r = random.Random(seed); bigtrunk(0, 0, h * .07, h * .8, seed, '#a89a84', '#5a4a3c', 5, None, 1, 2.4, .45, n=60, m=24); bl = []
        for i in range(9): a = i * 2.4; L = h * r.uniform(.25, .42); z = h * r.uniform(.62, .8); p = (math.cos(a) * L, math.sin(a) * L, z + h * .16); trunk([(0, 0, z), (p[0] * .5, p[1] * .5, z + h * .10), p], [h * .03, h * .018, h * .007], '#a89a84', '#5a4a3c'); bl += [(p[0], p[1], p[2] + h * .02, h * .12), (p[0] * .6, p[1] * .6, p[2] + h * .05, h * .11)]
        canopy(bl, h * .03, 160 / h * 6, cols=cols, seed=seed)
    return bake(make)


@place('fs_eldorado', day=dict(DAY), night=dict(NIT), sky=dict(day=TROPIC_D, night=SKY_N), spp=48)
def eldorado(night):
    daylight(night, 136, 46, 5.2, .95, '#ffeec0'); r = random.Random(7); g = gold('#f2b83a'); g2 = M('#e8a42c', metal=1, rough=.38, bump=.3, bscale=7, col2='#b87a1c', scale=3); st = sandstone('#f8dca4', 3.4, 1.5, .8); st2 = S('sandstone_blocks_05', 3.4, '#ffe4b0', .8, 1.45, 1.05, .9, .85, ao=.8); rk = S('mossy_rock', 8, '#f0f0d0', .9, 1.35, 1.1, 1.1, .95, top=('aerial_grass_rock', 6, .42, .56, dict(tint='#a8e078', sat=1.35, val=1.1)), ao=2); em = M('#1fae6a', rough=.15, coat=.8, emit=.25 if not night else 1.0)
    rbox((0, -7, -1), (30, 20, 1), st, .06); rbox((0, -7, -.02), (29, 19.4, .04), S('sandstone_blocks_08', 3.6, '#ffe8b8', .8, 1.35, 1, .6, .6), .01); lathe([(4.6, 0), (4.6, .06), (.001, .06)], g2, (0, -8.4, 0), 96, smooth=False); sunface(0, -8.4, .07, 4.4, g, em)
    # the round lake in its crater, the raft of the golden one, the terraces
    L = Land([(0, 46, 96, 30, .26)], (), 100, 1100, -16, 6, .7, 2.2, .07, 4, rk, .5, 6, 150, carve=lambda X, Y, H: np.where(np.hypot(X, (Y - 46) * 1.0) < 60, np.minimum(H, -9 + np.clip(np.hypot(X, Y - 46) - 27, 0, 99) ** 1.18 * 1.15), H) * (1 - nz.ss(26, 8, Y)) + -9 * nz.ss(26, 8, Y)); sea(-7.0, '#17a394', '#0b5f6a', 60, .05, .6, ('#5fd8b0', 10, 26), 5, .15, 420)
    lathe([(4.4, -7.2), (4.4, -6.8), (.001, -6.8)], wood('#e8c080', 2), (-2, 34, 0), 48, smooth=False); [tube([(-2 + math.cos(a) * 4.0, 34 + math.sin(a) * 4.0, -6.8), (-2 + math.cos(a) * 4.0, 34 + math.sin(a) * 4.0, -5.2)], .10, g) for a in np.arange(12) * TAU / 12]; lathe([(1.5, 0), (1.5, .4), (1.1, .4), (1.1, .8), (.001, .8)], g, (-2, 34, -6.8), 32, smooth=False); idol(-2, 34, -6.0, 2.6, g, em); [flames(-2 + a * 3.0, 33.2, -6.8, 1.6) for a in (-1, 1)]
    def pyramid(x, y, z, w, n, h, rz=0, top=True):
        b = Batch(); k = Batch()
        for i in range(n): q = w * (1 - i / n * .74); b.box(x, y, z + i * h, q, q, h * .92, '#ffffff', rz, .965); k.box(x, y, z + (i + .90) * h, q * 1.0, q * 1.0, h * .12, '#ffffff', rz)
        obj('py', mesh(np.concatenate(b.v), b.f), st2); obj('pk', mesh(np.concatenate(k.v), k.f), g2); c, s = math.cos(rz), math.sin(rz); f = lambda u, v: (x + u * c - v * s, y + u * s + v * c); stair((*f(0, -w * .5 - n * h * .36), z), (*f(0, -w * .155), z + n * h * .97), w * .22, st, .3); zt = z + n * h
        if top:
            q = w * .2; b2 = Batch(); b2.box(x, y, zt, q * 1.15, q * .95, q * .9, '#ffffff', rz, .94); obj('sh', mesh(np.concatenate(b2.v), b2.f), g2); b3 = Batch(); b3.box(x, y, zt + q * .9, q * 1.4, q * 1.2, q * .22, '#ffffff', rz); b3.box(x, y, zt + q * 1.12, q * 1.0, q * .3, q * .7, '#ffffff', rz, .7); obj('cr', mesh(np.concatenate(b3.v), b3.f), g); u = f(0, -q * .49); rbox((u[0], u[1], zt), (q * .4, .1, q * .62), lamp('#ffb14a', .3, 8), .02, (0, 0, rz)); (point((f(0, -q * 1.2)[0], f(0, -q * 1.2)[1], zt + q * .6), 160 * q * q, LAMP, .3) if night else None)
        lamps([(*f(sx * w * .15, -w * (.5 - i / n * .37) - .2), z + (i + .9) * h + .3) for i in range(n) for sx in (-1, 1)], 26, .14)
    pyramid(0, 82, 4, 40, 8, 3.6); pyramid(-34, 62, 0, 22, 6, 2.6, .5); pyramid(35, 63, 0, 22, 6, 2.6, -.5); pyramid(-48, 88, 12, 22, 6, 2.8, .4); pyramid(50, 90, 12, 22, 6, 2.8, -.4)
    for (x, y, z0, z1, w) in ((-16, 72, 17, -7, 3.2), (17, 72, 17, -7, 3.2), (-56, 60, 26, -5, 3.6), (57, 62, 26, -5, 3.6)): fall([(x, y + 6, z0), (x * .97, y + 2, z0 - 1.2), (x * .93, y - 4, z1)], (w, w * 1.1, w * 1.7), seed=int(x)); spray(x * .93, y - 5, z1, w * 1.3, seed=int(abs(x)))
    H = Batch(); W = Batch(); sp = [p for p in L.spots(260, 3, 1.3, (-70, 70, 40, 110), (-4, 20), [(0, 82, 24), (-34, 62, 13), (35, 63, 13), (-48, 88, 13), (50, 90, 13)])]; houses(H, W, sorted(sp, key=lambda p: -p[1]), ['#f0cf90', '#e4b870', '#f6dca8'], ['#e0a030', '#c88a28', '#a8803a'], 5, (2.0, 3.6), (1.8, 3.4), 'hip', (1, 2)); H.build(citymat('sandstone_blocks_05', 3)); W.build(winmat())
    P = [sk('palm') if have('palm') else None, None]; cb = [ceiba(i, 9 + i) for i in range(3)]; Bh = shrubs(3, ('#1f5222', '#7fb83c')); bl = [broadleaf(i) for i in range(4)]; pal = [bake(lambda: palm(0, 0, 0, 1, 16, seed=i)) for i in range(3)]
    for i, (x, y, z) in enumerate(L.spots(760, 11, 1.5, (-96, 96, 26, 140), (-6.4, 44), [(0, 82, 21), (-34, 62, 11), (35, 63, 11), (-48, 88, 11), (50, 90, 11)])): stamp((Bh[i % 5], cb[i % 3], pal[i % 3], Bh[i % 5])[i % 4], x, y, z - .3, i, (r.uniform(2, 5), r.uniform(.7, 1.25), r.uniform(6, 11), r.uniform(2, 4))[i % 4])
    # the terrace: braziers of gold, jars, leaves and flowers at the sides
    balustrade(-14.6, 2.6, -3.0, 2.6, 0, st); balustrade(3.0, 2.6, 14.6, 2.6, 0, st); [stair((x, 2.4, 0), (x, 9.5, -4.6), 2.4, st) for x in (-1.2, 1.2)]
    for s in (-1, 1):
        rbox((s * 3.8, 2.4, 0), (1.3, 1.3, 2.6), st2, .05); idol(s * 3.8, 2.4, 2.6, 1.9, g, em); rbox((s * 7.6, -4.6, 0), (1.3, 1.3, 1.0), st2, .05); lathe([(.4, 0), (.7, .35), (.8, .6), (.72, .6), (.001, .4)], g, (s * 7.6, -4.6, 1.0), 32); flames(s * 7.6, -4.6, 1.5, 1.0)
        for i in range(7): x, y = s * r.uniform(9.4, 13.5), -11 + i * 2.0; stamp(bl[i % 4], x, y, 0, i, r.uniform(1.7, 3.0)); (flower((x - s * .8, y - .5, r.uniform(.6, 1.5)), r.uniform(.22, .34), r.choice(['#e8302c', '#ff9a2c', '#f25aa0', '#f4d03a']), '#ffe27a', 6, 2, .25, stem=1.0))
        stamp(pal[0], s * 13.0, .6, 0, s, 8.4); amphora(s * 5.8, 1.4, 0, 1.0, '#d8a03a', '#7a3a1c'); [disc(s * (5.4 + i * .3), -.6 + i * .22, .02 + i * .03, .2, g, n=20) for i in range(5)]
    far_hills([(-160, 230, 90, 74, 1.0), (-30, 260, 100, 92, 1.0), (110, 240, 90, 80, 1.0), (210, 230, 80, 52, 1.0)], night, 11, y=(140, 330)); far = haze(night); cloudbank([(390, 10, 140, 400, 8, .3)], night, 51, far=far); board('h2', -70, 210, 26, 90, night, far=far, amt=.04); board('h4', 76, 200, 30, 84, night, None, True, far, .04); cam((0, -21.5, 5.8), (0, 12, 2.9), 26, mist=(60, 500))


def idol(x, y, z, s, m, em):
    """A seated figure of gold with a great headdress: no one's likeness."""
    b = lambda p, q, bv=.04: rbox((x + p[0] * s, y + p[1] * s, z + p[2] * s), tuple(a * s for a in q), m, bv * s); b((0, 0, 0), (.62, .5, .22)); b((0, .05, .22), (.42, .3, .36)); [b((a * .20, -.14, .20), (.16, .40, .13)) for a in (-1, 1)]; [b((a * .27, -.02, .26), (.11, .16, .30)) for a in (-1, 1)]; b((0, 0, .58), (.30, .26, .26), .08); [sphere((x + a * .075 * s, y - .135 * s, z + .72 * s), .032 * s, em, seg=12) for a in (-1, 1)]; b((0, -.14, .635), (.05, .05, .07))
    for i in range(9): a = math.pi * (.08 + .84 * i / 8); L = .50 + .12 * math.sin(math.pi * i / 8); extrude([(-.04, 0), (.04, 0), (.055, L), (0, L + .08), (-.055, L)], .04, m, (x, y + .06 * s, z + .74 * s), (0, math.pi / 2 - a, 0), scale=(s, s, s))
    lathe([(.09, 0), (.09, .03), (.001, .03)], em, (x, y - .12 * s, z + .40 * s), 16, s, rot=(math.pi / 2, 0, 0))


def sunface(x, y, z, r, m, em):
    """A sun with a quiet face and two kinds of ray, set flat."""
    B = Batch(); P = lambda q, a: (x + q * r * math.cos(a), y + q * r * math.sin(a), z)
    for i in range(24): a = i * TAU / 24; B.quad([P(.52, a - .09), P(.98 if i % 2 == 0 else .80, a), P(.52, a + .09)], '#ffffff')
    obj('sunrays', mesh(np.concatenate(B.v), B.f), m); torus((x, y, z), r * .48, r * .035, m, n=96); torus((x, y, z), r * .40, r * .012, em, n=96); [disc(x + a * r * .14, y + r * .08, z + .01, r * .05, em, (1.5, 1), 24) for a in (-1, 1)]; rbox((x, y - r * .04, z), (r * .05, r * .16, .03), m, .005); tube([(x - r * .14, y - r * .16, z + .02), (x, y - r * .21, z + .02), (x + r * .14, y - r * .16, z + .02)], r * .02, m)


def glazed(d, w, h, im, body='#1c4f9e'):
    """Blue glazed brick with white and gold lions walking, and rosettes."""
    d.rectangle([0, 0, w, h], fill=body); bh = h / 26; bw = bh * 2.1; r = random.Random(3)
    for j in range(27):
        for i in range(int(w / bw) + 2):
            x = i * bw - (j % 2) * bw / 2; y = j * bh; k = r.uniform(-.13, .13); c = [max(0, min(255, int(q * (1 + k)))) for q in (28, 79, 158)]; d.rectangle([x + 1, y + 1, x + bw - 2, y + bh - 2], fill=tuple(c))
    gd, wh = '#e3b04a', '#f4ecd8'
    for yy in (.03, .90):
        d.rectangle([0, h * yy, w, h * (yy + .07)], fill='#123a78'); d.line([(0, h * yy), (w, h * yy)], fill=gd, width=int(h * .008)); d.line([(0, h * (yy + .07)), (w, h * (yy + .07))], fill=gd, width=int(h * .008)); n = int(w / (h * .11))
        for i in range(n):
            cx, cy, q = (i + .5) * w / n, h * (yy + .035), h * .026
            for k in range(8): a = k * TAU / 8; d.ellipse([cx + math.cos(a) * q * .62 - q * .36, cy + math.sin(a) * q * .62 - q * .36, cx + math.cos(a) * q * .62 + q * .36, cy + math.sin(a) * q * .62 + q * .36], fill=wh)
            d.ellipse([cx - q * .34, cy - q * .34, cx + q * .34, cy + q * .34], fill=gd)
    n = max(1, int(w / (h * 1.5)))
    for i in range(n): lion_(d, (i + .5) * w / n, h * .82, h * .60, wh, gd)


def lion_(d, cx, by, s, wh, gd):
    P = lambda L: [(cx + x * s, by + y * s) for x, y in L]
    d.line(P([(-.66, -.62), (-.84, -.60), (-.92, -.42), (-.90, -.22)]), fill=wh, width=int(s * .035), joint='curve'); d.ellipse([cx - .95 * s, by - .26 * s, cx - .85 * s, by - .14 * s], fill=gd)
    for L in ([(-.62, -.5), (-.44, -.5), (-.42, -.24), (-.50, -.10), (-.40, 0), (-.56, 0), (-.62, -.10), (-.56, -.26)], [(-.44, -.46), (-.26, -.46), (-.32, -.22), (-.26, -.04), (-.16, 0), (-.34, 0), (-.40, -.20)], [(.10, -.46), (.28, -.46), (.24, -.22), (.18, -.06), (.28, 0), (.10, 0), (.08, -.2)], [(.26, -.5), (.46, -.5), (.48, -.24), (.60, -.06), (.70, 0), (.52, 0), (.38, -.22)]): d.polygon(P(L), fill=wh)
    d.polygon(P([(-.70, -.66), (-.40, -.74), (.10, -.72), (.40, -.74), (.52, -.60), (.44, -.36), (.0, -.34), (-.40, -.38), (-.66, -.44)]), fill=wh); d.polygon(P([(.16, -.80), (.40, -.98), (.62, -.94), (.66, -.76), (.60, -.52), (.44, -.32), (.24, -.36), (.12, -.56)]), fill=gd)
    for i in range(9): a = 1.9 + i * .34; x, y = .40 + .22 * math.cos(a), -.66 + .26 * math.sin(a); d.polygon(P([(x - .05, y), (x + .05, y), (x + .10 * math.cos(a), y + .12 * math.sin(a))]), fill='#b8802e')
    d.polygon(P([(.46, -.92), (.66, -.94), (.84, -.80), (.86, -.70), (.70, -.66), (.80, -.60), (.66, -.54), (.50, -.60)]), fill=wh); d.ellipse([cx + .62 * s, by - .84 * s, cx + .67 * s, by - .79 * s], fill='#1a2a44'); d.polygon(P([(.44, -.96), (.52, -1.04), (.56, -.92)]), fill=wh)


@place('fs_babylon', day=dict(DAY), night=dict(NIT), sky=dict(day=WARM_D, night=SKY_N), spp=48)
def babylon(night):
    daylight(night, 230, 38, 5.2, .95, '#ffe8be'); r = random.Random(4); mud = S('sandstone_blocks_05', 3.4, '#ffdca4', .8, 1.5, 1.05, .8, .9, ao=.8); st = sandstone('#ffe2b0', 4, 1.5, .8); g = gold(); gl = picmat(picture('glazed', 2000, 660, glazed), .32); pl = [bake(lambda i=i: palm(0, 0, 0, 1, 18, seed=i)) for i in range(4)]; terrain(lambda x, y: .06 * fbm(x, y, .3) - .02, -70, 70, -26, 120, 120, 120, S('sand_01', 4, '#ffe4b4', .9, 1.5)); rbox((0, 2, -.3), (13.4, 60, .33), S('marble_01', 4.4, '#ffe2bc', .7, 1.25, 1, .6, .6), .02); [rbox((s * 6.9, 2, -.2), (.5, 60, .45), st, .04) for s in (-1, 1)]
    # the Processional Way between its blue walls, to the Gate of Ishtar
    I = sk('ishtar', unit='w'); stamp(I, 0, 22, 0, 0, 25)
    for s in (-1, 1):
        rbox((s * 11.4, 6.5, 0), (3.2, 22, 7.4), mud, .06); b = Batch(); [b.box(s * 11.4 - s * 1.2, -4.0 + i * 1.7, 7.4, .7, 1.0, 1.0, '#ffffff') for i in range(13)]; obj('mer', mesh(np.concatenate(b.v), b.f), mud); [panel(s * 9.78, 1.0 + i * 11, 1.0, 11, 3.7, gl, -s * math.pi / 2) for i in (0, 1)]; rbox((s * 9.8, 6.5, 4.75), (.16, 22, .16), g, .02); rbox((s * 9.8, 6.5, .85), (.16, 22, .16), g, .02)
        rbox((s * 11.0, -5.6, 0), (4.4, 2.6, 8.8), mud, .06); b = Batch(); [b.box(s * 11.0 - 1.6 + i * 1.06, -6.6, 8.8, .66, .6, 1.0, '#ffffff') for i in range(4)]; obj('mer', mesh(np.concatenate(b.v), b.f), mud); brazier(s * 7.7, -4.4, .2, 1.1); lathe([(.5, 0), (.62, .1), (.7, .8), (.8, .9), (.6, .9), (.001, .7)], S('red_plaster_weathered', 1, '#ffd8b0', .9, 1.4), (s * 7.9, -9.6, 0), 28); stamp(pl[s > 0], s * 7.9, -9.6, .7, s, 3.6); [stamp(pl[i % 4], s * (16 + (i * 37 % 9)), -2 + i * 4.4, 0, i, r.uniform(8, 13)) for i in range(9)]
    if night: point((0, 16.4, 4.4), 1200, LAMP, .5); point((0, 24, 5), 900, LAMP, .5)
    # the tower and the gardens above the roofs
    E = sk('etemenanki'); stamp(E, -46, 96, 0, .25, 44); (point((-40, 66, 20), 14000, LAMP, 2) if night else None); hg = lambda x, y, z: None; Z = [(52, 88, 40, 26, 7), (52, 90, 33, 21, 7), (52, 92, 26, 16, 7), (52, 94, 19, 11, 7), (52, 96, 12, 7, 6)]; z = 0; Bh = shrubs(3, ('#2a5a22', '#9ac44a')); ch = sk('cherry')
    for i, (x, y, w, d, h) in enumerate(Z):
        arcade(x, y - d / 2, z, w, h, max(3, int(w / 4)), 1.4, mud, .28, .5, 0, .3); rbox((x, y + .6, z), (w - 1, d - 1.6, h), mud, .05); [(stamp(Bh[k % 5], x - w / 2 + (k + .5) * w / (w * .9), y - d / 2 + r.uniform(-.2, .9), z + h, k, r.uniform(1.2, 2.4))) for k in range(int(w * .9))]; [stamp(pl[k % 4], x - w / 2 + (k + .5) * w / 5, y - d / 2 + 1.4, z + h, k, r.uniform(4, 6.4)) for k in range(5)]; ivy(x - w / 2, x + w / 2, y - d / 2 - .8, z + h + .3, 4.2, int(w * .9), i, ('#2a5a22', '#8fc24a'), .42, 5); lamps([(x - w / 2 + (k + .5) * w / 6, y - d / 2 - 1.0, z + h + .5) for k in range(6)], 160, .22); z += h
    fall([(44, 78, 27), (43.6, 75, 26), (43, 73, 0)], (1.4, 1.6, 2.6), seed=2); stamp(ch, 60, 82, 21, 1, 7)
    B = Batch(); W = Batch(); sp = [(x, y, 0) for x, y in [(r.uniform(-86, 90), r.uniform(33, 86)) for _ in range(520)] if not (24 < x < 80 and y > 68) and not (-76 < x < -18 and y > 68)]; houses(B, W, sorted(sp, key=lambda p: -p[1]), ['#ecc68c', '#e0b478', '#f4d8a4', '#d8a868'], ['#d8ac70', '#e8c48c', '#c89a5c'], 6, (3.4, 6), (3, 7.5), 'flat', (1, 3)); B.build(citymat()); W.build(winmat()); [stamp(pl[i % 4], r.uniform(-80, 86), r.uniform(30, 84), 0, i, r.uniform(8, 13)) for i in range(70)]; wall([(-70, 30), (-12, 26)], 9, 3, mud, .06, 1.1); wall([(12, 26), (70, 30)], 9, 3, mud, .06, 1.1); [tower(s * x, 28, 5.4, 12.5, mud) for s in (-1, 1) for x in (24, 42, 60)]
    far = haze(night); cloudbank([(390, -20, 150, 400, 8, .32)], night, 61, far=far); board('h0', 8, 250, 14, 110, night, far=far, amt=.1); cam((0, -21.5, 4.6), (0, 10, 5.6), 27, mist=(60, 500))
