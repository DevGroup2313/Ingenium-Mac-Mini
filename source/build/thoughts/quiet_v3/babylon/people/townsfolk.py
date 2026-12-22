"""The townspeople of the Babylon stills. What is known (babsrc/facts.md), Herodotus 1.195: "a linen tunic, reaching to the feet;
over this the Babylonian puts on another tunic, of wool, and wraps himself in a white mantle; he wears the shoes of his country,
which are like Boeotian sandals. Their hair is worn long, and covered by caps"; "Every man has a seal and a carved staff, and on
every staff is some image, such as that of an apple or a rose or a lily or an eagle". Reconstruction: the colours of the woollen
tunics (red, blue and purple wool are named in Babylonian temple records; the shades here are chosen), the mantle's cut, the
women's dress (Herodotus tells of the men's), the short tunics of men at work (as the boatmen's), the children's, the poses, the
jar and the sack. Bodies from MPFB 2 and the MakeHuman assets (CC0).

    blender --background --python townsfolk.py -- OUT.blend [CHECK.png] [ONLY e.g. 0,3]

Each person stands in a collection (town_0 ...), at the origin, facing -y, feet at z = 0. The woollen tunic and the cap take their
colour from the instance's random number, so one person instanced many times is dressed differently each time."""
import bpy, bmesh, math, sys, os, random
import numpy as np
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mpfbkit import (srgb, cloth_mat, hair_mat, wood_mat, make_man, Poser, two_bone, evaluated, dominant_bones, hull2d,
                     ring_from_hull, group_weights, shell, UPPER, HIPS)

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(argv[0])
CHECK = os.path.abspath(argv[1]) if len(argv) > 1 and argv[1] != '-' else None
ONLY = [int(a) for a in argv[2].split(',')] if len(argv) > 2 else None
R = random.Random(1195)

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)

# the waist's bones: in MPFB's rig spine05 is the lowest of the spine and spine01 the highest (mpfbkit's HIPS names spine01, which
# lies at the chest: at the waist it found nothing)
WAIST = ('root', 'pelvis', 'spine05', 'spine04', 'upperleg01', 'upperleg02')
LEGS = WAIST + ('lowerleg01', 'lowerleg02')
LEG = {s: ['upperleg01.' + s, 'upperleg02.' + s, 'lowerleg01.' + s, 'lowerleg02.' + s] for s in 'LR'}
ARM = {s: ['upperarm01.' + s, 'upperarm02.' + s, 'lowerarm01.' + s, 'lowerarm02.' + s] for s in 'LR'}
RACE = lambda c, a: {'caucasian': c, 'african': a, 'asian': round(1.0 - c - a, 2)}
HAIR_M, HAIR_F = 'long01/long01.mhclo', 'long01/long01.mhclo'
BROW_F = 'eyebrow001/eyebrow001.mhclo'

