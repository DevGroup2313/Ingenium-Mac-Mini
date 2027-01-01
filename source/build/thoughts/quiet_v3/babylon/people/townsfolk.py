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
from mocapkit import apply_motion, ground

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
PEOPLE = [   # motion: (recording, frame[, mirrored]) from the CMU database (mocapkit); the rest as before
    dict(gender=1.0, age=0.78, muscle=0.45, weight=0.55, height=0.48, race=RACE(0.62, 0.24), skin='old_caucasian_male', bright=-0.05,
         dress='full', pose='stand', motion=('77_02', 469), staff='apple', beard=(126, 118, 108), hair_c=(110, 102, 94), yaw=-6),
    dict(gender=1.0, age=0.48, muscle=0.6, weight=0.52, height=0.55, race=RACE(0.58, 0.28), skin='middleage_caucasian_male', bright=-0.08,
         dress='full', pose='walk', motion=('07_01', 195), staff='lily', beard=(40, 31, 25), hair_c=(40, 31, 25), yaw=4),
    dict(gender=1.0, age=0.36, muscle=0.62, weight=0.46, height=0.58, race=RACE(0.55, 0.31), skin='young_caucasian_male', bright=-0.1,
         dress='full', pose='walk', motion=('08_01', 147), staff='apple', beard=(28, 21, 17), hair_c=(28, 21, 17), yaw=-3),
    dict(gender=1.0, age=0.55, muscle=0.5, weight=0.62, height=0.5, race=RACE(0.64, 0.22), skin='middleage_caucasian_male', bright=-0.05,
         dress='full', pose='talk', motion=('18_08', 1420), staff='lily', beard=(52, 42, 34), hair_c=(52, 42, 34), yaw=12),
    dict(gender=1.0, age=0.34, muscle=0.8, weight=0.48, height=0.54, race=RACE(0.52, 0.34), skin='young_caucasian_male', bright=-0.13,
         dress='short', pose='carry', motion=('70_04', 582), staff=None, beard=(26, 20, 17), hair_c=(26, 20, 17), yaw=0),
    dict(gender=1.0, age=0.3, muscle=0.72, weight=0.44, height=0.56, race=RACE(0.55, 0.31), skin='young_caucasian_male', bright=-0.11,
         dress='short', pose='walk', motion=('91_29', 656), staff=None, beard=(30, 23, 19), hair_c=(30, 23, 19), yaw=-8),
    dict(gender=0.0, age=0.34, muscle=0.5, weight=0.48, height=0.5, race=RACE(0.58, 0.28), skin='young_caucasian_female', bright=-0.06,
         dress='woman', pose='jar', motion=('16_15', 278), staff=None, hair_c=(30, 23, 19), yaw=0, brows=BROW_F),
    dict(gender=0.0, age=0.45, muscle=0.45, weight=0.55, height=0.46, race=RACE(0.62, 0.24), skin='middleage_caucasian_female', bright=-0.05,
         dress='woman', pose='walk', motion=('93_07', 119), staff=None, hair_c=(36, 28, 22), yaw=6, brows=BROW_F),
    dict(gender=0.0, age=0.28, muscle=0.5, weight=0.45, height=0.52, race=RACE(0.55, 0.31), skin='young_caucasian_female', bright=-0.09,
         dress='woman', pose='stand', motion=('77_01', 100), staff=None, hair_c=(26, 20, 17), yaw=-10, brows=BROW_F),
    dict(gender=1.0, age=0.12, muscle=0.5, weight=0.45, height=0.5, race=RACE(0.58, 0.28), skin='young_caucasian_male', bright=-0.08,
         dress='child', pose='walk', motion=('104_19', 366), staff=None, hair_c=(30, 23, 19), yaw=10, hair='short02/short02.mhclo'),
    dict(gender=1.0, age=0.62, muscle=0.55, weight=0.5, height=0.53, race=RACE(0.6, 0.26), skin='middleage_caucasian_male', bright=-0.07,
         dress='full', pose='talk', motion=('19_08', 720), staff=None, beard=(74, 64, 56), hair_c=(74, 64, 56), yaw=18),
    # seven more: a man sitting on the ground by his door, a woman sweeping, a porter crouched at a jar, an old man walking slowly,
    # a mother with her child in her arms, a man calling and pointing, a heavy man walking (the tasks and their props: a reconstruction)
    dict(gender=1.0, age=0.66, muscle=0.45, weight=0.5, height=0.5, race=RACE(0.6, 0.26), skin='old_caucasian_male', bright=-0.06,
         dress='sit', pose='sit', motion=('82_05', 1124), staff=None, beard=(150, 142, 132), hair_c=(132, 124, 114), yaw=8),
    dict(gender=0.0, age=0.5, muscle=0.5, weight=0.5, height=0.48, race=RACE(0.6, 0.26), skin='middleage_caucasian_female', bright=-0.06,
         dress='woman', pose='sweep', motion=('13_23', 2009), staff=None, hair_c=(40, 31, 25), yaw=0, brows=BROW_F),
    dict(gender=1.0, age=0.26, muscle=0.75, weight=0.42, height=0.55, race=RACE(0.52, 0.34), skin='young_caucasian_male', bright=-0.12,
         dress='sit', pose='squat', motion=('69_70', 359), staff=None, beard=(24, 19, 16), hair_c=(24, 19, 16), yaw=0),
    dict(gender=1.0, age=0.84, muscle=0.35, weight=0.45, height=0.46, race=RACE(0.62, 0.24), skin='old_caucasian_male', bright=-0.04,
         dress='full', pose='walk', motion=('91_10', 2167), staff='apple', beard=(196, 190, 180), hair_c=(180, 174, 164), yaw=-4),
    dict(gender=0.0, age=0.3, muscle=0.5, weight=0.5, height=0.5, race=RACE(0.56, 0.3), skin='young_caucasian_female', bright=-0.08,
         dress='woman', pose='baby', motion=('79_89', 443), staff=None, hair_c=(28, 21, 17), yaw=0, brows=BROW_F),
    dict(gender=1.0, age=0.42, muscle=0.6, weight=0.5, height=0.56, race=RACE(0.55, 0.31), skin='middleage_caucasian_male', bright=-0.09,
         dress='full', pose='point', motion=('13_27', 1954), staff=None, beard=(34, 26, 21), hair_c=(34, 26, 21), yaw=0),
    dict(gender=1.0, age=0.5, muscle=0.5, weight=0.85, height=0.52, race=RACE(0.62, 0.24), skin='middleage_caucasian_male', bright=-0.06,
         dress='full', pose='walk', motion=('17_08', 2378), staff='lily', beard=(60, 48, 38), hair_c=(60, 48, 38), yaw=6),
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


def rod(a, b, r, mat, name):
    """a round stick from a to b"""
    d = b - a; L_ = d.length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=r, radius2=r * 0.92, depth=L_)
    rq = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation((a + b) / 2) @ rq, verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me); me.materials.append(mat)
    return ob


