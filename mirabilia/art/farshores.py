"""Far Shores: the cities reached by boat, real and storied, each built of its own stuff and under its own light."""
from things import *
import place, real, photo
from place import View, mark
from PIL import Image, ImageDraw


# ---------------------------------------------------------------- clay, glaze and reed
def clay(kind):
    """Baked brick, plastered mud, paving: the stuff of the river lands."""
    return dict(
        brick=lambda: mat('white_sandstone_bricks_03', 4.6, '#cfae7c', .55, 1.25, 1.5, .93, tint=True, coord='M', grime=('#6e5230', 1.1, .7), drip=.55, stain=('#a07c4c', 9, .5), blotch=('#c9a672', 2.4, .5)),
        pale=lambda: mat('white_sandstone_bricks_03', 5.2, '#d9bf94', .5, 1.2, 1.4, .93, tint=True, coord='M', grime=('#6e5230', 1.1, .6), drip=.5, stain=('#a88858', 11, .5)),
        mud=lambda: mat('clay_plaster', 4.4, None, .35, 1.35, 1.3, .95, tint=True, coord='M', pal=['#d9bd90', '#cdaa78', '#e2caa0', '#c6a070', '#dcc49a', '#d2b486'], grime=('#5f4527', 1.0, .75), drip=.6, blotch=('#a5814f', 1.9, .5), stain=('#94703f', 6, .45)),
        slab=lambda: mat('marble_01', 2.6, '#cdb892', .4, 1.35, .7, .55, tint=True, grime=('#5a4527', .10, .8), stain=('#a08658', 3.4, .7), blotch=('#bda06c', 1.2, .5), coat=.04),
        red=lambda: mat('marble_01', 2.6, '#a8644c', .5, 1.4, .7, .5, tint=True, grime=('#4a2f22', .10, .7), stain=('#8a5a44', 2.4, .6), coat=.06),
        straw=lambda: mat('reed_roof_04', 1.4, '#c9a45e', .6, 1.3, 1.4, .9, tint=True), rope=lambda: M('#8a6a3c', rough=.95, bump=.6, bscale=30, key='ropeT'))[kind]()


def blob(P, n=7):
    """A smooth closed outline through the points P."""
    P = np.asarray(P, float); m = len(P); o = []
    for i in range(m):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]
        for t in np.arange(n) / n: o.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return o


LEGS = [(-.46, .5, -.30, .5, -.26, .30, -.34, .16, -.22, .0, -.42, .0, -.46, .14, -.42, .30), (.02, .5, .20, .5, .18, .28, .10, .10, .20, 0, .0, 0, -.02, .14, .04, .30), (-.74, .6, -.50, .6, -.48, .34, -.64, .18, -.56, .03, -.50, 0, -.74, 0, -.78, .14, -.66, .36), (.22, .5, .44, .5, .46, .26, .56, .08, .68, 0, .46, 0, .36, .12, .28, .30)]
CR, GO, BR, TQ, INK_ = '#efe4c8', '#d9a13c', '#a8682c', '#4fa39a', '#16264a'
BEAST = dict(
    lion=[(CR, q) for q in LEGS[:2]] + [(CR, (-.70, .62, -.55, .74, -.25, .75, .10, .74, .35, .78, .50, .66, .46, .46, .25, .38, -.10, .36, -.40, .40, -.62, .46))] + [(CR, q) for q in LEGS[2:]] + [(CR, (-.70, .70, -.86, .70, -.97, .52, -.94, .28, -.90, .28, -.91, .50, -.84, .62, -.70, .62)), (GO, (-.98, .32, -.92, .36, -.86, .28, -.90, .14, -.97, .20)), (GO, (.12, .78, .28, .98, .50, 1.04, .68, .92, .66, .70, .54, .48, .34, .36, .18, .44, .10, .60)), (BR, (.20, .74, .34, .90, .50, .94, .58, .84, .54, .66, .40, .52, .26, .54)), (CR, (.50, .98, .64, 1.00, .82, .90, .95, .82, .93, .74, .80, .73, .90, .67, .82, .61, .62, .62, .50, .76)), (INK_, (.70, .90, .75, .91, .76, .87, .71, .86))],
    bull=[(GO, q) for q in LEGS[:2]] + [(GO, (-.66, .60, -.52, .80, -.2, .80, .10, .82, .36, .98, .56, .92, .52, .62, .30, .44, -.1, .40, -.45, .42))] + [(GO, q) for q in LEGS[2:]] + [(GO, (-.66, .72, -.80, .66, -.84, .30, -.80, .10, -.76, .30, -.74, .58, -.64, .62)), (TQ, (-.84, .14, -.78, .16, -.74, .04, -.80, -.02, -.86, .04)), (TQ, (-.40, .82, -.1, .84, .16, .86, .36, 1.0, .30, .90, .1, .78, -.2, .76)), (GO, (.44, 1.0, .58, 1.08, .72, 1.02, .86, .82, .82, .72, .68, .74, .52, .80)), (CR, (.62, 1.06, .70, 1.22, .86, 1.28, .80, 1.18, .72, 1.02)), (INK_, (.66, .96, .71, .97, .72, .93, .67, .92))],
    dragon=[(CR, q) for q in LEGS[:2]] + [(CR, (-.60, .58, -.44, .70, -.1, .68, .16, .74, .36, .92, .48, 1.16, .60, 1.28, .84, 1.24, .96, 1.18, .94, 1.12, .70, 1.12, .62, 1.02, .52, .74, .40, .54, .1, .44, -.35, .42))] + [(CR, q) for q in LEGS[2:]] + [(CR, (-.58, .66, -.78, .78, -.88, 1.04, -.80, 1.20, -.76, 1.16, -.80, 1.02, -.70, .84, -.54, .72)), (GO, (.58, 1.26, .52, 1.44, .58, 1.46, .66, 1.28)), (GO, (.36, .92, .46, 1.16, .54, 1.24, .50, 1.10, .42, .88)), (INK_, (.72, 1.21, .77, 1.22, .78, 1.18, .73, 1.17))])


