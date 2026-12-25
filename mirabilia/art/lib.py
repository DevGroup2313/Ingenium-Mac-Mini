"""Mirabilia: the scene library.

Everything the painted places are made with: materials, shapes, plants, buildings, light and the camera, on Blender's
own Python module (pip install bpy==5.3.1). A scene is a function that takes `night` and builds itself; render.py runs
it and paint.py gives it its painted finish. Lengths are metres in a toy scale: a character stands about 1.7 tall.
"""
import bpy, math, random, os, json, urllib.request
import numpy as np
from mathutils import Vector, Matrix, Euler, noise as mn

TAU = math.tau
R = random.Random(1)
NR = np.random.default_rng(1)
CACHE = os.environ.get("MIRABILIA_CACHE", "/tmp/mirabilia-cache")
NIGHT = False
_mats = {}
FORE = []            # objects that belong to the foreground layer (a blurred leaf, a near column)


def reset(seed=1, night=False):
    global R, NR, NIGHT
    bpy.ops.wm.read_factory_settings(use_empty=True)
    R = random.Random(seed); NR = np.random.default_rng(seed); NIGHT = night
    _mats.clear(); FORE.clear(); _ph.clear()
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.world = bpy.data.worlds.new('w')
    return sc


def rgb(h, a=1.0):
    """'#rrggbb' in the screen's colours to linear light."""
    if not isinstance(h, str):
        return tuple(h) if len(h) == 4 else (*h, a)
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c], a)


def mixc(a, b, t):
    a, b = rgb(a), rgb(b)
    return tuple(a[i] * (1 - t) + b[i] * t for i in range(3)) + (1,)


# ---------------------------------------------------------------- materials
def M(col='#ffffff', rough=.6, metal=0, emit=0, ecol=None, trans=0, sss=0, coat=0, sheen=0, alpha=1,
      vary=0, col2=None, scale=3.0, contrast=.5, bump=0, bscale=8.0, ao=0, gz=None, vcol=False, thin=0, ior=1.45,
      stretch=None, wave=None, key=None):
    """A painted material. col2 mottles col by noise; vary shifts each object a little; gz=(low colour, z0, z1) grades it
    by height; ao deepens corners; thin lets light through a leaf; wave=(scale, distortion) gives veins or grain."""
    k = key or repr((col, rough, metal, emit, ecol, trans, sss, coat, sheen, alpha, vary, col2, scale, contrast, bump, bscale,
                     ao, gz, vcol, thin, ior, stretch, wave))
    if k in _mats:
        return _mats[k]
    m = bpy.data.materials.new('m%d' % len(_mats)); _mats[k] = m
    nt = m.node_tree
    if nt is None:
        m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links
    bs = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None) or N.new('ShaderNodeBsdfPrincipled')
    out = next((n for n in N if n.type == 'OUTPUT_MATERIAL'), None) or N.new('ShaderNodeOutputMaterial')
    L.new(bs.outputs[0], out.inputs[0])
    I = bs.inputs
    I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['IOR'].default_value = ior
    I['Transmission Weight'].default_value = trans; I['Alpha'].default_value = alpha
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08; I['Sheen Weight'].default_value = sheen
    if sss:
        I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (1, .5, .35); I['Subsurface Scale'].default_value = .12

    def mix(f, a, b, blend='MIX'):
        n = N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = blend
        for s, v in ((n.inputs[0], f), (n.inputs[6], a), (n.inputs[7], b)):
            if hasattr(v, 'links'): L.new(v, s)
            else: s.default_value = v
        return n.outputs[2]
    c = rgb(col)
    if vcol:
        at = N.new('ShaderNodeVertexColor'); at.layer_name = 'Col'; c = at.outputs[0]
    vec = None
    if col2 is not None or bump or wave:
        tc = N.new('ShaderNodeTexCoord'); vec = tc.outputs['Object']
        if stretch:
            mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L.new(vec, mp.inputs[0]); vec = mp.outputs[0]
    if col2 is not None:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 5; L.new(vec, n.inputs['Vector'])
        r = N.new('ShaderNodeMapRange'); w = .5 * (1 - contrast) * .6 + .02
        r.inputs[1].default_value = .5 - w; r.inputs[2].default_value = .5 + w; L.new(n.outputs[0], r.inputs[0])
        c = mix(r.outputs[0], c, rgb(col2))
    if wave:
        n = N.new('ShaderNodeTexWave'); n.inputs['Scale'].default_value = wave[0]; n.inputs['Distortion'].default_value = wave[1]; n.inputs['Detail'].default_value = 3
        L.new(vec, n.inputs['Vector']); c = mix(.35, c, mix(n.outputs[0], (.35, .35, .35, 1), (1, 1, 1, 1)), 'MULTIPLY')
    if gz:
        g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0])
        r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = gz[1]; r.inputs[2].default_value = gz[2]; L.new(s.outputs[2], r.inputs[0])
        c = mix(r.outputs[0], rgb(gz[0]), c)
    if vary:
        o = N.new('ShaderNodeObjectInfo'); h = N.new('ShaderNodeHueSaturation')
        r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value = .5 - vary * .12; r.inputs[4].default_value = .5 + vary * .12; L.new(o.outputs['Random'], r.inputs[0]); L.new(r.outputs[0], h.inputs['Hue'])
        r2 = N.new('ShaderNodeMapRange'); r2.inputs[3].default_value = 1 - vary * .6; r2.inputs[4].default_value = 1 + vary * .5; L.new(o.outputs['Random'], r2.inputs[0]); L.new(r2.outputs[0], h.inputs['Value'])
        if hasattr(c, 'links'): L.new(c, h.inputs['Color'])
        else: h.inputs['Color'].default_value = c
        c = h.outputs[0]
    if ao:
        a = N.new('ShaderNodeAmbientOcclusion'); a.samples = 4; a.inputs['Distance'].default_value = ao
        dark = mix(1.0, c, (.42, .30, .46, 1), 'MULTIPLY'); c = mix(a.outputs['AO'], dark, c)
    if hasattr(c, 'links'): L.new(c, I['Base Color'])
    else: I['Base Color'].default_value = c
    if emit:
        I['Emission Strength'].default_value = emit
        if ecol: I['Emission Color'].default_value = rgb(ecol)
        elif hasattr(c, 'links'): L.new(c, I['Emission Color'])
        else: I['Emission Color'].default_value = c
    if bump:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 6; L.new(vec, n.inputs['Vector'])
        b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = min(1, bump); b.inputs['Distance'].default_value = .08 * max(1, bump); L.new(n.outputs[0], b.inputs['Height']); L.new(b.outputs[0], I['Normal'])
    if thin:
        t = N.new('ShaderNodeBsdfTranslucent'); x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = thin
        if hasattr(c, 'links'): L.new(c, t.inputs[0])
        else: t.inputs[0].default_value = c
        L.new(bs.outputs[0], x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], out.inputs[0])
    return m


