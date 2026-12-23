# flecks2.py (flecks.py with the inner and outer pieces named: -- clip frames yaw inner outer): what the front camera sees of the chest and arms, on a 2 mm grid: the pieces of linen seen there, each with its size and
# what surrounds it. A fleck is a small piece of linen (under 2 cm square) with wool all around it: the linen out through the wool
import bpy, sys, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index('--') + 1:]; clip = a[0]; frames = [int(x) for x in a[1].split(',')]
yaw = float(a[2]) if len(a) > 2 else 0.0
INNER = a[3] if len(a) > 3 else 'linen'; OUTER = a[4] if len(a) > 4 else 'wool'
sc = bpy.context.scene; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for tr in rig.animation_data.nla_tracks:
    tr.mute = tr.name != clip
for o in bpy.data.objects:
    if o.type == 'MESH' and o.data.shape_keys and o.data.shape_keys.animation_data:
        for tr in o.data.shape_keys.animation_data.nla_tracks:
            tr.mute = tr.name != clip
obs = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render and o.name != 'collider' and not o.name.startswith('collider')]
names = [o.name for o in obs]
def ev(o, dg):
    e_ = o.evaluated_get(dg); me = e_.to_mesh(); M = o.matrix_world
    X = [M @ v.co for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]; e_.to_mesh_clear(); return X, F
H = 0.002; xs = np.arange(-0.26, 0.26 + 1e-9, H); zs = np.arange(-0.40, 0.06 + 1e-9, H)
import math
for f in frames:
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    T = []
    for o in obs:
        X, F = ev(o, dg); T.append(BVHTree.FromPolygons(X, F))
    nk = rig.matrix_world @ rig.pose.bones['neck01'].head
    c_, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    fwd = Vector((s_, c_, 0.0)); right = Vector((c_, -s_, 0.0))
    cam = Vector((nk.x, nk.y, 1.55)) - fwd * 1.75
    G = np.full((len(zs), len(xs)), -1, np.int16)
    for iz, z in enumerate(zs):
        for ix, x in enumerate(xs):
            tgt = Vector((nk.x, nk.y, nk.z + z)) + right * x; d = (tgt - cam).normalized(); best = (1e9, -1)
            for k, t in enumerate(T):
                h = t.ray_cast(cam, d, 4.0)
                if h[0] is not None and h[3] < best[0]:
                    best = (h[3], k)
            G[iz, ix] = best[1]
    li = names.index(INNER); wo = names.index(OUTER)
    # connected pieces of linen (4-neighbours)
    lab = np.zeros(G.shape, np.int32); nlab = 0; pieces = []
    for iz in range(G.shape[0]):
        for ix in range(G.shape[1]):
            if G[iz, ix] == li and lab[iz, ix] == 0:
                nlab += 1; st = [(iz, ix)]; lab[iz, ix] = nlab; cells = []
                while st:
                    a_, b_ = st.pop(); cells.append((a_, b_))
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        u, v = a_ + da, b_ + db
                        if 0 <= u < G.shape[0] and 0 <= v < G.shape[1] and G[u, v] == li and lab[u, v] == 0:
                            lab[u, v] = nlab; st.append((u, v))
                nb = {}
                for a_, b_ in cells:
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        u, v = a_ + da, b_ + db
                        if 0 <= u < G.shape[0] and 0 <= v < G.shape[1] and lab[u, v] != nlab:
                            k = int(G[u, v]); nb[k] = nb.get(k, 0) + 1
                tot = max(1, sum(nb.values())); cz = np.mean([zs[c[0]] for c in cells]); cx = np.mean([xs[c[1]] for c in cells])
                pieces.append((len(cells), nb.get(wo, 0) / tot, cx, cz, {names[k] if k >= 0 else 'air': n for k, n in nb.items()}))
    fl = [p for p in pieces if p[0] * H * H * 1e4 < 2.0 and p[1] >= 0.9]
    big = sorted(pieces, key=lambda p: -p[0])[:4]
    print('FLECKS %s %d (yaw %g): %d pieces of linen seen; %d flecks (small, wool all round), %.2f cm2 in all; their places (x, z from the neck, mm2):'
          % (clip, f, yaw, len(pieces), len(fl), sum(p[0] for p in fl) * H * H * 1e4),
          [(round(p[2], 3), round(p[3], 3), int(p[0] * 4)) for p in sorted(fl, key=lambda p: -p[0])[:14]])
    print('FLECKS   the largest pieces (cm2, share of wool around, x, z, what surrounds):',
          [(round(p[0] * H * H * 1e4, 1), round(p[1], 2), round(p[2], 2), round(p[3], 2), p[4]) for p in big])
