"""Mirabilia: what stands about. Paving, mosaics, fires, statues, pots and plants, banners, fountains, benches, stalls: each made
in its true stuff, and each telling the place where it is (see place.mark), so that the game can light it, wave it or use it."""
from ground import *
import true, photo

MARKS = []


def mark(kind, x, y, z=0.0, **k): MARKS.append(dict(k=kind, x=round(float(x), 2), y=round(float(y), 2), z=round(float(z), 2), **k))


def paving(x0, x1, y0, y1, z=0, s=1.25, m=None, seed=0, m2=None, gap=.008, turn=False, keep=None):
    """Slabs, each with its own shade and a soft edge, laid in courses."""
    b = Build(seed); m = m or stuff('floor'); r = b.r; y = y0; j = 0
    while y < y1 - .05:
        d = min(s, y1 - y); x = x0 - (r.uniform(.2, .8) * s if j % 2 else 0)
        while x < x1 - .05:
            w = s * r.choice((1, 1, 1.25, 1.5)); a, c = max(x, x0), min(x + w, x1)
            if c - a > .06 and (keep is None or keep((a + c) / 2, y + d / 2)): b.box((a + c) / 2, y + d / 2, z - .12, c - a - gap, d - gap, .12 + r.uniform(-.002, .002), (m2 if m2 and r.random() < .14 else m), bev=.007, c=r.uniform(.72, 1.10))
            x += w
        y += d; j += 1
    b.box((x0 + x1) / 2, (y0 + y1) / 2, z - .5, x1 - x0, y1 - y0, .44, stuff('rough')); return put_(b.done('floor')[0], name='floor')


# ---------------------------------------------------------------- mosaics
@nz.njit(parallel=True, fastmath=True, cache=True)
def _tesserae(im, S, n, jit, seed, out):
    H, W = S
    for j in nz.prange(H):
        for i in range(W):
            u, v = i / W * n, j / W * n; a, b = int(u), int(v); d1 = d2 = 9.0; ca = cb = 0
            for p in range(-1, 2):
                for q in range(-1, 2):
                    x, y = a + p, b + q; h = (x * 73856093) ^ (y * 19349663) ^ seed; h = ((h ^ (h >> 13)) * 1274126177) & 0x7fffffff; dx = x + .5 + ((h & 255) / 255 - .5) * jit - u; dy = y + .5 + (((h >> 8) & 255) / 255 - .5) * jit - v; d = max(abs(dx), abs(dy)) * .55 + (dx * dx + dy * dy) ** .5 * .45
                    if d < d1: d2 = d1; d1 = d; ca, cb = x, y
                    elif d < d2: d2 = d
            h = (ca * 83492791) ^ (cb * 2971215073) ^ seed; h = ((h ^ (h >> 13)) * 1274126177) & 0x7fffffff; t = .80 + .36 * ((h & 1023) / 1023); X = min(W - 1, max(0, int((ca + .5) / n * W))); Y = min(H - 1, max(0, int((cb + .5) / n * W))); g = min(1.0, max(0.0, (d2 - d1 - .05) / .10))
            for c in range(3): out[j, i, c] = im[Y, X, c] * t * g + (1 - g) * (.40, .36, .30)[c]
            out[j, i, 3] = im[Y, X, 3]


def tesserae(key, w, h, draw, n=150, jit=.35):
    """A design carried out in little stones. Returns the picture's path."""
    import cv2
    from PIL import Image, ImageDraw
    import zlib
    d = os.path.join(CACHE, 'pic'); os.makedirs(d, exist_ok=True); p = f'{d}/mos_{zlib.crc32((key + repr((w, h, n, jit))).encode()):08x}.png'
    if not os.path.exists(p): im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); draw(ImageDraw.Draw(im), w, h, im); a = np.asarray(im, np.float32) / 255; o = np.zeros_like(a); _tesserae(a, (h, w), n, jit, 7, o); Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).save(p)
    return p