def glow(col, s=4.0):
    return M(col, emit=s, rough=.5)


def lamp(col='#ffc46b', day=.6, night=9.0):
    """A window, a lantern, a coal: a little by day, bright by night."""
    return M(col, emit=night if NIGHT else day, rough=.5)


GOLD = dict(metal=1, rough=.28)


# ---------------------------------------------------------------- meshes
def obj(name, me, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), fore=False):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = scale if hasattr(scale, '__len__') else (scale,) * 3
    if mat is not None:
        if len(me.materials) == 0: me.materials.append(mat)
        elif me.materials[0] is not mat: o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = mat
    if fore: FORE.append(o)
    return o


def mesh(v, f, smooth=False, cols=None, name='me'):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v], [], [tuple(q) for q in f])
    if cols is not None:
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.asarray(cols, np.float32).reshape(-1))
    if smooth: me.shade_smooth()
    me.update(); return me


def many(v, f, mats, cols=None, smooth=False, cols2=None, run=None):
    """One mesh holding a small shape many times over: v (n,3), f lists, mats (k,4,4), cols (k,4)."""
    v = np.asarray(v, float); k = len(mats); n = len(v); mats = np.asarray(mats, float)
    p = np.einsum('kij,nj->kni', mats[:, :3, :3], v) + mats[:, None, :3, 3]
    P = p.reshape(-1, 3)
    sizes = [len(q) for q in f]; flat = np.array([i for q in f for i in q]); nl = len(flat)
    loops = (flat[None, :] + (np.arange(k) * n)[:, None]).reshape(-1)
    me = bpy.data.meshes.new('many'); me.vertices.add(len(P)); me.vertices.foreach_set('co', P.astype(np.float32).reshape(-1))
    me.loops.add(len(loops)); me.loops.foreach_set('vertex_index', loops.astype(np.int32))
    st = np.cumsum([0] + sizes[:-1]); starts = (st[None, :] + (np.arange(k) * nl)[:, None]).reshape(-1)
    me.polygons.add(len(starts)); me.polygons.foreach_set('loop_start', starts.astype(np.int32))
    try: me.polygons.foreach_set('loop_total', np.tile(sizes, k).astype(np.int32))
    except Exception: pass
    if cols is not None:
        c = np.repeat(np.asarray(cols, np.float32), n, axis=0)
        if cols2 is not None: q = np.tile(np.clip(np.asarray(run, np.float32), 0, 1), k)[:, None]; c = c * (1 - q) + np.repeat(np.asarray(cols2, np.float32), n, axis=0) * q
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', c.reshape(-1))
    me.update(calc_edges=True); me.validate()
    if smooth: me.shade_smooth()
    return me


def mat4(loc=(0, 0, 0), rot=(0, 0, 0), s=1):
    m = Euler(rot).to_matrix().to_4x4()
    sc = s if hasattr(s, '__len__') else (s, s, s)
    return np.array(Matrix.Translation(loc) @ m @ Matrix.Diagonal((*sc, 1)))


def cube_vf():
    v = [(x, y, z) for z in (0, 1) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
    return v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


class Batch:
    """Thousands of simple solids in one mesh, each with its own colour: a city is one Batch."""
    def __init__(s): s.v = []; s.f = []; s.c = []; s.n = 0

    def add(s, v, f, col, x=0, y=0, z=0, rz=0):
        v = np.asarray(v, float); c, d = math.cos(rz), math.sin(rz)
        w = np.empty_like(v); w[:, 0] = v[:, 0] * c - v[:, 1] * d + x; w[:, 1] = v[:, 0] * d + v[:, 1] * c + y; w[:, 2] = v[:, 2] + z
        s.v.append(w); s.f += [tuple(i + s.n for i in q) for q in f]; s.c.append(np.tile(np.array(rgb(col), np.float32), (len(v), 1))); s.n += len(v)

    def box(s, x, y, z, sx, sy, sz, col, rz=0, top=1.0):
        v, f = cube_vf(); v = np.array(v, float); v[4:, :2] *= top; s.add(v * (sx, sy, sz), f, col, x, y, z, rz)

    def gable(s, x, y, z, sx, sy, h, col, rz=0, over=.12):
        a, b = sx / 2 + over, sy / 2 + over; t = .06
        s.add([(-a, -b, -t), (a, -b, -t), (a, b, -t), (-a, b, -t), (-a, 0, h), (a, 0, h)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (0, 3, 2, 1)], col, x, y, z, rz)

    def pyr(s, x, y, z, sx, sy, h, col, rz=0, top=0.0): s.box(x, y, z, sx, sy, h, col, rz, max(top, .001))

    def cyl(s, x, y, z, r, h, col, n=12, r2=None, rz=0):
        r2 = r if r2 is None else r2; a = np.arange(n) * TAU / n
        v = np.concatenate([np.stack([np.cos(a) * r, np.sin(a) * r, a * 0], 1), np.stack([np.cos(a) * r2, np.sin(a) * r2, a * 0 + h], 1)])
        s.add(v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))], col, x, y, z, rz)

    def dome(s, x, y, z, r, h, col, n=18, m=7, onion=0):
        v = []; f = []
        for j in range(m):
            t = j / m * math.pi / 2; q = math.cos(t) * r * (1 + onion * math.sin(t * 2) * .35)
            v += [(math.cos(i * TAU / n) * q, math.sin(i * TAU / n) * q, math.sin(t) * h) for i in range(n)]
        v.append((0, 0, h * (1 + onion * .4)))
        for j in range(m - 1): f += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
        f += [((m - 1) * n + i, (m - 1) * n + (i + 1) % n, m * n) for i in range(n)]
        s.add(v, f, col, x, y, z)

    def quad(s, p, col): s.add(p, [tuple(range(len(p)))], col)

    def build(s, mat=None, smooth=False, **k):
        if not s.n: return None
        me = mesh(np.concatenate(s.v), s.f, smooth, np.concatenate(s.c)); return obj('batch', me, mat or M(vcol=True, rough=.8, ao=.6), **k)


