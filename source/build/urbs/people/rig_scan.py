"""A person made by someone else (a scan or a sculpt from Sketchfab, CC0 or CC BY, its maker credited) fitted with MPFB's default
skeleton and moved by loops of recorded human movement (CMU Graphics Lab Motion Capture Database; BVH conversion by Bruce Hahne).

The figure is scaled to its height and turned to face -Y; an MPFB body of like build is scaled to it and posed as the figure stands
(arms and legs swung to its hands and feet); that pose becomes the skeleton's rest; the body's skin weights are carried to the figure
by nearest surface and smoothed; then each loop is baked as in actors.py (rotation transfer, limbs laid along the recorded segments,
gaze levelled, soles on the ground) and the figure, its skeleton and its loops are written as one GLB, with a JSON note beside it.
    blender --background --python rig_scan.py -- OUTDIR WHO
"""
import bpy, bmesh, math, os, sys, json
import numpy as np
from mathutils import Vector, Matrix, Quaternion, kdtree

PEOPLE_DIR = '/tmp/claude-0/s/927226695634/scratchpad/bab/people'
sys.path.insert(0, PEOPLE_DIR)
import mocapkit as MK
import bvhpose
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.objectservice import ObjectService

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(argv[0]); WHO = argv[1]
DL = '/tmp/claude-0/s/927226695634/scratchpad/skf_people/dl'
TEX = os.path.join(OUT, 'tex_' + WHO); os.makedirs(TEX, exist_ok=True)
RACE = lambda c, a: {'caucasian': c, 'african': a, 'asian': round(1.0 - c - a, 2)}

SCANS = {
    # "arab man" by darkknightz714 (Sketchfab, CC BY 4.0): turban, beard, a long white tunic with a sash over green trousers
    'turban': dict(src=DL + '/285_dd2e28cb/scene.gltf', height=1.80, crown=1.71, faces=40000,
                   mpfb=dict(gender=1.0, age=0.5, muscle=0.55, weight=0.5, height=0.5, race=RACE(0.6, 0.25)),
                   clips=['walk', 'talk', 'listen', 'idle'], recolor=[(70, 175, 222, 0.75)], skirt=dict(gap=0.035, low=0.30)),
    # "Medieval woman figure" by mikurban (Sketchfab, CC BY 4.0): a long gown in two parts, apron, belt, head kerchief; the bare body
    # under the clothes is cut away where the clothes cover it, so it cannot show through them when she moves
    'gown': dict(src=DL + '/w56_3b6553e6/scene.gltf', height=1.58, crown=1.53, faces=40000, skin_mat='woman_body',
                 skirt=dict(gap=0.0, low=0.03, **{'not': ['shoe_', 'woman_body']}),
                 mpfb=dict(gender=0.0, age=0.5, muscle=0.5, weight=0.5, height=0.35, race=RACE(0.6, 0.25)),
                 clips=['walk', 'talk', 'listen', 'idle']),
    # "Arab Female with Abaya" by Dr Helmi Norman (Sketchfab, CC BY 4.0): a long dress and a head scarf
    'abaya': dict(src=DL + '/w227_f6229562/scene.gltf', height=1.62, crown=1.58, faces=40000, skirt=dict(gap=0.0, low=0.09),
                  mpfb=dict(gender=0.0, age=0.45, muscle=0.5, weight=0.5, height=0.4, race=RACE(0.6, 0.25)),
                  clips=['walk', 'talk', 'listen', 'idle']),
}
DRESSED = '/tmp/claude-0/s/927226695634/scratchpad/bab/dress/out'
# Renderpeople scans (Sketchfab, CC BY 4.0) dressed by dress.py: their size kept, the long tunics hung from both thighs
SCANS['eric'] = dict(src=DRESSED + '/eric.glb', keep_scale=True, faces=10 ** 6, note=DRESSED + '/eric_dress.json',
                     mpfb=dict(gender=1.0, age=0.45, muscle=0.55, weight=0.45, height=0.45, race=RACE(0.8, 0.1)),
                     clips=['walk', 'talk', 'listen', 'idle'], skirt=dict(gap=0.0, low=0.03, only=['linen_tunic', 'wool_tunic']),
                     sole_mat='eric_skin', tex={'eric_skin': 1024})
SCANS['sophia'] = dict(src=DRESSED + '/sophia.glb', keep_scale=True, faces=10 ** 6, note=DRESSED + '/sophia_dress.json',
                       mpfb=dict(gender=0.0, age=0.4, muscle=0.5, weight=0.45, height=0.35, race=RACE(0.8, 0.1)),
                       clips=['walk', 'talk', 'listen', 'idle'], skirt=dict(gap=0.0, low=0.03, only=['dress']),
                       sole_mat='sophia_skin', tex={'sophia_skin': 1024})
# the same scans prepared bare (dress.py ... bare): skeleton and loops first, the clothes after (cloth.py), so that they are sewn and
# hung in the person's own stance; the scan's pictures kept large (cloth.py bakes what shows of them to a picture of their own)
# (the MPFB body only lends its skin weights to the scan, by nearest surface: its build is set near each person's, not shown)
MPFB_OF = {'eric': SCANS['eric']['mpfb'], 'sophia': SCANS['sophia']['mpfb'],
           'nathan': dict(gender=1.0, age=0.4, muscle=0.55, weight=0.45, height=0.55, race=RACE(0.8, 0.1)),
           'manuel': dict(gender=1.0, age=0.45, muscle=0.5, weight=0.5, height=0.5, race=RACE(0.8, 0.1)),
           'carla': dict(gender=0.0, age=0.4, muscle=0.5, weight=0.45, height=0.45, race=RACE(0.8, 0.1)),
           'claudia': dict(gender=0.0, age=0.45, muscle=0.5, weight=0.45, height=0.5, race=RACE(0.8, 0.1))}