# dress: full (H 1.195), short (at work), woman, child. pose: stand, walk, talk, jar, sack, clasp. staff: apple, lily or None.
# front: the foot set forward when walking. wool: the tunic's own colour in the check (the instances draw theirs from the palette)
PEOPLE = [
    dict(gender=1.0, age=0.78, muscle=0.45, weight=0.55, height=0.48, race=RACE(0.62, 0.24), skin='old_caucasian_male', bright=-0.05,
         dress='full', pose='stand', staff='apple', beard=(126, 118, 108), hair_c=(110, 102, 94), yaw=-6),
    dict(gender=1.0, age=0.48, muscle=0.6, weight=0.52, height=0.55, race=RACE(0.58, 0.28), skin='middleage_caucasian_male', bright=-0.08,
         dress='full', pose='walk', staff='lily', front='L', beard=(40, 31, 25), hair_c=(40, 31, 25), yaw=4),
    dict(gender=1.0, age=0.36, muscle=0.62, weight=0.46, height=0.58, race=RACE(0.55, 0.31), skin='young_caucasian_male', bright=-0.1,
         dress='full', pose='walk', staff='apple', front='R', beard=(28, 21, 17), hair_c=(28, 21, 17), yaw=-3),
    dict(gender=1.0, age=0.55, muscle=0.5, weight=0.62, height=0.5, race=RACE(0.64, 0.22), skin='middleage_caucasian_male', bright=-0.05,
         dress='full', pose='talk', staff='lily', beard=(52, 42, 34), hair_c=(52, 42, 34), yaw=12),
    dict(gender=1.0, age=0.34, muscle=0.8, weight=0.48, height=0.54, race=RACE(0.52, 0.34), skin='young_caucasian_male', bright=-0.13,
         dress='short', pose='sack', staff=None, front='L', beard=(26, 20, 17), hair_c=(26, 20, 17), yaw=0),
    dict(gender=1.0, age=0.3, muscle=0.72, weight=0.44, height=0.56, race=RACE(0.55, 0.31), skin='young_caucasian_male', bright=-0.11,
         dress='short', pose='walk', staff=None, front='R', beard=(30, 23, 19), hair_c=(30, 23, 19), yaw=-8),
    dict(gender=0.0, age=0.34, muscle=0.5, weight=0.48, height=0.5, race=RACE(0.58, 0.28), skin='young_caucasian_female', bright=-0.06,
         dress='woman', pose='jar', staff=None, front='L', hair_c=(30, 23, 19), yaw=0, brows=BROW_F),
    dict(gender=0.0, age=0.45, muscle=0.45, weight=0.55, height=0.46, race=RACE(0.62, 0.24), skin='middleage_caucasian_female', bright=-0.05,
         dress='woman', pose='walk', staff=None, front='R', hair_c=(36, 28, 22), yaw=6, brows=BROW_F),
    dict(gender=0.0, age=0.28, muscle=0.5, weight=0.45, height=0.52, race=RACE(0.55, 0.31), skin='young_caucasian_female', bright=-0.09,
         dress='woman', pose='clasp', staff=None, hair_c=(26, 20, 17), yaw=-10, brows=BROW_F),
    dict(gender=1.0, age=0.12, muscle=0.5, weight=0.45, height=0.5, race=RACE(0.58, 0.28), skin='young_caucasian_male', bright=-0.08,
         dress='child', pose='walk', staff=None, front='L', hair_c=(30, 23, 19), yaw=10, hair='short02/short02.mhclo'),
    dict(gender=1.0, age=0.62, muscle=0.55, weight=0.5, height=0.53, race=RACE(0.6, 0.26), skin='middleage_caucasian_male', bright=-0.07,
         dress='full', pose='stand', staff='lily', beard=(74, 64, 56), hair_c=(74, 64, 56), yaw=18),
]

WOOL = [(140, 62, 50), (112, 46, 42), (60, 72, 100), (90, 100, 116), (168, 136, 80), (106, 82, 62), (182, 170, 146), (96, 58, 76)]
CAPS = [(222, 214, 194), (210, 200, 176), (150, 64, 50), (70, 80, 104), (184, 168, 136)]


def palette_mat(name, colours, salt, rough=0.9, scale=180.0, bump=0.25, sheen=0.3):
    """cloth whose colour is chosen from colours by the object's (the instance's) random number"""
    m = cloth_mat(name, colours[0], rough=rough, scale=scale, bump=bump, sheen=sheen)
    nt = m.node_tree
    oi = nt.nodes.new('ShaderNodeObjectInfo')
    mth = nt.nodes.new('ShaderNodeMath'); mth.operation = 'MULTIPLY'; mth.inputs[1].default_value = salt
    fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'
    nt.links.new(oi.outputs['Random'], mth.inputs[0]); nt.links.new(mth.outputs[0], fr.inputs[0])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
    els = ramp.color_ramp.elements
    els[0].position = 0.0; els[0].color = srgb(*colours[0])
    els[1].position = 1.0 / len(colours); els[1].color = srgb(*colours[1])
    for i in range(2, len(colours)):
        e = els.new(i / len(colours)); e.color = srgb(*colours[i])
    nt.links.new(fr.outputs[0], ramp.inputs['Fac'])
    mx = [n for n in nt.nodes if n.bl_idname == 'ShaderNodeMix'][0]
    nt.links.new(ramp.outputs['Color'], mx.inputs[6])
    return m


def mat_plain(name, rgb, rough=0.8):
    m = bpy.data.materials.new(name); m.use_nodes = True
    P = m.node_tree.nodes['Principled BSDF']; P.inputs['Base Color'].default_value = srgb(*rgb); P.inputs['Roughness'].default_value = rough
    return m


# ------------------------------------------------------------------ posing
def hand_frame(P, s):
    i0, p0 = P.H('finger2-1.' + s), P.H('finger5-1.' + s)
    w, mid = P.H('wrist.' + s), P.H('finger3-1.' + s)
    along = (mid - w).normalized(); across = (p0 - i0).normalized()
    n = (along.cross(across) if s == 'R' else across.cross(along)).normalized()
    knuck = (i0 + p0) / 2
    return w * 0.2 + knuck * 0.8 + n * 0.030, across, n