def beast(d, h, kind, cx, by, s, flip=1):
    for c, q in BEAST[kind]: P = [(cx + flip * x * s, by - y * s) for x, y in blob(np.reshape(q, (-1, 2)))]; d.polygon(P, fill=c); h.polygon(P, fill=255 if c != INK_ else 60)


def rosette(d, h, x, y, r, n=12):
    for k in range(n): a = k * TAU / n; q = r * .30; X, Y = x + math.cos(a) * r * .68, y + math.sin(a) * r * .68; d.ellipse([X - q, Y - q, X + q, Y + q], fill=CR); d.polygon([(x, y), (X - math.sin(a) * q * .8, Y + math.cos(a) * q * .8), (X + math.sin(a) * q * .8, Y - math.cos(a) * q * .8)], fill=CR); h.ellipse([X - q, Y - q, X + q, Y + q], fill=170)
    d.ellipse([x - r * .30, y - r * .30, x + r * .30, y + r * .30], fill=GO); h.ellipse([x - r * .3, y - r * .3, x + r * .3, y + r * .3], fill=230)


def glaze(key, W, H, draw, px=110, tones=('#1b4f9b', '#215aa8', '#17458c', '#2a68b2', '#1f6a9f', '#143a78'), relief=.06):
    """Glazed bricks, W by H metres and repeating; the beasts stand out from the wall. draw(d, h, w, hh, m): colour, height, size in pixels, pixels to the metre."""
    import zlib
    k = f'glaze{zlib.crc32(repr((key, W, H, px, tones)).encode()):08x}'; p = os.path.join(lib.CACHE, 'pic', k + '.png'); q = os.path.join(lib.CACHE, 'pic', k + 'h.png'); w, h = int(W * px), int(H * px)
    if not os.path.exists(q):
        r = np.random.default_rng(5); im = Image.new('RGB', (w, h)); hh = Image.new('L', (w, h), 0); d, e = ImageDraw.Draw(im), ImageDraw.Draw(hh); im.paste(tones[0], (0, 0, w, h)); draw(d, e, w, h, px); a = np.asarray(im).astype(np.float32); nx, ny = round(W / .33), round(H / .11); T = [tuple(int(t[i:i + 2], 16) for i in (1, 3, 5)) for t in tones]; gx, gy = np.arange(w) / w * nx, np.arange(h) / h * ny
        J = gy.astype(int); hg = np.asarray(hh).astype(np.float32); blue = (np.abs(a - np.array(T[0])).sum(-1) < 6); I = np.stack([((gx + .5 * (j % 2)) % nx).astype(int) for j in range(ny)])[J]; t = r.integers(0, len(T), (ny, nx))[J[:, None], I]; kk = r.normal(1, .10, (ny, nx))[J[:, None], I][..., None]; a = np.where(blue[..., None], np.array(T, np.float32)[t], a) * kk; fx = np.stack([((gx + .5 * (j % 2)) % 1) for j in range(ny)])[J]; fy = (gy % 1)[:, None]; jt = (fx * .33 * px < 1.0) | (fy * .11 * px < 1.0); a = np.where(jt[..., None], a * .62 + 8, a); ch = r.random((ny, nx))[J[:, None], I] < .03; a = np.where(ch[..., None] & ~jt[..., None], a * .45 + np.array([150, 118, 78]) * .5, a)
        import cv2
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p); hg = cv2.GaussianBlur(hg, (0, 0), px * .012) * .8 + np.where(jt, 0, 34); Image.fromarray(np.clip(hg, 0, 255).astype(np.uint8)).save(q)
    n_ = 'glz' + k
    if n_ in lib._mats: return lib._mats[n_]
    m = bpy.data.materials.new('glaze'); lib._mats[n_] = m; nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links; bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); u = N.new('ShaderNodeUVMap'); u.uv_map = 'M'; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / W, 1 / H, 1); L.new(u.outputs[0], mp.inputs[0]); i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p, check_existing=True); j = N.new('ShaderNodeTexImage'); j.image = bpy.data.images.load(q, check_existing=True); j.image.colorspace_settings.name = 'Non-Color'; [L.new(mp.outputs[0], t.inputs[0]) for t in (i, j)]; b = N.new('ShaderNodeBump'); b.inputs['Distance'].default_value = relief; L.new(j.outputs[0], b.inputs['Height']); L.new(b.outputs[0], bs.inputs['Normal'])
    g = N.new('ShaderNodeTexCoord'); z = N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = .5; z.inputs['Detail'].default_value = 8; L.new(g.outputs['Object'], z.inputs['Vector']); r = N.new('ShaderNodeMapRange'); L.new(z.outputs[0], r.inputs[0]); r.inputs[1].default_value = .42; r.inputs[2].default_value = .62; r.inputs[3].default_value = .16; r.inputs[4].default_value = .62; L.new(r.outputs[0], bs.inputs['Roughness']); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; f = N.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; f.inputs[1].default_value = .8; L.new(r.outputs[0], f.inputs[0]); L.new(f.outputs[0], x.inputs[0]); L.new(i.outputs[0], x.inputs[6]); x.inputs[7].default_value = rgb('#cbb089'); L.new(x.outputs[2], bs.inputs['Base Color']); bs.inputs['Coat Weight'].default_value = .25; return m


