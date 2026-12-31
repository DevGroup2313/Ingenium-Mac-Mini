"""A Renderpeople scan (Sketchfab, CC BY 4.0: real people photographed) dressed as a Babylonian of Herodotus's day.

Herodotus 1.195 (Godley 1920): "a linen tunic reaching to the feet, and over this another tunic of wool, and a white mantle thrown
around; they have local shoes ... They wear their hair long, bind their heads with turbans". Women's dress is not described there.

The scan is stood in an open-armed pose (its own skeleton, its own weights), scaled and turned to face -Y. Each garment begins as the
body's surface pushed out (and, below the hips, a flared skirt), is hung by Blender's cloth simulation (gravity, the body as collider,
pinned at the shoulders and the belt), thinned, given a hem of some thickness, a photographed fabric (Poly Haven and ambientCG, CC0)
and ambient occlusion in its vertex colours. Where a garment covers the scan, the scan's own (modern) clothes are cut away; what is
left of the scan (face, neck, hands, the feet in shoes coloured as leather) is re-baked to a picture of its own.
    blender --background --python dress.py -- OUTDIR WHO
Writes OUTDIR/WHO.glb (static; rig_scan.py gives it a skeleton and the recorded movement), WHO.blend and WHO_dress.json.
"""
import bpy, bmesh, math, os, sys, json, re, time
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(argv[0]); WHO = argv[1]
os.makedirs(OUT, exist_ok=True)
DL = '/tmp/claude-0/s/927226695634/scratchpad/skf_people/dl'
FAB = '/tmp/claude-0/s/927226695634/scratchpad/fabrics'
TEX = os.path.join(OUT, 'tex_' + WHO); os.makedirs(TEX, exist_ok=True)
T0 = time.time()


def log(*a):
    print('DRESS', '%4ds' % (time.time() - T0), *a, flush=True)


# photographed fabrics (CC0): folder, width of the photograph in metres (Poly Haven measures its own; ambientCG's from the thread
# count at an assumed 1 mm wool thread)
FABRICS = {'linen': ('terlenka', 0.266), 'wool': ('Fabric019', 0.128), 'woolw': ('Fabric032', 0.136), 'leather': ('brown_leather', 0.40)}
PEOPLE = {
    'eric': dict(src=DL + '/rp_eric_a46bc9/scene.gltf', height=1.70, sex='m',
                 linen=(226, 217, 196), wool=(132, 58, 44), cloak=(238, 234, 224), mitra=(222, 210, 182), shoes=(96, 62, 38)),
    'sophia': dict(src=DL + '/rp_sophia_dc448c/scene.gltf', height=1.58, sex='f', apose=44, trim_hair=True,
                   dress=(64, 78, 118), shawl=(236, 232, 222), veil=(230, 222, 204), shoes=(110, 72, 44)),
    # more townspeople, each in a dye of the period's (madder red, indigo or woad blue, weld yellow, undyed brown wool)
    'nathan': dict(src=DL + '/rp_nathan_143a2b/scene.gltf', height=1.76, sex='m', apose=44,
                   linen=(230, 222, 204), wool=(52, 68, 100), cloak=(236, 232, 222), mitra=(206, 192, 160), shoes=(88, 58, 36)),
    'manuel': dict(src=DL + '/rp_manuel_e65e0f/scene.gltf', height=1.73, sex='m', apose=44,
                   linen=(224, 214, 190), wool=(150, 118, 58), cloak=(234, 230, 220), mitra=(226, 216, 190), shoes=(92, 60, 36)),
    'carla': dict(src=DL + '/rp_carla_acf520/scene.gltf', height=1.66, sex='f', trim_hair=True,
                  dress=(122, 50, 38), shawl=(232, 226, 212), veil=(226, 216, 196), shoes=(104, 68, 42)),
    'claudia': dict(src=DL + '/rp_claudia_c659bd/scene.gltf', height=1.68, sex='f', trim_hair=True,
                    dress=(104, 84, 60), shawl=(238, 234, 224), veil=(228, 220, 202), shoes=(100, 66, 40)),
}
P = PEOPLE[WHO]
sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
note = {'who': WHO, 'garments': {}}


# ------------------------------------------------------------------ small tools
def sel_only(*obs):
    for o in bpy.context.view_layer.objects:
        o.select_set(o in obs)
    bpy.context.view_layer.objects.active = obs[0]


def apply_all(ob):
    sel_only(ob); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)


def apply_mod(ob, m):
    sel_only(ob); bpy.ops.object.modifier_apply(modifier=m.name)


def co_of(ob):
    a = np.empty(len(ob.data.vertices) * 3, np.float32); ob.data.vertices.foreach_get('co', a); return a.reshape(-1, 3).astype(np.float64)


def set_co(ob, c):
    ob.data.vertices.foreach_set('co', np.asarray(c, np.float32).ravel()); ob.data.update()


def nor_of(ob):
    ob.data.update()
    a = np.empty(len(ob.data.vertices) * 3, np.float32); ob.data.vertices.foreach_get('normal', a); return a.reshape(-1, 3).astype(np.float64)


def new_obj(name, verts, faces):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(int(i) for i in f) for f in faces])
    me.update(); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob


def dup(ob, name):
    o2 = ob.copy(); o2.data = ob.data.copy(); o2.name = name; sc.collection.objects.link(o2)
    for m in list(o2.modifiers):
        o2.modifiers.remove(m)
    for g in list(o2.vertex_groups):
        o2.vertex_groups.remove(g)
    return o2