def rbox(loc, size, mat, bevel=.05, rot=(0, 0, 0), seg=3, **k):
    """A box with soft edges, its base at loc's height: the toy furniture."""
    v, f = cube_vf(); v = np.array(v, float) * size
    o = obj('rbox', mesh(v, f), mat, loc, rot, **k); b = o.modifiers.new('b', 'BEVEL'); b.width = min(bevel, min(size) * .49); b.segments = seg; b.limit_method = 'NONE'
    o.data.shade_smooth(); return o


def sphere(loc, r, mat, scale=(1, 1, 1), seg=40, rot=(0, 0, 0), **k):
    n, m = seg, seg // 2; v = [(0, 0, 1)]
    for j in range(1, m):
        t = math.pi * j / m; v += [(math.sin(t) * math.cos(i * TAU / n), math.sin(t) * math.sin(i * TAU / n), math.cos(t)) for i in range(n)]
    v.append((0, 0, -1)); e = len(v) - 1
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]
    for j in range(m - 2): f += [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for i in range(n)]
    f += [(e, 1 + (m - 2) * n + (i + 1) % n, 1 + (m - 2) * n + i) for i in range(n)]
    return obj('sph', mesh(v, f, True), mat, loc, rot, [r * s for s in scale], **k)


def lathe(prof, mat, loc=(0, 0, 0), n=48, scale=1, smooth=True, rot=(0, 0, 0), flute=0, **k):
    """Turn a profile [(radius, height), ...] about the upright: a vase, a column, a bell."""
    v = []; f = []
    for r, z in prof:
        for i in range(n):
            q = r * (1 - flute * (i % 2)) if flute else r
            v.append((q * math.cos(i * TAU / n), q * math.sin(i * TAU / n), z))
    for j in range(len(prof) - 1): f += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    f += [tuple(range(n - 1, -1, -1)), tuple(range((len(prof) - 1) * n, len(prof) * n))]
    return obj('lathe', mesh(v, f, smooth), mat, loc, rot, scale, **k)


def torus(loc, R0, r, mat, rot=(0, 0, 0), n=64, m=14, **k):
    v = [((R0 + r * math.cos(b)) * math.cos(a), (R0 + r * math.cos(b)) * math.sin(a), r * math.sin(b)) for a in np.arange(n) * TAU / n for b in np.arange(m) * TAU / m]
    f = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)]
    return obj('torus', mesh(v, f, True), mat, loc, rot, **k)


def tube(pts, r, mat, res=6, cyc=False, kind='NURBS', loc=(0, 0, 0), rot=(0, 0, 0), scale=1, **k):
    """A stem, a root, a rope: r is a number or one radius for each point."""
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 4; cu.resolution_u = res; cu.use_fill_caps = True
    s = cu.splines.new(kind); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        s.points[i].co = (*p, 1); s.points[i].radius = r[i] if hasattr(r, '__len__') else r
    s.use_cyclic_u = cyc
    if kind == 'NURBS': s.order_u = 4; s.use_endpoint_u = not cyc
    cu.materials.append(mat); o = bpy.data.objects.new('tube', cu); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = (scale,) * 3 if not hasattr(scale, '__len__') else scale
    if k.get('fore'): FORE.append(o)
    return o


def curl(c, r0, r1, turns, start=0, n=40, axis='xz', drift=(0, 0, 0)):
    """Points of a tendril's spiral, in a plane."""
    o = []
    for i in range(n):
        t = i / (n - 1); r = r0 + (r1 - r0) * t; a = start + turns * TAU * t; u, w = r * math.cos(a), r * math.sin(a)
        p = {'xz': (u, 0, w), 'xy': (u, w, 0), 'yz': (0, u, w)}[axis]; o.append(tuple(c[j] + p[j] + drift[j] * t for j in range(3)))
    return o


def extrude(poly, d, mat, loc=(0, 0, 0), rot=(0, 0, 0), bevel=0, scale=1, **k):
    """A flat outline [(x, z), ...] given depth d: a sign, a heart, a pediment."""
    n = len(poly); v = [(x, -d / 2, z) for x, z in poly] + [(x, d / 2, z) for x, z in poly]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    o = obj('ext', mesh(v, f), mat, loc, rot, scale, **k)
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
    return o