def curl(P, s, k=1.0, thumb=True):
    _, _, n_s = hand_frame(P, s)
    for f_ in (2, 3, 4, 5):
        for j, ang in ((1, 62.0), (2, 78.0), (3, 52.0)):
            nm = 'finger%d-%d.%s' % (f_, j, s)
            if nm in P.pbs:
                P.upd(); dv = (P.T(nm) - P.H(nm)).normalized(); ax = dv.cross(n_s)
                if ax.length > 1e-4:
                    P.rotate_about(nm, ax.normalized(), ang * k)
    if thumb:
        for j, ang in ((2, 28.0), (3, 34.0)):
            nm = 'finger1-%d.%s' % (j, s)
            if nm in P.pbs:
                P.upd(); dv = (P.T(nm) - P.H(nm)).normalized(); ax = dv.cross(n_s)
                if ax.length > 1e-4:
                    P.rotate_about(nm, ax.normalized(), ang * k)


def align_grip(P, s, d, k=0.85, iters=3):
    """turn the hand about the forearm so a rod along d lies across the palm"""
    for it in range(iters):
        P.upd()
        f = (P.T('lowerarm02.' + s) - P.H('lowerarm01.' + s)).normalized()
        _, across, _ = hand_frame(P, s)
        a = across - f * across.dot(f); b = d - f * d.dot(f)
        if a.length < 1e-3 or b.length < 0.25:
            return
        a.normalize(); b.normalize()
        best = None
        for bb in (b, -b):
            ang = math.atan2(f.dot(a.cross(bb)), a.dot(bb))
            if best is None or abs(ang) < abs(best):
                best = ang
        P.rotate_about('wrist.' + s, f, math.degrees(best) * k)


def place_arm(P, s, tgt, pole, frac=0.97):
    sh = P.H(ARM[s][0]); L1 = P.seglen(ARM[s][:2]); L2 = P.seglen(ARM[s][2:])
    v = tgt - sh
    tgt = sh + v.normalized() * min(v.length, (L1 + L2) * frac)
    el = two_bone(sh, tgt, L1, L2, pole)
    for n in ARM[s][:2]:
        P.aim(n, el - sh)
    for n in ARM[s][2:]:
        P.aim(n, tgt - el)
    P.aim('wrist.' + s, tgt - el)


