"""Trees and plants for the Caribbean places of the Quiet Screen (Blender 4.5), 13 December 2026.

Seen from three hundred metres to ten kilometres, a tree is a few pixels to a hundred and fifty pixels tall in the band, so each
crown is built of leaves: small leaf blades in clusters, most of them near the clusters' surfaces, so that its outline is broken,
light passes between them and the crown shades itself, as a real crown does.

  broadleaf(coll, n)   rounded crowns of the moist and dry forests of Hispaniola, in several greens
  ceiba(coll, n)       a tall emergent tree with a broad, flat crown
  royal_palm(coll, n)  Roystonea: a smooth pale grey trunk, a green crownshaft, a crown of plumed fronds (native to Hispaniola)
  coconut(coll, n)     Cocos nucifera: a leaning ringed trunk and arching fronds with hanging leaflets
                       (in the Caribbean from the sixteenth century; never for the Taino town)
  thatch_palm(coll, n) Coccothrinax: a slender trunk and a round head of fan leaves (native to Hispaniola)
  seagrape(coll, n)    Coccoloba uvifera: low spreading shrubs of round leaves at the top of the beach (native)
  banana(coll, n)      banana plants (brought by the Spanish; for the places of the last five centuries only)
Each pattern stands at the origin, its base at z=0, its size in metres; scatter() turns and sizes them."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
import land_common as LC


def _join(name, parts, coll):
    """parts: list of (bmesh, material); one object with a material slot for each"""
    me = bpy.data.meshes.new(name); big = bmesh.new(); mats = []
    for bm, m in parts:
        if m not in mats:
            mats.append(m)
        idx = mats.index(m)
        tmp = bpy.data.meshes.new("_t"); bm.to_mesh(tmp); bm.free()
        for p in tmp.polygons:
            p.material_index = idx; p.use_smooth = True
        big.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    big.to_mesh(me); big.free()
    for m in mats:
        me.materials.append(m)
    o = bpy.data.objects.new(name, me); coll.objects.link(o)
    return o


def _cyl(r0, r1, h, loc=(0, 0, 0), seg=6, bend=(0.0, 0.0)):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=seg, radius1=r0, radius2=r1, depth=h)
    for v in bm.verts:
        t = (v.co.z + h / 2) / h
        v.co = Vector((v.co.x + bend[0] * t * t * h, v.co.y + bend[1] * t * t * h, v.co.z + h / 2)) + Vector(loc)
    return bm


def _branch(p0, p1, r0, r1, seg=5):
    """a tapered limb from p0 to p1"""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=seg, radius1=r0, radius2=r1, depth=L)
    rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation((p0 + p1) / 2) @ rot, verts=bm.verts)
    return bm


def _leaves(bm, centre, radius, n, size, rnd, squash=1.0, up=0.45, shell=0.55, aspect=0.55):
    """n leaf blades (rhombi) in a sphere of `radius` about `centre`, most of them near its surface, facing outward and up"""
    c = Vector(centre)
    for _ in range(n):
        z = rnd.uniform(-1.0, 1.0); a = rnd.uniform(0.0, 2 * math.pi); s = math.sqrt(max(0.0, 1 - z * z))
        d = Vector((s * math.cos(a), s * math.sin(a), z))
        r = radius * (1.0 - shell * rnd.random() ** 2)
        p = c + Vector((d.x * r, d.y * r, d.z * r * squash))
        nrm = (d * (1.0 - up) + Vector((0, 0, up))).normalized()
        t1 = nrm.orthogonal().normalized(); t2 = nrm.cross(t1)
        ang = rnd.uniform(0, 2 * math.pi); u = t1 * math.cos(ang) + t2 * math.sin(ang); v = nrm.cross(u)
        L = size * rnd.uniform(0.7, 1.3); W = L * aspect
        q = [bm.verts.new(p - u * (L / 2)), bm.verts.new(p - v * (W / 2)), bm.verts.new(p + u * (L / 2)), bm.verts.new(p + v * (W / 2))]
        bm.faces.new(q)
    return bm


FOLIAGE = {}


def foliage(name, greens, translucent=0.22, rough=0.55, bloom=None):
    """leaves: their green wanders across the crown (a noise) and from tree to tree (each instance's own random number);
    a little light passes through them. bloom = (fraction, flower colours): that fraction of the trees (by their own random
    number) is in flower, the flowers over most of the crown (18 December: a flamboyant in every tree of its kind was too many)"""
    if name in FOLIAGE:
        return FOLIAGE[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, Lk = nt.nodes, nt.links
    b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = 0.35
    tc = N.new("ShaderNodeTexCoord"); oi = N.new("ShaderNodeObjectInfo")
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.6; nz.inputs["Detail"].default_value = 3.0
    Lk.new(tc.outputs["Object"], nz.inputs["Vector"])
    m1 = N.new("ShaderNodeMath"); m1.operation = 'MULTIPLY'; m1.inputs[1].default_value = 0.55
    Lk.new(oi.outputs["Random"], m1.inputs[0])
    m2 = N.new("ShaderNodeMath"); m2.operation = 'MULTIPLY_ADD'; m2.inputs[1].default_value = 0.6
    Lk.new(nz.outputs["Fac"], m2.inputs[0]); Lk.new(m1.outputs[0], m2.inputs[2])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    while len(cr.elements) < len(greens):
        cr.elements.new(0.5)
    for i, c in enumerate(greens):
        cr.elements[i].position = 0.2 + 0.7 * i / max(1, len(greens) - 1); cr.elements[i].color = tuple(c) + (1.0,)
    Lk.new(m2.outputs[0], ramp.inputs["Fac"])
    col = ramp.outputs["Color"]
    if bloom:
        frac, flowers = bloom
        fr = N.new("ShaderNodeValToRGB"); fc = fr.color_ramp
        while len(fc.elements) < len(flowers):
            fc.elements.new(0.5)
        for i, c in enumerate(flowers):
            fc.elements[i].position = 0.25 + 0.5 * i / max(1, len(flowers) - 1); fc.elements[i].color = tuple(c) + (1.0,)
        Lk.new(nz.outputs["Fac"], fr.inputs["Fac"])
        on = N.new("ShaderNodeMath"); on.operation = 'GREATER_THAN'; on.inputs[1].default_value = 1.0 - frac   # this tree flowers
        Lk.new(oi.outputs["Random"], on.inputs[0])
        nz2 = N.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 2.2; nz2.inputs["Detail"].default_value = 2.0
        Lk.new(tc.outputs["Object"], nz2.inputs["Vector"])
        most = N.new("ShaderNodeMath"); most.operation = 'GREATER_THAN'; most.inputs[1].default_value = 0.36   # the leaves between
        Lk.new(nz2.outputs["Fac"], most.inputs[0])
        k = N.new("ShaderNodeMath"); k.operation = 'MULTIPLY'; Lk.new(on.outputs[0], k.inputs[0]); Lk.new(most.outputs[0], k.inputs[1])
        mx = N.new("ShaderNodeMix"); mx.data_type = 'RGBA'
        Lk.new(k.outputs[0], mx.inputs["Factor"]); Lk.new(col, mx.inputs[6]); Lk.new(fr.outputs["Color"], mx.inputs[7])
        col = mx.outputs[2]
    Lk.new(col, b.inputs["Base Color"])
    tr = N.new("ShaderNodeBsdfTranslucent"); Lk.new(col, tr.inputs["Color"])
    mix = N.new("ShaderNodeMixShader"); mix.inputs["Fac"].default_value = translucent
    out = N["Material Output"]
    Lk.new(b.outputs[0], mix.inputs[1]); Lk.new(tr.outputs[0], mix.inputs[2]); Lk.new(mix.outputs[0], out.inputs["Surface"])
    FOLIAGE[name] = m; LC.MATS[name] = m
    return m


def bark(name="bark", color=(0.10, 0.08, 0.06)):
    if name in LC.MATS:
        return LC.MATS[name]
    return LC.varied(name, [color, tuple(c * 0.75 for c in color), tuple(min(1, c * 1.2) for c in color)], scale=0.3, rough=0.9)


GREENS = [
    [(0.030, 0.075, 0.022), (0.050, 0.110, 0.030), (0.075, 0.140, 0.040)],     # deep moist forest
    [(0.055, 0.115, 0.028), (0.085, 0.155, 0.045), (0.120, 0.185, 0.055)],     # brighter
    [(0.065, 0.100, 0.032), (0.095, 0.130, 0.048), (0.125, 0.150, 0.065)],     # olive, the drier slopes
    [(0.035, 0.090, 0.040), (0.055, 0.120, 0.055), (0.085, 0.160, 0.065)],     # blue-green
    [(0.080, 0.105, 0.040), (0.110, 0.130, 0.055), (0.140, 0.150, 0.075)],     # grey-olive scrub of the dry ridges
    [(0.085, 0.150, 0.030), (0.130, 0.200, 0.045), (0.180, 0.240, 0.060)],     # 18 Dec: young leaves, yellow-green (mango, breadfruit)
    [(0.070, 0.105, 0.030), (0.095, 0.135, 0.040), (0.120, 0.160, 0.050)],     # 18 Dec: a flamboyant's fine leaves (Delonix regia)
    [(0.110, 0.130, 0.085), (0.150, 0.170, 0.115), (0.200, 0.215, 0.150)],     # 18 Dec: trumpet trees (Cecropia), silvery
]
FLAMBOYANT = (0.25, [(0.46, 0.050, 0.016), (0.58, 0.120, 0.024)])               # a quarter of them in flower, scarlet to orange


def broadleaf(coll, n=8, seed=11, H=(8.0, 16.0), greens=(0, 1, 2, 3), low=0.0, name="broadleaf"):
    """a rounded crown of leaf clusters, low and broad over a short trunk and a few limbs (in the forest the crowns touch);
    `low` (0 to 1) brings the leaves down the sides, as on a tree at the forest's open edge, so that no bare trunk shows"""
    out = []
    for i in range(n):
        rnd = random.Random(seed + i * 7)
        h = rnd.uniform(*H); R = h * rnd.uniform(0.36, 0.5) * (1 + 0.25 * low); Rz = R * rnd.uniform(0.62, 0.8); zc = h - Rz
        gi = greens[i % len(greens)]
        g = foliage("leaf%d" % gi, GREENS[gi], bloom=FLAMBOYANT if gi == 6 else None)
        wood = [(_cyl(0.06 * R, 0.035 * R, zc * 0.85, seg=6), bark())]
        lv = bmesh.new()
        _leaves(lv, (0, 0, zc), R * 0.66, 520, 0.11 * R, rnd, squash=Rz / R, shell=0.35)
        for k in range(rnd.randint(16, 22)):
            th = math.acos(rnd.uniform(-0.45, 1.0)); ph = rnd.uniform(0, 2 * math.pi); s = rnd.uniform(0.6, 0.92)
            c = (R * math.sin(th) * math.cos(ph) * s, R * math.sin(th) * math.sin(ph) * s, zc + Rz * math.cos(th) * s)
            _leaves(lv, c, R * rnd.uniform(0.28, 0.42), 230, 0.11 * R, rnd, squash=0.85)
            if k < 6:
                wood.append((_branch((0, 0, zc * 0.6), (c[0] * 0.8, c[1] * 0.8, c[2] * 0.95), 0.035 * R, 0.012 * R), bark()))
        for k in range(int(round(14 * low))):                 # the leaves down the sides, to near the ground
            a = rnd.uniform(0, 2 * math.pi); s = rnd.uniform(0.55, 0.95); zz = rnd.uniform(h * 0.12, zc)
            c = (R * s * math.cos(a), R * s * math.sin(a), zz)
            _leaves(lv, c, R * rnd.uniform(0.26, 0.38), 200, 0.11 * R, rnd, squash=0.8)
        out.append(_join("%s%d" % (name, i), wood + [(lv, g)], coll))
    return out


def ceiba(coll, n=2, seed=91):
    """Ceiba pentandra: a tall straight grey trunk and a broad flat crown standing over the forest"""
    out = []
    for i in range(n):
        rnd = random.Random(seed + i)
        h = rnd.uniform(28, 36); g = foliage("leaf1", GREENS[1]); R = h * 0.42; zc = h * 0.86
        wood = [(_cyl(1.1, 0.5, zc, seg=8), bark("ceibabark", (0.33, 0.31, 0.27)))]
        lv = bmesh.new()
        for k in range(16):
            a = 2 * math.pi * k / 16 + rnd.uniform(-0.2, 0.2); d = R * rnd.uniform(0.25, 0.85)
            c = (d * math.cos(a), d * math.sin(a), zc + rnd.uniform(-1.0, 2.0))
            _leaves(lv, c, R * rnd.uniform(0.22, 0.3), 260, 0.5, rnd, squash=0.5)
            if k % 2 == 0:
                wood.append((_branch((0, 0, zc - 3), (c[0] * 0.85, c[1] * 0.85, c[2] - 0.5), 0.35, 0.12), bark("ceibabark")))
        out.append(_join("ceiba%d" % i, wood + [(lv, g)], coll))
    return out


def _frond(length, droop, width, yaw, pitch, base, seg=7, leaflets=40, hang=0.45, plume=0.0, seed=0, leaf_w=0.16):
    """a pinnate palm frond: a rachis rising at its pitch and arching down, with narrow leaflets on both sides along it (longest
    in the middle); `hang` lets them droop (the coconut's), `plume` sets them in several planes (the royal palm's plume)"""
    rnd = random.Random(seed)
    bm = bmesh.new()

    def P(t):
        return Vector((length * t, 0.0, math.sin(pitch) * length * t - droop * length * t * t))

    rows = []
    for s in range(seg + 1):
        t = s / seg; c = P(t); w = 0.04 * (1.2 - t)
        rows.append((bm.verts.new(c + Vector((0, -w, 0))), bm.verts.new(c + Vector((0, w, 0)))))
    for s in range(seg):
        a, b = rows[s], rows[s + 1]
        bm.faces.new((a[0], b[0], b[1], a[1]))
    up = Vector((0, 0, 1))
    for k in range(leaflets):
        t = 0.08 + 0.9 * (k + rnd.random() * 0.5) / leaflets
        p = P(t); tg = (P(min(1.0, t + 0.02)) - P(max(0.0, t - 0.02))).normalized()
        ll = width * 2.0 * (0.35 + 0.65 * math.sin(math.pi * min(1.0, t * 1.1)))
        for side in (-1, 1):
            j = (k + (1 if side > 0 else 0)) % 3
            h = hang + plume * (1.0 if j == 0 else (-0.6 if j == 1 else 0.0))
            d = (tg * 0.55 + Vector((0, side * 0.85, 0)) - up * h).normalized()
            wv = d.cross(up)
            wv = (wv if wv.length > 1e-4 else Vector((1, 0, 0))).normalized() * leaf_w
            v = [bm.verts.new(p - wv * 0.35), bm.verts.new(p + d * ll * 0.45 + wv * 0.5), bm.verts.new(p + d * ll),
                 bm.verts.new(p + d * ll * 0.45 - wv * 0.5)]
            bm.faces.new(v)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(base)) @ Matrix.Rotation(yaw, 4, 'Z'), verts=bm.verts)
    return bm