def heart(s=1, n=48):
    return [(s * .062 * 16 * math.sin(t) ** 3, s * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [TAU * i / n for i in range(n)]][::-1]


def star(r=1, r2=.45, n=5):
    return [((r if i % 2 == 0 else r2) * math.sin(i * math.pi / n), (r if i % 2 == 0 else r2) * math.cos(i * math.pi / n)) for i in range(2 * n)][::-1]


def text(s, mat, loc=(0, 0, 0), size=1, depth=.05, bevel=.01, rot=(math.pi / 2, 0, 0), font=None, align='CENTER', **k):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = s; cu.size = size; cu.extrude = depth; cu.bevel_depth = bevel; cu.align_x = align; cu.align_y = 'CENTER'
    if font: cu.font = bpy.data.fonts.load(font)
    cu.materials.append(mat); o = bpy.data.objects.new('text', cu); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    return o


# ---------------------------------------------------------------- the land
def fbm(x, y, s=1.0, o=5, seed=0):
    return mn.fractal(Vector((x * s + seed * 17.3, y * s - seed * 9.1, seed * 3.7)), 1.0, 2.0, o)


def terrain(fn, x0, x1, y0, y1, nx, ny, mat, **k):
    xs, ys = np.linspace(x0, x1, nx), np.linspace(y0, y1, ny)
    v = [(x, y, fn(x, y)) for y in ys for x in xs]
    f = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
    return obj('land', mesh(v, f, True), mat, **k)


def rock(loc, size, mat, seed=0, sub=4, rough=.35, flat=1.0, rot=0, **k):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    for v in bm.verts:
        p = v.co * 1.1 + Vector((seed * 3.1, seed * 7.7, seed)); d = mn.fractal(p * .9, 1, 2, 5) * rough + abs(mn.noise(p * 2.2)) * rough * .5
        v.co *= 1 + d
        for a in range(3): v.co[a] = v.co[a] * .82 + round(v.co[a] * 3.2) / 3.2 * .18     # a little faceted, as stone breaks
    me = bpy.data.meshes.new('rock'); bm.to_mesh(me); bm.free(); me.shade_smooth()
    s = size if hasattr(size, '__len__') else (size, size, size * flat)
    return obj('rock', me, mat, loc, (0, 0, rot), s, **k)


def puffs(loc, size, n, mat, seed=0, flat=.55, **k):
    """A heaped cloud: overlapping rounds, big in the middle and small at the edges."""
    r = random.Random(seed); v, f = _ico(3); ms = []
    for i in range(n):
        a = r.uniform(-1, 1); h = max(0, 1 - a * a); s = (.18 + .34 * h * r.uniform(.6, 1.15)); x = a * 1.0; z = r.uniform(0, h * flat); y = r.uniform(-.3, .3) * h
        ms.append(mat4((x, y, z), (0, 0, 0), (s, s * .8, s * .86)))
    return obj('cloud', many(v, f, ms, smooth=True), mat, loc, scale=size, **k)


_icoc = {}
def _ico(sub):
    if sub not in _icoc:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); bm.verts.ensure_lookup_table()
        _icoc[sub] = (np.array([v.co[:] for v in bm.verts]), [tuple(v.index for v in q.verts) for q in bm.faces]); bm.free()
    return _icoc[sub]


def water(z, size, col, deep=None, rough=.06, bump=.25, bscale=1.6, loc=(0, 0), emit=0, stretch=(1, 2.2, 1), metal=0, spec=1):
    v = [(-size, -size, 0), (size, -size, 0), (size, size, 0), (-size, size, 0)]
    m = M(col, rough=rough, col2=deep, scale=.25, contrast=.1, bump=bump, bscale=bscale, emit=emit, stretch=stretch, metal=metal, coat=1, key='water%s' % repr((z, size, col, deep, rough, bump, bscale, loc)))
    return obj('water', mesh(v, [(0, 1, 2, 3)]), m, (loc[0], loc[1], z))


# ---------------------------------------------------------------- plants
def leaf_vf(L=1.0, W=.4, fold=.12, curlz=.3, seg=5, tip=1.0):
    """A leaf along +y, creased at its midrib and bending down to its tip."""
    v = []; f = []
    for i in range(seg + 1):
        t = i / seg; w = W * .5 * math.sin(math.pi * min(1, t * .94 + .03)) ** (.75) * (1 - .25 * t * tip); z = -curlz * t * t * L
        v += [(-w, t * L, z + fold * w * 2), (0, t * L, z), (w, t * L, z + fold * w * 2)]
    for i in range(seg):
        a = i * 3; f += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    return np.array(v), f


def facing(n, spin=0.0):
    """A turn that lays a leaf's face along direction n."""
    q = Vector(n).to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(spin, 4, 'Z'); return q


def canopy(blobs, leaf=.28, density=60, mat=None, cols=('#4f8f3a', '#7dbb4a'), up=.35, seed=0, W=.55, **k):
    """A crown of leaves over rounded masses: blobs [(x, y, z, r), ...]."""
    r = random.Random(seed); v, f = leaf_vf(1, W, .15, .25, 2); ms = []; cs = []
    a, b = np.array(rgb(cols[0])), np.array(rgb(cols[1]))
    for (x, y, z, q) in blobs:
        for i in range(int(density * q * q * 6)):
            d = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(); rr = q * (r.uniform(.72, 1.03))
            p = Vector((x, y, z)) + d * rr; nn = (d + Vector((0, 0, up)) + Vector((r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(-.4, .4)))).normalized()
            s = leaf * r.uniform(.6, 1.25); m = Matrix.Translation(p) @ facing(nn, r.uniform(0, TAU)) @ Matrix.Scale(s, 4); ms.append(np.array(m))
            t = min(1, max(0, .5 + d.z * .42 + r.uniform(-.3, .3))); c = a * (1 - t) + b * t; cs.append((*c[:3], 1))
    return obj('crown', many(v, f, ms, cs), mat or M(vcol=True, rough=.55, thin=.35), **k)


def trunk(pts, r, col='#6b4a33', col2='#3f2a22', **k):
    return tube(pts, r, M(col, rough=.9, col2=col2, scale=5, bump=.8, bscale=9, stretch=(1, 1, .25)), **k)


def tree(x, y, z, h=4, spread=1.6, cols=('#3f7d3a', '#8fc552'), bark='#6b4a33', seed=0, leaf=.3, density=46, blobs=7, **k):
    r = random.Random(seed); b = []; tr = h * .055
    trunk([(x, y, z - .1), (x + r.uniform(-.1, .1), y, z + h * .3), (x + r.uniform(-.2, .2), y, z + h * .62)], [tr * 1.7, tr, tr * .6], bark, **k)
    for i in range(blobs):
        a = i * TAU / blobs * 1.62 + r.uniform(0, 1); d = spread * (.62 if i else 0) * r.uniform(.6, 1.05); q = spread * r.uniform(.42, .62)
        c = (x + math.cos(a) * d, y + math.sin(a) * d, z + h * .74 + r.uniform(-.12, .24) * h * (1 if i else .9)); b.append((*c, q))
        if i: trunk([(x, y, z + h * .45), ((x + c[0]) / 2, (y + c[1]) / 2, z + h * .6), c[:3]], [tr * .55, tr * .35, tr * .15], bark, **k)
    canopy(b, leaf, density, cols=cols, seed=seed, **k)


