"""A Renderpeople scan (Sketchfab, CC BY 4.0: a real person photographed), given its skeleton and loops of recorded movement by
rig_scan.py (on dress.py's bare figure), dressed as a Babylonian of Herodotus's day in clothes made as woven clothes are made.

Each tunic is two flat lengths of cloth, front and back, cut as a T (body and sleeves), with an opening for the head. Both are laid
flat, one before and one behind the body, the arms held level; Blender's cloth simulation sews them at the shoulders, along the
sleeves and down the sides (no gravity while the seams close), lets the tunic fall onto the shoulders, belts it at the waist, draws
its neck in where the scan's own collar is and its long sleeves in at the wrist, and carries it, the arms lowered, into the person's
own stance (the first frame of their recorded standing). A mantle (a woman's, over the head) or a small cloak (a man's, over the
shoulders) is a rectangle let fall onto the person in that stance. The cloth keeps the lengths it was cut to throughout (Blender's
rest shape); seams carry no fold of their own.
    blender --background --factory-startup --python cloth.py -- OUTDIR WHO [still|full] [views]
still: the person in their stance, rendered from a few sides (working checks). CLOTH_REUSE=A1,A2,B reuses stages already run.
"""
import bpy, bmesh, math, os, sys, json, time, re
import numpy as np
from mathutils import Vector, Matrix, Quaternion, kdtree
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(argv[0]); WHO = argv[1]; MODE = argv[2] if len(argv) > 2 else 'still'
VIEWS = argv[3].split(',') if len(argv) > 3 else ['q', 'f', 's', 'b']
os.makedirs(OUT, exist_ok=True); CHK = os.path.join(OUT, 'checks'); os.makedirs(CHK, exist_ok=True)
BAB = '/tmp/claude-0/s/927226695634/scratchpad/bab'
SCAN = BAB + '/actors/out_scan'
FAB = '/tmp/claude-0/s/927226695634/scratchpad/fabrics'
TEX = os.path.join(OUT, 'tex_' + WHO); os.makedirs(TEX, exist_ok=True)
CACHE = os.path.join(OUT, 'cache_' + WHO + ('' if MODE == 'still' else '_' + MODE)); os.makedirs(CACHE, exist_ok=True)   # stills and the city's cloth kept apart
REUSE = set(s for s in os.environ.get('CLOTH_REUSE', '').split(',') if s)
T0 = time.time()


def log(*a):
    print('CLOTH', '%5ds' % (time.time() - T0), *a, flush=True)


# photographed fabrics (CC0): folder, width of the photograph in metres
FABRICS = {'linen': ('terlenka', 0.266), 'wool': ('Fabric019', 0.128), 'woolw': ('Fabric032', 0.136), 'leather': ('brown_leather', 0.40)}
# dyes of the period (madder red, indigo or woad blue, weld yellow, undyed wool); sleeve: how far the inner garment's sleeves reach
PEOPLE = {
    'eric': dict(sex='m', sleeve='wrist', linen=(226, 217, 196), wool=(132, 58, 44), cloak=(238, 234, 224), mitra=(222, 210, 182),
                 belt=(92, 64, 40), shoes=(96, 62, 38)),
    'sophia': dict(sex='f', sleeve='elbow', dress=(64, 78, 118), mantle=(232, 226, 210), belt=(150, 110, 60), shoes=(110, 72, 44)),
    'nathan': dict(sex='m', sleeve='elbow', linen=(230, 222, 204), wool=(52, 68, 100), cloak=(236, 232, 222), mitra=(206, 192, 160),
                   belt=(80, 56, 36), shoes=(88, 58, 36)),
    'manuel': dict(sex='m', sleeve='elbow', linen=(224, 214, 190), wool=(150, 118, 58), cloak=(234, 230, 220), mitra=(226, 216, 190),
                   belt=(90, 60, 40), shoes=(92, 60, 36)),
    'carla': dict(sex='f', sleeve='wrist', dress=(122, 50, 38), mantle=(226, 216, 196), belt=(70, 50, 34), shoes=(104, 68, 42)),
    'claudia': dict(sex='f', sleeve='wrist', dress=(104, 84, 60), mantle=(238, 234, 224), belt=(140, 100, 50), shoes=(100, 66, 40)),
}
P = PEOPLE[WHO]
# how each cloth behaves: mass of a point (kg), stiffness against stretching and compression, against shear, against bending
# the cloak's wool (laid on as it hangs, 23 December): a soft wool, little heavier and stiffer than the tunic's (as stiff as card before,
# 12, it bent only in broad sweeps and stood off the arms; at 0.8 on a 2.6 cm grid it falls over the shoulder in soft folds)
KINDS = {'linen': (0.20, 25.0, 8.0, 0.35), 'wool': (0.30, 20.0, 7.0, 0.60), 'woolw': (0.30 * float(os.environ.get('CLOTH_CLOAK_MASS', 3.0)), 18.0 * float(os.environ.get('CLOTH_CLOAK_TENS', 1.5)),
                                                         6.0 * float(os.environ.get('CLOTH_CLOAK_COMP', os.environ.get('CLOTH_CLOAK_TENS', 1.5))), float(os.environ.get('CLOTH_CLOAK_BEND', 0.5))),
         'fine': (0.10, 15.0, 5.0, 0.08)}      # the cloak's bending was 0.40: it crumpled like tissue at the shoulders; at 0.45 the round
# cloak still crumpled like paper (its normal turning by 18 degrees at the median from one point to the next, 2 cm apart, and by more
# than 45 at 17 % of its edges); at 25 (with BEND, 10: a heavy, felted wool) 11 degrees and 5 %, in broad folds, standing off the
# shoulders by a little more (2.2 cm at the median, 1.5 before)
BEND = float(os.environ.get('CLOTH_BEND', 0.4))      # softer than these (the first still showed cloth hanging like board)
RES = float(os.environ.get('CLOTH_RES', 0.015 if MODE == 'still' else 0.02))
# the cloak run on a coarser grid and then made finer by Loop's subdivision (CLOTH_CLOAK_SUB steps): on the 2 cm grid the wool either
# crumpled like paper (soft) or stood off the shoulders like card (stiff); on a coarser grid it has no room for small crumples and
# can be soft enough to fall over the shoulders, and the subdivision gives it back a smooth surface and the city's 2 cm grid
# (at rest, the same cut and stiffness: the normal's turn from point to point, median 11.2 degrees and 4.8 % of edges over 45, on the 2 cm
# grid; 4.9 degrees and 1.0 % run on a 4.4 cm grid and subdivided once)
CLOAK_RES = float(os.environ.get('CLOTH_CLOAK_RES', 0.026))
CLOAK_SUB = int(os.environ.get('CLOTH_CLOAK_SUB', 1))   # the cloth's grid, m: finer for stills (folds of a few cm); for the city 2 cm
# knobs for trying settings (environment): CLOTH_TENS and CLOTH_MASS scale stiffness and mass; CLOTH_FRIC friction against the body;
# CLOTH_DIST scales the distances kept from bodies; CLOTH_HOLD=belt,neck which holds to use; CLOTH_STOP=A2a stops after that stage
KN = {k_: float(os.environ.get('CLOTH_' + k_, d_)) for k_, d_ in (('TENS', 1.0), ('MASS', 1.0), ('FRIC', 5.0), ('DIST', 0.6), ('TRANS', 34))}
HOLD = set(os.environ.get('CLOTH_HOLD', 'belt').split(','))      # the neckline is no longer held: it rests where its size lets it
SLIT = os.environ.get('CLOTH_SLIT', '1') == '1'                     # the opening for the head: a slit along the shoulder fold
STOP = os.environ.get('CLOTH_STOP', '')

# ------------------------------------------------------------------ 0. the person, rigged bare
bpy.ops.wm.open_mainfile(filepath=os.path.join(SCAN, WHO + '_bare.blend'))
sc = bpy.context.scene
sc.render.fps = 30; sc.render.fps_base = 1.0
rig = bpy.data.objects[WHO + '_bare']; fig = bpy.data.objects[WHO + '_bare_figure']
for o in list(bpy.data.objects):
    if o not in (rig, fig):
        bpy.data.objects.remove(o, do_unlink=True)
for o_ in (rig, fig):
    if not np.allclose(np.array(o_.matrix_world), np.eye(4), atol=1e-4):
        raise SystemExit('CLOTH: %s is not at the origin: %s' % (o_.name, np.array(o_.matrix_world).round(4).tolist()))
NOTE = json.load(open(os.path.join(SCAN, WHO + '_bare.json')))
BARE = json.load(open(os.path.join(BAB, 'dress', 'out', WHO + '_bare.json')))
H_P = float(BARE.get('height', 1.7)); k_h = H_P / 1.7
ad = rig.animation_data
for t_ in ad.nla_tracks:
    t_.mute = True
ad.action = None
ACTS = {c: bpy.data.actions[c] for c in NOTE['clips']}
PB = rig.pose.bones
for pb in PB:
    pb.rotation_mode = 'QUATERNION'


# ------------------------------------------------------------------ small tools
def sel_only(*obs):
    for o in bpy.context.view_layer.objects:
        o.select_set(o in obs)
    bpy.context.view_layer.objects.active = obs[0]


def apply_mod(ob, m):
    sel_only(ob); bpy.ops.object.modifier_apply(modifier=m.name)


def co_of(ob):
    a = np.empty(len(ob.data.vertices) * 3, np.float32); ob.data.vertices.foreach_get('co', a); return a.reshape(-1, 3).astype(np.float64)


def nor_of(ob):
    ob.data.update()
    a = np.empty(len(ob.data.vertices) * 3, np.float32); ob.data.vertices.foreach_get('normal', a); return a.reshape(-1, 3).astype(np.float64)


def set_basis(ob, c):
    c = np.asarray(c, np.float32).ravel()
    ob.data.vertices.foreach_set('co', c)
    if ob.data.shape_keys:
        ob.data.shape_keys.key_blocks[0].data.foreach_set('co', c)
    ob.data.update()


def new_obj(name, verts, faces, edges=()):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, v)) for v in verts], [tuple(int(i) for i in e) for e in edges], [tuple(int(i) for i in f) for f in faces])
    me.update(); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob


def dup(ob, name):
    o2 = ob.copy(); o2.data = ob.data.copy(); o2.name = name; sc.collection.objects.link(o2); o2.parent = None
    o2.matrix_world = ob.matrix_world.copy()
    for m in list(o2.modifiers):
        o2.modifiers.remove(m)
    for g in list(o2.vertex_groups):
        o2.vertex_groups.remove(g)
    if o2.data.shape_keys:
        o2.shape_key_clear()
    return o2


def join(obs, name):
    sel_only(*obs); bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = name; return o


def smooth(ob, factor=0.5, reps=2):
    m = ob.modifiers.new('sm', 'SMOOTH'); m.factor = factor; m.iterations = reps; apply_mod(ob, m)


def ev_local(ob):
    dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg); me = ev.to_mesh()
    a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', a); ev.to_mesh_clear()
    return a.reshape(-1, 3).astype(np.float64)


def ev_world(ob):
    c = ev_local(ob); M = np.array(ob.matrix_world); return c @ M[:3, :3].T + M[:3, 3]


def edges_of(ob):
    e = np.empty(len(ob.data.edges) * 2, np.int64); ob.data.edges.foreach_get('vertices', e); return e.reshape(-1, 2)


def faces_of(ob):
    return [list(p_.vertices) for p_ in ob.data.polygons]


def tri_faces(ob):
    F = []
    for p_ in ob.data.polygons:
        v = list(p_.vertices)
        for k in range(1, len(v) - 1):
            F.append((v[0], v[k], v[k + 1]))
    return np.array(F, np.int64)


def loop_sub(F, n_v):
    """one step of Loop's subdivision of a mesh of triangles: S (new points by old) carries anything kept per point (place, weights,
    motion) to the finer mesh, whose points are the old ones, moved, and one on each edge; F2 its triangles. The outline is smoothed
    as a curve (each point on it from itself and its two neighbours along it), so the cut keeps its shape"""
    E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1)
    U, inv, cnt = np.unique(E, axis=0, return_inverse=True, return_counts=True); inv = np.asarray(inv).ravel(); n_e = len(U)
    third = np.concatenate([F[:, 2], F[:, 0], F[:, 1]])
    opp = [[] for _ in range(n_e)]
    for k_, e_ in enumerate(inv):
        opp[e_].append(int(third[k_]))
    S = np.zeros((n_v + n_e, n_v))
    nb = [set() for _ in range(n_v)]; bn = [[] for _ in range(n_v)]
    for k_, (a, b) in enumerate(U):
        nb[a].add(int(b)); nb[b].add(int(a))
        if cnt[k_] == 1:
            bn[a].append(int(b)); bn[b].append(int(a))
    for v in range(n_v):
        if bn[v]:
            if len(bn[v]) == 2:
                S[v, v] = 0.75; S[v, bn[v][0]] += 0.125; S[v, bn[v][1]] += 0.125
            else:
                S[v, v] = 1.0
        elif nb[v]:
            n = len(nb[v]); be = 3.0 / 16.0 if n == 3 else 3.0 / (8.0 * n)
            S[v, v] = 1.0 - n * be
            for u in nb[v]:
                S[v, u] += be
        else:
            S[v, v] = 1.0
    for k_, (a, b) in enumerate(U):
        r = n_v + k_
        if cnt[k_] == 1 or len(opp[k_]) != 2:
            S[r, a] += 0.5; S[r, b] += 0.5
        else:
            S[r, a] += 0.375; S[r, b] += 0.375; S[r, opp[k_][0]] += 0.125; S[r, opp[k_][1]] += 0.125
    m = n_v + inv.reshape(3, -1).T
    F2 = np.concatenate([np.stack([F[:, 0], m[:, 0], m[:, 2]], 1), np.stack([m[:, 0], F[:, 1], m[:, 1]], 1),
                         np.stack([m[:, 2], m[:, 1], F[:, 2]], 1), np.stack([m[:, 0], m[:, 1], m[:, 2]], 1)])
    return S, F2


def subdivide_obj(ob, levels):
    """the mesh of ob replaced by its Loop subdivision (levels steps), its shape keys, UVs (taken per point: one piece, no seams),
    materials and vertex groups carried over; returns the matrix that carries any per-point array to the new points"""
    me0 = ob.data; n0 = len(me0.vertices); St = np.eye(n0); F = tri_faces(ob)
    for _ in range(levels):
        S_, F = loop_sub(F, St.shape[0]); St = S_ @ St
    keys = [(kb.name, np.array([d.co[:] for d in kb.data])) for kb in me0.shape_keys.key_blocks] if me0.shape_keys else []
    X0 = co_of(ob); uv_v = None
    if me0.uv_layers:
        a = np.empty(len(me0.uv_layers[0].data) * 2, np.float32); me0.uv_layers[0].data.foreach_get('uv', a)
        vi = np.empty(len(me0.loops), np.int64); me0.loops.foreach_get('vertex_index', vi)
        uv_v = np.zeros((n0, 2)); uv_v[vi] = a.reshape(-1, 2)
    G = {g.index: g.name for g in ob.vertex_groups}; Wg = np.zeros((n0, max(1, len(G))))
    for v in me0.vertices:
        for g in v.groups:
            Wg[v.index, g.group] = g.weight
    mats = list(me0.materials); has_ao = 'ao' in me0.color_attributes
    me = bpy.data.meshes.new(me0.name + '_sub')
    me.from_pydata((St @ X0).tolist(), [], F.tolist()); me.update()
    for m_ in mats:
        me.materials.append(m_)
    ob.data = me; bpy.data.meshes.remove(me0)
    if uv_v is not None:
        ul = me.uv_layers.new(name='UVMap'); vi = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', vi)
        ul.data.foreach_set('uv', (St @ uv_v)[vi].astype(np.float32).ravel())
    for p_ in me.polygons:
        p_.use_smooth = True
    if has_ao:
        ca = me.color_attributes.new('ao', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color', np.ones(len(ca.data) * 4, np.float32))
    for kname, kc in keys:
        kb = ob.shape_key_add(name=kname, from_mix=False); kb.data.foreach_set('co', (St @ kc).astype(np.float32).ravel())
    W1 = St @ Wg
    for j, name in G.items():
        vg = ob.vertex_groups.get(name) or ob.vertex_groups.new(name=name)     # (the groups' names live with the mesh)
        for i in np.nonzero(W1[:, j] > 1e-4)[0]:
            vg.add([int(i)], float(W1[i, j]), 'REPLACE')
    return St


def nb_mean(X, E):
    n = len(X); s = np.zeros_like(X, dtype=np.float64); d = np.zeros(n)
    np.add.at(s, E[:, 0], X[E[:, 1]]); np.add.at(s, E[:, 1], X[E[:, 0]]); np.add.at(d, E[:, 0], 1); np.add.at(d, E[:, 1], 1)
    out = X.astype(np.float64).copy(); ok = d > 0; out[ok] = s[ok] / d[ok][:, None]; return out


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


def keep_largest(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    seen = np.zeros(len(bm.faces), bool); isl = []
    for f0 in bm.faces:
        if seen[f0.index]:
            continue
        st = [f0]; seen[f0.index] = True; cur = []
        while st:
            f = st.pop(); cur.append(f)
            for e in f.edges:
                for g in e.link_faces:
                    if not seen[g.index]:
                        seen[g.index] = True; st.append(g)
        isl.append(cur)
    isl.sort(key=len, reverse=True)
    gone = [f for i in isl[1:] for f in i]
    if gone:
        bmesh.ops.delete(bm, geom=gone, context='FACES')
        loose = [v for v in bm.verts if not v.link_faces]
        if loose:
            bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(ob.data); bm.free(); ob.data.update()


def seg_dist(p, a, b):
    ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(p - (a + t[:, None] * ab[None, :]), axis=1)


def ease(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)


def fcurves_of(act):
    try:
        return list(act.fcurves)
    except Exception:
        out = []
        for lay in act.layers:
            for st in lay.strips:
                for cb in st.channelbags:
                    out += list(cb.fcurves)
        return out


def use_action(act):
    ad.action = act
    if act is not None:
        try:
            if getattr(ad, 'action_slot', None) is None and len(act.slots):
                ad.action_slot = act.slots[0]
        except Exception:
            pass


def cache_get(name, meta):
    p = os.path.join(CACHE, name + '.npz')
    if name.split('_')[0] not in REUSE or not os.path.exists(p):
        return None
    d = dict(np.load(p, allow_pickle=False))
    if str(d.get('meta')) != json.dumps(meta, sort_keys=True):
        log('  (the stage', name, 'was run with other measures: running it again)')
        return None
    return d


def cache_put(name, meta, **arrs):
    np.savez_compressed(os.path.join(CACHE, name + '.npz'), meta=json.dumps(meta, sort_keys=True), **arrs)


def r3(d):
    return {k_: (round(v_, 4) if isinstance(v_, float) else v_) for k_, v_ in d.items()}


# ------------------------------------------------------------------ 1. poses: rest, arms level (T), the person's own stance
KEYED = set()
for a_ in ACTS.values():
    for fc in fcurves_of(a_):
        mm = re.match(r'pose\.bones\["([^"]+)"\]', fc.data_path)
        if mm:
            KEYED.add(mm.group(1))
KEYED |= {'upperarm01.L', 'upperarm01.R', 'lowerarm01.L', 'lowerarm01.R', 'neck02', 'head', 'upperleg01.L', 'upperleg01.R',
          'lowerleg01.L', 'lowerleg01.R', 'foot.L', 'foot.R', 'root'}
KEYED = sorted(n for n in KEYED if n in PB)


def rest():
    use_action(None)
    for pb in PB:
        pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    rig.location = (0, 0, 0)
    bpy.context.view_layer.update()


def read_pose():
    return {n: (PB[n].rotation_quaternion.copy(), PB[n].location.copy()) for n in KEYED}


def apply_pose(p):
    for n, (q, l) in p.items():
        PB[n].rotation_quaternion = q; PB[n].location = l
    bpy.context.view_layer.update()


def blend_pose(pa, pb_, t):
    out = {}
    for n in KEYED:
        qa, la = pa[n]; qb, lb = pb_[n]
        if qa.dot(qb) < 0:
            qb = -qb
        out[n] = (qa.slerp(qb, t), la.lerp(lb, t))
    return out


def clip_pose(c, f):
    rest(); use_action(ACTS[c]); sc.frame_set(f); p = read_pose(); use_action(None)
    return posture_fix(p, c) if POSTURE else p


rest()
MW0 = rig.matrix_world.copy()


def bh(n):
    return np.array(MW0 @ rig.data.bones[n].head_local)


TWIST = float(os.environ.get('CLOTH_TWIST', 0.0))   # 90 turns the palms forward for the sewing: tried, the seams then stayed open


def make_tpose():
    rest(); MWm = rig.matrix_world; MWi = MWm.inverted()
    for s_ in ('L', 'R'):
        pb = PB['upperarm01.' + s_]
        piv = MWm @ pb.head; sg = 1.0 if piv.x > 0 else -1.0
        cur = (MWm @ PB['wrist.' + s_].head) - piv
        q = cur.normalized().rotation_difference(Vector((sg, 0.0, 0.0)))
        # and the arm turned on itself so the palm faces forward, the thumb up: the sleeve's end then closes beneath the hand
        # without catching on the thumb (with the palm down the thumb points forward and down, across the seam's way)
        q = Quaternion((1.0, 0.0, 0.0), -math.radians(TWIST)) @ q
        pb.matrix = MWi @ (Matrix.Translation(piv) @ q.to_matrix().to_4x4() @ Matrix.Translation(-piv) @ MWm @ pb.matrix)
        bpy.context.view_layer.update()
    return read_pose()


def abduct(p, deg):
    """the same pose with each upper arm swung out to its side by deg (about the forward axis at the shoulder)"""
    if not deg:
        return p
    apply_pose(p); MWm = rig.matrix_world; MWi = MWm.inverted()
    for s_ in ('L', 'R'):
        pb = PB['upperarm01.' + s_]
        piv = MWm @ pb.head; sg = 1.0 if piv.x > 0 else -1.0
        q = Quaternion((0.0, 1.0, 0.0), -sg * math.radians(deg))
        pb.matrix = MWi @ (Matrix.Translation(piv) @ q.to_matrix().to_4x4() @ Matrix.Translation(-piv) @ MWm @ pb.matrix)
        bpy.context.view_layer.update()
    out = read_pose(); rest(); return out


# ---- the posture (her words, 23 December: "The posture is also really bad"). Measured on the figure itself: the scan stood with its
# head bowed about 20 degrees (its brow 5 cm ahead of its chin), and the loops, levelled against that bowed head, keep it bowed on
# average and drop it to 21 degrees in the talk and the idle; in the idle the toes turn out 20 to 26 degrees (7 to 15 is usual).
# Each frame is set right here, before the cloth is sewn or run: the face's line (brow to chin) brought to FACE_T on average and its
# swings kept at FACE_K of their size, turned a third at the neck and two thirds at the head; in a standing loop each leg turned in
# about its own line (hip to ankle, so the foot stays where it is) until its toes turn out TOE_T on average at most
POSTURE = os.environ.get('CLOTH_POSTURE', '1') == '1'
FACE_T = float(os.environ.get('CLOTH_FACE', -2.0)); FACE_K = float(os.environ.get('CLOTH_FACE_K', 0.5)); TOE_T = float(os.environ.get('CLOTH_TOE', 12.0))
# a foot that hangs above the ground in a standing clip set down on it, flat (the recording's idle held the left foot 3 cm up, its toe
# 5 cm, all through: in the city he seemed to stand on one leg): the knee opened and the leg turned at the hip until the ankle is as
# high as it stands at rest, then the foot turned to lie as it does at rest, keeping the way it points
PLANT = os.environ.get('CLOTH_PLANT', '1') == '1'
# and the feet drawn in under the hips: the recordings stand wide (the idle's ankles 37 to 38 cm apart, the talk's 29), and a long
# tunic stood across them was drawn up between the legs; each foot moved toward the other by the same amount all through a clip
# (so a planted foot does not slide), until the clip's mean stance is STANCE_W between the ankles
STANCE_W = float(os.environ.get('CLOTH_STANCE', 0.22))
POST_META = dict(on=POSTURE, face=FACE_T, k=FACE_K, toe=TOE_T, v=6 if PLANT else 1, stance=STANCE_W)


def _body_axes():
    bpy.context.view_layer.update()
    sd = np.array(rig.matrix_world @ PB['upperleg01.L'].head) - np.array(rig.matrix_world @ PB['upperleg01.R'].head); sd[2] = 0.0
    sd /= np.linalg.norm(sd); return sd, np.cross(sd, [0.0, 0.0, 1.0])          # the person's left, forward


rest()
_X0 = ev_world(fig); _E = (bh('eye.L') + bh('eye.R')) / 2
_mid = (np.abs(_X0[:, 0] - _E[0]) < 0.012) & (np.linalg.norm(_X0 - _E, axis=1) < 0.20)


def _front(z0, z1):
    i = np.nonzero(_mid & (_X0[:, 2] > _E[2] + z0) & (_X0[:, 2] < _E[2] + z1))[0]; return _X0[i[np.argmin(_X0[i, 1])]]
BROW, CHIN = _front(0.005, 0.035), _front(-0.135, -0.095)
_HR = np.array(rig.matrix_world @ rig.data.bones['head'].matrix_local); _HRi = np.linalg.inv(_HR)


def face_line():
    """the brow-to-chin line against the vertical, degrees: 0 upright, below 0 the face turned down"""
    sd, fw = _body_axes(); Mh = np.array(rig.matrix_world @ PB['head'].matrix) @ _HRi
    b_ = (Mh @ np.r_[BROW, 1.0])[:3]; c_ = (Mh @ np.r_[CHIN, 1.0])[:3]; v_ = b_ - c_
    return math.degrees(math.atan2(-np.dot(v_, fw), v_[2]))


def toe_out(s_):
    sd, fw = _body_axes(); d_ = np.array(rig.matrix_world @ PB['foot.' + s_].tail) - np.array(rig.matrix_world @ PB['foot.' + s_].head)
    d_[2] = 0.0; d_ /= np.linalg.norm(d_); return math.degrees(math.atan2((1 if s_ == 'L' else -1) * np.dot(d_, sd), np.dot(d_, fw)))


def turn_bone(n_, axis, deg, piv=None):
    """turns a posed bone (and all below it) by deg about a world axis through its head (or piv)"""
    bpy.context.view_layer.update(); MWm = rig.matrix_world; MWi = MWm.inverted(); pb = PB[n_]
    pv = Vector(piv) if piv is not None else MWm @ pb.head
    R = Matrix.Rotation(math.radians(deg), 4, Vector(axis).normalized())
    pb.matrix = MWi @ (Matrix.Translation(pv) @ R @ Matrix.Translation(-pv) @ MWm @ pb.matrix); bpy.context.view_layer.update()


def lift_face(delta):
    sd, _ = _body_axes()
    turn_bone('neck02', sd, -delta / 3.0); sd, _ = _body_axes(); turn_bone('head', sd, -2.0 * delta / 3.0)   # - about the left: face up


POST_STATS = {}


def posture_stats(c):
    if c not in POST_STATS:
        n_ = int(NOTE['clips'][c]['frames']); fs, ts = [], {'L': [], 'R': []}; fa = {'L': [], 'R': []}
        for f_ in sorted(set(int(x_) for x_ in np.linspace(1, n_, 16))):
            rest(); use_action(ACTS[c]); sc.frame_set(f_); bpy.context.view_layer.update()
            fs.append(face_line()); ts['L'].append(toe_out('L')); ts['R'].append(toe_out('R'))
            for s_ in 'LR':
                fa[s_].append(np.array(rig.matrix_world @ PB['foot.' + s_].head))
        use_action(None); rest()
        st = dict(face=float(np.mean(fs)), face_lo=float(np.min(fs)), toe={s_: float(np.mean(v_)) for s_, v_ in ts.items()},
                  feet={s_: np.mean(v_, axis=0) for s_, v_ in fa.items()})
        st['turn'] = {s_: (max(0.0, st['toe'][s_] - TOE_T) if not (NOTE['clips'][c].get('pace') or 0) else 0.0) for s_ in 'LR'}
        POST_STATS[c] = st
        log('posture of', c, ': face line mean', round(st['face'], 1), 'lowest', round(st['face_lo'], 1), '; toes out',
            {s_: round(v_, 1) for s_, v_ in st['toe'].items()}, '; legs to turn in', {s_: round(v_, 1) for s_, v_ in st['turn'].items()})
    return POST_STATS[c]


PLANT_LOG = {}


def _wpos(n_, tail=False):
    bpy.context.view_layer.update(); pb = PB[n_]; return np.array(rig.matrix_world @ (pb.tail if tail else pb.head))


def ank_ground(s_):
    """the ankle's height when the sole stands on the ground (z 0, 1 mm clear): its height at rest, less the sole's own height there"""
    low_ = _X0[(_X0[:, 2] < 0.16) & ((_X0[:, 0] > 0) if s_ == 'L' else (_X0[:, 0] < 0))]
    return float(bh('foot.' + s_)[2]) - float(low_[:, 2].min()) + 0.001


def stance_shift(s_, c):
    """where the ankle is to go across the ground, drawn in toward the other foot (the clip's mean stance made STANCE_W)"""
    fm = posture_stats(c)['feet']; u_ = fm['L'] - fm['R']; u_[2] = 0.0; w_ = float(np.linalg.norm(u_))
    if w_ < 1e-6 or w_ <= STANCE_W:
        return np.zeros(3)
    return -(1 if s_ == 'L' else -1) * u_ / w_ * (w_ - STANCE_W) / 2


def plant_foot(s_, c):
    """the foot set down: the ankle brought to its height at rest, below where it is (drawn in), then the foot laid as at rest"""
    ank0 = ank_ground(s_); A = _wpos('foot.' + s_); dz = float(A[2] - ank0); moved = 0.0; sh_ = stance_shift(s_, c)
    if abs(dz) > 0.003 or np.linalg.norm(sh_) > 0.003:
        H = _wpos('upperleg01.' + s_); K = _wpos('lowerleg01.' + s_)
        a_, b_ = float(np.linalg.norm(K - H)), float(np.linalg.norm(A - K)); At = A - np.array([0.0, 0.0, dz]) + sh_
        d0 = float(np.linalg.norm(A - H)); d1 = min(float(np.linalg.norm(At - H)), a_ + b_ - 1e-4)
        th0 = math.acos(np.clip((a_ * a_ + b_ * b_ - d0 * d0) / (2 * a_ * b_), -1, 1))
        th1 = math.acos(np.clip((a_ * a_ + b_ * b_ - d1 * d1) / (2 * a_ * b_), -1, 1))
        # the knee's hinge, turned so that a turn about it carries the ankle backward (a knee bends one way only): the leg's own bend
        # where it is bent, the body's side to side where it is near straight. (Before, the turn was tried one way and, if the ankle
        # came no nearer, the other; near straight both ways leave it as far, so a knee could be thrown past straight and the foot
        # left up to 17 mm in the ground)
        _, fw_ = _body_axes(); u_ = K - H; v_ = A - K
        n_ = np.cross(u_, v_); nn_ = np.linalg.norm(n_)
        if nn_ < math.sin(math.radians(8.0)) * a_ * b_:
            n_ = _body_axes()[0].copy(); nn_ = float(np.linalg.norm(n_))
        n_ = n_ / nn_
        if float(np.dot(np.cross(n_, v_), fw_)) > 0:
            n_ = -n_
        bend0 = math.atan2(float(np.dot(np.cross(u_, v_), n_)), float(np.dot(u_, v_)))     # + the natural way, - thrown past straight
        dd_ = math.degrees((math.pi - th1) - bend0)
        if abs(dd_) > 1e-3:
            turn_bone('lowerleg01.' + s_, n_, dd_, K)
        for _ in range(4):                                 # the hinge need not be square to the leg: brought to the length wanted
            dn_ = float(np.linalg.norm(_wpos('foot.' + s_) - H))
            if abs(dn_ - d1) < 0.0005:
                break
            thn_ = math.acos(np.clip((a_ * a_ + b_ * b_ - dn_ * dn_) / (2 * a_ * b_), -1, 1))
            turn_bone('lowerleg01.' + s_, n_, math.degrees(thn_ - th1), K)
        A1 = _wpos('foot.' + s_); v1 = A1 - H; v2 = At - H; ax_ = np.cross(v1, v2); na_ = np.linalg.norm(ax_)
        if na_ > 1e-9:
            ang = math.degrees(math.atan2(na_, float(np.dot(v1, v2)))); turn_bone('upperleg01.' + s_, ax_, ang, H)
        moved = float(A[2] - _wpos('foot.' + s_)[2]); miss_ = float(np.linalg.norm(_wpos('foot.' + s_) - At))
        lgm = PLANT_LOG.setdefault((c, s_, 'miss'), [0.0]); lgm[0] = max(lgm[0], miss_)
    # the foot laid as at rest, sole flat (pitch and roll as at rest), only its heading kept as it is now (laid to the rest pitch alone
    # it stayed rolled on its edge, the sole 5 mm into the ground)
    Rr = np.array((MW0 @ rig.data.bones['foot.' + s_].matrix_local).to_3x3().normalized())
    bpy.context.view_layer.update(); Rc = np.array((rig.matrix_world @ PB['foot.' + s_].matrix).to_3x3().normalized())
    dyaw = math.atan2(Rc[1, 1], Rc[0, 1]) - math.atan2(Rr[1, 1], Rr[0, 1])           # the bone's own y: from its head to its tail
    cz, sz = math.cos(dyaw), math.sin(dyaw); Rw = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.0]]) @ Rr
    Rn = Matrix((Rw @ Rc.T).tolist()); ax_, ang_ = Rn.to_quaternion().to_axis_angle(); tilt = math.degrees(ang_)
    if abs(tilt) > 0.05:
        turn_bone('foot.' + s_, ax_, tilt)
    lg = PLANT_LOG.setdefault((c, s_), [0, 0.0, 0.0, 0, 0.0]); lg[0] += 1; lg[1] = max(lg[1], dz); lg[2] = max(lg[2], abs(tilt)); lg[3] += int(dz > 0.003)