def remesh(ob, voxel):
    m = ob.modifiers.new('rm', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel; m.adaptivity = 0.0; m.use_smooth_shade = True
    apply_mod(ob, m)


def join(obs, name):
    sel_only(*obs); bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = name; return o


def faces_np(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    C = np.array([f.calc_center_median() for f in bm.faces]); N = np.array([f.normal for f in bm.faces]); bm.free(); return C, N


def delete_faces(ob, kill):
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[f for f, k in zip(bm.faces, kill) if k], context='FACES')
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(ob.data); bm.free(); ob.data.update(); return int(np.sum(kill))


def keep_largest(ob, keep_n=1, min_faces=0):
    """only the largest connected pieces (voxel remeshing leaves crumbs)"""
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    seen = np.zeros(len(bm.faces), bool); isl = []
    for f0 in bm.faces:
        if seen[f0.index]:
            continue
        stack = [f0]; seen[f0.index] = True; cur = []
        while stack:
            f = stack.pop(); cur.append(f)
            for e in f.edges:
                for g in e.link_faces:
                    if not seen[g.index]:
                        seen[g.index] = True; stack.append(g)
        isl.append(cur)
    isl.sort(key=len, reverse=True)
    gone = [f for i in isl[keep_n:] for f in i if len(i) < min_faces or min_faces == 0]
    if gone:
        bmesh.ops.delete(bm, geom=gone, context='FACES')
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    return [len(i) for i in isl[:4]]


def decimate(ob, target_tris):
    nt = sum(len(p.vertices) - 2 for p in ob.data.polygons)
    if nt > target_tris:
        m = ob.modifiers.new('dec', 'DECIMATE'); m.ratio = target_tris / nt; m.use_collapse_triangulate = True; apply_mod(ob, m)
    return sum(len(p.vertices) - 2 for p in ob.data.polygons)


def smooth(ob, factor=0.5, reps=2, group=None):
    m = ob.modifiers.new('sm', 'SMOOTH'); m.factor = factor; m.iterations = reps
    if group:
        m.vertex_group = group
    apply_mod(ob, m)


def tree_of(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data); t = BVHTree.FromBMesh(bm); bm.free(); return t


def neighbours(ob):
    nb = [[] for _ in range(len(ob.data.vertices))]
    for e in ob.data.edges:
        a, b = e.vertices; nb[a].append(b); nb[b].append(a)
    return nb


# ------------------------------------------------------------------ 1. the scan, stood open-armed, scaled, facing -Y
bpy.ops.import_scene.gltf(filepath=P['src'])
for o in [o for o in bpy.data.objects if o.name.startswith('Icosphere')]:
    bpy.data.objects.remove(o, do_unlink=True)
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
fig = [o for o in bpy.data.objects if o.type == 'MESH'][0]
# the scan's shells joined where they touch, before anything is posed (posed, the two sides of a seam weighted to different bones
# part, and a body that is several open shells cannot be filled)
# first, while the shells are still apart, the hair is marked: the shell that reaches the crown and falls a long way below it
bm = bmesh.new(); bm.from_mesh(fig.data); bm.verts.ensure_lookup_table()
_c = np.array([v.co[:] for v in bm.verts]); _diag = float(np.linalg.norm(_c.max(0) - _c.min(0)))
_up = int(np.argmax(_c.max(0) - _c.min(0)))          # the long axis of the standing scan is its height
_comp = np.full(len(bm.verts), -1); _nc = 0
for v in bm.verts:
    if _comp[v.index] >= 0:
        continue
    _st = [v]; _comp[v.index] = _nc
    while _st:
        _a = _st.pop()
        for e in _a.link_edges:
            _b = e.other_vert(_a)
            if _comp[_b.index] < 0:
                _comp[_b.index] = _nc; _st.append(_b)
    _nc += 1
_top = _c[:, _up].max(); _h = _c[:, _up].max() - _c[:, _up].min(); HAIR_IDS = []
for k_ in range(_nc):
    zk = _c[_comp == k_, _up]
    if zk.max() > _top - 0.02 * _h and zk.max() - zk.min() > 0.15 * _h and (_comp == k_).sum() < 0.4 * len(_c):
        HAIR_IDS.append(k_)
bm.free()
_hg = fig.vertex_groups.new(name='scan_hair')
_hv = [int(i) for i in np.nonzero(np.isin(_comp, HAIR_IDS))[0]]
if _hv:
    _hg.add(_hv, 1.0, 'REPLACE')
log('hair marked: shells', HAIR_IDS, 'of', _nc, ';', len(_hv), 'points')
bm = bmesh.new(); bm.from_mesh(fig.data)
_n0 = len(bm.verts); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=_diag * 2.0e-4); _n1 = len(bm.verts)
bm.to_mesh(fig.data); bm.free(); fig.data.update()
log('seams joined:', _n0 - _n1, 'points merged of', _n0)
short = lambda n: re.sub(r'_\d+$', '', re.sub(r'^rp_[a-z]+_[a-z]+_\d+_[a-z]+_', '', n))
BN = {short(b.name): b.name for b in arm.data.bones}
log('bones', sorted(BN))
if arm.animation_data:
    arm.animation_data.action = None
for pb in arm.pose.bones:
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
bpy.context.view_layer.update()
MWa = arm.matrix_world.copy()
if P.get('apose'):
    for side, sg in (('l', 1.0), ('r', -1.0)):
        pb = arm.pose.bones[BN['upperarm_' + side]]
        piv = MWa @ pb.head
        R = Matrix.Rotation(math.radians(sg * P['apose']), 4, 'Y')
        pb.matrix = MWa.inverted() @ (Matrix.Translation(piv) @ R @ Matrix.Translation(-piv) @ MWa @ pb.matrix)
        bpy.context.view_layer.update()
LM0 = {k: np.array(MWa @ arm.pose.bones[n].head) for k, n in BN.items()}
for m in [m for m in fig.modifiers if m.type == 'ARMATURE']:
    apply_mod(fig, m)
mw = fig.matrix_world.copy(); fig.parent = None; fig.matrix_world = mw
bpy.data.objects.remove(arm, do_unlink=True)
apply_all(fig); fig.name = WHO + '_scan'
co = co_of(fig); zmin = co[:, 2].min(); h0 = co[:, 2].max() - zmin; k = P['height'] / h0
mid = co[(co[:, 2] > zmin + 0.4 * h0) & (co[:, 2] < zmin + 0.6 * h0)]
c0 = np.array([np.median(mid[:, 0]), np.median(mid[:, 1]), zmin])
co = (co - c0) * k
H = co[:, 2].max()
feet = co[co[:, 2] < 0.03 * H]; ank = co[(co[:, 2] > 0.06 * H) & (co[:, 2] < 0.09 * H)]
turned = not ((ank[:, 1].mean() - feet[:, 1].min()) > (feet[:, 1].max() - ank[:, 1].mean()))
FLIP = np.array([-1.0, -1.0, 1.0]) if turned else np.ones(3)
co = co * FLIP
set_co(fig, co)
LM = {kk: (v - c0) * k * FLIP for kk, v in LM0.items()}
log('scan', len(co), 'points; height', round(float(H), 3), 'scale', round(k, 5), 'turned', turned)
for kk in ('neck', 'head', 'upperarm_l', 'lowerarm_l', 'hand_l', 'eye_l', 'eye_r'):
    if kk in LM:
        log('  joint', kk, LM[kk].round(3))
legs = sorted([kk for kk in LM if re.match(r'(thigh|upperleg|calf|lowerleg|foot|ball)', kk)])
log('  leg joints', {kk: LM[kk].round(3).tolist() for kk in legs})


def J(*names):
    for n in names:
        if n in LM:
            return LM[n]
    raise KeyError(names)


NECK, HEAD = J('neck'), J('head')
SH = {'l': J('upperarm_l'), 'r': J('upperarm_r')}; EL = {'l': J('lowerarm_l'), 'r': J('lowerarm_r')}; WR = {'l': J('hand_l'), 'r': J('hand_r')}
HIPJ = {'l': J('thigh_l', 'upperleg_l'), 'r': J('thigh_r', 'upperleg_r')}
EYE = (J('eye_l') + J('eye_r')) / 2.0
Z_HIP = float((HIPJ['l'][2] + HIPJ['r'][2]) / 2)
AXIS = (HEAD - NECK) / np.linalg.norm(HEAD - NECK)