for _w in MPFB_OF:
    SCANS[_w + '_bare'] = dict(src=DRESSED + '/' + _w + '_bare.glb', keep_scale=True, faces=10 ** 6, note=DRESSED + '/' + _w + '_bare.json',
                               mpfb=MPFB_OF[_w], clips=['walk', 'talk', 'listen', 'idle'], tex={'': 4096})
S = SCANS[WHO]
CLIPS = {
    'walk': ('91_29', 700, 100, 180), 'walk_slow': ('91_10', 2167, 110, 220), 'talk': ('18_08', 737, 440, 620),
    'listen': ('18_08', 481, 440, 620),
    'idle': ('77_02', 469, 360, 760), 'carry': ('70_04', 582, 100, 190), 'sweep': ('13_23', 2009, 360, 900),
    'sit': ('82_05', 1124, 480, 960), 'point': ('13_27', 1954, 360, 900),
}

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
vs = bpy.context.scene.view_settings; vs.view_transform = 'Standard'; vs.look = 'None'


def evaluated_co(ob):
    dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg); me = ev.to_mesh()
    c = np.array([ob.matrix_world @ v.co for v in me.vertices]); ev.to_mesh_clear(); return c


def apply_all(ob):
    bpy.context.view_layer.objects.active = ob
    for o in bpy.context.view_layer.objects:
        o.select_set(o is ob)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)


# ------------------------------------------------------------------ 1. the figure: joined, scaled, standing on z = 0, facing -Y
bpy.ops.import_scene.gltf(filepath=S['src'], merge_vertices=True)
parts = [o for o in bpy.data.objects if o.type == 'MESH']
for o in parts:
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
for o in [o for o in bpy.data.objects if o.type == 'EMPTY']:
    bpy.data.objects.remove(o, do_unlink=True)
bpy.context.view_layer.objects.active = parts[0]
for o in parts:
    o.select_set(True)
if len(parts) > 1:
    bpy.ops.object.join()
fig = bpy.context.view_layer.objects.active; fig.name = WHO + '_figure'
apply_all(fig)
co = np.array([v.co for v in fig.data.vertices])
h0 = co[:, 2].max() - co[:, 2].min()
k = 1.0 if S.get('keep_scale') else S['height'] / h0
mid = co[(co[:, 2] > co[:, 2].min() + 0.4 * h0) & (co[:, 2] < co[:, 2].min() + 0.6 * h0)]
cx, cy = float(np.median(mid[:, 0])), float(np.median(mid[:, 1]))
if S.get('keep_scale'):
    cx = cy = 0.0
fig.location = (-cx * k, -cy * k, -co[:, 2].min() * k); fig.scale = (k, k, k)
apply_all(fig)
co = np.array([v.co for v in fig.data.vertices]); H = co[:, 2].max()
# which way it faces: its toes reach further from the ankles than its heels do
feet = co[co[:, 2] < 0.03 * H]; ank = co[(co[:, 2] > 0.06 * H) & (co[:, 2] < 0.09 * H)]
fwd_neg = (ank[:, 1].mean() - feet[:, 1].min()) > (feet[:, 1].max() - ank[:, 1].mean())
if not fwd_neg:
    fig.rotation_euler = (0, 0, math.pi); apply_all(fig)
    co = np.array([v.co for v in fig.data.vertices])
print('FIGURE', len(co), 'verts; height', round(float(H), 3), 'scale', round(k, 3), 'turned', not fwd_neg)

# the bare body under the clothes cut away (a ray along each skin point's normal that meets cloth within 7 cm: covered)
if S.get('skin_mat'):
    from mathutils.bvhtree import BVHTree
    slot = [i for i, sl in enumerate(fig.material_slots) if sl.material and sl.material.name.startswith(S['skin_mat'])][0]
    bm = bmesh.new(); bm.from_mesh(fig.data); bm.faces.ensure_lookup_table(); bm.verts.ensure_lookup_table()
    cloth = [f for f in bm.faces if f.material_index != slot]
    cb = bmesh.new()
    vmap = {}
    for f in cloth:
        vs_ = []
        for v in f.verts:
            if v.index not in vmap:
                vmap[v.index] = cb.verts.new(v.co)
            vs_.append(vmap[v.index])
        try:
            cb.faces.new(vs_)
        except ValueError:
            pass
    tree = BVHTree.FromBMesh(cb)
    skin_v = {v for f in bm.faces if f.material_index == slot for v in f.verts}
    covered = set()
    for v in skin_v:
        hit = tree.ray_cast(v.co + v.normal * 0.001, v.normal, 0.07)
        if hit[0] is not None:
            covered.add(v.index)
    gone = [f for f in bm.faces if f.material_index == slot and all(v.index in covered for v in f.verts)]
    bmesh.ops.delete(bm, geom=gone, context='FACES_ONLY')
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(fig.data); bm.free(); cb.free(); fig.data.update()
    print('SKIN: of', len(skin_v), 'bare points', len(covered), 'are under cloth;', len(gone), 'faces cut away')