def cypress(x, y, z, h=4, w=.5, cols=('#1f4a34', '#4d8049'), seed=0, **k):
    r = random.Random(seed); b = []
    for i in range(9):
        t = i / 8; b.append((x + r.uniform(-.04, .04), y, z + h * (.08 + .86 * t), w * (.42 + .85 * math.sin(math.pi * min(1, t * .82 + .12)) * (1 - t * .55))))
    trunk([(x, y, z), (x, y, z + h * .2)], w * .16, **k); canopy(b, .2 * w / .5 + .04, 70 / max(.35, w) * .5, cols=cols, up=1.1, seed=seed, **k)


def olive(x, y, z, h=3, cols=('#5c7a58', '#b3c49a'), seed=0, **k):
    r = random.Random(seed); t = h * .1
    trunk([(x, y, z - .1), (x + .12 * h * r.choice((-1, 1)), y, z + h * .22), (x - .03 * h, y, z + h * .42), (x + r.uniform(-.1, .1) * h, y, z + h * .6)], [t * 1.6, t, t * .9, t * .5], '#8a7462', '#4c3d36', **k)
    b = [(x + r.uniform(-.34, .34) * h, y + r.uniform(-.25, .25) * h, z + h * r.uniform(.62, .92), h * r.uniform(.15, .25)) for _ in range(8)]
    canopy(b, h * .075, 90 / h * 1.6, cols=cols, seed=seed, W=.3, **k)


def palm(x, y, z, h=4, n=15, col=('#3d7a3c', '#a2c555'), seed=0, lean=.12, **k):
    r = random.Random(seed); lx = h * lean * r.uniform(-1, 1); top = (x + lx, y, z + h)
    trunk([(x, y, z), (x + lx * .2, y, z + h * .4), top], [h * .035, h * .024, h * .02], '#8d6d4a', '#5a4230', **k)
    v = []; f = []; cs = []
    for i in range(n):
        a = i * TAU / n + r.uniform(-.15, .15); up = r.uniform(.15, .95); L = h * r.uniform(.42, .56); pts = []
        for j in range(9):
            t = j / 8; pts.append(Vector((math.cos(a) * L * t, math.sin(a) * L * t, L * (up * t - 1.15 * t * t * (.6 + up * .4)))))
        side = Vector((-math.sin(a), math.cos(a), 0)); c = mixc(col[0], col[1], r.uniform(.1, 1))
        for j in range(1, 9):
            for s in (-1, 1):
                w = L * .2 * math.sin(math.pi * min(1, j / 9 + .06)) + .02; p = pts[j]; q = pts[j - 1]; b = len(v); d = (p - q).normalized() * w * .6
                v += [tuple(p), tuple(q), tuple(q + side * s * w + d + Vector((0, 0, -w * .42)))]; f.append((b, b + 1, b + 2)); cs += [c] * 3
    return obj('palm', mesh(v, f, False, cs), M(vcol=True, rough=.5, thin=.3), top, **k)


def grass(pts, h=.3, w=.03, cols=('#3c7a34', '#a9d45c'), seed=0, bend=.5, mat=None, **k):
    """Blades at each point (x, y, z)."""
    r = random.Random(seed); v = np.array([(-.5, 0, 0), (.5, 0, 0), (-.36, .12, .4), (.36, .12, .4), (-.2, .4, .75), (.2, .4, .75), (0, 1, 1)], float); f = [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 6)]; ms = []; cs = []
    for (x, y, z) in pts:
        s = h * r.uniform(.55, 1.3); ms.append(mat4((x, y, z), (0, 0, r.uniform(0, TAU)), (w * r.uniform(.7, 1.4), s * bend * r.uniform(.2, 1.2), s))); cs.append(mixc(cols[0], cols[1], r.random()))
    return obj('grass', many(v, f, ms, cs), mat or M(vcol=True, rough=.6, thin=.35), **k)


def flower(loc, r, col, core='#ffd84a', petals=8, rings=1, cup=.35, W=.55, rot=(0, 0, 0), col2=None, mat=None, stem=0, **k):
    """A bloom that opens upward; cup 0 is flat, 1 nearly closed."""
    v, f = leaf_vf(1, W, .25, -.25, 5, .2); ms = []; cs = []
    for q in range(rings):
        c = min(1.35, cup + q * .42); n = petals; s = r * (1 - q * .2)
        for i in range(n):
            ms.append(np.array(Matrix.Rotation(i * TAU / n + q * math.pi / n, 4, 'Z') @ Matrix.Rotation(c * 1.05, 4, 'X') @ Matrix.Scale(s, 4))); cs.append(mixc(col, col2 or col, q / max(1, rings - 1) if rings > 1 else (i % 2) * .35))
    o = obj('flower', many(v, f, ms, cs, True), mat or M(vcol=True, rough=.45, thin=.4, sss=.0, key='petal'), loc, rot, **k)
    sphere(Vector(loc) + Euler(rot).to_matrix() @ Vector((0, 0, r * .1)), r * .2, M(core, rough=.7, bump=.6, bscale=30), (1, 1, .7), 18, **k)
    if stem: tube([loc, (loc[0] + r * .1, loc[1], loc[2] - stem * .5), (loc[0], loc[1], loc[2] - stem)], r * .05, M('#4d8a3c', thin=.1), **k)
    return o


