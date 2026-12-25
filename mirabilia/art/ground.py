"""Mirabilia: building on real ground. Points are picked on the scanned rock through the camera; terraces are cut into it and
walled; trees are set where they would grow."""
from lib import *
import lib, true, noise as nz
from arch import *
from build import *
from true import mat, tone
import real


def put_(me, x=0, y=0, z=0, rz=0, s=1.0, rx=0, ry=0, name='o'):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.matrix_world = Matrix(T(x, y, z, rz, s, rx, ry).tolist()); return o


def co(me): a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', a); return a.reshape(-1, 3).astype(np.float64)
def setco(me, a): me.vertices.foreach_set('co', a.astype(np.float32).reshape(-1)); me.update()


class Site:
    """The rocks of a scene as one ground to pick from, cut and plant."""
    def __init__(s): s.rocks = []; s.dg = None
    def rock(s, me, x, y, z, rz, k, squash=(1, 1, 1)):
        """A copy of a scanned rock, its corners already in the scene's own metres."""
        me = me.copy(); M_ = T(x, y, z, rz, (k * squash[0], k * squash[1], k * squash[2])); a = co(me); setco(me, a @ M_[:3, :3].T + M_[:3, 3]); o = obj('rock', me); s.rocks.append(o); s.dg = None; return o
    def _d(s):
        if s.dg is None: bpy.context.view_layer.update(); s.dg = bpy.context.evaluated_depsgraph_get(); s.dg.update()
        return s.dg
    def hit(s, p, d):
        """The first rock along a ray: (place, normal) or None."""
        d = Vector(d).normalized(); p = Vector(p)
        for _ in range(8):
            ok, q, n, i, o, m = bpy.context.scene.ray_cast(s._d(), p, d)
            if not ok: return None
            if o.name.startswith('rock'): return q, (n if n.dot(d) < 0 else -n)
            p = q + d * .05
        return None
    def pick(s, u, v):
        """What the camera sees at u, v (0..1 across, 0..1 down)."""
        c = bpy.context.scene.camera; f = c.data.view_frame(scene=bpy.context.scene); a, b, d = f[0], f[2], f[3] if False else f[1]; tr, br, bl, tl = f; w = tl + (tr - tl) * u + (bl - tl) * v; o = c.matrix_world.translation; dr = (c.matrix_world @ w - o)
        return s.hit(o, dr)
    def ground(s, x, y, z=2000): return s.hit((x, y, z), (0, 0, -1))
    def cut(s, x, y, z, w, d, rz=0, m=1.5):
        """Take the rock down to z inside a footprint; the new faces round it are bare hewn rock."""
        cs, sn = math.cos(-rz), math.sin(-rz); fresh = mat('rock_face_03', 9.0, '#b7a58a', own=.35, con=1.1, bump=1.2, rough=.95, coord='World')
        for o in s.rocks:
            me = o.data; a = co(me); X, Y = a[:, 0] - x, a[:, 1] - y; k = (np.abs(X * cs - Y * sn) < w / 2 + m) & (np.abs(X * sn + Y * cs) < d / 2 + m) & (a[:, 2] > z - .3)
            if not k.any(): continue
            hi = a[:, 2].copy(); a[k, 2] = z - .3; setco(me, a)
            if len(me.polygons) and len(me.loops) == 3 * len(me.polygons):
                v = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', v); v = v.reshape(-1, 3); kk = k[v]; mixed = kk.any(1) & ~kk.all(1) & (a[v, 2].max(1) > z + 1.2); i = me.materials.find(fresh.name)
                if i < 0: me.materials.append(fresh); i = len(me.materials) - 1
                mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi); mi[mixed] = i; me.polygons.foreach_set('material_index', mi); me.update()
        s.dg = None
    def carve(s, test, z):
        """Take the rock down to z wherever test(x, y) says so."""
        fresh = mat('rock_face_03', 9.0, '#b7a58a', own=.35, con=1.1, bump=1.2, rough=.95, coord='World')
        for o in s.rocks:
            me = o.data; a = co(me); k = a[:, 2] > z - .3; k[k] = test(a[k, 0], a[k, 1])
            if not k.any(): continue
            a[k, 2] = z - .3; setco(me, a); v = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', v); v = v.reshape(-1, 3); kk = k[v]; mixed = kk.any(1) & ~kk.all(1) & (a[v, 2].max(1) > z + 1.2); i = me.materials.find(fresh.name)
            if i < 0: me.materials.append(fresh); i = len(me.materials) - 1
            mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi); mi[mixed] = i; me.polygons.foreach_set('material_index', mi); me.update()
        s.dg = None
    def front(s, x0, x1, z, step=1.5, y0=-330):
        """How far off the rock's face stands along a stretch, at one height: (x, y) of what a level ray from the front meets."""
        X = np.arange(x0, x1 + step / 2, step); Y = []
        for x in X: h = s.hit((x, y0, z), (0, 1, 0)); Y.append(h[0].y if h else np.nan)
        Y = np.array(Y); ok = ~np.isnan(Y); return X, (np.interp(X, X[ok], Y[ok]) if ok.any() else Y * 0)