# fewer faces for a live picture (its texture coordinates kept)
nf = len(fig.data.polygons)
if nf > S['faces']:
    dm = fig.modifiers.new('fewer', 'DECIMATE'); dm.ratio = S['faces'] / nf; dm.use_collapse_triangulate = True
    bpy.context.view_layer.objects.active = fig; bpy.ops.object.modifier_apply(modifier=dm.name)
print('FACES', nf, '->', len(fig.data.polygons))
co = np.array([v.co for v in fig.data.vertices])

# ------------------------------------------------------------------ 2. an MPFB body of like build, scaled to the figure
info = HumanService._create_default_human_info_dict()
info['name'] = WHO; info['rig'] = 'default'
M_ = S['mpfb']
info['phenotype'] = {'gender': M_['gender'], 'age': M_['age'], 'muscle': M_['muscle'], 'weight': M_['weight'], 'proportions': 0.6,
                     'height': M_['height'], 'cupsize': 0.5, 'firmness': 0.5, 'race': M_['race']}
info['eyes'] = ''; info['eyebrows'] = ''; info['eyelashes'] = ''; info['hair'] = ''; info['clothes'] = []
info['skin_mhmat'] = ''
st = HumanService.get_default_deserialization_settings(); st['subdiv_levels'] = 0
body = HumanService.deserialize_from_dict(info, st)
rig = ObjectService.find_object_of_type_amongst_nearest_relatives(body, 'Skeleton')
rig.name = WHO
for o in [o for o in bpy.data.objects if o.type == 'MESH' and o not in (body, fig)]:
    bpy.data.objects.remove(o, do_unlink=True)
for m in list(body.modifiers):
    if m.type in ('SUBSURF', 'MASK'):
        body.modifiers.remove(m)
if body.data.shape_keys:
    k_ = body.shape_key_add(name='mix', from_mix=True); cs_ = [d.co.copy() for d in k_.data]; body.shape_key_clear()
    for v, c in zip(body.data.vertices, cs_):
        v.co = c
bm = bmesh.new(); bm.from_mesh(body.data); dl = bm.verts.layers.deform.active; gi = body.vertex_groups['body'].index
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v[dl].get(gi, 0.0) < 0.5], context='VERTS'); bm.to_mesh(body.data); bm.free()
BONES = {b.name for b in rig.data.bones}
for g in list(body.vertex_groups):
    if g.name not in BONES:
        body.vertex_groups.remove(g)
# every bone that the recording does not move (face, fingers, toes, breasts) gives its weight to its nearest moved ancestor
def kept(bn):
    b_ = rig.data.bones[bn]
    while b_ and b_.name not in MK.MAPB:
        b_ = b_.parent
    return b_.name if b_ else 'root'


def weights_of(ob):
    names_ = [g.name for g in ob.vertex_groups]; keep_ = sorted({kept(n) for n in names_})
    col = {n: keep_.index(kept(n)) for n in names_}
    W_ = np.zeros((len(ob.data.vertices), len(keep_)), dtype=np.float32)
    for v in ob.data.vertices:
        for e in v.groups:
            W_[v.index, col[names_[e.group]]] += e.weight
    return W_, keep_


def side_weight(W_, keep_, test):
    cols = [i for i, n in enumerate(keep_) if test(n)]
    return W_[:, cols].sum(axis=1) if cols else np.zeros(len(W_))


Wb, KEEP = weights_of(body)
co = np.array([v.co for v in fig.data.vertices])
kdf = kdtree.KDTree(len(co))
for i, p in enumerate(co):
    kdf.insert(Vector(p), i)
kdf.balance()


def near_d(P):
    return np.array([kdf.find(Vector(p))[2] for p in P])


# its size and place: the MPFB face (brows to mouth, the front 3.5 cm) laid on the figure's face
bco = np.array([body.matrix_world @ v.co for v in body.data.vertices])
crown = float(bco[:, 2].max())
hw = side_weight(Wb, KEEP, lambda n: n in ('head', 'neck03'))
hv = bco[hw > 0.95]
face = hv[(hv[:, 1] < hv[:, 1].min() + 0.035) & (hv[:, 2] < crown - 0.07) & (hv[:, 2] > crown - 0.17)]
best = None
for s_try in np.arange(0.88, 1.14, 0.01):
    for dy in np.arange(-0.16, 0.161, 0.01):
        for dx in (-0.03, -0.015, 0.0, 0.015, 0.03):
            P = face * s_try + np.array([dx, dy, 0.0])
            c_ = float(np.median(near_d(P[::2])))
            if best is None or c_ < best[0]:
                best = (c_, s_try, dy, dx)
c0, s0, dy0, dx0 = best
for s_try in np.arange(s0 - 0.01, s0 + 0.011, 0.0025):          # finer about the best
    for dy in np.arange(dy0 - 0.01, dy0 + 0.011, 0.0025):
        for dx in np.arange(dx0 - 0.0075, dx0 + 0.008, 0.0025):
            c_ = float(np.median(near_d(face * s_try + np.array([dx, dy, 0.0]))))
            if c_ < best[0]:
                best = (c_, s_try, dy, dx)
print('FACE FIT: median gap', round(best[0] * 100, 2), 'cm; scale', round(best[1], 3), 'crown', round(crown * best[1], 3),
      'shift y', round(best[2], 3), 'x', round(best[3], 3))
s_ = float(best[1])
rig.scale = (s_, s_, s_); rig.location = (float(best[3]), float(best[2]), 0.0)
bpy.context.view_layer.update()
bpy.context.view_layer.objects.active = rig
for x in bpy.context.view_layer.objects:
    x.select_set(x in (rig, body))
bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
bpy.context.view_layer.update()
bco = evaluated_co(body)
print('MPFB crown now', round(float(bco[:, 2].max()), 3))

# the skeleton's T-pose (for the rotation transfer), recorded in the armature's space before any re-rest
MK.tpose(rig)
TP = {pb.name: pb.matrix.copy() for pb in rig.pose.bones}
for pb in rig.pose.bones:
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
bpy.context.view_layer.update()
MW = rig.matrix_world; MWi = MW.inverted()


def head_w(n): return MW @ rig.pose.bones[n].head
def tail_w(n): return MW @ rig.pose.bones[n].tail


def swing_to(n, pivot, cur, target):
    """turn bone n (and all below it) about pivot so that the direction cur points along target"""
    q = Vector(cur).normalized().rotation_difference(Vector(target).normalized())
    pb = rig.pose.bones[n]; Mw = MW @ pb.matrix
    pb.matrix = MWi @ (Matrix.Translation(pivot) @ q.to_matrix().to_4x4() @ Matrix.Translation(-pivot) @ Mw)
    bpy.context.view_layer.update()


# ------------------------------------------------------------------ 3. the body posed as the figure stands
def bone_axis(n, ax):
    M3 = (MW @ rig.pose.bones[n].matrix).to_3x3(); return Vector(M3.col[ax]).normalized()


def fit_limb(upper, lower, end_test, grid_a, grid_f, grid_e, label):
    """turn the upper bone about its head (two angles) and the lower bone about its head (one angle, its own x axis) so that the
    vertices of the end (hand or foot) lie on the figure's surface"""
    bpy.context.view_layer.update()
    P0 = evaluated_co(body)
    endw = side_weight(Wb, KEEP, end_test)
    E = P0[endw > 0.6]
    piv = np.array(head_w(upper)); elb0 = np.array(head_w(lower)); ax_e0 = np.array(bone_axis(lower, 0))
    before = float(np.median(near_d(E)))
    best = (before, None)
    for da in grid_a:
        for df in grid_f:
            R = np.array(Matrix.Rotation(math.radians(df), 3, 'X') @ Matrix.Rotation(math.radians(da), 3, 'Y'))
            E1 = (E - piv) @ R.T + piv; elb = R @ (elb0 - piv) + piv; ax_e = R @ ax_e0
            for de in grid_e:
                Re = np.array(Matrix.Rotation(math.radians(de), 3, Vector(ax_e)))
                E2 = (E1 - elb) @ Re.T + elb
                c_ = float(np.median(near_d(E2[::3])))
                if c_ < best[0]:
                    best = (c_, (da, df, de))
    if best[1] is None:
        print('FIT', label, 'kept as it was; median gap', round(before * 100, 2), 'cm'); return
    da, df, de = best[1]
    R4 = (Matrix.Rotation(math.radians(df), 4, 'X') @ Matrix.Rotation(math.radians(da), 4, 'Y'))
    pb = rig.pose.bones[upper]; Mw = MW @ pb.matrix; pv = Vector(piv)
    pb.matrix = MWi @ (Matrix.Translation(pv) @ R4 @ Matrix.Translation(-pv) @ Mw); bpy.context.view_layer.update()
    if de:
        pl = rig.pose.bones[lower]; Mw = MW @ pl.matrix; ev = head_w(lower); axv = bone_axis(lower, 0)
        pl.matrix = MWi @ (Matrix.Translation(ev) @ Matrix.Rotation(math.radians(de), 4, axv) @ Matrix.Translation(-ev) @ Mw)
        bpy.context.view_layer.update()
    after = float(np.median(near_d(evaluated_co(body)[endw > 0.6])))
    print('FIT', label, 'angles', best[1], 'median gap', round(before * 100, 2), '->', round(after * 100, 2), 'cm')


A_ = np.arange(-56, 57, 4.0); F_ = np.arange(-24, 25, 4.0); E_ = np.arange(-24, 43, 6.0)
for side in ('L', 'R'):
    fit_limb('upperarm01.' + side, 'lowerarm01.' + side, lambda n, s=side: n == 'wrist.' + s, A_, F_, E_, 'arm ' + side)
for side in ('L', 'R'):
    fit_limb('upperleg01.' + side, 'lowerleg01.' + side, lambda n, s=side: n == 'foot.' + s, np.arange(-12, 13, 2.0),
             np.arange(-12, 13, 3.0), np.arange(-6, 13, 3.0), 'leg ' + side)
P_ = evaluated_co(body)
for nm, test in (('face', None), ('hands', lambda n: n.startswith('wrist')), ('feet', lambda n: n.startswith('foot'))):
    if test is None:
        Q = P_[(hw > 0.95)]; Q = Q[(Q[:, 1] < Q[:, 1].min() + 0.035)]
    else:
        Q = P_[side_weight(Wb, KEEP, test) > 0.6]
    d_ = near_d(Q); print('GAP', nm, 'median', round(float(np.median(d_)) * 100, 2), 'cm; 90%', round(float(np.percentile(d_, 90)) * 100, 2), 'cm')

# the posed body baked, and that pose made the skeleton's rest
bpy.context.view_layer.objects.active = body
for x in bpy.context.view_layer.objects:
    x.select_set(x is body)
