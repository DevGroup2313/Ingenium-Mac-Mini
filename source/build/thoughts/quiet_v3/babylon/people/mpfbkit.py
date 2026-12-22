"""Shared parts for the people of the Babylon stills (boatmen.py's, lifted out): MPFB 2 bodies (MakeHuman assets, CC0), their
materials, a poser working in world space, and garments laid over the posed body. Imported by townsfolk.py (run with blender, not
--factory-startup: MPFB lives in the user's extensions)."""
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, Matrix
from bl_ext.user_default.mpfb.services import HumanService, ObjectService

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


def make_man(k, spec):
    info = HumanService._create_default_human_info_dict()
    info['name'] = 'bm%d' % k; info['rig'] = 'default'
    info['phenotype'] = {'gender': spec.get('gender', 1.0), 'age': spec['age'], 'muscle': spec['muscle'], 'weight': spec['weight'],
                         'proportions': 0.6, 'height': spec['height'], 'cupsize': 0.5, 'firmness': 0.5, 'race': spec['race']}
    info['eyes'] = 'low-poly/low-poly.mhclo'; info['eyebrows'] = spec.get('brows', 'eyebrow009/eyebrow009.mhclo')
    info['eyelashes'] = 'eyelashes01/eyelashes01.mhclo'; info['hair'] = spec.get('hair', 'long01/long01.mhclo')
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