def plant_pose(c):
    """both feet set down: where a leg cannot reach the ground (the hip on its side raised, the weight on the other), the body let
    down as far as it must, the knees then bent or opened until each ankle is at its height at rest"""
    drop = 0.0
    for s_ in 'LR':
        H = _wpos('upperleg01.' + s_); K = _wpos('lowerleg01.' + s_); A0_ = _wpos('foot.' + s_); A = A0_ + stance_shift(s_, c)
        reach = 0.995 * (float(np.linalg.norm(K - H)) + float(np.linalg.norm(A0_ - K))); h_ = float(np.hypot(*(A[:2] - H[:2])))
        if h_ < reach:
            drop = max(drop, float(H[2] - ank_ground(s_) - math.sqrt(reach * reach - h_ * h_)))
    if drop > 0.0005:
        bpy.context.view_layer.update(); MWm = rig.matrix_world; MWi = MWm.inverted(); pb = PB['root']
        pb.matrix = MWi @ (Matrix.Translation(Vector((0.0, 0.0, -drop))) @ MWm @ pb.matrix); bpy.context.view_layer.update()
    for s_ in 'LR':
        plant_foot(s_, c)
        lg = PLANT_LOG[(c, s_)]; lg[4] = max(lg[4], drop)
    if os.environ.get('CLOTH_PLANT_DEBUG') == '1' and not PLANT_LOG.get(('dbg', c)):
        PLANT_LOG[('dbg', c)] = 1; Xd = ev_world(fig)
        for s_ in 'LR':
            m_ = (Xd[:, 2] < 0.16) & ((Xd[:, 0] > 0) if s_ == 'L' else (Xd[:, 0] < 0)); m0_ = (_X0[:, 2] < 0.16) & ((_X0[:, 0] > 0) if s_ == 'L' else (_X0[:, 0] < 0))
            log('  PLANTDBG', c, s_, 'ankle at rest', round(float(bh('foot.' + s_)[2]), 4), 'sole at rest', round(float(_X0[m0_, 2].min()), 4),
                'target', round(ank_ground(s_), 4), '| now ankle', round(float(_wpos('foot.' + s_)[2]), 4), 'sole', round(float(Xd[m_, 2].min()), 4),
                'drop', round(drop, 4))


def posture_fix(p, c):
    st = posture_stats(c); apply_pose(p)
    for s_ in 'LR':
        a_ = st['turn'][s_]
        if a_ > 0.5:
            hip = np.array(rig.matrix_world @ PB['upperleg01.' + s_].head); ank = np.array(rig.matrix_world @ PB['foot.' + s_].head)
            t0_ = toe_out(s_); turn_bone('upperleg01.' + s_, ank - hip, a_, hip)
            if toe_out(s_) > t0_:                                   # turned the wrong way: the other way, twice as far
                turn_bone('upperleg01.' + s_, ank - hip, -2 * a_, hip)
    if PLANT and not (NOTE['clips'][c].get('pace') or 0):
        plant_pose(c)
    f0_ = face_line(); want = FACE_T + FACE_K * (f0_ - st['face'])
    for _ in range(2):
        d_ = want - face_line()
        if abs(d_) < 0.3:
            break
        lift_face(d_)
    return read_pose()


ABD = float(os.environ.get('CLOTH_ABD', 3.0))   # robed people hold the arms a little out from the body: room for the cloth beneath
                                                # (5 degrees, on top of the recordings' own, held them stiffly out)
TPOSE = make_tpose(); rest()
N0 = abduct(clip_pose('idle', 1), ABD); rest()
log('poses: keyed bones', len(KEYED))


def plant_report():
    for k__, v_ in sorted(PLANT_LOG.items(), key=lambda kv: str(kv[0])):
        if k__[0] == 'dbg' or len(k__) != 2:
            continue
        c_, s_ = k__; n_, dz_, tl_, k_, dr_ = v_; ms_ = PLANT_LOG.get((c_, s_, 'miss'), [0.0])[0]
        log('  feet set down,', c_, s_, ':', n_, 'poses;', k_, 'moved, most by', round(dz_ * 1000), 'mm (the body let down by up to',
            round(dr_ * 1000), 'mm); laid flat, most turned', round(tl_, 1), 'deg; the ankle off its place by at most', round(ms_ * 1000, 1), 'mm')


plant_report()

# ------------------------------------------------------------------ 2. the body at rest: joints, measures, skin
GN = [g.name for g in fig.vertex_groups if g.name in rig.data.bones and rig.data.bones[g.name].use_deform]


def dense(ob, names):
    idx = {g.index: names.index(g.name) for g in ob.vertex_groups if g.name in names}
    W = np.zeros((len(ob.data.vertices), len(names)), np.float32)
    for v in ob.data.vertices:
        for e in v.groups:
            j = idx.get(e.group)
            if j is not None:
                W[v.index, j] = e.weight
    return W


WF = dense(fig, GN); WF /= np.maximum(WF.sum(1, keepdims=True), 1e-9)
co = ev_world(fig); H = float(co[:, 2].max())
FIG_F = faces_of(fig)
TREE_REST = BVHTree.FromPolygons([tuple(p_) for p_ in co], [tuple(int(i) for i in f) for f in FIG_F])
ARM_COLS = [j for j, n in enumerate(GN) if n.startswith(('upperarm', 'lowerarm', 'wrist', 'finger', 'metacarpal', 'thumb', 'hand', 'palm'))]
ARM_MASK = WF[:, ARM_COLS].sum(1) > 0.5          # points of the arms and hands (by the skeleton's weights)
log('bones that move the skin:', GN)
NECK, HEADB = bh('neck01'), bh('head')
SH = {s: bh('upperarm01.' + s) for s in 'LR'}; EL = {s: bh('lowerarm01.' + s) for s in 'LR'}; WR = {s: bh('wrist.' + s) for s in 'LR'}
Z_HIP = float(bh('root')[2])
AXIS = (HEADB - NECK) / np.linalg.norm(HEADB - NECK)
if 'eye.L' in rig.data.bones and 'eye.R' in rig.data.bones:
    EYE = (bh('eye.L') + bh('eye.R')) / 2
else:
    hd = co[(co[:, 2] > HEADB[2] + 0.03) & (co[:, 2] < HEADB[2] + 0.12) & (np.abs(co[:, 0]) < 0.05)]
    EYE = np.array([0.0, float(hd[:, 1].min()) + 0.025, float(np.median(hd[:, 2]))])
log('joints: neck', NECK.round(3), 'head', HEADB.round(3), 'eye', EYE.round(3), 'shoulders', SH['L'].round(3), SH['R'].round(3),
    'hips z', round(Z_HIP, 3), 'height', round(H, 3), '; bones that move the skin', len(GN))

# which points of the scan are skin (by the colour photographed)
mat0 = fig.data.materials[0]
img0 = [n for n in mat0.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.colorspace_settings.name == 'sRGB'][0].image
small = img0.copy(); small.scale(1024, 1024)
px = np.empty(1024 * 1024 * 4, np.float32); small.pixels.foreach_get(px); px = px.reshape(1024, 1024, 4); bpy.data.images.remove(small)
me = fig.data; nl = len(me.loops); vi = np.empty(nl, np.int64); me.loops.foreach_get('vertex_index', vi)
uv = np.empty(nl * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
vuv = np.zeros((len(me.vertices), 2)); vuv[vi] = uv
iu = np.clip(((vuv[:, 0] % 1.0) * 1024).astype(int), 0, 1023); iv = np.clip(((vuv[:, 1] % 1.0) * 1024).astype(int), 0, 1023)
rgb = np.zeros((len(vuv), 3))
for du_ in (-1, 0, 1):
    for dv_ in (-1, 0, 1):
        rgb += px[np.clip(iv + dv_, 0, 1023), np.clip(iu + du_, 0, 1023), :3]
rgb /= 9.0
mx = rgb.max(1); mn = rgb.min(1); sat = (mx - mn) / np.maximum(mx, 1e-6)
SKIN = (rgb[:, 0] > rgb[:, 1]) & (rgb[:, 1] >= rgb[:, 2] * 0.82) & (sat > 0.13) & (sat < 0.72) & (mx > 0.17)
EF = edges_of(fig)
for it in range(3):
    share = nb_mean(SKIN.astype(float)[:, None], EF)[:, 0]
    SKIN = np.where(share > 0.6, True, np.where(share < 0.4, False, SKIN))
log('skin', int(SKIN.sum()), 'of', len(SKIN), 'points')

# the neckline wanted: high enough to cover whatever is not skin about the neck (a collar, a tie's knot), by angle about the neck
rel = co - NECK; hh = rel @ AXIS; rad_v = rel - hh[:, None] * AXIS[None, :]; rr = np.linalg.norm(rad_v, axis=1)
ang = np.arctan2(rad_v[:, 1], rad_v[:, 0])
NB_ = 24; bins = np.linspace(-math.pi, math.pi, NB_ + 1); neck_line = np.zeros(NB_)
base_line = np.array([0.004 - 0.022 * max(0.0, -math.sin((bins[i] + bins[i + 1]) / 2)) for i in range(NB_)])   # front (-Y) lower
cloth_near = (~SKIN) & (rr < 0.11) & (hh > -0.06) & (hh < 0.09)
for i in range(NB_):
    sel = cloth_near & (ang >= bins[i]) & (ang < bins[i + 1])
    neck_line[i] = max(base_line[i], (hh[sel].max() + 0.010) if sel.any() else -1.0)
neck_line = np.maximum(neck_line, (np.roll(neck_line, 1) + np.roll(neck_line, -1)) / 2 - 0.004)
log('neckline wanted (m above the neck joint, by angle)', neck_line.round(3).tolist())

# ---- the scan's own collar, tie and jacket collar made back into the neck beneath them: the new clothes then rest at the base of
# the neck, as a tunic does, and nothing of the old clothes shows above them. The shape there is smoothed between the skin above
# and the clothes below (which the new clothes cover); its colour is the skin's just above the collar, at each side of the neck
PATCH = os.environ.get('CLOTH_PATCH', '1') == '1'
if PATCH:
    head_w = WF[:, [j for j, n in enumerate(GN) if n.startswith('head')]].sum(1)
    t_ = (ang + math.pi) / (2 * math.pi) * NB_ - 0.5; i0_ = np.floor(t_).astype(int) % NB_; f_ = (t_ - np.floor(t_))[:, None]
    by_ang = lambda tab: tab[i0_] * (1 - f_[:, 0]) + tab[(i0_ + 1) % NB_] * f_[:, 0] if tab.ndim == 1 else tab[i0_] * (1 - f_) + tab[(i0_ + 1) % NB_] * f_
    # the skin's radius and colour just above the collar, by angle about the neck
    sk_r = np.zeros(NB_); sk_col = np.zeros((NB_, 3)); have = np.zeros(NB_, bool)
    for i in range(NB_):
        sel = SKIN & (head_w < 0.9) & (ang >= bins[i]) & (ang < bins[i + 1]) & (hh > neck_line[i] - 0.005) & (hh < neck_line[i] + 0.025) & (rr < 0.12)
        if sel.sum() >= 3:
            sk_r[i] = np.percentile(rr[sel], 60); sk_col[i] = np.median(rgb[sel], axis=0); have[i] = True
    for i in range(NB_):
        if not have[i]:
            near_ = sorted([j for j in range(NB_) if have[j]], key=lambda j: min((i - j) % NB_, (j - i) % NB_))[:2]
            sk_r[i] = np.mean(sk_r[near_]); sk_col[i] = np.mean(sk_col[near_], axis=0)
    r_top = by_ang(sk_r); h_top = by_ang(neck_line - 0.010)
    lat_ = np.abs((co - NECK)[:, 0]); front_ = np.clip(-np.sin(ang), 0.0, 1.0)
    low_ = np.where((front_ > 0.6) & (lat_ < 0.065), -0.075, -0.025)       # lower in front, between the lapels, where the tie was
    region = (~SKIN) & (head_w < 0.5) & (hh < 0.10) & (hh > low_) & ((rr < r_top + 0.035) | ((front_ > 0.6) & (lat_ < 0.065) & (rr < 0.14)))
    # each point of the collar set on the neck beneath: the skin's radius above it, widening a little toward the base of the neck,
    # and meeting the clothes below over the last 2 cm (which the new clothes cover)
    r_new = r_top * (1.0 + 2.2 * np.clip(h_top - hh, 0.0, None))
    w_ = np.clip((hh - low_) / 0.02, 0.0, 1.0)
    r_set = np.where(region, w_ * r_new + (1 - w_) * rr, rr)
    X_ = co.copy(); dirs_ = rad_v / np.maximum(rr, 1e-9)[:, None]
    X_[region] = (NECK + hh[:, None] * AXIS[None, :] + dirs_ * r_set[:, None])[region]
    for _ in range(6):
        X_ = np.where(region[:, None], 0.5 * X_ + 0.5 * nb_mean(X_, EF), X_)
    moved_ = np.linalg.norm(X_ - co, axis=1)
    me_f = fig.data
    me_f.vertices.foreach_set('co', X_.astype(np.float32).ravel())
    if me_f.shape_keys:
        me_f.shape_keys.reference_key.data.foreach_set('co', X_.astype(np.float32).ravel())
    me_f.update()
    # the colour: each point of the made neck takes the skin's colour above it; faces touching it are painted again, blending
    vcol = rgb.copy(); vcol[region] = by_ang(sk_col)[region]
    nmap = [n_ for n_ in mat0.node_tree.nodes if n_.type == 'TEX_IMAGE' and n_.image and n_.image.colorspace_settings.name != 'sRGB']
    imgs = [img0] + ([nmap[0].image] if nmap else [])
    Wi, Hi = img0.size
    PX = np.empty(Wi * Hi * 4, np.float32); img0.pixels.foreach_get(PX); PX = PX.reshape(Hi, Wi, 4)
    if nmap and tuple(nmap[0].image.size) == (Wi, Hi):
        NX = np.empty(Wi * Hi * 4, np.float32); nmap[0].image.pixels.foreach_get(NX); NX = NX.reshape(Hi, Wi, 4)
    else:
        NX = None
    rng_ = np.random.default_rng(7); painted = 0
    for p_ in me_f.polygons:
        vs = list(p_.vertices)
        if not region[vs].any():
            continue
        uvs = np.array([uv[li] for li in p_.loop_indices]) % 1.0 * [Wi, Hi]; cs = vcol[vs]
        for k_ in range(1, len(vs) - 1):
            A, B_, C_ = uvs[0], uvs[k_], uvs[k_ + 1]
            x0, x1 = int(max(0, np.floor(min(A[0], B_[0], C_[0])))), int(min(Wi - 1, np.ceil(max(A[0], B_[0], C_[0]))))
            y0, y1 = int(max(0, np.floor(min(A[1], B_[1], C_[1])))), int(min(Hi - 1, np.ceil(max(A[1], B_[1], C_[1]))))
            if x1 < x0 or y1 < y0 or (x1 - x0) * (y1 - y0) > 40000:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            den = (B_[1] - C_[1]) * (A[0] - C_[0]) + (C_[0] - B_[0]) * (A[1] - C_[1])
            if abs(den) < 1e-9:
                continue
            l1 = ((B_[1] - C_[1]) * (gx - C_[0]) + (C_[0] - B_[0]) * (gy - C_[1])) / den
            l2 = ((C_[1] - A[1]) * (gx - C_[0]) + (A[0] - C_[0]) * (gy - C_[1])) / den
            l3 = 1 - l1 - l2; ins = (l1 >= -0.02) & (l2 >= -0.02) & (l3 >= -0.02)
            if not ins.any():
                continue
            col = l1[..., None] * cs[0] + l2[..., None] * cs[k_] + l3[..., None] * cs[k_ + 1]
            col = col * (1.0 + rng_.normal(0.0, 0.012, col.shape[:2]))[..., None]
            yy, xx = np.nonzero(ins)
            PX[y0 + yy, x0 + xx, :3] = np.clip(col[yy, xx], 0, 1)
            if NX is not None:
                NX[y0 + yy, x0 + xx, :3] = (0.5, 0.5, 1.0)
        painted += 1
    img0.pixels.foreach_set(PX.ravel()); img0.update()
    if NX is not None:
        nmap[0].image.pixels.foreach_set(NX.ravel()); nmap[0].image.update()
    del PX, NX
    rgb = vcol; SKIN = SKIN | region
    co = X_; rel = co - NECK; hh = rel @ AXIS; rad_v = rel - hh[:, None] * AXIS[None, :]; rr = np.linalg.norm(rad_v, axis=1)
    ang = np.arctan2(rad_v[:, 1], rad_v[:, 0])
    TREE_REST = BVHTree.FromPolygons([tuple(p_) for p_ in co], [tuple(int(i) for i in f) for f in FIG_F])
    # the neckline now wanted: a little above where the made neck ends, at the base of the neck
    neck_line = np.array([-0.008 - 0.037 * max(0.0, -math.sin((bins[i] + bins[i + 1]) / 2)) ** 2 for i in range(NB_)])
    log('the skin above the collar: radius by angle', sk_r.round(3).tolist())
    log('the collar made into the neck:', int(region.sum()), 'points, moved by up to', round(float(moved_.max()), 3), 'm (median',
        round(float(np.median(moved_[region])), 3), '); faces painted', painted, '; neckline now', neck_line.round(3).tolist())


def neckline_at(a):
    t = (a + math.pi) / (2 * math.pi) * NB_ - 0.5
    i0 = np.floor(t).astype(int) % NB_; f = t - np.floor(t)
    return neck_line[i0] * (1 - f) + neck_line[(i0 + 1) % NB_] * f


NECK_MASK = WF[:, [j for j, n in enumerate(GN) if n.startswith(('neck', 'head'))]].sum(1) > 0.3


def neck_radius(h_, pct=92):
    sel = (np.abs(hh - h_) < 0.008) & (rr < 0.10) & NECK_MASK
    return float(np.percentile(rr[sel], pct)) if sel.sum() > 8 else 0.065


def neck_r(a_, h_):
    """the neck's own outline: how far out from the neck's axis its surface is at this angle and height, found by looking out
    from the axis (the axis is the bone's, which lies toward the back of the neck, so the outline is far from round about it)"""
    o_ = Vector(NECK + AXIS * h_); d_ = Vector((math.cos(a_), math.sin(a_), 0.0))
    hit = TREE_REST.ray_cast(o_, d_, 0.2)
    return float(hit[3]) if hit[0] is not None else neck_radius(h_)


def ring_point(a_, neck_up, gap):
    ht = float(neckline_at(np.array([math.atan2(math.sin(a_), math.cos(a_))]))[0]) + neck_up
    return NECK + AXIS * ht + np.array([math.cos(a_), math.sin(a_), 0.0]) * (neck_r(a_, ht) + gap)


def ring_mean(neck_up, gap):
    P_ = np.array([ring_point(a, neck_up, gap) for a in np.linspace(-math.pi, math.pi, 72, endpoint=False)])
    return float(np.sum(np.linalg.norm(np.roll(P_, -1, 0) - P_, axis=1)) / (2 * math.pi))


CUFF = {}
for s in 'LR':
    d = (WR[s] - EL[s]) / np.linalg.norm(WR[s] - EL[s]); t = (co - WR[s]) @ d
    perp = np.linalg.norm((co - WR[s]) - t[:, None] * d[None, :], axis=1)
    sel = (~SKIN) & ARM_MASK & (perp < 0.07) & (t > -0.12) & (t < 0.025)
    CUFF[s] = float(t[sel].max()) if sel.any() else -0.03
log('cuffs (m beyond the wrist joint)', {s: round(v, 3) for s, v in CUFF.items()})


def limb_section(a, b, at_len, pct=80):
    """the limb's cross-section at at_len along a to b: its centre (the middle of the scanned surface there, which the bone need not
    pass through) and its radius about that centre"""
    d = (b - a); d = d / np.linalg.norm(d); p0 = a + d * at_len
    rel_ = co - p0; along = rel_ @ d; flat_ = rel_ - along[:, None] * d; perp_ = np.linalg.norm(flat_, axis=1)
    sel_ = (np.abs(along) < 0.015) & (perp_ < 0.12) & ARM_MASK
    if sel_.sum() < 6:
        return p0, 0.045
    c_ = flat_[sel_].mean(0)
    for _ in range(3):              # the middle of the outline, not of the points (they crowd where the scan is finer)
        dd = np.linalg.norm(flat_[sel_] - c_, axis=1); c_ = c_ + ((flat_[sel_] - c_) * (1.0 - np.median(dd) / np.maximum(dd, 1e-6))[:, None]).mean(0) * 0.5
    return p0 + c_, float(np.percentile(np.linalg.norm(flat_[sel_] - c_, axis=1), pct))


def limb_radius(a, b, at_len, pct=80):
    return limb_section(a, b, at_len, pct)[1]


# the torso's girth, height by height (the arms left out)
arm_pts = ARM_MASK


def ell_per(a, b):
    return math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))


GIRTH = []
for z0 in np.arange(0.45 * H, float(SH['L'][2]) - 0.10, 0.03):
    q = co[(co[:, 2] > z0) & (co[:, 2] < z0 + 0.03) & ~arm_pts]
    if len(q) > 20:
        GIRTH.append((float(z0), ell_per((q[:, 0].max() - q[:, 0].min()) / 2, (q[:, 1].max() - q[:, 1].min()) / 2)))
PER_MAX = max(g for _, g in GIRTH)
log('girth by height', [(round(z_, 2), round(g_, 3)) for z_, g_ in GIRTH[::3]], '; most', round(PER_MAX, 3), 'm')

# ------------------------------------------------------------------ 3. the body as a closed solid that moves with the skeleton (the collider)
kd_rest = kdtree.KDTree(len(co))
for i, p in enumerate(co):
    kd_rest.insert(Vector(p), i)
kd_rest.balance()


def carry(Pts, kd, k=6):
    out = np.zeros((len(Pts), len(GN)), np.float32); dist = np.zeros(len(Pts))
    for i, p in enumerate(Pts):
        near = kd.find_n(Vector(p), k); js = [j for _, j, _ in near]; ds = np.array([d_ for _, _, d_ in near])
        w = 1.0 / np.maximum(ds, 3e-3) ** 2; out[i] = (WF[js] * w[:, None]).sum(0) / w.sum(); dist[i] = ds.min()
    return out, dist


def top4(Wg):
    Wg = Wg.copy(); idx = np.argsort(Wg, axis=1)[:, :-4]
    np.put_along_axis(Wg, idx, 0.0, axis=1)
    Wg /= np.maximum(Wg.sum(1, keepdims=True), 1e-9); return Wg


def give_weights(ob, Wg):
    for g in list(ob.vertex_groups):
        if g.name in GN:
            ob.vertex_groups.remove(g)
    for j, n in enumerate(GN):
        idx = np.nonzero(Wg[:, j] > 1e-4)[0]
        if len(idx) == 0:
            continue
        vg = ob.vertex_groups.new(name=n)
        for i in idx:
            vg.add([int(i)], float(Wg[i, j]), 'REPLACE')


def attach(ob):
    ob.parent = rig; ob.matrix_parent_inverse = Matrix.Identity(4); ob.matrix_world = Matrix.Identity(4)
    m = ob.modifiers.new('Armature', 'ARMATURE'); m.object = rig
    while ob.modifiers[0] != m:
        ob.modifiers.move(list(ob.modifiers).index(m), 0)


def make_collider(ob, thick=0.004, single=False, dist=1.0):
    """single: a closed body whose outside is known; cloth that gets inside is pushed back out along the body's normals"""
    if not any(m.type == 'COLLISION' for m in ob.modifiers):
        ob.modifiers.new('Collision', 'COLLISION')
    ob.collision.thickness_outer = thick * dist; ob.collision.thickness_inner = 0.003; ob.collision.cloth_friction = KN['FRIC']; ob.collision.damping = 0.1
    if single:
        ob.collision.use_culling = True; ob.collision.use_normal = True


solid = dup(fig, 'collider')
bm = bmesh.new(); bm.from_mesh(solid.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005); bm.to_mesh(solid.data); bm.free()
rm = solid.modifiers.new('rm', 'REMESH'); rm.mode = 'VOXEL'; rm.voxel_size = 0.011; rm.adaptivity = 0.0; apply_mod(solid, rm); keep_largest(solid)
SOLID_REST = co_of(solid)
Ws, ds_ = carry(SOLID_REST, kd_rest, 4); give_weights(solid, top4(Ws)); attach(solid)
# the body under the scan's own clothes: the scan wears a jacket and trousers, so the collider is drawn in along its normals by about
# their thickness over the torso and arms (and less over the legs), never at the head, neck, hands or feet, where skin and shoes show
SHRINK = float(os.environ.get('CLOTH_SHRINK', 0.018)); SHRINK_LEG = 0.005


def wsum(Wm, pre):
    return Wm[:, [j for j, n in enumerate(GN) if n.startswith(pre)]].sum(1)


amt = SHRINK * wsum(Ws, ('spine', 'pelvis', 'clavicle', 'shoulder', 'upperarm', 'lowerarm')) + SHRINK_LEG * wsum(Ws, ('upperleg', 'lowerleg'))
for s_ in 'LR':
    amt *= np.clip((np.linalg.norm(SOLID_REST - WR[s_], axis=1) - 0.05) / 0.06, 0.0, 1.0)