def ring_design(emblem='sun', cols=('#efe6d2', '#1f4e79', '#c8973a', '#8e2f22', '#2b2420', '#4f8a86')):
    """A round floor: the Greek key, a running wave, and an emblem in the middle."""
    bg, blue, gold_, red, ink, sea_ = cols
    def draw(d, w, h, im):
        c = w / 2; R = w / 2 - 2; ell = lambda r, f: d.ellipse([c - r, c - r, c + r, c + r], fill=f); P = lambda r, a: (c + math.cos(a) * r, c + math.sin(a) * r)
        ell(R, ink); ell(R * .985, bg); ell(R * .955, blue); ell(R * .82, bg); ell(R * .805, red); ell(R * .785, bg); n = 28
        for i in range(n):                                             # the key, bent round
            a0 = i * TAU / n; st = TAU / n; q = lambda u, v: P(R * (.845 + .095 * v), a0 + st * u); d.line([q(0, 0), q(0, 1), q(.82, 1), q(.82, .32), q(.36, .32), q(.36, .66), q(.58, .66)], fill=gold_, width=int(R * .016), joint='curve'); d.line([q(0, 0), q(.5, 0), q(1, 0)], fill=gold_, width=int(R * .016))
        m = 36
        for i in range(m):                                             # the running wave
            a0 = i * TAU / m; st = TAU / m; pts = [P(R * .70, a0 + st * t / 8) for t in range(9)]
            for t in range(22): a = -.2 - t / 21 * 4.5; k = .46 * (1 - t / 21 * .72); pts.append(P(R * (.735 - k * math.sin(a) * .075 * 1.0), a0 + st * (.52 + k * math.cos(a))))
            d.polygon(pts, fill=sea_)
        ell(R * .70, ink); ell(R * .688, bg)
        if emblem == 'sun':
            for i in range(32): a = i * TAU / 32; L = R * (.64 if i % 2 == 0 else .50); d.polygon([P(R * .27, a - .085), P(L, a), P(R * .27, a + .085)], fill=gold_ if i % 2 == 0 else red)
            ell(R * .30, ink); ell(R * .29, gold_); ell(R * .235, bg); ell(R * .22, gold_)
            [d.polygon([P(R * .05, a - .5), P(R * .19, a), P(R * .05, a + .5)], fill=bg) for a in np.arange(8) * TAU / 8]
        elif emblem == 'octopus':
            for i in range(8):
                a = i * TAU / 8 + .2; pts = [P(R * (.14 + .44 * t), a + math.sin(t * 5.5) * .34) for t in np.linspace(0, 1, 40)]; [d.ellipse([x - R * .035 * (1.25 - t), y - R * .035 * (1.25 - t), x + R * .035 * (1.25 - t), y + R * .035 * (1.25 - t)], fill=red) for (x, y), t in zip(pts, np.linspace(0, 1, 40))]; x, y = pts[-1]; d.ellipse([x - R * .05, y - R * .05, x + R * .05, y + R * .05], outline=red, width=int(R * .02))
            ell(R * .19, red); [d.ellipse([c + s * R * .07 - R * .04, c - R * .04, c + s * R * .07 + R * .04, c + R * .04], fill=bg) for s in (-1, 1)]; [d.ellipse([c + s * R * .07 - R * .018, c - R * .018, c + s * R * .07 + R * .018, c + R * .018], fill=ink) for s in (-1, 1)]
        elif emblem == 'trident':
            t = int(R * .045); d.line([(c, c - R * .5), (c, c + R * .55)], fill=blue, width=t); [d.line([P(R * .0, 0) if False else (c + s * R * .26, c - R * .42), (c + s * R * .24, c - R * .12), (c + s * R * .12, c), (c, c + R * .02)], fill=blue, width=t, joint='curve') for s in (-1, 1)]; [d.polygon([(x - R * .07, y), (x, y - R * .14), (x + R * .07, y)], fill=blue) for x, y in ((c, c - R * .48), (c - R * .26, c - R * .40), (c + R * .26, c - R * .40))]
        elif emblem == 'labyrinth':
            for k in range(7): r = R * (.62 - k * .08); a = .25 + (k % 2) * math.pi; d.arc([c - r, c - r, c + r, c + r], math.degrees(a), math.degrees(a) + 332, fill=red, width=int(R * .03))
        elif emblem == 'star':
            for i in range(8): a = i * TAU / 8; d.polygon([P(R * .22, a - TAU / 16), P(R * .62, a), P(R * .22, a + TAU / 16)], fill=blue if i % 2 else red); d.line([P(0, 0), P(R * .6, a)], fill=gold_, width=int(R * .012))
            ell(R * .16, gold_)
    return draw


