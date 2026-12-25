"""Mirabilia: the crisp things. Scanned stone, bark and earth (Poly Haven, CC0) laid on by box projection; mountains with
ledges, cumulus with hard edges, falling water, arcades; and stamping, so that a temple can stand twenty times."""
from lib import *
import lib, noise as nz

_files = {}
def fetch(url, path):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=90) as r: b = r.read()
        open(path + '.part', 'wb').write(b); os.replace(path + '.part', path)
    return path


def tex(aid, kind='Diffuse', res='2k'):
    d = os.path.join(CACHE, 'tex', aid); p = f'{d}/{kind}_{res}.jpg'
    if os.path.exists(p): return p
    if aid not in _files: _files[aid] = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.polyhaven.com/files/' + aid, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read())
    j = _files[aid]; k = kind if kind in j else next((q for q in j if q.lower().startswith(kind.lower()[:4])), None)
    if k is None: return None
    r = res if res in j[k] else sorted(j[k])[0]; return fetch(j[k][r]['jpg']['url'], p)


def S(aid, scale=1.0, tint=None, sat=1.0, val=1.0, con=1.0, bump=1.0, rough=None, top=None, low=None, res='2k', coat=0, metal=0, coord='Object', ao=0, emit=0, blend=.25, mottle=None, key=None):
    """Scanned stone. scale is the width of one tile in metres. top=(id, scale, from, to, {tint...}) lays another ground (grass,
    snow) on whatever faces up; low=(colour, z0, z1, amount) stains the foot; mottle=(colour, scale, amount) weathers it."""
    k = key or 'S' + repr((aid, scale, tint, sat, val, con, bump, rough, top, low, res, coat, metal, coord, ao, emit, mottle))
    if k in lib._mats: return lib._mats[k]
    m = bpy.data.materials.new('s%d' % len(lib._mats)); lib._mats[k] = m; nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links; bs = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None) or N.new('ShaderNodeBsdfPrincipled'); out = next((n for n in N if n.type == 'OUTPUT_MATERIAL'), None) or N.new('ShaderNodeOutputMaterial'); L.new(bs.outputs[0], out.inputs[0])
    tc = N.new('ShaderNodeTexCoord'); geo = N.new('ShaderNodeNewGeometry')

    def img(a, kind, sc, data):
        p = tex(a, kind, res)
        if p is None: return None
        i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p, check_existing=True); i.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; i.projection = 'BOX'; i.projection_blend = blend
        mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / sc,) * 3; L.new(geo.outputs['Position'] if coord == 'World' else tc.outputs[coord], mp.inputs[0]); L.new(mp.outputs[0], i.inputs[0]); return i.outputs[0]

    def mix(f, a, b, mode='MIX'):
        n = N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = mode
        for s, v in ((n.inputs[0], f), (n.inputs[6], a), (n.inputs[7], b)):
            if hasattr(v, 'links'): L.new(v, s)
            else: s.default_value = v
        return n.outputs[2]

    def grade(c, tint, sat, val, con):
        if sat != 1 or val != 1: h = N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; h.inputs['Value'].default_value = val; L.new(c, h.inputs['Color']); c = h.outputs[0]
        if con != 1: b = N.new('ShaderNodeBrightContrast'); b.inputs[2].default_value = (con - 1) * .5; L.new(c, b.inputs[0]); c = b.outputs[0]
        return mix(1.0, c, tuple(q * 1.0 for q in rgb(tint)[:3]) + (1,), 'MULTIPLY') if tint else c
    c = grade(img(aid, 'Diffuse', scale, False), tint, sat, val, con); hgt = img(aid, 'Displacement', scale, True); rg = img(aid, 'Rough', scale, True) if rough is None else None
    if mottle:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = mottle[1]; n.inputs['Detail'].default_value = 6; L.new(tc.outputs[coord] if coord != 'World' else geo.outputs['Position'], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = .46; r.inputs[2].default_value = .6; r.inputs[4].default_value = mottle[2]; L.new(n.outputs[0], r.inputs[0]); c = mix(r.outputs[0], c, rgb(mottle[0]))
    if top:
        c2 = grade(img(top[0], 'Diffuse', top[1], False), **{**dict(tint=None, sat=1, val=1, con=1), **(top[4] if len(top) > 4 else {})}); s = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], s.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.3 / top[1] * 2; n.inputs['Detail'].default_value = 8; L.new(geo.outputs['Position'], n.inputs['Vector'])
        a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .5; L.new(n.outputs[0], a.inputs[0]); b = N.new('ShaderNodeMath'); b.operation = 'SUBTRACT'; b.inputs[1].default_value = .25; L.new(s.outputs[2], b.inputs[0]); L.new(b.outputs[0], a.inputs[2]); r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = top[2]; r.inputs[2].default_value = top[3]; L.new(a.outputs[0], r.inputs[0]); c = mix(r.outputs[0], c, c2)
    if low:
        s = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], s.inputs[0]); r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = low[1]; r.inputs[2].default_value = low[2]; r.inputs[3].default_value = low[3] if len(low) > 3 else .8; r.inputs[4].default_value = 0; L.new(s.outputs[2], r.inputs[0]); c = mix(r.outputs[0], c, rgb(low[0]), 'MIX')
    if ao: a = N.new('ShaderNodeAmbientOcclusion'); a.samples = 6; a.inputs['Distance'].default_value = ao; c = mix(a.outputs['AO'], mix(1.0, c, (.34, .30, .38, 1), 'MULTIPLY'), c)
    L.new(c, bs.inputs['Base Color']); bs.inputs['Coat Weight'].default_value = coat; bs.inputs['Metallic'].default_value = metal
    if rg: L.new(rg, bs.inputs['Roughness'])
    else: bs.inputs['Roughness'].default_value = rough if rough is not None else .85
    if bump and hgt: b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = min(1, bump); b.inputs['Distance'].default_value = .035 * scale * max(1, bump); L.new(hgt, b.inputs['Height']); L.new(b.outputs[0], bs.inputs['Normal'])
    if emit: L.new(c, bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = emit
    return m


def sheetmesh(X, Y, Z, wrap=False, smooth=True, cols=None, keep=None):
    """A big grid as a mesh, made at once from arrays (ny, nx)."""
    ny, nx = X.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3).astype(np.float32); j, i = np.meshgrid(np.arange(ny - 1), np.arange(nx if wrap else nx - 1), indexing='ij'); i2 = (i + 1) % nx; F = np.stack([j * nx + i, j * nx + i2, (j + 1) * nx + i2, (j + 1) * nx + i], -1).reshape(-1, 4)
    if keep is not None: F = F[keep[:-1, :-1].reshape(-1)] if not wrap else F
    me = bpy.data.meshes.new('sheet'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.reshape(-1)); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.reshape(-1).astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32))
    try: me.polygons.foreach_set('loop_total', np.full(len(F), 4, np.int32))
    except Exception: pass
    if cols is not None: a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.asarray(cols, np.float32).reshape(-1))
    me.update(calc_edges=True)
    if smooth: me.shade_smooth()
    return me