amt *= np.clip((NECK[2] + 0.005 - SOLID_REST[:, 2]) / 0.04, 0.0, 1.0) * (SOLID_REST[:, 2] > NECK[2] - 0.3) + (SOLID_REST[:, 2] <= NECK[2] - 0.3)
E_s = edges_of(solid)
for _ in range(12):
    amt = 0.5 * amt + 0.5 * nb_mean(amt[:, None], E_s)[:, 0]
solid.data.update(); Nrm = np.array([v.normal[:] for v in solid.data.vertices])
top_ = np.argsort(SOLID_REST[:, 2])[-60:]; out_sign = 1.0 if Nrm[top_, 2].mean() > 0 else -1.0
Nrm *= out_sign
solid_in = dup(solid, 'collider_in'); set_basis(solid_in, SOLID_REST - Nrm * amt[:, None]); give_weights(solid_in, top4(Ws)); attach(solid_in)
solid_in.hide_render = True
log('collider drawn in under the scan\'s jacket and trousers by up to', round(float(amt.max()), 4), 'm (median over the torso',
    round(float(np.median(amt[amt > 0.006])), 4) if (amt > 0.006).any() else 0, ')')
make_collider(solid, 0.005)
make_collider(solid_in, 0.005, single=os.environ.get('CLOTH_SINGLE', '0') == '1', dist=KN['DIST'])
solid.hide_render = True
log('collider', len(solid.data.vertices), 'points')
SOLID_F = faces_of(solid)


def arm_gaps(pose, label):
    """how close each arm comes to the body in a pose: the least distance from its upper arm and forearm to any point not of the arms"""
    apply_pose(pose); X_ = ev_world(fig); rest()
    apply_pose(pose); SHp = {s_: np.array(rig.matrix_world @ PB['upperarm01.' + s_].head) for s_ in 'LR'}; rest()
    far_sh = (np.linalg.norm(X_ - SHp['L'], axis=1) > 0.12) & (np.linalg.norm(X_ - SHp['R'], axis=1) > 0.12)
    tor = X_[(~ARM_MASK) & far_sh]; kd = kdtree.KDTree(len(tor))
    for i, q in enumerate(tor):
        kd.insert(Vector(q), i)
    kd.balance()
    out = {}
    for part, names in (('upper arm', ('upperarm',)), ('forearm', ('lowerarm',))):
        cols = [j for j, n in enumerate(GN) if n.startswith(names)]
        for s_ in 'LR':
            sel = (WF[:, cols].sum(1) > 0.5) & np.array([(X_[i, 0] > NECK[0]) == (s_ == 'L') for i in range(len(X_))]) & far_sh
            d_ = np.array([kd.find(Vector(q))[2] for q in X_[sel]])
            out[part + ' ' + s_] = [round(float(np.percentile(d_, q_)), 3) for q_ in (0, 5, 25)] if len(d_) else None
    log('gaps from arm to body in', label, ':', out)


arm_gaps(N0, 'the standing pose' + (' (arms out by %g degrees)' % ABD if ABD else ''))


def skin_mats():
    bpy.context.view_layer.update()
    return np.stack([np.array(PB[n].matrix @ rig.data.bones[n].matrix_local.inverted()) for n in GN])


def unskin(Xa, Wg, S):
    M = np.einsum('vg,gab->vab', Wg, S); Mi = np.linalg.inv(M)
    return np.einsum('vab,vb->va', Mi, np.c_[Xa, np.ones(len(Xa))])[:, :3]


def posed_body_tree():
    """the scan as it stands now (kd-tree of its points), for carrying weights in this pose"""
    Pp = ev_world(fig); kd = kdtree.KDTree(len(Pp))
    for i, p in enumerate(Pp):
        kd.insert(Vector(p), i)
    kd.balance(); return kd, Pp


HIPW = WF[(np.abs(co[:, 0] - float(bh('root')[0])) < 0.07) & (np.abs(co[:, 2] - Z_HIP) < 0.04)].mean(0); HIPW /= HIPW.sum()


def skirt_rule(Pts, Wg, low=0.04):
    """a skirt hangs from both thighs and the hips, never from one shin (it swings as cloth does, not parting into trouser legs)"""
    col = {n: j for j, n in enumerate(GN)}
    legcols = [j for n, j in col.items() if n.startswith(('upperleg', 'lowerleg', 'foot', 'toe'))]
    legw = Wg[:, legcols].sum(1); Zh = Z_HIP
    sel = (legw > 0.30) & (Pts[:, 2] > low) & (Pts[:, 2] < Zh)
    u_ = np.clip((Zh - Pts[:, 2]) / (Zh - low), 0, 1); a_ = (0.15 + 0.55 * u_)[sel]
    sd = 0.5 + 0.42 * np.tanh((Pts[sel, 0] - float(bh('root')[0])) / 0.07)
    new = (1 - a_)[:, None] * HIPW[None, :].astype(np.float32)
    new[:, col['upperleg01.L']] += a_ * sd; new[:, col['upperleg01.R']] += a_ * (1 - sd)
    Wg = Wg.copy(); Wg[sel] = new; return Wg, int(sel.sum())


def weights_for(ob, Pts, kd, skirt=False):
    Wg, dist = carry(Pts, kd); E = edges_of(ob)
    for it in range(12):
        mean = nb_mean(Wg, E); lam = np.clip(0.3 + dist / 0.05, 0.3, 0.85)[:, None]; Wg = Wg * (1 - lam) + mean * lam
    nsk = 0
    if skirt:
        Wg, nsk = skirt_rule(Pts, Wg)
        for it in range(4):
            Wg = Wg * 0.5 + nb_mean(Wg, E) * 0.5
    return top4(Wg), nsk


# ------------------------------------------------------------------ 4. cloth
def collection_of(name, obs):
    c = bpy.data.collections.new('col_' + name); sc.collection.children.link(c)
    for o in obs:
        c.objects.link(o)
    return c


def cloth_mod(ob, frames, kind, colliders, pin=None, sew=False, rest_key='flat', gravity=1.0, self_col=True, quality=8, dist=1.0, air=1.0):
    mass, tens, shear, bend = KINDS[kind]; mass *= KN['MASS']; tens *= KN['TENS']; shear *= KN['TENS']; bend *= BEND
    m = ob.modifiers.new('Cloth', 'CLOTH'); s = m.settings
    s.quality = quality; s.mass = mass; s.air_damping = air
    s.tension_stiffness = tens; s.compression_stiffness = tens; s.shear_stiffness = shear
    if 'bend' in ob.vertex_groups:           # seams carry no fold of their own: no stiffness against bending along them
        s.vertex_group_bending = 'bend'; s.bending_stiffness = 0.005; s.bending_stiffness_max = bend
    else:
        s.bending_stiffness = bend; s.bending_stiffness_max = bend
    if 'bend' in ob.vertex_groups and ob.get('bend_k'):       # a hem stiffer than the cloth: the group's weight 1/bend_k on the cloth
        s.bending_stiffness = 0.005; s.bending_stiffness_max = bend * float(ob['bend_k'])     # (stiffness: the least, and the weight of the max)
    s.tension_damping = 5; s.compression_damping = 5; s.shear_damping = 5; s.bending_damping = 0.5
    s.use_sewing_springs = sew
    if sew:
        s.sewing_force_max = 3.0
    if pin and pin in ob.vertex_groups:
        s.vertex_group_mass = pin; s.pin_stiffness = 1.0
    if rest_key and ob.data.shape_keys and rest_key in ob.data.shape_keys.key_blocks:
        s.rest_shape_key = ob.data.shape_keys.key_blocks[rest_key]
    s.effector_weights.gravity = gravity
    cs = m.collision_settings; cs.collision_quality = 3; cs.distance_min = 0.005 * dist
    cs.use_self_collision = self_col; cs.self_distance_min = 0.0035 * dist; cs.self_friction = KN['FRIC']
    cs.collection = collection_of(ob.name, colliders)
    m.point_cache.frame_start = 1; m.point_cache.frame_end = max(frames, 2)
    return m


def drop_cloth(ob):
    for m in [m for m in ob.modifiers if m.type == 'CLOTH']:
        ob.modifiers.remove(m)


TRACE = {}


def save_trace():
    if TRACE:
        np.savez_compressed(os.path.join(OUT, 'trace_%s.npz' % WHO), **{k.replace('|', '__').replace(' ', '_').replace(',', ''): np.stack([x for _, x in v]) for k, v in TRACE.items()},
                            **{'frames__' + k.replace('|', '__').replace(' ', '_').replace(',', ''): np.array([f for f, _ in v]) for k, v in TRACE.items()})


def play(frames, label, watch=(), every=15, fall=0.3):
    """runs the simulation frame by frame; every few frames says how far each watched cloth is stretched beyond its cut and how
    low it hangs, and stops if one has fallen or flown away"""
    sc.frame_start = 1; sc.frame_end = frames; t0 = time.time(); low0 = {}
    for f in range(1, frames + 1):
        sc.frame_set(f)
        if f == 1:
            low0 = {o.name: float(ev_world(o)[:, 2].min()) for o in watch}
        if watch and (f % every == 0 or f == frames or (f == 1 and os.environ.get('CLOTH_TRACE'))):
            notes = []
            for o in watch:
                X = ev_world(o); far = float(np.linalg.norm(X[:, :2], axis=1).max())
                l0_ = low0.get(o.name, 0.0)       # a hem cut long starts below the floor while sewn: then only a fall from there counts
                if far > 2.5 or X[:, 2].min() < (l0_ - fall if l0_ < 0.03 else max(l0_ - fall, -0.02)):    # a hem at the ankle may touch the ground
                    if os.environ.get('CLOTH_TRACE'):
                        TRACE.setdefault(label + '|' + o.name, []).append((f, np.concatenate([X, np.zeros((len(X), 1))], 1))); save_trace()
                    raise SystemExit('CLOTH: %s flew apart at frame %d (a point %.2f m out, lowest %.2f m)' % (label, f, far, X[:, 2].min()))
                st = stretch_report(o, X) if o.data.shape_keys and 'flat' in o.data.shape_keys.key_blocks else None
                notes.append('%s z %.2f..%.2f stretch99 %s most %s' % (o.name, X[:, 2].min(), X[:, 2].max(), st and st[2], st and st[3]))
                if os.environ.get('CLOTH_TRACE'):
                    Sb = ev_world(solid); tb = BVHTree.FromPolygons([tuple(q) for q in Sb], [tuple(int(i) for i in q) for q in SOLID_F])
                    sd = np.empty(len(X))
                    for k_, q in enumerate(X):
                        loc, nrm, _, dd = tb.find_nearest(Vector(q))
                        sd[k_] = float(np.dot(q - np.array(loc), np.array(nrm))) if loc is not None else 9.0
                    TRACE.setdefault(label + '|' + o.name, []).append((f, np.concatenate([X, sd[:, None]], 1)))
            log('     frame', f, '; '.join(notes))
    log('  ', label, frames, 'frames in', round(time.time() - t0), 's')


def stretch_report(ob, X, rest_key='flat'):
    E = edges_of(ob); R = np.array([d.co[:] for d in ob.data.shape_keys.key_blocks[rest_key].data])
    l0 = np.linalg.norm(R[E[:, 0]] - R[E[:, 1]], axis=1); l1 = np.linalg.norm(X[E[:, 0]] - X[E[:, 1]], axis=1)
    r = l1 / np.maximum(l0, 1e-6); return [round(float(np.percentile(r, 1)), 3), round(float(np.median(r)), 3),
                                          round(float(np.percentile(r, 99)), 3), round(float(r.max()), 3)]


# ------------------------------------------------------------------ 5. a T-tunic: the pattern, and its first placement (arms level)
def half_ell(a, b):
    return math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b))) / 2


def neck_width_for(ring_r, df, db, ease_=1.04):
    target = 2 * math.pi * ring_r * ease_; lo, hi = 0.02, 0.35
    for _ in range(60):
        a = (lo + hi) / 2
        if half_ell(a, df) + half_ell(a, db) < target:
            lo = a
        else:
            hi = a
    return 2 * a


def half_w(info, v):
    """half the body panel's width at v (m up the cut from the hem): the panel is W wide from the shoulder fold down to the belt's
    row, then widens evenly to W_hem at the hem (gores, as long tunics were made: fitted above, room for the stride below)"""
    W0 = info['W']; W1 = info.get('W_hem', W0); vf = info.get('v_flare', 0.0)
    v = np.asarray(v, float)
    if vf <= 0 or W1 <= W0:
        return np.full(v.shape, W0 / 2) if v.ndim else W0 / 2
    return (W0 + (W1 - W0) * np.clip((vf - v) / vf, 0.0, 1.0)) / 2


def t_tunic(name, W, z_hem, sleeve_len, sw0, sw1, neck_w, df, db, res, top, y_front, y_back, slit=False, W_hem=None, v_flare=0.0):
    """front and back alike: a body W wide from the hem to the shoulder fold (top), and a sleeve each side sw0 wide at its root
    narrowing to sw1 at its end (each half the sleeve's girth); an opening for the head neck_w wide, df deep in front, db behind.
    Laid flat before and behind the body (y_front, y_back), the sleeves hanging from the fold's height over the level arms.
    Returns the object (loose edges join the seams), its seam pairs and its measures"""
    m = max(5, int(round(sw0 / res))); dv = sw0 / m
    nv = int(round((top - z_hem) / dv)); L = nv * dv; z_hem = top - L
    W_hem = W if W_hem is None else max(W, W_hem)
    nb = max(8, int(round(W_hem / res))); du = W / nb
    inf_ = dict(W=W, W_hem=W_hem, v_flare=v_flare)
    ns = max(2, int(round(sleeve_len / res))); ds = sleeve_len / ns
    sw = lambda s_: sw0 + (sw1 - sw0) * (s_ / sleeve_len)

    def in_neck(u_, v_, p_):
        if slit:
            return False
        return (u_ / (neck_w / 2)) ** 2 + ((L - v_) / (df if p_ == 0 else db)) ** 2 < 1.0
    flat, init, key = [], [], {}

    def add(k_, f_, i_):
        key[k_] = len(flat); flat.append(f_); init.append(i_)
    for p_ in (0, 1):
        yp = y_front if p_ == 0 else y_back
        for j in range(nv + 1):
            v_ = j * dv; hw_ = float(half_w(inf_, v_))
            for i in range(nb + 1):
                u_ = -hw_ + i * (2 * hw_ / nb)
                if not in_neck(u_, v_, p_):
                    add(('b', p_, i, j), (u_, 0.0, v_), (u_, yp, z_hem + v_))
        for side, sg in (('R', -1.0), ('L', 1.0)):
            for k in range(1, ns + 1):
                s_ = k * ds; w_ = sw(s_)
                for r in range(m + 1):
                    q = r * w_ / m
                    add(('s', p_, side, k, r), (sg * (W / 2 + s_), 0.0, L - q), (sg * (W / 2 + s_), yp, top - q))
    F = []
    for p_ in (0, 1):
        for j in range(nv):
            for i in range(nb):
                ks = [('b', p_, i, j), ('b', p_, i + 1, j), ('b', p_, i + 1, j + 1), ('b', p_, i, j + 1)]
                if all(k_ in key for k_ in ks):
                    F.append([key[k_] for k_ in ks])
        for side in ('R', 'L'):
            i_root = 0 if side == 'R' else nb
            sk = lambda k, r: ('b', p_, i_root, nv - r) if k == 0 else ('s', p_, side, k, r)
            for k in range(ns):
                for r in range(m):
                    F.append([key[sk(k, r)], key[sk(k + 1, r)], key[sk(k + 1, r + 1)], key[sk(k, r + 1)]])
    pairs = []
    for i_root in (0, nb):
        for j in range(0, nv - m + 1):
            pairs.append((key[('b', 0, i_root, j)], key[('b', 1, i_root, j)]))
    for side in ('R', 'L'):
        for k in range(1, ns + 1):
            pairs.append((key[('s', 0, side, k, m)], key[('s', 1, side, k, m)]))
            pairs.append((key[('s', 0, side, k, 0)], key[('s', 1, side, k, 0)]))
    for i in range(nb + 1):
        if slit and abs(-W / 2 + i * du) < neck_w / 2 - 1e-6:
            continue                                          # the slit for the head: the fold left open here
        if ('b', 0, i, nv) in key and ('b', 1, i, nv) in key:
            pairs.append((key[('b', 0, i, nv)], key[('b', 1, i, nv)]))
    panel = np.array([0 if k_[1] == 0 else 1 for k_ in sorted(key, key=key.get)])
    ob = new_obj(name + '_cut', init, F, edges=pairs); ob['panel'] = [int(x_) for x_ in panel]
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table(); bm.normal_update()
    for f in [f for f in bm.faces if (f.normal.y > 0) == (panel[f.verts[0].index] == 0)]:
        f.normal_flip()
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    ob.shape_key_add(name='Basis'); kf = ob.shape_key_add(name='flat', from_mix=False)
    kf.data.foreach_set('co', np.asarray(flat, np.float32).ravel())
    me_ = ob.data; uvl = me_.uv_layers.new(name='UVMap'); vi_ = np.empty(len(me_.loops), np.int64); me_.loops.foreach_get('vertex_index', vi_)
    fl = np.asarray(flat)
    uvl.data.foreach_set('uv', np.stack([fl[vi_, 0], fl[vi_, 2]], 1).astype(np.float32).ravel())
    info = dict(W=W, W_hem=round(W_hem, 4), v_flare=round(v_flare, 4), L=L, dv=dv, z_hem=z_hem, top=top, sw0=sw0, sw1=sw1, sleeve_len=sleeve_len, neck_w=neck_w, df=df, db=db,
                points=len(flat), seams=len(pairs), loose=int(sum(e.is_loose for e in ob.data.edges)))
    log('  pattern', name, r3(info))
    return ob, pairs, info


def weld(ob, pairs, X, name):
    """the seams made one: each pair of points becomes one, half way between; the cut pattern kept as the rest shape ('flat');
    no stiffness against bending along a seam (the 'bend' group), as the rest shape there is folded flat"""
    n = len(X); rep = np.arange(n)
    for a, b in pairs:
        rep[b] = a
    keep = np.nonzero(rep == np.arange(n))[0]; newi = -np.ones(n, np.int64); newi[keep] = np.arange(len(keep))
    X = X.copy()
    for a, b in pairs:
        X[a] = (X[a] + X[b]) / 2
    flat = np.array([d.co[:] for d in ob.data.shape_keys.key_blocks['flat'].data])
    F = np.array([[int(newi[rep[i]]) for i in p_.vertices] for p_ in ob.data.polygons], np.int64)
    me_ = ob.data; uvd = np.empty(len(me_.loops) * 2, np.float32); me_.uv_layers[0].data.foreach_get('uv', uvd)
    seams = np.array(sorted(set(int(newi[a]) for a, b in pairs)), np.int64)
    panel = np.array(ob['panel'])[keep]
    bpy.data.objects.remove(ob, do_unlink=True)
    return build_garment(name, X[keep], F, flat[keep], uvd.reshape(-1, 2), seams, panel)


def build_garment(name, X, F, flat, uvd, seams, panel):
    """panel: 0 for the front piece, 1 for the back (a seam's point counts as the front's)"""
    nob = new_obj(name, X, F); nob['panel'] = [int(x_) for x_ in panel]
    nob.shape_key_add(name='Basis'); kf = nob.shape_key_add(name='flat', from_mix=False)
    kf.data.foreach_set('co', np.asarray(flat, np.float32).ravel())
    ul = nob.data.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv', np.asarray(uvd, np.float32).ravel())
    bg = nob.vertex_groups.new(name='bend'); bg.add(list(range(len(X))), 1.0, 'REPLACE'); bg.add([int(i) for i in seams], 0.0, 'REPLACE')
    nob['seams'] = [int(i) for i in seams]
    return nob


# ------------------------------------------------------------------ 6. the garments for this person
rest(); apply_pose(TPOSE)
XT = ev_world(fig)


def hull_perimeter(P2):
    P2 = P2[np.lexsort((P2[:, 1], P2[:, 0]))]
    cross_ = lambda o_, a_, b_: (a_[0] - o_[0]) * (b_[1] - o_[1]) - (a_[1] - o_[1]) * (b_[0] - o_[0])
    lo_, hi_ = [], []
    for p_ in P2:
        while len(lo_) >= 2 and cross_(lo_[-2], lo_[-1], p_) <= 0:
            lo_.pop()
        lo_.append(p_)
    for p_ in P2[::-1]:
        while len(hi_) >= 2 and cross_(hi_[-2], hi_[-1], p_) <= 0:
            hi_.pop()
        hi_.append(p_)
    h_ = np.array(lo_[:-1] + hi_[:-1])
    return float(np.sum(np.linalg.norm(np.roll(h_, -1, 0) - h_, axis=1))) if len(h_) >= 3 else 0.0


def hand_girth():
    """the girth a sleeve must have to pass over the hand as it lies with the arms level: the taut line round the hand, thumb and all,
    at its widest"""
    out = {}
    for s_ in 'LR':
        w_ = np.array(rig.matrix_world @ PB['wrist.' + s_].head); e_ = np.array(rig.matrix_world @ PB['lowerarm01.' + s_].head)
        d_ = (w_ - e_) / np.linalg.norm(w_ - e_); t_ = (XT - w_) @ d_
        sel = (np.sign(XT[:, 0]) == np.sign(w_[0])) & (t_ > 0.0) & (t_ < 0.21) & (np.linalg.norm((XT - w_) - t_[:, None] * d_, axis=1) < 0.13)
        e1 = np.cross(d_, [0, 0, 1.0]); e1 /= np.linalg.norm(e1); e2 = np.cross(d_, e1); best = 0.0
        for t0 in np.arange(0.0, 0.20, 0.01):
            s2 = sel & (t_ >= t0) & (t_ < t0 + 0.015)
            if s2.sum() >= 6:
                best = max(best, hull_perimeter(np.stack([(XT[s2] - w_) @ e1, (XT[s2] - w_) @ e2], 1)))
        out[s_] = round(best, 3)
    return out


HAND_G = hand_girth()
log('the hands, round at their widest (thumb and all), with the arms level:', HAND_G)
Z_ARM_T = float((SH['L'][2] + SH['R'][2]) / 2)
trap = XT[(np.abs(XT[:, 0]) > 0.075) & (np.abs(XT[:, 0]) < 0.16) & (XT[:, 2] < HEADB[2] - 0.01) & (XT[:, 2] > NECK[2] - 0.15)
          & (np.abs(XT[:, 1] - NECK[1]) < 0.07)]
Z_TRAP = float(np.percentile(trap[:, 2], 97)) if len(trap) > 10 else float(NECK[2] + 0.03)
SHX = float((abs(SH['L'][0]) + abs(SH['R'][0])) / 2)
ARM_LEN = {'elbow': float(np.mean([np.linalg.norm(EL[s] - SH[s]) for s in 'LR'])),
           'wrist': float(np.mean([np.linalg.norm(WR[s] - SH[s]) for s in 'LR']))}
R_WRIST = float(np.mean([limb_radius(EL[s], WR[s], np.linalg.norm(WR[s] - EL[s]) + CUFF[s] + 0.018, 90) for s in 'LR']))
R_ELBOW = float(np.mean([limb_radius(SH[s], EL[s], np.linalg.norm(EL[s] - SH[s])) for s in 'LR']))
for s in 'LR':
    _c, _r = limb_section(EL[s], WR[s], 0.5 * np.linalg.norm(WR[s] - EL[s]), 90)
    log('forearm', s, 'half way: radius', round(_r, 3), '; middle off the bone by', round(float(np.linalg.norm(_c - (EL[s] + WR[s]) / 2)), 3))
    _c, _r = limb_section(SH[s], EL[s], 0.12, 90); log('upper arm', s, 'at 12 cm: radius', round(_r, 3), '; middle off the bone by', round(float(np.linalg.norm(_c - (SH[s] + (EL[s] - SH[s]) / np.linalg.norm(EL[s] - SH[s]) * 0.12))), 3))
log('neck girth at the collar', round(2 * math.pi * ring_mean(0.0, 0.0), 3), 'm;', 'arms level at', round(Z_ARM_T, 3), '; shoulders top', round(Z_TRAP, 3), '; arm', r3(ARM_LEN), '; wrist r', round(R_WRIST, 3),
    '; elbow r', round(R_ELBOW, 3))


def panel_planes(z0, z1, xlim, pad):
    q = XT[(XT[:, 2] > z0) & (XT[:, 2] < z1) & (np.abs(XT[:, 0]) < xlim)]
    return float(q[:, 1].min()) - pad, float(q[:, 1].max()) + pad


def root_girth(W):
    """the arm's girth where a sleeve of a body W wide begins (out along the upper arm from the shoulder joint)"""
    return float(np.mean([2 * math.pi * limb_radius(SH[s], EL[s], max(0.03, W / 2 - SHX), 90) for s in 'LR']))


def neck_cut(neck_up, gap):
    """the opening's depth in front and behind (from how high the neckline must sit there) and its width (from its girth)"""
    if SLIT:
        nw_ = math.pi * ring_mean(neck_up, gap) * 1.04
        log('    the opening a slit', round(nw_, 3), 'm long (the neck there', round(2 * math.pi * ring_mean(neck_up, gap), 3), 'm round)')
        return nw_, 0.0, 0.0
    # the opening dips in front (and behind) by as much as the neckline it is drawn onto dips there below its sides
    h_ = lambda a_: float(NECK[2] + AXIS[2] * (float(neckline_at(np.array([a_]))[0]) + neck_up))
    sides = max(h_(0.0), h_(math.pi), h_(0.35), h_(math.pi - 0.35), h_(-0.35), h_(-math.pi + 0.35))
    df = float(np.clip(sides - h_(-math.pi / 2) + 0.012, 0.015, 0.09)); db = float(np.clip(sides - h_(math.pi / 2) + 0.008, 0.01, 0.05))
    log('    neckline heights: front', round(h_(-math.pi / 2), 3), 'back', round(h_(math.pi / 2), 3), 'sides', round(sides, 3), '; opening dips', round(df, 3), 'in front,',
        round(db, 3), 'behind')
    return neck_width_for(ring_mean(neck_up, gap), df, db), df, db