# ------------------------------------------------------------------ 2. which points of the scan are skin (by the colour photographed)
mat0 = fig.data.materials[0]
img0 = [n for n in mat0.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.colorspace_settings.name == 'sRGB'][0].image
small = img0.copy(); small.scale(1024, 1024)
px = np.empty(1024 * 1024 * 4, np.float32); small.pixels.foreach_get(px); px = px.reshape(1024, 1024, 4)
bpy.data.images.remove(small)
me = fig.data
nl = len(me.loops); vi = np.empty(nl, np.int64); me.loops.foreach_get('vertex_index', vi)
uv = np.empty(nl * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
vuv = np.zeros((len(me.vertices), 2)); vuv[vi] = uv
iu = np.clip(((vuv[:, 0] % 1.0) * 1024).astype(int), 0, 1023); iv = np.clip(((vuv[:, 1] % 1.0) * 1024).astype(int), 0, 1023)
rgb = np.zeros((len(vuv), 3))
for du in (-1, 0, 1):
    for dv in (-1, 0, 1):
        rgb += px[np.clip(iv + dv, 0, 1023), np.clip(iu + du, 0, 1023), :3]
rgb /= 9.0
mx = rgb.max(1); mn = rgb.min(1); sat = (mx - mn) / np.maximum(mx, 1e-6)
SKIN = (rgb[:, 0] > rgb[:, 1]) & (rgb[:, 1] >= rgb[:, 2] * 0.82) & (sat > 0.13) & (sat < 0.72) & (mx > 0.17)
nb = neighbours(fig)
for it in range(3):                                  # a point among skin is skin; a lone speck is not
    share = np.array([SKIN[n_].mean() if n_ else SKIN[i] for i, n_ in enumerate(nb)])
    SKIN = np.where(share > 0.6, True, np.where(share < 0.4, False, SKIN))
log('skin', int(SKIN.sum()), 'of', len(SKIN), 'points')

# the neckline: high enough to cover whatever is not skin about the neck (a shirt's collar, a tie's knot)
rel = co - NECK; hh = rel @ AXIS; rad_v = rel - hh[:, None] * AXIS[None, :]; rr = np.linalg.norm(rad_v, axis=1)
ang = np.arctan2(rad_v[:, 1], rad_v[:, 0])
NB_ = 24
neck_line = np.zeros(NB_)
bins = np.linspace(-math.pi, math.pi, NB_ + 1)
base_line = np.array([-0.012 - 0.028 * max(0.0, -math.sin((bins[i] + bins[i + 1]) / 2)) for i in range(NB_)])   # front (-Y) lower
cloth_near = (~SKIN) & (rr < 0.125) & (hh > -0.09) & (hh < 0.075)
for i in range(NB_):
    sel = cloth_near & (ang >= bins[i]) & (ang < bins[i + 1])
    neck_line[i] = max(base_line[i], (hh[sel].max() + 0.012) if sel.any() else -1.0)
neck_line = np.maximum(neck_line, (np.roll(neck_line, 1) + np.roll(neck_line, -1)) / 2 - 0.004)
log('neckline (m above the neck joint, by angle)', neck_line.round(3).tolist())


def neckline_at(a):
    t = (a + math.pi) / (2 * math.pi) * NB_ - 0.5
    i0 = np.floor(t).astype(int) % NB_; f = t - np.floor(t)
    return neck_line[i0] * (1 - f) + neck_line[(i0 + 1) % NB_] * f


# the cuffs: how far along the forearm towards the hand something that is not skin reaches
CUFF = {}
for s in 'lr':
    d = (WR[s] - EL[s]) / np.linalg.norm(WR[s] - EL[s]); t = (co - WR[s]) @ d
    perp = np.linalg.norm((co - WR[s]) - t[:, None] * d[None, :], axis=1)
    sel = (~SKIN) & (perp < 0.07) & (t > -0.12) & (t < 0.06)
    CUFF[s] = float(t[sel].max()) if sel.any() else -0.03
log('cuffs (m beyond the wrist joint)', {s: round(v, 3) for s, v in CUFF.items()})

if len(argv) > 2 and argv[2] == 'bare':
    # the scan alone, prepared (stood open-armed, scaled, facing -Y), its hair whole: rig_scan.py gives it its skeleton and its
    # loops, and cloth.py then dresses it in the person's own stance
    sel_only(fig)
    glb = os.path.join(OUT, WHO + '_bare.glb')
    bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True, export_apply=True, export_animations=False,
                              export_skins=False, export_image_format='JPEG', export_jpeg_quality=92, export_yup=True,
                              export_extras=False, export_cameras=False, export_lights=False)
    src_note = json.load(open(os.path.join(os.path.dirname(P['src']), '..', os.path.basename(os.path.dirname(P['src'])) + '.json')))
    json.dump({'who': WHO, 'height': P['height'], 'sex': P['sex'], 'source': src_note}, open(os.path.join(OUT, WHO + '_bare.json'), 'w'), indent=1)
    log('WROTE', glb, os.path.getsize(glb), 'bytes (bare)')
    sys.exit(0)


# ------------------------------------------------------------------ 3. garments
def body_solid(voxel=0.01):
    """the scan as one closed body: its shells first joined where they touch (a scan whose hair, clothes and arms are separate open
    shells fills as a body only once their touching edges are one), then remeshed into a closed surface"""
    ob = dup(fig, 'solid')
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005); bm.to_mesh(ob.data); bm.free()
    remesh(ob, voxel); keep_largest(ob); return ob


SOLID = body_solid()
log('solid body', len(SOLID.data.vertices), 'points')