def pose_recorded(rig, spec, body):
    """the pose of a person recorded at that moment (mocapkit), set on the ground; the staff in the hand that hangs lowest"""
    mo = spec['motion']
    apply_motion(rig, mo[0], mo[1], mirror=len(mo) > 2 and mo[2])
    P = Poser(rig); P.upd()
    yaw = spec.get('yaw', 0.0)
    for n in ('neck01', 'neck02', 'head'):
        if n in P.pbs:
            P.rotate_about(n, (0, 0, 1), yaw / 3.0)
    real = (group_weights(body, 'HelperGeometry') < 0.5) & (group_weights(body, 'JointCubes') < 0.5)
    ground(rig, body, evaluated, real, 0.012)
    P = Poser(rig); P.upd()
    props = {}
    pose = spec['pose']
    staff_hand = None
    if spec.get('staff'):
        staff_hand = spec.get('staff_hand') or min('LR', key=lambda s_: P.H('wrist.' + s_).z)
        align_grip(P, staff_hand, Vector((0, 0, -1)))
        curl(P, staff_hand)
        g, _, _ = hand_frame(P, staff_hand)
        props['staff'] = (Vector((g.x, g.y, 0.0)), Vector((g.x, g.y, g.z + 0.22)))
    for s_ in 'LR':
        if s_ == staff_hand or (pose == 'jar' and s_ == 'L'):
            continue
        curl(P, s_, {'sweep': 0.9, 'carry': 0.9, 'baby': 0.35, 'squat': 0.6}.get(pose, 0.28), thumb=pose in ('sweep', 'carry'))
    P.upd()
    if pose == 'jar':
        props['head_top_bone'] = True
    return P, props