def hull_path(pts):
    """the length of the taut line over a profile (z, out): the upper hull of the points, as cloth bridges hollows"""
    pts = pts[np.argsort(pts[:, 0])]; hull = []
    for p_ in pts:
        while len(hull) >= 2 and ((hull[-1][0] - hull[-2][0]) * (p_[1] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (p_[0] - hull[-2][0])) >= 0:
            hull.pop()
        hull.append(p_)
    hull = np.array(hull)
    return float(np.sum(np.linalg.norm(np.diff(hull, axis=0), axis=1)))


FACE_ARM = np.array([ARM_MASK[list(f)].mean() > 0.5 for f in FIG_F])


def surface_out(z_, x_, sg):
    """where the body's surface is met coming in from the front (sg -1) or the back (sg +1) at this height, past any arm or hand"""
    o_ = Vector((x_, float(NECK[1]) + sg * 1.0, z_)); d_ = Vector((0.0, -sg, 0.0))
    for _ in range(6):
        hit = TREE_REST.ray_cast(o_, d_, 2.0)
        if hit[0] is None:
            return None
        if not FACE_ARM[hit[2]]:
            return float(hit[0][1])
        o_ = hit[0] + d_ * 0.002
    return None


def neck_paths(z_b, neck_up, neck_gap, belt_gap):
    """how far the cloth must reach, over the chest in front and over the back behind, from the belt up to the neckline"""
    out = []
    for a, sg in ((-math.pi / 2, -1.0), (math.pi / 2, 1.0)):
        pn = ring_point(a, neck_up, neck_gap)
        prof = []
        for h_ in np.arange(z_b, pn[2], 0.01):
            ys_ = [surface_out(float(h_), float(NECK[0]) + dx_, sg) for dx_ in (-0.02, 0.0, 0.02)]
            ys_ = [y_ for y_ in ys_ if y_ is not None]
            if ys_:
                y_ = min(ys_) if sg < 0 else max(ys_)
                gap_ = belt_gap + (neck_gap - belt_gap) * (h_ - z_b) / max(pn[2] - z_b, 0.01)
                prof.append((h_, sg * y_ + gap_))
        prof.append((pn[2], sg * pn[1]))
        prof = np.array(prof); out.append(hull_path(prof))
        log('    path', 'front' if sg < 0 else 'back', round(out[-1], 3), 'm from the belt at', round(z_b, 3), 'to the neckline at', round(float(pn[2]), 3),
            '; profile (z, out):', [(round(float(a_), 2), round(float(b_), 3)) for a_, b_ in prof[::6]])
    return out


def garment(name, kind, label, W, z_hem, sleeve_to, sw1, neck_up, neck_gap, belt_gap, top_up, pad, cuff, ease_arm, sw0_min=0.0, blouse=0.04,
            W_hem=None, z_flare=None):
    """cut long enough that, belted at the waist with a little cloth drawn up over the belt, it reaches the neckline and still falls
    to its hem (z_hem); the belt's row on the cut is chosen so"""
    sw0 = max(2 * (Z_TRAP + top_up - Z_ARM_T), (root_girth(W) + ease_arm) / 2, sw0_min)
    sleeve_len = max(0.04, sleeve_to - (W / 2 - SHX))
    nw, df, db = neck_cut(neck_up, neck_gap)
    z_belt = Z_HIP + (0.12 if P['sex'] == 'm' else 0.13) * k_h
    pf, pb = neck_paths(z_belt, neck_up, neck_gap, belt_gap)
    top = Z_TRAP + top_up
    L_need = (z_belt - z_hem) + max(df + pf, db + pb) + blouse
    z_cut = min(z_hem, top - L_need)
    yf, yb = panel_planes(z_cut, Z_TRAP + 0.06, max(W, W_hem or W) / 2 + 0.03, pad)
    ob, pairs, info = t_tunic(name, W, z_cut, sleeve_len, sw0, min(sw1, sw0), nw, df, db, RES, top, yf, yb, slit=SLIT,
                              W_hem=W_hem, v_flare=((z_flare if z_flare is not None else z_belt) - z_hem) if W_hem else 0.0)
    info.update(v_belt=round(z_belt - z_hem, 4), z_belt=round(z_belt, 4), path_front=round(pf, 4), path_back=round(pb, 4),
                hem_wanted=round(z_hem, 4))
    return dict(ob=ob, pairs=pairs, kind=kind, label=label, name=name, info=info, neck_up=neck_up, neck_gap=neck_gap, belt_gap=belt_gap,
                cuff=cuff)


SEW = []
DOWN = 0.08          # with the arms hanging, the way from the neck to the wrist over the shoulder's round is this much longer than with them level
if P['sex'] == 'm':
    # fitted above the belt to the body's girth with ease, and widening from the belt to the hem, so the legs have room to stride
    # (cut to the girth all the way down, the hem bound the legs, stretched 1.8 times in the walk; cut 0.90 m wide all the way
    # down, both tunics hung like sacks and swallowed the shoulders)
    W_lin = (PER_MAX + 0.26) / 2; W_wool = W_lin + 0.04
    W_lin_h = max(W_lin, float(os.environ.get('CLOTH_HEM_W', 0.74)) * k_h)        # (0.88 and 0.87 before 23 December: the skirt stood
    W_wool_h = max(W_wool, float(os.environ.get('CLOTH_HEM_W2', 0.80)) * k_h)      # 9 cm off the legs; now 6)
    LIN_HEM = float(os.environ.get('CLOTH_LIN_HEM', 0.03))     # m above the ground: "to the feet" (the cut at -0.045 lay on the ground)
    if P['sleeve'] == 'wrist':
        to_in = ARM_LEN['wrist'] + max(CUFF['L'], CUFF['R']) + 0.025 + DOWN
        sw1_in = max(math.pi * (R_WRIST + 0.012), 0.5 * 1.12 * max(HAND_G.values()))     # the sleeve's end passes over the hand
    else:
        to_in, sw1_in = ARM_LEN['elbow'] + 0.05 + DOWN * 0.6, math.pi * (R_ELBOW + 0.03)
    # (the linen widening only below the wool's hem pushed the wool's side seams open there and bunched its hem: both now widen
    # from the belt, the wool always the wider)
    SEW.append(garment('linen', 'linen', 'linen tunic', W_lin, LIN_HEM * k_h, to_in, sw1_in, 0.0, 0.004, 0.006, 0.035, 0.035,
                       P['sleeve'] == 'wrist', 0.14, W_hem=W_lin_h))
    to_out = ARM_LEN['elbow'] + (0.03 if P['sleeve'] == 'wrist' else -0.04) + DOWN * 0.6
    SEW.append(garment('wool', 'wool', 'woollen tunic', W_wool, (0.30 - 0.05) * k_h, to_out, math.pi * (R_ELBOW + 0.035), -0.014, 0.011, 0.016,
                       0.05, 0.065, False, 0.20, sw0_min=SEW[0]['info']['sw0'] + 0.05, W_hem=W_wool_h))
else:
    # fitted above the belt and widening below it, as the men's
    W_d = (PER_MAX + 0.28) / 2; W_d_h = max(W_d, float(os.environ.get('CLOTH_HEM_W', 0.90)) * k_h)
    if P['sleeve'] == 'wrist':
        to_d = ARM_LEN['wrist'] + max(CUFF['L'], CUFF['R']) + 0.025 + DOWN
        sw1_d = max(math.pi * (R_WRIST + 0.012), 0.5 * 1.12 * max(HAND_G.values()))
    else:
        to_d, sw1_d = ARM_LEN['elbow'] + 0.04 + DOWN * 0.6, math.pi * (R_ELBOW + 0.035)
    SEW.append(garment('dress', 'wool', 'dress', W_d, 0.045 * k_h, to_d, sw1_d, -0.004, 0.006, 0.008, 0.035, 0.035, P['sleeve'] == 'wrist',
                       0.16, W_hem=W_d_h))

if STOP == 'pattern':
    raise SystemExit('CLOTH: stopped after the patterns, as asked')
# ---- A1: sewn with the arms level, one garment at a time, each over the last; no gravity while the seams close, then let fall
done = []
for g in SEW:
    cname = 'A1_' + g['name']; meta = dict(info=r3(g['info']), before=[d['name'] for d in done], kn=KN, v=2, tw=TWIST, patch=PATCH, bend=BEND)
    cached = cache_get(cname, meta)
    if cached is not None:
        bpy.data.objects.remove(g['ob'], do_unlink=True)
        nob = build_garment(g['name'], cached['X'], cached['F'], cached['flat'], cached['uv'], cached['seams'], cached['panel'])
        log('  ', g['label'], ': as sewn and hung before')
    else:
        ob, pairs = g['ob'], g['pairs']
        for rnd in range(3):            # sewn until every seam is closed (each round goes on from where the last stopped)
            cloth_mod(ob, 45, g['kind'], [solid] + [d['ob'] for d in done], sew=True, gravity=0.0, self_col=False)
            play(45, g['label'] + ': seams closing', watch=[ob])
            X1 = ev_world(ob); drop_cloth(ob)
            gap = np.linalg.norm(X1[[a for a, b in pairs]] - X1[[b for a, b in pairs]], axis=1)
            log('  ', g['label'], 'seams: widest gap', round(float(gap.max()), 4), 'm; median', round(float(np.median(gap)), 4))
            wide = np.argsort(gap)[-8:]
            log('      widest seams at', [(tuple(np.round((X1[pairs[k][0]] + X1[pairs[k][1]]) / 2, 3)), round(float(gap[k]), 3)) for k in wide])
            if gap.max() < 0.008:
                break
            set_basis(ob, X1)
        nob = weld(ob, pairs, X1, g['name'])
        cloth_mod(nob, 50, g['kind'], [solid] + [d['ob'] for d in done], gravity=1.0)
        play(50, g['label'] + ': let fall', watch=[nob])
        X2 = ev_world(nob); drop_cloth(nob); set_basis(nob, X2)
        if STOP == 'A1one':
            raise SystemExit('CLOTH: stopped after the first garment was sewn, as asked')
        uvd = np.empty(len(nob.data.loops) * 2, np.float32); nob.data.uv_layers[0].data.foreach_get('uv', uvd)
        cache_put(cname, meta, X=X2, F=np.array(faces_of(nob), np.int64), uv=uvd.reshape(-1, 2),
                  flat=np.array([d.co[:] for d in nob.data.shape_keys.key_blocks['flat'].data]), seams=np.array(nob['seams'], np.int64),
                  panel=np.array(nob['panel'], np.int64))
    log('  ', g['label'], 'hung on the level arms: stretch from its cut (1%, median, 99%, most)', stretch_report(nob, co_of(nob)))
    g['ob'] = nob; make_collider(nob, 0.003); done.append(g)
GAR = [g['ob'] for g in SEW]
for o in GAR:
    for m in [m for m in o.modifiers if m.type == 'COLLISION']:
        o.modifiers.remove(m)

# ---- weights (from the body as it stands, arms level), then each garment taken back to the skeleton's rest
kdT, _ = posed_body_tree(); ST = skin_mats()
for g in SEW:
    o = g['ob']; X = co_of(o)
    Wg, nsk = weights_for(o, X, kdT, skirt=True)
    g['W'] = Wg
    set_basis(o, unskin(X, Wg, ST)); give_weights(o, Wg); attach(o)
    log('  weights for', o.name, '; skirt points', nsk)
rest()


# ---- what holds each garment: the belt, the neck drawn in where the scan's collar is, long sleeves drawn in at the wrist
def holds(g, ramp=(1, 14)):
    """the points held and where (rest): the row at the belt, the neckline, the cuffs; reached through a shape key over the first
    frames, so the cloth is drawn there and not thrown"""
    o = g['ob']; info = g['info']
    Xr = co_of(o); n = len(Xr); pin = np.zeros(n); tgt = Xr.copy()
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
    border = np.array([v.is_boundary for v in bm.verts]); bm.free()
    flat_k = np.array([d.co[:] for d in o.data.shape_keys.key_blocks['flat'].data])
    u_ = flat_k[:, 0]; v_ = flat_k[:, 2]; L = info['L']
    # the belt: the pattern's row nearest the waist (as the garment hangs), laid round the waist a little out from the body
    rows = np.round(v_ / info['dv']).astype(int)
    body_rows = np.abs(u_) <= half_w(info, v_) + 1e-6
    belt_sel = body_rows & (rows == int(round(info['v_belt'] / info['dv'])))
    zb = info['z_belt']
    q = co[(np.abs(co[:, 2] - zb) < 0.012) & ~arm_pts]
    cxy = np.array([(q[:, 0].max() + q[:, 0].min()) / 2, (q[:, 1].max() + q[:, 1].min()) / 2])
    ring = []
    for i in np.nonzero(belt_sel)[0]:
        a = math.atan2(Xr[i, 1] - cxy[1], Xr[i, 0] - cxy[0])
        dvec = np.array([math.cos(a), math.sin(a)])
        proj = (q[:, :2] - cxy) @ dvec; perp_ = np.abs((q[:, :2] - cxy) @ np.array([-dvec[1], dvec[0]]))
        near_ = proj[(perp_ < 0.02) & (proj > 0)]
        rb = (float(near_.max()) if len(near_) else 0.14) + g['belt_gap']
        tgt[i, :2] = cxy + dvec * rb; tgt[i, 2] = zb; pin[i] = 1.0 if 'belt' in HOLD else 0.0; ring.append((a, rb))
    # the neckline: the opening's border, drawn onto the neck where the scan's collar is
    neck_pts = np.nonzero(border & (v_ > L - 0.2) & (np.abs(u_) < info['neck_w'] / 2 + 0.03))[0]
    # the opening laid round the neck evenly by length as one loop, from the middle of the front (where the cut's front edge has
    # its middle) round by the left side, the back and the right side; so any gathering is shared out along the whole neckline
    if 'neck' not in HOLD:
        neck_pts = neck_pts[:0]
    if len(neck_pts):
        ring_a = np.linspace(-math.pi / 2, 1.5 * math.pi, 721)
        ring_p = np.array([ring_point(a, g['neck_up'], g['neck_gap']) for a in ring_a])
        ring_s = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(ring_p, axis=0), axis=1))])
        # walk the opening's edge as the mesh has it, from the middle of the front toward the left (u growing)
        bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
        nset = set(int(i) for i in neck_pts); nbr = {i: [] for i in nset}
        for e in bm.edges:
            if e.is_boundary:
                a_, b_ = e.verts[0].index, e.verts[1].index
                if a_ in nset and b_ in nset:
                    nbr[a_].append(b_); nbr[b_].append(a_)
        bm.free()
        pan = np.array(o['panel'])
        fr_ = [i for i in nset if pan[i] == 0]
        start = min(fr_, key=lambda i: (abs(u_[i]), -v_[i]))
        order = [start]; prev = None; cur = start
        nxt = [j for j in nbr[cur]]
        nxt = sorted(nxt, key=lambda j: -u_[j])[:1]
        while nxt:
            prev, cur = cur, nxt[0]
            if cur == start:
                break
            order.append(cur)
            nxt = [j for j in nbr[cur] if j != prev]
        order = np.array(order)
        if len(order) < len(nset) - 2:
            log('    (the opening\'s edge could not be walked whole:', len(order), 'of', len(nset), 'points)')
        P2 = np.stack([u_[order], v_[order]], 1); cs_ = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(P2, axis=0), axis=1))])
        tot = cs_[-1] + float(np.linalg.norm(P2[-1] - P2[0]))
        for i, c_ in zip(order, cs_):
            sv = c_ / tot * ring_s[-1]; k_ = int(np.clip(np.searchsorted(ring_s, sv), 1, len(ring_s) - 1))
            w_ = (sv - ring_s[k_ - 1]) / max(ring_s[k_] - ring_s[k_ - 1], 1e-9)
            tgt[i] = ring_p[k_ - 1] * (1 - w_) + ring_p[k_] * w_; pin[i] = 1.0 if 'neck' in HOLD else 0.0
        log('    neckline: the opening\'s edge', round(float(tot), 3), 'm laid round', round(float(ring_s[-1]), 3), 'm of the neck')
    # the cuffs of long sleeves: drawn in round the wrist, beyond the scan's own cuff
    ncuff = 0; cuff_idx = []; cuff_tgt = []
    if g['cuff']:
        for s in 'LR':
            sg = 1.0 if SH[s][0] > 0 else -1.0
            ends = np.nonzero(border & (np.sign(u_) == sg) & (np.abs(u_) > info['W'] / 2 + info['sleeve_len'] - 0.012))[0]
            d = (WR[s] - EL[s]) / np.linalg.norm(WR[s] - EL[s]); c0 = limb_section(EL[s], WR[s], np.linalg.norm(WR[s] - EL[s]) + CUFF[s] + 0.018, 90)[0]
            e1 = np.cross(d, [0, 0, 1.0]); e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1)
            for i in ends:
                rel_ = Xr[i] - c0; a = math.atan2(rel_ @ e2, rel_ @ e1)
                cuff_idx.append(int(i)); cuff_tgt.append(c0 + (e1 * math.cos(a) + e2 * math.sin(a)) * (R_WRIST + 0.006)); ncuff += 1
    g['cuff_idx'] = np.array(cuff_idx, np.int64); g['cuff_tgt'] = np.array(cuff_tgt).reshape(-1, 3)
    vg = o.vertex_groups.new(name='pin'); vg.add([int(i) for i in np.nonzero(pin > 0)[0]], 1.0, 'REPLACE')
    kb = o.shape_key_add(name='held', from_mix=False); kb.data.foreach_set('co', np.asarray(tgt, np.float32).ravel())
    kb.value = 0.0; kb.keyframe_insert('value', frame=ramp[0]); kb.value = 1.0; kb.keyframe_insert('value', frame=ramp[1])
    moved = np.concatenate([[0.0], np.linalg.norm(tgt - Xr, axis=1)[pin > 0]])
    log('  holds for', o.name, ': belt', int(belt_sel.sum()), 'points at', round(zb, 3), 'm; neckline', len(neck_pts), '; cuffs', ncuff,
        '; drawn in by up to', round(float(moved.max()), 3), 'm')
    g['belt'] = dict(z=zb, cxy=cxy, ring=np.array(ring))


for g in SEW:
    holds(g)


# ---- A2: the arms lowered into the person's own stance, the cloth moving with them
def run_action(poses, name='run'):
    act = bpy.data.actions.new(name); use_action(act)
    for f, p in enumerate(poses, 1):
        apply_pose(p)
        for n in KEYED:
            PB[n].keyframe_insert('rotation_quaternion', frame=f, group=n); PB[n].keyframe_insert('location', frame=f, group=n)
    for fc in fcurves_of(act):
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'
    return act


def where_stretched(g, X, lim=1.4):
    o = g['ob']; E = edges_of(o); R = np.array([d.co[:] for d in o.data.shape_keys.key_blocks['flat'].data])
    r = np.linalg.norm(X[E[:, 0]] - X[E[:, 1]], axis=1) / np.maximum(np.linalg.norm(R[E[:, 0]] - R[E[:, 1]], axis=1), 1e-6)
    vb = np.unique(E[r > lim]); u_ = R[vb, 0]; v_ = R[vb, 2]; sl = np.abs(u_) > half_w(g['info'], v_) + 1e-6
    log('     ', o.name, ': edges over', lim, 'x:', int((r > lim).sum()), 'of', len(E), '; points on sleeves', int(sl.sum()), ', on the body', int((~sl).sum()),
        '; body by |u| (0-.1-.2-.25-.31):', np.histogram(np.abs(u_[~sl]), [0, 0.1, 0.2, 0.25, 0.4])[0].tolist(),
        '; by v (0-.6-.9-1.1-1.3-1.5):', np.histogram(v_[~sl], [0, 0.6, 0.9, 1.1, 1.3, 1.5])[0].tolist())


def run_layers(frames, label, every=6):
    """each garment's cloth, the inner ones colliders for the outer (their collision after their cloth, so it meets them as they move)"""
    for i_, g in enumerate(SEW):
        if i_ > 0:
            make_collider(SEW[i_ - 1]['ob'], 0.003, dist=KN['DIST'])
        cloth_mod(g['ob'], frames, g['kind'], [solid_in] + [d['ob'] for d in SEW[:i_]], pin='pin', gravity=1.0,
                  self_col=os.environ.get('CLOTH_SELF', '1') == '1', dist=KN['DIST'])
    for o in GAR:
        col_ = [m for m in o.modifiers if m.type == 'COLLISION']
        if col_:
            o.modifiers.move(list(o.modifiers).index(col_[0]), len(o.modifiers) - 1)
    play(frames, label, watch=GAR, every=every)
    out = {g['name']: ev_local(g['ob']) for g in SEW}
    for g in SEW:
        drop_cloth(g['ob'])
        for m in [m for m in g['ob'].modifiers if m.type == 'COLLISION']:
            g['ob'].modifiers.remove(m)
    return out


# first the belt and the neck drawn in with the arms level, then the arms lowered; the cuffs are drawn in round the wrists only once
# the arms hang (with the arms level a long sleeve reaches past the wrist)
NT = int(KN['TRANS'])
A2 = [TPOSE] * 18 + [blend_pose(TPOSE, N0, ease(t / float(NT))) for t in range(1, NT + 1)] + [N0] * 20
meta2 = dict(a1=[r3(g['info']) for g in SEW], frames=len(A2), b=40, kn=KN, hold=sorted(HOLD), shrink=SHRINK, abd=ABD, tw=TWIST, patch=PATCH, bend=BEND,
             post=POST_META, kinds={k_: list(v_) for k_, v_ in KINDS.items() if k_ != 'woolw'},     # (the cloak's own cloth keys its fall)
             single=os.environ.get('CLOTH_SINGLE', '0'), self=os.environ.get('CLOTH_SELF', '1'), cuffs=os.environ.get('CLOTH_CUFFS', '0'))
cached = cache_get('A2', meta2)
if cached is not None:
    XN = {g['name']: cached[g['name']] for g in SEW}
    use_action(None); apply_pose(N0)
    log('  the stance: as run before')
else:
    run_action(A2, name='to_stance')
    XNa = run_layers(len(A2), 'belted, the arms lowered', every=int(os.environ.get('CLOTH_EVERY', 6)))
    for g in SEW:
        where_stretched(g, XNa[g['name']])
    if STOP == 'A2a':
        save_trace()
        raise SystemExit('CLOTH: stopped after the arms were lowered, as asked')
    use_action(None); apply_pose(N0); S_N0 = skin_mats()
    CUFFS = os.environ.get('CLOTH_CUFFS', '0') == '1'     # drawing the cuffs in after the arms came down made the stretch worse (1.33 to 1.69)
    for g in SEW if CUFFS else []:
        o = g['ob']; Xrb = unskin(XNa[g['name']], g['W'], S_N0)
        o.shape_key_remove(o.data.shape_keys.key_blocks['held']); set_basis(o, Xrb)
        if len(g['cuff_idx']):
            o.vertex_groups['pin'].add([int(i) for i in g['cuff_idx']], 1.0, 'REPLACE')
            tg = Xrb.copy(); tg[g['cuff_idx']] = g['cuff_tgt']
            kb = o.shape_key_add(name='cuffs', from_mix=False); kb.data.foreach_set('co', np.asarray(tg, np.float32).ravel())
            kb.value = 0.0; kb.keyframe_insert('value', frame=1); kb.value = 1.0; kb.keyframe_insert('value', frame=15)
    XN = run_layers(40, 'in the stance, the cuffs drawn in', every=10) if CUFFS else XNa
    cache_put('A2', meta2, **XN)
for g in SEW:
    log('  ', g['label'], 'in the stance: stretch from its cut (1%, median, 99%, most)', stretch_report(g['ob'], XN[g['name']]))

# ------------------------------------------------------------------ 7. the mantle or cloak, let fall onto the person in the stance
statics = []
for g in SEW:
    st_ = new_obj(g['name'] + '_still', XN[g['name']], faces_of(g['ob'])); make_collider(st_, 0.003, dist=KN['DIST']); statics.append(st_)
NB = {n: np.array(MW0 @ PB[n].head) for n in ('neck01', 'head')}
XB0 = ev_world(fig)


def sheet(name, Wx, Dy, res, x0, y0, z0, notch=None, slit=False):
    nx = int(round(Wx / res)); ny = int(round(Dy / res))
    V = []; F = []; key = {}
    for j in range(ny + 1):
        for i in range(nx + 1):
            x = x0 - Wx / 2 + i * Wx / nx; y = y0 + j * Dy / ny
            if notch is not None and (x - notch[0]) ** 2 / notch[2] ** 2 + (y - notch[1]) ** 2 / notch[3] ** 2 < 1.0:
                continue
            if slit and notch is not None and abs(x - notch[0]) < notch[2] and y < notch[1]:
                continue                                   # open in front: from the opening for the neck to the front edge
            key[(i, j)] = len(V); V.append((x, y, z0))
    for j in range(ny):
        for i in range(nx):
            ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(k_ in key for k_ in ks):
                F.append([key[k_] for k_ in ks])
    if notch is not None:
        # where the opening cuts the edge, corners held by one square only are trimmed (left, they fly loose)
        near_ = lambda k_: (V[k_][0] - notch[0]) ** 2 / notch[2] ** 2 + (V[k_][1] - notch[1]) ** 2 / notch[3] ** 2 < 2.5
        for _ in range(6):
            cnt = {}
            for f in F:
                for k_ in f:
                    cnt[k_] = cnt.get(k_, 0) + 1
            F2 = [f for f in F if not any(cnt[k_] <= 1 and near_(k_) for k_ in f)]
            if len(F2) == len(F):
                break
            F = F2
        used = sorted(set(k_ for f in F for k_ in f)); ren = {k_: n_ for n_, k_ in enumerate(used)}
        V = [V[k_] for k_ in used]; F = [[ren[k_] for k_ in f] for f in F]
    ob = new_obj(name, V, F)
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.normal_update()
    for f in bm.faces:
        if f.normal.z < 0:
            f.normal_flip()
    bm.to_mesh(ob.data); bm.free()
    keep_largest(ob)
    Va = co_of(ob)
    ob.shape_key_add(name='Basis'); kf = ob.shape_key_add(name='flat', from_mix=False); kf.data.foreach_set('co', np.asarray(Va, np.float32).ravel())
    me_ = ob.data; uvl = me_.uv_layers.new(name='UVMap'); vi_ = np.empty(len(me_.loops), np.int64); me_.loops.foreach_get('vertex_index', vi_)
    uvl.data.foreach_set('uv', Va[vi_][:, :2].astype(np.float32).ravel())
    return ob, Va


def cape_sheet(name, res, z0, cx, cy, nax, nay, half_slit, side, front, back, cone_deg=90.0, reach=None):
    """a short cape cut round: its outer edge an oval about the neck (side, front and back reach from the neck's middle), an opening
    for the neck (an oval nax by nay), open in front between two straight edges half_slit from the middle; flat at height z0"""
    from mathutils.geometry import delaunay_2d_cdt

    def outer_pt(ph):
        if reach is not None:
            return (cx + reach(ph) * math.cos(ph), cy + reach(ph) * math.sin(ph))
        return (cx + side * math.cos(ph), cy + (front if math.sin(ph) < 0 else back) * math.sin(ph))

    def even(pts, step, closed=False):
        P_ = np.asarray(pts); seg = np.linalg.norm(np.diff(P_, axis=0), axis=1); L_ = np.r_[0, np.cumsum(seg)]
        n_ = max(1, int(round(L_[-1] / step))); t_ = np.linspace(0, L_[-1], n_ + 1)
        return np.stack([np.interp(t_, L_, P_[:, 0]), np.interp(t_, L_, P_[:, 1])], 1)
    if reach is not None:      # the edges in front straight down from the opening: where the outline is half_slit to the side
        ph0 = -math.acos(min(0.99, half_slit / reach(-math.pi / 2))); ph1 = math.pi + math.acos(min(0.99, half_slit / reach(-math.pi / 2)))
        for _ in range(20):
            ph0 = -math.acos(min(0.99, half_slit / reach(ph0))); ph1 = math.pi + math.acos(min(0.99, half_slit / reach(ph1)))
        rr_ = [reach(a_) for a_ in np.linspace(-math.pi, math.pi, 361)]; side = front = back = max(rr_)
    else:
        ph0 = -math.acos(half_slit / side); ph1 = math.pi + math.acos(half_slit / side)
    arc = even([outer_pt(ph0 + (ph1 - ph0) * k / 2000) for k in range(2001)], res)          # front right, round the back, front left
    yl = arc[-1, 1]; yr = arc[0, 1]
    ps0 = math.acos(half_slit / nax) if half_slit < nax else 0.0
    left = even([(cx - half_slit, yl), (cx - half_slit, cy - nay * math.sin(ps0))], res)       # up the left edge of the opening
    neck = even([(cx + nax * math.cos(ps), cy + nay * math.sin(ps)) for ps in np.linspace(math.pi - ps0, ps0, 400)], res * 0.8)
    right = even([(cx + half_slit, cy - nay * math.sin(ps0)), (cx + half_slit, yr)], res)       # down the right edge
    ring = np.concatenate([arc, left[1:], neck[1:], right[1:-1]])
    n_r = len(ring)
    # points within: a grid, none nearer the outline than 0.6 of its step
    gx = np.arange(cx - side, cx + side + 1e-9, res); gy = np.arange(cy - front, cy + back + 1e-9, res)
    G = np.array([(x, y) for y in gy for x in gx])
    A_ = ring; B_ = np.roll(ring, -1, axis=0)
    inside = np.zeros(len(G), bool)
    for (x1, y1), (x2, y2) in zip(A_, B_):
        c_ = ((y1 > G[:, 1]) != (y2 > G[:, 1])) & (G[:, 0] < (x2 - x1) * (G[:, 1] - y1) / ((y2 - y1) + 1e-12) + x1)
        inside ^= c_
    AB = B_ - A_; t_ = np.clip(((G[:, None, :] - A_[None]) * AB[None]).sum(2) / np.maximum((AB * AB).sum(1), 1e-12)[None], 0, 1)
    dmin = np.linalg.norm(G[:, None, :] - (A_[None] + t_[..., None] * AB[None]), axis=2).min(1)
    G = G[inside & (dmin > 0.6 * res)]
    pts = [Vector((float(x), float(y))) for x, y in np.concatenate([ring, G])]
    edges = [(i, (i + 1) % n_r) for i in range(n_r)]
    out = delaunay_2d_cdt(pts, edges, [list(range(n_r))], 1, 1e-6)
    Vo = out[0]; Fo = out[2]
    V = [(v.x, v.y, z0) for v in Vo]; F = [list(f) for f in Fo]
    UVf = np.array([(v.x, v.y) for v in Vo])
    if cone_deg < 89.9:
        # cut as part of a circle, not a whole one: its cloth beyond the opening for the neck turned down into a cone (the cloth's own
        # shape at rest), so its edge has as much less length as a cape cut from a narrower piece (a whole circle has more cloth at
        # its edge than the shoulders have room for: stiff, it stood off them; soft, it crumpled)
        b_ = math.radians(cone_deg); Vn = []
        for v in Vo:
            dx, dy = v.x - cx, v.y - cy; rho = math.hypot(dx, dy); ph = math.atan2(dy, dx)
            r_e = 1.0 / math.sqrt((math.cos(ph) / nax) ** 2 + (math.sin(ph) / nay) ** 2); d = max(rho - r_e, 0.0)
            rho2 = min(rho, r_e) + d * math.sin(b_)
            Vn.append((cx + rho2 * math.cos(ph), cy + rho2 * math.sin(ph), z0 - d * math.cos(b_)))
        V = Vn
    log('  ', name, ': cut round,', len(V), 'points,', len(F), 'triangles;', n_r, 'on its edge (', len(neck), 'about the neck); its cloth turned down',
        round(90.0 - cone_deg, 1), 'degrees')
    ob = new_obj(name, V, F)
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.normal_update()
    for f in bm.faces:
        if f.normal.z < 0:
            f.normal_flip()
    bm.to_mesh(ob.data); bm.free()
    keep_largest(ob)
    Va = co_of(ob)
    ob.shape_key_add(name='Basis'); kf = ob.shape_key_add(name='flat', from_mix=False); kf.data.foreach_set('co', np.asarray(Va, np.float32).ravel())
    me_ = ob.data; uvl = me_.uv_layers.new(name='UVMap'); vi_ = np.empty(len(me_.loops), np.int64); me_.loops.foreach_get('vertex_index', vi_)
    if len(UVf) == len(Va):        # (the cut's points as laid flat: keep_largest left them all)
        uvl.data.foreach_set('uv', UVf[vi_].astype(np.float32).ravel())
    else:
        uvl.data.foreach_set('uv', Va[vi_][:, :2].astype(np.float32).ravel())
    return ob, Va