# (the hair is trimmed only after the closed body is made: under long hair a scan has no skin, so the body is closed by the hair)
if P.get('trim_hair'):
    # the hair (marked above, while it was a shell of its own) cut away below the ears; the veil covers what is left
    gi = fig.vertex_groups['scan_hair'].index
    marked = np.array([any(g.group == gi and g.weight > 0.5 for g in v.groups) for v in fig.data.vertices])
    hair = marked & (co[:, 2] < EYE[2] - 0.035)
    bm = bmesh.new(); bm.from_mesh(fig.data); bm.faces.ensure_lookup_table()
    gone = [f for f in bm.faces if all(hair[v.index] for v in f.verts)]
    bmesh.ops.delete(bm, geom=gone, context='FACES')
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(fig.data); bm.free(); fig.data.update()
    sizes = [len(gone)]
    co = co_of(fig)
    # the skin test again, on the points left
    me = fig.data; nl = len(me.loops); vi = np.empty(nl, np.int64); me.loops.foreach_get('vertex_index', vi)
    uv = np.empty(nl * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    vuv = np.zeros((len(me.vertices), 2)); vuv[vi] = uv
    iu = np.clip(((vuv[:, 0] % 1.0) * 1024).astype(int), 0, 1023); iv = np.clip(((vuv[:, 1] % 1.0) * 1024).astype(int), 0, 1023)
    rgb = px[iv, iu, :3]; mx = rgb.max(1); mn = rgb.min(1); sat = (mx - mn) / np.maximum(mx, 1e-6)
    SKIN = (rgb[:, 0] > rgb[:, 1]) & (rgb[:, 1] >= rgb[:, 2] * 0.82) & (sat > 0.13) & (sat < 0.72) & (mx > 0.17)
    nb = neighbours(fig)
    for it in range(3):
        share = np.array([SKIN[n_].mean() if n_ else SKIN[i] for i, n_ in enumerate(nb)])
        SKIN = np.where(share > 0.6, True, np.where(share < 0.4, False, SKIN))
    log('hair below the ears cut away:', len(gone), 'faces; pieces kept', sizes[:2])




def seg_dist(p, a, b):
    ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(p - (a + t[:, None] * ab[None, :]), axis=1)


def armness(p):
    da = np.minimum.reduce([seg_dist(p, SH[s], EL[s]) for s in 'lr'] + [seg_dist(p, EL[s], WR[s]) for s in 'lr'])
    dt = seg_dist(p, np.array([0, NECK[1], Z_HIP]), NECK)
    return np.clip((dt - da) / 0.05, 0.0, 1.0)


def envelope(base, off_t, off_a, name):
    ob = dup(base, name); c = co_of(ob); n = nor_of(ob); a_ = armness(c)
    set_co(ob, c + n * (off_t * (1 - a_) + off_a * a_)[:, None]); return ob


def extent_at(z0, z1, xlim=0.32):
    sel = (co[:, 2] > z0) & (co[:, 2] < z1) & (np.abs(co[:, 0]) < xlim)
    q = co[sel]
    return q[:, 0].min(), q[:, 0].max(), q[:, 1].min(), q[:, 1].max()


def skirt_solid(z_top, z_hem, off, flare, amp=0.03, nfold=9, name='skirt', inner=None, margin=0.0):
    """a flared skirt as a closed solid, elliptical in section; with inner (another skirt's measures), each section is that
    skirt's at the same height plus margin, so this one lies outside it"""
    if inner is None:
        x0, x1, y0, y1 = extent_at(z_top - 0.06, z_top + 0.04)
        fx0, fx1, fy0, fy1 = extent_at(-0.01, 0.12, 0.3)
        a0 = max(abs(x0), abs(x1)) + off; b0 = (y1 - y0) / 2 + off; cy0 = (y1 + y0) / 2
        a1 = max(a0 * flare, max(abs(fx0), abs(fx1)) + 0.10); b1 = max(b0 * flare, (fy1 - fy0) / 2 + 0.09); cy1 = (fy1 + fy0) / 2
        zt, zh = z_top, z_hem
    else:
        g = inner; zt, zh = g['z_top'], g['z_hem']
        a0, b0, a1, b1, cy0, cy1 = g['a0'], g['b0'], g['a1'], g['b1'], g['cy0'], g['cy1']
    def at(z):
        t = (z - zt) / (zh - zt)
        return a0 + (a1 - a0) * t + margin, b0 + (b1 - b0) * t + margin, cy0 + (cy1 - cy0) * t
    NT, NZ = 96, 36; V = []; F = []
    ph = np.random.RandomState(7 + int(margin * 1000)).uniform(0, 2 * math.pi, 3)
    for j in range(NZ + 1):
        t = j / NZ; z = z_top + (z_hem - z_top) * t
        a, b, cy = at(z)
        for i in range(NT):
            th = 2 * math.pi * i / NT
            w = 1 + amp * t * (math.sin(nfold * th + ph[0]) + 0.5 * math.sin((nfold + 4) * th + ph[1]) + 0.35 * math.sin(5 * th + ph[2]))
            V.append((a * w * math.cos(th), cy + b * w * math.sin(th), z))
    for j in range(NZ):
        for i in range(NT):
            F.append((j * NT + i, j * NT + (i + 1) % NT, (j + 1) * NT + (i + 1) % NT, (j + 1) * NT + i))
    a, b, cy = at(z_top); top = len(V); V.append((0.0, cy, z_top)); a, b, cy = at(z_hem); bot = len(V); V.append((0.0, cy, z_hem))
    for i in range(NT):
        F.append((top, (i + 1) % NT, i)); F.append((bot, NZ * NT + i, NZ * NT + (i + 1) % NT))
    a_t, b_t, cy_t = at(z_top); a_h, b_h, cy_h = at(z_hem)
    return new_obj(name, V, F), dict(a0=a_t, b0=b_t, a1=a_h, b1=b_h, cy0=cy_t, cy1=cy_h, z_top=z_top, z_hem=z_hem)


def cut_tunic(ob, hem, sleeve):
    """open the neck (at the neckline), the sleeves (sleeve: metres beyond the wrist joint, or a share of the way back to the
    elbow if negative) and the hem"""
    C, N = faces_np(ob)
    kill = C[:, 2] < hem
    rel = C - NECK; h_ = rel @ AXIS; rv = rel - h_[:, None] * AXIS[None, :]; r_ = np.linalg.norm(rv, axis=1)
    a_ = np.arctan2(rv[:, 1], rv[:, 0])
    kill |= (r_ < 0.17) & (h_ > neckline_at(a_)) | (h_ > 0.10)
    for s in 'lr':
        d = (WR[s] - EL[s]); L_ = np.linalg.norm(d); d = d / L_
        tcut = (CUFF[s] + 0.008) if sleeve == 'wrist' else -sleeve * L_
        t = (C - WR[s]) @ d
        near = np.linalg.norm(C - WR[s], axis=1) < 0.30 + L_
        kill |= near & (t > tcut) & (seg_dist(C, EL[s], WR[s] + d * 0.25) < 0.16)
    n = delete_faces(ob, kill); sizes = keep_largest(ob); smooth_borders(ob)
    return n, sizes


def smooth_borders(ob, iters=10, lam=0.5):
    """the open borders (cut along voxel faces, so in steps) evened along themselves"""
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.verts.ensure_lookup_table()
    bv = {v.index: [e.other_vert(v).index for e in v.link_edges if e.is_boundary] for v in bm.verts if v.is_boundary}
    c = np.array([v.co[:] for v in bm.verts])
    for it in range(iters):
        c2 = c.copy()
        for i, ns in bv.items():
            if len(ns) == 2:
                c2[i] = c[i] * (1 - lam) + (c[ns[0]] + c[ns[1]]) * 0.5 * lam
        c = c2
    for i in bv:
        bm.verts[i].co = Vector(c[i])
    bm.to_mesh(ob.data); bm.free(); ob.data.update()


def pin_group(ob, test, name='pin'):
    c = co_of(ob); w = test(c)
    vg = ob.vertex_groups.new(name=name); idx = np.nonzero(w > 0)[0]
    for i in idx:
        vg.add([int(i)], float(w[i]), 'REPLACE')
    return len(idx)


def collider(ob):
    if not any(m.type == 'COLLISION' for m in ob.modifiers):
        ob.modifiers.new('col', 'COLLISION')
    ob.collision.thickness_outer = 0.004; ob.collision.thickness_inner = 0.003; ob.collision.cloth_friction = 6.0


def uncollide(ob):
    for m in [m for m in ob.modifiers if m.type == 'COLLISION']:
        ob.modifiers.remove(m)


def simulate(ob, colliders, frames=36, bend=0.4, mass=0.12, pin='pin', shrink=0.0, self_col=True, label='', gravity=1.0, max_travel=0.6):
    for c in colliders:
        collider(c)
    m = ob.modifiers.new('cloth', 'CLOTH'); s = m.settings
    s.quality = 6; s.mass = mass; s.air_damping = 2.0
    s.tension_stiffness = 30; s.compression_stiffness = 30; s.shear_stiffness = 10; s.bending_stiffness = bend
    s.tension_damping = 6; s.compression_damping = 6; s.shear_damping = 6; s.bending_damping = 0.6
    if pin and pin in ob.vertex_groups:
        s.vertex_group_mass = pin; s.pin_stiffness = 1.0
    if shrink:
        s.shrink_min = shrink
    s.effector_weights.gravity = gravity
    cs = m.collision_settings; cs.collision_quality = 4; cs.distance_min = 0.004
    cs.use_self_collision = self_col; cs.self_distance_min = 0.003
    m.point_cache.frame_start = 1; m.point_cache.frame_end = frames
    sc.frame_start = 1; sc.frame_end = frames
    t0 = time.time(); c_before = co_of(ob)
    e_ = np.array([ed.vertices[:] for ed in ob.data.edges]); l0 = np.linalg.norm(c_before[e_[:, 0]] - c_before[e_[:, 1]], axis=1)
    for f in range(1, frames + 1):
        sc.frame_set(f)
    apply_mod(ob, m); sc.frame_set(1)
    for c in colliders:
        uncollide(c)
    c_after = co_of(ob); l1 = np.linalg.norm(c_after[e_[:, 0]] - c_after[e_[:, 1]], axis=1)
    ratio = l1 / np.maximum(l0, 1e-5); worst = float(ratio.max()); moved = float(np.linalg.norm(c_after - c_before, axis=1).max())
    torn = int(((ratio > 3.0) & (l1 > 0.04)).sum())
    if torn > max(3, 0.001 * len(l0)) or moved > max_travel:
        set_co(ob, c_before)
        log('  !! the simulation of', label, 'flew apart (', torn, 'edges stretched over 3 times and 4 cm; a point moved', round(moved, 2), 'm): kept as laid')
    else:
        log('  hung', label, len(ob.data.vertices), 'points,', frames, 'steps in', round(time.time() - t0), 's; most stretch', round(worst, 2),
            '; most travel', round(moved, 3), 'm')


def push_outside(ob, others, gap):
    """every point of ob at least gap outside the surfaces of others (measured from the nearest point, along its normal)"""
    c = co_of(ob); trees = [tree_of(o) for o in others]; n_moved = 0
    for i, p in enumerate(c):
        for t in trees:
            loc, nrm, _, _ = t.find_nearest(Vector(p))
            if loc is None:
                continue
            loc = np.array(loc); nrm = np.array(nrm); s_ = float((p - loc) @ nrm)
            if s_ < gap and np.linalg.norm(p - loc) < 0.10:
                p = loc + nrm * gap; n_moved += 1
        c[i] = p
    set_co(ob, c); return n_moved


def covered_by(target_co, target_no, covers, reach):
    """True where a ray from the point along its normal meets one of the covering meshes within reach"""
    bm = bmesh.new()
    for o in covers:
        tmp = o.data.copy(); bm.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    tree = BVHTree.FromBMesh(bm); bm.free()
    reach = np.broadcast_to(np.asarray(reach, float), (len(target_co),))
    out = np.zeros(len(target_co), bool)
    for i, (p, n) in enumerate(zip(target_co, target_no)):
        if reach[i] <= 0:
            continue
        hit = tree.ray_cast(Vector(p + n * 0.001), Vector(n), float(reach[i]))
        out[i] = hit[0] is not None
    return out


def cut_hidden(ob, covers, reach):
    """faces of ob all of whose points are covered (by the rule above) are cut away"""
    c = co_of(ob); n = nor_of(ob); cov = covered_by(c, n, covers, reach)
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    gone = [f for f in bm.faces if all(cov[v.index] for v in f.verts)]
    bmesh.ops.delete(bm, geom=gone, context='FACES')
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    return len(gone)


def hem_thickness(ob, d=0.0035):
    """the open borders (hem, cuffs, neck) turned in by d, so a garment seen edge-on is not paper"""
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.normal_update()
    bnd = [e for e in bm.edges if e.is_boundary]
    nrm = {v.index: v.normal.copy() for e in bnd for v in e.verts}
    pos = {tuple(round(x, 6) for x in v.co): nrm[v.index] for e in bnd for v in e.verts}
    ret = bmesh.ops.extrude_edge_only(bm, edges=bnd)
    for g in ret['geom']:
        if isinstance(g, bmesh.types.BMVert):
            n_ = pos.get(tuple(round(x, 6) for x in g.co))
            if n_ is not None:
                g.co -= n_ * d
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    return len(bnd)


# ---- the fabrics: each photograph tinted to its dye, made 512 wide; its normal map beside it
_img_cache = {}


def fabric(kind, rgb, label):
    folder, width = FABRICS[kind]; d = os.path.join(FAB, folder)
    fc = [f for f in os.listdir(d) if f.lower().startswith(('diffuse', 'color'))][0]
    fn = [f for f in os.listdir(d) if f.lower().startswith(('nor_gl', 'normalgl'))][0]
    im = bpy.data.images.load(os.path.join(d, fc), check_existing=False); im.scale(512, 512)
    a = np.empty(512 * 512 * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(-1, 4); bpy.data.images.remove(im)
    tgt = np.array(rgb) / 255.0
    lum = a[:, :3] @ np.array([0.3, 0.59, 0.11]); lm = float(lum.mean())
    var = (lum / lm)[:, None]                                    # the weave's light and shade, kept; its own colour, not
    a[:, :3] = np.clip(tgt[None, :] * (0.25 + 0.75 * var), 0, 1); a[:, 3] = 1.0
    im = bpy.data.images.new(label + '_t', 512, 512, alpha=False); im.pixels.foreach_set(a.ravel()); im.update()
    im.filepath_raw = os.path.join(TEX, label + '.jpg'); im.file_format = 'JPEG'; im.save(quality=88)
    col = bpy.data.images.load(im.filepath_raw, check_existing=False); col.name = label; bpy.data.images.remove(im)
    key = folder + '_n'
    if key not in _img_cache:
        nm = bpy.data.images.load(os.path.join(d, fn), check_existing=False); nm.colorspace_settings.name = 'Non-Color'; nm.scale(512, 512)
        nm.filepath_raw = os.path.join(TEX, folder + '_normal.jpg'); nm.file_format = 'JPEG'; nm.save(quality=92)
        n2 = bpy.data.images.load(nm.filepath_raw, check_existing=False); n2.colorspace_settings.name = 'Non-Color'; n2.name = key
        bpy.data.images.remove(nm); _img_cache[key] = n2
    return col, _img_cache[key], width


def cloth_material(name, col, nor, rough=0.86, sheen=0.35, nstrength=0.7):
    mat = bpy.data.materials.new(name); mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); bs = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = col
    ca = nt.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'ao'
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'; mix.inputs[0].default_value = 1.0
    nt.links.new(tx.outputs['Color'], mix.inputs[6]); nt.links.new(ca.outputs['Color'], mix.inputs[7])
    nt.links.new(mix.outputs[2], bs.inputs['Base Color'])
    tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = nor
    nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = nstrength
    nt.links.new(tn.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], bs.inputs['Normal'])
    bs.inputs['Roughness'].default_value = rough
    try:
        bs.inputs['Sheen Weight'].default_value = sheen; bs.inputs['Sheen Roughness'].default_value = 0.6
    except KeyError:
        pass
    nt.links.new(bs.outputs['BSDF'], out.inputs['Surface'])
    mat.use_backface_culling = False
    return mat