def pose_person(rig, spec, body=None):
    if spec.get('motion'):
        return pose_recorded(rig, spec, body)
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
def robe(co, dom, real, z_top, z_hem, crotch, mat, name, off0=0.020, flare=0.050, nb=44, nz=22, thick=0.006, pleat=None,
         bones=None, open_front=None, split=None):
    """a tunic's skirt as rings round the hips and both legs, from z_top down to the hem, flaring towards it; pleat (k, amount):
    k soft folds round it, deepening towards the hem, for the cloth to settle from (drape); bones: the body's parts it goes round
    (the legs by default); open_front: half the angle of an opening at the front, in degrees (a cape); split (z, mat2, step): below
    z the garment is the one worn under it (mat2), a little narrower (step), so one cloth shows both: the woollen tunic ending at
    its hem over the linen one reaching to the feet (H 1.195) (the row of the woollen hem kept in ob['hem_row'])"""
    pts = co[np.array([d.startswith(bones or LEGS) for d in dom]) & real]
    rings = []
    for z in np.linspace(z_hem, z_top, nz):
        sl = pts[np.abs(pts[:, 2] - z) < 0.025]
        if len(sl) < 6:
            continue
        h = hull2d(sl[:, :2]); c = sl[:, :2].mean(axis=0)
        f = max(0.0, (crotch - z) / max(crotch - z_hem, 1e-3))
        rr = ring_from_hull(h, c, nb, off0 + flare * f)
        if pleat:
            g = 0.25 + 0.75 * (z_top - z) / max(z_top - z_hem, 1e-3)
            rr = [r_ + pleat[1] * g * math.sin(pleat[0] * 2 * math.pi * i / nb + 0.7 * math.sin(3.1 * i / nb)) for i, r_ in enumerate(rr)]
        if split and z < split[0]:
            rr = [r_ - split[2] for r_ in rr]
        rings.append((z, c, rr))
    bm = bmesh.new(); rows = []
    for (z, c, rr) in rings:
        rows.append([bm.verts.new((c[0] + rr[i] * math.cos(2 * math.pi * i / nb), c[1] + rr[i] * math.sin(2 * math.pi * i / nb), z))
                     for i in range(nb)])
    gap = None
    if open_front:
        a0 = math.radians(-90.0 - open_front); a1 = math.radians(-90.0 + open_front)
        gap = lambda i: a0 <= (2 * math.pi * (i + 0.5) / nb + math.pi) % (2 * math.pi) - math.pi <= a1
    for j in range(len(rows) - 1):
        for i in range(nb):
            if gap and gap(i):
                continue
            bm.faces.new((rows[j][i], rows[j][(i + 1) % nb], rows[j + 1][(i + 1) % nb], rows[j + 1][i]))
    if gap:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    hem_row = None
    if split:
        below = [j for j, (z, c, rr) in enumerate(rings) if z < split[0]]
        hem_row = (max(below) + 1) if below else 0
        for f in bm.faces:
            if max(v.co.z for v in f.verts) <= rings[hem_row - 1][0] + 1e-6 if hem_row > 0 else False:
                f.material_index = 1
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me); me.materials.append(mat)
    if split:
        me.materials.append(split[1]); ob['hem_row'] = hem_row; ob['nb'] = nb
    sol = ob.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = thick
    sub = ob.modifiers.new('smooth', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    return ob


def drape(ob, colliders, frames=30, mass=0.15, bend=0.06, pin=0.012, quality=5):
    """let a garment fall and settle as cloth: pinned along its top (within pin of its highest point), onto the posed body and what
    it already wears (colliders), for frames; then its settled shape is kept and the simulation removed"""
    sc = bpy.context.scene
    if ob.name not in sc.collection.objects:
        sc.collection.objects.link(ob)
    me = ob.data
    ztop = max(v.co.z for v in me.vertices)
    vg = ob.vertex_groups.new(name='pin')
    vg.add([v.index for v in me.vertices if v.co.z > ztop - pin], 1.0, 'REPLACE')
    for c in colliders:
        if c.name not in sc.collection.objects and not c.users_collection:
            sc.collection.objects.link(c)
        if not any(m.type == 'COLLISION' for m in c.modifiers):
            c.modifiers.new('col', 'COLLISION')
        c.collision.thickness_outer = 0.006; c.collision.cloth_friction = 6.0; c.collision.damping = 0.5
    cm = ob.modifiers.new('cloth', 'CLOTH'); ob.modifiers.move(len(ob.modifiers) - 1, 0)
    st = cm.settings
    st.quality = quality; st.mass = mass; st.air_damping = 1.5
    st.tension_stiffness = 15.0; st.compression_stiffness = 15.0; st.shear_stiffness = 15.0; st.bending_stiffness = bend
    st.vertex_group_mass = 'pin'; st.pin_stiffness = 1.0
    cs = cm.collision_settings; cs.use_collision = True; cs.distance_min = 0.005; cs.collision_quality = 3
    cs.use_self_collision = False
    cm.point_cache.frame_start = 1; cm.point_cache.frame_end = frames
    for f in range(1, frames + 1):
        sc.frame_set(f)
    others = [m for m in ob.modifiers if m != cm]
    for m in others:
        m.show_viewport = False
    dg = bpy.context.evaluated_depsgraph_get(); dg.update()
    new = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.remove(cm)
    old = ob.data; ob.data = new
    for m in others:
        m.show_viewport = True
    for p in new.polygons:
        p.use_smooth = True
    sc.frame_set(1)
    return ob


def smooth_boundary(ob, iters=30, lam=0.5, mu=-0.53):
    """the open edges of a garment cut from the body's faces run in steps, face by face; moved along themselves (Taubin's
    smoothing, which hardly shrinks the edge) they become the even line of a woven edge"""
    from collections import defaultdict
    me = ob.data
    ec = defaultdict(int)
    for p in me.polygons:
        vs = list(p.vertices)
        for i in range(len(vs)):
            ec[tuple(sorted((vs[i], vs[(i + 1) % len(vs)])))] += 1
    nbr = defaultdict(list)
    for (a, b), n in ec.items():
        if n == 1:
            nbr[a].append(b); nbr[b].append(a)
    idx = np.array([v for v in nbr if len(nbr[v]) == 2], dtype=np.int64)
    if not len(idx):
        return
    na = np.array([nbr[v][0] for v in idx]); nb_ = np.array([nbr[v][1] for v in idx])
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    for it in range(iters):
        for f in (lam, mu):
            co[idx] = co[idx] + f * ((co[na] + co[nb_]) / 2 - co[idx])
    me.vertices.foreach_set('co', co.ravel()); me.update()


def roll_from_points(pts, radius, mat, name, push=0.004, smooth=4):
    """a rolled hem along a closed ring of points"""
    for it in range(smooth):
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


def collider_from(co, faces, name, keep=None):
    """the posed body as a mesh for the cloth to fall on: only its real skin (MakeHuman's helper shapes and joint cubes left out,
    or the cloth would rest on them)"""
    if keep is not None:
        faces = [f for f in faces if all(keep[v] for v in f)]
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(c) for c in co], [], [tuple(f) for f in faces])
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    return ob