def terrace(site, x, y, z, w, d, rz=0, h=12, style='arch', wall='ashlar', rail=True, floor='floor', cut=True, back=True):
    """Level ground held up by a wall: arches, buttresses or plain, with a cornice and a balustrade. z is the floor."""
    if cut and site: site.cut(x, y, z, w, d, rz)
    b = Build(int(x * 7 + y * 3) % 999); m = stuff(wall); t = stuff('marble'); b.box(0, 0, -.25, w, d, .25, stuff(floor)); sides = [(0, w, d / 2), (1, d, w / 2), (3, d, w / 2)] + ([(2, w, d / 2)] if not back else [])
    for q, L, o in sides:
        with b.at(0, 0, -h - .25, q * math.pi / 2):
            with b.at(0, -o, 0):
                if style == 'arch' and L > 5:
                    n = max(1, int(L / 4.6)); B = L / n; H = min(h * .82, B * 1.9); z0 = h - H - 1.0; holes = [(-L / 2 + (i + .5) * B, B * .62, max(0, z0), H, True, 1.6, m if not lib.NIGHT else stuff('ashlar')) for i in range(n)]; b.wall(L, h, m, holes, 1.6); [b.box(-L / 2 + i * B, -.18, 0, .9, .36, h, m, bev=.04, taper=1) for i in range(n + 1)]
                elif style == 'butt': b.wall(L, h, m); n = max(1, int(L / 5)); [b.box(-L / 2 + (i + .5) * L / n, -.5, 0, 1.3, 1.2, h * .86, m, bev=.05, taper=.8) for i in range(n)]
                else: b.wall(L, h, m)
                b.box(0, -.05, h - .75, L + .5, .5, .28, t, bev=.03); b.box(0, -.12, h - .47, L + .8, .8, .24, t, bev=.03); b.box(0, 0, h - .23, L + .5, .6, .25, t, bev=.02)
                if rail: balusters(b, L, h, t)
    me, _ = b.done('terrace'); return put_(me, x, y, z, rz)


def balusters(b, L, z, m, h=.95, step=.42, y=.1):
    """A rail on turned balusters, with posts."""
    n = max(1, int(L / 3.4)); P = [(.06, 0), (.11, .02), (.11, .07), (.06, .12), (.10, .30), (.115, .40), (.07, .60), (.05, .70), (.09, .74), (.09, .80), (.06, .80)]
    b.box(0, y, z, L, .30, .12, m, bev=.02); b.box(0, y, z + h - .02, L + .1, .34, .13, m, bev=.03)
    for i in range(n + 1): b.box(-L / 2 + i * L / n, y, z, .38, .38, h + .12, m, bev=.03)
    for i in range(int(L / step)): b.lathe(P, m, -L / 2 + (i + .5) * L / int(L / step), y, z + .10, 8)


def flight(p, q, w, m=None, rise=.22, sidew=.5):
    """A stair from p down to q, with solid cheeks, going straight."""
    m = m or stuff('ashlar'); a, b_ = (Vector(p), Vector(q)) if p[2] > q[2] else (Vector(q), Vector(p)); d = a - b_; L = math.hypot(d.x, d.y); H = d.z; n = max(2, int(H / rise)); b = Build(1); rz = math.atan2(d.y, d.x) - math.pi / 2; b.r = random.Random(3)
    for i in range(n): b.box(0, (i + .5) * L / n, -3, w, L / n + .02, 3 + (i + 1) * H / n, m, bev=0)
    for s in (-1, 1): v = [(s * (w / 2 + sidew * q_), y_, z_) for q_ in (0, 1) for y_, z_ in ((0, -4), (L, H - 4), (L, H + .7), (0, .7))]; b.add(v, [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)], m); b.add(v, [(3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 2, 3)], m)
    me, _ = b.done('stair'); return put_(me, b_.x, b_.y, b_.z, rz)


def aqueduct(p, q, h=26, w=3.2, bay=7.0, two=True, m=None):
    """Two tiers of arches from p to q (the channel's level)."""
    m = m or stuff('ashlar'); a, c = Vector(p), Vector(q); d = c - a; L = math.hypot(d.x, d.y); n = max(2, int(L / bay)); B = L / n; b = Build(2); h2 = h * .34 if two else 0; h1 = h - h2
    for (z0, hh, k) in (((-h, h1, 1),) + (((-h2, h2, 2 if two else 1),) if two else ())):
        nn = n * k; Bb = L / nn; W = w * (1 if k == 1 else .72); r = Bb * .36; holes = [(-L / 2 + (i + .5) * Bb, r * 2, 0, hh - .22 * Bb - (.3 if k == 1 else .1), True, W) for i in range(nn)]
        with b.at(0, 0, z0):
            for s in (0, 1):
                with b.at(0, 0, 0, s * math.pi):
                    with b.at(0, -W / 2, 0): b.wall(L, hh, m, holes if s == 0 else holes[::-1], W * (1 if s == 0 else .02)); b.box(0, -.12, hh - .3, L, .3, .3, stuff('marble'), bev=.02); [b.box(o[0], -.06, max(0, o[3] - o[1] / 2) - .1, .1, .1, .1, m) for o in []]; [b.box(-L / 2 + i * Bb, -.12, 0, Bb * .20, .3, hh - .3, m, bev=.02) for i in range(nn + 1)]
            b.box(0, 0, hh - .02, L, W, .12, m)
    b.box(0, 0, 0, L, w * .8, .7, m, bev=.04); b.box(0, 0, .7, L, w * .95, .2, stuff('marble'), bev=.03); me, _ = b.done('aqueduct'); mid = (a + c) / 2; return put_(me, mid.x, mid.y, mid.z, math.atan2(d.y, d.x))