tree_b = BVHTree.FromPolygons([tuple(p) for p in XB0], [tuple(p_.vertices) for p_ in fig.data.polygons])
if P['sex'] == 'f':
    # a mantle over the head: its front edge at the hairline, falling at the sides of the face, over the shoulders and down the back
    hd = XB0[(XB0[:, 2] > NB['head'][2] + 0.02) & (np.abs(XB0[:, 0] - NB['head'][0]) < 0.05)]
    y_front = float(hd[:, 1].min()); crown = float(XB0[:, 2].max()); hx = float(NB['head'][0])
    outer, M0 = sheet('mantle', 1.36, 1.10, 0.021, hx, y_front + 0.028, crown + 0.025)
    front = np.nonzero((np.abs(M0[:, 1] - M0[:, 1].min()) < 1e-6) & (np.abs(M0[:, 0] - hx) < 0.06))[0]
    Xm = M0.copy()
    for i in front:
        o_ = Vector((Xm[i, 0], y_front - 0.10, Xm[i, 2] - 0.035 - 0.02 * abs(Xm[i, 0] - hx) / 0.06))
        hit = tree_b.ray_cast(o_, Vector((0, 1, 0)), 0.25)
        if hit[0] is not None:
            Xm[i] = np.array(hit[0]) + np.array(hit[1]) * 0.008
    set_basis(outer, Xm)
    vg = outer.vertex_groups.new(name='pin'); vg.add([int(i) for i in front], 1.0, 'REPLACE')
    OUTER_KIND, OUTER_PIN = 'fine', 'pin'
else:
    # a small white cloak thrown about the shoulders (Herodotus 1.195): over the shoulders and down the back, its two fronts
    # falling down the chest on either side of the opening for the head, open in front
    nk = XB0[(np.abs(XB0[:, 2] - NB['neck01'][2] - 0.04) < 0.015) & (np.abs(XB0[:, 0] - NB['neck01'][0]) < 0.08)]
    y_nb = float(nk[:, 1].max()); y_nf = float(nk[:, 1].min())
    DF_ = float(os.environ.get('CLOTH_CLOAK_FRONT', 0.32)); DB_ = float(os.environ.get('CLOTH_CLOAK_BACK', 0.62))
    WX_ = float(os.environ.get('CLOTH_CLOAK_W', 1.00))      # 1.30 m wide, it hung over the arms and bunched as they moved
    # cut round, as a short cape (her words, 23 December: "This looks horrible"): the square corners of the cut had nowhere to go
    # over the shoulders and lay in crumpled heaps; a rounded outline falls in even folds. Reach from the middle of the neck, m
    CAPE = os.environ.get('CLOTH_CAPE', '1') == '1'
    # (on the 4.4 cm grid, four times the weight per point, as the points are a quarter as many, and three times as firm against
    # stretching: a little cloak, to below the elbows, of a soft heavy wool; cut shorter on the 2 cm grid, 0.46 by 0.56, it stood off
    # the shoulders like a shelf)
    CAPE_S = float(os.environ.get('CLOTH_CAPE_SIDE', 0.55)); CAPE_F = float(os.environ.get('CLOTH_CAPE_FRONT', 0.55))
    CAPE_B = float(os.environ.get('CLOTH_CAPE_BACK', 0.80))
    if CAPE:
        hn_ = (y_nb - y_nf) / 2
        DF_ = max(DF_, CAPE_F - hn_ + 0.03); DB_ = max(DB_, CAPE_B - hn_ + 0.03); WX_ = max(WX_, 2 * CAPE_S + 0.04)
    x0_ = float(NB['neck01'][0]); y0_ = y_nf - DF_
    under = np.concatenate([XN[g['name']] for g in SEW] + [XB0])
    under = under[(np.abs(under[:, 0] - x0_) < WX_ / 2) & (under[:, 1] > y0_) & (under[:, 1] < y0_ + DF_ + DB_)
                  & ~((np.abs(under[:, 0] - x0_) < 0.11) & (under[:, 2] > NB['neck01'][2]))]
    z_c = float(under[:, 2].max()) + 0.03
    log('  cloak laid flat at', round(z_c, 3), 'm, above everything beneath it;', DF_, 'm of it in front of the neck,', DB_, 'behind')
    nc_ = (x0_, (y_nb + y_nf) / 2, 0.085, (y_nb - y_nf) / 2 + 0.035)
    # (cut flat, a whole circle, the cloak stood off the shoulders as a shelf at any stiffness from 3 to 25; turned 42 degrees
    # down, it falls from them in soft folds)
    CONE = float(os.environ.get('CLOTH_CAPE_CONE', 48.0))
    # laid on as it would hang (CLOTH_CAPE_DRAPE=1): each line of the cut out from the neck laid over what lies beneath it, along the
    # shoulder and then straight down from the widest of shoulder and arm, as cloth falls; its own shape at rest that same one, a
    # little fuller (CAPE_FULL) so that it falls in soft folds. Turned down as a cone, the cut still had more cloth at its edge than
    # the arms have room for, and it stood out from them like wings (16 cm beyond the arms, 28 cm below the shoulder); cut shorter,
    # only flaps were left on the shoulders
    DRAPE = os.environ.get('CLOTH_CAPE_DRAPE', '1') == '1'; CAPE_FULL = float(os.environ.get('CLOTH_CAPE_FULL', 1.2))
    # (the cloak heavier and softer since 23 Dec: 0.9 kg a square metre, bending 0.5, 1.2 times as full: lighter and fuller, it held
    # its shape round the upper arms in talk and stood out up to 12 cm from them, like a padded coat; so it drapes over them)
    DRAPE_CLEAR = float(os.environ.get('CLOTH_CAPE_CLEAR', 0.020))
    if CAPE and DRAPE:
        cxd, cyd, naxd, nayd = nc_[0], nc_[1], nc_[2], nc_[3]
        # what lies beneath, for rays: the body (not the head) and the tunics, as they stand now
        Fb_ = [f_ for f_ in faces_of(fig) if not all((XB0[i_, 2] > NB['neck01'][2] + 0.02) and
                                                    (math.hypot(XB0[i_, 0] - cxd, XB0[i_, 1] - cyd) < 0.13) for i_ in f_)]
        Vd_ = [XB0] + [XN[g['name']] for g in SEW]; Fd_ = [Fb_] + [faces_of(g['ob']) for g in SEW]; od_ = np.cumsum([0] + [len(v) for v in Vd_])
        tree_d = BVHTree.FromPolygons([tuple(p_) for p_ in np.concatenate(Vd_)], [tuple(int(i) + int(od_[k]) for i in f) for k, Fk in enumerate(Fd_) for f in Fk])
        NPH = 72; PHS = -math.pi + 2 * math.pi * (np.arange(NPH) + 0.5) / NPH; PROF = []; NTOP = []

        def r_ell(ph):
            return 1.0 / math.sqrt((math.cos(ph) / naxd) ** 2 + (math.sin(ph) / nayd) ** 2)
        n_short = 0
        for ph in PHS:
            u_ = Vector((math.cos(ph), math.sin(ph), 0.0)); c_ = Vector((cxd, cyd, 0.0)); r0 = r_ell(ph); dr = 0.01
            # over the top: rays from above, out from the neck, while what they meet falls away gently (the shoulder); where it
            # drops away (the shoulder's edge, or nothing), the cloth leaves it and falls
            pts = []; z_prev = None; rr = r0
            while rr < r0 + 0.32:
                h_ = tree_d.ray_cast(c_ + u_ * rr + Vector((0, 0, 2.2)), Vector((0, 0, -1)), 2.2)
                if h_[0] is None:
                    break
                zt_ = h_[0][2] + DRAPE_CLEAR
                if z_prev is not None and zt_ < z_prev - 0.025:
                    break
                z_prev = zt_ if z_prev is None else min(z_prev, zt_); pts.append((rr, z_prev)); rr += dr
            if len(pts) < 2:
                n_short += 1
                if not pts:
                    pts = [(r0, float(NB['neck01'][2]) + DRAPE_CLEAR)]
            NTOP.append(len(pts))
            # then down: at each height no nearer the middle than the outermost of what lies beneath there (rays from outside)
            r_cur, z_cur = pts[-1]
            for zz in np.arange(z_cur - 0.01, z_cur - 0.9, -0.01):
                h_ = tree_d.ray_cast(c_ + u_ * 1.2 + Vector((0, 0, zz)), -u_, 1.2)
                if h_[0] is not None:
                    r_cur = max(r_cur, 1.2 - h_[3] + DRAPE_CLEAR)
                pts.append((r_cur, zz))
            PROF.append(np.array(pts))
        log('  the cloak\'s lines out from the neck: over the shoulder for', round(float(np.median([P_[0, 0] for P_ in PROF])), 3), '..',
            'reaching out at most', round(float(max(P_[:, 0].max() for P_ in PROF)), 3), 'm; lines with no shoulder under them:', n_short)
        ARC = [np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))] for P_ in PROF]
        EDGE = [float(A_[max(0, n_ - 1)]) for A_, n_ in zip(ARC, NTOP)]    # along each line, where it leaves the shoulder
        FULL_IN = float(os.environ.get('CLOTH_CAPE_FULL_IN', 0.12))          # its fullness taken in over this, below the shoulder
        # the edge at one height all round (CAPE_LEN below the neck; CAPE_BACKX longer behind): cut by the reach along each line
        CAPE_LEN = float(os.environ.get('CLOTH_CAPE_LEN', 0.50)); CAPE_BACKX = float(os.environ.get('CLOTH_CAPE_BACKX', 0.05))
        z_neck_ = float(NB['neck01'][2])

        def reach_d(ph):
            j_ = int(round((ph + math.pi) / (2 * math.pi) * NPH - 0.5)) % NPH; P_, A_ = PROF[j_], ARC[j_]
            zh_ = z_neck_ - CAPE_LEN - CAPE_BACKX * max(0.0, math.sin(ph))
            if P_[-1, 1] > zh_:
                return float(A_[-1] + (P_[-1, 1] - zh_))
            k_ = int(np.argmax(P_[:, 1] <= zh_))
            if k_ == 0:
                return 0.02
            f_ = (P_[k_ - 1, 1] - zh_) / max(P_[k_ - 1, 1] - P_[k_, 1], 1e-9)
            return float(A_[k_ - 1] + f_ * (A_[k_] - A_[k_ - 1]))
        RD_ = np.array([reach_d(ph) for ph in PHS])
        RD_s = np.array([np.mean([RD_[(j_ + k_) % NPH] for k_ in (-1, 0, 1)]) for j_ in range(NPH)])   # a little smoothed

        def reach_flat(ph):
            t_ = (ph + math.pi) / (2 * math.pi) * NPH - 0.5; j0 = int(np.floor(t_)) % NPH; j1 = (j0 + 1) % NPH; f_ = t_ - np.floor(t_)
            return r_ell(ph) + (1 - f_) * RD_s[j0] + f_ * RD_s[j1]
        outer, C0 = cape_sheet('cloak', CLOAK_RES or RES + 0.002, z_c, x0_, nc_[1], nc_[2], nc_[3], nc_[2], CAPE_S, CAPE_F, CAPE_B, 90.0,
                               reach=reach_flat)
        log('  the cloak cut to hang', CAPE_LEN, 'm below the neck (', CAPE_BACKX, 'm more behind): reach along its lines',
            round(float(RD_s.min()), 3), '..', round(float(RD_s.max()), 3), 'm')

        def drape_at(ph, d, full=1.0):
            j0 = int(np.floor((ph + math.pi) / (2 * math.pi) * NPH - 0.5)) % NPH; j1 = (j0 + 1) % NPH
            t_ = ((ph + math.pi) / (2 * math.pi) * NPH - 0.5) - np.floor((ph + math.pi) / (2 * math.pi) * NPH - 0.5)
            out_ = []
            for j_ in (j0, j1):
                P_, A_ = PROF[j_], ARC[j_]; dd = min(d, A_[-1])
                r_ = np.interp(dd, A_, P_[:, 0]); z_ = np.interp(dd, A_, P_[:, 1])
                if d > A_[-1]:
                    z_ -= d - A_[-1]
                # no more cloth over the shoulder than lies on it; the fullness for the folds only below it (laid on a third fuller
                # all the way up, it stood over the shoulders in a puff)
                f_ = 1.0 + (full - 1.0) * float(np.clip((d - EDGE[j_]) / max(FULL_IN, 1e-3), 0.0, 1.0)) if FULL_IN > 0 else full
                r0_ = P_[0, 0]; out_.append((r0_ + (r_ - r0_) * f_, z_))
            r_ = (1 - t_) * out_[0][0] + t_ * out_[1][0]; z_ = (1 - t_) * out_[0][1] + t_ * out_[1][1]
            return np.array([cxd + r_ * math.cos(ph), cyd + r_ * math.sin(ph), z_])
        Dp = []; Dr = []
        for v_ in C0:
            dx, dy = v_[0] - cxd, v_[1] - cyd; rho = math.hypot(dx, dy); ph = math.atan2(dy, dx); d = max(rho - r_ell(ph), 0.0)
            Dp.append(drape_at(ph, d)); Dr.append(drape_at(ph, d, CAPE_FULL))
        Dp = np.array(Dp); Dr = np.array(Dr)
        # (laid on fuller than it hangs, so that it falls in folds: the cloth keeps as its own shape the one it starts in; Blender's
        # rest shape key, tried on a plain sheet, changed nothing)
        set_basis(outer, Dr); outer.data.shape_keys.key_blocks['flat'].data.foreach_set('co', np.asarray(Dr, np.float32).ravel())
        C0 = Dr
        log('  the cloak laid on as it would hang: over the shoulder and straight down from the widest of shoulder and arm,', DRAPE_CLEAR,
            'm clear; its own shape at rest', CAPE_FULL, 'times as full; its lowest point', round(float(Dp[:, 2].min()), 3), 'm')
    elif CAPE:
        outer, C0 = cape_sheet('cloak', CLOAK_RES or RES + 0.002, z_c, x0_, nc_[1], nc_[2], nc_[3], nc_[2], CAPE_S, CAPE_F, CAPE_B, CONE)
        if CONE < 89.9:
            # the cone lifted until all of it is above what lies beneath it (by 3 cm), as the flat cut was
            kd_u = kdtree.KDTree(len(under))
            for i_, q_ in enumerate(under):
                kd_u.insert(Vector((q_[0], q_[1], 0.0)), i_)
            kd_u.balance(); lift = 0.0
            for p_ in C0:
                nb_ = kd_u.find_range(Vector((p_[0], p_[1], 0.0)), 0.03)
                if nb_:
                    lift = max(lift, max(under[k_[1], 2] for k_ in nb_) + 0.03 - p_[2])
            if lift > 0:
                C0 = C0 + np.array([0.0, 0.0, lift]); set_basis(outer, C0)
                outer.data.shape_keys.key_blocks['flat'].data.foreach_set('co', np.asarray(C0, np.float32).ravel())
            log('  the cloak cut as a cone, its cloth turned', round(90 - CONE, 1), 'degrees down, lifted', round(lift, 3), 'm to clear what lies beneath')
    else:
        outer, C0 = sheet('cloak', WX_, DF_ + DB_, RES + 0.002, x0_, y0_, z_c, notch=nc_, slit=True)
    # fastened about the neck: the edge of the opening for the neck laid on the shoulders (found by rays from above); the rest falls
    bm = bmesh.new(); bm.from_mesh(outer.data); bm.verts.ensure_lookup_table(); bord = np.array([v.is_boundary for v in bm.verts]); bm.free()
    ell = ((C0[:, 0] - nc_[0]) / nc_[2]) ** 2 + ((C0[:, 1] - nc_[1]) / nc_[3]) ** 2
    ring_i = np.nonzero(bord & (ell < 1.6) & (C0[:, 1] > nc_[1] - 0.01))[0]     # the back and sides of the neck only
    # a hem: the outer edge, HEM_BAND wide, HEM_K times as stiff against bending as the cloth (on the coarse grid, single points of
    # the bare edge, pushed by the forearms, flapped on their own and the edge looked torn: turns of over 60 degrees at ten points)
    HEM_BAND = float(os.environ.get('CLOTH_CLOAK_HEMBAND', 0.07)); HEM_K = float(os.environ.get('CLOTH_CLOAK_HEMK', 1.0))   # (2: it held the cape out like a hoop)
    if CAPE and HEM_BAND > 0 and HEM_K > 1.0:
        hem_p = C0[bord & (ell > 2.5)][:, :2]
        dh_ = np.array([np.min(np.linalg.norm(hem_p - p_[:2], axis=1)) for p_ in C0])
        w_b = (1.0 / HEM_K) + (1.0 - 1.0 / HEM_K) * np.clip(1.0 - dh_ / HEM_BAND, 0.0, 1.0)
        vg_b = outer.vertex_groups.new(name='bend')
        for i_ in range(len(C0)):
            vg_b.add([int(i_)], float(w_b[i_]), 'REPLACE')
        outer['bend_k'] = HEM_K
        log('  the cloak\'s hem:', int((dh_ < HEM_BAND).sum()), 'points within', HEM_BAND, 'm of its outer edge, up to', HEM_K, 'times as stiff')
    Vu = [XB0] + [XN[g['name']] for g in SEW]; Fu = [faces_of(fig)] + [faces_of(g['ob']) for g in SEW]
    offs = np.cumsum([0] + [len(v) for v in Vu])
    tree_u = BVHTree.FromPolygons([tuple(p) for p in np.concatenate(Vu)], [tuple(int(i) + int(offs[k]) for i in f) for k, Fk in enumerate(Fu) for f in Fk])
    Xc = C0.copy(); nh = 0; nn_ = 0
    z_lo = float(NB['neck01'][2]) - 0.08          # no lower than the top of the chest: in front of the neck a ray from above
    z_hi = float(NB['neck01'][2]) + 0.05
    for i in ring_i:                               # can pass the chest by and fall to the belt; there the nearest surface is taken
        hit = tree_u.ray_cast(Vector((C0[i, 0], C0[i, 1], z_c + 0.2)), Vector((0, 0, -1)), 1.0)
        if hit[0] is not None and hit[0][2] > z_hi:                     # it struck the jaw: cast again from beneath it
            hit = tree_u.ray_cast(Vector((C0[i, 0], C0[i, 1], z_hi)), Vector((0, 0, -1)), 1.0)
        if hit[0] is None or hit[0][2] < z_lo:
            hit = tree_u.find_nearest(Vector((C0[i, 0], C0[i, 1], z_lo + 0.03))); nn_ += 1
        if hit[0] is not None:
            Xc[i] = np.array(hit[0]) + np.array(hit[1]) * 0.012; nh += 1
    log('  (of these,', nn_, 'set on the nearest surface at the top of the chest)')
    # drawn down onto the shoulders over the first frames (a shape key), so the cloth beside the fastening is never torn
    vg = outer.vertex_groups.new(name='pin'); vg.add([int(i) for i in ring_i], 1.0, 'REPLACE')
    kb = outer.shape_key_add(name='held', from_mix=False); kb.data.foreach_set('co', np.asarray(Xc, np.float32).ravel())
    kb.value = 0.0; kb.keyframe_insert('value', frame=1); kb.value = 1.0; kb.keyframe_insert('value', frame=20)
    log('  cloak fastened about the neck at', nh, 'of', len(ring_i), 'points, drawn down by up to',
        round(float(np.linalg.norm(Xc - C0, axis=1).max()), 3), 'm')
    OUTER_KIND, OUTER_PIN = 'woolw', 'pin'
metaB = dict(a2=meta2, outer=outer.name, n=len(outer.data.vertices), v=3,
             cape=[CAPE, CAPE_S, CAPE_F, CAPE_B, 'cdt', 'jaw2', CLOAK_RES, float(os.environ.get('CLOTH_CAPE_CONE', 48.0)), float(os.environ.get('CLOTH_CLOAK_HEMBAND', 0.07)),
                   float(os.environ.get('CLOTH_CLOAK_HEMK', 1.0)), DRAPE, CAPE_FULL, DRAPE_CLEAR,
                   os.environ.get('CLOTH_CAPE_LEN', '0.50'), os.environ.get('CLOTH_CAPE_BACKX', '0.05'),
                   'level', os.environ.get('CLOTH_CAPE_FULL_IN', '0.12')] if P['sex'] == 'm' else None, woolw=list(KINDS['woolw']))
cached = cache_get('B', metaB)
if cached is not None:
    XO = cached['X']; log('  the', outer.name, ': as let fall before')
else:
    cloth_mod(outer, 90, OUTER_KIND, [solid_in] + statics, pin=OUTER_PIN, dist=KN['DIST'])
    play(90, 'the ' + outer.name + ' let fall', watch=[outer], fall=2.0)    # laid flat above the shoulders, it is meant to fall
    XO = ev_world(outer); drop_cloth(outer); cache_put('B', metaB, X=XO)
log('  ', outer.name, 'stretch from its cut (1%, median, 99%, most)', stretch_report(outer, XO))
for st_ in statics:
    bpy.data.objects.remove(st_, do_unlink=True)
if MODE == 'still' and CLOAK_SUB > 0 and P['sex'] == 'm':
    n_c = len(XO); St_ = subdivide_obj(outer, CLOAK_SUB); XO = St_ @ XO
    log('  ', outer.name, ': made finer by subdivision,', n_c, 'points to', len(XO))


# ------------------------------------------------------------------ 8. the turban (men), the belt, made rigid on the skeleton
def box_uv(ob, scale=1.0):
    me_ = ob.data; X = co_of(ob); vi_ = np.empty(len(me_.loops), np.int64); me_.loops.foreach_get('vertex_index', vi_)
    ul = me_.uv_layers.new(name='UVMap')
    ul.data.foreach_set('uv', (np.stack([X[vi_, 0] + X[vi_, 1], X[vi_, 2]], 1) * scale).astype(np.float32).ravel())


def uv_set(ob, U, V, period):
    """the cloth's picture laid on by a u and v for each point (m), mended where a face crosses the seam of a loop round"""
    me_ = ob.data; vi_ = np.empty(len(me_.loops), np.int64); me_.loops.foreach_get('vertex_index', vi_)
    lu = U[vi_].astype(np.float64); lv = V[vi_].astype(np.float64)
    for p_ in me_.polygons:
        a_, b_ = p_.loop_start, p_.loop_start + p_.loop_total
        if lu[a_:b_].max() - lu[a_:b_].min() > 0.5 * period:
            m_ = lu[a_:b_] < 0.5 * (lu[a_:b_].max() + lu[a_:b_].min()); lu[a_:b_][m_] += period
    ul = me_.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv', np.stack([lu, lv], 1).astype(np.float32).ravel())


def turban():
    """a cap of cloth over the hair, and four narrow wraps laid on it, each a little outside the one before, crossing over the
    forehead; each wrap puffed across and creased along, as wound cloth is (Herodotus 1.195: they bind their heads with mitrai)"""
    z_front = EYE[2] + 0.030; z_side = EYE[2] + 0.020; z_back = EYE[2] - 0.028

    def band_z(a):
        ff = np.clip(-np.sin(a), 0, 1) ** 0.8; fb = np.clip(np.sin(a), 0, 1) ** 0.8      # front is -Y, back +Y
        return z_side + (z_front - z_side) * ff + (z_back - z_side) * fb
    up = co[co[:, 2] > EYE[2]]
    hc = np.array([float(np.median(up[:, 0])), float((up[:, 1].min() + up[:, 1].max()) / 2)])
    cap = new_obj('cap', SOLID_REST, faces_of(solid)); C, N = faces_np(cap)
    a_c = np.arctan2(C[:, 1] - hc[1], C[:, 0] - hc[0])
    keep = (C[:, 2] > band_z(a_c) - 0.012) & (np.linalg.norm(C[:, :2] - hc[None, :], axis=1) < 0.16)
    delete_faces(cap, ~keep); keep_largest(cap)
    c_ = co_of(cap); n_ = nor_of(cap); set_basis(cap, c_ + n_ * 0.010); smooth(cap, 0.6, 6)
    bm = bmesh.new(); bm.from_mesh(cap.data); tree = BVHTree.FromBMesh(bm); bm.free()
    W_ = 0.046; NWR = 4; NA = 160 if MODE == 'still' else 96; NWs = 9 if MODE == 'still' else 6; obs = []
    hp_ = co_of(cap); crown_z = float(hp_[:, 2].max())
    rs = np.random.RandomState(3)
    for k in range(NWR):
        tilt = (0.016 if k % 2 == 0 else -0.016) * (1.0 - 0.12 * k); ph = rs.uniform(0, 2 * math.pi)
        V = []
        for i in range(NA):
            a = -math.pi / 2 + 2 * math.pi * i / NA
            zc = min(float(band_z(np.array([a]))[0]) + 0.020 + 0.0150 * k + tilt * math.cos(a), crown_z - 0.045)
            o_ = Vector((hc[0], hc[1], zc)); d_ = Vector((math.cos(a), math.sin(a), 0.0))
            hit = tree.ray_cast(o_ + d_ * 0.25, -d_, 0.3)
            if hit[0] is not None:
                r0 = (np.array(hit[0])[:2] - hc) @ np.array([math.cos(a), math.sin(a)]); nrm = np.array(hit[1])
            else:
                sl_ = hp_[np.abs(hp_[:, 2] - zc) < 0.01]
                r0 = float(np.linalg.norm(sl_[:, :2] - hc[None, :], axis=1).max()) if len(sl_) else 0.085
                nrm = np.array([math.cos(a), math.sin(a), 0.0])
            up_t = np.array([0, 0, 1.0]) - nrm * nrm[2]; up_t /= np.linalg.norm(up_t)
            base = np.array([hc[0] + r0 * math.cos(a), hc[1] + r0 * math.sin(a), zc])
            for j in range(NWs):
                t = (j / (NWs - 1) - 0.5)
                lay = 0.0045 + 0.0042 * k; puff = 0.0055 * math.cos(math.pi * t)
                crease = 0.0018 * math.sin(2 * math.pi * (i / NA * 22 + 0.8 * t) + ph) * max(0.0, math.cos(math.pi * t)) ** 1.5
                V.append(base + up_t * (t * W_) + nrm * (lay + puff + crease))
        F = [(i * NWs + j, i * NWs + j + 1, ((i + 1) % NA) * NWs + j + 1, ((i + 1) % NA) * NWs + j) for i in range(NA) for j in range(NWs - 1)]
        w_ob = new_obj('wrap%d' % k, V, F)
        # the weave along each wrap and across it, as wound cloth lies (laid on from one side, the picture of the cloth was drawn out
        # into streaks where the wraps turned edge on to that side: in the city it read as fur)
        ii_, jj_ = np.divmod(np.arange(NA * NWs), NWs)
        uv_set(w_ob, 0.095 * 2 * math.pi * ii_ / NA, (jj_ / (NWs - 1) - 0.5) * W_ + 0.071 * k, 0.095 * 2 * math.pi)
        obs.append(w_ob)
    Xc_ = co_of(cap)
    uv_set(cap, 0.095 * (np.arctan2(Xc_[:, 1] - hc[1], Xc_[:, 0] - hc[0]) + math.pi), Xc_[:, 2], 0.095 * 2 * math.pi)
    t_ = join([cap] + obs, 'mitra')
    Wg = np.zeros((len(t_.data.vertices), len(GN)), np.float32); Wg[:, GN.index('head')] = 1.0
    give_weights(t_, Wg); attach(t_)
    log('  turban: cap and', NWR, 'wraps,', len(t_.data.vertices), 'points')
    return t_


def belt_band(b, h, out, name):
    """a band round the waist over the belt row of the outer garment, h high, standing out by out"""
    A = np.linspace(-math.pi, math.pi, 72, endpoint=False)
    ring = b['ring'][np.argsort(b['ring'][:, 0])]; a_, r_ = ring[:, 0], ring[:, 1]
    R = np.interp(A, np.r_[a_ - 2 * math.pi, a_, a_ + 2 * math.pi], np.r_[r_, r_, r_]) + out
    for _ in range(3):
        R = (np.roll(R, 1) + 2 * R + np.roll(R, -1)) / 4
    V = []; F = []; t = 0.004; cx, cy = b['cxy']
    for i, a in enumerate(A):
        for dz, dr in ((-h / 2, 0.0), (h / 2, 0.0), (h / 2, -t), (-h / 2, -t)):
            V.append((cx + math.cos(a) * (R[i] + dr), cy + math.sin(a) * (R[i] + dr), b['z'] + dz))
    n = len(A)
    for i in range(n):
        j = (i + 1) % n
        for k in range(4):
            k2 = (k + 1) % 4; F.append((i * 4 + k, j * 4 + k, j * 4 + k2, i * 4 + k2))
    ob = new_obj(name, V, F)
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(ob.data); bm.free()
    me_ = ob.data; vi_ = np.empty(len(me_.loops), np.int64); me_.loops.foreach_get('vertex_index', vi_)
    per = np.r_[0, np.cumsum(R[1:] * (2 * math.pi / n))]; Va = np.asarray(V)
    ul = me_.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv', np.stack([per[vi_ // 4], Va[vi_, 2]], 1).astype(np.float32).ravel())
    Wg, _ = carry(co_of(ob), kd_rest); give_weights(ob, top4(Wg)); attach(ob)
    log('  belt: at', round(b['z'], 3), 'm, girth', round(float(per[-1] + R[0] * 2 * math.pi / n), 3), 'm')
    return ob


RIGID = []
if P['sex'] == 'm':
    RIGID.append(turban())
    RIGID.append(belt_band(SEW[-1]['belt'], 0.034, 0.006, 'belt'))
else:
    RIGID.append(belt_band(SEW[-1]['belt'], 0.05, 0.006, 'belt'))
bpy.context.view_layer.update()
XR = {o.name: ev_world(o) for o in RIGID}