def bands(d, h, w, m, z0, z1, H):
    """A row of rosettes between lines of yellow, white and blue, from z0 to z1 metres up."""
    y = lambda z: (H - z) * m
    d.rectangle([0, y(z1), w, y(z0)], fill='#123a72'); [d.rectangle([0, y(z + .10), w, y(z)], fill=c) for z, c in ((z0, GO), (z0 + .10, CR), (z1 - .2, CR), (z1 - .1, GO))]; r = (z1 - z0 - .5) / 2 * m; n = max(1, round(w / (r * 2.5))); [rosette(d, h, (i + .5) * w / n, (y(z0) + y(z1)) / 2, r) for i in range(n)]


def way_(d, h, w, hh, m):
    H = hh / m; bands(d, h, w, m, .15, 1.0, H); bands(d, h, w, m, H - .95, H - .1, H); n = round(w / m / 5.2); [beast(d, h, 'lion', (i + .5) * w / n, (H - 1.32) * m, 1.32 * m) for i in range(n)]


def gate_(d, h, w, hh, m):
    H = hh / m; bands(d, h, w, m, .1, .95, H); R = 6; q = (H - 2.1) / R
    for j in range(R): z = 1.1 + j * q; n = round(w / m / 2.7); [beast(d, h, 'bull' if j % 2 else 'dragon', (i + .5) * w / n, (H - z - .22) * m, (.98 if j % 2 else .92) * m) for i in range(n)]
    bands(d, h, w, m, H - .95, H - .1, H)


def plain_(d, h, w, hh, m): H = hh / m; bands(d, h, w, m, H - .95, H - .1, H)


def merlons(b, L, z, m, step=2.1, y=0, s=1.0, d=.55):
    """The stepped battlement of the river cities."""
    n = max(1, int(L / (step * s)))
    for i in range(n): x = -L / 2 + (i + .5) * L / n; [b.box(x, y, z + k * .42 * s, (1.46 - k * .48) * s, d, .42 * s, m, bev=.02) for k in range(3)]


def fort(b, w, d, h, m, top=None, rib=0, over=.28, s=1.0, base=None, trim=None):
    """A tower or a stretch of wall: a mass that leans in a little, ribbed, with a walk and battlements all round."""
    t = top or m; b.box(0, 0, 0, w, d, h, m, bev=.03)
    if base: b.box(0, 0, 0, w + .5, d + .5, base, trim or m, bev=.04)
    for q, L, o in ((0, w, d / 2), (1, d, w / 2), (2, w, d / 2), (3, d, w / 2)):
        with b.at(0, 0, 0, q * math.pi / 2):
            if rib: n = max(1, int(L / rib)); [b.box(-L / 2 + (i + .5) * L / n, -o - .07, (base or 0), L / n * .46, .16, h - .9 - (base or 0), m, bev=.02) for i in range(n)]
            b.box(0, -o - over / 2 + .05, h - .55, L + over * 2, over, .34, t, bev=.03); b.box(0, -o - over / 2 + .05, h - .21, L + over * 2, over, .5, t, bev=.02); merlons(b, L + over * 1.4, h + .28, t, y=-o - .02, s=s)
    return b


def rampart(P, h, d, m, every=20, tw=6.5, th=1.32, z=0, rib=2.6, top=None):
    """A city wall from point to point, with its towers."""
    for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]):
        L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0); n = max(1, round(L / every)); b = Build(int(L)); fort(b, L, d, h, m, top, rib); put_(b.done('wall')[0], (x0 + x1) / 2, (y0 + y1) / 2, z, a); b = Build(3); fort(b, tw, d + 2.4, h * th, m, top, rib * .8); me, _ = b.done('tower'); [put_(me, x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i + .5) / n, z, a) for i in range(n)]


def reedboat(L=7.0, w=1.5, sail=False):
    """A boat of bound reeds, its ends curled over like horns."""
    def make():
        s = clay('straw'); rp = clay('rope'); up = lambda t: .16 + 2.3 * abs(t) ** 3.4; wd = lambda t: w * max(.06, 1 - abs(t) ** 2.6)
        for k in range(15):
            a = math.pi * (k / 14 - .5) * 1.06; P = []
            for t in np.linspace(-1, 1, 27): P.append((t * L / 2, math.sin(a) * wd(t) / 2, up(t) + (1 - math.cos(a)) * wd(t) * .40))
            for e in (1,): c = P[-1]; P += [(c[0] - .10 * L * (1 - math.cos(q)) * .5, c[1], c[2] + .10 * L * math.sin(q) * .6) for q in np.linspace(.5, 3.6, 8)]
            c = P[0]; P = [(c[0] + .10 * L * (1 - math.cos(q)) * .5, c[1], c[2] + .10 * L * math.sin(q) * .6) for q in np.linspace(3.6, .5, 8)] + P; tube(P, .105, s, 4)
        for t in np.linspace(-.93, .93, 13): tube([(t * L / 2, math.sin(a) * (wd(t) / 2 + .11), up(t) + (1 - math.cos(a)) * wd(t) * .40 - math.cos(a) * .10 + .02) for a in np.linspace(-1.72, 1.72, 13)], .030, rp, 3)
        rbox((0, 0, .34), (L * .42, w * .62, .05), stuff('wood'), .01)
        if sail: tube([(-.2, 0, .2), (-.2, 0, 4.6)], .06, stuff('wood'), 3); tube([(-.2, -1.7, 4.3), (-.2, 1.7, 4.3)], .045, stuff('wood'), 3)
    return real.bake(make)[0]