def rotunda(r=4, h=6.5, n=10, order='corinth', roof='dome', base=3, seed=0, mat_=None):
    """A round temple: a ring of columns, a cornice, a dome or a cone of tiles."""
    b = Build(seed); m = mat_ or stuff('marble'); g = stuff('gold'); D = h / 9.0; z = 0
    for i in range(base): b.lathe([(r + D * 1.4 + (base - i) * .42, 0), (r + D * 1.4 + (base - i) * .42, .30), (.01, .30)], m, 0, 0, z, 72, smooth=False); z += .30
    for i in range(n): a = (i + .5) * TAU / n; column(b, math.cos(a) * r, math.sin(a) * r, z, h, D / 2, m, order, None, None, seg=48)
    zz = z + h; R = r + D * .5; b.lathe([(r - D * .5, 0), (R, 0), (R, D * .28), (R + .05 * D, D * .28), (R + .05 * D, D * .56), (R + .12 * D, D * .62), (R + .12 * D, D * .8)], m, 0, 0, zz, 96, smooth=False); b.lathe([(R, D * .8), (R, D * 1.45)], stuff('blue'), 0, 0, zz, 96, smooth=False); b.lathe([(R, D * 1.45), (R + D * .2, D * 1.6), (R + D * .55, D * 1.68), (R + D * .55, D * 1.86), (R + D * .75, D * 2.06), (R + D * .75, D * 2.14), (.01, D * 2.14)], m, 0, 0, zz, 96, smooth=False); z2 = zz + D * 2.14
    [b.box(math.cos(a) * (R + D * .1), math.sin(a) * (R + D * .1), zz + D * 1.45, D * .16, D * .18, D * .16, m, rz=a) for a in np.arange(int(TAU * R / (D * .30))) * TAU / int(TAU * R / (D * .30))]; [palmette(b, math.cos(a) * (R + D * .6), math.sin(a) * (R + D * .6), z2, D * .55, m, a + math.pi / 2) for a in np.arange(24) * TAU / 24]
    if roof == 'dome': b.lathe([(R + D * .1, 0), (R + D * .1, D * .5), (R - D * .1, D * .5), (R - D * .1, D * .9), (R - D * .25, D * .9)], m, 0, 0, z2, 96, smooth=False); b.lathe([((R - D * .25) * math.cos(t), D * .9 + (R - D * .25) * .78 * math.sin(t)) for t in np.linspace(0, math.pi / 2 - .05, 16)], stuff('gold') if seed % 2 else stuff('bronze'), 0, 0, z2, 96); b.lathe([(D * .5, 0), (D * .6, D * .3), (D * .2, D * .6), (D * .3, D * 1.0), (.01, D * 1.7)], g, 0, 0, z2 + D * .9 + (R - D * .25) * .77, 20)
    else:
        rf = stuff('tile'); k = 40; H = R * .55; l = math.hypot(R + D * .5, H)
        for i in range(k): a = (i + .5) * TAU / k; e = np.array([-math.sin(a), math.cos(a), 0]); u = np.array([-math.cos(a) * (R + D * .5), -math.sin(a) * (R + D * .5), H]) / l; W = 2 * (R + D * .5) * math.tan(math.pi / k); o = np.array([math.cos(a) * (R + D * .5), math.sin(a) * (R + D * .5), z2 + .03]) - e * W / 2; b.slope(o, e, u, W, lambda q: l * .985 * (1 - abs(q / W * 2 - 1) * .0), rf, W * .98, .42)
        palmette(b, 0, 0, z2 + H * .97, D * 1.8, g)
    if lib.NIGHT: b.lights = [('w', (0, 0, z + h * .5))]
    b.lathe([(r * .28, 0), (r * .28, .3), (r * .22, .3), (r * .22, 1.2), (r * .28, 1.3), (.01, 1.3)], m, 0, 0, z, 32, smooth=False); return b.done('rotunda')


def white_water(kind='foam'):
    """Falling water: threads of foam, white where they break, blue-green where the water is still whole."""
    k = 'whitewater%s%d' % (kind, lib.NIGHT)
    if k in lib._mats: return lib._mats[k]
    m = bpy.data.materials.new(k); lib._mats[k] = m; nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); v = N.new('ShaderNodeVertexColor'); v.layer_name = 'Col'; d = N.new('ShaderNodeBsdfDiffuse'); t = N.new('ShaderNodeBsdfTranslucent'); a = N.new('ShaderNodeMixShader'); a.inputs[0].default_value = .5; tr = N.new('ShaderNodeBsdfTransparent'); b = N.new('ShaderNodeMixShader'); e = N.new('ShaderNodeEmission'); ad = N.new('ShaderNodeAddShader'); c = dict(foam=(.97, .985, 1.0, 1), body=(.70, .89, .95, 1), deep=(.28, .62, .72, 1))[kind]
    d.inputs[0].default_value = t.inputs[0].default_value = c; e.inputs[0].default_value = (c[0] * .62, c[1] * .86, c[2], 1); e.inputs[1].default_value = (.20 if kind == 'foam' else .10) * (.12 if lib.NIGHT else 1); L.new(d.outputs[0], a.inputs[1]); L.new(t.outputs[0], a.inputs[2]); L.new(a.outputs[0], ad.inputs[0]); L.new(e.outputs[0], ad.inputs[1]); L.new(v.outputs['Color'], b.inputs[0]); L.new(tr.outputs[0], b.inputs[1]); L.new(ad.outputs[0], b.inputs[2]); L.new(b.outputs[0], o.inputs[0]); return m