def _blade(length, droop, width, yaw, pitch, base, seg=6, fold=0.05):
    """a broad undivided leaf (the banana's), a strip bent down along its length"""
    bm = bmesh.new(); rows = []
    for s in range(seg + 1):
        t = s / seg; x = length * t; z = math.sin(pitch) * length * t - droop * length * t * t
        w = width * math.sin(math.pi * min(1.0, t * 1.08)) + 0.02; c = Vector((x, 0, z))
        rows.append((bm.verts.new(c + Vector((0, -w, -w * fold))), bm.verts.new(c), bm.verts.new(c + Vector((0, w, -w * fold)))))
    for s in range(seg):
        a, b = rows[s], rows[s + 1]
        bm.faces.new((a[0], b[0], b[1], a[1])); bm.faces.new((a[1], b[1], b[2], a[2]))
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(base)) @ Matrix.Rotation(yaw, 4, 'Z'), verts=bm.verts)
    return bm


def royal_palm(coll, n=4, seed=31):
    """Roystonea: up to 20 to 25 m, a smooth grey trunk, a glossy green crownshaft, a crown of plumed fronds"""
    out = []
    trunk_m = LC.varied("royaltrunk", [(0.22, 0.215, 0.20), (0.26, 0.25, 0.235), (0.18, 0.175, 0.165)], scale=0.4, rough=0.7)
    shaft_m = LC.principled("crownshaft", (0.12, 0.2, 0.07), rough=0.45, spec=0.4)
    leaf_m = foliage("palmleaf", [(0.085, 0.165, 0.040), (0.115, 0.195, 0.050), (0.145, 0.215, 0.060)])
    for i in range(n):
        rnd = random.Random(seed + i * 5)
        H = rnd.uniform(15, 22); bend = (rnd.uniform(-0.03, 0.03), rnd.uniform(-0.03, 0.03))
        parts = [(_cyl(0.33, 0.24, H, seg=8, bend=bend), trunk_m)]
        top = Vector((bend[0] * H, bend[1] * H, H))
        parts.append((_cyl(0.27, 0.2, 2.6, loc=tuple(top), seg=8), shaft_m))
        crown = top + Vector((0, 0, 2.5))
        for k in range(26):                                   # a full, round crown: fronds up, out and hanging
            yaw = 2 * math.pi * k / 26 * 3.0 + rnd.uniform(-0.2, 0.2)
            pitch = (rnd.uniform(0.9, 1.3), rnd.uniform(0.25, 0.8), rnd.uniform(-0.45, 0.1))[k % 3]
            parts.append((_frond(rnd.uniform(4.2, 5.2), rnd.uniform(0.35, 0.7), 0.55, yaw, pitch, tuple(crown), leaflets=44,
                                 hang=0.2, plume=0.7, seed=seed + i * 101 + k), leaf_m))
        out.append(_join("royal%d" % i, parts, coll))
    return out


