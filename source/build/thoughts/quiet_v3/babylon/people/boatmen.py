"""The men of the round boats (Herodotus 1.194: "Two men standing upright steer the boat, each with a paddle, one drawing it to him,
the other thrusting it from him"), dressed as he tells of the Babylonians (1.195: a tunic, "their hair is worn long, and covered by
caps"), bearded as the men in Babylonian and Assyrian reliefs are. Bodies from MPFB 2 and the MakeHuman assets (CC0).

    blender --background --python boatmen.py -- OUT.blend [CHECK.png]

Each man stands in his own collection (boatman_0 ...), at the origin, facing -y, his feet at z = 0, his paddle in his hands; the
blade reaches 0.9 m below his feet (he stands on the reeds about half a metre above the water). The tunic, belt, cap and beard are
built on his posed body, so nothing needs to move after: they are meant to be seen from ten metres and more."""
import bpy, bmesh, math, json, sys, os, random
import numpy as np
from mathutils import Vector, Matrix
from bl_ext.user_default.mpfb.services import HumanService, ObjectService

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(argv[0])
CHECK = os.path.abspath(argv[1]) if len(argv) > 1 else None
R = random.Random(1194)

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)


def srgb(r, g, b):
    f = lambda c: (c / 255.0) / 12.92 if c / 255.0 <= 0.04045 else ((c / 255.0 + 0.055) / 1.055) ** 2.4
    return (f(r), f(g), f(b), 1.0)