def craggy(X, Y, H, amp=1.0, s=.35, seed=0, strata=.0, keepflat=None):
    """Push a height field in and out along its slope, so that cliffs get buttresses, ledges and cracks."""
    gy, gx = np.gradient(H); dx = np.abs(X[0, 1] - X[0, 0]); dy = np.abs(Y[1, 0] - Y[0, 0]); nx, ny = -gx / dx, -gy / dy; L = np.sqrt(nx * nx + ny * ny + 1); nx, ny, nz_ = nx / L, ny / L, 1 / L
    st = (1 - nz_) ** .7; o = seed * 13.7; r = nz.ridge(X + o, Y - o, H * .45, s, 6) - .42; c1, c2, _ = nz.cells(X + o + r * .6, Y, H * .55, s * 1.9); cr = nz.ss(0, .16, c2 - c1) - 1; f = nz.fbm(X, Y + o, H, s * 5, 4); d = amp * (r * 1.5 + cr * .22 + f * .16)
    if strata: d = d + amp * strata * (np.abs(((H * .9 + nz.fbm(X, Y, H, .12, 3) * 2.2) % 1) - .5) - .25)
    d = d * st
    if keepflat is not None: d = d * keepflat
    return X + nx * d, Y + ny * d, H + nz_ * d * .5


def cumulus(seed=0, w=1.0, h=.62, n=8, sub=2, levels=2):
    """One heaped cloud with crisp heads, about 2 wide and 1.2 high, flat below: rounds upon rounds upon rounds."""
    r = random.Random(seed); v, f = lib._ico(sub); B = []
    for i in range(n): a = (i / (n - 1)) * 2 - 1; q = (.2 + .30 * (1 - a * a) * r.uniform(.7, 1.15)); B.append((a * w * .82, r.uniform(-.18, .18), q * .55 + r.uniform(0, h * .55) * (1 - a * a), q))
    B.append((r.uniform(-.25, .25), 0, h * r.uniform(.62, .9), .30)); A = list(B); cur = list(B)
    for l in range(levels):
        nxt = []
        for (x, y, z, q) in cur:
            for _ in range(15 if l == 0 else 9):
                d = Vector((r.gauss(0, 1), r.gauss(0, 1) - .25, r.gauss(0, 1) + .55)).normalized(); s = q * r.uniform(.28, .5); p = Vector((x, y, z)) + d * q * r.uniform(.78, .98)
                if p.z > .04: nxt.append((*p, s))
        A += nxt; cur = nxt
    ms = [mat4((x, y, max(z, q * .35)), (r.uniform(0, 6), 0, r.uniform(0, 6)), (q, q, q * .92)) for x, y, z, q in A]; me = many(v, f, ms, smooth=True); n = len(me.vertices); co = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(float)
    d = nz.fbm(co[:, 0] + seed, co[:, 1], co[:, 2], 7, 4) * .05; co += d[:, None] * np.array([1, 1, .8]); co[:, 2] = np.where(co[:, 2] < 0, co[:, 2] * .25, co[:, 2]); me.vertices.foreach_set('co', co.astype(np.float32).reshape(-1)); me.update(); return me


def cloudmat(lit='#ffffff', low='#9fb6d6', z0=0, z1=6, emit=.0):
    return M(lit, rough=1, sss=0, gz=(low, z0, z1) if low else None, emit=emit, key='cloud' + repr((lit, low, z0, z1, emit)))


def clouds(pts, mat, seed=0, kinds=6, sub=2, levels=2):
    """Stand cumulus at pts [(x, y, z, size), ...], sharing a few shapes."""
    K = [cumulus(seed * 10 + i, n=6 + i % 4, sub=sub, levels=levels) for i in range(min(kinds, len(pts)))]; r = random.Random(seed)
    return [obj('cumulus', K[i % len(K)], mat, (x, y, z), (0, 0, r.uniform(-.35, .35) + (math.pi if r.random() < .5 else 0)), (s * r.uniform(.9, 1.25), s * .9, s * r.uniform(.85, 1.15))) for i, (x, y, z, s) in enumerate(pts)]


