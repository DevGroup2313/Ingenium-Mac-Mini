"""Mirabilia: walls, tents, ships' gear, market stalls, scrolls: the furniture of the ancient places."""
from real import *
import lib
from greek import *

LAMP = '#ffb04a'


def sandstone(tint='#ffe8c4', scale=4, val=1.45, sat=.7): return S('white_sandstone_blocks_02', scale, tint, sat, val, 1.08, .9, .85, ao=.8)
def plaster(tint='#fff4e2', val=1.5, scale=4, sat=.3): return S('worn_plaster_wall', scale, tint, sat, val, 1.0, .5, .9, ao=.6)
def wood(tint='#ffffff', scale=2, val=1.2, sat=.9): return S('weathered_brown_planks', scale, tint, sat, val, 1.1, .8, .8)
def tiles(tint='#ffd9b0', scale=2.6, val=1.3): return S('clay_roof_tiles_02', scale, tint, .95, val, 1.05, 1.0, .85)
def bronze(c='#9a6a30', r=.4): return M(c, metal=1, rough=r, bump=.35, bscale=9)
def linen(c='#f2e6cc'): return M(c, rough=.95, sheen=.4, bump=.4, bscale=30, thin=.18)


def flame_lamps(pts, e=16, r=.09, col=LAMP):
    """Little flames along walls and stairs; they burn by night and stand unlit by day."""
    if not len(pts): return
    v, f = lib._ico(1); obj('lamps', many(v, f, [mat4(p, (0, 0, 0), (r, r, r * 1.5)) for p in pts], smooth=True), M(col, emit=26 if lib.NIGHT else .2, key='lamp%s%s' % (col, lib.NIGHT)))
    if lib.NIGHT:
        for p in pts: point((p[0], p[1] - r * 2, p[2] + r * 2), e, col, r)


def wall(pts, h, t, mat, batter=.16, merlon=.9, z=0, crown=True, gap=.5):
    """A city wall along points (x, y), leaning in as it rises, with its battlements."""
    b = Batch()
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); rz = math.atan2(y1 - y0, x1 - x0); u = batter * h; v = [(-L / 2 - t * .3, -t / 2 - u, 0), (L / 2 + t * .3, -t / 2 - u, 0), (L / 2 + t * .3, t / 2, 0), (-L / 2 - t * .3, t / 2, 0), (-L / 2, -t / 2, h), (L / 2, -t / 2, h), (L / 2, t / 2, h), (-L / 2, t / 2, h)]; b.add(v, cube_vf()[1], '#ffffff', (x0 + x1) / 2, (y0 + y1) / 2, z, rz)
        if crown:
            n = max(1, int(L / (merlon * (1 + gap)))); c, s = math.cos(rz), math.sin(rz)
            for i in range(n): q = -L / 2 + (i + .5) * L / n; px, py = (x0 + x1) / 2 + q * c + (t / 2 - .16) * s, (y0 + y1) / 2 + q * s - (t / 2 - .16) * c; b.box(px, py, z + h, L / n / (1 + gap), .34, merlon * .85, '#ffffff', rz)
    return obj('wall', mesh(np.concatenate(b.v), b.f), mat)


def tower(x, y, w, h, mat, z=0, rz=0, batter=.05, merlon=.8, round_=False, slits=True):
    if round_:
        lathe([(w / 2 * (1 + batter), 0), (w / 2, h), (w / 2 * 1.12, h + .1), (w / 2 * 1.12, h + .5), (w / 2 * .9, h + .5), (w / 2 * .9, h + .1), (.001, h + .1)], mat, (x, y, z), 40, smooth=False); n = max(8, int(w * 2.4)); b = Batch()
        for i in range(n): a = i * TAU / n; b.box(x + math.cos(a) * w * .53, y + math.sin(a) * w * .53, z + h + .5, .3, w * 1.7 / n, merlon * .7, '#ffffff', a)
        return obj('m', mesh(np.concatenate(b.v), b.f), mat)
    b = Batch(); u = 1 + batter * 2; b.box(x, y, z, w * u, w * u, h, '#ffffff', rz, 1 / u); b.box(x, y, z + h, w * 1.14, w * 1.14, .42, '#ffffff', rz); c, s = math.cos(rz), math.sin(rz); n = max(3, int(w / (merlon * 1.5)))
    for i in range(n):
        q = (-.5 + (i + .5) / n) * w * 1.08
        for (u, v) in ((q, -w * .53), (q, w * .53), (-w * .53, q), (w * .53, q)): b.box(x + u * c - v * s, y + u * s + v * c, z + h + .42, merlon * .72, merlon * .72 if abs(u) != abs(q) else .34, merlon * .8, '#ffffff', rz)
    o = obj('tower', mesh(np.concatenate(b.v), b.f), mat)
    if slits:
        for i in range(2): rbox((x + (i - .5) * w * .4 * c + w * .515 * s, y + (i - .5) * w * .4 * s - w * .515 * c, z + h * .62), (.18, .1, .9), lamp('#ffb14a', .02, 5), .01, (0, 0, rz))
    return o