def coconut(coll, n=4, seed=41):
    """Cocos nucifera: a leaning, curving ringed trunk and a crown of long arching fronds"""
    out = []
    trunk_m = LC.varied("cocotrunk", [(0.22, 0.19, 0.15), (0.28, 0.24, 0.19), (0.18, 0.15, 0.12)], scale=0.3, rough=0.85)
    leaf_m = foliage("cocoleaf", [(0.09, 0.14, 0.035), (0.13, 0.18, 0.045), (0.16, 0.19, 0.06)])
    for i in range(n):
        rnd = random.Random(seed + i * 9)
        H = rnd.uniform(11, 17); lean = rnd.uniform(0.08, 0.22); yaw0 = rnd.uniform(0, 2 * math.pi)
        bend = (lean * math.cos(yaw0), lean * math.sin(yaw0))
        parts = [(_cyl(0.24, 0.17, H, seg=7, bend=bend), trunk_m)]
        crown = Vector((bend[0] * H, bend[1] * H, H))
        for k in range(24):
            yaw = 2 * math.pi * k / 24 + rnd.uniform(-0.12, 0.12)
            parts.append((_frond(rnd.uniform(3.8, 5.0), rnd.uniform(0.8, 1.2), 0.5, yaw, rnd.uniform(0.1, 0.8), tuple(crown),
                                 leaflets=40, hang=0.55, seed=seed + i * 101 + k), leaf_m))
        out.append(_join("coconut%d" % i, parts, coll))
    return out