def cloudsea(z, size, mat, s=.05, amp=6, res=900, seed=0, y0=None, hole=None):
    """The floor of cloud seen from above, folded and hard-edged."""
    X, Y = np.meshgrid(np.linspace(-size, size, res), np.linspace(y0 if y0 is not None else -size, size, res)); w = nz.fbm(X, Y, seed, s * .5, 3) * 14; b = nz.billow(X + w, Y - w, seed * 3.1, s, 6); b2 = nz.fbm(X, Y, seed + 5, s * .28, 3); H = z + amp * (b * 1.5 + b2 * 1.3)
    if hole: d = np.sqrt((X - hole[0]) ** 2 + (Y - hole[1]) ** 2); H = H - hole[3] * (1 - nz.ss(hole[2] * .7, hole[2] * 1.25, d))
    return obj('cloudsea', sheetmesh(X, Y, H), mat)


def fallmat(col='#4fa3da', white='#ffffff', emit=None, streak=2.2):
    """Falling water: white threads on blue, with ragged edges."""
    k = 'fall' + repr((col, white, emit, streak, lib.NIGHT))
    if k in lib._mats: return lib._mats[k]
    m = bpy.data.materials.new('fall'); lib._mats[k] = m; nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links; bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); uv = N.new('ShaderNodeVertexColor'); uv.layer_name = 'Col'; sp = N.new('ShaderNodeSeparateColor'); L.new(uv.outputs[0], sp.inputs[0]); cb = N.new('ShaderNodeCombineXYZ'); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; a.inputs[1].default_value = 16 * streak; b = N.new('ShaderNodeMath'); b.operation = 'MULTIPLY'; b.inputs[1].default_value = 2.2; L.new(sp.outputs[0], a.inputs[0]); L.new(sp.outputs[1], b.inputs[0]); L.new(a.outputs[0], cb.inputs[0]); L.new(b.outputs[0], cb.inputs[1]); L.new(sp.outputs[2], cb.inputs[2])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 6; n.inputs['Roughness'].default_value = .6; L.new(cb.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .40; e[0].color = rgb(col); e[1].position = .56; e[1].color = rgb(white); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], bs.inputs['Base Color']); L.new(r.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = emit if emit is not None else (.16 if not lib.NIGHT else .07); bs.inputs['Roughness'].default_value = .55
    return m


def fall(pts, w, mat=None, n=22, seed=0, bulge=.25, threads=5):
    """Falling water down the points [(x, y, z), ...], w wide (or one width for each point): a body and loose threads beside it,
    parting as it drops."""
    P = [Vector(p) for p in pts]; W0 = list(w) if hasattr(w, '__len__') else [w] * len(P); m = 60; r = random.Random(seed); mat = mat or fallmat()
    def strip(off, share, ty, q, t0=0.0, t1=1.0):
        X = np.zeros((m + 1, n + 1)); Y = X.copy(); Z = X.copy(); C = np.ones((m + 1, n + 1, 4), np.float32)
        for i in range(m + 1):
            t = t0 + (t1 - t0) * i / m; u = t * (len(P) - 1); k = min(int(u), len(P) - 2); u -= k; c = P[k].lerp(P[k + 1], u); W = W0[k] * (1 - u) + W0[k + 1] * u; end = min(1, (1.02 - i / m) * 9) if t1 < 1 else 1
            for j in range(n + 1):
                s = j / n * 2 - 1; e = 1 + .30 * mn.noise(Vector((s * .8 + q * 3, t * 9, .3))) + .16 * mn.noise(Vector((s * 2 + q, t * 30, 7.3))); X[i, j] = c.x + (off + .10 * mn.noise(Vector((q * 7.1, t * 4, 2))) ) * W + s * W * share / 2 * e * end; Y[i, j] = c.y - ty * W - bulge * W * share * .5 * (1 - s * s) + .05 * W * mn.noise(Vector((s * 6, t * 3, q))); Z[i, j] = c.z; C[i, j] = (j / n * share, t * max(1, (P[0].z - P[-1].z) / max(.5, W0[0]) * .25), (q * .137) % 1, 1)
        return obj('fall', sheetmesh(X, Y, Z, cols=C.reshape(-1, 4)), mat)
    strip(0, .78, 0, seed + .5)
    for i in range(threads): t0 = r.uniform(0, .35); strip(r.uniform(-.52, .52), r.uniform(.07, .22), r.uniform(.05, .22), seed + 2 + i * 1.7, t0, r.uniform(.72, 1.0))


def spray(x, y, z, r, seed=0, **k):
    """The white burst where falling water lands."""
    for i, (dx, q, f) in enumerate(((-.34, 1.5, False), (.30, 1.7, True), (0, 1.2, False))): board('p%d' % ((seed + i) % 3), x + dx * r, y - .25 * r - i * .06, z - r * .22, r * q, lib.NIGHT, dict(lit='#ffffff', mid='#cfe6f8', low='#8fc0e6') if not lib.NIGHT else dict(lit='#a9c8f4', mid='#5478b8', low='#27468a'), f)


def arcade(x, y, z, L, h, n, d, mat, pier=.28, spring=.55, rz=0, cap=.0, low=0, pts=14, **k):
    """A wall on n round arches: aqueducts, terraces, bridges. pier is the pier's share of a bay."""
    b = L / n; pw = b * pier; w = b - pw; P = [(-L / 2, low)]
    for i in range(n):
        x0 = -L / 2 + i * b + pw / 2; x1 = x0 + w; s = h * spring; rr = min(w / 2, h * .94 - s); P += [(x0, low), (x0, s)] + [((x0 + x1) / 2 - w / 2 * math.cos(math.pi * j / pts), s + rr * math.sin(math.pi * j / pts)) for j in range(1, pts)] + [(x1, s), (x1, low)]
    P += [(L / 2, low), (L / 2, h), (-L / 2, h)]; o = extrude(P, d, mat, (x, y, z), (0, 0, rz), **k)
    if cap: c, s = math.cos(rz), math.sin(rz); rbox((x, y, z + h), (L + cap, d + cap * 1.4, cap), mat, cap * .15, (0, 0, rz))
    return o


def bake(make):
    """Build something once and join it, to be stamped many times. Returns its mesh."""
    old = set(bpy.data.objects); make(); new = [o for o in bpy.data.objects if o not in old]; mesh_ = [o for o in new if o.type in ('MESH', 'CURVE', 'FONT')]; L = [(o.data.copy(), o.matrix_world.copy()) for o in new if o.type == 'LIGHT']
    bpy.context.view_layer.update(); L = [(o.data, np.array(o.matrix_world.translation)) for o in new if o.type == 'LIGHT']; bpy.ops.object.select_all(action='DESELECT')
    for o in mesh_: o.select_set(True)
    bpy.context.view_layer.objects.active = mesh_[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); me = o.data; bpy.data.objects.remove(o)
    for q in new:
        try:
            if q.type == 'LIGHT': bpy.data.objects.remove(q)
        except ReferenceError: pass
    return me, L


def stamp(b, x, y, z, rz=0, s=1.0, lights=.0, **k):
    me, L = b; o = obj('stamp', me, None, (x, y, z), (0, 0, rz), (s,) * 3, **k); c, n = math.cos(rz), math.sin(rz)
    if lights:
        for d, p in L: q = bpy.data.objects.new('l', d.copy()); q.data.energy = d.energy * s * s * lights; bpy.context.scene.collection.objects.link(q); q.location = (x + (p[0] * c - p[1] * n) * s, y + (p[0] * n + p[1] * c) * s, z + p[2] * s)
    return o


def carpet(me, pts, scale=1.0, seed=0, vary=.3, tilt=.0, fore=False):
    """The same small mesh over many points (x, y, z[, size]): grass tufts, flowers, stones."""
    r = random.Random(seed)
    for p in pts: s = scale * r.uniform(1 - vary, 1 + vary) * (p[3] if len(p) > 3 else 1); obj('tuft', me, None, p[:3], (r.uniform(-tilt, tilt), r.uniform(-tilt, tilt), r.uniform(0, TAU)), (s,) * 3, fore=fore)


def parts(aid, base=True, res='1k'):
    """A Poly Haven set as separate meshes, each stood at the origin on its foot."""
    k = ('parts', aid)
    if k in lib._ph: return lib._ph[k]
    a = ph(aid, res); out = []
    for me, m in a['parts']:
        me2 = me.copy(); me2.transform(Matrix(m.tolist())); co = np.empty(len(me2.vertices) * 3, np.float32); me2.vertices.foreach_get('co', co); co = co.reshape(-1, 3); c = (co.min(0) + co.max(0)) / 2; c[2] = co[:, 2].min(); me2.vertices.foreach_set('co', (co - c).reshape(-1)); me2.update(); out.append((me2, tuple(co.max(0) - co.min(0))))
    lib._ph[k] = out; return out


def sk(name, turn=(0, 0, 0), drop=None, only=None, unit='h', flip=False):
    """A shared model as one mesh, stood on its foot at the origin, one unit high (or wide). Returns (mesh, lights) for stamp()."""
    import models
    k = ('sk', name, turn, drop, only, unit)
    if k in lib._ph: return lib._ph[k]

    def make():
        old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=models.path(name)); bpy.context.view_layer.update()
        for o in [o for o in bpy.data.objects if o not in old]:
            nm = (o.name + ' ' + ' '.join(m.name for m in getattr(o.data, 'materials', []) if m)).lower() if o.data else o.name
            if o.type != 'MESH' or (drop and any(q in nm for q in drop)) or (only and not any(q in nm for q in only)):
                if o.type == 'MESH': bpy.data.objects.remove(o)
                continue
            w = o.matrix_world.copy(); o.parent = None; o.matrix_world = Euler(turn).to_matrix().to_4x4() @ w
            for md in list(o.modifiers): o.modifiers.remove(md)
        for o in [o for o in bpy.data.objects if o not in old and o.type in ('EMPTY', 'ARMATURE', 'CAMERA', 'LIGHT')]: bpy.data.objects.remove(o)
    me, _ = bake(make); co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); a, b = co.min(0), co.max(0); c = (a + b) / 2; c[2] = a[2]; q = (b - a)[2 if unit == 'h' else 0]; me.vertices.foreach_set('co', ((co - c) / q).astype(np.float32).reshape(-1)); me.update()
    lib._ph[k] = (me, []); print('model', name, 'size', np.round((b - a) / q, 2), 'faces', len(me.polygons)); return lib._ph[k]