def mosaic(x, y, r, emblem='sun', z=.004, cols=None, n=170):
    """A round mosaic set in the floor."""
    kw = {} if cols is None else dict(cols=cols); p = tesserae('ring' + emblem + repr(cols), 2048, 2048, ring_design(emblem, **kw), n); b = Build(0); b.lathe([(r, 0), (.001, 0)], real.picmat(p, .42), seg=96, smooth=False); me, _ = b.done('mosaic'); u = me.uv_layers['M']; a = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', a); c = co(me)[a]; uv = np.stack([c[:, 0] / (2 * r) + .5, c[:, 1] / (2 * r) + .5], 1); u.data.foreach_set('uv', uv.astype(np.float32).reshape(-1)); b = Build(2); b.lathe([(r + .9, -.012), (.001, -.012)], stuff('floor'), x, y, z, 96, smooth=False); put_(b.done('bed')[0], name='floor'); o = put_(me, x, y, z, name='floor'); b = Build(1); b.lathe([(r + .16, -.05), (r + .16, .006), (r, .006), (r, -.05)], stuff('gold'), x, y, z, 96, smooth=False); put_(b.done('rim')[0], name='floor'); return o


# ---------------------------------------------------------------- fire and light
def fire(x, y, z, s=1.0, e=60, col='#ff9a45', day=.25):
    """A living flame: the game draws it; here is its light, and its embers."""
    mark('fire', x, y, z, s=round(s, 2)); lib.point((x, y, z + .35 * s), e * s * s * (1 if lib.NIGHT else day), col, .16 * s)


def bowl(b, x, y, z, s, m):
    b.lathe([(.06, 0), (.20, .03), (.10, .08), (.16, .14), (.36, .24), (.47, .38), (.50, .40), (.50, .44), (.45, .44), (.41, .36), (.001, .30)], m, x, y, z, 40, s); r = b.r
    for _ in range(26): a, q = r.uniform(0, TAU), r.uniform(0, .36) ** .8 * .9; t = r.uniform(.05, .10) * s; b.box(x + math.cos(a) * q * s, y + math.sin(a) * q * s, z + (.32 + r.uniform(0, .07)) * s, t, t * r.uniform(.8, 1.6), t * .8, M('#2a1c14', rough=1, emit=3 if lib.NIGHT else .9, ecol='#ff5a1c', key='ember%d' % lib.NIGHT) if r.random() < .6 else M('#17120f', rough=1), rz=r.uniform(0, 3))


def brazier(x, y, z=0, s=1.0, h=1.0, kind='tripod', e=60):
    """A bowl of fire on three lion-footed legs, or on a marble pillar."""
    b = Build(int(x * 9)); br = stuff('bronze'); g = stuff('gold'); m = stuff('marble')
    if kind == 'tripod':
        for i in range(3):
            a = i * TAU / 3 + .5
            with b.at(0, 0, 0, a): P = [(.44, 0), (.36, .06), (.30, .35), (.24, .62), (.30, .86), (.40, h)]; [b.box((p[0] + q[0]) / 2 * s, 0, (min(p[1], q[1])) * s, .055 * s + abs(p[0] - q[0]) * s, .055 * s, (abs(q[1] - p[1]) + .02) * s, br, bev=.008) for p, q in zip(P, P[1:])]; b.lathe([(.02, 0), (.085, .02), (.075, .07), (.03, .10)], g, .45 * s, 0, 0, 10, s); b.lathe([(.05, -.05), (.06, 0), (.001, .05)], g, .40 * s, 0, h * s, 10, s)
        b.lathe([(.30, .34), (.33, .36), (.30, .38)], br, 0, 0, 0, 24, s); bowl(b, 0, 0, h * s - .12 * s, s, br); zz = h * s + .26 * s
    else:
        b.box(0, 0, 0, .95 * s, .95 * s, .22 * s, m, bev=.02); b.box(0, 0, .22 * s, .78 * s, .78 * s, .10 * s, m, bev=.03); b.box(0, 0, .32 * s, .62 * s, .62 * s, h * s, m, bev=.015); b.box(0, 0, (h + .32) * s, .80 * s, .80 * s, .10 * s, m, bev=.03); b.box(0, -.312 * s, (.42) * s, .44 * s, .02, (h - .2) * s, stuff('blue'), bev=0); bowl(b, 0, 0, (h + .42) * s, s * 1.05, g); zz = (h + .82) * s
    put_(b.done('brazier')[0], x, y, z); fire(x, y, z + zz - .02, s, e); return z + zz


def lampstand(x, y, z=0, h=1.7, s=1.0, e=22):
    b = Build(3); g = stuff('bronze'); b.lathe([(.22, 0), (.22, .03), (.05, .08), (.03, .3), (.045, .34), (.028, .38), (.024, h - .2), (.05, h - .16), (.03, h - .1), (.12, h - .03), (.13, h), (.001, h)], g, seg=20, k=s); b.lathe([(.03, h), (.10, h + .03), (.09, h + .08), (.03, h + .10), (.001, h + .10)], g, seg=16, k=s); put_(b.done('lampstand')[0], x, y, z); fire(x, y, z + (h + .10) * s, .28 * s, e / (.28 * s) ** 2 if s else e)