# ------------------------------------------------------------------ 9. looks: the photographed fabrics, dyed; the scan's shoes as leather
def fabric(kind, rgb_, label):
    folder, width = FABRICS[kind]; d = os.path.join(FAB, folder)
    fc = [f for f in os.listdir(d) if f.lower().startswith(('diffuse', 'color'))][0]
    fn = [f for f in os.listdir(d) if f.lower().startswith(('nor_gl', 'normalgl'))][0]
    im = bpy.data.images.load(os.path.join(d, fc), check_existing=False); im.scale(512, 512)
    a = np.empty(512 * 512 * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(-1, 4); bpy.data.images.remove(im)
    tgt = np.array(rgb_) / 255.0; lum = a[:, :3] @ np.array([0.3, 0.59, 0.11]); lm = float(lum.mean()); var = (lum / lm)[:, None]
    a[:, :3] = np.clip(tgt[None, :] * (0.25 + 0.75 * var), 0, 1); a[:, 3] = 1.0
    im = bpy.data.images.new(label + '_t', 512, 512, alpha=False); im.pixels.foreach_set(a.ravel()); im.update()
    im.filepath_raw = os.path.join(TEX, label + '.jpg'); im.file_format = 'JPEG'; im.save(quality=88)
    col = bpy.data.images.load(im.filepath_raw, check_existing=False); col.name = label; bpy.data.images.remove(im)
    nm = bpy.data.images.load(os.path.join(d, fn), check_existing=False); nm.colorspace_settings.name = 'Non-Color'; nm.scale(512, 512)
    nm.filepath_raw = os.path.join(TEX, folder + '_normal.jpg'); nm.file_format = 'JPEG'; nm.save(quality=92)
    n2 = bpy.data.images.load(nm.filepath_raw, check_existing=False); n2.colorspace_settings.name = 'Non-Color'; n2.name = folder + '_n'
    bpy.data.images.remove(nm)
    return col, n2, width


def cloth_material(name, col, nor, rough=0.88, nstrength=0.6, sheen=0.0):
    mat = bpy.data.materials.new(name); mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); bs = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = col
    ca = nt.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'ao'
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'; mix.inputs[0].default_value = 1.0
    nt.links.new(tx.outputs['Color'], mix.inputs[6]); nt.links.new(ca.outputs['Color'], mix.inputs[7]); nt.links.new(mix.outputs[2], bs.inputs['Base Color'])
    tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = nor
    nmn = nt.nodes.new('ShaderNodeNormalMap'); nmn.inputs['Strength'].default_value = nstrength
    nt.links.new(tn.outputs['Color'], nmn.inputs['Color']); nt.links.new(nmn.outputs['Normal'], bs.inputs['Normal'])
    bs.inputs['Roughness'].default_value = rough
    try:
        bs.inputs['Sheen Weight'].default_value = sheen; bs.inputs['Sheen Roughness'].default_value = 0.5
    except KeyError:
        pass
    nt.links.new(bs.outputs['BSDF'], out.inputs['Surface']); mat.use_backface_culling = False
    return mat


MATS = {}
SHEEN = {'linen': 0.15, 'wool': 0.4, 'woolw': 0.4, 'fine': 0.25, 'leather': 0.0}


# a woven band at the hem and sleeve ends of the wool tunic and the dress, in the period's dyes (an informed guess: fringed and banded
# edges are shown on Mesopotamian garments, Herodotus says nothing of them): the band's own dye with two thin lines near its edges
# and a row of small lozenges between them, the cloth's weave laid over it; (band dye, line dye) by person
BAND = os.environ.get('CLOTH_BAND', '1') == '1'
BAND_REP = 0.24                      # m of hem that one picture of the band covers
BAND_COL = {'eric': ((40, 46, 74), (198, 162, 94)), 'nathan': ((118, 46, 36), (206, 178, 114)), 'manuel': ((60, 44, 32), (214, 196, 150)),
            'sophia': ((148, 108, 58), (232, 220, 192)), 'carla': ((40, 46, 72), (200, 170, 102)), 'claudia': ((72, 52, 38), (214, 190, 142))}


def band_image(label, base_rgb, fab_kind):
    folder, width = FABRICS[fab_kind]; d = os.path.join(FAB, folder)
    fc = [f for f in os.listdir(d) if f.lower().startswith(('diffuse', 'color'))][0]
    ph = bpy.data.images.load(os.path.join(d, fc), check_existing=False); ph.scale(512, 512)
    a = np.empty(512 * 512 * 4, np.float32); ph.pixels.foreach_get(a); bpy.data.images.remove(ph)
    lum = (a.reshape(512, 512, 4)[:, :, :3] @ np.array([0.3, 0.59, 0.11])); var = lum / lum.mean()
    Wi, Hi = 512, 128; xs = np.arange(Wi)[None, :] / Wi; ys = np.arange(Hi)[:, None] / Hi       # u along the hem, v up from it
    gnd, lin = (np.array(c_) / 255.0 for c_ in BAND_COL.get(WHO, ((40, 46, 74), (198, 162, 94))))
    base = np.array(base_rgb) / 255.0
    col = np.where((ys < 0.07) | (ys > 0.93), 1.0, 0.0)[..., None] * base + np.where((ys >= 0.07) & (ys <= 0.93), 1.0, 0.0)[..., None] * gnd
    lines = ((ys > 0.15) & (ys < 0.21)) | ((ys > 0.79) & (ys < 0.85))
    du = (xs * 8) % 1.0 - 0.5; dv = ys - 0.5
    loz = (np.abs(du) / 0.30 + np.abs(dv) / 0.20) < 1.0
    col = np.where((lines | loz)[..., None], lin, np.broadcast_to(col, (Hi, Wi, 3)))
    # the weave: the photographed cloth's light and dark, at the band's own scale
    px = ((xs * BAND_REP / width) % 1.0 * 511).astype(int); py = ((ys * 0.045 / width) % 1.0 * 511).astype(int)
    w_ = var[np.broadcast_to(py, (Hi, Wi)), np.broadcast_to(px, (Hi, Wi))]
    col = np.clip(col * (0.25 + 0.75 * w_)[..., None], 0, 1)
    out = np.concatenate([col, np.ones((Hi, Wi, 1))], 2).astype(np.float32)
    im = bpy.data.images.new(label + '_band_t', Wi, Hi, alpha=False); im.pixels.foreach_set(out.ravel()); im.update()
    im.filepath_raw = os.path.join(TEX, label + '_band.jpg'); im.file_format = 'JPEG'; im.save(quality=90)
    col_i = bpy.data.images.load(im.filepath_raw, check_existing=False); col_i.name = label + '_band'; bpy.data.images.remove(im)
    return col_i


def band_up(o, label, kind, rgb_, a_m):
    """the faces of the hem's last rows and of the sleeve ends given the band (a second material), their picture laid along the edge"""
    g_ = [g for g in SEW if g['ob'] is o]
    if not g_:
        return
    inf = g_[0]['info']; dv_ = inf['dv']; rows = max(2, int(round(0.045 / dv_))); bh_ = rows * dv_
    me_ = o.data; nl = len(me_.loops); uv = a_m.reshape(-1, 2).copy()
    lp_poly = np.empty(nl, np.int64); pstart = np.empty(len(me_.polygons), np.int64); ptot = np.empty(len(me_.polygons), np.int64)
    me_.polygons.foreach_get('loop_start', pstart); me_.polygons.foreach_get('loop_total', ptot)
    for i_, (s0, t0) in enumerate(zip(pstart, ptot)):
        lp_poly[s0:s0 + t0] = i_
    u_, v_ = uv[:, 0], uv[:, 1]; edge = inf['W'] / 2 + inf['sleeve_len']
    hem_l = v_ < bh_ + 1e-5
    s_w = 2 * inf['sleeve_len'] / max(2, int(round(inf['sleeve_len'] / RES)))       # two columns of the sleeve
    cuff_l = np.abs(u_) > edge - s_w - 1e-5
    hem_all = np.ones(len(me_.polygons), bool); cuff_all = np.ones(len(me_.polygons), bool)
    np.logical_and.at(hem_all, lp_poly, hem_l); np.logical_and.at(cuff_all, lp_poly, cuff_l)
    cuff_all &= ~hem_all
    mat_b = MATS.get(label + '_band')
    if mat_b is None:
        col_b = band_image(label, rgb_, kind); nor_b = MATS[label][0].node_tree.nodes
        nor_i = [n_.image for n_ in nor_b if n_.type == 'TEX_IMAGE' and n_.image and n_.image.colorspace_settings.name != 'sRGB'][0]
        mat_b = (cloth_material(label + '_band', col_b, nor_i, 0.9, sheen=SHEEN.get(kind, 0.25)), BAND_REP); MATS[label + '_band'] = mat_b
    me_.materials.append(mat_b[0])
    mi = np.zeros(len(me_.polygons), np.int64); me_.polygons.foreach_get('material_index', mi)
    mi[hem_all | cuff_all] = len(me_.materials) - 1; me_.polygons.foreach_set('material_index', mi)
    new = (a_m.reshape(-1, 2) / FABRICS[kind][1]).copy()
    hl = hem_all[lp_poly]; cl = cuff_all[lp_poly]
    new[hl, 0] = u_[hl] / BAND_REP; new[hl, 1] = v_[hl] / bh_
    new[cl, 0] = v_[cl] / BAND_REP; new[cl, 1] = (edge - np.abs(u_[cl])) / s_w
    me_.uv_layers[0].data.foreach_set('uv', new.astype(np.float32).ravel())
    log('  band on', o.name, ':', int(hem_all.sum()), 'faces at the hem,', int(cuff_all.sum()), 'at the sleeve ends;', round(bh_, 3), 'm deep')