def box_uv(ob, size):
    """texture coordinates projected along each face's main axis, so the weave keeps its true size; threads run up and down"""
    me = ob.data
    for l_ in list(me.uv_layers):
        me.uv_layers.remove(l_)
    uvl = me.uv_layers.new(name='UVMap')
    c = co_of(ob); nl_ = len(me.loops); vi_ = np.empty(nl_, np.int64); me.loops.foreach_get('vertex_index', vi_)
    npo = len(me.polygons); tot = np.empty(npo, np.int64); me.polygons.foreach_get('loop_total', tot)
    pn = np.empty(npo * 3, np.float32); me.polygons.foreach_get('normal', pn); pn = pn.reshape(-1, 3)
    ax = np.abs(pn).argmax(1); lax = np.repeat(ax, tot); p = c[vi_]
    u = np.where(lax == 0, p[:, 1], p[:, 0]); v = np.where(lax == 2, p[:, 1], p[:, 2])
    uvl.data.foreach_set('uv', (np.stack([u, v], 1) / size).astype(np.float32).ravel())


def finish(ob, kind, rgb, label, tris, rough=0.86, sheen=0.35):
    n_after = decimate(ob, tris)
    hem_thickness(ob)
    col, nor, width = fabric(kind, rgb, label)
    box_uv(ob, width)
    ob.data.materials.clear(); ob.data.materials.append(cloth_material(label, col, nor, rough, sheen))
    for p_ in ob.data.polygons:
        p_.use_smooth = True
    note['garments'][label] = {'fabric': FABRICS[kind][0], 'dye_rgb': list(rgb), 'triangles': sum(len(p.vertices) - 2 for p in ob.data.polygons)}
    log('  finished', label, note['garments'][label])


def tunic(name, base, off_t, off_a, hem, flare, sleeve, z_top=None, amp=0.035, voxel=0.016, inner=None, margin=0.0):
    env = envelope(base, off_t, off_a, name + '_env')
    sk, geo = skirt_solid(z_top if z_top is not None else Z_HIP + 0.04, hem - 0.03, off_t, flare, amp=amp, name=name + '_sk',
                          inner=inner, margin=margin)
    g = join([env, sk], name); remesh(g, voxel)
    n, sizes = cut_tunic(g, hem, sleeve)
    log('  ', name, 'cut', n, 'faces; pieces', sizes, 'skirt', {k_: round(v, 3) for k_, v in geo.items()})
    return g, geo


def belt_and_shoulders(z_belt, width=0.03):
    def w(c):
        rel = c - NECK; h_ = rel @ AXIS; rv = rel - h_[:, None] * AXIS[None, :]; r_ = np.linalg.norm(rv, axis=1)
        sh = ((h_ > -0.07) & (r_ < 0.20)).astype(float)
        belt = (np.abs(c[:, 2] - z_belt) < width).astype(float) * (np.abs(c[:, 0]) < 0.30)
        return np.maximum(sh, belt)
    return w