am = [m for m in body.modifiers if m.type == 'ARMATURE'][0]
bpy.ops.object.modifier_apply(modifier=am.name)
bpy.context.view_layer.objects.active = rig
for x in bpy.context.view_layer.objects:
    x.select_set(x is rig)
bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.select_all(action='SELECT'); bpy.ops.pose.armature_apply(selected=False)
bpy.ops.object.mode_set(mode='OBJECT')
print('RESTED in the figure\'s stance')

# ------------------------------------------------------------------ 4. the body's weights carried to the figure, and smoothed
body.data.update()
bco = np.array([body.matrix_world @ v.co for v in body.data.vertices])
bno = np.array([v.normal for v in body.data.vertices])
W, names = weights_of(body)
kd = kdtree.KDTree(len(bco))
for i, p in enumerate(bco):
    kd.insert(Vector(p), i)
kd.balance()
co = np.array([v.co for v in fig.data.vertices]); fno = np.array([v.normal for v in fig.data.vertices])
Wf = np.zeros((len(co), W.shape[1]), dtype=np.float32)
dist = np.zeros(len(co)); fell_back = 0
for i, p in enumerate(co):
    near = kd.find_n(Vector(p), 16)
    js = [j for (_, j, _) in near]; ds = np.array([d for (_, _, d) in near])
    ok = bno[js] @ fno[i] > 0.2
    if not ok.any():
        ok = np.zeros(len(js), bool); ok[0] = True; fell_back += 1
    js = np.array(js)[ok][:6]; ds = ds[ok][:6]
    ws = 1.0 / np.maximum(ds, 2e-3) ** 2
    Wf[i] = (W[js] * ws[:, None]).sum(axis=0) / ws.sum()
    dist[i] = ds[0]
print('CARRIED: normals disagreed everywhere near', fell_back, 'of', len(co), 'points')
# evened over the figure's own surface; more where the figure stands far from the body (loose cloth, a turban, a beard)
nb = [[] for _ in range(len(co))]
for e in fig.data.edges:
    a, b = e.vertices; nb[a].append(b); nb[b].append(a)
for it in range(12):
    mean = np.array([Wf[n_].mean(axis=0) if n_ else Wf[i] for i, n_ in enumerate(nb)])
    lam = np.clip(0.25 + dist / 0.06, 0.25, 0.85)[:, None]
    Wf = Wf * (1 - lam) + mean * lam
# a skirt (a gown, or a tunic's hem standing off the legs) hangs from both thighs and the hips, never from one shin: so it swings
# as cloth does instead of parting into two trouser legs
if S.get('skirt'):
    sk = S['skirt']; col = {n: j for j, n in enumerate(names)}
    legcols = [j for n, j in col.items() if n.startswith(('upperleg', 'lowerleg', 'foot'))]
    legw = Wf[:, legcols].sum(axis=1)
    mat_of = np.zeros(len(co), dtype=int)
    for p_ in fig.data.polygons:
        for vi in p_.vertices:
            mat_of[vi] = p_.material_index
    skip = {i for i, sl in enumerate(fig.material_slots) if sl.material and any(sl.material.name.startswith(x) for x in sk.get('not', []))}
    if sk.get('only'):
        skip |= {i for i, sl in enumerate(fig.material_slots) if not (sl.material and any(sl.material.name.startswith(x) for x in sk['only']))}
    Zh = float((MW @ rig.data.bones['root'].head_local).z); Zl = sk.get('low', 0.06)
    sel = (legw > 0.35) & (co[:, 2] > Zl) & (co[:, 2] < Zh) & (dist > sk.get('gap', 0.0)) & ~np.isin(mat_of, list(skip))
    u = np.clip((Zh - co[:, 2]) / (Zh - Zl), 0.0, 1.0)
    a_ = (0.15 + 0.55 * u)[sel]
    sd = 0.5 + 0.42 * np.tanh(co[sel, 0] / 0.07)
    new_w = np.zeros((int(sel.sum()), Wf.shape[1]), dtype=np.float32)
    new_w[:, col['upperleg01.L']] = a_ * sd; new_w[:, col['upperleg01.R']] = a_ * (1 - sd); new_w[:, col['root']] = 1 - a_
    Wf[sel] = new_w
    for it in range(4):                                        # the seam between skirt and the rest evened
        mean = np.array([Wf[n_].mean(axis=0) if n_ else Wf[i] for i, n_ in enumerate(nb)])
        Wf = Wf * 0.5 + mean * 0.5
    print('SKIRT', int(sel.sum()), 'points hang from both thighs and the hips')
cut = np.sort(Wf, axis=1)[:, -4][:, None]; Wf[Wf < cut] = 0
Wf /= np.maximum(Wf.sum(axis=1, keepdims=True), 1e-9)
for nm in names:
    if nm not in fig.vertex_groups:
        fig.vertex_groups.new(name=nm)
for j, nm in enumerate(names):
    idx = np.nonzero(Wf[:, j] > 1e-4)[0]
    vg = fig.vertex_groups[nm]
    for i in idx:
        vg.add([int(i)], float(Wf[i, j]), 'REPLACE')
for g in list(fig.vertex_groups):
    if not any(True for v in fig.data.vertices for e in v.groups if e.group == g.index):
        fig.vertex_groups.remove(g)
fig.parent = rig
amf = fig.modifiers.new('Armature', 'ARMATURE'); amf.object = rig
print('WEIGHTS', len(fig.vertex_groups), 'groups; median distance to the body', round(float(np.median(dist)), 3), 'max', round(float(dist.max()), 3))
bpy.data.objects.remove(body, do_unlink=True)