def thatch_palm(coll, n=3, seed=51):
    """Coccothrinax: 4 to 10 m, a slender trunk and a round head of fan leaves, silvery beneath"""
    out = []
    trunk_m = LC.varied("thatchtrunk", [(0.33, 0.30, 0.25), (0.4, 0.36, 0.3)], scale=0.3, rough=0.9)
    leaf_m = foliage("fanleaf", [(0.10, 0.15, 0.07), (0.14, 0.19, 0.10), (0.18, 0.22, 0.14)])
    for i in range(n):
        rnd = random.Random(seed + i * 3)
        H = rnd.uniform(5, 9)
        lv = bmesh.new(); _leaves(lv, (0, 0, H), 1.3, 420, 0.42, rnd, squash=0.9, up=0.2, shell=0.25, aspect=0.9)
        out.append(_join("thatch%d" % i, [(_cyl(0.11, 0.09, H, seg=6), trunk_m), (lv, leaf_m)], coll))
    return out


def seagrape(coll, n=4, seed=61):
    """Coccoloba uvifera: a sprawling thicket of many stems and round leathery leaves, its leaves reaching down to the sand;
    some low and spreading, some grown into small trees"""
    out = []
    g = foliage("seagrape", [(0.06, 0.11, 0.028), (0.09, 0.15, 0.035), (0.13, 0.16, 0.045)], rough=0.4)
    for i in range(n):
        rnd = random.Random(seed + i)
        tall = rnd.uniform(1.0, 2.2) if i % 3 == 2 else rnd.uniform(0.8, 1.3)
        lv = bmesh.new(); wood = []
        for k in range(rnd.randint(7, 11)):
            a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0, 3.4) * math.sqrt(rnd.random())
            r = rnd.uniform(1.0, 1.7) * tall ** 0.5
            c = (d * math.cos(a), d * math.sin(a), max(r * 0.55, rnd.uniform(0.5, 1.6) * tall))
            _leaves(lv, c, r, 200, 0.30, rnd, squash=0.75, up=0.5, aspect=0.9)
            if k < 4:
                wood.append((_branch((0, 0, 0), (c[0] * 0.7, c[1] * 0.7, c[2] * 0.7), 0.07, 0.03), bark("seagrapebark", (0.3, 0.25, 0.2))))
        out.append(_join("seagrape%d" % i, wood + [(lv, g)], coll))
    return out