def dress_up(o, kind, rgb_, label):
    if label not in MATS:
        col, nor, width = fabric(kind, rgb_, label)
        MATS[label] = (cloth_material(label, col, nor, 0.9 if kind != 'linen' else 0.84, sheen=SHEEN.get(kind, 0.25)), width)
    mat, width = MATS[label]
    ul = o.data.uv_layers[0]; a = np.empty(len(ul.data) * 2, np.float32); ul.data.foreach_get('uv', a)
    ul.data.foreach_set('uv', (a / width).astype(np.float32))
    o.data.materials.clear(); o.data.materials.append(mat)
    if BAND and label in ('wool_tunic', 'dress'):
        band_up(o, label, kind, rgb_, a)
    for p_ in o.data.polygons:
        p_.use_smooth = True
    if 'ao' not in o.data.color_attributes:
        ca = o.data.color_attributes.new('ao', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color', np.ones(len(ca.data) * 4, np.float32))


if P['sex'] == 'm':
    LOOK = {'linen': ('linen', P['linen'], 'linen_tunic'), 'wool': ('wool', P['wool'], 'wool_tunic'), 'cloak': ('woolw', P['cloak'], 'white_mantle'),
            'mitra': ('linen', P['mitra'], 'turban'), 'belt': ('leather', P['belt'], 'belt')}
else:
    LOOK = {'dress': ('wool', P['dress'], 'dress'), 'mantle': ('linen', P['mantle'], 'mantle'), 'belt': ('wool', P['belt'], 'belt')}
for o in GAR + [outer] + RIGID:
    k_, rgb_, lab = LOOK[o.name]; dress_up(o, k_, rgb_, lab)
# the shoes: the scan's own, coloured as leather (below the ankle)
c_r = co_of(fig); foot = np.clip((0.115 * k_h - c_r[:, 2]) / 0.02, 0, 1)
fa = fig.data.attributes.new('is_foot', 'FLOAT', 'POINT'); fa.data.foreach_set('value', foot.astype(np.float32))
nt = mat0.node_tree
src_tx = [n_ for n_ in nt.nodes if n_.type == 'TEX_IMAGE' and n_.image is img0][0]
bsdf = [n_ for n_ in nt.nodes if n_.type == 'BSDF_PRINCIPLED'][0]
at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'is_foot'
bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(src_tx.outputs['Color'], bw.inputs['Color'])
lm_ = nt.nodes.new('ShaderNodeMath'); lm_.operation = 'MULTIPLY_ADD'; lm_.inputs[1].default_value = 2.4; lm_.inputs[2].default_value = 0.55
nt.links.new(bw.outputs['Val'], lm_.inputs[0])
lea = nt.nodes.new('ShaderNodeMix'); lea.data_type = 'RGBA'; lea.blend_type = 'MULTIPLY'; lea.inputs[0].default_value = 1.0
sr = [x / 255.0 for x in P['shoes']]; lea.inputs[6].default_value = (sr[0] ** 2.2, sr[1] ** 2.2, sr[2] ** 2.2, 1.0)
cmb = nt.nodes.new('ShaderNodeCombineColor')
for i in range(3):
    nt.links.new(lm_.outputs[0], cmb.inputs[i])
nt.links.new(cmb.outputs[0], lea.inputs[7])
fmix = nt.nodes.new('ShaderNodeMix'); fmix.data_type = 'RGBA'; fmix.blend_type = 'MIX'
nt.links.new(at.outputs['Fac'], fmix.inputs[0]); nt.links.new(src_tx.outputs['Color'], fmix.inputs[6]); nt.links.new(lea.outputs[2], fmix.inputs[7])
nt.links.new(fmix.outputs[2], bsdf.inputs['Base Color'])


def scan_cut(sf, covers, pose, reach=0.3, through=0.03):
    """the scan's own clothes taken away where the new clothes cover them: a point goes if, looking out from it, a garment is met
    within reach, or one is met just behind it (the scan poking through); the head, the hands beyond the wrist and the soles stay"""
    Vg = [np.array([v.co[:] for v in o.data.vertices]) for o in covers]; Fg = [faces_of(o) for o in covers]
    offs = np.cumsum([0] + [len(v) for v in Vg])
    tree = BVHTree.FromPolygons([tuple(p_) for p_ in np.concatenate(Vg)], [tuple(int(i) + int(offs[k]) for i in f) for k, Fk in enumerate(Fg) for f in Fk])
    sf.data.update(); V = np.array([v.co[:] for v in sf.data.vertices]); Nn = np.array([v.normal[:] for v in sf.data.vertices])
    apply_pose(pose); WRp = {s_: np.array(rig.matrix_world @ PB['wrist.' + s_].head) for s_ in 'LR'}
    ELp = {s_: np.array(rig.matrix_world @ PB['lowerarm01.' + s_].head) for s_ in 'LR'}; rest()
    keep = wsum(WF, ('head',)) > 0.5
    for s_ in 'LR':
        d_ = (WRp[s_] - ELp[s_]) / np.linalg.norm(WRp[s_] - ELp[s_])
        keep |= ((V - WRp[s_]) @ d_ > 0.01) & (np.linalg.norm(V - WRp[s_], axis=1) < 0.25)
    keep |= V[:, 2] < 0.10
    cov = np.zeros(len(V), bool)
    for i in range(len(V)):
        if keep[i]:
            continue
        o_ = Vector(V[i]); n_ = Vector(Nn[i])
        h1 = tree.ray_cast(o_ + n_ * 0.001, n_, reach)
        h2 = tree.ray_cast(o_ - n_ * 0.001, -n_, through)
        cov[i] = h1[0] is not None or h2[0] is not None
    F_ = faces_of(sf); kill = np.array([cov[list(f)].all() for f in F_])
    delete_faces(sf, kill)
    log('the scan\'s own clothes taken away under the new ones:', int(kill.sum()), 'of', len(F_), 'faces')


def still_copy(o, X):
    so = new_obj('still_' + o.name, X, faces_of(o))
    so.data.materials.append(o.data.materials[0]); ul = so.data.uv_layers.new(name='UVMap')
    a = np.empty(len(o.data.uv_layers[0].data) * 2, np.float32); o.data.uv_layers[0].data.foreach_get('uv', a); ul.data.foreach_set('uv', a)
    ca = so.data.color_attributes.new('ao', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color', np.ones(len(ca.data) * 4, np.float32))
    for p_ in so.data.polygons:
        p_.use_smooth = True
    return so


# ------------------------------------------------------------------ 10. moving: every layer of cloth run through each recorded clip, then
# packed for the city: each garment skinned to the skeleton, and what its cloth does beyond the skinning kept as a few shapes (the
# principal components of its motion) whose weights play with the clip; the walk run with the body really going forward, so the
# hems swing and trail as cloth does, and packed in place (the city moves the walker at the walk's pace)
def ev_local_n(ob):
    dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg); me = ev.to_mesh()
    a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', a)
    nr = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('normal', nr); ev.to_mesh_clear()
    return a.reshape(-1, 3).astype(np.float64), nr.reshape(-1, 3).astype(np.float64)


def strip_keys(o, keep=('Basis', 'flat')):
    ks = o.data.shape_keys
    if not ks:
        return
    if ks.animation_data:
        ks.animation_data_clear()
    for kb in list(ks.key_blocks)[1:]:
        if kb.name not in keep:
            o.shape_key_remove(kb)


if MODE == 'full':
    CL = NOTE['clips']; NTR = 12; LOOPS = {'walk': 4}; EVERY_S = 3; AIR = float(os.environ.get('CLOTH_AIR', 0.4))
    ORDER = [c for c in os.environ.get('CLOTH_CLIPS', 'walk,idle,talk,listen').split(',') if c in CL]
    ROOT_XY = bh('root')[:2]
    apply_pose(N0); S_N0 = skin_mats(); kdN, _ = posed_body_tree()
    Wc, _ = weights_for(outer, XO, kdN, skirt=True)
    strip_keys(outer); set_basis(outer, unskin(XO, Wc, S_N0)); give_weights(outer, Wc); attach(outer)
    # the cloak's yoke held on the shoulders as it settled (as friction holds a cloak), wholly within YOKE_IN of the neck's edge and
    # less and less out to YOKE_OUT; held only by the neck's edge, it slid toward one shoulder as the shoulders turned and heaped there
    YOKE_IN = float(os.environ.get('CLOTH_YOKE_IN', 0.06)); YOKE_OUT = float(os.environ.get('CLOTH_YOKE_OUT', 0.16))
    # and the rest of it drawn back, gently, toward its drape at rest as the body moves (the stiff wool, pushed by the arms into a flap
    # across the front, otherwise held that shape and never fell back as a cloak does)
    CAPE_HOLD = float(os.environ.get('CLOTH_CAPE_HOLD', 0.12))
    if P['sex'] == 'm' and YOKE_OUT > 0 and 'pin' in outer.vertex_groups:
        R_ = np.array([d.co[:] for d in outer.data.shape_keys.key_blocks['flat'].data]) if outer.data.shape_keys and 'flat' in outer.data.shape_keys.key_blocks else None
        if R_ is None:
            log('  (the cloak has no flat key: no yoke)')
        else:
            gp_ = outer.vertex_groups['pin']; ring_ = [v.index for v in outer.data.vertices if any(g.group == gp_.index for g in v.groups)]
            kr_ = kdtree.KDTree(len(ring_))
            for j_, i_ in enumerate(ring_):
                kr_.insert(Vector((R_[i_, 0], R_[i_, 1], 0.0)), j_)
            kr_.balance()
            dr_ = np.array([kr_.find(Vector((p_[0], p_[1], 0.0)))[2] for p_ in R_])
            wy_ = np.where(dr_ <= YOKE_IN, 1.0, np.clip(1.0 - (dr_ - YOKE_IN) / max(YOKE_OUT - YOKE_IN, 1e-6), 0.0, 1.0) ** 1.5 * 0.9)
            wy_ = np.maximum(wy_, CAPE_HOLD)
            for i_ in np.nonzero(wy_ > 0.02)[0]:
                gp_.add([int(i_)], float(wy_[i_]), 'REPLACE')
            log('  the cloak\'s yoke held: wholly', int((wy_ >= 1.0).sum()), 'points, in part', int(((wy_ > 0.02) & (wy_ < 1.0)).sum()), 'of', len(wy_))
    for g in SEW:
        strip_keys(g['ob']); set_basis(g['ob'], unskin(XN[g['name']], g['W'], S_N0))
    rest()
    LAY = [(g['ob'], g['W'], g['kind']) for g in SEW] + [(outer, Wc, OUTER_KIND)]
    BASE = {o.name: co_of(o) for o, _, _ in LAY}
    log('moving: layers', [o.name for o, _, _ in LAY], '; clips', ORDER)

    def loop_poses(c):
        return [abduct(clip_pose(c, f), ABD) for f in range(1, int(CL[c]['frames']) + 1)]

    EDG = {o.name: edges_of(o) for o, _, _ in LAY}
    DEG = {k_: np.bincount(np.r_[E_[:, 0], E_[:, 1]], minlength=len(BASE[k_])).astype(np.float64) for k_, E_ in EDG.items()}

    def taubin(X, k_, it=3, lam=0.5, mu=-0.53):
        E_ = EDG[k_]; dg = np.maximum(DEG[k_], 1)[:, None]; n_ = len(X)
        for _ in range(it):
            for f_ in (lam, mu):
                S_ = np.stack([np.bincount(E_[:, 0], X[E_[:, 1], c], n_) + np.bincount(E_[:, 1], X[E_[:, 0], c], n_) for c in range(3)], 1)
                X = X + f_ * (S_ / dg - X)
        return X

    def bake(c):
        lp = loop_poses(c); n = len(lp); L = LOOPS.get(c, 3)
        poses = [blend_pose(N0, lp[0], ease(t / float(NTR))) for t in range(1, NTR + 1)] + lp * L + [lp[0]]
        T = len(poses); r0 = NTR + (L - 2) * n + 1          # the last two loops are recorded (frame r0 holds the loop's first pose)
        act = run_action(poses, name='sim_' + c)
        if c == 'walk':                                      # forward is -Y; the pace taken up over the first frames
            pace = float(CL[c]['pace']); y = 0.0
            for f in range(1, T + 1):
                if f > 1:
                    y -= pace * ease((f - 1) / float(NTR)) / 30.0
                rig.location = (0.0, y, 0.0); rig.keyframe_insert('location', frame=f)
        for i_, (o, W_, kind) in enumerate(LAY):
            if i_ > 0:
                make_collider(LAY[i_ - 1][0], 0.003, dist=KN['DIST'])
            cloth_mod(o, T, kind, [solid_in] + [l_[0] for l_ in LAY[:i_]], pin='pin', gravity=1.0,
                      self_col=os.environ.get('CLOTH_SELF', '1') == '1', dist=KN['DIST'], air=AIR)
        for o, _, _ in LAY:
            col_ = [m for m in o.modifiers if m.type == 'COLLISION']
            if col_:
                o.modifiers.move(list(o.modifiers).index(col_[0]), len(o.modifiers) - 1)
        U = {o.name: [] for o, _, _ in LAY}; XS = {o.name: [] for o, _, _ in LAY}; FIGS = []
        sc.frame_start = 1; sc.frame_end = T; t0 = time.time()
        for f in range(1, T + 1):
            sc.frame_set(f)
            if f >= r0:
                S_f = skin_mats()
                for o, W_, _ in LAY:
                    X = taubin(ev_local(o), o.name); XS[o.name].append(X.astype(np.float32)); U[o.name].append(unskin(X, W_, S_f).astype(np.float32))
                FIGS.append(ev_local_n(fig) if (f - r0) % EVERY_S == 0 else None)
            if f % 15 == 0 or f == T:
                notes = []
                for o, _, _ in LAY:
                    X = ev_local(o); far = float(np.linalg.norm(X[:, :2] - ROOT_XY[None, :], axis=1).max())
                    if far > 1.7 or X[:, 2].min() < -0.3 or not np.isfinite(X).all():
                        raise SystemExit('CLOTH: the %s flew apart in the %s at frame %d (a point %.2f m out, lowest %.2f m)' % (o.name, c, f, far, X[:, 2].min()))
                    st = stretch_report(o, X)
                    notes.append('%s z %.2f..%.2f stretch99 %s most %s' % (o.name, X[:, 2].min(), X[:, 2].max(), st[2], st[3]))
                log('     ', c, 'frame', f, '; '.join(notes))
        log('  ', c, ':', T, 'frames run in', round(time.time() - t0), 's')
        for o, _, _ in LAY:
            drop_cloth(o)
            for m in [m for m in o.modifiers if m.type == 'COLLISION']:
                o.modifiers.remove(m)
        use_action(None); bpy.data.actions.remove(act); rest()
        for k_ in U:
            U[k_] = np.stack(U[k_]); XS[k_] = np.stack(XS[k_])
        # where to begin the loop: the moment (in the second last loop) whose cloth is nearest to the cloth one loop later
        err = []
        for s0 in range(0, n + 1, EVERY_S):
            err.append(max(float(np.percentile(np.linalg.norm(U[k_][s0 + n] - U[k_][s0], axis=1), 99)) for k_ in U))
        s0 = int(np.argmin(err)) * EVERY_S
        log('     the loop begun', s0, 'frames in, where the cloth meets itself one loop later within', round(min(err), 3), 'm (99% of points;',
            'from the first frame it would be', round(err[0], 3), ')')
        R = {}
        for o, _, _ in LAY:
            Rf = U[o.name][s0:s0 + n + 1].astype(np.float64) - BASE[o.name][None]
            d = Rf[-1] - Rf[0]; tt = (np.arange(n + 1) / float(n))[:, None, None]
            Rf = (Rf - tt * d[None])[:n]; R[o.name] = Rf.astype(np.float32)
            mag = np.linalg.norm(Rf, axis=2)
            log('     ', o.name, ': beyond the skinning, median', round(float(np.median(mag)), 3), 'm, 99%', round(float(np.percentile(mag, 99)), 3),
                '; the loop closed by moving its end by up to', round(float(np.linalg.norm(d, axis=1).max()), 3), 'm')
        samp = [(FIGS[f_], {k_: XS[k_][f_] for k_ in XS}) for f_ in range(s0, s0 + n, EVERY_S) if FIGS[f_] is not None]
        lp_rot = lp[s0:] + lp[:s0]
        return R, lp_rot, samp, s0

    RES_ALL = {}; LOOPP = {}; SAMP = []
    for c in ORDER:
        mc = dict(a2=meta2, b=metaB, clip=c, n=int(CL[c]['frames']), loops=LOOPS.get(c, 3), v=3, every=EVERY_S, air=AIR,
                  yoke=[YOKE_IN, YOKE_OUT, CAPE_HOLD] if P['sex'] == 'm' else None)
        cc = cache_get('F_' + c, mc)
        if cc is not None:
            RES_ALL[c] = {o.name: cc['R_' + o.name] for o, _, _ in LAY}; lp_ = loop_poses(c); s0_ = int(cc['s0']); LOOPP[c] = lp_[s0_:] + lp_[:s0_]
            ns = int(cc['ns']); SAMP += [((cc['sv%d' % k], cc['sn%d' % k]), {o.name: cc['s%d_%s' % (k, o.name)] for o, _, _ in LAY}) for k in range(ns)]
            log('  ', c, ': as run before')
            continue
        R, lp, samp, s0_ = bake(c); RES_ALL[c] = R; LOOPP[c] = lp; SAMP += samp
        arrs = {'R_' + k: v for k, v in R.items()}; arrs['ns'] = np.array(len(samp)); arrs['s0'] = np.array(s0_)
        for k, ((sv, sn), cov_) in enumerate(samp):
            arrs['sv%d' % k] = sv.astype(np.float32); arrs['sn%d' % k] = sn.astype(np.float32)
            for nm_, x_ in cov_.items():
                arrs['s%d_%s' % (k, nm_)] = x_.astype(np.float32)
        cache_put('F_' + c, mc, **arrs)

    if CLOAK_SUB > 0 and P['sex'] == 'm':
        n_c = len(BASE[outer.name]); St_ = subdivide_obj(outer, CLOAK_SUB)
        BASE[outer.name] = St_ @ BASE[outer.name]; Wc = top4(St_ @ Wc); give_weights(outer, Wc); LAY[-1] = (outer, Wc, OUTER_KIND)
        for c in RES_ALL:
            RES_ALL[c][outer.name] = np.einsum('pk,tkc->tpc', St_, RES_ALL[c][outer.name].astype(np.float64)).astype(np.float32)
        for _, cov_ in SAMP:
            cov_[outer.name] = (St_ @ cov_[outer.name].astype(np.float64)).astype(np.float32)
        log('  ', outer.name, ': made finer by subdivision after its motion was run,', n_c, 'points to', len(BASE[outer.name]))

    # the scan's own clothes taken away where the new ones cover them at every moment sampled
    apply_pose(N0); V0, _ = ev_local_n(fig)
    WRp = {s_: np.array(PB['wrist.' + s_].head) for s_ in 'LR'}; ELp = {s_: np.array(PB['lowerarm01.' + s_].head) for s_ in 'LR'}; rest()
    keep = wsum(WF, ('head',)) > 0.5
    for s_ in 'LR':
        d_ = (WRp[s_] - ELp[s_]) / np.linalg.norm(WRp[s_] - ELp[s_])
        keep |= ((V0 - WRp[s_]) @ d_ > 0.01) & (np.linalg.norm(V0 - WRp[s_], axis=1) < 0.25)
    keep |= V0[:, 2] < 0.10
    FL = {o.name: faces_of(o) for o, _, _ in LAY}
    cov_all = ~keep
    for (Vs, Ns), cov_ in SAMP:
        Vg = [cov_[o.name] for o, _, _ in LAY]; Fg = [FL[o.name] for o, _, _ in LAY]; offs = np.cumsum([0] + [len(v) for v in Vg])
        tree = BVHTree.FromPolygons([tuple(p_) for p_ in np.concatenate(Vg)], [tuple(int(i) + int(offs[k]) for i in f) for k, Fk in enumerate(Fg) for f in Fk])
        for i in np.nonzero(cov_all)[0]:
            o_v = Vector(Vs[i]); n_v = Vector(Ns[i])
            if tree.ray_cast(o_v + n_v * 0.001, n_v, 0.3)[0] is None and tree.ray_cast(o_v - n_v * 0.001, -n_v, 0.03)[0] is None:
                cov_all[i] = False
    F_ = faces_of(fig); kill = np.array([cov_all[list(f)].all() for f in F_])
    # each inner layer taken away where the layers over it cover it at every moment sampled: packed apart, each layer's motion is
    # off by a few millimetres, and where layers lie that close they would cross (looking out from the point, away from the body)
    LCUT = {o.name: np.ones(len(BASE[o.name]), bool) for o, _, _ in LAY[:-1]}
    for (Vs, Ns), cov_ in SAMP:
        tb = BVHTree.FromPolygons([tuple(p_) for p_ in Vs], [tuple(int(i) for i in f) for f in F_])
        for i_, (o, _, _) in enumerate(LAY[:-1]):
            Vg = [cov_[l_[0].name] for l_ in LAY[i_ + 1:]]; Fg = [FL[l_[0].name] for l_ in LAY[i_ + 1:]]; offs = np.cumsum([0] + [len(v) for v in Vg])
            to_ = BVHTree.FromPolygons([tuple(p_) for p_ in np.concatenate(Vg)], [tuple(int(i) + int(offs[k]) for i in f) for k, Fk in enumerate(Fg) for f in Fk])
            X_ = cov_[o.name]; c2 = LCUT[o.name]
            for k in np.nonzero(c2)[0]:
                p_ = Vector(X_[k]); q_ = tb.find_nearest(p_)[0]
                d_ = (p_ - q_) if q_ is not None else Vector((0, 0, 0))
                if d_.length < 1e-6:
                    c2[k] = False; continue
                d_.normalize()
                if to_.ray_cast(p_ - d_ * 0.001, -d_, 0.015)[0] is not None:
                    continue                                  # the inner layer through the outer one here: hidden, it may go
                a1 = d_.orthogonal().normalized(); a2 = d_.cross(a1)
                for dd in (d_, (d_ + a1 * 0.6).normalized(), (d_ - a1 * 0.6).normalized(), (d_ + a2 * 0.6).normalized(), (d_ - a2 * 0.6).normalized()):
                    if to_.ray_cast(p_ + dd * 0.001, dd, 0.25)[0] is None:
                        c2[k] = False; break
    def cut_mesh(o, killo):
        at_ = o.data.attributes.new('orig', 'INT', 'POINT'); at_.data.foreach_set('value', np.arange(len(o.data.vertices), dtype=np.int32))
        delete_faces(o, killo)
        idx = np.empty(len(o.data.vertices), np.int32); o.data.attributes['orig'].data.foreach_get('value', idx)
        o.data.attributes.remove(o.data.attributes['orig']); return idx
    if fig.data.shape_keys:
        fig.shape_key_clear()
    FIG_IDX = cut_mesh(fig, kill)          # the figure's points left, by their number before
    log('the scan\'s own clothes taken away under the new ones (covered at all', len(SAMP), 'moments sampled):', int(kill.sum()), 'of', len(F_), 'faces')
    if P['sex'] == 'm':
        g0 = SEW[0]; o0 = g0['ob']; fl_ = np.array([d.co[:] for d in o0.data.shape_keys.key_blocks['flat'].data]); u_, v_ = fl_[:, 0], fl_[:, 2]
        Wl, Ll = g0['info']['W'], g0['info']['L']
        torso = (np.abs(u_) <= half_w(g0['info'], v_) + 1e-6) & (v_ > 0.45 * k_h) & ((v_ < Ll - 0.10) | (np.abs(u_) > 0.22))
        n_t = int(torso.sum()); LCUT[o0.name] |= torso
        log('   the linen under the wool by its place on the cut (chest to knee):', n_t, 'points')
    IDX = {}
    for o, _, _ in LAY[:-1]:
        Fo = FL[o.name]; killo = np.array([LCUT[o.name][list(f)].all() for f in Fo])
        n0_ = len(BASE[o.name]); idx = cut_mesh(o, killo); BASE[o.name] = BASE[o.name][idx]; IDX[o.name] = idx
        for c in ORDER:
            RES_ALL[c][o.name] = RES_ALL[c][o.name][:, idx]
        log('  ', o.name, ': hidden under the layers over it at every moment:', int(killo.sum()), 'of', len(Fo), 'faces taken away;', len(idx), 'of', n0_, 'points left')


    # only the clips the city gives this person are written (each clip's shapes add to the file); all were used for the cut above
    ORDER = [c for c in os.environ.get('CLOTH_EXPORT', ','.join(ORDER)).split(',') if c in ORDER]
    log('   clips written:', ORDER)
    # the shapes' own normals written for every clip (without them, even in the standing clips the cloak's rest normals strayed from
    # its true normals by 21 degrees at the median and 66 at the tenth worst point, and the cloth looked crumpled), then fitted
    MORPH_N = os.environ.get('CLOTH_MORPH_NORMALS', '1') == '1'
    log('   shape normals written:', MORPH_N)
    # the simulation's own slips between the layers mended, frame by frame. Blender's cloth lets one garment collide with another
    # only one way (the outer is kept off the inner, never the inner off the outer), so in the swing of the walk the linen at times
    # comes out through the wool (in Eric's walk 1 to 6 % of the linen between the wool's hem and the knee, by up to 4 cm), and the
    # legs through the linen. In each frame of each loop, along the line from the nearest point of the body: the body kept 4 mm
    # within the linen, the linen 5 mm within the wool, the wool 5 mm within the cloak, the linen again within the wool as now set
    WK = {o.name: (W_[IDX[o.name]] if o.name in IDX else W_) for o, W_, _ in LAY}
    FKL = {o.name: [tuple(int(i) for i in f) for f in faces_of(o)] for o, _, _ in LAY}
    F_fig = [tuple(int(i) for i in f) for f in faces_of(fig)]
    # the lines out from the body are taken from the body the cloth was made to fall on (the collider drawn in under the scan's
    # jacket), not the figure: by now the figure has lost its trunk under the clothes, and from the chest the nearest of what was
    # left was the neck or an arm, so the lines ran askew; nor the scan's own outline, which over the jacket lies up to 18 mm
    # outside the cloth, so that from within it the lines ran inward. Either way the linen out through the wool on the chest was
    # never set back (the white flecks)
    F_sol = [tuple(int(i) for i in f) for f in faces_of(solid_in)]

    def skin_(Xr, Wg, S):
        M = np.einsum('vg,gab->vab', Wg, S)
        return np.einsum('vab,vb->va', M, np.c_[Xr, np.ones(len(Xr))])[:, :3]

    def keep_within(X_in, X_out, F_out, tb_body, gap, cap=0.5):
        """points of an inner layer that lie outside (or within gap of) the layer over them, along the line from the body, set back
        to gap inside it (never more than cap of the way towards the body); returns how many were moved"""
        to_ = BVHTree.FromPolygons([tuple(v) for v in X_out], F_out); nmv = 0
        for i in range(len(X_in)):
            p_ = Vector(X_in[i]); q_ = tb_body.find_nearest(p_)[0]
            if q_ is None:
                continue
            d_ = p_ - q_; L_ = d_.length
            if L_ < 1e-5 or L_ > 0.45:
                continue
            d_ /= L_
            hit = to_.ray_cast(q_ + d_ * 0.001, d_, L_ + gap)
            if hit[0] is not None:
                t_ = hit[3] + 0.001
                if t_ < L_ + gap:
                    X_in[i] = np.array(q_ + d_ * max(t_ - gap, (1.0 - cap) * L_)); nmv += 1
        return nmv

    def push_out(X_in, tb_body, gap):
        """points within gap of the figure (or a little inside it) set out to gap; only where the point lies over the figure's face,
        within 3 cm: since the figure lost its trunk, from the chest the nearest of it is the cut's edge, and pushed off that edge's
        face the cloth was thrown up to 3 cm askew (over a third of the linen at every frame of talk)"""
        nmv = 0
        for i in range(len(X_in)):
            p_ = Vector(X_in[i]); q_, n_, _, dd = tb_body.find_nearest(p_)
            if q_ is None or dd > 0.03:
                continue
            h_ = (p_ - q_).dot(n_)
            if -0.03 < h_ < gap and abs(h_) >= 0.8 * dd:
                X_in[i] = np.array(p_ + n_ * (gap - h_)); nmv += 1
        return nmv

    # the shade in the folds, under the cloak's edge and at the hems, as a real cloth shows it (the city's own shade pass looks
    # metres around, not centimetres): for each point, the share of its outward half sky that cloth or body hides within
    # SH_R m, averaged over a few moments of each clip written; kept as the cloth's own colour, by which the city multiplies it
    SH_R = float(os.environ.get('CLOTH_SHADE_R', 0.10)); SH_NS = int(os.environ.get('CLOTH_SHADE_T', 6))
    _g = (1 + 5 ** 0.5) / 2; _k = np.arange(16) + 0.5
    _r = np.sqrt(_k / 16); _a = 2 * math.pi * _k / _g      # cosine-weighted directions about +z (a spiral, even in area)
    SH_DIRS = np.stack([_r * np.cos(_a), _r * np.sin(_a), np.sqrt(np.maximum(0, 1 - _r ** 2))], 1)
    SHADE = {o.name: np.zeros(len(BASE[o.name])) for o, _, _ in LAY}; SHADE_N = [0]
    FTRI = {k_: np.array([t_ for f_ in Fk for t_ in ([(f_[0], f_[1], f_[2])] + ([(f_[0], f_[2], f_[3])] if len(f_) == 4 else []))])
            for k_, Fk in FKL.items()}

    def vnormals(X_, F_):
        F_ = np.asarray(F_); nf = np.cross(X_[F_[:, 1]] - X_[F_[:, 0]], X_[F_[:, 2]] - X_[F_[:, 0]])
        vn = np.zeros_like(X_)
        for k_ in range(3):
            np.add.at(vn, F_[:, k_], nf)
        return vn / np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-12)

    def shade_frame(X, Vb):
        Vs = [Vb] + [X[o.name] for o, _, _ in LAY]; Fs = [F_fig] + [FKL[o.name] for o, _, _ in LAY]
        offs = np.cumsum([0] + [len(v) for v in Vs])
        tb_ = BVHTree.FromPolygons([tuple(p_) for p_ in np.concatenate(Vs)],
                                   [tuple(int(i) + int(offs[k_]) for i in f_) for k_, Fk in enumerate(Fs) for f_ in Fk])
        for o, _, _ in LAY:
            Xo = X[o.name]; Nn = vnormals(Xo, FTRI[o.name])
            t1 = np.cross(Nn, np.where(np.abs(Nn[:, :1]) < 0.9, [[1.0, 0, 0]], [[0, 1.0, 0]])); t1 /= np.linalg.norm(t1, axis=1, keepdims=True)
            t2 = np.cross(Nn, t1); hid = np.zeros(len(Xo))
            D = (SH_DIRS[None, :, 0:1] * t1[:, None, :] + SH_DIRS[None, :, 1:2] * t2[:, None, :] + SH_DIRS[None, :, 2:3] * Nn[:, None, :])
            O = Xo + Nn * 0.003
            for i in range(len(Xo)):
                o_ = Vector(O[i])
                for d_ in D[i]:
                    if tb_.ray_cast(o_, Vector(d_), SH_R)[0] is not None:
                        hid[i] += 1
            SHADE[o.name] += 1.0 - hid / len(SH_DIRS)
        SHADE_N[0] += 1

    # a check (CLOTH_POKE_DEBUG=1): at a few frames, how many points of the linen lie outside the wool (along the line from the whole
    # body), after each step from the mend to the packed shapes, to find which step lets them out
    POKE_DBG = os.environ.get('CLOTH_POKE_DEBUG', '0') == '1'
    POKE_F = [int(x_) for x_ in os.environ.get('CLOTH_POKE_FRAMES', '11,35,83').split(',')]; POSE_DBG = {}; POSE_ALL = {}

    def poke_count(tag, getR):
        if not POKE_DBG or len(LAY) < 2:
            return
        nl_, nw_ = LAY[0][0].name, LAY[1][0].name; out_ = []
        for (c_, f_), (S_f, Vs_) in sorted(POSE_DBG.items()):  # (the debug poses)
            tbs_ = BVHTree.FromPolygons([tuple(v) for v in Vs_], F_sol)
            Xl_ = skin_(BASE[nl_] + getR(c_, nl_, f_), WK[nl_], S_f); Xw_ = skin_(BASE[nw_] + getR(c_, nw_, f_), WK[nw_], S_f)
            tw_ = BVHTree.FromPolygons([tuple(v) for v in Xw_], FKL[nw_]); n_o = n_c = 0; dm_ = 0.0; io_ = []
            for i in range(len(Xl_)):
                p_ = Vector(Xl_[i]); q_ = tbs_.find_nearest(p_)[0]
                if q_ is None:
                    continue
                d_ = p_ - q_; L_ = d_.length
                if L_ < 1e-5 or L_ > 0.45:
                    continue
                d_ /= L_; h_ = tw_.ray_cast(q_ + d_ * 0.001, d_, L_ + 0.003)
                if h_[0] is not None:
                    t_ = h_[3] + 0.001
                    if t_ < L_:
                        n_o += 1; dm_ = max(dm_, L_ - t_); io_.append(i)
                    elif t_ < L_ + 0.002:
                        n_c += 1
            from collections import Counter as _Cb
            bb_ = _Cb(GN[int(np.argmax(WK[nl_][i]))] for i in io_).most_common(5)
            out_.append('%s %d: %d out (most %.1f mm), %d within 2 mm [%s]' % (c_, f_, n_o, dm_ * 1000, n_c, ' '.join('%s:%d' % b_ for b_ in bb_)))
        log('   POKE', tag, '|', '; '.join(out_))

    def mend(c):
        lp = LOOPP[c]; n = len(RES_ALL[c][LAY[0][0].name])
        f_sh = set(int(round(x_)) for x_ in np.linspace(0, n - 1, SH_NS, endpoint=False))
        act = run_action(lp + [lp[0]], name='mend_' + c); cnt = {}
        for f in range(n):
            sc.frame_set(f + 1); S_f = skin_mats()
            Vb = ev_local(fig); tb = BVHTree.FromPolygons([tuple(v) for v in Vb], F_fig)
            Vsol_ = ev_local(solid_in); tbs = BVHTree.FromPolygons([tuple(v) for v in Vsol_], F_sol)
            if POKE_DBG and f in POKE_F:
                POSE_DBG[(c, f)] = (S_f.copy(), Vsol_.copy())
            POSE_ALL[(c, f)] = (S_f.copy(), Vsol_.astype(np.float32), np.asarray(Vb, np.float32))
            X = {o.name: skin_(BASE[o.name] + RES_ALL[c][o.name][f], WK[o.name], S_f) for o, _, _ in LAY}
            X0 = {k_: v_.copy() for k_, v_ in X.items()}
            nm = [o.name for o, _, _ in LAY]
            cnt['body'] = cnt.get('body', 0) + push_out(X[nm[0]], tb, 0.004)
            for i_ in range(1, len(nm)):            # the skin left at the neckline came out through the wool (a dark spot)
                cnt['body>' + nm[i_]] = cnt.get('body>' + nm[i_], 0) + push_out(X[nm[i_]], tb, 0.004 + 0.002 * i_)
            for i_ in range(len(nm) - 1):           # gaps wider than the packing's error (99 % within 4 mm)
                cnt[nm[i_]] = cnt.get(nm[i_], 0) + keep_within(X[nm[i_]], X[nm[i_ + 1]], FKL[nm[i_ + 1]], tbs, 0.008)
            if len(nm) > 2:
                cnt[nm[0] + '+'] = cnt.get(nm[0] + '+', 0) + keep_within(X[nm[0]], X[nm[1]], FKL[nm[1]], tbs, 0.008)
            for o, _, _ in LAY:
                if np.any(X[o.name] != X0[o.name]):
                    RES_ALL[c][o.name][f] = (unskin(X[o.name], WK[o.name], S_f) - BASE[o.name]).astype(RES_ALL[c][o.name].dtype)
            if f in f_sh:
                shade_frame(X, Vb)
        use_action(None); bpy.data.actions.remove(act); rest()
        log('   ', c, ': mended over', n, 'frames (points set back, in all):', cnt)
    # the cloth smoothed in time (the simulation's frame-to-frame shiver) before it is mended, not after: smoothed after, the points
    # the mend had set back were carried out again by their neighbours in time (at three moments of talk the linen out through the
    # wool went from 26-41 points, by at most 3.5 mm, to 68-72, by up to 20 mm)
    SIG = {'walk': 1.0}; SIG_D = 2.0
    SMOOTH_FIRST = os.environ.get('CLOTH_SMOOTH_FIRST', '1') == '1'

    def tsmooth(R, sig):
        if sig <= 0:
            return R
        k_ = np.arange(-int(3 * sig) - 1, int(3 * sig) + 2); w_ = np.exp(-0.5 * (k_ / sig) ** 2); w_ /= w_.sum()
        out_ = np.zeros_like(R)
        for kk, ww in zip(k_, w_):
            out_ += ww * np.roll(R, int(kk), axis=0)
        return out_
    if SMOOTH_FIRST:
        for c in ORDER:
            for o, _, _ in LAY:
                RES_ALL[c][o.name] = tsmooth(RES_ALL[c][o.name].astype(np.float64), SIG.get(c, SIG_D)).astype(RES_ALL[c][o.name].dtype)
    t0_ = time.time()
    for c in ORDER:
        mend(c)
    log('   layers mended in', round(time.time() - t0_), 's (with the shade of the folds at', SHADE_N[0], 'moments)')
    SH_K = float(os.environ.get('CLOTH_SHADE_K', 0.75))      # how much of the hidden sky darkens the cloth (the rest is light
    SH_SM = int(os.environ.get('CLOTH_SHADE_SMOOTH', 4))     # the shade evened out over a few neighbours (point by point it was
    for k_ in SHADE:                                         # passed on by the cloth around)            blotchy in the city)
        a_ = SHADE[k_] / max(1, SHADE_N[0])
        E_ = edges_of(bpy.data.objects[k_]) if SH_SM else None
        if E_ is not None and len(E_) and int(E_.max()) < len(a_):
            d_ = np.maximum(np.bincount(E_.ravel(), minlength=len(a_)), 1)
            for _ in range(SH_SM):
                a_ = 0.5 * a_ + 0.5 * (np.bincount(E_[:, 0], a_[E_[:, 1]], len(a_)) + np.bincount(E_[:, 1], a_[E_[:, 0]], len(a_))) / d_
        SHADE[k_] = np.clip(1.0 - SH_K * (1.0 - a_), 0.0, 1.0)
        log('     shade of', k_, ': median', round(float(np.median(SHADE[k_])), 3), '5%', round(float(np.percentile(SHADE[k_], 5)), 3),
            'least', round(float(SHADE[k_].min()), 3))

    poke_count('after the mend', lambda c_, o_, f_: RES_ALL[c_][o_][f_])

    # (off: tried at three moments of talk, it let the linen out through the wool at 157-210 points, by up to 9 cm, against 26-41
    # without it; the wool over a point of the linen at rest can belong to another part, a sleeve over the side of the trunk)
    # the linen under the wool held to it: each of its points that the wool covers (at rest, looking out from the body) moves with
    # the point of the wool over it, at least GLUE_GAP within, and takes that point's skinning; so the packed shapes, which keep any
    # such tie between points exactly, cannot bring it out through the wool (mended frame by frame, the linen still came out through
    # the wool at the neckline by up to 1 cm once packed: white flecks on the chest). Within GLUE_IN of the wool's own edge the tie
    # loosens, so that the linen showing beyond the edge (the collar, the sleeves, the skirt) keeps its own motion
    GLUE = os.environ.get('CLOTH_GLUE', '0') == '1'; GLUE_GAP = float(os.environ.get('CLOTH_GLUE_GAP', 0.006))
    GLUE_IN = float(os.environ.get('CLOTH_GLUE_IN', 0.012)); GLUE_OUT = float(os.environ.get('CLOTH_GLUE_OUT', 0.05))
    GLUE_DIP = float(os.environ.get('CLOTH_GLUE_DIP', 0.006))
    if GLUE and P['sex'] == 'm' and len(LAY) >= 2:
        nl_, nw_ = LAY[0][0].name, LAY[1][0].name
        tbr_ = BVHTree.FromPolygons([tuple(v) for v in SOLID_REST], F_sol)
        Tw_ = np.asarray(FTRI[nw_]); Bw_ = BASE[nw_]; Bl_ = BASE[nl_].copy()
        tw_ = BVHTree.FromPolygons([tuple(v) for v in Bw_], [tuple(int(i) for i in t_) for t_ in Tw_])
        from collections import Counter as _Cn
        ec_ = _Cn(tuple(sorted(e_)) for f_ in FKL[nw_] for e_ in zip(f_, f_[1:] + f_[:1]))
        rim_ = sorted(set(i for e_, k_ in ec_.items() if k_ == 1 for i in e_))
        kr_ = kdtree.KDTree(len(rim_))
        for j_, i_ in enumerate(rim_):
            kr_.insert(Vector(Bw_[i_]), j_)
        kr_.balance()
        gi, gt, gb, gw = [], [], [], []
        for i_ in range(len(Bl_)):
            p_ = Vector(Bl_[i_]); q_ = tbr_.find_nearest(p_)[0]
            if q_ is None:
                continue
            d_ = p_ - q_; L_ = d_.length
            if L_ < 1e-5 or L_ > 0.3:
                continue
            d_ /= L_
            h_ = tw_.ray_cast(q_ + d_ * 0.001, d_, L_ + 0.03)
            if h_[0] is None:
                # beyond the wool's edge (the collar, the sleeve, the skirt): within GLUE_OUT of it, tied to its nearest point of the
                # edge, loosening outward, and drawn a little in toward the body so as to lie beneath the edge (the collar, free,
                # lay over the wool's neckline as the shoulders moved: of the linen seen in front of the wool, two thirds lay
                # beyond its edge at rest, 3 cm at the median)
                co_, j_, dr_ = kr_.find(p_)
                g_ = float(np.clip(1.0 - dr_ / GLUE_OUT, 0.0, 1.0)) if dr_ is not None else 0.0
                if g_ <= 0.0:
                    continue
                Bl_[i_] = np.array(p_ - d_ * min(GLUE_DIP * g_, 0.6 * L_))
                k_r = rim_[j_]; gi.append(i_); gt.append((k_r, k_r, k_r)); gb.append((1.0, 0.0, 0.0)); gw.append(g_)
                continue
            t_ = Tw_[h_[2]]; A_, B_, C_ = Bw_[t_[0]], Bw_[t_[1]], Bw_[t_[2]]; P_ = np.array(h_[0])
            v0, v1, v2 = B_ - A_, C_ - A_, P_ - A_; d00, d01, d11 = v0 @ v0, v0 @ v1, v1 @ v1; d20, d21 = v2 @ v0, v2 @ v1
            den = d00 * d11 - d01 * d01
            if abs(den) < 1e-14:
                continue
            bv = (d11 * d20 - d01 * d21) / den; bw = (d00 * d21 - d01 * d20) / den; bu = 1.0 - bv - bw
            depth = kr_.find(Vector(P_))[2]
            g_ = float(np.clip(depth / GLUE_IN, 0.0, 1.0))
            if g_ <= 0.0:
                continue
            # at least GLUE_GAP within the wool, along the line from the body
            t_hit = h_[3] + 0.001
            if L_ > t_hit - GLUE_GAP:
                Bl_[i_] = np.array(q_ + d_ * max(t_hit - GLUE_GAP, 0.5 * L_))
            gi.append(i_); gt.append(t_); gb.append((bu, bv, bw)); gw.append(g_)
        gi = np.array(gi, np.int64); gt = np.array(gt, np.int64); gb = np.array(gb); gw = np.array(gw)
        if len(gi):
            BASE[nl_][gi] = (1 - gw[:, None]) * BASE[nl_][gi] + gw[:, None] * Bl_[gi]
            Wg_ = np.einsum('pk,pkg->pg', gb, WK[nw_][gt])
            WK[nl_][gi] = top4((1 - gw[:, None]) * WK[nl_][gi] + gw[:, None] * Wg_); give_weights(LAY[0][0], WK[nl_])
            for c in RES_ALL:
                Rw_ = RES_ALL[c][nw_].astype(np.float64); Rl_ = RES_ALL[c][nl_].astype(np.float64)
                Rg_ = np.einsum('pk,tpkc->tpc', gb, Rw_[:, gt])
                Rl_[:, gi] = (1 - gw[None, :, None]) * Rl_[:, gi] + gw[None, :, None] * Rg_
                RES_ALL[c][nl_] = Rl_.astype(RES_ALL[c][nl_].dtype)
            log('   the linen under the wool and by its edge held to it:', len(gi), 'of', len(BASE[nl_]), 'points (wholly', int((gw >= 1.0).sum()), ')')

    poke_count('after the glue', lambda c_, o_, f_: RES_ALL[c_][o_][f_])

    # the principal shapes of the motion: for each clip its own set, taken over all the garments together (so that where two layers
    # lie close their small errors agree and they do not cross); the cloth first smoothed in time over a few frames (the simulation's
    # frame-to-frame shiver, which otherwise takes many shapes), and each clip's own mean drape kept as one more shape held at 1
    KMAX = int(os.environ.get('CLOTH_PCS', 16)); TOL = float(os.environ.get('CLOTH_TOL', 0.004))
    NL = [len(BASE[o.name]) for o, _, _ in LAY]; CUT_ = np.cumsum([0] + NL)
    DC = {}
    for c in ORDER:
        Dc = np.concatenate([tsmooth(RES_ALL[c][o.name].astype(np.float64), 0 if SMOOTH_FIRST else SIG.get(c, SIG_D)).reshape(len(RES_ALL[c][o.name]), -1)
                             for o, _, _ in LAY], 1)
        DC[c] = Dc
    MU = np.mean(np.concatenate([DC[c] for c in ORDER]), 0)
    PCS = {}
    for c in ORDER:
        Dc = DC[c]; mc_ = Dc.mean(0); X_ = Dc - mc_; U, Sv, Vt = np.linalg.svd(X_, full_matrices=False)
        for K in range(4, min(KMAX, len(Sv)) + 1):
            C = X_ @ Vt[:K].T; err = np.linalg.norm((X_ - C @ Vt[:K]).reshape(len(Dc), -1, 3), axis=2)
            if float(np.percentile(err, 99)) <= TOL:
                break
        amp = np.abs(C).max(0) + 1e-9
        PCS[c] = dict(mean=(mc_ - MU), V=Vt[:K] * amp[:, None], C=C / amp[None, :], K=K)
        cum = np.cumsum(Sv ** 2) / max(float((Sv ** 2).sum()), 1e-12)
        log('  ', c, ': the motion of all the garments kept in', K, 'shapes (and its mean drape), holding', round(float(cum[K - 1]) * 100, 2),
            '% of it; left out: median', round(float(np.median(err)) * 1000, 1), 'mm, 99%', round(float(np.percentile(err, 99)) * 1000, 1),
            'mm, most', round(float(err.max()) * 1000, 1), 'mm')
    MUL = {o.name: MU[CUT_[i] * 3:CUT_[i + 1] * 3].reshape(-1, 3) for i, (o, _, _) in enumerate(LAY)}

    # the garments as the city will have them: the mean shape, skinned, and the motion shapes; the linen's band beneath the wool's hem
    # drawn in towards the body by up to 25 mm (hidden there; packed apart, the two layers would otherwise cross)
    INSET = {}
    # (off: since the mend, it only let more of the linen out through the wool: at three moments of talk, 123, 103 and 107 points
    # against 87, 95 and 72 without it; drawn in toward the body at rest, a point moves askew once the body is posed)
    if P['sex'] == 'm' and os.environ.get('CLOTH_INSET', '0') == '1':
        o0 = SEW[0]['ob']; fl_ = np.array([d.co[:] for d in o0.data.shape_keys.key_blocks['flat'].data]); u_, v_ = fl_[:, 0], fl_[:, 2]
        dl = 0.025 * np.clip((v_ - 0.08 * k_h) / 0.12, 0, 1) * (np.abs(u_) <= half_w(SEW[0]['info'], v_) + 1e-6)
        Bp = BASE[o0.name]; off = np.zeros_like(Bp)
        for i in np.nonzero(dl > 0)[0]:
            q_ = np.array(kd_rest.find(Vector(Bp[i]))[0]); d_ = Bp[i] - q_; nd = np.linalg.norm(d_)
            if nd > 1e-6:
                off[i] = -d_ / nd * min(dl[i], 0.6 * nd)
        INSET[o0.name] = off
        log('   the linen drawn in beneath the wool\'s hem at', int((dl > 0).sum()), 'points, by up to', round(float(np.linalg.norm(off, axis=1).max()), 3), 'm')
    _LI = {o.name: i_l for i_l, (o, _, _) in enumerate(LAY)}
    _sl = lambda o_: slice(CUT_[_LI[o_]] * 3, CUT_[_LI[o_] + 1] * 3)
    poke_count('smoothed', lambda c_, o_, f_: DC[c_][f_][_sl(o_)].reshape(-1, 3))
    poke_count('packed', lambda c_, o_, f_: (MU + PCS[c_]['mean'] + PCS[c_]['C'][f_] @ PCS[c_]['V'])[_sl(o_)].reshape(-1, 3))

    # the linen settled under the wool once packed: the packed shapes keep 99 % of the motion within a few millimetres, but where they
    # stray most (the forearms' sleeves, the chest, the thigh) the linen came out through the wool (at three moments of talk at 63-86
    # points, by up to 3 cm: the white flecks). Each point of the linen that comes out, or lies within SETTLE_GAP of the wool's
    # outside, in any frame of the packed motion, is moved for good toward the body, as far as its worst frame needs; the move goes
    # into the clip's own mean drape, which the packing keeps whole, so the shapes cannot undo it. Under the wool, and so hidden
    SETTLE = os.environ.get('CLOTH_SETTLE', '1') == '1'; SETTLE_GAP = float(os.environ.get('CLOTH_SETTLE_GAP', 0.003))
    SETTLE_CAP = float(os.environ.get('CLOTH_SETTLE_CAP', 0.03))
    def settle_apply(P_, o_name, need_, cap):
        o_l = CUT_[_LI[o_name]] * 3; moved_ = []
        for i, lst in need_.items():
            nd0, M0, u0 = max(lst, key=lambda r_: r_[0])
            try:
                dl_ = np.linalg.solve(M0, u0 * nd0)
            except np.linalg.LinAlgError:
                continue
            k_ = 1.0
            for nd1, M1, u1 in lst:
                got_ = float((M1 @ (dl_ * k_)) @ u1)
                if 0 < got_ < nd1:
                    k_ *= nd1 / got_
            dl_ = dl_ * k_; nn_ = np.linalg.norm(dl_)
            if nn_ > cap:
                dl_ *= cap / nn_
            P_['mean'][o_l + 3 * i:o_l + 3 * i + 3] += dl_; moved_.append(min(nn_, cap))
        return np.array(moved_) if moved_ else np.zeros(1)
    if SETTLE and len(LAY) >= 2:
        # the outer layers off the skin left at the neckline (along the skin's own outward line, where they lie over it)
        F_fig2 = [tuple(int(i) for i in f_) for f_ in faces_of(fig)]
        for c in ORDER:
            P_ = PCS[c]
            for i_l in range(1, len(LAY)):
                no_ = LAY[i_l][0].name; need_ = {}; gp_ = 0.003 + 0.002 * i_l
                for f in range(P_['C'].shape[0]):
                    if (c, f) not in POSE_ALL:
                        continue
                    S_f, _, Vb_ = POSE_ALL[(c, f)]; Rf_ = MU + P_['mean'] + P_['C'][f] @ P_['V']
                    Xo_ = skin_(BASE[no_] + Rf_[_sl(no_)].reshape(-1, 3), WK[no_], S_f); Mo_ = np.einsum('vg,gab->vab', WK[no_], S_f)[:, :3, :3]
                    tf_ = BVHTree.FromPolygons([tuple(v) for v in Vb_], F_fig2)
                    for i in range(len(Xo_)):
                        p_ = Vector(Xo_[i]); q_, n_, _, dd = tf_.find_nearest(p_)
                        if q_ is None or dd > 0.03:
                            continue
                        h_ = (p_ - q_).dot(n_)
                        if -0.03 < h_ < gp_ and abs(h_) >= 0.8 * dd:
                            need_.setdefault(i, []).append((gp_ - h_, Mo_[i].copy(), np.array(n_)))
                mv_ = settle_apply(P_, no_, need_, 0.02)
                log('   ', c, ': the', no_, 'settled off the skin at the neckline at', len(need_), 'points, by median', round(float(np.median(mv_)) * 1000, 1),
                    'mm, most', round(float(mv_.max()) * 1000, 1), 'mm')
        # each layer settled under the one over it, the outermost pair first: the wool under the cloak (the red of the wool came out
        # through the cloak at the shoulder and the upper arm, at 1 to 3 cm2 in some frames), then the linen under the wool as it then lies
        for i_in, i_out in [(i_, i_ + 1) for i_ in range(len(LAY) - 2, -1, -1)]:
            nl_, nw_ = LAY[i_in][0].name, LAY[i_out][0].name; o_l = CUT_[_LI[nl_]] * 3
            for c in ORDER:
                P_ = PCS[c]; need_ = {}
                for f in range(P_['C'].shape[0]):
                    if (c, f) not in POSE_ALL:
                        continue
                    S_f, Vs_, _ = POSE_ALL[(c, f)]; Rf_ = MU + P_['mean'] + P_['C'][f] @ P_['V']
                    Xl_ = skin_(BASE[nl_] + Rf_[_sl(nl_)].reshape(-1, 3), WK[nl_], S_f)
                    Xw_ = skin_(BASE[nw_] + Rf_[_sl(nw_)].reshape(-1, 3), WK[nw_], S_f)
                    Ml_ = np.einsum('vg,gab->vab', WK[nl_], S_f)[:, :3, :3]
                    tbs_ = BVHTree.FromPolygons([tuple(v) for v in Vs_], F_sol); tw_ = BVHTree.FromPolygons([tuple(v) for v in Xw_], FKL[nw_])
                    for i in range(len(Xl_)):
                        p_ = Vector(Xl_[i]); q_ = tbs_.find_nearest(p_)[0]
                        if q_ is None:
                            continue
                        d_ = p_ - q_; L_ = d_.length
                        if L_ < 1e-5 or L_ > 0.45:
                            continue
                        d_ /= L_; h_ = tw_.ray_cast(q_ + d_ * 0.001, d_, L_ + SETTLE_GAP + 0.001)
                        if h_[0] is None:
                            continue
                        nd_ = L_ - (h_[3] + 0.001 - SETTLE_GAP)
                        if nd_ > 0:
                            need_.setdefault(i, []).append((nd_, Ml_[i].copy(), -np.array(d_)))
                moved_ = settle_apply(P_, nl_, need_, SETTLE_CAP)
                log('   ', c, ': the', nl_, 'settled under the', nw_, 'at', len(need_), 'points, by median', round(float(np.median(moved_)) * 1000, 1),
                    'mm, most', round(float(moved_.max()) * 1000, 1), 'mm')
        poke_count('settled', lambda c_, o_, f_: (MU + PCS[c_]['mean'] + PCS[c_]['C'][f_] @ PCS[c_]['V'])[_sl(o_)].reshape(-1, 3))
    poke_count('packed, with the inset', lambda c_, o_, f_: (MU + PCS[c_]['mean'] + PCS[c_]['C'][f_] @ PCS[c_]['V'])[_sl(o_)].reshape(-1, 3)
               + INSET.get(o_, 0.0))
    for i_l, (o, W_, _) in enumerate(LAY):
        B_ = BASE[o.name] + MUL[o.name] + INSET.get(o.name, 0.0); sl_ = slice(CUT_[i_l] * 3, CUT_[i_l + 1] * 3)
        if o.data.shape_keys:
            o.shape_key_clear()
        set_basis(o, B_); o.shape_key_add(name='Basis')
        for c in ORDER:
            P_ = PCS[c]
            kb = o.shape_key_add(name='%s_mean' % c, from_mix=False); kb.data.foreach_set('co', (B_ + P_['mean'][sl_].reshape(-1, 3)).astype(np.float32).ravel())
            for k in range(P_['K']):
                kb = o.shape_key_add(name='%s_%02d' % (c, k), from_mix=False)
                kb.data.foreach_set('co', (B_ + P_['V'][k][sl_].reshape(-1, 3)).astype(np.float32).ravel())
                kb.slider_min = -1.0; kb.slider_max = 1.0
        for vg in list(o.vertex_groups):
            if vg.name not in GN:
                o.vertex_groups.remove(vg)
        for m in list(o.modifiers):
            if m.type != 'ARMATURE':
                o.modifiers.remove(m)
        for p_ in o.data.polygons:
            p_.use_smooth = True
        key = o.data.shape_keys; key.animation_data_create()
        for c in ORDER:
            Cc = PCS[c]['C']; n = len(Cc)
            act = bpy.data.actions.new(c + '_' + o.name); key.animation_data.action = act
            for c2 in ORDER:                       # the other clips' shapes held at 0 through this one, its mean drape at 1
                if c2 == c:
                    continue
                for nm_ in ['%s_mean' % c2] + ['%s_%02d' % (c2, k) for k in range(PCS[c2]['K'])]:
                    kb = key.key_blocks[nm_]; kb.value = 0.0; kb.keyframe_insert('value', frame=1); kb.keyframe_insert('value', frame=n + 1)
            kb = key.key_blocks['%s_mean' % c]; kb.value = 1.0; kb.keyframe_insert('value', frame=1); kb.keyframe_insert('value', frame=n + 1)
            for f in range(n + 1):
                row = Cc[f % n]
                for k in range(PCS[c]['K']):
                    kb = key.key_blocks['%s_%02d' % (c, k)]; kb.value = float(row[k]); kb.keyframe_insert('value', frame=f + 1)
            for fc in fcurves_of(act):
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'
            key.animation_data.action = None
            tr = key.animation_data.nla_tracks.new(); tr.name = c; tr.strips.new(c, 1, act)
        for kb in key.key_blocks[1:]:
            kb.value = 0.0
    # the hands at rest (her words, 23 December: "The posture is also really bad"): the scan's fingers stood straight and apart, the
    # rig having given their weight to the hand. Each finger's points are given to its own three bones (the nearest, blended over
    # 12 mm at each knuckle; behind the knuckles the palm stays with the hand), and every loop curls them a little, as a hand hangs
    FINGERS = os.environ.get('CLOTH_FINGERS', '0') == '1'   # (bones: they lie outside the scan's fingers)
    CURL = {1: (6, 10, 14), 2: (12, 22, 12), 3: (16, 26, 14), 4: (20, 30, 16), 5: (24, 34, 18)}   # degrees, joint by joint

    def hands_relaxed():
        rest(); X = ev_world(fig); gi = {g.name: g.index for g in fig.vertex_groups}; MW3 = np.array(rig.matrix_world.to_3x3())
        W = {}                                             # point -> {group: weight}
        for v in fig.data.vertices:
            W[v.index] = {fig.vertex_groups[e.group].name: e.weight for e in v.groups}
        Q = {}; changed = {}
        for s_ in 'LR':
            wr = 'wrist.' + s_
            hand = np.array([i for i, g in W.items() if g.get(wr, 0.0) > 0.5])
            if not len(hand):
                log('   hands: no points on', wr); continue
            segs = [('finger%d-%d.%s' % (k, j, s_), k, j) for k in range(1, 6) for j in range(1, 4)]
            H = np.array([np.array(rig.matrix_world @ rig.data.bones[n_].head_local) for n_, _, _ in segs])
            T = np.array([np.array(rig.matrix_world @ rig.data.bones[n_].tail_local) for n_, _, _ in segs])
            D = T - H; L = np.linalg.norm(D, axis=1); P = X[hand]
            rel = P[:, None, :] - H[None]; along = (rel * D[None]).sum(2) / L[None]
            tt = np.clip(along / L[None], 0, 1); dist = np.linalg.norm(rel - tt[..., None] * D[None], axis=2)
            best = np.argmin(dist, 1); dmin = dist[np.arange(len(P)), best]; sb = along[np.arange(len(P)), best]
            n_in = 0
            for ii, vi in enumerate(hand):
                if dmin[ii] > 0.022:
                    continue
                n_, k, j = segs[best[ii]]; s0 = sb[ii]; Lb = L[best[ii]]
                if s0 < 0.006:
                    w_ = float(np.clip(0.5 + s0 / 0.012, 0, 1)); other = 'finger%d-%d.%s' % (k, j - 1, s_) if j > 1 else None
                elif s0 > Lb - 0.006 and j < 3:
                    w_ = float(np.clip(0.5 + (Lb - s0) / 0.012, 0, 1)); other = 'finger%d-%d.%s' % (k, j + 1, s_)
                else:
                    w_, other = 1.0, None
                if w_ <= 0.0:
                    continue
                old = W[vi]
                if other is None:                          # blended with the hand (or wholly the finger's)
                    new = {g: wt * (1.0 - w_) for g, wt in old.items()} if w_ < 1.0 else {}
                else:
                    new = {other: 1.0 - w_}
                new[n_] = new.get(n_, 0.0) + w_
                W[vi] = {g: wt for g, wt in new.items() if wt > 1e-4}; changed[vi] = True; n_in += 1
            # the palm's side: the thumb's root lies there, off the plane of the wrist and the knuckles
            w0 = np.array(rig.matrix_world @ rig.data.bones[wr].head_local); i0 = H[3]; p0 = H[12]; t0 = H[0]
            nrm = np.cross(i0 - w0, p0 - w0); nrm /= np.linalg.norm(nrm)
            if np.dot(t0 - w0, nrm) < 0:
                nrm = -nrm
            for (n_, k, j), d_ in zip(segs, D):
                ax = np.cross(d_ / np.linalg.norm(d_), nrm); ax /= np.linalg.norm(ax)
                Mb = MW3 @ np.array(rig.data.bones[n_].matrix_local.to_3x3()); al = np.linalg.solve(Mb, ax)
                Q[n_] = Quaternion(Vector(al / np.linalg.norm(al)), math.radians(CURL[k][j - 1]))
            log('   hands:', s_, len(hand), 'points of the hand,', n_in, 'given to the fingers; nearest bone median',
                round(float(np.median(dmin)) * 1000, 1), 'mm, 90%', round(float(np.percentile(dmin, 90)) * 1000, 1), 'mm')
        for vi in changed:
            vi_ = int(vi)
            for g in fig.vertex_groups:
                g.remove([vi_])
            for gname, wt in W[vi].items():
                g = fig.vertex_groups.get(gname) or fig.vertex_groups.new(name=gname); g.add([vi_], float(wt), 'REPLACE')
        return Q
    CURL_Q = hands_relaxed() if FINGERS else {}
    if os.environ.get('CLOTH_HANDS', '1') == '1':          # the fingers bent once, in the mesh, as a hand hangs at rest
        sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[sys.argv.index('--python') + 1])))
        from hands_relax import relax_hands
        relax_hands(fig, rig, log)
    for n_ in sorted(CURL_Q):
        if n_ not in KEYED:
            KEYED.append(n_)

    # the skeleton's clips as run (the arms a little out), in place
    for t_ in list(ad.nla_tracks):
        ad.nla_tracks.remove(t_)
    for c in ORDER:
        lp = [dict(p_, **{n_: (q_, Vector((0.0, 0.0, 0.0))) for n_, q_ in CURL_Q.items()}) for p_ in LOOPP[c]]
        act = run_action(lp + [lp[0]], name=c + '_rig'); use_action(None)
        tr = ad.nla_tracks.new(); tr.name = c; tr.strips.new(c, 1, act)
    rest()

    # pictures for the city: the scan's skin at 2048 (its made neck included), its normals at 1024; plain materials
    def save_img(im, side, path_, noncolor=False):
        # from the pixels in memory (Image.copy() reads the picture again from its file, losing what was painted on it)
        Wi, Hi = im.size; px_ = np.empty(Wi * Hi * 4, np.float32); im.pixels.foreach_get(px_); px_ = px_.reshape(Hi, Wi, 4)
        f_ = max(1, Wi // side)
        if f_ > 1:
            px_ = px_[:Hi // f_ * f_, :Wi // f_ * f_].reshape(Hi // f_, f_, Wi // f_, f_, 4).mean(axis=(1, 3))
        cp = bpy.data.images.new('save_' + os.path.basename(path_), px_.shape[1], px_.shape[0], alpha=False)
        if noncolor:
            cp.colorspace_settings.name = 'Non-Color'
        cp.pixels.foreach_set(np.ascontiguousarray(px_, np.float32).ravel()); cp.filepath_raw = path_; cp.file_format = 'JPEG'
        cp.save(quality=88)
        bpy.data.images.remove(cp); fresh = bpy.data.images.load(path_, check_existing=False)
        if noncolor:
            fresh.colorspace_settings.name = 'Non-Color'
        return fresh
    def texel_mask(sel_v):
        me_ = fig.data; nl_ = len(me_.loops); uv_ = np.empty(nl_ * 2, np.float32); me_.uv_layers[0].data.foreach_get('uv', uv_); uv_ = uv_.reshape(-1, 2)
        Wi, Hi = img0.size; mask = np.zeros((Hi, Wi), bool)
        for p_ in me_.polygons:
            vs = list(p_.vertices)
            if not sel_v[vs].all():
                continue
            uvs = uv_[list(p_.loop_indices)] % 1.0 * [Wi, Hi]
            for k_ in range(1, len(vs) - 1):
                A, B_, C_ = uvs[0], uvs[k_], uvs[k_ + 1]
                x0, x1 = int(max(0, np.floor(min(A[0], B_[0], C_[0])))), int(min(Wi - 1, np.ceil(max(A[0], B_[0], C_[0]))))
                y0, y1 = int(max(0, np.floor(min(A[1], B_[1], C_[1])))), int(min(Hi - 1, np.ceil(max(A[1], B_[1], C_[1]))))
                if x1 < x0 or y1 < y0 or (x1 - x0) * (y1 - y0) > 40000:
                    continue
                gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
                den = (B_[1] - C_[1]) * (A[0] - C_[0]) + (C_[0] - B_[0]) * (A[1] - C_[1])
                if abs(den) < 1e-9:
                    continue
                l1 = ((B_[1] - C_[1]) * (gx - C_[0]) + (C_[0] - B_[0]) * (gy - C_[1])) / den
                l2 = ((C_[1] - A[1]) * (gx - C_[0]) + (A[0] - C_[0]) * (gy - C_[1])) / den
                ins = (l1 >= -0.02) & (l2 >= -0.02) & (1 - l1 - l2 >= -0.02)
                yy, xx = np.nonzero(ins); mask[y0 + yy, x0 + xx] = True
        return mask

    def paint_legs():
        z_ = co_of(fig)[:, 2]; Wi, Hi = img0.size
        PX = np.empty(Wi * Hi * 4, np.float32); img0.pixels.foreach_get(PX); PX = PX.reshape(Hi, Wi, 4)
        mask = texel_mask(z_ < 0.105 * k_h)
        lin = np.clip(PX[mask, :3], 0, 1) ** 2.2; lm = lin @ np.array([0.2126, 0.7152, 0.0722]) * 2.4 + 0.55
        shoe = (np.array(P['shoes']) / 255.0) ** 2.2
        PX[mask, :3] = np.clip(shoe[None, :] * lm[:, None], 0, 1) ** (1 / 2.2)
        skin_v = SKIN[FIG_IDX]; sk_ = np.median(rgb[FIG_IDX][skin_v & (z_ < 1.30 * k_h) & (z_ > 0.5 * k_h)], axis=0)
        legm = texel_mask((z_ >= 0.105 * k_h) & (z_ < 0.52 * k_h) & ~skin_v) & ~mask
        # and the scan's own collar about the neck (above the tunic's neckline) as the bare neck
        nk_ = np.array(rig.matrix_world @ rig.data.bones['neck01'].head_local); hd_ = np.array(rig.matrix_world @ rig.data.bones['head'].head_local)
        cz_ = co_of(fig)
        neck_v = ((cz_[:, 2] > nk_[2] - 0.06) & (cz_[:, 2] < min(nk_[2] + 0.03, hd_[2])) &
                  (np.linalg.norm(cz_[:, :2] - nk_[None, :2], axis=1) < 0.13) & ~skin_v)
        neckm = texel_mask(neck_v) & ~mask & ~legm
        log('   the scan\'s collar about the neck as bare skin:', int(neck_v.sum()), 'points,', int(neckm.sum()), 'texels')
        legm = legm | neckm
        lum = PX[legm, :3] @ np.array([0.3, 0.59, 0.11]); rel_ = lum / max(float(np.median(lum)), 1e-3)
        PX[legm, :3] = np.clip(sk_[None, :] * (1.0 + 0.22 * (np.clip(rel_, 0.4, 1.8) - 1.0))[:, None], 0, 1)
        img0.pixels.foreach_set(PX.ravel()); img0.update()
        nm_ = [n_ for n_ in mat0.node_tree.nodes if n_.type == 'TEX_IMAGE' and n_.image and n_.image.colorspace_settings.name != 'sRGB']
        if nm_ and tuple(nm_[0].image.size) == (Wi, Hi):
            NX = np.empty(Wi * Hi * 4, np.float32); nm_[0].image.pixels.foreach_get(NX); NX = NX.reshape(Hi, Wi, 4)
            NX[legm, :3] = (0.5, 0.5, 1.0); nm_[0].image.pixels.foreach_set(NX.ravel()); nm_[0].image.update()
        log('   the shoes coloured as leather:', int(mask.sum()), 'texels; the trousers below the knee as bare skin', np.round(sk_, 3).tolist(), ':', int(legm.sum()), 'texels')
    paint_legs()
    skin_c = save_img(img0, 2048, os.path.join(TEX, 'skin.jpg'))
    nmaps = [n_ for n_ in mat0.node_tree.nodes if n_.type == 'TEX_IMAGE' and n_.image and n_.image.colorspace_settings.name != 'sRGB']
    skin_n = save_img(nmaps[0].image, 1024, os.path.join(TEX, 'skin_normal.jpg'), True) if nmaps else None

    def plain_mat(name, col, nor, rough, sheen=0.0, nstrength=0.6):
        mat = bpy.data.materials.new(name); mat.use_nodes = True; nt_ = mat.node_tree; nt_.nodes.clear()
        out = nt_.nodes.new('ShaderNodeOutputMaterial'); bs = nt_.nodes.new('ShaderNodeBsdfPrincipled')
        tx = nt_.nodes.new('ShaderNodeTexImage'); tx.image = col; nt_.links.new(tx.outputs['Color'], bs.inputs['Base Color'])
        if nor is not None:
            tn = nt_.nodes.new('ShaderNodeTexImage'); tn.image = nor; nmn = nt_.nodes.new('ShaderNodeNormalMap'); nmn.inputs['Strength'].default_value = nstrength
            nt_.links.new(tn.outputs['Color'], nmn.inputs['Color']); nt_.links.new(nmn.outputs['Normal'], bs.inputs['Normal'])
        bs.inputs['Roughness'].default_value = rough
        try:
            bs.inputs['Sheen Weight'].default_value = sheen; bs.inputs['Sheen Roughness'].default_value = 0.5
        except KeyError:
            pass
        nt_.links.new(bs.outputs['BSDF'], out.inputs['Surface']); return mat
    fig.data.materials.clear(); fig.data.materials.append(plain_mat('skin', skin_c, skin_n, 0.55, 0.0, 0.8))
    done_m = {}
    for o in [l_[0] for l_ in LAY] + RIGID:
        new_m = []
        for m0 in list(o.data.materials):
            if m0.name in done_m:
                new_m.append(done_m[m0.name]); continue
            nm0 = m0.name
            cols = [n_.image for n_ in m0.node_tree.nodes if n_.type == 'TEX_IMAGE' and n_.image.colorspace_settings.name == 'sRGB']
            nors = [n_.image for n_ in m0.node_tree.nodes if n_.type == 'TEX_IMAGE' and n_.image.colorspace_settings.name != 'sRGB']
            bs0 = [n_ for n_ in m0.node_tree.nodes if n_.type == 'BSDF_PRINCIPLED'][0]
            sh0 = bs0.inputs['Sheen Weight'].default_value if 'Sheen Weight' in bs0.inputs else 0.0
            m0.name = nm0 + '_render'
            pm = plain_mat(nm0, cols[0], nors[0] if nors else None, bs0.inputs['Roughness'].default_value, sh0)
            done_m[m0.name] = pm; new_m.append(pm)
        for i_, pm in enumerate(new_m):              # in place: clearing the list would set every face back to the first material
            o.data.materials[i_] = pm
    for o in [fig] + [l_[0] for l_ in LAY] + RIGID:
        if o.data.color_attributes:
            for ca_ in list(o.data.color_attributes):
                o.data.color_attributes.remove(ca_)
    for o, _, _ in LAY:
        sh_ = SHADE.get(o.name)
        if sh_ is None or len(sh_) != len(o.data.vertices):
            log('   (no shade written for', o.name, ')'); continue
        ca = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        ca.data.foreach_set('color', np.stack([sh_, sh_, sh_, np.ones_like(sh_)], 1).astype(np.float32).ravel())
        o.data.color_attributes.active_color = ca; o.data.color_attributes.render_color_index = 0
    for t_ in ad.nla_tracks:
        t_.mute = False
    ad.action = None
    for o in bpy.data.objects:
        o.select_set(o in [rig, fig] + [l_[0] for l_ in LAY] + RIGID)
    glb = os.path.join(OUT, WHO + '_robed.glb')
    bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True, export_apply=False, export_animations=True,
                              export_animation_mode='NLA_TRACKS', export_skins=True, export_all_influences=False, export_morph=True,
                              export_morph_normal=MORPH_N, export_morph_tangent=False, export_image_format='AUTO', export_jpeg_quality=86,
                              export_yup=True, export_force_sampling=True, export_optimize_animation_size=True, export_def_bones=False,
                              export_extras=False, export_cameras=False, export_lights=False, export_vertex_color='ACTIVE')
    info = dict(who=WHO, clips={c: dict(frames=int(CL[c]['frames']), pace=CL[c].get('pace')) for c in ORDER},
                shapes={c: PCS[c]['K'] + 1 for c in ORDER}, points={o.name: len(o.data.vertices) for o in [fig] + [l_[0] for l_ in LAY] + RIGID})
    json.dump(info, open(os.path.join(OUT, WHO + '_robed.json'), 'w'), indent=1)
    if MORPH_N and os.environ.get('CLOTH_FIT_NORMALS', '1') == '1':   # the moving shapes' normals fitted over every frame (fit_normals.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[sys.argv.index('--python') + 1])))
        from fit_normals import fit_morph_normals
        fit_morph_normals(sc, rig, [l_[0] for l_ in LAY], {c: int(CL[c]['frames']) for c in ORDER}, glb, log)
    log('WROTE', glb, os.path.getsize(glb), 'bytes;', info)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, WHO + '_robed.blend'))
    LOOK_CLIP = os.environ.get('CLOTH_LOOK', 'walk')
    if LOOK_CLIP in ORDER:
        shown = [rig, fig] + [l_[0] for l_ in LAY] + RIGID
        for o in bpy.data.objects:
            if o.type == 'MESH' and o not in shown:
                o.hide_render = True
        for tr in ad.nla_tracks:
            tr.mute = tr.name != LOOK_CLIP
        for o, _, _ in LAY:
            for tr in o.data.shape_keys.animation_data.nla_tracks:
                tr.mute = tr.name != LOOK_CLIP
        sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 32; sc.cycles.use_denoising = True
        sc.render.resolution_x = 420; sc.render.resolution_y = 640; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
        w = bpy.data.worlds.new('sky'); w.use_nodes = True; sc.world = w
        bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.42, 0.55, 0.78, 1); bg.inputs[1].default_value = 0.9
        sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(sun)
        sun.data.energy = 4.2; sun.data.angle = math.radians(0.6); sun.data.color = (1.0, 0.95, 0.86); sun.rotation_euler = (math.radians(42), 0, math.radians(-35))
        gm = bpy.data.meshes.new('ground'); gm.from_pydata([(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)], [], [(0, 1, 2, 3)])
        gnd = bpy.data.objects.new('ground', gm); sc.collection.objects.link(gnd)
        gmat = bpy.data.materials.new('stone'); gmat.use_nodes = True
        gmat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.42, 0.36, 0.29, 1); gm.materials.append(gmat)
        cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 70
        Hh = 1.7 * k_h; tgt = Vector((0, 0, Hh * 0.52)); th = math.radians(float(os.environ.get('CLOTH_LOOK_YAW', -60)))
        cam.location = tgt + Vector((math.sin(th) * 4.6, -math.cos(th) * 4.6, 0.05)); cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
        n_ = int(CL[LOOK_CLIP]['frames'])
        for k_ in range(4):
            f_ = 1 + int(round(k_ * n_ / 4.0)); sc.frame_set(f_)
            sc.render.filepath = os.path.join(CHK, '%s_%s_%d.png' % (WHO, LOOK_CLIP, k_)); bpy.ops.render.render(write_still=True)
            log('LOOK', sc.render.filepath, 'frame', f_)
    plant_report(); log('saved')
    sys.exit(0)