# ------------------------------------------------------------------ 5. the loops
for pb in rig.pose.bones:
    pb.rotation_mode = 'QUATERNION'
MAPPED = sorted([pb for pb in rig.pose.bones if pb.name in MK.MAPB], key=lambda pb: MK.depth(pb.bone))


def rest_all():
    for pb in rig.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    bpy.context.view_layer.update()


def apply_motion_tp(rec, f):
    """mocapkit.apply_motion with the T-pose recorded before the re-rest (TP); unmapped bones (fingers, face) keep the figure's own"""
    m = MK.motion(rec); D = m.deltas(f)
    rest_all()
    MW3 = rig.matrix_world.to_3x3(); MWi3 = MW3.inverted()
    for pb in MAPPED:
        Da = MWi3 @ Matrix(D[MK.MAPB[pb.name]].tolist()) @ MW3
        R = Da @ TP[pb.name].to_3x3()
        bpy.context.view_layer.update()
        pb.matrix = Matrix.Translation(pb.head.copy()) @ R.to_4x4()
    bpy.context.view_layer.update()


SEG = {}
for s_, S_ in (('L', 'Left'), ('R', 'Right')):
    SEG.update({'clavicle.' + s_: (S_ + 'Shoulder', S_ + 'Arm'),
                'upperarm01.' + s_: (S_ + 'Arm', S_ + 'ForeArm'), 'upperarm02.' + s_: (S_ + 'Arm', S_ + 'ForeArm'),
                'lowerarm01.' + s_: (S_ + 'ForeArm', S_ + 'Hand'), 'lowerarm02.' + s_: (S_ + 'ForeArm', S_ + 'Hand'),
                'upperleg01.' + s_: (S_ + 'UpLeg', S_ + 'Leg'), 'upperleg02.' + s_: (S_ + 'UpLeg', S_ + 'Leg'),
                'lowerleg01.' + s_: (S_ + 'Leg', S_ + 'Foot'), 'lowerleg02.' + s_: (S_ + 'Leg', S_ + 'Foot'),
                'foot.' + s_: (S_ + 'Foot', S_ + 'ToeBase')})
SEG_ORDER = sorted([b for b in SEG if b in rig.pose.bones], key=lambda b: MK.depth(rig.data.bones[b]))


def seg_dirs(m, f):
    G0, _ = m.fk(0); G, Pp = m.fk(f); h = m.index[m.names[0]]
    Dn = bvhpose.C @ (G[h] @ G0[h].T) @ bvhpose.C.T; Y = m.deltas(f)[m.names[0]] @ Dn.T
    out = {}
    for b, (j, c) in SEG.items():
        if j in m.index and c in m.index:
            d = Y @ bvhpose.C @ (Pp[m.index[c]] - Pp[m.index[j]]); out[b] = Vector(d / max(np.linalg.norm(d), 1e-9))
    return out


def lay_limbs(m, f):
    dirs = seg_dirs(m, f)
    for b in SEG_ORDER:
        if b in dirs:
            bpy.context.view_layer.update()
            pb = rig.pose.bones[b]; cur = (MW @ pb.tail - MW @ pb.head).normalized()
            swing_to(b, (MW @ pb.matrix).translation.copy(), cur, dirs[b])


REST_HEAD = (rig.matrix_world @ rig.data.bones['head'].matrix_local).to_3x3()


def face_axes():
    Mh = (rig.matrix_world @ rig.pose.bones['head'].matrix).to_3x3() @ REST_HEAD.inverted()
    return Mh @ Vector((0, -1, 0)), Mh @ Vector((1, 0, 0))


def level_gaze(pitch_deg):
    for nm_, part in (('neck02', 1 / 3), ('head', 2 / 3)):
        bpy.context.view_layer.update(); _, side = face_axes()
        pb = rig.pose.bones[nm_]; Mw = MW @ pb.matrix; piv = Mw.translation.copy()
        Rm = Matrix.Rotation(math.radians(pitch_deg * part), 4, side.normalized())     # + about the side axis turns the face down
        pb.matrix = MWi @ (Matrix.Translation(piv) @ Rm @ Matrix.Translation(-piv) @ Mw)


def body_axes():
    bpy.context.view_layer.update()
    sd = MW @ rig.pose.bones['upperleg01.L'].head - MW @ rig.pose.bones['upperleg01.R'].head; sd.z = 0.0; sd.normalize()
    return sd, sd.cross(Vector((0.0, 0.0, 1.0)))                 # side (left), forward


def spine_lean():
    sd, fw = body_axes()
    sp = (MW @ rig.pose.bones['neck01'].head - MW @ rig.pose.bones['root'].head).normalized()
    return math.degrees(math.asin(max(-1.0, min(1.0, sp.dot(fw)))))


def level_spine(delta_deg):
    """lean the trunk back by delta (forward if negative), shared by three spine joints"""
    for nm_ in ('spine04', 'spine03', 'spine02'):
        sd, _ = body_axes()
        pb = rig.pose.bones[nm_]; Mw = MW @ pb.matrix; piv = Mw.translation.copy()
        Rm = Matrix.Rotation(math.radians(-delta_deg / 3.0), 4, sd)        # - about the side axis leans the trunk back
        pb.matrix = MWi @ (Matrix.Translation(piv) @ Rm @ Matrix.Translation(-piv) @ Mw)
    bpy.context.view_layer.update()