def banana(coll, n=3, seed=71):
    out = []
    leaf_m = foliage("banana", [(0.11, 0.19, 0.035), (0.15, 0.23, 0.045), (0.19, 0.25, 0.06)], translucent=0.3)
    stem_m = LC.principled("bananastem", (0.2, 0.25, 0.1), rough=0.6)
    for i in range(n):
        rnd = random.Random(seed + i)
        H = rnd.uniform(3, 5)
        parts = [(_cyl(0.16, 0.12, H, seg=6), stem_m)]
        for k in range(8):
            yaw = 2 * math.pi * k / 8 + rnd.uniform(-0.2, 0.2)
            parts.append((_blade(rnd.uniform(1.8, 2.6), rnd.uniform(0.3, 0.6), 0.3, yaw, rnd.uniform(0.6, 1.2), (0, 0, H)), leaf_m))
        out.append(_join("banana%d" % i, parts, coll))
    return out

def shrub(coll, n=3, seed=81, greens=(1,), size=(1.2, 2.0), name="shrub"):
    """a low rounded shrub of leaves on a few stems (cassava in the fields, scrub on dry slopes)"""
    out = []
    for i in range(n):
        rnd = random.Random(seed + i)
        gi = greens[i % len(greens)]; g = foliage("leaf%d" % gi, GREENS[gi])
        h = rnd.uniform(*size); lv = bmesh.new(); wood = []
        for k in range(rnd.randint(2, 4)):
            a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0, h * 0.25)
            c = (d * math.cos(a), d * math.sin(a), h * rnd.uniform(0.55, 0.75))
            _leaves(lv, c, h * rnd.uniform(0.3, 0.45), 120, h * 0.09, rnd, squash=0.8, up=0.5)
            wood.append((_branch((0, 0, 0), c, 0.03 * h, 0.012 * h), bark()))
        out.append(_join("%s%d" % (name, i), wood + [(lv, g)], coll))
    return out