# ---------------------------------------------------------------- things that grow, and what they grow in
def urn(b, m, s=1.0, x=0, y=0, z=0, kind=0):
    P = [[(.20, 0), (.20, .05), (.09, .10), (.08, .18), (.24, .30), (.40, .52), (.44, .70), (.36, .84), (.34, .90), (.44, .98), (.46, 1.0), (.42, 1.0), (.33, .92), (.001, .90)], [(.24, 0), (.30, .05), (.42, .35), (.40, .62), (.34, .70), (.40, .76), (.40, .80), (.35, .80), (.31, .74), (.001, .74)], [(.16, 0), (.30, .25), (.36, .55), (.28, .80), (.20, .92), (.26, 1.02), (.22, 1.02), (.16, .94), (.001, .94)]][kind]; b.lathe(P, m, x, y, z, 48, s)


def potted(x, y, z=0, plant='bougain', s=1.0, h=1.5, kind=0, m='marble', rz=None, sink=.12):
    b = Build(int(x * 3 + y)); urn(b, stuff(m) if isinstance(m, str) else m, s, kind=kind); put_(b.done('urn')[0], x, y, z); top = z + s * (.90, .74, .94)[kind]; b = Build(1); b.lathe([(.34 * s, 0), (.001, .03)], M('#3a2a1e', rough=1), seg=20); put_(b.done('soil')[0], x, y, top - .02); grow_(plant, x, y, top - sink * h, h, rz)


PLANTS = {'bougain': ('sk', 'bougain', ('object_4',)), 'cipres': ('sk', 'cipres'), 'olive': ('sk', 'olive'), 'wisteria': ('sk', 'wisteria'), 'datepalm': ('sk', 'datepalm'), 'canary': ('sk', 'canary'), 'jacaranda': ('sk', 'jacaranda'), 'maple': ('sk', 'maple'), 'oak': ('sk', 'oak'), 'palm': ('sk', 'palm')}


def bare(me, z=.035):
    """A scan without the scrap of ground it was taken on."""
    if me.get('bare'): return me
    import bmesh
    b = bmesh.new(); b.from_mesh(me); f = [f for f in b.faces if max(v.co.z for v in f.verts) < z]; bmesh.ops.delete(b, geom=f, context='FACES'); b.to_mesh(me); b.free(); me['bare'] = 1; return me


def grow_(plant, x, y, z, h, rz=None, wide=1.0, part=None):
    """A plant h metres high."""
    q = PLANTS.get(plant, ('ph', plant)); me = real.sk(q[1], drop=q[2] if len(q) > 2 else None)[0] if q[0] == 'sk' else phu(q[1], part=part); me = bare(me) if plant == 'bougain' else me; return put_(me, x, y, z, lib.R.uniform(0, TAU) if rz is None else rz, (h * wide, h * wide, h), name='tree')


# ---------------------------------------------------------------- statues, seats, water, cloth
def statue(name, x, y, z=0, h=2.6, rz=0, base=1.2, w=1.0, own=False, m=None, turn=(0, 0, 0)):
    """A figure on its plinth, in marble (or in its scan's own colours)."""
    me, _ = real.sk(name, turn=turn); (None if own else real.grey(me, m or stuff('statue'))); b = Build(2); t = stuff('marble'); b.box(0, 0, 0, w * 1.36, w * 1.36, .16, t, bev=.02); b.box(0, 0, .16, w * 1.22, w * 1.22, .10, t, bev=.04); b.box(0, 0, .26, w * 1.06, w * 1.06, base - .46, t, bev=.012); b.box(0, 0, base - .20, w * 1.18, w * 1.18, .08, t, bev=.03); b.box(0, 0, base - .12, w * 1.30, w * 1.30, .12, t, bev=.02); put_(b.done('plinth')[0], x, y, z, rz); return put_(me, x, y, z + base, rz, h, name='statue')


def bench(x, y, z=0, w=2.2, rz=0, m=None, back=False):
    b = Build(4); m = m or stuff('marble'); b.box(0, 0, .42, w, .52, .10, m, bev=.025); [b.box(s * (w / 2 - .25), 0, 0, .16, .40, .42, m, bev=.03) for s in (-1, 1)]; [b.box(s * (w / 2 - .25), -.02, .34, .24, .46, .08, m, bev=.02) for s in (-1, 1)]
    if back: b.box(0, .24, .52, w, .09, .52, m, bev=.03)
    put_(b.done('bench')[0], x, y, z, rz); mark('seat', x, y, z + .5, rz=round(rz, 2))