def pose_person(rig, spec):
    P = Poser(rig); P.upd()
    REST = {n: (P.H(n).copy(), P.Mw(n).copy()) for n in [b.name for b in rig.data.bones]}
    pose = spec['pose']
    walking = pose in ('walk', 'jar', 'sack')
    front = spec.get('front', 'L')
    child = spec['dress'] == 'child'
    stride = (0.17 if child else 0.27) if walking else 0.0
    drop = (0.035 if child else 0.05) if walking else 0.012
    M = P.Mw('root'); M.translation += Vector((0, 0, -drop)); P.set_Mw('root', M)
    for s, sg in (('L', 1), ('R', -1)):
        is_front = (s == front)
        f = (-stride if is_front else stride * 0.85) if walking else (-0.03 if s == 'L' else 0.02)
        lift = 0.06 if (walking and not is_front) else 0.0
        ank = REST['foot.' + s][0] + Vector((sg * 0.015, f, lift))
        hip = P.H(LEG[s][0])
        knee = two_bone(hip, ank, P.seglen(LEG[s][:2]), P.seglen(LEG[s][2:]), Vector((0, -1, 0)))
        for n in LEG[s][:2]:
            P.aim(n, knee - hip)
        for n in LEG[s][2:]:
            P.aim(n, ank - knee)
        F = REST['foot.' + s][1]; h = P.H('foot.' + s)
        P.set_Mw('foot.' + s, Matrix.Translation(h) @ Matrix.Translation(-F.translation) @ F)
        if lift > 0:
            fl = (P.T('foot.' + s) - P.H('foot.' + s)).length
            ang = math.degrees(math.asin(min(0.9, lift / max(fl, 1e-3))))
            P.rotate_about('foot.' + s, (1, 0, 0), ang)
            for t in range(1, 6):
                nm = 'toe%d-1.%s' % (t, s)
                if nm in P.pbs:
                    P.rotate_about(nm, (1, 0, 0), -ang)
    # the trunk
    spine = [n for n in ('spine05', 'spine04', 'spine03', 'spine02', 'spine01') if n in P.pbs]
    lean = {'sack': 13.0, 'walk': 3.0, 'jar': 0.0}.get(pose, 0.0)
    for n in spine:
        P.rotate_about(n, (1, 0, 0), lean / len(spine))
    # the arms
    sh = {s: P.H(ARM[s][0]).copy() for s in 'LR'}
    sg_ = {'L': 1, 'R': -1}
    hang = lambda s, fwd: sh[s] + Vector((sg_[s] * 0.07, fwd, -0.53 * (0.62 if child else 1.0) / 0.62 * (0.62 if child else 0.62)))
    props = {}
    staff_hand = None
    if spec.get('staff'):
        staff_hand = 'L' if pose == 'talk' else 'R'
    for s in 'LR':
        swing = 0.0
        if walking:
            swing = (0.13 if s != front else -0.10)      # the arm opposite the forward foot swings forward (-y)
            swing = -swing
        if s == staff_hand:
            place_arm(P, s, sh[s] + Vector((sg_[s] * 0.10, -0.27, -0.33)), Vector((sg_[s] * 0.5, 0.8, -0.3)))
        elif pose == 'talk' and s == 'R':
            place_arm(P, s, sh[s] + Vector((-0.10, -0.33, -0.12)), Vector((-0.6, 0.6, -0.5)))
        elif pose == 'jar' and s == 'L':
            continue                                      # placed after the jar is set on the head
        elif pose == 'sack':
            tgt = sh['R'] + (Vector((-0.02, -0.11, 0.0)) if s == 'R' else Vector((0.15, -0.17, -0.12)))
            place_arm(P, s, tgt, Vector((sg_[s] * 0.6, 0.2, -1.0)))
        elif pose == 'clasp':
            place_arm(P, s, sh[s] + Vector((-sg_[s] * 0.11, -0.16, -0.46)), Vector((sg_[s] * 0.6, 0.6, -0.2)))
        else:
            ln = P.seglen(ARM[s][:2]) + P.seglen(ARM[s][2:])
            place_arm(P, s, sh[s] + Vector((sg_[s] * 0.075, swing - 0.03, -ln * 0.93)), Vector((sg_[s] * 0.25, 1.0, 0.0)), frac=0.985)
    # the head
    yaw = spec.get('yaw', 0.0)
    for n in ('neck01', 'neck02', 'head'):
        if n in P.pbs:
            P.rotate_about(n, (0, 0, 1), yaw / 3.0)
    P.upd()
    if pose == 'jar':
        # the jar on her head, her left hand up at its side
        top = max((P.T('head').z, P.H('head').z)) + 0.0
        props['head_top_bone'] = True
    # the hands
    if staff_hand:
        align_grip(P, staff_hand, Vector((0, 0, -1)))
        curl(P, staff_hand)
        g, _, _ = hand_frame(P, staff_hand)
        props['staff'] = (Vector((g.x, g.y, 0.0)), Vector((g.x, g.y, g.z + 0.22)))
    for s in 'LR':
        if s == staff_hand:
            continue
        if pose == 'sack':
            curl(P, s, 0.9)
        elif pose == 'talk' and s == 'R':
            curl(P, s, 0.12, thumb=False)
        elif pose == 'clasp':
            curl(P, s, 0.5)
        elif not (pose == 'jar' and s == 'L'):
            curl(P, s, 0.22, thumb=False)
    P.upd()
    return P, props


def place_jar_arm(P, jar_c, child=False):
    tgt = jar_c + Vector((0.135, 0.0, -0.02))
    place_arm(P, 'L', tgt, Vector((1.0, 0.3, -0.4)))
    curl(P, 'L', 0.55)
    P.upd()