def cape(r_in, r_back, r_side, open_deg, drop=0.075, nr=30, na=150):
    """a small cloak: a part ring of cloth about the neck, open at the front, laid flat just above the shoulders, then let fall;
    longer behind (to the small of the back) than over the shoulders"""
    hc = np.array([NECK[0], NECK[1]]); z0 = NECK[2] + drop
    V = []
    for i in range(na):
        a = -math.pi / 2 + math.radians(open_deg / 2) + (2 * math.pi - math.radians(open_deg)) * i / (na - 1)
        back = max(0.0, math.sin(a))
        r_out = r_side + (r_back - r_side) * back ** 1.3
        for j in range(nr):
            r = r_in + (r_out - r_in) * j / (nr - 1)
            sag = 0.012 * ((r - r_in) / (r_out - r_in)) ** 2
            V.append((hc[0] + r * math.cos(a), hc[1] + r * math.sin(a) * 0.92, z0 - sag))
    F = [(i * nr + j, i * nr + j + 1, (i + 1) * nr + j + 1, (i + 1) * nr + j) for i in range(na - 1) for j in range(nr - 1)]
    ob = new_obj('cape', V, F)
    log('  cape', len(V), 'points; from', r_in, 'm about the neck to', r_back, 'm behind and', r_side, 'm at the shoulders; open', open_deg, 'degrees')
    return ob


def close_neck(ob, gap=0.004, reach=0.045):
    """the neckline drawn in to lie on the neck, as a sewn neckline does; the cloth within reach of it eased the same way, less and
    less"""
    import heapq
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.verts.ensure_lookup_table()
    c = np.array([v.co[:] for v in bm.verts])
    rel = c - NECK; hh_ = rel @ AXIS; rr_ = np.linalg.norm(rel - hh_[:, None] * AXIS[None, :], axis=1)
    edge = [v.index for v in bm.verts if v.is_boundary and hh_[v.index] > -0.15 and rr_[v.index] < 0.22]
    adj = [[(e.other_vert(v).index, e.calc_length()) for e in v.link_edges] for v in bm.verts]
    bm.free()
    dist = np.full(len(c), np.inf); pq = []
    for i in edge:
        dist[i] = 0.0; heapq.heappush(pq, (0.0, i))
    while pq:
        d, i = heapq.heappop(pq)
        if d > dist[i] or d > reach:
            continue
        for j, l in adj[i]:
            if d + l < dist[j]:
                dist[j] = d + l; heapq.heappush(pq, (d + l, j))
    tree = tree_of(fig); w = np.clip(1 - dist / reach, 0, 1) ** 1.5; moved = 0
    for i in np.nonzero(w > 0)[0]:
        loc, nrm, _, _ = tree.find_nearest(Vector(c[i]))
        if loc is None:
            continue
        tgt = np.array(loc) + np.array(nrm) * gap
        c[i] = c[i] * (1 - w[i]) + tgt * w[i]; moved += 1
    set_co(ob, c); smooth_borders(ob, 6)
    log('  neckline of', ob.name, 'drawn onto the neck:', len(edge), 'edge points,', moved, 'eased')


def turban():
    """a cap of cloth over the hair, and five narrow wraps laid on it, each a little outside the one before, crossing over the
    forehead; each wrap puffed across and creased along, as wound cloth is"""
    z_front = EYE[2] + 0.030; z_side = EYE[2] + 0.020; z_back = EYE[2] - 0.028
    def band_z(a):
        ff = np.clip(-np.sin(a), 0, 1) ** 0.8; fb = np.clip(np.sin(a), 0, 1) ** 0.8      # front is -Y, back +Y
        return z_side + (z_front - z_side) * ff + (z_back - z_side) * fb
    up = co[co[:, 2] > EYE[2]]
    hc = np.array([float(np.median(up[:, 0])), float((up[:, 1].min() + up[:, 1].max()) / 2)])
    cap = dup(SOLID, 'cap'); C, N = faces_np(cap)
    a_c = np.arctan2(C[:, 1] - hc[1], C[:, 0] - hc[0])
    keep = (C[:, 2] > band_z(a_c) - 0.012) & (np.linalg.norm(C[:, :2] - hc[None, :], axis=1) < 0.16)
    delete_faces(cap, ~keep); keep_largest(cap)
    c_ = co_of(cap); n_ = nor_of(cap); set_co(cap, c_ + n_ * 0.010); smooth(cap, 0.6, 6)
    tree = tree_of(cap)
    W = 0.046; NWR = 4; NA = 160; NWs = 9; obs = []
    crown_z = float(co_of(cap)[:, 2].max()); hp_ = co_of(cap)
    rs = np.random.RandomState(3)
    for k in range(NWR):
        tilt = (0.016 if k % 2 == 0 else -0.016) * (1.0 - 0.12 * k); ph = rs.uniform(0, 2 * math.pi)
        V = []
        for i in range(NA):
            a = -math.pi / 2 + 2 * math.pi * i / NA
            zc = float(band_z(np.array([a]))[0]) + 0.020 + 0.0150 * k + tilt * math.cos(a)
            zc = min(zc, crown_z - 0.045)
            # the cap's surface at this angle and height: a ray from the head's axis outward
            o_ = Vector((hc[0], hc[1], zc)); d_ = Vector((math.cos(a), math.sin(a), 0.0))
            hit = tree.ray_cast(o_ + d_ * 0.25, -d_, 0.3)
            if hit[0] is not None:
                r0 = (np.array(hit[0])[:2] - hc) @ np.array([math.cos(a), math.sin(a)])
            else:
                sl_ = hp_[np.abs(hp_[:, 2] - zc) < 0.01]; r0 = float(np.linalg.norm(sl_[:, :2] - hc[None, :], axis=1).max()) if len(sl_) else 0.085
            nrm = np.array(hit[1]) if hit[0] is not None else np.array([math.cos(a), math.sin(a), 0.0])
            up_t = np.array([0, 0, 1.0]) - nrm * nrm[2]; up_t /= np.linalg.norm(up_t)
            base = np.array([hc[0] + r0 * math.cos(a), hc[1] + r0 * math.sin(a), zc])
            for j in range(NWs):
                t = (j / (NWs - 1) - 0.5)
                lay = 0.0045 + 0.0042 * k
                puff = 0.0055 * math.cos(math.pi * t)
                crease = 0.0018 * math.sin(2 * math.pi * (i / NA * 22 + 0.8 * t) + ph) * max(0.0, math.cos(math.pi * t)) ** 1.5
                V.append(base + up_t * (t * W) + nrm * (lay + puff + crease))
        F = [(i * NWs + j, i * NWs + j + 1, ((i + 1) % NA) * NWs + j + 1, ((i + 1) % NA) * NWs + j) for i in range(NA) for j in range(NWs - 1)]
        obs.append(new_obj('wrap%d' % k, V, F))
    log('  turban: cap and', NWR, 'wraps')
    return join([cap] + obs, 'mitra')