def flagpole(x, y, z=0, h=5.0, w=1.15, L=3.4, col='#1f4f9c', dark='#12305f', kind=0, rz=0, gold_='#e2b04a'):
    b = Build(5); g = stuff('gold'); b.lathe([(.26, 0), (.26, .12), (.12, .2), (.05, .3), (.045, h), (.09, h + .02), (.05, h + .08), (.09, h + .16), (.001, h + .34)], g, seg=16); b.box(0, -.03, h - .35, w + .3, .05, .05, g); [b.lathe([(.05, -.05), (.06, 0), (.001, .05)], g, s * (w / 2 + .16), -.03, h - .32, 10) for s in (-1, 1)]; put_(b.done('pole')[0], x, y, z, rz); c, s_ = math.cos(rz), math.sin(rz); return real.cloth(x + .05 * s_, y - .05 * c, z + h - .34, w, L, real.banner(col, gold_, dark, kind), rz, .07, int(x * 5) % 9)


def fountain(x, y, z=0, r=2.0, jets=6, seed=0, col='#38a8b0'):
    """A round basin, a bowl on a stem, and water falling from it all round."""
    b = Build(seed); m = stuff('marble'); b.lathe([(r + .5, 0), (r + .5, .14), (r + .22, .14), (r + .22, .20), (r + .14, .50), (r + .26, .56), (r + .26, .66), (r - .06, .66), (r - .10, .30), (.01, .30)], m, seg=80, smooth=False); b.lathe([(.55, .30), (.42, .42), (.20, .55), (.16, 1.0), (.26, 1.25), (.30, 1.35), (.95, 1.62), (1.12, 1.80), (1.12, 1.88), (1.0, 1.86), (.40, 1.70), (.001, 1.70)], m, seg=56, k=r / 2.0); b.lathe([(.14, 1.70), (.10, 1.9), (.08, 2.2), (.14, 2.3), (.34, 2.42), (.44, 2.54), (.44, 2.58), (.10, 2.52), (.05, 2.62), (.10, 2.72), (.001, 2.86)], m, seg=32, k=r / 2.0); put_(b.done('fountain')[0], x, y, z)
    b = Build(1); b.lathe([(r - .06, .54), (.001, .54)], pool_water(col, '#1c7d8e', .05, .5), seg=64, smooth=False); b.lathe([(1.02 * r / 2, 1.84 * r / 2), (.001, 1.84 * r / 2)], pool_water(col, '#1c7d8e', .05, .5), seg=40, smooth=False); put_(b.done('pool')[0], x, y, z, name='pool'); n = 10
    for i in range(n): a = i * TAU / n; ox = (math.cos(a), math.sin(a)); waterfall((x + ox[0] * 1.10 * r / 2, y + ox[1] * 1.10 * r / 2, z + 1.86 * r / 2), (x + ox[0] * 1.42 * r / 2, y + ox[1] * 1.42 * r / 2, z + .54), .34 * r / 2, seed=i, out=ox, spread=1.1, v0=.9, thick=.009, full=1.1)
    mark('water', x, y, z + .6, r=r)


def hedge(x0, x1, y, z=0, h=.8, d=.5, seed=0, cols=('#2f4f28', '#6f9445'), bloom=None, rz=0, x=0):
    b = Build(seed); r = b.r; n = int((x1 - x0) * h * 900); P = [(r.uniform(x0, x1), y + r.gauss(0, d * .28), z + h * r.random() ** .7) for _ in range(n)]; leaves(b, P, r, .07, cols); (leaves(b, [(p[0], p[1] - .06, p[2] + .02) for p in P[::9]], r, .075, bloom) if bloom else None); put_(b.done('hedge')[0], name='tree')


def planter(x, y, z=0, w=2.4, d=.7, h=.55, plant=None, n=3, ph_=1.0, rz=0, m=None):
    b = Build(6); m = m or stuff('marble'); b.box(0, 0, 0, w + .12, d + .12, .08, m, bev=.02); b.box(0, 0, .08, w, d, h - .16, m, bev=.015); b.box(0, 0, h - .08, w + .14, d + .14, .10, m, bev=.03); b.box(0, 0, h + .015, w - .14, d - .14, .02, M('#3a2a1e', rough=1)); put_(b.done('planter')[0], x, y, z, rz); c, s = math.cos(rz), math.sin(rz)
    for i in range(n if plant else 0): u = (i + .5) / n * w - w / 2; grow_(plant, x + u * c, y + u * s, z + h - .08 * ph_, ph_ * lib.R.uniform(.85, 1.15))