def gate(x, y, w, h, mat, door=None, z=0, d=2.0, rz=0, arch=True):
    """A gateway in its block of wall, with its leaves."""
    b = w * .5; P = [(-w / 2 - b, 0), (-w / 2, 0), (-w / 2, h * .62)] + ([(-w / 2 * math.cos(math.pi * i / 16), h * .62 + w * .42 * math.sin(math.pi * i / 16)) for i in range(1, 16)] if arch else [(-w * .42, h * .84), (w * .42, h * .84)]) + [(w / 2, h * .62), (w / 2, 0), (w / 2 + b, 0), (w / 2 + b, h * 1.15), (-w / 2 - b, h * 1.15)]
    extrude(P, d, mat, (x, y, z), (0, 0, rz)); m = door or bronze()
    for s in (-1, 1):
        rbox((x + s * w * .26, y + d * .2, z), (w * .5, .16, h * (.84 if not arch else 1.0)), m, .03)
        for i in range(5):
            for j in (-1, 1): sphere((x + s * w * .26 + j * w * .14, y + d * .2 - .1, z + h * (.12 + i * .16)), .07, gold('#d9a441'), seg=10)
    return m


def tent(x, y, w=3.4, d=4.2, h=2.8, col='#e9d9b6', stripe='#a8382c', rz=0, z=0, lit=True):
    """A campaign tent, open at the front."""
    b = Batch(); n = 12
    for s in (-1, 1):
        for i in range(n):
            y0, y1 = -d / 2 + i * d / n, -d / 2 + (i + 1) * d / n; c = stripe if i % 3 == 1 else col; sag = lambda t: -.10 * math.sin(math.pi * t); P = lambda t, yy: (s * (w * .5 * t), yy, h * (1 - t * .62) + sag(t))
            for k in range(6): b.add([P(k / 6, y0), P((k + 1) / 6, y0), P((k + 1) / 6, y1), P(k / 6, y1)], [(0, 1, 2, 3)], c)
            b.add([(s * w * .5, y0, h * .38), (s * w * .56, y0, 0), (s * w * .56, y1, 0), (s * w * .5, y1, h * .38)], [(0, 1, 2, 3)], c)
    b.add([(-w * .5, d / 2, h * .38), (-w * .56, d / 2, 0), (w * .56, d / 2, 0), (w * .5, d / 2, h * .38), (0, d / 2, h)], [(0, 1, 2, 3, 4)], col)
    for s in (-1, 1): b.add([(s * w * .5, -d / 2, h * .38), (s * w * .56, -d / 2, 0), (s * w * .30, -d / 2 - .05, 0), (s * .03, -d / 2, h)], [(0, 1, 2, 3)], col)
    b.build(M(vcol=True, rough=.95, thin=.25, bump=.4, bscale=16, key='tentcloth'), loc=(x, y, z), rot=(0, 0, rz)); c, s = math.cos(rz), math.sin(rz); tube([(x + d / 2 * s, y - d / 2 * c, z), (x + d / 2 * s, y - d / 2 * c, z + h + .5)], .05, wood()); sphere((x + d / 2 * s, y - d / 2 * c, z + h + .55), .1, gold(), seg=14)
    if lit and lib.NIGHT: point((x, y, z + h * .5), 90, LAMP, .2)