if MODE == 'still':
    # the person in the stance made still (each part as it stands), in daylight, from a few sides
    pf = bpy.data.meshes.new_from_object(fig.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    sf = bpy.data.objects.new('still_figure', pf); sc.collection.objects.link(sf)
    still = [sf] + [still_copy(g['ob'], XN[g['name']]) for g in SEW] + [still_copy(outer, XO)] + [still_copy(o, XR[o.name]) for o in RIGID]
    scan_cut(sf, still[1:], N0)
    # cloth has a thickness and no facets: each garment rendered smoothed (two steps of subdivision) and given a thickness of 2 mm
    for so in still[1:len(SEW) + 2]:
        mo = so.modifiers.new('subdiv', 'SUBSURF'); mo.levels = 1; mo.render_levels = 2
        mo = so.modifiers.new('thick', 'SOLIDIFY'); mo.thickness = 0.002; mo.offset = 0.0
    for o in bpy.data.objects:
        if o.type == 'MESH' and o not in still:
            o.hide_render = True
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 48; sc.cycles.use_denoising = True
    sc.render.resolution_x = 620; sc.render.resolution_y = 900; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    w = bpy.data.worlds.new('sky'); w.use_nodes = True; sc.world = w
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.42, 0.55, 0.78, 1); bg.inputs[1].default_value = 0.9
    sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(sun)
    sun.data.energy = 4.2; sun.data.angle = math.radians(0.6); sun.data.color = (1.0, 0.95, 0.86); sun.rotation_euler = (math.radians(42), 0, math.radians(-35))
    gm = bpy.data.meshes.new('ground'); gm.from_pydata([(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)], [], [(0, 1, 2, 3)])
    gnd = bpy.data.objects.new('ground', gm); sc.collection.objects.link(gnd)
    gmat = bpy.data.materials.new('stone'); gmat.use_nodes = True
    gmat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.42, 0.36, 0.29, 1); gm.materials.append(gmat)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 70
    Hh = float(ev_world(fig)[:, 2].max()); c_ = Vector((0, 0, Hh * 0.52))
    for v_ in VIEWS:
        yaw = {'q': -32, 's': -90, 'b': 160, 'f': 0, 'h': -20}[v_]
        d = 4.3 if v_ != 'h' else 1.25; tgt = c_ if v_ != 'h' else Vector((0, 0, Hh * 0.88)); th = math.radians(yaw)
        cam.location = tgt + Vector((math.sin(th) * d, -math.cos(th) * d, 0.05 if v_ != 'h' else 0.0))
        cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(CHK, WHO + '_stance_' + v_ + '.png'); bpy.ops.render.render(write_still=True)
        log('LOOK', sc.render.filepath)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, WHO + '_stance.blend'))
    plant_report(); log('saved')
    sys.exit(0)