def grey(me, mat):
    """Give every part of a mesh one material: for models that came without their colours."""
    me.materials.clear(); me.materials.append(mat); a = np.zeros(len(me.polygons), np.int32); me.polygons.foreach_set('material_index', a); return me


class Land:
    """A mountain or an island: peaks [(x, y, radius, height, power)], flats [(x, y, radius, height)] to build on, broken into
    cliffs and ledges, with the height and the steepness at any point for planting."""
    def __init__(s, peaks, flats=(), size=60, res=1000, foot=-30, step=7, cliff=.8, amp=2.2, n=.1, seed=0, mat=None, strata=.4, y0=None, y1=None, warp=.10, carve=None):
        s.x0, s.x1 = -size, size; s.y0, s.y1 = (y0 if y0 is not None else -size), (y1 if y1 is not None else size); X, Y = np.meshgrid(np.linspace(s.x0, s.x1, res), np.linspace(s.y0, s.y1, int(res * (s.y1 - s.y0) / (2 * size)))); wx, wy = nz.fbm(X, Y, seed, n * .6, 4) * size * warp, nz.fbm(X, Y, seed + 9, n * .6, 4) * size * warp; H = np.full(X.shape, float(foot))
        for (cx, cy, r, h, p) in peaks: H = np.maximum(H, foot + (h - foot) * np.clip(1 - np.hypot(X + wx - cx, Y + wy - cy) / r, 0, 1) ** p)
        q = nz.fbm(X, Y, seed + 3, n * 1.4, 4) * .9; b = H / step + q; f = np.floor(b); H = H * (1 - cliff) + cliff * step * (f + nz.ss(.12, .6, b - f) - q); k = np.ones_like(H)
        if carve: H = carve(X, Y, H)
        for (x, y, r, z) in flats: m = 1 - nz.ss(r, r * 1.22 + .4, np.hypot(X - x, Y - y) * (1 + .12 * nz.fbm(X, Y, 1, .5, 2))); H = H * (1 - m) + z * m; k *= 1 - m
        s.H = H; g = np.gradient(H); s.G = np.hypot(g[0] / (Y[1, 0] - Y[0, 0]), g[1] / (X[0, 1] - X[0, 0])); s.k = k; A = craggy(X, Y, H, amp, n * 2.2, seed, strata, k); s.o = obj('land', sheetmesh(*A), mat)

    def at(s, x, y, G=False):
        h, w = s.H.shape; u, v = np.clip((np.asarray(x) - s.x0) / (s.x1 - s.x0) * (w - 1), 0, w - 1.001), np.clip((np.asarray(y) - s.y0) / (s.y1 - s.y0) * (h - 1), 0, h - 1.001); i, j = u.astype(int), v.astype(int); a, b = u - i, v - j; F = s.G if G else s.H
        return F[j, i] * (1 - a) * (1 - b) + F[j, i + 1] * a * (1 - b) + F[j + 1, i] * (1 - a) * b + F[j + 1, i + 1] * a * b

    def spots(s, n, seed=0, steep=.7, box=None, z=(-99, 999), clear=(), flats=False):
        """n places gentle enough to plant."""
        r = np.random.default_rng(seed); x0, x1, y0, y1 = box or (s.x0, s.x1, s.y0, s.y1); x, y = r.uniform(x0, x1, n * 30), r.uniform(y0, y1, n * 30); h = s.at(x, y); ok = (s.at(x, y, True) < steep) & (h > z[0]) & (h < z[1])
        for (a, b, c) in clear: ok &= np.hypot(x - a, y - b) > c
        return [tuple(p) for p in np.stack([x, y, h], 1)[ok][:n]]