def band(co, dom, real, z, mat, name, off, half=0.03, nb=44, thick=0.012):
    pts = co[np.array([d.startswith(WAIST) for d in dom]) & real]
    for tol in (0.025, 0.05, 0.10, 0.20):
        sl = pts[np.abs(pts[:, 2] - z) < tol]
        if len(sl) >= 8:
            break
    if tol > 0.025:
        print('BAND %s: widened to %.2f m (%d points)' % (name, tol, len(sl)))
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
    P, props = pose_person(rig, spec, body)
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
    if dress == 'sit':
        knee0 = co0[is_('lowerleg01')][:, 2].max()
        thighs = is_(LEGS) & (co0[:, 2] > knee0 + 0.02) & (co0[:, 2] < z_belt0 + 0.05)
        sel_ = up_all | thighs
        parts.append(shell(co, nr, faces, sel_, 0.016, 'tunic%d' % k, LINEN if spec['age'] > 0.5 else WOOLM, 0.005, smooth=2))
        # (the belt follows the waist as it bends: laid over the body where the waist was at rest)
        belt_sel = is_(WAIST) & (np.abs(co0[:, 2] - z_belt0) < 0.028)
        parts.append(shell(co, nr, faces, belt_sel, 0.030, 'belt%d' % k, BELT, 0.010, smooth=1))
        hide |= sel_
    elif dress in ('full', 'woman'):
        z_hem = ankle + 0.05
        parts.append(shell(co, nr, faces, up_all, 0.012, 'linen%d' % k, LINEN, 0.004))
        col_body = collider_from(co, faces, 'collider%d' % k, real)
        hide |= is_(LEGS) & (co[:, 2] > z_hem + 0.05) & (co[:, 2] < z_belt + 0.045)
        wool_up = is_(tuple(u for u in UPPER if u != 'upperarm02')) & (co0[:, 2] > z_belt0 - 0.05)
        parts.append(shell(co, nr, faces, wool_up, 0.021, 'woolup%d' % k, WOOLM, 0.005))
        z_whem = (knee - 0.20) if not woman else (ankle + 0.16)
        # (one cloth: the woollen tunic to its hem, the linen one below it to the feet; let fall over the posed body)
        robe_ = robe(co, dom, real, z_belt + 0.06, z_hem, crotch, WOOLM, 'robe%d' % k, off0=0.030, flare=0.085, nb=96, nz=44,
                     pleat=(9, 0.020), split=(z_whem, LINEN, 0.012))
        drape(robe_, [col_body], mass=0.3, bend=0.8)
        parts.append(robe_)
        hr_, nb_ = robe_['hem_row'], robe_['nb']
        if 0 < hr_ < len(robe_.data.vertices) // nb_:
            parts.append(roll_from_points([Vector(robe_.data.vertices[hr_ * nb_ + i].co) for i in range(nb_)], 0.008, WOOLM,
                                          'hem%d' % k))
        parts.append(band(co, dom, real, z_belt, BELT if not woman else WOOLM, 'belt%d' % k, 0.040))
        if not woman:
            # the white mantle over the shoulders, lower at the back
            # a small cloak thrown round him (H: 'wraps himself in a white mantle'), to the waist, open down the front
            front_gap = (co0[:, 1] < hcy0 - 0.03) & (np.abs(co0[:, 0] - hcx0) < 0.075)
            m_sel = is_(UPPER) & (co0[:, 2] > z_belt0 + 0.04 - 0.06 * back) & ~front_gap
            # (folds fall from the shoulders, deeper as they go down; always outward, so the cloth never enters the body)
            z_top0 = co0[is_(('clavicle', 'shoulder01'))][:, 2].max()
            th_ = np.arctan2(co0[:, 1] - hcy0, co0[:, 0] - hcx0)
            dn_ = np.clip((z_top0 - co0[:, 2]) / 0.30, 0.0, 1.0)
            fold_ = 0.016 * dn_ * (0.5 + 0.5 * np.sin(11.0 * th_ + 1.4 * np.sin(3.0 * th_)))
            mantle = shell(co, nr, faces, m_sel, 0.032, 'mantle%d' % k, MANTLE, 0.008, smooth=3,
                           extra=lambda v: Vector(nr[v]) * float(fold_[v]))
            smooth_boundary(mantle, 30)
            parts.append(mantle)
            parts.append(rim_tube(mantle, 0.008, MANTLE, 'mantlehem%d' % k, push=0.0))
    else:
        z_hem = knee + (0.03 if child else 0.05)
        parts.append(shell(co, nr, faces, up_all, 0.014, 'tunic%d' % k, WOOLM if child else LINEN, 0.005))
        col_body = collider_from(co, faces, 'collider%d' % k, real)
        sk_ = robe(co, dom, real, z_belt + 0.05, z_hem, crotch, WOOLM if child else LINEN, 'skirt%d' % k, off0=0.024, flare=0.07, nb=88,
                   nz=26, pleat=(9, 0.016))
        drape(sk_, [col_body], mass=0.3, bend=0.6)
        parts.append(sk_)
        parts.append(band(co, dom, real, z_belt, BELT, 'belt%d' % k, 0.030))
        hide |= is_(WAIST) & (co[:, 2] > z_hem + 0.06) & (co[:, 2] < z_belt + 0.045)
    # the head: a cap for the men (H), a mantle over the head for the women (reconstruction), bare for the child
    if woman:
        z_veil = bottom0 + H0 * 0.66
        veil_h = (hd | is_('neck')) & ((co0[:, 1] > hcy0 - 0.02) | (co0[:, 2] > z_veil))
        veil_b = is_(tuple(u for u in UPPER if u != 'upperarm02')) & (co0[:, 2] > neck0 - 0.22 - 0.14 * back)
        # (open down the front: the two sides of the veil hang past the cheeks and over the shoulders, the throat and the breast
        # bare between them, so the face is framed by falling cloth, not closed in a hood)
        # (the face and the throat open; the veil closed again on the breast below, as a shawl drawn together there)
        v_front = ((co0[:, 1] < hcy0 - 0.02) & (np.abs(co0[:, 0] - hcx0) < 0.085) & (co0[:, 2] < z_veil - 0.03) &
                   (co0[:, 2] > neck0 - 0.03))
        sel = (veil_h | veil_b) & ~v_front
        th_ = np.arctan2(co0[:, 1] - hcy0, co0[:, 0] - hcx0)
        dn_ = np.clip((co0[:, 2].max() - co0[:, 2]) / 0.35, 0.0, 1.0)
        # (looser as it falls: further from the body below the crown, with folds)
        vfold_ = dn_ * (0.016 + 0.012 * (0.5 + 0.5 * np.sin(9.0 * th_ + 1.1 * np.sin(2.0 * th_))))
        # (and it falls straight from the sides of the head to the shoulders, as cloth hangs, never drawn in round the neck: on the
        # posed body, every point of it between the neck's foot and the jaw is held out from the neck's axis to the head's breadth)
        hd_p = co[hd]; hc_ = hd_p.mean(axis=0)
        nk_ = is_('neck'); nb_ = co[nk_ & (co0[:, 2] < neck0 + 0.02)]
        nc_ = nb_.mean(axis=0) if len(nb_) else hc_ - np.array([0.0, 0.0, 0.15])
        ax_ = hc_ - nc_; ax_ = ax_ / max(1e-6, np.linalg.norm(ax_))
        t_jaw = float(((hd_p - nc_) @ ax_).min()) + 0.03
        r_t = 0.5 * float(co0[hd][:, 0].max() - co0[hd][:, 0].min()) + 0.02
        rel = co - nc_; tt = rel @ ax_; qq = rel - np.outer(tt, ax_); rad = np.linalg.norm(qq, axis=1)
        w_c = np.clip((t_jaw - tt) / 0.04, 0.0, 1.0) * np.clip((tt + 0.06) / 0.06, 0.0, 1.0)
        push_ = np.where(rad < r_t, (r_t - rad) * w_c, 0.0)
        qn_ = qq / np.maximum(rad, 1e-6)[:, None]
        # (and below the shoulders it hangs as cloth does: straight down from whatever stands furthest forward above it, the breast,
        # never drawn in under it; worked on the posed body, which stands facing -y)
        pts_ = co + nr * (0.022 + vfold_)[:, None] + qn_ * push_[:, None]
        hang_ = np.zeros(len(co))
        z_sh_ = float(nc_[2]) - 0.04
        fr_ = np.nonzero(sel & (pts_[:, 1] < float(nc_[1])) & (pts_[:, 2] < z_sh_))[0]
        if len(fr_):
            bins_ = np.round(pts_[fr_, 0] / 0.025).astype(int)
            for b_ in np.unique(bins_):
                ids = fr_[bins_ == b_]; ids = ids[np.argsort(-pts_[ids, 2])]
                run = 1e9
                for i_ in ids:
                    run = min(run, pts_[i_, 1])
                    hang_[i_] = min(0.0, run - pts_[i_, 1])
        veil = shell(co, nr, faces, sel, 0.022, 'veil%d' % k, MANTLE if k % 2 == 0 else WOOLM, 0.006, subsurf=2, smooth=4,
                     extra=lambda v: Vector(nr[v]) * float(vfold_[v]) + Vector(qn_[v]) * float(push_[v]) + Vector((0.0, hang_[v], 0.0)))
        smooth_boundary(veil, 30)
        parts.append(veil)
        parts.append(rim_tube(veil, 0.006, MANTLE if k % 2 == 0 else WOOLM, 'veilhem%d' % k, push=0.0))
        hide |= sel & ~is_('neck')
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
    pose_ = spec['pose']
    if pose_ in ('sweep', 'carry', 'squat', 'baby'):
        gl, _, _ = hand_frame(P, 'L'); gr, _, _ = hand_frame(P, 'R')
    if pose_ == 'sweep':
        # a broom of palm-leaf ribs bound to a handle (a reconstruction): the handle through both hands, its head on the ground
        hi_, lo_ = (gl, gr) if gl.z > gr.z else (gr, gl)
        dv = lo_ - hi_
        if dv.length > 0.05 and dv.normalized().z < -0.2:
            dv.normalize(); t_ = (lo_.z - 0.05) / -dv.z; foot_ = lo_ + dv * t_
            parts.append(rod(foot_ - dv * 0.22, hi_ - dv * 0.12, 0.014, wood_mat(), 'broomstick%d' % k))
            head = lathe([(0.0, -0.02), (0.13, -0.02), (0.10, 0.10), (0.035, 0.30), (0.02, 0.32), (0.0, 0.32)], 18, SACKM,
                         'broomhead%d' % k)
            head.rotation_mode = 'QUATERNION'; head.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(-dv)
            head.location = foot_ + Vector((0.0, 0.0, -0.03)); head.scale = (1.0, 0.45, 1.0)
            parts.append(head)
    if pose_ == 'carry':
        # a jar carried by its neck in the hand that hangs lowest (a reconstruction)
        g_ = gl if gl.z < gr.z else gr
        jar = lathe([(0.0, 0.0), (0.05, 0.0), (0.09, 0.05), (0.12, 0.13), (0.115, 0.20), (0.08, 0.26), (0.045, 0.29), (0.04, 0.32),
                     (0.05, 0.335), (0.0, 0.335)], 22, CLAY, 'jar%d' % k)
        jar.location = (g_.x, g_.y, g_.z - 0.30)
        parts.append(jar)
    if pose_ == 'squat':
        # the jar he is about to lift, on the ground before him
        c_ = (gl + gr) / 2
        jar = lathe([(0.0, 0.0), (0.06, 0.0), (0.11, 0.06), (0.145, 0.16), (0.14, 0.24), (0.10, 0.32), (0.055, 0.36), (0.05, 0.40),
                     (0.065, 0.42), (0.0, 0.42)], 24, CLAY, 'jar%d' % k)
        jar.location = (c_.x, c_.y, 0.0)
        parts.append(jar)
    if pose_ == 'baby':
        # her child in her arms, swaddled in linen (a reconstruction)
        el_, er_ = P.H('lowerarm01.L'), P.H('lowerarm01.R')
        ax_ = (el_ - gr); ax_.z = ax_.z * 0.3
        if ax_.length > 1e-3:
            ax_.normalize()
            c_ = (gl + gr + el_ + er_) / 4 + Vector((0.0, -0.05, 0.06))
            rq = Vector((0, 0, 1)).rotation_difference(ax_)
            def piece(prof, seg, mat_, nm):
                o_ = lathe(prof, seg, mat_, nm)
                o_.rotation_mode = 'QUATERNION'; o_.rotation_quaternion = rq; o_.location = c_
                return o_
            # (the bundle from the feet, s = -0.20, to the shoulders, s = +0.13)
            parts.append(piece([(0.0, -0.20), (0.030, -0.195), (0.050, -0.16), (0.062, -0.10), (0.068, -0.02), (0.069, 0.06),
                                (0.064, 0.115), (0.050, 0.135), (0.0, 0.14)], 20, LINEN, 'swaddle%d' % k))
            for b0, b1 in ((-0.115, -0.085), (0.005, 0.035)):
                rb_ = 0.004 + (0.060 if b0 < 0 else 0.070)
                parts.append(piece([(0.0, b0), (rb_, b0), (rb_, b1), (0.0, b1)], 20, WOOLM, 'swaddleband%d_%d' % (k, int(b0 * 1000))))
            up_ = Vector((0.0, -0.45, 1.0)); up_ = (up_ - ax_ * up_.dot(ax_)).normalized()
            hc_ = c_ + ax_ * 0.185
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=12, radius=0.056, matrix=Matrix.Translation(hc_ + up_ * 0.006))
            me = bpy.data.meshes.new('babyhead%d' % k); bm.to_mesh(me); bm.free()
            for p in me.polygons:
                p.use_smooth = True
            bh = bpy.data.objects.new('babyhead%d' % k, me); me.materials.append(body.material_slots[0].material); parts.append(bh)
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=12, radius=0.066, matrix=Matrix.Translation(hc_ - up_ * 0.024))
            me = bpy.data.meshes.new('hood%d' % k); bm.to_mesh(me); bm.free()
            for p in me.polygons:
                p.use_smooth = True
            hood = bpy.data.objects.new('hood%d' % k, me); me.materials.append(LINEN); parts.append(hood)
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
    for q in list(bpy.data.objects):
        if q.name.startswith('collider%d' % k):
            bpy.data.objects.remove(q, do_unlink=True)
        elif any(m.type == 'COLLISION' for m in q.modifiers):
            for m in [m for m in q.modifiers if m.type == 'COLLISION']:
                q.modifiers.remove(m)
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