def pool_water(col='#2fa3ad', deep='#0f5f78', bump=.10, size=1.6, flow=(1, 1, 1), rough=.03):
    """Still or slow water: clear blue-green, with the sky in it."""
    k = 'poolwater' + repr((col, deep, bump, size, flow, lib.NIGHT))
    if k in lib._mats: return lib._mats[k]
    m = bpy.data.materials.new('pool'); lib._mats[k] = m; nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links; bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); g = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = tuple(q / size for q in flow); L.new(g.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 5; n.inputs['Roughness'].default_value = .55; n.inputs['Distortion'].default_value = .6; L.new(mp.outputs[0], n.inputs['Vector']); b = N.new('ShaderNodeBump'); b.inputs['Distance'].default_value = bump * size; L.new(n.outputs[0], b.inputs['Height']); L.new(b.outputs[0], bs.inputs['Normal'])
    big = N.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = .12; L.new(mp.outputs[0], big.inputs['Vector']); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; r = N.new('ShaderNodeMapRange'); L.new(big.outputs[0], r.inputs[0]); r.inputs[1].default_value = .38; r.inputs[2].default_value = .62; L.new(r.outputs[0], x.inputs[0]); x.inputs[6].default_value = rgb(deep); x.inputs[7].default_value = rgb(col); L.new(x.outputs[2], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = rough; bs.inputs['IOR'].default_value = 1.33; bs.inputs['Specular IOR Level'].default_value = .7
    L.new(x.outputs[2], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = .10 * (.1 if lib.NIGHT else 1); return m


def waterfall(top, foot, w, n=None, seed=0, out=(0, -1), spread=1.35, v0=2.2, thick=None, full=2.6):
    """Falling water as it is: thousands of threads let go at the lip, drawn out as they fall, gathering and parting.
    out is the way it leaves the rock; spread is how much wider it lands; foot may be nearer than a free fall would land."""
    rng = np.random.default_rng(seed + 11); a, c = np.array(top, float), np.array(foot, float); H = a[2] - c[2]; g = 9.8; tt = math.sqrt(2 * H / g); ox = np.array([out[0], out[1], 0.0]); ox /= np.linalg.norm(ox); sd = np.array([-ox[1], ox[0], 0]); K = 14; thick = thick or max(.035, w * .0065); n = int(full * w * (1 + spread) / 2 / (.26 * thick))
    mid = rng.uniform(-.46, .46, 16); wd = rng.uniform(.012, .07, 16); pr = rng.dirichlet(np.ones(16) * .9); pick = rng.choice(16, n, p=pr); u0 = np.where(rng.random(n) < .72, mid[pick] + rng.normal(0, 1, n) * wd[pick], rng.uniform(-.5, .5, n)); u0 = np.clip(u0, -.52, .52); T0 = rng.random(n) ** .9 * .98; Ln = rng.uniform(.04, .22, n) * (1 + .8 * (rng.random(n) < .2)); depth = rng.normal(0, .10, n) * w
    s = np.linspace(0, 1, K)[None]; t = np.clip(T0[:, None] + Ln[:, None] * s, 0, 1.0); z = a[2] - H * t; tm = np.sqrt(t) * tt; drop = v0 * tm; reach = np.linalg.norm((c - a)[:2]); drop = np.minimum(drop, reach) if reach > .1 else drop * 0; phase = rng.uniform(0, 100, n)[:, None]; wob = (nz.fbm((u0[:, None] * 6 + 0 * t), t * 5 + 3, phase * .02, 1.0, 3)) * .22 * t; lat = u0[:, None] * w * (1 + (spread - 1) * t ** 1.4) + wob * w; base = a + (c - a) * np.array([1, 1, 0]) * 0
    along = ((c - a)[:2] @ sd[:2]); P = np.zeros((n, K, 3)); P[:] = a; P += ox * (drop + depth[:, None] * (.4 + t))[..., None] + sd * (lat + along * t)[..., None]; P[..., 2] = z; W = thick * rng.uniform(.5, 1.6, n)[:, None] * np.sin(np.pi * np.clip(s * .96 + .02, 0, 1)) ** .6 * (1 + 1.4 * t); al = rng.uniform(.35, .95, n)[:, None] * (1 - .35 * t) * np.sin(np.pi * np.clip(s * .96 + .02, 0, 1)) ** .5
    B = Build(0); kind = rng.random(n)
    for kd, q0, q1, wk in (('deep', 0, .05, 2.2), ('body', .05, .30, 1.5), ('foam', .30, 1.01, 1.0)):
        i = np.where((kind >= q0) & (kind < q1))[0]; p, w_ = P[i], W[i] * wk; p = p - ox * (0.0 if kd == 'foam' else -.12 * thick * 6); v = np.stack([p - sd * w_[..., None], p + sd * w_[..., None]], 2).reshape(-1, 3); b = (np.arange(len(i))[:, None] * K + np.arange(K - 1)[None]).reshape(-1) * 2; f = np.stack([b, b + 1, b + 3, b + 2], -1); C = np.repeat(np.repeat((al[i] * (1 if kd == 'foam' else .8)).reshape(-1), 2)[:, None], 3, 1); B.add(v, f, white_water(kd), C, True)
    me, _ = B.done('waterfall'); return put_(me, name='waterfall')


def seat(site, x, y, z0=2000, sink=.15):
    h = site.ground(x, y, z0); return None if h is None else (h[0].x, h[0].y, h[0].z - sink, h[1].z)


def ring(cx, cy, r0, r1, z, h, a0, a1, wall='ashlar', rail=True, style='arch', seed=0):
    """A curved terrace: a floor between two circles, held by a wall on its outer side."""
    b = Build(seed); m = stuff(wall); t = stuff('marble'); n = max(8, int((a1 - a0) * r1 / 2.2)); A = np.linspace(a0, a1, n + 1); v = [(math.cos(a) * q, math.sin(a) * q, 0) for a in A for q in (r0, r1)]; b.add(v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], stuff('floor')); k = max(2, int((a1 - a0) * r1 / 5.2)); da = (a1 - a0) / k; L = 2 * r1 * math.sin(da / 2)
    for i in range(k):
        a = a0 + (i + .5) * da; q = r1 * math.cos(da / 2)
        with b.at(math.cos(a) * q, math.sin(a) * q, -h, a + math.pi / 2):
            if style == 'arch' and (i + seed) % 3: H = min(h * .78, L * 1.5); b.wall(L + .02, h, m, [(0, L * .56, h - H - 1.1, H, True, 1.5, m)], 1.5)
            else: b.wall(L + .02, h, m)
            b.box(-L / 2, -.22, 0, .9, .5, h - .7, m, bev=.04, taper=.96); b.box(0, -.1, h - .75, L + .1, .5, .28, t, bev=.03); b.box(0, -.18, h - .47, L + .12, .8, .26, t, bev=.03)
            if rail: balusters(b, L, h - .2, t)
    for a in (a0, a1): b.add([(math.cos(a) * q, math.sin(a) * q, zz) for q, zz in ((r0, 0), (r1, 0), (r1, -h), (r0, -h))], [(0, 1, 2, 3), (3, 2, 1, 0)], m)
    me, _ = b.done('ring'); return put_(me, cx, cy, z)


def street(cx, cy, r, z, a0, a1, H, seed=0, gap=1.0, depth=8, skip=(), face=1):
    """Houses side by side along an arc, their doors outward. H is the list of house meshes with their widths."""
    r_ = random.Random(seed); a = a0; out = []
    while a < a1:
        me, w = r_.choice(H); da = (w + gap * r_.uniform(.2, 2.2)) / r
        if a + da > a1: break
        m = a + da / 2
        if not any(p < m < q for p, q in skip): s = r_.uniform(.92, 1.08); out.append(put_(me, cx + math.cos(m) * r, cy + math.sin(m) * r, z, m + math.pi / 2 + r_.uniform(-.10, .10), (s * r_.choice((-1, 1)), s, s * r_.uniform(.94, 1.06)), name='house'))
        a += da
    return out


def houses(n=16, seed=0, foot=4.0, kinds=None):
    H = []
    for i in range(n): me, _ = house(seed + i, None if kinds is None else kinds[i % len(kinds)], foot=foot); a = co(me); H.append((me, float(np.percentile(a[:, 0], 99.5) - np.percentile(a[:, 0], .5))))
    return H


def grow(site, kinds, n, box, seed=0, up=.55, z=(-1e9, 1e9), size=(5, 9), clear=(), mind=2.0):
    """Trees and bushes where the ground is flat enough to hold them. kinds: [(mesh, height factor), ...]."""
    r = random.Random(seed); out = []; P = []
    for _ in range(n * 8):
        if len(out) >= n: break
        x, y = r.uniform(box[0], box[1]), r.uniform(box[2], box[3])
        if any(math.hypot(x - c[0], y - c[1]) < c[2] for c in clear) or any((x - p[0]) ** 2 + (y - p[1]) ** 2 < mind ** 2 for p in P[-60:]): continue
        h = seat(site, x, y)
        if h is None or h[3] < up or not z[0] < h[2] < z[1]: continue
        me, k = r.choice(kinds); s = r.uniform(*size) * k; out.append(put_(me, *h[:3], r.uniform(0, TAU), (s * r.uniform(.85, 1.15), s * r.uniform(.85, 1.15), s), name='tree')); P.append((x, y))
    return out


# ---------------------------------------------------------------- ledges that follow the rock
class Path_:
    """A line on the ground measured by its length: at(s) gives (x, y, angle) with the outward side to the south."""
    def __init__(s, P): s.P = np.asarray(P, float); d = np.linalg.norm(np.diff(s.P, axis=0), axis=1); s.d = np.r_[0, np.cumsum(d)]; s.L = s.d[-1]
    def at(s, q): x = np.interp(q, s.d, s.P[:, 0]); y = np.interp(q, s.d, s.P[:, 1]); a = np.interp(q - 1.5, s.d, s.P[:, 0]), np.interp(q - 1.5, s.d, s.P[:, 1]); b = np.interp(q + 1.5, s.d, s.P[:, 0]), np.interp(q + 1.5, s.d, s.P[:, 1]); return x, y, math.atan2(b[1] - a[1], b[0] - a[0])


def ledge(site, x0, x1, z, out=13, h=16, seed=0, wall='ashlar', rail=True, smooth=7, bay=4.8, arch=.45, deep=26, path=None, floor='floor', cut=0):
    """A terrace that keeps to the shape of the mountain. Returns its outer edge as a line to walk along."""
    from scipy.ndimage import gaussian_filter1d as G, minimum_filter1d as Mn
    if path is None:
        X, Y = site.front(x0, x1, z + .8); Y = G(Mn(Y, int(9 / 1.5)), smooth / 1.5, mode='nearest') - out; f = Path_(np.c_[X, Y])
    else: f = Path_(path)
    if cut: ex, ey = f.P[:, 0], f.P[:, 1]; site.carve(lambda x, y: (x > ex.min() - .6) & (x < ex.max() + .6) & (y > np.interp(x, ex, ey) - .4) & (y < np.interp(x, ex, ey) + cut), z)
    n = max(1, round(f.L / bay)); q = np.linspace(0, f.L, n + 1); P = np.array([f.at(i)[:2] for i in q]); r = random.Random(seed); b = Build(seed); m = stuff(wall); t = stuff('marble'); nrm = []
    for i in range(n + 1): a = P[max(0, i - 1)]; c = P[min(n, i + 1)]; e = (c - a) / np.linalg.norm(c - a); nrm.append((-e[1], e[0]))
    nrm = np.array(nrm); I = P + nrm * deep; b.add([(*P[i], z) for i in range(n + 1)] + [(*I[i], z) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], stuff(floor))
    for i in range(n):
        a, c = P[i], P[i + 1]; L = float(np.linalg.norm(c - a)); mx, my = (a + c) / 2; an = math.atan2(c[1] - a[1], c[0] - a[0])
        with b.at(mx, my, z - h, an):
            if r.random() < arch and L > 3: H = min(min(h, 12) * r.choice((.62, .74, .82)), L * r.uniform(1.0, 1.9)); w = L * r.uniform(.42, .6); b.wall(L + .02, h, m, [(0, w, max(0, h - H - 1.3), H, True, 1.6, m)], 1.6)
            else: b.wall(L + .02, h, m)
            b.box(-L / 2, -.24, 0, .85, .55, h - .8, m, bev=.04, taper=.94); b.box(0, -.10, h - .74, L + .12, .5, .27, t, bev=.03); b.box(0, -.18, h - .47, L + .14, .8, .26, t, bev=.03)
            if rail: balusters(b, L, h - .2, t)
    for i in (0, n): b.add([(*P[i], z), (*I[i], z), (*I[i], z - h), (*P[i], z - h)], [(0, 1, 2, 3), (3, 2, 1, 0)], m)
    put_(b.done('ledge')[0]); f.z = z; f.h = h; return f


def along(f, H, s0=2, s1=None, back=8.6, seed=0, gap=1.2, turn=.10, skip=(), z=None):
    """Houses side by side along a ledge, their doors towards the view."""
    r = random.Random(seed); s = s0; s1 = s1 or f.L - 2; out = []; z = f.z if z is None else z
    while s < s1:
        me, w = r.choice(H)
        if s + w > s1: break
        m = s + w / 2
        if not any(p < m < q for p, q in skip): x, y, a = f.at(m); k = r.uniform(.92, 1.10); u = back + r.uniform(-.6, .8); out.append(put_(me, x - math.sin(a) * u, y + math.cos(a) * u, z, a + r.uniform(-turn, turn), (k * r.choice((-1, 1)), k, k * r.uniform(.95, 1.10)), name='house'))
        s += w + gap * r.uniform(.1, 2.4)
    return out


def plant(f, kinds, n, seed=0, inn=(1.2, 3.0), size=(6, 11), z=None, s0=1, s1=None):
    """Trees along a ledge. kinds: [(mesh, height factor), ...]."""
    r = random.Random(seed + 50); z = f.z if z is None else z
    for i in range(n): x, y, a = f.at(r.uniform(s0, s1 or f.L - 1)); u = r.uniform(*inn); me, k = r.choice(kinds); q = r.uniform(*size) * k; put_(me, x - math.sin(a) * u, y + math.cos(a) * u, z - .1, r.uniform(0, TAU), (q * r.uniform(.85, 1.1), q * r.uniform(.85, 1.1), q), name='tree')


def stairs_up(P, w=4, m=None, mass=10):
    """Flights from landing to landing: P is the list of places, from the foot to the top; each stands on solid masonry."""
    m = m or stuff('ashlar'); t = stuff('marble')
    for p, q in zip(P, P[1:]):
        a, c = Vector(p), Vector(q); d = c - a; L = math.hypot(d.x, d.y); n = max(2, int(d.z / .24)); b = Build(int(abs(p[0]) * 7) % 99); rz = math.atan2(d.y, d.x) - math.pi / 2; e = Vector((d.x, d.y, 0)).normalized(); land = w / 2 + .3
        for i in range(n): b.box(0, land + (i + .5) * (L - land * 2) / n, -mass + (i + 1) * d.z / n, w, (L - land * 2) / n + .02, mass, m, bev=0)
        for s in (-1, 1):
            v = [(s * (w / 2 + .45 * k), y_, z_) for k in (0, 1) for y_, z_ in ((land, -mass), (L - land, d.z - mass), (L - land, d.z + .9), (land, .9))]; b.add(v, [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)], t if False else m); b.add(v, [(3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 2, 3)], m)
        put_(b.done('stair')[0], a.x, a.y, a.z, rz)
    for p in P:
        b = Build(3); b.box(0, 0, -mass - 2, w + 1.4, w + 1.4, mass + 2.05, m, bev=.05); b.box(0, 0, -.4, w + 1.9, w + 1.9, .45, t, bev=.04); put_(b.done('landing')[0], *p)


def stoa(n=12, D=.75, order='doric', depth=6.0, seed=0, back='red', floors=1, roofm='tile'):
    """A long open hall: columns to the south, a painted wall behind, a tiled roof."""
    b = Build(seed); m = stuff('marble'); s = D * 3.3; w = s * (n - 1); H = D * (6.4 if order == 'doric' else 9); z = steps_(b, w + 1.6 + depth * 0, depth + 1.4, 0, 3, .32, .40, m); z0 = z
    for fl in range(floors):
        h = H * (1 if fl == 0 else .82); od = order if fl == 0 else 'ionic'; [column(b, -w / 2 + i * s, -depth / 2 + D * .6, z, h, D / 2 * (1 if fl == 0 else .84), m, od, seg=24) for i in range(n)]
        with b.at(0, depth / 2, z): b.wall(w + D * 1.4, h + D, stuff(back) if fl == 0 else stuff('plaster'), [(-w / 2 + (i + .5) * s * 2 + s * .5, 1.2, 0, 2.5, False, .5, stuff('lit')) for i in range((n - 1) // 2)], .5); b.box(0, -.04, 0, w + D * 1.4, .12, 1.0, m, bev=.02)
        for q in (-1, 1):
            with b.at(q * (w / 2 + D * .7), 0, z, q * math.pi / 2): b.wall(depth, h + D, m)
        b.box(0, -depth / 2 + D * .6, z + h, w + D * 1.6, D * 1.0, D * .7, m, bev=.03); b.box(0, -depth / 2 + D * .6, z + h + D * .7, w + D * 1.5, D * .92, D * .55, stuff('blue') if fl == 0 else m); [b.box(-w / 2 + i * s / 2, -depth / 2 + D * .12, z + h + D * .7, D * .45, D * .16, D * .55, m) for i in range(2 * n - 1)]; b.box(0, -depth / 2 + D * .5, z + h + D * 1.25, w + D * 2.2, D * 1.7, D * .26, m, bev=.03); b.box(0, 0, z + h + D * .9, w + D, depth - .3, .3, stuff('wood')); z += h + D * 1.5
        if fl < floors - 1: b.box(0, 0, z - .1, w + D * 1.4, depth, .35, m)
    b.roof(0, 0, z, w + D * 1.4, depth, 'gable', stuff(roofm), stuff('marble'), .36, .6, 'x', m)
    if lib.NIGHT: b.lights += [((w / 2.6, 0), (0, 0, z0 + H * .6))]
    b.meta = dict(z=z0, H=H, w=w, d=depth); return b


def theatre(r0=9, tiers=22, seed=0, run=.85, rise=.42, span=205, stage=True):
    """The seats round a dancing floor, cut by stairs into wedges, with the stage house across the front (south)."""
    b = Build(seed); m = stuff('marble'); a = stuff('ashlar'); g = math.radians; A0, A1 = math.pi / 2 - g(span / 2), math.pi / 2 + g(span / 2); half = tiers // 2
    b.lathe([(r0 - .4, 0), (r0 - .4, .08), (.01, .08)], stuff('floor'), 0, 0, 0, 64, smooth=False); prof = [(r0, .05)]; r, z = r0, .05
    for i in range(tiers):
        if i == half: prof += [(r, z), (r + 1.6, z)]; r += 1.6; prof += [(r, z + 1.1)]; z += 1.1
        prof += [(r, z + rise), (r + run, z + rise)]; r += run; z += rise
    prof += [(r, z + 1.2), (r + .6, z + 1.2), (r + .6, -6)]; b.lathe(prof, m, seg=int(span / 4), a0=A0, a1=A1, smooth=False); k = 8
    for i in range(k + 1):
        an = A0 + (A1 - A0) * i / k; q, zz = r0, .05
        for j in range(tiers * 2 + 3):
            if zz > z - .3: break
            with b.at(math.cos(an) * q, math.sin(an) * q, 0, an - math.pi / 2): b.box(0, run / 4, zz - .5, 1.0, run / 2 + .02, .5 + rise / 2, a, bev=0)
            q += run / 2; zz += rise / 2
            if j == half * 2 - 1: q += 1.6; zz += 1.1
    if stage:
        n = 9; w = r0 * 2.1; s = w / (n - 1); [column(b, -w / 2 + i * s, -r0 - 1.5, .1, 4.2, .24, m, 'ionic', seg=20) for i in range(n)]; b.box(0, -r0 - 1.5, 4.3, w + 1, .9, .5, m, bev=.03); b.box(0, -r0 - 3.6, 0, w + 2, 3.4, 4.8, a)
        with b.at(0, -r0 - 1.95, 0): b.wall(w + 2, 4.3, stuff('red'), [(q * w * .3, 1.6, 0, 3.0) for q in (-1, 0, 1)], .4, stuff('dark'))
        b.box(0, -r0 - 3.2, 4.8, w + 2.6, 5.0, .3, m, bev=.03)
    b.meta = dict(R=r + .6, z=z + 1.2); return b


# ---------------------------------------------------------------- woods and towns
def phu(aid, unit='h', part=None):
    """A Poly Haven plant or thing as one mesh, one unit high, with its foot at the origin."""
    k = ('phu', aid, unit, part)
    if k in lib._ph: return lib._ph[k]
    me, _ = real.bake(lambda: lib.put(aid, (0, 0, 0), part=part)); a = co(me); lo, hi = a.min(0), a.max(0); c = (lo + hi) / 2; c[2] = lo[2]; q = (hi - lo)[2 if unit == 'h' else 0]; setco(me, (a - c) / q); lib._ph[k] = me; print('plant', aid, 'size', np.round((hi - lo) / q, 2), 'faces', len(me.polygons)); return me


def greens(name, me):
    """Which faces of a scan are leaves: the scan's own photograph tells."""
    p = os.path.join(lib.CACHE, f'green_{name}.npy')
    if os.path.exists(p): return np.load(p)
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None; i = next(n.image for m in me.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'); a = np.asarray(Image.open(bpy.path.abspath(i.filepath)).convert('RGB').resize((2048, 2048), Image.BOX), np.float32); uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 3, 2).mean(1); q = a[np.clip(((1 - uv[:, 1]) * 2047).astype(int), 0, 2047), np.clip((uv[:, 0] * 2047).astype(int), 0, 2047)]; g = (q[:, 1] > q[:, 0] * 1.03) & (q[:, 1] > q[:, 2] * 1.08); np.save(p, g); return g


def forest(site, flags, kinds, n, seed=0, size=(4, 9), z=(-1e9, 1e9), clear=(), eye=None, sink=.12):
    """Real trees where the scan has only their colour. clear: [(x, y, z, r), ...] to keep free (houses, terraces)."""
    r = np.random.default_rng(seed); P = []; A = []
    for o in site.rocks:
        a = co(o.data); v = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', v); t = a[v.reshape(-1, 3)]; c = t.mean(1); s_ = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2; k = flags & (c[:, 2] > z[0]) & (c[:, 2] < z[1]) & (s_ < 60); P.append(c[k]); A.append(s_[k])
    P, A = np.concatenate(P), np.concatenate(A); i = r.choice(len(P), min(len(P), n * 5), replace=False, p=A / A.sum()); P = P[i]; out = 0
    if len(clear): C = np.array(clear); ok = np.ones(len(P), bool); [ok.__iand__(np.linalg.norm((P - q[:3]) * (1, 1, .8), axis=1) > q[3]) for q in C]; P = P[ok]
    for p in P:
        if out >= n: break
        if eye is not None:
            d = Vector(p + np.array([0, 0, 1.5])) - Vector(eye); h = site.hit(eye, d)
            if h and (h[0] - Vector(eye)).length < d.length - 5: continue
        me, k = kinds[int(r.integers(len(kinds)))]; q = r.uniform(*size) * k; put_(me, *(p - np.array([0, 0, sink * q])), r.uniform(0, TAU), (q * r.uniform(.85, 1.2), q * r.uniform(.85, 1.2), q), r.normal(0, .06), r.normal(0, .06), name='tree'); out += 1
    print('trees', out); return out


def town(site, x0, x1, z0, z1, H, seed=0, dz=7.5, cover=.82, push=1.6, gaps=(.2, .4, 1.2, 3.5), y0=-330, edge=.0, stairs=.12):
    """Houses each seated on the rock at its own height, turned as the slope turns. Returns what they cover, for the woods."""
    r = random.Random(seed); z = z0; out = []; k = 0
    while z < z1:
        X, Y = site.front(x0 - 6, x1 + 6, z + 1.2, 1.5, y0); t = (z - z0) / max(1, z1 - z0); a, b = x0 + (x1 - x0) * edge * t * r.uniform(.5, 1), x1 - (x1 - x0) * edge * t * r.uniform(.5, 1); x = a + r.uniform(0, 5)
        while x < b:
            me, w = r.choice(H)
            if x + w > b: break
            q = (X >= x) & (X <= x + w); y = float(np.median(Y[q])); da = float(np.interp(x + w, X, Y) - np.interp(x, X, Y)); rz = max(-.7, min(.7, math.atan2(da, w))) * .8 + r.uniform(-.08, .08)
            if r.random() < cover and abs(da) < w * 1.6: s = r.uniform(.90, 1.12); zz = z + r.uniform(-1.9, 1.9); o = put_(me, x + w / 2, y - 4.3 + push + r.uniform(-.8, .8), zz, rz, (s * r.choice((-1, 1)), s, s * r.uniform(.94, 1.12)), name='house'); out.append((x + w / 2, y - 3, zz + 3, 8.0))
            if r.random() < stairs: flight((x + w + .8, y - 6, zz if out else z), (x + w + 7, y - 9.5, z - dz + .3), 1.9, stuff('rough'))
            x += w + r.choice(gaps)
        z += dz * r.uniform(.85, 1.15); k += 1
    print('houses', len(out)); return out


def hanging(f, n, seed=0, drop=(3, 9), z=None, bloom=None):
    """Green hung over a ledge's wall in long strands."""
    r = random.Random(seed); b = Build(seed); z = f.z if z is None else z
    for i in range(n):
        s = r.uniform(1, f.L - 1); x, y, a = f.at(s); w = r.uniform(1.2, 4.0); d = r.uniform(*drop)
        with b.at(x, y, z - d, a): climber(b, -w / 2, w / 2, -.35, 0, d + .9, r, int(w * d * 26), ('#2f4a24', '#7a9440'), bloom=bloom if bloom and r.random() < .4 else None)
    put_(b.done('ivy')[0], name='tree')


def lighter(name, me, ratio=.2):
    """A copy of a scan with fewer faces, for the lesser rocks; kept on the disc."""
    p = os.path.join(lib.CACHE, f'less_{name}_{ratio}.blend'); k = f'less_{name}'
    if not os.path.exists(p):
        o = bpy.data.objects.new('tmp', me); bpy.context.scene.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = ratio; d.use_collapse_triangulate = True; bpy.context.view_layer.update(); q = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); q.name = k; q.materials.clear(); bpy.data.objects.remove(o); bpy.data.libraries.write(p, {q}); bpy.data.meshes.remove(q)
    with bpy.data.libraries.load(p) as (a, b): b.meshes = [n for n in a.meshes if n.startswith(k)][:1]
    return b.meshes[0]