LEAN = {'walk': 5.0, 'walk_slow': 4.0, 'talk': 2.0, 'listen': 2.0, 'idle': 2.0, 'carry': 4.0, 'point': 2.0}


# the soles: the figure's lowest points, as a small cloud moved by the bones (cheap to evaluate each frame)
co = np.array([v.co for v in fig.data.vertices])
sole_idx = np.nonzero(co[:, 2] < 0.035)[0]
if S.get('sole_mat'):
    sm_slot = [i for i, sl in enumerate(fig.material_slots) if sl.material and sl.material.name.startswith(S['sole_mat'])]
    on_m = np.zeros(len(co), bool)
    for p_ in fig.data.polygons:
        if p_.material_index in sm_slot:
            on_m[list(p_.vertices)] = True
    sole_idx = np.nonzero((co[:, 2] < 0.035) & on_m)[0]
print('SOLES', len(sole_idx), 'points')
sp = bpy.data.meshes.new('soles'); sp.from_pydata([Vector(co[i]) for i in sole_idx], [], [])
sole = bpy.data.objects.new('soles', sp); bpy.context.scene.collection.objects.link(sole)
for g in fig.vertex_groups:
    sole.vertex_groups.new(name=g.name)
for n_, i in enumerate(sole_idx):
    for e in fig.data.vertices[int(i)].groups:
        sole.vertex_groups[fig.vertex_groups[e.group].name].add([n_], e.weight, 'REPLACE')
sole.parent = rig; sm = sole.modifiers.new('Armature', 'ARMATURE'); sm.object = rig
amf.show_viewport = False
Z0 = float(co[sole_idx][:, 2].min())


def lowest():
    bpy.context.view_layer.update(); c = evaluated_co(sole); return float(c[:, 2].min())


def pose_dist(m, fa, fb, keys=('LeftUpLeg', 'RightUpLeg', 'LeftLeg', 'RightLeg', 'LeftArm', 'RightArm', 'LeftForeArm', 'RightForeArm',
                                 'Spine1', 'Head', 'LeftFoot', 'RightFoot')):
    Da, Db = m.deltas(fa), m.deltas(fb); s = 0.0
    for k_ in keys:
        R = Da[k_].T @ Db[k_]; s += math.acos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2)))
    return s


def find_loop(m, f0, lo, hi):
    best = None
    for f1 in range(f0 + lo, min(f0 + hi, len(m.frames) - 1), 2):
        d = pose_dist(m, f0, f1)
        if best is None or d < best[0]:
            best = (d, f1)
    return best[1], best[0]


Z_HIP = float((MW @ rig.data.bones['root'].head_local).z)
MOVED = [pb for pb in rig.pose.bones if pb.name in MK.MAPB or pb.name in SEG]
info = {'name': WHO, 'clips': {}, 'hips': round(Z_HIP, 3), 'source': (json.load(open(S['note'])).get('source') if S.get('note') else json.load(open(os.path.join(os.path.dirname(S['src']), '..', os.path.basename(os.path.dirname(S['src'])) + '.json'))))}
rig.animation_data_create()
for cname in S['clips']:
    rec, f0, lo, hi = CLIPS[cname]
    m = MK.motion(rec); f1, err = find_loop(m, f0, lo, hi)
    nfr = max(2, int(round((f1 - f0) / 4)))
    leans = []
    for t in range(0, nfr, 3):
        ff = f0 + int(round(t * (f1 - f0) / nfr)); apply_motion_tp(rec, ff); leans.append(spine_lean())
    lean0 = float(np.mean(leans)) - LEAN[cname] if cname in LEAN else 0.0
    pitches = []
    for t in range(0, nfr, 3):
        ff = f0 + int(round(t * (f1 - f0) / nfr)); apply_motion_tp(rec, ff); level_spine(lean0); lay_limbs(m, ff)
        fw, _ = face_axes(); pitches.append(math.degrees(math.asin(max(-1.0, min(1.0, fw.normalized().z)))))
    pitch0 = float(np.mean(pitches)) + 4.0
    act = bpy.data.actions.new(cname); act.use_fake_user = True; rig.animation_data.action = act
    for t in range(nfr + 1):
        f = f0 + int(round(t * (f1 - f0) / nfr)) if t < nfr else f0
        apply_motion_tp(rec, f); level_spine(lean0); lay_limbs(m, f); level_gaze(pitch0)
        root = rig.pose.bones['root']; dz = Z0 - lowest()
        Mr = MW @ root.matrix; Mr.translation.z += dz; root.matrix = MWi @ Mr
        bpy.context.view_layer.update()
        for pb in MOVED:                                 # only the bones the recording moves: fingers and face keep the figure's own
            pb.keyframe_insert('rotation_quaternion', frame=t + 1, group=pb.name)
            if pb.name == 'root':
                pb.keyframe_insert('location', frame=t + 1, group=pb.name)
    G0, P0 = m.fk(0); _, Pa = m.fk(f0); _, Pb = m.fk(f1); kh = m.index['Hips']
    dist_ = math.hypot(Pb[kh][0] - Pa[kh][0], Pb[kh][2] - Pa[kh][2]) * (Z_HIP / P0[kh][1]); dur = nfr / 30.0
    info['clips'][cname] = {'frames': nfr, 'seconds': round(dur, 3), 'pace': round(dist_ / dur, 3) if cname.startswith(('walk', 'carry')) else 0.0,
                            'recording': rec, 'from': f0, 'to': f1, 'seam': round(err, 3), 'gaze_fix': round(pitch0, 1), 'lean_fix': round(-lean0, 1)}
    trk = rig.animation_data.nla_tracks.new(); trk.name = cname; trk.strips.new(cname, 1, act)
    rig.animation_data.action = None
    print('CLIP', cname, info['clips'][cname])