def head_veil(phi_max=104.0, nphi=22, na=112, flap=0.34, nf=20, off=0.012):
    """a veil as one sheet: from the crown down over the head (each point found by a ray from inside the head to its surface, then
    1.2 cm out), and on below as cloth hanging at the sides and the back; open over the face from the forehead down. The part above
    the ears is held on the head; the rest is let fall"""
    up = co[co[:, 2] > EYE[2]]
    hc = np.array([float(np.median(up[:, 0])), float((up[:, 1].min() + up[:, 1].max()) / 2), float(EYE[2] + 0.025)])
    tree = tree_of(SOLID); z_front = EYE[2] + 0.046
    V = []; ringpts = []
    for i in range(na):
        a_ = -math.pi / 2 + 2 * math.pi * i / na
        col = []
        for j in range(nphi):
            ph = math.radians(phi_max) * j / (nphi - 1)
            d_ = Vector((math.sin(ph) * math.cos(a_), math.sin(ph) * math.sin(a_), math.cos(ph)))
            hit = tree.ray_cast(Vector(hc), d_, 0.4)
            if hit[0] is None:
                p_ = np.array(hc) + np.array(d_) * 0.10; n_ = np.array(d_)
            else:
                p_ = np.array(hit[0]); n_ = np.array(hit[1])
            col.append(p_ + n_ * off)
        last = col[-1]; out = np.array([math.cos(a_), math.sin(a_), 0.0])
        for j in range(1, nf + 1):
            t = flap * j / nf
            col.append(last + np.array([0, 0, -t]) + out * (0.22 * t))
        V += [tuple(p) for p in col]
    nr_ = nphi + nf
    F = [(i * nr_ + j, i * nr_ + j + 1, ((i + 1) % na) * nr_ + j + 1, ((i + 1) % na) * nr_ + j) for i in range(na) for j in range(nr_ - 1)]
    ob = new_obj('veil', V, F)
    # the face left open: from the forehead line down, over the front
    C, _ = faces_np(ob)
    a_c = np.arctan2(C[:, 1] - hc[1], C[:, 0] - hc[0])
    front = np.abs(np.arctan2(np.sin(a_c + math.pi / 2), np.cos(a_c + math.pi / 2))) < math.radians(52)
    delete_faces(ob, front & (C[:, 2] < z_front))
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0015); bm.to_mesh(ob.data); bm.free()
    keep_largest(ob); smooth(ob, 0.5, 2); smooth_borders(ob, 8)
    # held where it lies on the head above the ears; free below
    pin_group(ob, lambda c: np.clip((c[:, 2] - (EYE[2] - 0.005)) / 0.03, 0, 1))
    log('  veil: one sheet,', len(ob.data.vertices), 'points')
    return ob


# ------------------------------------------------------------------ 3a. a man (Herodotus 1.195)
GARMENTS = []
if P['sex'] == 'm':
    z_belt = Z_HIP + 0.14 * P['height'] / 1.7
    lin, geo_l = tunic('linen', SOLID, 0.014, 0.020, 0.035, 1.38, 'wrist')
    pin_group(lin, belt_and_shoulders(z_belt))
    simulate(lin, [fig], frames=40, bend=0.25, mass=0.10, label='linen tunic')
    # the woollen tunic over it: a little shorter, so the linen shows at the feet; sleeves to the middle of the forearm; sized from
    # the body with a wider margin than the linen's, its skirt the linen's plus 2.5 cm
    wool, geo_w = tunic('wool', SOLID, 0.026, 0.032, 0.20 * P['height'] / 1.7, 1.30, 0.45, amp=0.03, inner=geo_l, margin=0.025)
    pin_group(wool, belt_and_shoulders(z_belt))
    simulate(wool, [fig, lin], frames=40, bend=0.9, mass=0.14, label='woollen tunic')
    close_neck(lin, 0.003); close_neck(wool, 0.007)
    gone = cut_hidden(lin, [wool], 0.05); log('  linen under the wool cut away:', gone, 'faces')
    GARMENTS += [lin, wool]
    # the white mantle thrown around: a small cloak about the shoulders, open at the front, let fall onto them
    man = cape(0.088, 0.62, 0.28, 158)
    # first let it settle onto the shoulders, then hold it at the neck (as a tie or a pin would) while the rest falls
    simulate(man, [fig, wool], frames=6, bend=0.35, mass=0.13, pin=None, self_col=False, label='white mantle, settling', max_travel=1.3)
    pin_group(man, lambda c: (np.arange(len(c)) % 30 < 3).astype(float))
    simulate(man, [fig, wool], frames=60, bend=0.35, mass=0.13, self_col=True, label='white mantle', max_travel=1.3)
    GARMENTS.append(man)
    finish(lin, 'linen', P['linen'], 'linen_tunic', 6500, rough=0.82, sheen=0.25)
    finish(wool, 'wool', P['wool'], 'wool_tunic', 6500, rough=0.9, sheen=0.45)
    finish(man, 'woolw', P['cloak'], 'white_mantle', 4200, rough=0.9, sheen=0.45)
    mitra = turban()
    finish(mitra, 'linen', P['mitra'], 'turban', 6500, rough=0.85, sheen=0.3)
    GARMENTS.append(mitra)

# ------------------------------------------------------------------ 3b. a woman: a long dress, a mantle about the shoulders and a veil
# (Herodotus does not describe women's dress; this is a reconstruction, not his words)
if P['sex'] == 'f':
    z_belt = Z_HIP + 0.13 * P['height'] / 1.6
    dress, geo_d = tunic('dress', SOLID, 0.016, 0.022, 0.03, 1.36, 'wrist')
    pin_group(dress, belt_and_shoulders(z_belt, 0.02))
    simulate(dress, [fig], frames=40, bend=0.6, mass=0.12, label='dress')
    close_neck(dress, 0.005)
    GARMENTS.append(dress)
    shawl = cape(0.092, 0.70, 0.30, 150)
    simulate(shawl, [fig, dress], frames=6, bend=1.0, mass=0.07, pin=None, self_col=False, label='mantle, settling', max_travel=1.4)
    pin_group(shawl, lambda c: (np.arange(len(c)) % 30 < 3).astype(float))
    simulate(shawl, [fig, dress], frames=44, bend=1.0, mass=0.07, self_col=True, label='mantle', max_travel=1.4)
    GARMENTS.append(shawl)
    veil = head_veil()
    simulate(veil, [fig, dress, shawl], frames=40, bend=0.3, mass=0.06, self_col=False, label='veil', max_travel=0.8)
    GARMENTS.append(veil)
    finish(dress, 'wool', P['dress'], 'dress', 7000, rough=0.88, sheen=0.45)
    finish(shawl, 'woolw', P['shawl'], 'mantle', 4200, rough=0.9, sheen=0.45)
    finish(veil, 'linen', P['veil'], 'veil', 3600, rough=0.8, sheen=0.25)

# ------------------------------------------------------------------ 4. the scan's own clothes cut away where the new ones cover them
c = co_of(fig); n = nor_of(fig)
reach = np.where(c[:, 2] < Z_HIP, 0.28, 0.07)
reach = np.where(c[:, 2] < 0.10 * P['height'] / 1.7, 0.0, reach)          # the feet are kept, whatever covers them
reach = np.where(SKIN & (c[:, 2] > Z_HIP) & ((c - NECK) @ AXIS > -0.02), 0.0, reach)   # so is the skin of the neck and face
gone = cut_hidden(fig, GARMENTS, reach)
log('scan: faces cut away under the new clothes', gone, '; left', len(fig.data.polygons))
keep_largest(fig, keep_n=8, min_faces=40)

# ------------------------------------------------------------------ 5. what is left of the scan re-baked to a picture of its own
me = fig.data; orig_uv = me.uv_layers[0].name
atl = me.uv_layers.new(name='atlas'); me.uv_layers.active = atl
sel_only(fig); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=0.004, area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
bpy.ops.object.mode_set(mode='OBJECT')
c = co_of(fig)
foot = np.clip((0.115 * P['height'] / 1.7 - c[:, 2]) / 0.02, 0, 1)
fa = me.attributes.new('is_foot', 'FLOAT', 'POINT'); fa.data.foreach_set('value', foot.astype(np.float32))
nt = mat0.node_tree
src_tx = [n_ for n_ in nt.nodes if n_.type == 'TEX_IMAGE' and n_.image is img0][0]
uvn = nt.nodes.new('ShaderNodeUVMap'); uvn.uv_map = orig_uv; nt.links.new(uvn.outputs['UV'], src_tx.inputs['Vector'])
for n_ in nt.nodes:
    if n_.type == 'NORMAL_MAP':
        n_.uv_map = orig_uv
    if n_.type == 'TEX_IMAGE' and n_ is not src_tx:
        nt.links.new(uvn.outputs['UV'], n_.inputs['Vector'])