# ------------------------------------------------------------------ garments
def robe(co, dom, real, z_top, z_hem, crotch, mat, name, off0=0.020, flare=0.050, nb=44, nz=22, thick=0.006):
    """a tunic's skirt as rings round the hips and both legs, from z_top down to the hem, flaring towards it"""
    pts = co[np.array([d.startswith(LEGS) for d in dom]) & real]
    rings = []
    for z in np.linspace(z_hem, z_top, nz):
        sl = pts[np.abs(pts[:, 2] - z) < 0.025]
        if len(sl) < 6:
            continue
        h = hull2d(sl[:, :2]); c = sl[:, :2].mean(axis=0)
        f = max(0.0, (crotch - z) / max(crotch - z_hem, 1e-3))
        rings.append((z, c, ring_from_hull(h, c, nb, off0 + flare * f)))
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
    sol = ob.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = thick
    sub = ob.modifiers.new('smooth', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    return ob


def band(co, dom, real, z, mat, name, off, half=0.03, nb=44, thick=0.012):
    pts = co[np.array([d.startswith(WAIST) for d in dom]) & real]
    sl = pts[np.abs(pts[:, 2] - z) < 0.025]
    c = sl[:, :2].mean(axis=0); rr = ring_from_hull(hull2d(sl[:, :2]), c, nb, off)
    bb = bmesh.new(); rows = []
    for dz in (-half, half):
        rows.append([bb.verts.new((c[0] + rr[i] * math.cos(2 * math.pi * i / nb), c[1] + rr[i] * math.sin(2 * math.pi * i / nb), z + dz))
                     for i in range(nb)])
    for i in range(nb):
        bb.faces.new((rows[0][i], rows[0][(i + 1) % nb], rows[1][(i + 1) % nb], rows[1][i]))
    me = bpy.data.meshes.new(name); bb.to_mesh(me); bb.free()
    ob = bpy.data.objects.new(name, me); me.materials.append(mat)
    s2 = ob.modifiers.new('thick', 'SOLIDIFY'); s2.thickness = thick
    sb = ob.modifiers.new('smooth', 'SUBSURF'); sb.levels = 1; sb.render_levels = 1
    return ob


def lathe(profile, seg, mat, name):
    bm = bmesh.new(); rows = []
    for (rr, zz) in profile:
        rows.append([bm.verts.new((rr * math.cos(2 * math.pi * k / seg), rr * math.sin(2 * math.pi * k / seg), zz)) for k in range(seg)])
    for j in range(len(rows) - 1):
        for k in range(seg):
            bm.faces.new((rows[j][k], rows[j][(k + 1) % seg], rows[j + 1][(k + 1) % seg], rows[j + 1][k]))
    bm.faces.new(list(reversed(rows[0])))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me); me.materials.append(mat)
    return ob


def staff_parts(foot, top, kind, name):
    L = (top - foot).length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=0.015, radius2=0.017, depth=L)
    bmesh.ops.translate(bm, vec=(foot + top) / 2, verts=bm.verts)
    if kind == 'apple':
        bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.033,
                                  matrix=Matrix.Translation(top + Vector((0, 0, 0.026))))
    else:                                       # a lily: a cup flaring from the staff's head
        ret = bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.016, radius2=0.04, depth=0.07,
                                    matrix=Matrix.Translation(top + Vector((0, 0, 0.035))))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); ob.data.materials.append(wood_mat())
    for p in me.polygons:
        p.use_smooth = True
    return ob


def rim_tube(ob, radius, mat, name, push=0.006):
    """a rolled band along the open rim of a garment made by shell(): the longest boundary loop, smoothed"""
    from collections import defaultdict
    me = ob.data
    ec = defaultdict(int)
    for p in me.polygons:
        vs = list(p.vertices)
        for i in range(len(vs)):
            ec[tuple(sorted((vs[i], vs[(i + 1) % len(vs)])))] += 1
    adj = defaultdict(list)
    for (a, b), n in ec.items():
        if n == 1:
            adj[a].append(b); adj[b].append(a)
    seen = set(); loops = []
    for start in list(adj):
        if start in seen:
            continue
        loop = [start]; seen.add(start); prev, cur = None, start
        while True:
            nxt = [n for n in adj[cur] if n != prev and n not in seen]
            if not nxt:
                break
            prev, cur = cur, nxt[0]; loop.append(cur); seen.add(cur)
        loops.append(loop)
    loop = max(loops, key=len)
    pts = [Vector(me.vertices[i].co) for i in loop]
    for it in range(6):
        pts = [(pts[i - 1] + pts[i] * 2 + pts[(i + 1) % len(pts)]) / 4 for i in range(len(pts))]
    c = sum(pts, Vector()) / len(pts)
    pts = [p + Vector((p.x - c.x, p.y - c.y, 0.0)).normalized() * push for p in pts]
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = radius; cu.bevel_resolution = 3
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (p.x, p.y, p.z, 1.0)
    sp.use_cyclic_u = True
    o2 = bpy.data.objects.new(name, cu); cu.materials.append(mat)
    return o2


# ------------------------------------------------------------------ the people
made = []


def got(name, make):
    m = bpy.data.materials.get(name)
    return m if m is not None else make()