amf.show_viewport = True
bpy.data.objects.remove(sole, do_unlink=True)
rest_all()

# ------------------------------------------------------------------ 6. its picture made lighter (1024, JPEG) and opaque; written out
# dyes changed where the maker's colour is not one of the period's: hues from h0 to h1 (degrees) turned to h2, saturation times k
for (h0, h1, h2, kk) in S.get('recolor', []):
    for mat in {sl.material for sl in fig.material_slots if sl.material}:
        for n in mat.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.image and n.image.colorspace_settings.name == 'sRGB':
                im = n.image; w_, h_ = im.size
                px = np.empty(w_ * h_ * 4, dtype=np.float32); im.pixels.foreach_get(px); px = px.reshape(-1, 4)
                r, g, b = px[:, 0], px[:, 1], px[:, 2]
                mx = px[:, :3].max(axis=1); mn = px[:, :3].min(axis=1); dl_ = mx - mn + 1e-9
                hue = np.where(mx == r, ((g - b) / dl_) % 6, np.where(mx == g, (b - r) / dl_ + 2, (r - g) / dl_ + 4)) * 60.0
                sat = dl_ / (mx + 1e-9)
                sel = (hue >= h0) & (hue <= h1) & (sat > 0.12) & (mx > 0.04)
                hh = np.full(sel.sum(), h2 / 60.0); ss = sat[sel] * kk; vv = mx[sel]
                i_ = np.floor(hh).astype(int) % 6; f_ = hh - np.floor(hh)
                p_ = vv * (1 - ss); q_ = vv * (1 - ss * f_); t_ = vv * (1 - ss * (1 - f_))
                rgb = np.select([i_[:, None] == k for k in range(6)],
                                [np.stack(c, 1) for c in ((vv, t_, p_), (q_, vv, p_), (p_, vv, t_), (p_, q_, vv), (t_, p_, vv), (vv, p_, q_))])
                px[sel, :3] = rgb
                im.pixels.foreach_set(px.ravel()); im.update()
                print('RECOLOR', im.name, 'pixels changed', int(sel.sum()), 'of', len(px))

area = {}
for p_ in fig.data.polygons:
    area[p_.material_index] = area.get(p_.material_index, 0.0) + p_.area
tot = sum(area.values()) or 1.0
done_ = {}
for si, sl in enumerate(fig.material_slots):
    mat = sl.material
    if not mat or not mat.node_tree or si not in area:
        continue
    share = area[si] / tot
    side = 1024 if share > 0.12 else 512 if share > 0.02 else 256
    side = next((v for k_, v in S.get('tex', {}).items() if mat.name.startswith(k_)), side)
    if S.get('tex') and not any(mat.name.startswith(k_) for k_ in S['tex']):
        side = 512                                    # the woven fabrics are 512 already: kept
    pr = [n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED']
    alpha_img = None
    if pr and pr[0].inputs['Alpha'].is_linked:
        fn = pr[0].inputs['Alpha'].links[0].from_node
        alpha_img = fn.image if fn.type == 'TEX_IMAGE' else None
        if alpha_img is None:
            for l in list(mat.node_tree.links):
                if l.to_node == pr[0] and l.to_socket.name == 'Alpha':
                    mat.node_tree.links.remove(l)
    try:
        mat.blend_method = 'CLIP' if alpha_img is not None else 'OPAQUE'
    except Exception:
        pass
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image and n.image.name not in done_:
            im = n.image
            if im.size[0] > side:
                im.scale(side, side)
            keep_a = im is alpha_img
            im.filepath_raw = os.path.join(TEX, bpy.path.clean_name(im.name) + ('.png' if keep_a else '.jpg'))
            im.file_format = 'PNG' if keep_a else 'JPEG'
            try:
                im.save(quality=86)
            except TypeError:
                im.save()
            path_ = bpy.path.abspath(im.filepath_raw)
            fresh = bpy.data.images.load(path_, check_existing=False)    # a new picture read from the saved file, so the exporter
            fresh.colorspace_settings.name = im.colorspace_settings.name  # cannot fall back on the maker's packed original
            fresh.alpha_mode = im.alpha_mode
            nm_ = im.name; im.user_remap(fresh); bpy.data.images.remove(im); fresh.name = nm_
            done_[nm_] = side
print('PICTURES', done_)
bpy.context.scene.render.fps = 30; bpy.context.scene.render.fps_base = 1.0
for o in bpy.data.objects:
    o.select_set(o in (fig, rig))
glb = os.path.join(OUT, WHO + '.glb')
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True, export_apply=False, export_animations=True,
                          export_animation_mode='NLA_TRACKS', export_skins=True, export_all_influences=False, export_morph=False,
                          export_image_format='AUTO', export_jpeg_quality=86, export_yup=True, export_force_sampling=True,
                          export_optimize_animation_size=True, export_def_bones=False, export_extras=False, export_cameras=False, export_lights=False)
info['triangles'] = sum(len(p.vertices) - 2 for p in fig.data.polygons)
json.dump(info, open(os.path.join(OUT, WHO + '.json'), 'w'), indent=1)
print('WROTE', glb, os.path.getsize(glb), 'bytes;', info['triangles'], 'triangles')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, WHO + '.blend'))