def shrubs(seed=0, cols=('#2f4a22', '#7d9440'), n=5):
    """Small round trees and bushes, a few kinds, to be stamped over a hillside. One unit high."""
    out = []
    for i in range(n):
        r = random.Random(seed + i); out.append(bake(lambda: canopy([(r.uniform(-.24, .24), r.uniform(-.24, .24), r.uniform(.3, .72), r.uniform(.2, .34)) for _ in range(6)], .085, 520, cols=cols, seed=seed + i)))
    return out


def rotunda(r=2.0, h=3.4, cols=12, mat=None, roof=None, dome=True, style='doric', lit=True):
    """A round temple."""
    m = mat or marbled(); lathe([(r * 1.35, 0), (r * 1.35, .18), (r * 1.24, .18), (r * 1.24, .36), (r * 1.14, .36), (r * 1.14, .54), (.001, .54)], m, n=64, smooth=False)
    from greek import column
    for i in range(cols): a = i * TAU / cols; column(math.cos(a) * r * .95, math.sin(a) * r * .95, .54, h, r * .11, m, style)
    z = .54 + h; lathe([(r * .84, z), (r * 1.1, z), (r * 1.1, z + h * .1), (r * 1.18, z + h * .12), (r * 1.18, z + h * .16), (r * .84, z + h * .16)], m, n=64, smooth=False); lathe([(r * .6, .54), (r * .6, z), (.001, z)], m, n=48)
    if dome: lathe([(r * 1.14 * math.cos(t), z + h * .16 + r * .62 * math.sin(t)) for t in [i / 12 * math.pi / 2 for i in range(13)]], roof or m, n=48); sphere((0, 0, z + h * .16 + r * .7), r * .12, M('#d9a441', metal=1, rough=.3), seg=16)
    if lit: point((0, -r * .78, 1.2), 90 if lib.NIGHT else 0, '#ffb35c', .2)


def marbled(tint='#fbf3e4', scale=3.0, val=1.5, sat=.35): return S('marble_rock_02', scale, tint, sat, val, 1.0, .5, .5, ao=.5)


def sheet_ring(cx, cy, r0, r1, z0, z1, a0, a1, mat, n=48, **k):
    """A curved wall or a row of seats: an arc from a0 to a1."""
    b = Batch(); A = np.linspace(a0, a1, n + 1)
    for i in range(n):
        p = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in (A[i], A[i + 1]) for r in (r0, r1)]; v = [(*p[0], z0), (*p[1], z0), (*p[3], z0), (*p[2], z0), (*p[0], z1), (*p[1], z1), (*p[3], z1), (*p[2], z1)]; b.add(v, [(4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7), (0, 3, 2, 1)] + ([(0, 1, 5, 4)] if i == 0 else []) + ([(2, 3, 7, 6)] if i == n - 1 else []), '#ffffff')
    return obj('ring', mesh(np.concatenate(b.v), b.f), mat, **k)