def shield(x, y, z, r=.55, rz=0, rx=-.25, kind=0, col='#b8862f', fig='#7a1f18'):
    """A hoplite's round shield, leaning, with its device."""
    def draw(d, w, h, im):
        c = w / 2; d.ellipse([0, 0, w, h], fill=col); d.ellipse([w * .05, h * .05, w * .95, h * .95], outline=fig, width=int(w * .015)); d.ellipse([w * .13, h * .13, w * .87, h * .87], fill=fig)
        for i in range(36): a = i * TAU / 36; d.ellipse([c + math.cos(a) * w * .455 - w * .012, c + math.sin(a) * w * .455 - w * .012, c + math.cos(a) * w * .455 + w * .012, c + math.sin(a) * w * .455 + w * .012], fill=fig)
        if kind == 0:
            for i in range(12): a = i * TAU / 12; d.polygon([(c + math.cos(a - .2) * w * .1, c + math.sin(a - .2) * w * .1), (c + math.cos(a) * w * .33, c + math.sin(a) * w * .33), (c + math.cos(a + .2) * w * .1, c + math.sin(a + .2) * w * .1)], fill=col)
            d.ellipse([c - w * .1, c - w * .1, c + w * .1, c + w * .1], fill=col)
        elif kind == 1: d.polygon([(c, h * .18), (w * .78, h * .8), (w * .66, h * .8), (c, h * .4), (w * .34, h * .8), (w * .22, h * .8)], fill=col)
        elif kind == 2: d.ellipse([w * .24, h * .3, w * .48, h * .54], fill=col); d.ellipse([w * .52, h * .3, w * .76, h * .54], fill=col); d.ellipse([w * .31, h * .37, w * .41, h * .47], fill=fig); d.ellipse([w * .59, h * .37, w * .69, h * .47], fill=fig); d.polygon([(c, h * .5), (w * .44, h * .62), (w * .56, h * .62)], fill=col)
        else: d.arc([w * .22, h * .3, w * .78, h * .86], 180, 360, fill=col, width=int(w * .07)); d.polygon([(c, h * .2), (w * .56, h * .46), (w * .44, h * .46)], fill=col); d.rectangle([w * .47, h * .3, w * .53, h * .8], fill=col)
    m = picmat(picture('shield%d%s%s' % (kind, col, fig), 420, 420, draw), .45, metal=.55); n = 40; v = []; uv = []; f = []
    for j in range(8):
        t = j / 7
        for i in range(n): a = i * TAU / n; v.append((r * t * math.cos(a), -r * .26 * math.cos(t * math.pi / 2), r * t * math.sin(a))); uv.append((.5 + t * .5 * math.cos(a), .5 + t * .5 * math.sin(a)))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(7) for i in range(n)]; me = mesh(v, f, True); u = me.uv_layers.new(name='uv')
    for l, vi in zip(u.data, [l.vertex_index for l in me.loops]): l.uv = uv[vi]
    obj('shield', me, m, (x, y, z + r), (rx, 0, rz)); q = Euler((rx, 0, rz)).to_matrix() @ Vector((0, 0, 0)); torus((x + q.x, y + q.y, z + r), r, r * .045, bronze('#c08a3a', .35), (math.pi / 2 + rx, 0, rz))


def spears(x, y, z, n=4, h=3.0, seed=0):
    r = random.Random(seed)
    for i in range(n): a = r.uniform(-.16, .16); tx = x + r.uniform(-.3, .3); top = (tx + a * h, y + r.uniform(-.1, .2), z + h); tube([(tx, y, z), top], .022, wood('#e8c89a')); d = (Vector(top) - Vector((tx, y, z))).normalized(); o = lathe([(.001, 0), (.05, .1), (.035, .3), (.001, .44)], bronze('#d8b070', .3), top, 8, smooth=False); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()