def mushroom(loc, h, r, cap='#d8432f', dots='#fff3df', stem='#f1e3c8', tilt=0, seed=0, glowing=0, gill='#e9cfa6', **k):
    q = random.Random(seed); m = M(cap, rough=.38, coat=.4, col2=mixc(cap, '#401018', .35), scale=2, contrast=.1, emit=glowing, sss=.15)
    lathe([(r * .2, 0), (r * .26, h * .05), (r * .15, h * .4), (r * .13, h * .8), (r * .2, h)], M(stem, rough=.7, sss=.3, col2='#cdb18a', scale=6, emit=glowing * .3), loc, 24, rot=(tilt, 0, 0), **k)
    top = Vector(loc) + Euler((tilt, 0, 0)).to_matrix() @ Vector((0, 0, h * .93))
    P = [(r * .16, .0), (r * .9, -r * .02), (r, r * .06), (r * .97, r * .2), (r * .8, r * .42), (r * .5, r * .6), (r * .2, r * .68), (.001, r * .69)]
    lathe(P[:2], M(gill, rough=.8, emit=glowing * .6), top, 48, rot=(tilt, 0, 0), **k); lathe(P[1:], m, top, 48, rot=(tilt, 0, 0), **k)
    if dots:
        for i in range(11):
            a = i * 2.4; t = .25 + .62 * ((i * .37) % 1); x = r * .97 * t; z = r * .69 * math.sqrt(max(0, 1 - (t * .98) ** 2)) + r * .012
            sphere(top + Euler((tilt, 0, 0)).to_matrix() @ Vector((math.cos(a) * x, math.sin(a) * x, z)), r * q.uniform(.06, .12), M(dots, rough=.7), (1, 1, .45), 14, rot=(tilt, 0, 0), **k)


# ---------------------------------------------------------------- free models from Poly Haven (CC0)
_ph = {}
def ph(aid, res='1k'):
    """Fetch a CC0 model once, bring it in, and return its parts for placing."""
    if aid in _ph: return _ph[aid]
    d = os.path.join(CACHE, 'ph', aid); g = os.path.join(d, aid + '.gltf')
    if not os.path.exists(g):
        os.makedirs(d, exist_ok=True); hd = {'User-Agent': 'Mozilla/5.0'}
        get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=hd), timeout=60).read()
        j = json.loads(get('https://api.polyhaven.com/files/' + aid))['gltf'][res]['gltf']
        for p, i in j['include'].items():
            t = os.path.normpath(os.path.join(d, p))
            if not t.startswith(d): raise ValueError('path outside its folder: ' + p)
            os.makedirs(os.path.dirname(t), exist_ok=True); open(t, 'wb').write(get(i['url']))
        open(g, 'wb').write(get(j['url']))
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g); new = [o for o in bpy.data.objects if o not in old]
    bpy.context.view_layer.update(); parts = [(o.data, np.array(o.matrix_world)) for o in new if o.type == 'MESH']; names = [o.name for o in new if o.type == 'MESH']
    for o in new: bpy.data.objects.remove(o)
    _ph[aid] = {'parts': parts, 'names': names}; return _ph[aid]


def put(aid, loc, scale=1, rz=0, part=None, rot=None, fore=False, tint=None):
    """Stand a Poly Haven model at loc; part picks one of a set."""
    a = ph(aid); P = a['parts'] if part is None else [a['parts'][part % len(a['parts'])]]
    out = []
    for me, m in P:
        o = bpy.data.objects.new(aid, me); bpy.context.scene.collection.objects.link(o)
        base = Matrix(m.tolist())
        if part is not None: base = Matrix.Diagonal((*base.to_scale(), 1)) if True else base; base = Matrix(m.tolist()).to_3x3().to_4x4()
        o.matrix_world = Matrix.Translation(loc) @ Euler(rot or (0, 0, rz)).to_matrix().to_4x4() @ Matrix.Scale(scale, 4) @ base; out.append(o)
        if fore: FORE.append(o)
    return out


# ---------------------------------------------------------------- light, camera
def sky(top, low, s=1.0, ground=None):
    """The light of the whole sky (it lights the scene; the picture's own sky is painted apart)."""
    w = bpy.context.scene.world; nt = w.node_tree
    if nt is None: w.use_nodes = True; nt = w.node_tree
    N, L = nt.nodes, nt.links; N.clear(); o = N.new('ShaderNodeOutputWorld'); b = N.new('ShaderNodeBackground'); g = N.new('ShaderNodeTexCoord'); p = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB')
    L.new(g.outputs['Generated'], p.inputs[0]); m = N.new('ShaderNodeMapRange'); m.inputs[1].default_value = -1; L.new(p.outputs[2], m.inputs[0]); L.new(m.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].position = .42; e[0].color = rgb(ground or mixc(low, '#5a4a40', .6)); e[1].position = .5; e[1].color = rgb(low); x = e.new(.85); x.color = rgb(top)
    L.new(r.outputs[0], b.inputs[0]); b.inputs[1].default_value = s; L.new(b.outputs[0], o.inputs[0])


def sun(az, el, e, col='#fff1d6', soft=1.5):
    """From azimuth az (0 is behind the picture, 90 its right) and height el, in degrees."""
    li = bpy.data.lights.new('sun', 'SUN'); li.energy = e; li.color = rgb(col)[:3]; li.angle = math.radians(soft); o = bpy.data.objects.new('sun', li); bpy.context.scene.collection.objects.link(o)
    a, b = math.radians(az), math.radians(el); d = Vector((math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o


def point(loc, e, col='#ffb45e', r=.1):
    li = bpy.data.lights.new('p', 'POINT'); li.energy = e; li.color = rgb(col)[:3]; li.shadow_soft_size = r; o = bpy.data.objects.new('p', li); bpy.context.scene.collection.objects.link(o); o.location = loc; return o


def area(loc, to, size, e, col='#ffffff', seen=False):
    li = bpy.data.lights.new('a', 'AREA'); li.energy = e; li.color = rgb(col)[:3]; li.size = size; o = bpy.data.objects.new('a', li); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(loc) - Vector(to)).to_track_quat('Z', 'Y').to_euler(); o.visible_camera = seen; return o


def spot(loc, to, e, col='#ffffff', ang=40, blend=.6, r=.2):
    li = bpy.data.lights.new('s', 'SPOT'); li.energy = e; li.color = rgb(col)[:3]; li.spot_size = math.radians(ang); li.spot_blend = blend; li.shadow_soft_size = r; o = bpy.data.objects.new('s', li); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(loc) - Vector(to)).to_track_quat('Z', 'Y').to_euler(); return o