def tier(x, y, z, w, d, h, bay=4.6, m='brick', lamps_=False):
    """One storey of the gardens: a vaulted arcade with a planted terrace on its back."""
    b = Build(int(z * 7 + w)); m = clay(m); t = clay('pale'); dk = stuff('ashlar') if lib.NIGHT else clay('brick'); n = max(2, round(w / bay)); B = w / n; H = h * .74
    for q, L, o in ((0, w, d / 2), (1, d, w / 2), (3, d, w / 2)):
        with b.at(0, 0, -h, q * math.pi / 2):
            with b.at(0, -o, 0): k = max(1, round(L / bay)); c = L / k; b.wall(L, h, m, [(-L / 2 + (i + .5) * c, c * .60, .0, H, True, 2.6, dk) for i in range(k)], 2.6); [b.box(-L / 2 + i * c, -.16, 0, .95, .36, h, m, bev=.03) for i in range(k + 1)]; b.box(0, -.16, h - .62, L + .5, .5, .22, t, bev=.02); b.box(0, -.24, h - .40, L + .7, .7, .40, t, bev=.03); b.box(0, .02, h, L + .5, .34, .55, m, bev=.03); b.box(0, .02, h + .55, L + .6, .46, .12, t, bev=.03)
    b.box(0, 0, -.3, w, d, .32, mat('brown_mud_leaves_01', 3, '#6a5136', .8, 1.2), bev=0); put_(b.done('tier')[0], x, y, z); r = random.Random(int(z)); f = Path_(np.array([[x - w / 2, y - d / 2], [x + w / 2, y - d / 2]], float)); hanging(f, int(w / 3.4), int(z) + 3, (1.2, h * .8), z=z + .5, bloom=('#c23a5a', '#e8708c') if int(z) % 2 else ('#e8a03a', '#f4cf6a'))
    if lib.NIGHT: [lib.point((x - w / 2 + (i + .5) * B, y - d / 2 + 1.3, z - h * .55), 330, '#ffa04e', .3) for i in range(n)]; [lib.point((x - w / 2 + (i + .5) * w / 5, y - d / 2 + 1.4, z + 1.7), 420, '#ffb45e', .25) for i in range(5)]
    return f