def stall(x, y, w=3.2, col='#b8402f', col2='#f3e6cc', rz=0, goods=0, z=0, seed=0):
    """A market stall under a striped awning."""
    r = random.Random(seed); c, s = math.cos(rz), math.sin(rz); P = lambda a, b, h: (x + a * c - b * s, y + a * s + b * c, z + h); W = wood()
    for a in (-1, 1):
        for b, h in ((-.75, 2.35), (.75, 2.9)): tube([P(a * w / 2, b, 0), P(a * w / 2, b, h)], .05, W, 2, kind='POLY')
    b = Batch(); n = 14
    for i in range(n):
        x0, x1 = -w / 2 - .12 + i * (w + .24) / n, -w / 2 - .12 + (i + 1) * (w + .24) / n; q = col if i % 2 else col2; b.add([(x0, -1.15, 2.2), (x1, -1.15, 2.2), (x1, .85, 2.95), (x0, .85, 2.95)], [(0, 1, 2, 3)], q); b.add([(x0, -1.15, 2.2), (x1, -1.15, 2.2), ((x0 + x1) / 2, -1.17, 1.86)], [(0, 1, 2)], q)
    b.build(M(vcol=True, rough=.95, thin=.2, bump=.3, bscale=24, key='awn'), loc=(x, y, z), rot=(0, 0, rz)); rbox(P(0, -.3, .78), (w, 1.1, .09), W, .02, (0, 0, rz)); rbox(P(0, -.3, 0), (w * .94, .95, .78), wood('#d8b890', 1.4), .02, (0, 0, rz)); v, f = lib._ico(2)
    if goods == 0:      # fruit in baskets
        for i in range(4):
            q = P(-w / 2 + .45 + i * (w - .9) / 3, -.35, .87); lathe([(.20, 0), (.31, .16), (.33, .2), (.29, .2), (.001, .06)], S('reed_roof_04', .5, '#ffe0a8', .9, 1.5), q, 22); cs = [('#c9302c', '#7f1d1b'), ('#e59a2c', '#c9721a'), ('#7d9a34', '#4f6a1e'), ('#5a2a5e', '#321436')][i % 4]
            obj('fruit', many(v, f, [mat4((q[0] + r.gauss(0, .11), q[1] + r.gauss(0, .11), q[2] + .22 + r.uniform(0, .13)), (0, 0, 0), r.uniform(.055, .08)) for _ in range(34)], [mixc(cs[0], cs[1], r.random()) for _ in range(34)], True), M(vcol=True, rough=.45, key='fruit'))
    elif goods == 1:    # jars
        for i in range(5): amphora(*P(-w / 2 + .35 + i * (w - .7) / 4, -.35, .87), .5 + .12 * (i % 2), ('#c8622f', '#1f1518')[i % 2], ('#1f1518', '#c8622f')[i % 2])
    elif goods == 2:    # cloth
        for i in range(6): q = P(-w / 2 + .3 + i * (w - .6) / 5, -.3, .87 + .0); tube([(q[0] - .0, q[1] - .4, q[2] + .10), (q[0], q[1] + .4, q[2] + .10)], .11, M(('#2f5d8c', '#a83a2c', '#d9a83a', '#5e7a3a', '#6a3a6e', '#e8dcc0')[i], rough=.9, sheen=.5, bump=.3, bscale=40))
    else:               # scrolls
        for i in range(16): q = P(-w / 2 + .3 + (i % 8) * (w - .6) / 7, -.5 + .3 * (i // 8), .92); tube([(q[0] - .02, q[1] - .24, q[2]), (q[0] + .02, q[1] + .24, q[2])], .05, linen('#efe0bc'))


def scrolls(x, y, z, n=7, seed=0, L=.5, r0=.05):
    r = random.Random(seed)
    for i in range(n): a = r.uniform(-.2, .2); px = x + (i % 4 - 1.5) * r0 * 2.2; pz = z + r0 + (i // 4) * r0 * 1.8; tube([(px - a * .1, y - L / 2, pz), (px + a * .1, y + L / 2, pz)], r0, linen(r.choice(('#efe0bc', '#e4cf9c', '#f4ead0')))); torus((px, y - L * .1, pz), r0 * 1.05, r0 * .16, paintm('#a8382c'), (math.pi / 2, 0, 0), 20, 6)


def shelf(x, y, z, w=2.6, h=2.8, rows=4, rz=0, seed=0):
    """Pigeonholes full of scrolls."""
    r = random.Random(seed); W = wood('#e0b888', 1.6); ob = set(bpy.data.objects); rbox((0, .28, 0), (w, .06, h), W, .01)
    for i in range(rows + 1): rbox((0, 0, i * h / rows - .03), (w, .6, .06), W, .01)
    n = int(w / .62)
    for i in range(n + 1): rbox((-w / 2 + i * w / n, 0, 0), (.06, .6, h), W, .01)
    for i in range(rows):
        for j in range(n): scrolls(-w / 2 + (j + .5) * w / n, -.02, i * h / rows + .03, r.randint(4, 8), seed * 100 + i * 10 + j, .54, .052)
    bpy.context.view_layer.update(); T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z')
    for o in set(bpy.data.objects) - ob: o.matrix_world = T @ o.matrix_world


def bench(x, y, z=0, w=2.2, mat=None, rz=0):
    m = mat or marbled(); rbox((x, y, z + .42), (w, .62, .12), m, .03, (0, 0, rz)); c, s = math.cos(rz), math.sin(rz)
    for a in (-1, 1): rbox((x + a * w * .36 * c, y + a * w * .36 * s, z), (.22, .5, .43), m, .04, (0, 0, rz))


def sea(z=0, col='#1a78b8', deep='#0b3f78', size=260, amp=.10, s=.55, shallow=None, y0=-30, foam=.5, res=760, loc=(0, 0), rough=.07, cut=None):
    """Open water with crisp ripples and thin lines of foam. shallow=(colour, y_from, y_to) lightens it toward the shore."""
    q = np.linspace(-1, 1, res); X, Y = np.meshgrid(np.sign(q) * np.abs(q) ** 1.8 * size, y0 + np.linspace(0, 1, res) ** 2.2 * size * 1.6); f = np.clip(1 - (Y - y0) / 160, .2, 1); r = nz.ridge(X, Y * 1.9, 0, s, 5); H = amp * (r * 1.5 - .6 + nz.fbm(X, Y * 1.6, 3, s * .3, 3) * 1.5) * f; a, b = np.array(rgb(deep)[:3]), np.array(rgb(col)[:3]); t = np.clip(.45 + nz.fbm(X, Y * 2, 9, .06, 4) * .9 + (r - .4) * .5, 0, 1)[..., None]; C = a * (1 - t) + b * t
    if shallow: u = np.clip((shallow[2] - Y + nz.fbm(X, Y, 5, .16, 4) * (shallow[2] - shallow[1]) * .8) / (shallow[2] - shallow[1]), 0, 1)[..., None]; C = C * (1 - u) + np.array(rgb(shallow[0])[:3]) * u
    if foam: g = nz.ss(.80, .93, r + .10 * nz.fbm(X, Y, 1, s * 5, 3)) * f * foam; g = (g * nz.ss(-.05, .25, nz.fbm(X, Y, 2, s * .25, 3)))[..., None]; C = C * (1 - g) + np.array([.92, .96, 1]) * g
    return obj('sea', sheetmesh(X + loc[0], Y + loc[1], H + z, cols=np.concatenate([C, np.ones(C.shape[:2] + (1,))], -1).reshape(-1, 4)), M(vcol=True, rough=rough, coat=.5, bump=.25, bscale=5, key='sea%s' % rough))


def shorefoam(pts, z, w=.5, seed=0):
    """The white lip where water meets land, along points (x, y)."""
    r = random.Random(seed); P = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(c - a, d - b) / .35))
        for i in range(n): P.append((a + (c - a) * i / n, b + (d - b) * i / n))
    v = []; f = []
    for i, (x, y) in enumerate(P): e = w * (.5 + .8 * abs(mn.noise(Vector((x * 1.3, y * 1.3, seed))))); o = .5 * mn.noise(Vector((x * .8, y * .8, seed + 4))); v += [(x, y + o - e, z), (x, y + o + e * .4, z)]
    f = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(P) - 1)]; return obj('foam', mesh(v, f), M('#f4fbff', rough=.8, emit=.15 if not lib.NIGHT else .02, key='foam'))