def cam(loc, to, lens=35, focus=None, f=2.8, ortho=None, shift=(0, 0), mist=(20, 120)):
    c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); sc = bpy.context.scene; sc.collection.objects.link(o); sc.camera = o; o.location = loc
    o.rotation_euler = (Vector(loc) - Vector(to)).to_track_quat('Z', 'Y').to_euler(); c.lens = lens; c.clip_end = 5000; c.shift_x, c.shift_y = shift
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    if focus is not None: c.dof.use_dof = True; c.dof.focus_distance = focus; c.dof.aperture_fstop = f
    sc.world.mist_settings.start = mist[0]; sc.world.mist_settings.depth = mist[1]; sc.world.mist_settings.falloff = 'LINEAR'; return o


def shoot(path, w=1600, h=900, spp=16, bounces=5, only=None, crop=None):
    """Render to a many-layered EXR (picture, alpha, mist). only='main' or 'fore' picks a layer."""
    sc = bpy.context.scene; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True
    c.max_bounces = bounces; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 5; c.transparent_max_bounces = 6; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4
    r = sc.render; r.resolution_x = w; r.resolution_y = h; r.resolution_percentage = 100; r.film_transparent = True; r.use_file_extension = False; r.use_border = bool(crop); r.use_crop_to_border = bool(crop)
    if crop: r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = crop[0], crop[1], 1 - crop[3], 1 - crop[2]
    if only:
        f = {o.name for o in FORE}                       # (a plain list: Blender rebuilds all_objects while it is being changed)
        for o in list(bpy.data.objects):
            if o.type in ('LIGHT', 'CAMERA'): continue
            o.hide_render = (o.name in f) if only == 'main' else (o.name not in f)
    vl = sc.view_layers[0]; vl.use_pass_mist = True; vl.use_pass_z = True
    s = r.image_settings
    try: s.media_type = 'MULTI_LAYER_IMAGE'
    except Exception: pass
    s.file_format = 'OPEN_EXR_MULTILAYER'; s.color_depth = '16'; r.filepath = path
    bpy.ops.render.render(write_still=True)


def frame(d, nrm=(0, 0, 1), loc=(0, 0, 0), s=1.0):
    """A turn that lays a leaf along d with its face toward nrm."""
    d = Vector(d).normalized(); x = d.cross(Vector(nrm)); x = x.normalized() if x.length > 1e-6 else Vector((1, 0, 0)); z = x.cross(d); m = np.eye(4); m[:3, 0] = np.array(x) * s; m[:3, 1] = np.array(d) * s; m[:3, 2] = np.array(z) * s; m[:3, 3] = loc; return m


def fern(x, y, z, L=1.6, n=9, cols=('#2f6f34', '#9ad25a'), seed=0, up=1.15, spread=TAU, face=0, **k):
    """Fronds arching from one root."""
    r = random.Random(seed); v, f = leaf_vf(1, .3, .1, .18, 3); ms = []; cs = []
    for i in range(n):
        a = face + (i / n - .5) * spread + r.uniform(-.2, .2); l = L * r.uniform(.75, 1.15); out = Vector((math.cos(a), math.sin(a), 0)); side = Vector((-math.sin(a), math.cos(a), 0)); c = mixc(cols[0], cols[1], r.uniform(.1, 1)); u = up * r.uniform(.8, 1.2)
        P = lambda t: Vector((x, y, z)) + out * (l * (t * .85 + .1 * t * t)) + Vector((0, 0, l * (u * t - 1.02 * u * t ** 2.3)))
        tube([P(t / 7) for t in range(8)], [L * .012 * (1.1 - t / 7) for t in range(8)], M('#5d8a3a', key='rib'), 4, **k)
        for j in range(2, 25):
            t = j / 25; p = P(t); d = (P(t + .02) - p).normalized(); w = l * .34 * math.sin(math.pi * min(1, t * .86 + .1)) ** .8
            for q in (-1, 1): e = (side * q + d * .45 + Vector((0, 0, -.12))).normalized(); ms.append(frame(e, d.cross(side) * 1, p, w)); cs.append(c)
    return obj('fern', many(v, f, ms, cs), M(vcol=True, rough=.55, thin=.4, key='leafy'), **k)


def bigleaf(loc, L, W, col='#3f8f45', vein='#b8e07a', rot=(0, 0, 0), curlz=.35, fold=.16, seed=0, edge=0, dark=None, **k):
    """One large leaf with its veins."""
    nx, ny = 17, 34; v = []; cs = []; a, b, dk = np.array(rgb(col)), np.array(rgb(vein)), np.array(rgb(dark or mixc(col, '#0c2a30', .5)))
    for j in range(ny):
        t = j / (ny - 1); w = W * .5 * (math.sin(math.pi * min(1, t ** .8 * .97 + .02)) ** .7) * (1 - .18 * t)
        for i in range(nx):
            s = i / (nx - 1) * 2 - 1; e = 1 + edge * math.sin(t * 40 + seed) * abs(s) ** 6; q = abs((t * 8.5 - abs(s) * 2.3) % 1 - .5) * 2
            v.append((s * w * e, t * L, -curlz * L * t * t + fold * abs(s) * w * 1.4 - .05 * W * q * abs(s) + .03 * W * math.sin(t * 9 + seed) * s)); g = max(math.exp(-(s * 14) ** 2), .75 * max(0, (1 - q) * 6 - 5) * (1 - abs(s) * .5)); cc = a * (1 - g * .75) + b * g * .75; cc = cc * (1 - .35 * abs(s) ** 3) + dk * .35 * abs(s) ** 3; cs.append((*cc[:3], 1))
    f = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
    return obj('bigleaf', mesh(v, f, True, cs), M(vcol=True, rough=.4, thin=.38, key='bigleaf'), loc, rot, **k)