def cloth_mat(name, rgb, rough=0.9, scale=180.0, bump=0.25, sheen=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    P = nt.nodes['Principled BSDF']; P.inputs['Base Color'].default_value = srgb(*rgb); P.inputs['Roughness'].default_value = rough
    if 'Sheen Weight' in P.inputs:
        P.inputs['Sheen Weight'].default_value = sheen
    tc = nt.nodes.new('ShaderNodeTexCoord')
    n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = scale; n1.inputs['Detail'].default_value = 2.0
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 9.0; n2.inputs['Detail'].default_value = 3.0
    nt.links.new(tc.outputs['Object'], n1.inputs['Vector']); nt.links.new(tc.outputs['Object'], n2.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 0.35
    mx.inputs[6].default_value = srgb(*rgb)
    nt.links.new(n2.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], P.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.002
    nt.links.new(n1.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], P.inputs['Normal'])
    return m


def hair_mat(name, rgb):
    """beard: fine strands running down (noise stretched along z), a little colour variation, a soft sheen"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    P = nt.nodes['Principled BSDF']; P.inputs['Roughness'].default_value = 0.6
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (420.0, 420.0, 26.0)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 3.0
    nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.7; bp.inputs['Distance'].default_value = 0.003
    nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], P.inputs['Normal'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = tuple(c * 0.55 for c in srgb(*rgb)[:3]) + (1.0,)
    ramp.color_ramp.elements[1].color = tuple(min(1.0, c * 1.5) for c in srgb(*rgb)[:3]) + (1.0,)
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], P.inputs['Base Color'])
    return m


def wood_mat():
    """made when a paddle is made: MPFB purges materials nobody uses while it builds a body"""
    m = bpy.data.materials.get('paddle_wood')
    if m is None:
        m = bpy.data.materials.new('paddle_wood'); m.use_nodes = True
        m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = srgb(118, 92, 62)
        m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.7
    return m

MEN = [
    # age, muscle, weight, height, race; skin; brightness; tunic; belt; cap; beard; the paddle on his right (-1) or left (+1);
    # pulling (the blade drawn towards him) or thrusting
    dict(age=0.40, muscle=0.78, weight=0.50, height=0.56, race={'caucasian': 0.62, 'african': 0.24, 'asian': 0.14},
         skin='middleage_caucasian_male', bright=-0.06, tunic=(196, 184, 156), belt=(120, 64, 44), cap=(150, 98, 60),
         beard=(34, 26, 21), side=-1, pull=True, report=True),
    dict(age=0.34, muscle=0.70, weight=0.46, height=0.53, race={'caucasian': 0.58, 'african': 0.28, 'asian': 0.14},
         skin='young_caucasian_male', bright=-0.10, tunic=(170, 128, 84), belt=(70, 56, 44), cap=(84, 60, 46),
         beard=(26, 20, 17), side=1, pull=False),
    dict(age=0.50, muscle=0.72, weight=0.55, height=0.50, race={'caucasian': 0.66, 'african': 0.20, 'asian': 0.14},
         skin='middleage_caucasian_male', bright=-0.03, tunic=(150, 92, 66), belt=(200, 186, 150), cap=(196, 182, 150),
         beard=(48, 40, 34), side=1, pull=True),
    dict(age=0.30, muscle=0.74, weight=0.44, height=0.58, race={'caucasian': 0.55, 'african': 0.31, 'asian': 0.14},
         skin='young_caucasian_male', bright=-0.12, tunic=(204, 192, 166), belt=(132, 92, 58), cap=(120, 84, 56),
         beard=(22, 17, 15), side=-1, pull=False),
]


def make_man(k, spec):
    info = HumanService._create_default_human_info_dict()
    info['name'] = 'bm%d' % k; info['rig'] = 'default'
    info['phenotype'] = {'gender': 1.0, 'age': spec['age'], 'muscle': spec['muscle'], 'weight': spec['weight'],
                         'proportions': 0.6, 'height': spec['height'], 'cupsize': 0.5, 'firmness': 0.5, 'race': spec['race']}
    info['eyes'] = 'low-poly/low-poly.mhclo'; info['eyebrows'] = 'eyebrow009/eyebrow009.mhclo'
    info['eyelashes'] = 'eyelashes01/eyelashes01.mhclo'; info['hair'] = 'long01/long01.mhclo'
    info['skin_mhmat'] = '%s/%s.mhmat' % (spec['skin'], spec['skin']); info['skin_material_type'] = 'ENHANCED_SSS'
    st = HumanService.get_default_deserialization_settings(); st['subdiv_levels'] = 1; st['load_clothes'] = True
    body = HumanService.deserialize_from_dict(info, st)
    rig = ObjectService.find_object_of_type_amongst_nearest_relatives(body, 'Skeleton')
    for slot in body.material_slots:
        for n in slot.material.node_tree.nodes:
            if n.type == 'GROUP' and 'Brightness' in n.inputs:
                n.inputs['Brightness'].default_value = spec['bright']
                if 'colorMixIn' in n.inputs:
                    n.inputs['colorMixIn'].default_value = srgb(158, 110, 78)
                    n.inputs['colorMixInStrength'].default_value = 0.40
                if 'SSS radius scale' in n.inputs:
                    n.inputs['SSS radius scale'].default_value = 0.006
    # calmer colour: the texture's red, with the low warm sun, went orange on the legs; a saturation step before the skin's base colour
    done = set()
    for slot in body.material_slots:
        for n in slot.material.node_tree.nodes:
            if n.type == 'GROUP' and n.node_tree and n.node_tree.name not in done:
                done.add(n.node_tree.name)
                gt = n.node_tree
                for pn in [x for x in gt.nodes if x.type == 'BSDF_PRINCIPLED']:
                    lk = [l for l in gt.links if l.to_node == pn and l.to_socket.name == 'Base Color']
                    if lk:
                        src = lk[0].from_socket; gt.links.remove(lk[0])
                        hs = gt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 0.80
                        hs.inputs['Value'].default_value = 0.97
                        gt.links.new(src, hs.inputs['Color']); gt.links.new(hs.outputs['Color'], pn.inputs['Base Color'])
    for poly in body.data.polygons:
        poly.use_smooth = True
    return body, rig


# ------------------------------------------------------------------ posing (after pose.py of the man of 13 December)
class Poser:
    def __init__(self, rig):
        self.rig = rig; self.pbs = rig.pose.bones; self.MW = rig.matrix_world.copy(); self.MWi = self.MW.inverted()

    def upd(self):
        bpy.context.view_layer.update()

    def H(self, n): return self.MW @ self.pbs[n].head
    def T(self, n): return self.MW @ self.pbs[n].tail
    def Mw(self, n): return self.MW @ self.pbs[n].matrix

    def set_Mw(self, n, M):
        self.pbs[n].matrix = self.MWi @ M; self.upd()

    def rotate_about(self, name, axis, deg, pivot=None):
        self.upd()
        piv = Vector(pivot) if pivot is not None else self.H(name)
        Rm = Matrix.Rotation(math.radians(deg), 4, Vector(axis).normalized())
        self.set_Mw(name, Matrix.Translation(piv) @ Rm @ Matrix.Translation(-piv) @ self.Mw(name))

    def aim(self, name, d):
        self.upd()
        cur = (self.T(name) - self.H(name)).normalized()
        Rq = cur.rotation_difference(Vector(d).normalized()).to_matrix().to_4x4()
        h = self.H(name)
        self.set_Mw(name, Matrix.Translation(h) @ Rq @ Matrix.Translation(-h) @ self.Mw(name))

    def seglen(self, names):
        return sum((self.T(n) - self.H(n)).length for n in names)


def two_bone(root, end, l1, l2, pole):
    root, end, pole = Vector(root), Vector(end), Vector(pole).normalized()
    d = end - root
    L = min(d.length, (l1 + l2) * 0.999)
    u = d.normalized()
    a = (l1 * l1 - l2 * l2 + L * L) / (2 * L)
    h = math.sqrt(max(l1 * l1 - a * a, 0.0))
    side = (pole - u * pole.dot(u)).normalized()
    return root + u * a + side * h


def pose_paddler(rig, spec):
    P = Poser(rig); P.upd()
    LEG = {s: ['upperleg01.' + s, 'upperleg02.' + s, 'lowerleg01.' + s, 'lowerleg02.' + s] for s in 'LR'}
    ARM = {s: ['upperarm01.' + s, 'upperarm02.' + s, 'lowerarm01.' + s, 'lowerarm02.' + s] for s in 'LR'}
    REST = {n: (P.H(n).copy(), P.Mw(n).copy()) for n in [b.name for b in rig.data.bones]}
    side = spec['side']                       # -1: the paddle on his right (-x), +1 on his left
    # the stance: feet a little apart, the outer foot a step back, knees soft, the hips dropped 4 cm
    M = P.Mw('root'); M.translation += Vector((0, 0, -0.04)); P.set_Mw('root', M)
    P.rotate_about('root', (0, 0, 1), -side * 8.0)
    for s, sg in (('L', 1), ('R', -1)):
        ank = REST['foot.' + s][0] + Vector((sg * 0.07, (0.12 if sg == side else -0.06), 0))
        hip = P.H(LEG[s][0])
        knee = two_bone(hip, ank, P.seglen(LEG[s][:2]), P.seglen(LEG[s][2:]), Vector((0.1 * sg, -1, 0)))
        for n in LEG[s][:2]:
            P.aim(n, knee - hip)
        for n in LEG[s][2:]:
            P.aim(n, ank - knee)
        F = REST['foot.' + s][1]; h = P.H('foot.' + s)
        P.set_Mw('foot.' + s, Matrix.Translation(h) @ Matrix.Translation(-F.translation) @ F)
    # the trunk: leaning forward into the stroke and turned towards the paddle's side
    spine = [n for n in ('spine05', 'spine04', 'spine03', 'spine02', 'spine01') if n in P.pbs]
    lean = 14.0 if spec['pull'] else 9.0
    for n in spine:
        P.rotate_about(n, (1, 0, 0), lean / len(spine))
        P.rotate_about(n, (0, 0, 1), side * 16.0 / len(spine))
    # the paddle's line: the upper hand before his chest, the lower hand out at his side and lower (within reach)
    sh_mid = (P.H('upperarm01.L') + P.H('upperarm01.R')) / 2
    upper_hand = 'R' if side > 0 else 'L'    # the hand away from the paddle's side holds the top
    lower_hand = 'L' if side > 0 else 'R'
    want = {upper_hand: sh_mid + Vector((side * 0.05, -0.32, -0.10 if spec['pull'] else 0.0)),
            lower_hand: sh_mid + Vector((side * 0.30, -0.30 if spec['pull'] else -0.22, -0.42))}

    def reach(s, tgt, frac=0.94):
        sh = P.H(ARM[s][0]); L = (P.seglen(ARM[s][:2]) + P.seglen(ARM[s][2:])) * frac
        v = tgt - sh
        return sh + v.normalized() * min(v.length, L)

    for s in (upper_hand, lower_hand):
        tgt = reach(s, want[s])
        sh = P.H(ARM[s][0]); sg = 1 if s == 'L' else -1
        el = two_bone(sh, tgt, P.seglen(ARM[s][:2]), P.seglen(ARM[s][2:]), Vector((sg * 0.9, 0.3, -0.6)))
        for n in ARM[s][:2]:
            P.aim(n, el - sh)
        for n in ARM[s][2:]:
            P.aim(n, tgt - el)
        P.aim('wrist.' + s, tgt - el)          # the wrist straight to begin with

    def hand(s):
        """palm centre line (where a shaft lies across the curled fingers), across-palm axis and palm normal"""
        i0, p0 = P.H('finger2-1.' + s), P.H('finger5-1.' + s)
        w, mid = P.H('wrist.' + s), P.H('finger3-1.' + s)
        along = (mid - w).normalized(); across = (p0 - i0).normalized()
        n = (along.cross(across) if s == 'R' else across.cross(along)).normalized()
        knuck = (i0 + p0) / 2
        return w * 0.2 + knuck * 0.8 + n * 0.030, across, n

    if spec.get('report'):
        for s in 'LR':
            print('HAND', s, 'palm normal', [round(x, 2) for x in hand(s)[2]])
    for it in range(3):
        g_up, _, _ = hand(upper_hand); g_low, _, _ = hand(lower_hand)
        d = (g_low - g_up).normalized()
        for s in (upper_hand, lower_hand):
            # turn the hand about the forearm so the shaft lies across the palm (a power grip)
            P.upd()
            f = (P.T('lowerarm02.' + s) - P.H('lowerarm01.' + s)).normalized()
            _, across, _ = hand(s)
            a = across - f * across.dot(f); b = d - f * d.dot(f)
            if a.length < 1e-3 or b.length < 0.25:
                continue
            a.normalize(); b.normalize()
            best = None
            for bb in (b, -b):
                ang = math.atan2(f.dot(a.cross(bb)), a.dot(bb))
                if best is None or abs(ang) < abs(best):
                    best = ang
            P.rotate_about('wrist.' + s, f, math.degrees(best) * 0.85)
    g_up, _, n_up = hand(upper_hand); g_low, _, n_low = hand(lower_hand)
    d = (g_low - g_up).normalized()
    # the fingers closed round the shaft, each joint turned towards the palm
    for s in 'LR':
        _, _, n_s = hand(s)
        for f_ in (2, 3, 4, 5):
            for j, ang in ((1, 62.0), (2, 78.0), (3, 52.0)):
                nm = 'finger%d-%d.%s' % (f_, j, s)
                if nm in P.pbs:
                    P.upd()
                    dv = (P.T(nm) - P.H(nm)).normalized()
                    ax = dv.cross(n_s)
                    if ax.length > 1e-4:
                        P.rotate_about(nm, ax.normalized(), ang)
        for j, ang in ((2, 28.0), (3, 34.0)):
            nm = 'finger1-%d.%s' % (j, s)
            if nm in P.pbs:
                P.upd()
                dv = (P.T(nm) - P.H(nm)).normalized()
                ax = dv.cross(n_s)
                if ax.length > 1e-4:
                    P.rotate_about(nm, ax.normalized(), ang)
    top = g_up
    # the head: looking out over the paddle to the water ahead
    for n in ('neck01', 'neck02', 'head'):
        if n in P.pbs:
            P.rotate_about(n, (0, 0, 1), side * 7.0)
            P.rotate_about(n, (1, 0, 0), 4.0)
    P.upd()
    # the paddle: a shaft through both grips, from 0.25 m above the upper hand down to 0.9 m below his feet, and the blade
    top_end = top - d * 0.25
    t_end = (-0.9 - top_end.z) / d.z
    bot = top_end + d * t_end
    return top_end, bot, d


def shaft_and_blade(top_end, bot, d, name):
    bm = bmesh.new()
    L = (bot - top_end).length
    bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=0.021, radius2=0.021, depth=L)
    rot = Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation((top_end + bot) / 2) @ rot, verts=bm.verts)
    # the blade: 0.55 m long, 0.17 m wide, 2 cm thick, at the lower end, its face across the stroke
    bl = bmesh.new()
    bmesh.ops.create_cube(bl, size=1.0)
    bmesh.ops.scale(bl, vec=(0.17, 0.02, 0.55), verts=bl.verts)
    bmesh.ops.transform(bl, matrix=Matrix.Translation(bot - d * 0.25) @ rot, verts=bl.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me2 = bpy.data.meshes.new(name + '_blade'); bl.to_mesh(me2); bl.free()
    o1 = bpy.data.objects.new(name, me); o2 = bpy.data.objects.new(name + '_blade', me2)
    for o in (o1, o2):
        o.data.materials.append(wood_mat())
    return [o1, o2]


# ------------------------------------------------------------------ the clothes, built on the posed body
def evaluated(body):
    """the posed body, vertex for vertex as in its data: only the armature is let act (the helpers' mask and the subdivision would
    change the count)"""
    was = {m.name: m.show_viewport for m in body.modifiers}
    for m in body.modifiers:
        m.show_viewport = (m.type == 'ARMATURE')
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ev = body.evaluated_get(dg)
    me = ev.to_mesh()
    co = np.array([body.matrix_world @ v.co for v in me.vertices])
    nr = np.array([(body.matrix_world.to_3x3() @ v.normal).normalized() for v in me.vertices])
    faces = [tuple(p.vertices) for p in me.polygons]
    ev.to_mesh_clear()
    for m in body.modifiers:
        m.show_viewport = was[m.name]
    assert len(co) == len(body.data.vertices), (len(co), len(body.data.vertices))
    return co, nr, faces


def dominant_bones(body, rig, nverts):
    """the bone that moves each vertex most (only groups named after the rig's bones: the body also carries 'Left', 'Mid', 'Right',
    'scalp', 'lips' and others at full weight)"""
    bones = {b.name for b in rig.data.bones}
    names = {g.index: g.name for g in body.vertex_groups if g.name in bones}
    dom = [''] * nverts; best = [0.0] * nverts
    for v in body.data.vertices:
        for g in v.groups:
            nm = names.get(g.group)
            if nm and g.weight > best[v.index]:
                best[v.index] = g.weight; dom[v.index] = nm
    return dom


def hull2d(pts):
    pts = sorted(set(map(tuple, np.round(pts, 4))))
    if len(pts) < 3:
        return np.array(pts)
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    return np.array(lo[:-1] + hi[:-1])


def ring_from_hull(h, c, nb, off):
    """radius of the closed hull h (2D) about c at nb angles, plus off"""
    out = []
    for i in range(nb):
        a = 2 * math.pi * i / nb; dv = np.array([math.cos(a), math.sin(a)])
        best = 0.0
        for j in range(len(h)):
            p, q = h[j] - c, h[(j + 1) % len(h)] - c
            # intersect the ray t*dv with the segment p + s (q - p)
            M = np.array([[dv[0], p[0] - q[0]], [dv[1], p[1] - q[1]]])
            det = np.linalg.det(M)
            if abs(det) < 1e-9:
                continue
            t, s = np.linalg.solve(M, p)
            if t > 0 and -1e-6 <= s <= 1 + 1e-6:
                best = max(best, t)
        out.append(best + off)
    return out


UPPER = ('root', 'pelvis', 'spine', 'clavicle', 'shoulder01', 'breast', 'upperarm01', 'upperarm02')
HIPS = ('root', 'pelvis', 'spine01', 'upperleg01', 'upperleg02')


def group_weights(ob, name):
    w = np.zeros(len(ob.data.vertices))
    g = ob.vertex_groups.get(name)
    if g is None:
        return w
    gi = g.index
    for v in ob.data.vertices:
        for e in v.groups:
            if e.group == gi:
                w[v.index] = e.weight
    return w


def shell(co, nr, faces, sel, off, name, mat, thick, subsurf=1, extra=None, smooth=0):
    """a garment laid over the posed body: every face that touches a chosen vertex, pushed out along the normals (the body's
    chosen vertices are hidden after, which removes exactly those faces, so no gap opens at the garment's edge)"""
    keep = set(np.nonzero(sel)[0].tolist())
    fs = [f for f in faces if any(v in keep for v in f)]
    remap = {}; verts = []
    for f in fs:
        for v in f:
            if v not in remap:
                remap[v] = len(verts)
                p = Vector(co[v]) + Vector(nr[v]) * off
                if extra is not None:
                    p += extra(v)
                verts.append(p)
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], [tuple(remap[v] for v in f) for f in fs])
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me); me.materials.append(mat)
    if smooth:
        sm = ob.modifiers.new('smooth_shape', 'SMOOTH'); sm.factor = 0.6; sm.iterations = smooth
    sol = ob.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = thick; sol.offset = -1.0
    if subsurf:
        sub = ob.modifiers.new('smooth', 'SUBSURF'); sub.levels = subsurf; sub.render_levels = subsurf
    return ob