def houses(b, win, spots, walls, roofs, seed=0, size=(1.6, 2.6), h=(1.5, 3.4), kind='flat', floors=(1, 3), lit=.6, face=None, jitter=.2):
    """Many small houses on given spots [(x, y, z), ...] into two Batches: the walls and the lit windows."""
    r = random.Random(seed)
    for (x, y, z) in spots:
        w, d = r.uniform(*size), r.uniform(*size); hh = r.uniform(*h); fl = r.randint(*floors); rz = (face(x, y) if face else 0) + r.uniform(-jitter, jitter); house(b, x, y, z - 1.2, w, d, hh + 1.2, r.choice(walls), r.choice(roofs), rz, kind if kind != 'mix' else r.choice(('gable', 'flat', 'hip')), None, lit, r, fl); c, s = math.cos(rz), math.sin(rz); n = max(1, int(w / .6))
        for k in range(fl):
            for i in range(n):
                on = r.random() < lit; u = (i + .5) / n * w - w / 2; v = -d / 2 - .015; q = win if on else b; q.box(x + u * c - v * s, y + u * s + v * c, z + hh * (k + .42) / fl, w / n * .34, .03, hh / fl * .40, '#ffffff' if on else '#4a4038', rz)


def citymat(tex='worn_plaster_wall', scale=5, amt=.55, bump=.5):
    """Vertex colours with a scanned plaster's grain and stains over them."""
    k = 'city' + tex + str(scale)
    if k in lib._mats: return lib._mats[k]
    m = S(tex, scale, None, .0, 1.5, 1.2, bump, .9, ao=.9, coord='World', key=k); nt = m.node_tree; N, L = nt.nodes, nt.links; bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); src = bs.inputs['Base Color'].links[0].from_socket; at = N.new('ShaderNodeVertexColor'); at.layer_name = 'Col'; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = amt; L.new(at.outputs[0], x.inputs[6]); L.new(src, x.inputs[7]); L.new(x.outputs[2], bs.inputs['Base Color']); return m


def winmat(col='#ffbe5c', e=7): return M('#2c2a30' if not lib.NIGHT else col, rough=.25 if not lib.NIGHT else .6, emit=0 if not lib.NIGHT else e, coat=.5, key='win%s%s%s' % (col, lib.NIGHT, e))


def nosol(o):
    """Let a thing give no shadow: a far backdrop."""
    o.visible_shadow = False; return o