def lilypad(x, y, r, rz=0, col='#4f9a48', z=.03, rim='#a8d66a', notch=.42, lip=.07, **k):
    n, m = 60, 8; v = [(0, 0, 0)]; cs = [rgb(mixc(col, rim, .6))]; q = random.Random(int(x * 91 + y * 37))
    for j in range(1, m + 1):
        t = j / m
        for i in range(n + 1): a = notch / 2 + (TAU - notch) * i / n; w = r * t * (1 + .03 * math.sin(a * 5 + x)); v.append((w * math.cos(a), w * math.sin(a), lip * r * max(0, t - .72) ** 1.5 * 6)); g = max(0, math.cos(a * 13)) ** 14 * .55 * (1 - t * .4) + max(0, t - .86) * 4; cs.append(mixc(col, rim, min(1, g)))
    w = n + 1; f = [(0, 1 + i, 2 + i) for i in range(n)] + [(1 + (j - 1) * w + i, 1 + j * w + i, 2 + j * w + i, 2 + (j - 1) * w + i) for j in range(1, m) for i in range(n)]
    return obj('pad', mesh(v, f, True, cs), M(vcol=True, rough=.28, coat=.35, thin=.12, key='pad'), (x, y, z), (0, 0, rz), **k)


def lotus(loc, r, tip='#f0569b', base='#fff0e4', rings=4, petals=9, openn=.25, rot=(0, 0, 0), core='#ffcf4d', W=.46, **k):
    v, f = leaf_vf(1, W, .34, -.42, 7, .1); run = np.clip(v[:, 1], 0, 1) ** 1.3; ms = []; a = []; b = []
    for q in range(rings):
        c = openn + (1.22 - openn) * (q / max(1, rings - 1)) ** .85; s = r * (1 - .13 * q)
        for i in range(petals - q): ms.append(np.array(Matrix.Rotation(i * TAU / (petals - q) + q * .37, 4, 'Z') @ Matrix.Rotation(c, 4, 'X') @ Matrix.Scale(s, 4))); a.append(rgb(base)); b.append(rgb(tip))
    me = many(v, f, ms, a, True, b, run); o = obj('lotus', me, M(vcol=True, rough=.4, thin=.42, key='petal2'), loc, rot, **k)
    T = Euler(rot).to_matrix(); lathe([(.001, 0), (r * .16, .02 * r), (r * .2, r * .2), (r * .14, r * .22), (.001, r * .2)], M(core, rough=.6, emit=.25), Vector(loc) + T @ Vector((0, 0, r * .06)), 20, rot=rot, **k)
    for i in range(26): t = i * 2.4; tube([Vector(loc) + T @ Vector((math.cos(t) * r * .12, math.sin(t) * r * .12, r * .1)), Vector(loc) + T @ Vector((math.cos(t) * r * .26, math.sin(t) * r * .26, r * (.34 + .05 * (i % 3))))], r * .012, M('#ffb62e', emit=.3, key='stamen'), 2, kind='POLY', **k)
    return o


def bigtrunk(x, y, r, h, seed=0, col='#7a553d', low='#38242e', roots=6, moss='#5f7d35', mz=1.4, flare=1.5, taper=.4, lean=(0, 0), n=110, m=46, phase=None, **k):
    """An old tree's foot: ridged bark, spreading roots, moss at the ground."""
    v = []; e = seed * 1.7
    for j in range(m + 1):
        t = (j / m) ** 1.6; z = h * t - .3
        for i in range(n):
            a = i * TAU / n; c, s = math.cos(a), math.sin(a); g = mn.noise(Vector((c * 1.6, s * 1.6, t * 2.5 + e))); fl = flare * math.exp(-z * 1.15 / (r * .9)) * max(0, .42 + .58 * math.cos(a * roots + (e if phase is None else phase) + g * (1.2 if phase is None else .4))) ** 1.5; rid = .055 * math.sin(a * 21 + g * 5) + .15 * mn.noise(Vector((c * 2.4, s * 2.4, t * 5 + e)))
            q = r * (1 - taper * t) * (1 + rid + fl); v.append((x + lean[0] * z + c * q, y + lean[1] * z + s * q, z - fl * .06 * r))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)]
    return obj('trunk', mesh(v, f, True), M(col, rough=.9, col2=low, scale=2.2, contrast=.3, bump=1.6, bscale=3.2, stretch=(1, 1, .22), gz=(moss, -.2, mz) if moss else None, ao=.5), **k)


def crystal(x, y, z, h, r, mat, lean=(0, 0), **k):
    lathe([(r * .7, 0), (r, h * .15), (r * .92, h * .72), (.001, h)], mat, (x, y, z), 6, smooth=False, rot=(lean[0], lean[1], random.Random(int(x * 77 + y * 13)).uniform(0, 3)), **k)


def dandelion(loc, r, n=150, **k):
    """A dandelion clock: a ball of small stars on hairs."""
    v = []; f = []; g = math.pi * (3 - math.sqrt(5)); m = M('#fffdf4', emit=.35, rough=.9, thin=.5)
    for i in range(n):
        z = 1 - 2 * (i + .5) / n; q = math.sqrt(1 - z * z); d = Vector((q * math.cos(g * i), q * math.sin(g * i), z)); a = d.orthogonal().normalized(); b = d.cross(a); p = d * r * .8; e = len(v); w = r * .006; v += [tuple(d * r * .1 - a * w), tuple(d * r * .1 + a * w), tuple(p + a * w), tuple(p - a * w)]; f.append((e, e + 1, e + 2, e + 3))
        for j in range(9): t = j * TAU / 9; u = (a * math.cos(t) + b * math.sin(t)); s = d.cross(u) * w * 1.1; tip = d * r * .98 + u * r * .19; e = len(v); v += [tuple(p - s), tuple(p + s), tuple(tip)]; f.append((e, e + 1, e + 2))
    obj('clock', mesh(v, f), m, loc, **k); sphere(loc, r * .12, M('#a98a5a', rough=.9), seg=16, **k)