for k, spec in enumerate(PEOPLE):
    if ONLY and k not in ONLY:
        continue
    spec = dict(spec); spec.setdefault('hair', HAIR_M if spec['gender'] > 0.5 else HAIR_F)
    body, rig = make_man(k, spec)
    # MPFB purges materials nobody uses while it builds a body: the shared ones are fetched or made again after each body
    LINEN = got('linen', lambda: cloth_mat('linen', (212, 202, 178), rough=0.85, scale=220.0, bump=0.2, sheen=0.35))
    MANTLE = got('mantle', lambda: cloth_mat('mantle', (230, 226, 214), rough=0.92, scale=150.0, bump=0.3, sheen=0.4))
    BELT = got('belt', lambda: mat_plain('belt', (98, 66, 44), 0.7))
    SANDAL = got('sandal', lambda: mat_plain('sandal', (104, 74, 50), 0.75))
    CLAY = got('jarclay', lambda: cloth_mat('jarclay', (178, 124, 86), rough=0.8, scale=60.0, bump=0.15, sheen=0.0))
    SACKM = got('sackcloth', lambda: cloth_mat('sackcloth', (170, 148, 110), rough=0.95, scale=90.0, bump=0.5, sheen=0.1))
    hair = next((c for c in rig.children if c.name.endswith(spec['hair'].split('/')[0])), None)
    co0, nr0, faces = evaluated(body)
    hco0 = evaluated(hair)[0] if hair else None
    P, props = pose_person(rig, spec)
    dress = spec['dress']; woman = dress == 'woman'; child = dress == 'child'
    # the wool and the caps (palette by the instance's random number), MPFB purged materials nobody used: made after the body
    WOOLM = palette_mat('wool%d' % k, WOOL, 7.13 + k, rough=0.95, scale=160.0, bump=0.35, sheen=0.35)
    CAPM = palette_mat('cap%d' % k, CAPS, 3.71 + k, rough=0.95, scale=260.0, bump=0.35)
    real = (group_weights(body, 'HelperGeometry') < 0.5) & (group_weights(body, 'JointCubes') < 0.5)
    dom = dominant_bones(body, rig, len(co0))
    is_ = lambda pref: np.array([dd.startswith(pref) for dd in dom]) & real
    hd = is_(('head', 'jaw'))
    hp = co0[hd]; top0, bottom0 = hp[:, 2].max(), hp[:, 2].min(); H0 = top0 - bottom0
    hcx0, hcy0 = hp[:, 0].mean(), hp[:, 1].mean()
    parts = []
    jar_c = None
    if spec['pose'] == 'jar':
        # her head's top, posed: a pad of cloth and the jar on it, then her hand to its side
        co_p, _, _ = evaluated(body)
        hpp = co_p[hd]; ztop = hpp[:, 2].max(); cx, cy = hpp[:, 0].mean(), hpp[:, 1].mean()
        pad = lathe([(0.05, 0.0), (0.075, 0.012), (0.07, 0.03), (0.04, 0.035)], 18, SACKM, 'pad%d' % k)
        pad.location = (cx, cy, ztop - 0.012)
        jar = lathe([(0.0, 0.0), (0.06, 0.0), (0.11, 0.06), (0.145, 0.16), (0.14, 0.24), (0.10, 0.32), (0.055, 0.36), (0.05, 0.40),
                     (0.065, 0.42), (0.055, 0.425)], 24, CLAY, 'jar%d' % k)
        jar.location = (cx, cy, ztop + 0.018)
        parts += [pad, jar]
        jar_c = Vector((cx, cy, ztop + 0.20))
        place_jar_arm(P, jar_c)
    co, nr, _ = evaluated(body)
    crotch0 = co0[is_(('pelvis', 'root'))][:, 2].min()
    crotch = co[is_(('pelvis', 'root'))][:, 2].min()
    z_belt0 = crotch0 + (0.13 if child else 0.20)
    z_belt = crotch + (0.13 if child else 0.20)
    knee = co[is_('lowerleg01')][:, 2].max()
    ankle = P.H('foot.L').z if spec.get('front', 'L') == 'L' else P.H('foot.R').z
    ankle = min(P.H('foot.L').z, P.H('foot.R').z)
    neck0 = co0[is_('neck')][:, 2].min()
    back = np.clip((co0[:, 1] - hcy0) / 0.08, 0.0, 1.0)
    up_all = is_(UPPER) & (co0[:, 2] > z_belt0 - 0.05)
    hide = up_all.copy()
    if dress in ('full', 'woman'):
        z_hem = ankle + 0.05
        parts.append(shell(co, nr, faces, up_all, 0.012, 'linen%d' % k, LINEN, 0.004))
        parts.append(robe(co, dom, real, z_belt + 0.05, z_hem, crotch, LINEN, 'linenrobe%d' % k, off0=0.018, flare=0.055))
        hide |= is_(LEGS) & (co[:, 2] > z_hem + 0.05) & (co[:, 2] < z_belt + 0.045)
        wool_up = is_(tuple(u for u in UPPER if u != 'upperarm02')) & (co0[:, 2] > z_belt0 - 0.05)
        parts.append(shell(co, nr, faces, wool_up, 0.021, 'woolup%d' % k, WOOLM, 0.005))
        z_whem = (knee - 0.20) if not woman else (ankle + 0.16)
        parts.append(robe(co, dom, real, z_belt + 0.06, z_whem, crotch, WOOLM, 'woolrobe%d' % k, off0=0.028, flare=0.062))
        parts.append(band(co, dom, real, z_belt, BELT if not woman else WOOLM, 'belt%d' % k, 0.040))
        if not woman:
            # the white mantle over the shoulders, lower at the back
            # a small cloak thrown round him (H: 'wraps himself in a white mantle'), to the waist, open down the front
            front_gap = (co0[:, 1] < hcy0 - 0.03) & (np.abs(co0[:, 0] - hcx0) < 0.075)
            m_sel = is_(UPPER) & (co0[:, 2] > z_belt0 + 0.04 - 0.06 * back) & ~front_gap
            parts.append(shell(co, nr, faces, m_sel, 0.040, 'mantle%d' % k, MANTLE, 0.008, smooth=3))
    else:
        z_hem = knee + (0.03 if child else 0.05)
        parts.append(shell(co, nr, faces, up_all, 0.014, 'tunic%d' % k, WOOLM if child else LINEN, 0.005))
        parts.append(robe(co, dom, real, z_belt + 0.05, z_hem, crotch, WOOLM if child else LINEN, 'skirt%d' % k, off0=0.02, flare=0.05))
        parts.append(band(co, dom, real, z_belt, BELT, 'belt%d' % k, 0.030))
        hide |= is_(WAIST) & (co[:, 2] > z_hem + 0.06) & (co[:, 2] < z_belt + 0.045)
    # the head: a cap for the men (H), a mantle over the head for the women (reconstruction), bare for the child
    if woman:
        z_veil = bottom0 + H0 * 0.66
        veil_h = (hd | is_('neck')) & ((co0[:, 1] > hcy0 - 0.02) | (co0[:, 2] > z_veil))
        veil_b = is_(tuple(u for u in UPPER if u != 'upperarm02')) & (co0[:, 2] > neck0 - 0.22 - 0.14 * back)
        sel = veil_h | veil_b
        parts.append(shell(co, nr, faces, sel, 0.030, 'veil%d' % k, MANTLE if k % 2 == 0 else WOOLM, 0.006, subsurf=2, smooth=4))
        hide |= sel
        if hair:
            hide_h = (hco0[:, 1] > hcy0 - 0.03) | (hco0[:, 2] > z_veil)
            hg = hair.vertex_groups.new(name='under_cap'); hg.add(np.nonzero(hide_h)[0].tolist(), 1.0, 'REPLACE')
            hm = hair.modifiers.new('under_cap', 'MASK'); hm.vertex_group = 'under_cap'; hm.invert_vertex_group = True
    elif not child:
        z_cap = bottom0 + H0 * (0.70 - 0.10 * back)
        cap_sel = hd & (co0[:, 2] > z_cap)
        cap = shell(co, nr, faces, cap_sel, 0.022, 'cap%d' % k, CAPM, 0.012, subsurf=2, smooth=6)
        parts.append(cap)
        parts.append(rim_tube(cap, 0.017, CAPM, 'capband%d' % k))      # the cap's rolled band (a reconstruction of the mitra)
        hide |= cap_sel
        if hair:
            hair_back = np.clip((hco0[:, 1] - hcy0) / 0.08, 0.0, 1.0)
            hair_hide = hco0[:, 2] > bottom0 + H0 * (0.70 - 0.10 * hair_back) + 0.012
            hg = hair.vertex_groups.new(name='under_cap'); hg.add(np.nonzero(hair_hide)[0].tolist(), 1.0, 'REPLACE')
            hm = hair.modifiers.new('under_cap', 'MASK'); hm.vertex_group = 'under_cap'; hm.invert_vertex_group = True
    if spec['gender'] > 0.5 and not child:
        lips = group_weights(body, 'lips') > 0.3
        dx = np.abs(co0[:, 0] - hcx0)
        z_beard = bottom0 + H0 * (0.27 + 0.18 * np.clip((dx - 0.02) / 0.04, 0.0, 1.0))
        beard_sel = hd & (co0[:, 2] < z_beard) & (co0[:, 1] < hcy0 + 0.02) & ~lips
        zb_v = z_beard
        long_ = 0.07 if spec['age'] > 0.5 else 0.05

        def fall(v, zb_v=zb_v, long_=long_):
            depth = max(0.0, (zb_v[v] - co0[v][2]) / (zb_v[v] - bottom0 + 1e-6))
            return Vector(nr[v]) * 0.016 * depth + Vector((0.0, -0.010, -long_)) * depth ** 2
        parts.append(shell(co, nr, faces, beard_sel, 0.006, 'beard%d' % k, hair_mat('beard%d' % k, spec['beard']), 0.018, extra=fall))
    # the sandals: soles and the sides of the feet
    sd = is_(('foot', 'toe')) & (co0[:, 2] < 0.035)
    parts.append(shell(co, nr, faces, sd, 0.005, 'sandal%d' % k, SANDAL, 0.010, subsurf=1))
    if 'staff' in props:
        parts.append(staff_parts(props['staff'][0], props['staff'][1], spec['staff'], 'staff%d' % k))
    if spec['pose'] == 'sack':
        # a sack of grain over his right shoulder, on his back (reconstruction)
        bm = bmesh.new()
        top_ = P.H('upperarm01.R') + Vector((0.03, 0.06, 0.07))
        bot_ = P.H('upperleg01.L') + Vector((0.0, 0.20, 0.16))
        ax_ = (top_ - bot_); L_ = ax_.length; ax_.normalize()
        c = (top_ + bot_) / 2 + Vector((0.0, 0.07, 0.0))
        bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=14, radius=1.0)
        bmesh.ops.scale(bm, vec=(0.21, 0.15, L_ / 2 + 0.04), verts=bm.verts)
        rq = Vector((0, 0, 1)).rotation_difference(ax_).to_matrix()
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=rq, verts=bm.verts)
        bmesh.ops.translate(bm, vec=c, verts=bm.verts)
        me = bpy.data.meshes.new('sack%d' % k); bm.to_mesh(me); bm.free()
        for p in me.polygons:
            p.use_smooth = True
        sk = bpy.data.objects.new('sack%d' % k, me); me.materials.append(SACKM)
        d = sk.modifiers.new('lumps', 'DISPLACE'); tx = bpy.data.textures.new('lumps%d' % k, 'CLOUDS'); tx.noise_scale = 0.12
        d.texture = tx; d.strength = 0.03
        parts.append(sk)
    vg = body.vertex_groups.new(name='under_clothes'); vg.add(np.nonzero(hide)[0].tolist(), 1.0, 'REPLACE')
    mk = body.modifiers.new('hide_under', 'MASK'); mk.vertex_group = 'under_clothes'; mk.invert_vertex_group = True
    if hair:
        for slot in hair.material_slots:
            if slot.material:
                for n in slot.material.node_tree.nodes:
                    if n.type == 'BSDF_PRINCIPLED':
                        n.inputs['Base Color'].default_value = srgb(*spec['hair_c'])
    coll = bpy.data.collections.new('town_%d' % k); bpy.context.scene.collection.children.link(coll)
    for o in [rig] + list(rig.children) + parts:
        for uc in list(o.users_collection):
            uc.objects.unlink(o)
        coll.objects.link(o)
    coll['height'] = float(max(co[:, 2]))
    made.append((coll, spec))
    print('PERSON', k, dress, spec['pose'], 'height %.2f' % coll['height'], 'parts', len(parts), 'hidden', int(hide.sum()))

bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('SAVED', OUT)

if CHECK:
    sc = bpy.context.scene
    n = len(made)
    for i, (coll, spec) in enumerate(made):
        for o in coll.objects:
            if o.parent is None:
                o.location.x += (i - (n - 1) / 2) * 0.95
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.55, 0.62, 0.72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.8
    sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 3.5; so = bpy.data.objects.new('s', sun); sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(55), 0, math.radians(-35))
    gm = bpy.data.meshes.new('g'); gm.from_pydata([(-20, -20, 0), (20, -20, 0), (20, 20, 0), (-20, 20, 0)], [], [(0, 1, 2, 3)])
    go = bpy.data.objects.new('g', gm); sc.collection.objects.link(go)
    go.data.materials.append(mat_plain('ground', (170, 150, 118), 0.9))
    cd = bpy.data.cameras.new('c'); cd.lens = 50; cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = (-3.0, -13.2, 1.2); cam.rotation_euler = (math.radians(88), 0, math.radians(-13))
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 32; sc.render.resolution_x = 1400; sc.render.resolution_y = 560
    sc.view_settings.view_transform = 'AgX'
    sc.render.filepath = CHECK; bpy.ops.render.render(write_still=True)
    print('CHECK', CHECK)
    x0 = -((n - 1) / 2) * 0.95
    cam.location = (x0 + 0.95, -4.2, 1.35); cd.lens = 50
    cam.rotation_euler = (Vector((x0 + 0.95, 0.0, 1.0)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.resolution_x = 1000; sc.render.resolution_y = 700
    sc.render.filepath = CHECK.replace('.png', '_near.png'); bpy.ops.render.render(write_still=True)
    print('CHECK', sc.render.filepath)