bsdf = [n_ for n_ in nt.nodes if n_.type == 'BSDF_PRINCIPLED'][0]
at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'is_foot'
bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(src_tx.outputs['Color'], bw.inputs['Color'])
lm = nt.nodes.new('ShaderNodeMath'); lm.operation = 'MULTIPLY_ADD'; lm.inputs[1].default_value = 2.4; lm.inputs[2].default_value = 0.55
nt.links.new(bw.outputs['Val'], lm.inputs[0])
lea = nt.nodes.new('ShaderNodeMix'); lea.data_type = 'RGBA'; lea.blend_type = 'MULTIPLY'; lea.inputs[0].default_value = 1.0
sr = [x / 255.0 for x in P['shoes']]
lea.inputs[6].default_value = (sr[0] ** 2.2, sr[1] ** 2.2, sr[2] ** 2.2, 1.0)
cmb = nt.nodes.new('ShaderNodeCombineColor'); [nt.links.new(lm.outputs[0], cmb.inputs[i]) for i in range(3)]
nt.links.new(cmb.outputs[0], lea.inputs[7])
fmix = nt.nodes.new('ShaderNodeMix'); fmix.data_type = 'RGBA'; fmix.blend_type = 'MIX'
nt.links.new(at.outputs['Fac'], fmix.inputs[0]); nt.links.new(src_tx.outputs['Color'], fmix.inputs[6]); nt.links.new(lea.outputs[2], fmix.inputs[7])
nt.links.new(fmix.outputs[2], bsdf.inputs['Base Color'])
SIDE = 2048
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 4; sc.cycles.use_denoising = False
bk = sc.render.bake; bk.use_pass_direct = False; bk.use_pass_indirect = False; bk.use_pass_color = True; bk.margin = 8; bk.target = 'IMAGE_TEXTURES'
for o in GARMENTS:
    o.hide_render = True
tgt = bpy.data.images.new(WHO + '_skin', SIDE, SIDE); tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = tgt; nt.nodes.active = tn
sel_only(fig); bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, margin=8, use_clear=True)
tgt.filepath_raw = os.path.join(TEX, WHO + '_skin.jpg'); tgt.file_format = 'JPEG'; tgt.save(quality=90)
has_nm = any(n_.type == 'NORMAL_MAP' and n_.inputs['Color'].is_linked for n_ in nt.nodes)
if has_nm:
    tgt2 = bpy.data.images.new(WHO + '_skin_n', SIDE, SIDE); tgt2.colorspace_settings.name = 'Non-Color'
    tn2 = nt.nodes.new('ShaderNodeTexImage'); tn2.image = tgt2; nt.nodes.active = tn2
    bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', margin=8, use_clear=True)
    tgt2.filepath_raw = os.path.join(TEX, WHO + '_skin_n.jpg'); tgt2.file_format = 'JPEG'; tgt2.save(quality=92)
log('skin re-baked', SIDE, 'normal map' if has_nm else 'no normal map')
smat = bpy.data.materials.new(WHO + '_skin'); smat.use_nodes = True; st = smat.node_tree; st.nodes.clear()
so = st.nodes.new('ShaderNodeOutputMaterial'); sb = st.nodes.new('ShaderNodeBsdfPrincipled')
s_col = bpy.data.images.load(tgt.filepath_raw, check_existing=False); s_col.name = WHO + '_skin'
stx = st.nodes.new('ShaderNodeTexImage'); stx.image = s_col
sca = st.nodes.new('ShaderNodeVertexColor'); sca.layer_name = 'ao'
smx = st.nodes.new('ShaderNodeMix'); smx.data_type = 'RGBA'; smx.blend_type = 'MULTIPLY'; smx.inputs[0].default_value = 1.0
st.links.new(stx.outputs['Color'], smx.inputs[6]); st.links.new(sca.outputs['Color'], smx.inputs[7]); st.links.new(smx.outputs[2], sb.inputs['Base Color'])
if has_nm:
    s_nor = bpy.data.images.load(tgt2.filepath_raw, check_existing=False); s_nor.colorspace_settings.name = 'Non-Color'; s_nor.name = WHO + '_skin_n'
    snt = st.nodes.new('ShaderNodeTexImage'); snt.image = s_nor; snm = st.nodes.new('ShaderNodeNormalMap')
    st.links.new(snt.outputs['Color'], snm.inputs['Color']); st.links.new(snm.outputs['Normal'], sb.inputs['Normal'])
sb.inputs['Roughness'].default_value = 0.52
st.links.new(sb.outputs['BSDF'], so.inputs['Surface'])
me.materials.clear(); me.materials.append(smat)
me.uv_layers.remove(me.uv_layers[orig_uv]); me.uv_layers[0].name = 'UVMap'
me.attributes.remove(me.attributes['is_foot'])
for o in GARMENTS:
    o.hide_render = False

# ------------------------------------------------------------------ 6. the shade in the folds (ambient occlusion) in vertex colours
w = bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = 0.12
sc.cycles.samples = 64
for o in GARMENTS + [fig]:
    ca = o.data.color_attributes.new('ao', 'BYTE_COLOR', 'POINT'); o.data.color_attributes.active_color = ca
    o.data.color_attributes.render_color_index = o.data.color_attributes.active_color_index
for o in GARMENTS:
    sel_only(o); bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
    ca = o.data.color_attributes['ao']; a = np.empty(len(ca.data) * 4, np.float32); ca.data.foreach_get('color', a); a = a.reshape(-1, 4)
    v = np.clip(0.42 + 0.58 * a[:, 0] ** 0.85, 0, 1); a[:, 0] = v; a[:, 1] = v; a[:, 2] = v; a[:, 3] = 1.0
    ca.data.foreach_set('color', a.ravel())
ca = fig.data.color_attributes['ao']; a = np.ones(len(ca.data) * 4, np.float32); ca.data.foreach_set('color', a)
log('folds shaded')

# ------------------------------------------------------------------ 7. one figure, written out
for o in [o for o in bpy.data.objects if o.type == 'MESH' and o not in GARMENTS and o is not fig]:
    bpy.data.objects.remove(o, do_unlink=True)
person = join([fig] + GARMENTS, WHO)
person.data.color_attributes.active_color = person.data.color_attributes['ao']
for p_ in person.data.polygons:
    p_.use_smooth = True
note['triangles'] = sum(len(p.vertices) - 2 for p in person.data.polygons)
note['height'] = P['height']; note['z_hip'] = Z_HIP; note['source'] = json.load(open(os.path.join(os.path.dirname(P['src']), '..', os.path.basename(os.path.dirname(P['src'])) + '.json')))
sel_only(person)
glb = os.path.join(OUT, WHO + '.glb')
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True, export_apply=True, export_animations=False, export_skins=False,
                          export_image_format='AUTO', export_jpeg_quality=88, export_yup=True, export_vertex_color='MATERIAL',
                          export_extras=False, export_cameras=False, export_lights=False)
json.dump(note, open(os.path.join(OUT, WHO + '_dress.json'), 'w'), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, WHO + '.blend'))
log('WROTE', glb, os.path.getsize(glb), 'bytes;', note['triangles'], 'triangles')