def stair(a, b, w, mat, h=.24, wall=True):
    """A flight from a up (or down) to b, with a low wall on either side."""
    a, b = Vector(a), Vector(b)
    if a.z > b.z: a, b = b, a
    d = b - a; f = Vector((d.x, d.y, 0)); L = f.length; n = max(3, int(d.z / h)); rz = math.atan2(d.y, d.x); q = Batch()
    for i in range(n): p = a + f * ((i + .5) / n); q.box(p.x, p.y, a.z - 1.6, L / n + .02, w, 1.6 + d.z * (i + 1) / n, '#ffffff', rz)
    o = obj('stair', mesh(np.concatenate(q.v), q.f), mat)
    if wall:
        for s in (-1, 1): e = Vector((-math.sin(rz), math.cos(rz), 0)) * s * (w / 2 + .12); t = math.atan2(d.z, L); c = (a + b) / 2 + e; rbox((c.x, c.y, c.z - .7), (d.length, .24, 1.4), mat, .04, (0, -t, rz))
    return o


def board(k, x, y, z, w, night=False, col=None, flip=False, far=None, amt=0, rz=0, lift=0.0, bright=1.0):
    """A grown cloud stood in the scene as a picture, w wide, its foot at z."""
    import cloud
    col = col or (dict(lit='#ffffff', mid='#b4cdea', low='#6787b8') if not night else dict(lit='#7698d2', mid='#28447e', low='#0c1838')); key = 'cl' + repr((k, sorted(col.items()), flip, far, amt)); d = os.path.join(CACHE, 'clpng'); os.makedirs(d, exist_ok=True); import zlib; p = f"{d}/{zlib.crc32(key.encode()):08x}.png"
    if not os.path.exists(p): import cv2; o = cloud.paint(k, flip=flip, far=far, amt=amt, **col); cv2.imwrite(p, (o[..., [2, 1, 0, 3]] * 255 + .5).astype('uint8'))
    im = bpy.data.images.load(p, check_existing=True); W, H = im.size; h = w * H / W
    if key not in lib._mats:
        m = bpy.data.materials.new('cl'); lib._mats[key] = m; nt = m.node_tree
        if nt is None: m.use_nodes = True; nt = m.node_tree
        N, L = nt.nodes, nt.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); i = N.new('ShaderNodeTexImage'); i.image = im; i.interpolation = 'Cubic'; e = N.new('ShaderNodeEmission'); e.inputs[1].default_value = bright; t = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); L.new(i.outputs[0], e.inputs[0]); L.new(i.outputs[1], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    me = bpy.data.meshes.new('cl'); me.from_pydata([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name='uv')
    for l, c in zip(u.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    ob = obj('cl', me, lib._mats[key], (x, y, z + lift), (0, 0, rz)); ob.visible_shadow = False; ob.visible_diffuse = False; return ob


def cloudbank(rows, night=False, seed=0, col=None, far='#9fc4ea', kinds=('h', 'b')):
    """Rows of cloud from far to near: [(y, z, width of one, half the spread, how many, haze 0..1), ...]."""
    r = random.Random(seed); n = 0
    for (y, z, w, X, c, amt) in rows:
        for i in range(c):
            K = ['h0', 'h1', 'h2', 'h3', 'h4'] if r.random() < (.55 if 'h' in kinds else 0) else ['b0', 'b1', 'b2', 'b3']; board(r.choice(K), -X + 2 * X * (i + .5) / c + r.uniform(-.5, .5) * X / c, y + n * .21, z + r.uniform(-.1, .1) * w, w * r.uniform(.75, 1.3), night, col, r.random() < .35, far, amt); n += 1


def disc(x, y, z, r, mat, scale=(1, 1), n=72, **k):
    """A flat round: a pool, a floor."""
    return obj('disc', mesh([(r * math.cos(i * TAU / n), r * math.sin(i * TAU / n), 0) for i in range(n)], [tuple(range(n))]), mat, (x, y, z), (0, 0, 0), (scale[0], scale[1], 1), **k)


def picture(key, w, h, draw):
    """Draw a small picture once (a banner, a frieze, a sign) with Pillow at four times its size, and keep it."""
    from PIL import Image, ImageDraw
    import zlib
    d = os.path.join(CACHE, 'pic'); os.makedirs(d, exist_ok=True); p = f'{d}/{zlib.crc32(key.encode()):08x}.png'
    if not os.path.exists(p): im = Image.new('RGBA', (w * 3, h * 3), (0, 0, 0, 0)); draw(ImageDraw.Draw(im), w * 3, h * 3, im); im.resize((w, h), Image.LANCZOS).save(p)
    return p


def picmat(p, rough=.8, emit=0, metal=0, thin=0, weave=0, sheen=0):
    k = 'pic' + repr((p, rough, emit, metal, thin, weave, sheen))
    if k in lib._mats: return lib._mats[k]
    m = bpy.data.materials.new('pic'); lib._mats[k] = m; nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links; bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p, check_existing=True); u = N.new('ShaderNodeUVMap'); L.new(u.outputs[0], i.inputs[0]); L.new(i.outputs[0], bs.inputs['Base Color']); L.new(i.outputs[1], bs.inputs['Alpha']); bs.inputs['Roughness'].default_value = rough; bs.inputs['Metallic'].default_value = metal; bs.inputs['Sheen Weight'].default_value = sheen
    if emit: L.new(i.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = emit
    if weave: n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 90; n.inputs['Detail'].default_value = 3; b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = weave; b.inputs['Distance'].default_value = .01; L.new(n.outputs[0], b.inputs['Height']); L.new(b.outputs[0], bs.inputs['Normal'])
    return m


def cloth(x, y, z, w, h, mat, rz=0, fold=.10, seed=0, nx=40, ny=60, lean=0, sag=0):
    """A hanging, its top edge at height z, with folds; the picture on it runs top to bottom."""
    X, Z = np.meshgrid(np.linspace(-w / 2, w / 2, nx), np.linspace(0, -h, ny)); t = -Z / h; Y = fold * np.sin(X / w * 9 + seed) * (.25 + t) + fold * .6 * np.sin(X / w * 17 + seed * 2 + t * 2) * t + lean * t * t; X = X * (1 - .06 * t); Z = Z - sag * (1 - (2 * X / w) ** 2)
    me = sheetmesh(X, Y, Z); uv = me.uv_layers.new(name='uv'); vi = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', vi); U = np.stack(np.meshgrid(np.linspace(0, 1, nx), np.linspace(1, 0, ny)), -1).reshape(-1, 2)[vi].astype(np.float32); uv.data.foreach_set('uv', U.reshape(-1)); return obj('cloth', me, mat, (x, y, z), (0, 0, rz))


def panel(x, y, z, w, h, mat, rz=0, rx=0, d=0):
    """A flat picture stood up: a relief, a sign, a poster."""
    me = bpy.data.meshes.new('panel'); me.from_pydata([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name='uv')
    for l, c in zip(u.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    return obj('panel', me, mat, (x, y, z), (rx, 0, rz))


def key(d, x0, y0, x1, s, col, t=None):
    """The Greek key along a line, drawn."""
    t = t or max(1, s // 7); n = max(1, int((x1 - x0) / (s * 1.15))); w = (x1 - x0) / n
    for i in range(n): x = x0 + i * w; d.line([(x, y0 + s), (x, y0), (x + w * .82, y0), (x + w * .82, y0 + s * .68), (x + w * .36, y0 + s * .68), (x + w * .36, y0 + s * .34), (x + w * .58, y0 + s * .34)], fill=col, width=t, joint='curve'); d.line([(x, y0 + s), (x + w, y0 + s)], fill=col, width=t)


def runwave(d, x0, y0, x1, s, col):
    n = max(1, int((x1 - x0) / s)); w = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * w; P = [(x, y0 + s), (x + w, y0 + s)]; c = (x + w * .52, y0 + s * .5)
        for k in range(26): a = -.2 - k / 25 * 4.6; q = w * .46 * (1 - k / 25 * .72); P.append((c[0] + q * math.cos(a), c[1] + q * math.sin(a) * .95))
        d.polygon(P, fill=col)


def banner(col='#1f4f9c', gold_='#e8b84a', dark='#12305f', kind=0):
    """A long banner in the Greek manner."""
    def draw(d, w, h, im):
        d.rectangle([0, 0, w, h], fill=col); b = w * .07; d.rectangle([0, 0, b * .5, h], fill=gold_); d.rectangle([w - b * .5, 0, w, h], fill=gold_); d.rectangle([b * .9, 0, b * 1.15, h], fill=gold_); d.rectangle([w - b * 1.15, 0, w - b * .9, h], fill=gold_)
        for y0, y1 in ((.05, .12), (.70, .77), (.915, .985)): d.rectangle([0, h * y0, w, h * y1], fill=dark); d.line([(0, h * y0), (w, h * y0)], fill=gold_, width=int(w * .018)); d.line([(0, h * y1), (w, h * y1)], fill=gold_, width=int(w * .018)); key(d, b, h * y0 + h * (y1 - y0) * .2, w - b, h * (y1 - y0) * .6, gold_, int(w * .018))
        runwave(d, b, h * .86, w - b, w * .16, gold_)
        for i in range(4):                                  # laurel sprays, or little jars
            x = w * (.2 + .2 * i); y = h * .815; q = w * .075; d.ellipse([x - q, y - q * 1.1, x + q, y + q * 1.1], fill=gold_); d.rectangle([x - q * .4, y - q * 2, x + q * .4, y - q], fill=gold_); d.polygon([(x - q * .3, y + q), (x + q * .3, y + q), (x + q * .7, y + q * 1.8), (x - q * .7, y + q * 1.8)], fill=gold_)
        cx, cy, R = w / 2, h * .40, w * .30
        if kind == 0:                                       # the sun of the kings
            for i in range(16): a = i * TAU / 16; L = R * (1.18 if i % 2 == 0 else .86); d.polygon([(cx + math.cos(a - .12) * R * .34, cy + math.sin(a - .12) * R * .34), (cx + math.cos(a) * L, cy + math.sin(a) * L), (cx + math.cos(a + .12) * R * .34, cy + math.sin(a + .12) * R * .34)], fill=gold_)
            d.ellipse([cx - R * .3, cy - R * .3, cx + R * .3, cy + R * .3], fill=gold_); d.ellipse([cx - R * .17, cy - R * .17, cx + R * .17, cy + R * .17], fill=col)
        elif kind == 1:                                     # the thunderbolt
            d.polygon([(cx + R * .25, cy - R * 1.3), (cx - R * .55, cy + R * .15), (cx - R * .02, cy + R * .15), (cx - R * .3, cy + R * 1.3), (cx + R * .6, cy - R * .2), (cx + R * .05, cy - R * .2)], fill=gold_)
        else:                                               # a laurel wreath
            for s in (-1, 1):
                for i in range(9): a = math.pi / 2 + s * (.35 + i * .30); x, y = cx + math.cos(a) * R, cy + math.sin(a) * R; q = R * .22; t = a + s * 1.0; d.polygon([(x + math.cos(t) * q * 1.4, y + math.sin(t) * q * 1.4), (x + math.cos(t + 1.57) * q * .42, y + math.sin(t + 1.57) * q * .42), (x - math.cos(t) * q * .7, y - math.sin(t) * q * .7), (x - math.cos(t + 1.57) * q * .42, y - math.sin(t + 1.57) * q * .42)], fill=gold_)
    return picmat(picture('banner%s%s%s%d' % (col, gold_, dark, kind), 360, 1200, draw), .75, weave=.5, sheen=.3)


def ivy(x0, x1, y, z, drop=2.0, n=26, seed=0, cols=('#27491f', '#6f9a3c'), leaf=.13, dens=16):
    """Ivy over an edge and down a wall."""
    r = random.Random(seed); v, f = leaf_vf(1, .8, .12, .25, 2); ms = []; cs = []; V = M('#4a3a26', rough=.9)
    for i in range(n):
        x = r.uniform(x0, x1); L = drop * r.uniform(.2, 1) ** 1.4; p = [Vector((x, y + .1, z + .04))]
        for k in range(5): p.append(p[-1] + Vector((r.uniform(-.12, .12), -.04 if k else -.12, -L / 5)))
        tube(p, .012, V, 3)
        for k in range(int(L * dens) + 5): t = r.random() * 4.99; q = p[int(t)].lerp(p[int(t) + 1], t % 1) + Vector((r.gauss(0, .10), -r.uniform(.0, .10), r.gauss(0, .05))); ms.append(np.array(Matrix.Translation(q) @ facing((r.uniform(-.5, .5), -1, r.uniform(.1, .8)), r.uniform(0, 6)) @ Matrix.Scale(leaf * r.uniform(.6, 1.3), 4))); cs.append(mixc(cols[0], cols[1], r.random()))
    for k in range(int((x1 - x0) * dens * 1.6)): q = Vector((r.uniform(x0, x1), y + r.uniform(-.05, .35), z + r.uniform(0, .12))); ms.append(np.array(Matrix.Translation(q) @ facing((r.uniform(-.5, .5), -.5, 1), r.uniform(0, 6)) @ Matrix.Scale(leaf * r.uniform(.6, 1.3), 4))); cs.append(mixc(cols[0], cols[1], r.random()))
    return obj('ivy', many(v, f, ms, cs), M(vcol=True, rough=.45, thin=.25, key='ivyleaf'))


def balustrade(x0, y0, x1, y1, z, mat, h=.95, gap=.42):
    """A low stone rail on turned posts."""
    a, b = Vector((x0, y0, 0)), Vector((x1, y1, 0)); L = (b - a).length; rz = math.atan2(y1 - y0, x1 - x0); c = (a + b) / 2; rbox((c.x, c.y, z), (L, .3, .14), mat, .02, (0, 0, rz)); rbox((c.x, c.y, z + h - .14), (L + .1, .34, .14), mat, .03, (0, 0, rz)); k = ('bal', mat.name, h)
    if k not in lib._ph: o = lathe([(.10, 0), (.10, .06), (.05, .12), (.11, .32), (.08, .5), (.05, .6), (.09, .66), (.09, .7)], mat, (0, 0, -99), 14, h - .26); o.data.transform(Matrix.Scale(h - .26, 4)); o.scale = (1, 1, 1); lib._ph[k] = o.data
    for i in range(int(L / gap)): p = a.lerp(b, (i + .5) / int(L / gap)); obj('b', lib._ph[k], None, (p.x, p.y, z + .13))


def brazier(x, y, z, s=1.0, mat=None, h=0, lit=True):
    """A bowl of fire, on a pillar if h is given."""
    from greek import fire, gold
    if h: from greek import column; column(x, y, z, h, .30 * s, mat, 'doric'); z += h
    lathe([(.10, 0), (.16, .06), (.10, .12), (.34, .26), (.44, .42), (.40, .42), (.28, .30), (.001, .28)], M('#8a5a26', metal=1, rough=.42, bump=.4, bscale=14) if not h else gold(), (x, y, z), 32, s)
    if lit: flames(x, y, z + .32 * s, s * .8)


def flames(x, y, z, s=1.0, n=13, seed=None, e=None):
    """Fire with real tongues, sharp at their tips."""
    r = random.Random(seed if seed is not None else int((x + y) * 37)); on = 1 if lib.NIGHT else .35
    for k, (c, q, w) in enumerate((('#ff4a10', 1.0, 2.6), ('#ff9426', .74, 3.6), ('#ffd873', .46, 5.5))):
        vs = []; fs = []
        for i in range(n):
            a = r.uniform(0, TAU); d = r.uniform(0, .20) * q; h = r.uniform(.45, 1.15) * q * (1.25 - d * 3); w0 = r.uniform(.06, .11) * q; bx, by = math.cos(a) * d, math.sin(a) * d; b = len(vs); sw = r.uniform(-.14, .14); m = 7
            for j in range(m + 1): t = j / m; ww = w0 * math.sin(math.pi * min(1, .28 + .72 * t)) ** .8 * (1.15 - t * .2) if j < m else 0; cx = bx + sw * t * t * 1.6 + .03 * math.sin(t * 7 + i); vs += [(cx - ww, by - k * .03, h * t), (cx, by - ww * .7 - k * .03, h * t), (cx + ww, by - k * .03, h * t)]
            for j in range(m): p = b + j * 3; fs += [(p, p + 1, p + 4, p + 3), (p + 1, p + 2, p + 5, p + 4)]
        obj('flame', mesh([(p[0] * s, p[1] * s, p[2] * s) for p in vs], fs, True), M('#000000', emit=w if lib.NIGHT else (.95, 1.25, 1.7)[k], ecol=c, rough=1, key='fl%d%s' % (k, lib.NIGHT)), (x, y, z))
    if lib.NIGHT or e: point((x, y - .25 * s, z + .5 * s), (e or 330) * s * s, '#ff9f42', .18 * s)