def skirt(co, dom, real, z_top, z_hem, crotch, mat, mat_belt, z_belt, name, nb=40):
    """the tunic below the belt: rings round the hips and both thighs, so it hangs between the legs as cloth does"""
    pts = co[np.array([d.startswith(HIPS) for d in dom]) & real]
    rings = []
    for z in np.linspace(z_hem, z_top, 18):
        sl = pts[np.abs(pts[:, 2] - z) < 0.025]
        if len(sl) < 6:
            continue
        h = hull2d(sl[:, :2]); c = sl[:, :2].mean(axis=0)
        f = max(0.0, (crotch - z) / max(crotch - z_hem, 1e-3))
        # close over the tunic's upper part at the belt (that part lies 1.4 cm off the skin), flaring to 7 cm at the hem
        rings.append((z, c, ring_from_hull(h, c, nb, 0.020 + 0.050 * f)))
    bm = bmesh.new(); rows = []
    for (z, c, rr) in rings:
        rows.append([bm.verts.new((c[0] + rr[i] * math.cos(2 * math.pi * i / nb), c[1] + rr[i] * math.sin(2 * math.pi * i / nb), z))
                     for i in range(nb)])
    for j in range(len(rows) - 1):
        for i in range(nb):
            bm.faces.new((rows[j][i], rows[j][(i + 1) % nb], rows[j + 1][(i + 1) % nb], rows[j + 1][i]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me); me.materials.append(mat)
    sol = ob.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = 0.006
    sub = ob.modifiers.new('smooth', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    # the belt: a band of 6 cm at the waist, over the joint of the two parts, measured at the belt's own height
    sl = pts[np.abs(pts[:, 2] - z_belt) < 0.025]
    c = sl[:, :2].mean(axis=0); rr = ring_from_hull(hull2d(sl[:, :2]), c, nb, 0.020)
    bb = bmesh.new(); brows = []
    for dz in (-0.03, 0.03):
        brows.append([bb.verts.new((c[0] + (rr[i] + 0.010) * math.cos(2 * math.pi * i / nb), c[1] + (rr[i] + 0.010) * math.sin(2 * math.pi * i / nb), z_belt + dz))
                      for i in range(nb)])
    for i in range(nb):
        bb.faces.new((brows[0][i], brows[0][(i + 1) % nb], brows[1][(i + 1) % nb], brows[1][i]))
    me2 = bpy.data.meshes.new(name + '_belt'); bb.to_mesh(me2); bb.free()
    belt = bpy.data.objects.new(name + '_belt', me2); me2.materials.append(mat_belt)
    s2 = belt.modifiers.new('thick', 'SOLIDIFY'); s2.thickness = 0.012
    sb = belt.modifiers.new('smooth', 'SUBSURF'); sb.levels = 1; sb.render_levels = 1
    return [ob, belt]


# ------------------------------------------------------------------ the men
made = []
for k, spec in enumerate(MEN):
    body, rig = make_man(k, spec)
    hair = next(c for c in rig.children if c.name.endswith('long01'))
    co0, nr0, faces = evaluated(body)            # at rest: where each part of him is chosen
    hco0, _, _ = evaluated(hair)
    top_end, bot, d = pose_paddler(rig, spec)
    co, nr, _ = evaluated(body)                  # posed: where the clothes are built
    dom = dominant_bones(body, rig, len(co))
    mt = cloth_mat('tunic%d' % k, spec['tunic']); mb = cloth_mat('belt%d' % k, spec['belt'], rough=0.8)
    mc = cloth_mat('cap%d' % k, spec['cap'], rough=0.95, scale=260.0, bump=0.35); mh = hair_mat('beard%d' % k, spec['beard'])
    real = (group_weights(body, 'HelperGeometry') < 0.5) & (group_weights(body, 'JointCubes') < 0.5)
    is_ = lambda pref: np.array([dd.startswith(pref) for dd in dom]) & real
    # heights at rest
    crotch0 = co0[is_(('pelvis', 'root'))][:, 2].min()
    z_belt0 = crotch0 + 0.20
    # posed heights for the skirt
    crotch = co[is_(('pelvis', 'root'))][:, 2].min()
    z_belt = crotch + 0.20
    z_hem = co[is_('lowerleg01')][:, 2].max() + 0.05          # just above the knee: a working man's tunic (a reconstruction)
    # the tunic's upper part with short sleeves to the elbow
    up_sel = is_(UPPER) & (co0[:, 2] > z_belt0 - 0.05)
    parts = [shell(co, nr, faces, up_sel, 0.014, 'tunic%d' % k, mt, 0.005)]
    parts += skirt(co, dom, real, z_belt + 0.02, z_hem, crotch, mt, mb, z_belt, 'skirt%d' % k)
    # the head at rest: cap and beard
    hd = is_(('head', 'jaw'))
    hp = co0[hd]; top0, bottom0 = hp[:, 2].max(), hp[:, 2].min(); H0 = top0 - bottom0
    hcx0, hcy0 = hp[:, 0].mean(), hp[:, 1].mean()
    back = np.clip((co0[:, 1] - hcy0) / 0.08, 0.0, 1.0)
    z_cap = bottom0 + H0 * (0.70 - 0.10 * back)               # above the brows in front, lower at the back
    cap_sel = hd & (co0[:, 2] > z_cap)
    parts.append(shell(co, nr, faces, cap_sel, 0.022, 'cap%d' % k, mc, 0.012, subsurf=2, smooth=6))
    lips = group_weights(body, 'lips') > 0.3
    dx = np.abs(co0[:, 0] - hcx0)
    z_beard = bottom0 + H0 * (0.27 + 0.18 * np.clip((dx - 0.02) / 0.04, 0.0, 1.0))   # under the nose, up to the sideburns
    beard_sel = hd & (co0[:, 2] < z_beard) & (co0[:, 1] < hcy0 + 0.02) & ~lips
    zb_v = z_beard

    def fall(v):
        depth = max(0.0, (zb_v[v] - co0[v][2]) / (zb_v[v] - bottom0 + 1e-6))
        return Vector(nr[v]) * 0.016 * depth + Vector((0.0, -0.010, -0.050)) * depth ** 2
    parts.append(shell(co, nr, faces, beard_sel, 0.006, 'beard%d' % k, mh, 0.018, extra=fall))
    parts += shaft_and_blade(top_end, bot, d, 'paddle%d' % k)
    # hidden: the body under the clothes and the hair under the cap
    hide = up_sel | (is_(HIPS) & (co[:, 2] > z_hem + 0.06) & (co[:, 2] < z_belt + 0.045)) | cap_sel
    vg = body.vertex_groups.new(name='under_clothes'); vg.add(np.nonzero(hide)[0].tolist(), 1.0, 'REPLACE')
    mk = body.modifiers.new('hide_under', 'MASK'); mk.vertex_group = 'under_clothes'; mk.invert_vertex_group = True
    hair_back = np.clip((hco0[:, 1] - hcy0) / 0.08, 0.0, 1.0)
    hair_hide = hco0[:, 2] > bottom0 + H0 * (0.70 - 0.10 * hair_back) + 0.012
    hg = hair.vertex_groups.new(name='under_cap'); hg.add(np.nonzero(hair_hide)[0].tolist(), 1.0, 'REPLACE')
    hm = hair.modifiers.new('under_cap', 'MASK'); hm.vertex_group = 'under_cap'; hm.invert_vertex_group = True
    for slot in hair.material_slots:
        if slot.material:
            for n in slot.material.node_tree.nodes:
                if n.type == 'BSDF_PRINCIPLED':
                    n.inputs['Base Color'].default_value = srgb(*spec['beard'])
    coll = bpy.data.collections.new('boatman_%d' % k); bpy.context.scene.collection.children.link(coll)
    for o in [rig] + list(rig.children) + parts:
        for uc in list(o.users_collection):
            uc.objects.unlink(o)
        coll.objects.link(o)
    made.append((coll, spec))
    print('MAN', k, 'paddle top %.2f bottom %.2f' % (top_end.z, bot.z), 'parts', len(parts), 'hidden body', int(hide.sum()),
          'hair under cap', int(hair_hide.sum()), 'of', len(hco0), 'beard verts', int(beard_sel.sum()))

bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('SAVED', OUT)

if CHECK:
    # a working check: the four side by side, in sunlight
    sc = bpy.context.scene
    for i, (coll, spec) in enumerate(made):
        for o in coll.objects:
            if o.parent is None:
                o.location.x += (i - 1.5) * 1.6
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.55, 0.62, 0.72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.8
    sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 3.5; so = bpy.data.objects.new('s', sun); sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(55), 0, math.radians(-35))
    gm = bpy.data.meshes.new('g'); gm.from_pydata([(-8, -8, -0.9), (8, -8, -0.9), (8, 8, -0.9), (-8, 8, -0.9)], [], [(0, 1, 2, 3)])
    go = bpy.data.objects.new('g', gm); sc.collection.objects.link(go)
    cd = bpy.data.cameras.new('c'); cd.lens = 50; cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = (1.5, -9.0, 1.4); cam.rotation_euler = (math.radians(88), 0, math.radians(9))
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 32; sc.render.resolution_x = 960; sc.render.resolution_y = 600
    sc.view_settings.view_transform = 'AgX'
    sc.render.filepath = CHECK; bpy.ops.render.render(write_still=True)
    print('CHECK', CHECK)
    x0 = -1.5 * 1.6
    cam.location = (x0 - 1.3, -2.4, 1.45); cd.lens = 45
    cam.rotation_euler = (Vector((x0, 0.0, 1.05)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.resolution_x = 800; sc.render.resolution_y = 800
    sc.render.filepath = CHECK.replace('.png', '_near.png'); bpy.ops.render.render(write_still=True)
    print('CHECK', sc.render.filepath)