# ---------------------------------------------------------------- Babylon
@place.place('babylon', view=View((0, 0, 2.7), .22, 3.0), sky=dict(turn=120, az=122, el=36, col='#fff0d2'), night=dict(moon=(.60, .16, .052), river=(-26, -.12, .22), sun=.60))
def babylon(V, night):
    r = random.Random(4); br, pale, slab, red = (clay(k) for k in ('brick', 'pale', 'slab', 'red')); gold = stuff('gold'); wood = stuff('wood'); G = glaze('gate', 8.1, 14.5, gate_); W = glaze('way', 10.4, 3.6, way_); PL = glaze('plain', 3.3, 3.3, plain_); g = math.radians; Q = -15.6
    pal = real.sk('royalpalm')[0]; dp = real.sk('palm')[0]; can = real.sk('canary')[0]; s1, s2, s3 = phu('searsia_burchellii'), phu('searsia_lucida'), phu('tree_small_02'); cy = real.sk('cipres')[0]
    # the river, its far bank with palms and houses, and the boats
    o = obj('river', mesh([(-900, -10, -2.7), (Q + .4, -10, -2.7), (Q + .4, 1400, -2.7), (-900, 1400, -2.7)], [(0, 1, 2, 3)]), pool_water('#3a9c9a', '#0f5a72', .11, 2.6, (1.5, .55, 1))); b = Build(2); b.box(-560, 420, -3.4, 830, 640, 2.1, mat('coast_sand_01', 6, '#b99a66', .7, 1.2)); b.box(300, 700, -3.4, 640, 1300, 3.2, mat('coast_sand_01', 6, '#b99a66', .7, 1.2)); put_(b.done('banks')[0])
    [put_(pal if i % 3 else can, -148 - r.random() ** 2 * 160, 104 + i * 3.4 + r.uniform(-3, 3), -1.4, i, (r.uniform(10, 16) if i % 3 else r.uniform(5, 7)), name='tree') for i in range(84)]
    H = []
    for i in range(9):
        b = Build(i); q = random.Random(i); w_, d_ = q.uniform(8, 13), q.uniform(7, 10); mud = clay('mud'); block(b, 0, 0, 0, w_, d_, q.choice((1, 2, 2)), q, 'flat', 'plain', wall_=mud, quoin=False, night=night, door=1, foot=2); block(b, w_ * .62, 1.2, 0, w_ * .55, d_ * .8, q.choice((1, 1, 3)), q, 'flat', 'plain', wall_=mud, quoin=False, night=night, foot=2)
        for x_, y_, ww, dd, zz in ((0, 0, w_, d_, 0),): pass
        awning(b, q.uniform(-2, 2), -d_ / 2, 2.8, 3.4, 2.0, q); H.append(b.done('mudhouse')[0])
    for i in range(120): x, y = -160 - r.random() * 200, 120 + r.random() * 330; put_(H[i % 9], x, y, -1.35, r.choice((0, .1, -.12, 1.57, .3)), r.uniform(.85, 1.15))
    for i in range(170):                                          # the town behind its walls, left and right of the Way
        x = r.uniform(-60, 150); y = r.uniform(190, 420)
        if abs(x) < 12 or (-160 < x < -26 and y > 330): continue
        put_(H[i % 9], x, y, 0, r.choice((0, .1, -.12, 1.57, .3)), r.uniform(.9, 1.25))
    # the tower of seven stages, with the blue house on its top
    T = mat('white_sandstone_bricks_03', 9, '#cba873', .6, 1.3, 1.5, .93, tint=True, coord='M', grime=('#6a4d2a', 2.4, .6), drip=.5, stain=('#9a7442', 26, .55)); b = Build(9); z = 0; bl = glaze('tower', 3.3, 3.3, plain_, tones=('#1f56a4', '#2a66b4', '#184a92', '#3175bd'))
    for i, (w_, h_) in enumerate(((90, 26), (76, 16), (62, 9), (52, 8), (42, 8), (32, 7))):
        with b.at(0, 0, z): b.box(0, 0, 0, w_, w_, h_, T, bev=.1, taper=.985); b.box(0, 0, h_ - .2, w_ + .9, w_ + .9, .9, T, bev=.1); [[b.box(-w_ / 2 + (j + .5) * w_ / int(w_ / 4), s * (w_ / 2 + .2), 0, 2.0, 1.2, h_ - .4, T, bev=.05) for j in range(int(w_ / 4))] for s in (-1,)]; [[b.box(s * (w_ / 2 + .2), -w_ / 2 + (j + .5) * w_ / int(w_ / 4), 0, 1.2, 2.0, h_ - .4, T, bev=.05) for j in range(int(w_ / 4))] for s in (1, -1)]
        z += h_
    with b.at(0, 0, z): fort(b, 22, 19, 13, bl, None, 3.2, s=1.3, base=1.4, trim=T); b.box(0, -9.7, 0, 5, .5, 8, stuff('lit') if night else stuff('dark')); b.box(0, -9.9, 8, 6.4, .8, .8, gold)
    for k in range(150): b.box(0, -45 - 48 + k * .32 * 1.0, 0, 9, .34, .27 * (k + 1), T) if k < 150 else None
    for s in (-1, 1): [b.box(s * (43 - k * .29), -45.0 - 2.6, 0, .31, 5.2, .18 * (k + 1) if .18 * (k + 1) < 26 else 26, T) for k in range(144)]
    for k in range(120): b.box(0, -45 + 4.6 + k * .30, 26, 8, .32, .30 * (k + 1) * .82, T) if 26 + .30 * k * .82 < 58 else None
    put_(b.done('ziggurat')[0], -104, 452, 0, .16); zx, zy = -104, 452
    if night:
        for z_, y_, e in ((78, -14, 24000), (62, -30, 16000), (44, -42, 16000), (28, -52, 20000)): [lib.point((zx + u, zy + y_, z_), e * .45, '#ffab5e', 1.2) for u in (-22, 0, 22)]
        lib.point((zx, zy - 14, 84), 24000, '#ffb964', 1)
    # the river wall and its towers, the canal wharf
    rampart([(-25, 104), (-30, 232), (-44, 420)], 9.5, 3.2, pale, 22, 7, 1.34); b = Build(4); b.box(Q - .55, 200, -4.4, 1.1, 420, 4.4, br, bev=.05); b.box(Q - .55, 200, -.30, 1.5, 420, .30, slab, bev=.03); put_(b.done('quay')[0]); b = Build(5); [b.box(Q - 1.5 - i * .55, 21.6, -3.2, .56, 5.4, 2.95 - i * .34, slab, bev=.02) for i in range(8)]; put_(b.done('steps')[0])
    # the gate of Ishtar: the lower gate and the great one behind it
    def gate(y, tw, td, th, x, aw, ah, ch, mt):
        b = Build(7); hh = th
        for s in (-1, 1):
            with b.at(s * x, y, 0): fort(b, tw, td, hh, mt, PL, 0, s=1.0, base=.7, trim=slab)
        w = 2 * x - tw; b_ = 1.2
        with b.at(0, y - td * .18, 0): b.wall(w + .2, ch, mt, [(0, aw, 0, ah, True, td * .8, None)], td * .8); b.box(0, td * .4, ch, w, td * .8, .5, PL, bev=.02); merlons(b, w, ch + .5, PL, y=.2)
        for k in range(13): a0 = math.pi * k / 12; q = aw / 2 + .32; b.box(-math.cos(a0) * q, y - td * .18 - .08, ah - aw / 2 + math.sin(a0) * q - .2, .46, .16, .46, gold if k % 2 else slab, bev=.02)
        return put_(b.done('gate')[0])
    gate(80, 8.1, 7.0, 14.5, 9.2, 4.8, 9.2, 12.0, G); gate(99, 10.8, 10, 20.5, 12.4, 5.0, 10.4, 16.5, G); b = Build(8); b.box(0, 100, 0, 4.9, .3, 10.4, stuff('dark'));  b.box(-1.25, 92.4, 0, 2.3, .22, 7.6, wood, rz=0); put_(b.done('doors')[0])
    # the walls of the Way, with their lions, from the square to the gate
    for s in (-1, 1):
        b = Build(11)
        with b.at(s * 15.8, 66.4, 0): fort(b, 4.4, 21.0, 7.4, br, br, 0, base=.5, trim=slab); [b.box(-s * (2.28), 0, .55, .10, 21.0, 3.6, W, bev=0)]
        with b.at(s * 15.8, 55.6, 0): fort(b, 6.2, 5.2, 9.0, br, br, 1.3, base=.7, trim=slab)
        put_(b.done('way')[0])
    # the square: the great slabs of the Way, a border of red stone, a star of eight points
    paving(Q, 40, 6, 53.4, 0, 1.05, slab, 3, red, keep=lambda x, y: math.hypot(x, y - 20) > 4.4 and not (17.4 < x < 27 and 32.6 < y < 41.4)); paving(-13.4, 13.4, 53.4, 104, 0, 1.05, slab, 5, red); mosaic(0, 20, 4.4, 'star', cols=('#efe0bd', '#1f56a4', '#d9a13c', '#a8482e', '#22305a', '#3a8f9a')); b = Build(3); [b.box(s * 5.4, 40, .002, .5, 54, .012, red) for s in (-1, 1)]; put_(b.done('floor')[0], name='floor')
    # the gardens that hang: five storeys of vaults, each with its trees, and water led down from the top
    fs = []; GX = 62
    for i in range(5): w_ = 74 - i * 10; y_ = 118 + i * 10.5; fs.append((tier(GX + i * 1.2, y_, 5.0 * (i + 1), w_, 26, 5.0), y_ - 13, GX + i * 1.2, w_, 5.0 * (i + 1)))
    for i, (f, y0, x0, w_, z_) in enumerate(fs):
        for k in range(int(w_ / 3.1)):
            x = x0 - w_ / 2 + 1.5 + (w_ - 3) * r.random(); y = y0 + r.uniform(1.6, 5.4); me, h = r.choice(((s1, 4.2), (s2, 3.6), (s3, 5.0), (pal, 7.6), (cy, 6.4), (can, 3.2), (s1, 3.6), (s3, 4.4))); (put_(me, x, y, z_ - .1, k, h * r.uniform(.75, 1.25), name='tree') if abs(x - 47) > 2.4 else None)
        [put_(r.choice((s2, s1)), x0 - w_ / 2 + 1 + (w_ - 2) * r.random(), y0 + r.uniform(.7, 1.8), z_ - .2, k, r.uniform(1.1, 2.2), name='bush') for k in range(int(w_ / 1.7))]
    top = fs[-1]; [put_(me, top[2] + u, top[1] + 9 + abs(u) * .1, top[4] - .1, i, h, name='tree') for i, (me, u, h) in enumerate(((s3, -12, 7), (pal, -7, 11), (s1, -1, 6.4), (pal, 5, 12), (s3, 10, 7.4), (pal, 14, 9)))]
    for i in range(5): z1 = 5.0 * (5 - i); y1 = 118 + (4 - i) * 10.5 - 13; waterfall((47, y1 + .2, z1 + .5), (47, y1 - 1.6, z1 - 4.7), 3.4 + i * .5, seed=i, full=2.2)
    b = Build(6); b.box(50, 100.5, -.4, 66, 8, .5, pool_water('#38a6a4', '#157a86', .1, 1.4)); put_(b.done('pool')[0], name='pool'); b = Build(6); b.box(50, 96.3, 0, 68, .7, .8, pale, bev=.05); put_(b.done('rim')[0])
    (lib.point((47, 100, 6), 2600, '#6fd0d8', 2) if night else None)
    # the garden wall on the right with its door, and the palms before it
    rampart([(19.2, 57), (72, 60)], 5.4, 1.8, br, 13, 4.4, 1.26); [put_(pal, x, y, 0, i, h, name='tree') for i, (x, y, h) in enumerate(((22, 62, 14), (29, 64, 11.5), (37, 63, 15), (44, 66, 12), (52, 64, 14), (-19.0, 60, 12), (-19.4, 70, 10), (-20, 86, 13), (24, 72, 16), (33, 76, 13), (57, 72, 15)))]
    # a pond with a reed-edged bank, for the watering of the gardens
    b = Build(2); b.box(22.2, 37, -.62, 9.4, 8.6, .5, pool_water('#3aa09c', '#176c7a', .07, .9)); put_(b.done('pool')[0], name='pool'); b = Build(2); [b.box(22.2 + a, 37 + c, -.7, w_, d_, 1.05, pale, bev=.04) for a, c, w_, d_ in ((0, -4.5, 10.2, .6), (0, 4.5, 10.2, .6), (-4.8, 0, .6, 8.6), (4.8, 0, .6, 8.6))]; put_(b.done('rim')[0])
    lotus_ = real.sk('lotus')[0]; [put_(lotus_, x, y, -.15, i, 1.5, name='flower') for i, (x, y) in enumerate(((19.4, 39.2), (24.4, 38.6), (22.4, 40.0)))]
    # the water-lifter: a pole on two posts, a bucket and a stone
    b = Build(1); [b.box(17.0, 34.4 + s * .45, 0, .16, .16, 2.3, wood, bev=.02) for s in (-1, 1)]; b.box(17.0, 34.4, 2.22, .14, 1.2, .14, wood, bev=.02); put_(b.done('lift')[0]); tube([(14.9, 34.4, 1.6), (17.0, 34.4, 2.42), (20.4, 34.9, 3.7)], [.075, .07, .045], wood, 3); tube([(20.4, 34.9, 3.7), (20.4, 34.9, .7)], .014, clay('rope'), 2); lathe([(.02, 0), (.20, .05), (.24, .34), (.22, .34), (.02, .1)], clay('straw'), (20.4, 34.9, .38), 16); sphere((14.9, 34.4, 1.42), .24, stuff('rubble'))
    # palms in their beds; benches in the shade; jars
    def bed(x, y, h, s=1.0, me=pal):
        b = Build(1); [b.box(x + a, y + c, 0, w_, d_, .42, pale, bev=.03) for a, c, w_, d_ in ((0, -.95 * s, 2.2 * s, .3), (0, .95 * s, 2.2 * s, .3), (-.95 * s, 0, .3, 1.6 * s), (.95 * s, 0, .3, 1.6 * s))]; b.box(x, y, 0, 1.7 * s, 1.7 * s, .30, mat('brown_mud_leaves_01', 2, '#6a5136', .8, 1.2)); put_(b.done('bed')[0]); put_(me, x, y, .2, x, h, name='tree'); [put_(s2, x + .5 * math.cos(a), y + .5 * math.sin(a), .25, a, .7, name='bush') for a in (0, 2, 4)]
    bed(-9.0, 34.0, 9.2); bed(9.0, 34.0, 9.6); bed(-10.6, 44.5, 11); bed(10.6, 44.5, 11); bed(14.6, 22.2, 7.6); [bench(x, y, 0, 2.2, 0, slab) for x, y in ((-9.0, 32.2), (9.0, 32.2))]; [brazier(s * 6.4, 38.6, 0, 1.0, 1.0, 'tripod', 70) for s in (-1, 1)]; [brazier(s * 6.9, 52.2, 0, 1.15, 1.2, 'tripod', 120) for s in (-1, 1)]
    if night: [lib.point((s * 12.6, y, 3.4), 210, '#ff9f4a', .2) for s in (-1, 1) for y in (58, 66, 74)]; [lib.point((s * 5.0, 75.0, 5.0), 900, '#ffa552', .4) for s in (-1, 1)]; lib.point((0, 90, 8), 900, '#ffa552', .5); [lib.point((s * 12.4, 92.5, 9.0), 1500, '#ffa552', .5) for s in (-1, 1)]
    # the perfumer's stall
    awn = real.picture('awnbab', 800, 400, lambda d, w, h, im: [d.rectangle([i * w / 10, 0, (i + 1) * w / 10, h], fill=('#b8402f', '#ecdcb8')[i % 2]) for i in range(10)]); sx, sy = 11.8, 27.4; b = Build(1); [b.box(sx + a * 1.9, sy + c * .9, 0, .11, .11, 2.75 if c > 0 else 2.35, wood, bev=.02) for a in (-1, 1) for c in (-1, 1)]; b.box(sx, sy, 0, 3.0, .95, .86, clay('brick'), bev=.03); b.box(sx, sy, .86, 3.3, 1.2, .09, wood, bev=.02); [b.box(sx + a, sy + .82, .0, .5, .5, r.uniform(.4, .7), wood, bev=.02) for a in (-1.7, 1.7)]; put_(b.done('stall')[0])
    X, Y = np.meshgrid(np.linspace(-2.2, 2.2, 45), np.linspace(-1.25, 1.15, 16)); Z = 2.58 + Y * .17 - .10 * np.cos(X * 1.42) ** 2 * .9 - .03 * np.sin(X * 9 + Y); me = real.sheetmesh(X, Y, Z); uv = me.uv_layers.new(name='uv'); vi = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', vi); U = np.stack([(X + 2.2) / 4.4, (Y + 1.25) / 2.4], -1).reshape(-1, 2)[vi].astype(np.float32); uv.data.foreach_set('uv', U.reshape(-1)); obj('cloth', me, real.picmat(awn, .9, thin=.3), (sx, sy, 0))
    for i, (n_, u, v, h) in enumerate((('brass_vase_01', -1.2, .1, .36), ('brass_vase_03', -.82, -.12, .28), ('brass_pot_01', -.35, .12, .30), ('brass_vase_04', .1, -.1, .34), ('ceramic_vase_03', .5, .12, .34), ('ceramic_vase_01', .88, -.08, .26), ('brass_vase_02', 1.24, .1, .38))): put_(phu(n_), sx + u, sy + v, .95, i, h)
    [put_(phu('wicker_basket_01'), sx + u, sy + v, 0, i, .42) for i, (u, v) in enumerate(((-2.3, -.2), (2.2, -.5)))]; b = Build(4); [urn(b, mat('terracotta_floor_tiles', 2, c, .3, 1.1, .6, .8), .95, x, y, 0, k % 3) for k, (x, y, c) in enumerate(((sx + 2.5, sy + .5, '#b8784e'), (sx - 2.6, sy + .6, '#c08a5c'), (-9.6, 21.6, '#b8784e'), (-10.4, 22.4, '#a86a44'), (-10.5, 25.4, '#c08a5c')))]; put_(b.done('jars')[0])
    # the stone of the laws, black and rounded, written all over in wedges
    def wedges(d, w, h, im):
        q = random.Random(8); d.rectangle([0, 0, w, h], fill='#2b2724'); rows = 34
        for j in range(rows):
            y = h * (.30 + .68 * j / rows); x = w * .05; d.line([(w * .04, y), (w * .96, y)], fill='#403a35', width=int(h * .0016))
            while x < w * .94:
                k = q.random(); s = h * .0125; c = '#8d8276'
                if k < .45: d.polygon([(x, y - s * 1.3), (x + s * .75, y - s * 1.3), (x + s * .36, y - s * .7)], fill=c); d.line([(x + s * .36, y - s * .8), (x + s * .36, y - s * .15)], fill=c, width=max(1, int(s * .18)))
                elif k < .8: d.polygon([(x, y - s * 1.2), (x, y - s * .5), (x + s * .5, y - s * .85)], fill=c); d.line([(x + s * .4, y - s * .85), (x + s * 1.2, y - s * .85)], fill=c, width=max(1, int(s * .18)))
                else: d.polygon([(x + s * .5, y - s * 1.3), (x + s * .1, y - s * .8), (x + s * .5, y - s * .3), (x + s * .3, y - s * .8)], fill=c)
                x += s * q.uniform(.9, 1.5)
        c = '#6f665c'; d.ellipse([w * .06, h * .015, w * .94, h * .40], outline=c, width=int(w * .01)); d.polygon([(w * .30, h * .27), (w * .30, h * .14), (w * .36, h * .10), (w * .42, h * .14), (w * .42, h * .27)], fill=c); d.ellipse([w * .32, h * .06, w * .40, h * .10], fill=c); d.polygon([(w * .58, h * .27), (w * .56, h * .13), (w * .64, h * .09), (w * .72, h * .13), (w * .74, h * .27)], fill=c); d.ellipse([w * .60, h * .045, w * .69, h * .09], fill=c); d.line([(w * .42, h * .15), (w * .56, h * .16)], fill=c, width=int(w * .02))
    p = real.picture('laws', 700, 1500, wedges); m = real.picmat(p, .34); b = Build(1); out_ = [(-.42, 0), (.42, 0), (.40, 1.75)] + [(.40 * math.cos(a), 1.75 + .42 * math.sin(a)) for a in np.linspace(.2, math.pi - .2, 11)] + [(-.40, 1.75)]; b.poly(out_, .34, M('#24201d', rough=.32, coat=.3, bump=.2, bscale=30, key='basaltT'), 0, 0, 0); b.box(0, .17, -.36, 1.3, .9, .36, pale, bev=.04); lx, ly = -8.6, 26.6; put_(b.done('stele')[0], lx, ly, .36, .30, 1.12); v = [(-.40, 0), (.40, 0), (.385, 1.75), (.0, 2.14), (-.385, 1.75)]; me = mesh([(x_, -.012, z_) for x_, z_ in out_], [tuple(range(len(out_)))]); uv = me.uv_layers.new(name='uv'); [uv.data.__getitem__(i).__setattr__('uv', ((me.vertices[l.vertex_index].co.x + .42) / .84, me.vertices[l.vertex_index].co.z / 2.17)) for i, l in enumerate(me.loops)]; me.materials.append(m); put_(me, lx + .02 * math.sin(.3), ly - .02, .36, .30, 1.12)
    # the lion of black stone, the reader of stars and his table of clay, boats at the steps
    real.grey(real.sk('lion')[0], M('#34302c', rough=.5, coat=.12, bump=.3, bscale=12, col2='#4a443d', scale=2, key='basaltL')); b = Build(3); b.box(0, 0, 0, 1.7, 3.0, .9, pale, bev=.05); b.box(0, 0, .9, 1.9, 3.2, .16, slab, bev=.03); me, _ = b.done('plinth'); [(put_(me, s * 6.6, 47.6, 0), put_(real.sk('lion')[0], s * 6.6, 47.6, 1.06, 0, 1.9)) for s in (-1, 1)]
    b = Build(2); b.box(-5.4, 32.4, 0, 1.5, .8, .82, pale, bev=.04); b.box(-5.4, 32.4, .82, 1.75, 1.0, .08, slab, bev=.02); b.box(-5.4, 32.45, .92, .74, .10, .60, clay('mud'), bev=.05); b.box(-4.95, 32.2, .90, .22, .30, .04, clay('mud'), bev=.01); put_(b.done('tablets')[0])
    bt = reedboat(7.6, 1.55); [put_(bt, x, y, z, a, s) for x, y, z, a, s in ((-18.7, 24.2, -2.62, 1.50, 1.0), (-24.5, 41, -2.62, 1.2, 1.05), (-46, 78, -2.62, .5, 1.3), (-66, 116, -2.62, 1.9, 1.4), (-37, 60, -2.62, 2.6, 1.2))]; sl = reedboat(9.4, 1.9, True); lin = mat('rough_linen', 1.0, '#e9dcc0', .2, 1.0, .5, .95)
    for x, y, a, s in ((-31, 52, 1.05, 1.1), (-78, 150, .8, 1.5), (-58, 104, 1.3, 1.3)): put_(sl, x, y, -2.62, a, s); real.cloth(x - .2 * s * math.cos(a), y - .2 * s * math.sin(a), -2.62 + 4.28 * s, 3.2 * s, 3.0 * s, lin, a + math.pi / 2, .10, int(x) % 7)
    tube([(-16.2, 23.0, .32), (-17.2, 23.2, -.6), (-18.0, 22.4, -1.0)], .028, clay('rope'), 5); b = Build(1); [b.lathe([(.16, 0), (.13, .5), (.19, .56), (.19, .68), (.001, .74)], stuff('wood'), Q + .55, y, 0, 12) for y in (18.4, 23.0, 27.6)]; put_(b.done('posts')[0])
    [put_(s2, Q - 1.0, y, -1.0 - .1 * (i % 3), i, r.uniform(.6, 1.3), name='bush') for i, y in enumerate(np.arange(30, 110, 2.7))]
    for k in (('spawn', 0, 14.5, 'start'), ('exit', -13.4, 21.8, 'quay'), ('exit', 0, 50.0, 'gate'), ('exit', 17.2, 30.0, 'garden'), ('person', 8.4, 28.0, 'tapputi'), ('person', 14.6, 31.4, 'amytis'), ('person', -3.4, 30.6, 'kidinnu'), ('person', -7.0, 22.6, 'ninlil'), ('touch', lx, ly, 'laws'), ('touch', sx, sy, 'perfume'), ('touch', 17.0, 34.4, 'shaduf'), ('touch', -5.4, 32.4, 'startable'), ('touch', -9.2, 77, 'tiles'), ('touch', 13.4, 64, 'lions')): mark(k[0], k[1], k[2], 0, id=k[3])
    mark('sight', zx, zy - 45, 40, id='ziggurat'); mark('sight', 47, 104, 12, id='gardens'); return dict(start=(0, 14.6, 0))
