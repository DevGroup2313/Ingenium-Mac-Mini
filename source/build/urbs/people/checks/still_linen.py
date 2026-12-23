# still_linen.py: the long linen tunic and the wool at rest: by height, how full the cloth is (the round of its outline, seen from
# above) against the legs, and how far it stands off them
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
fig = bpy.data.objects['still_figure']
Vf = [fig.matrix_world @ v.co for v in fig.data.vertices]; tf = BVHTree.FromPolygons(Vf, [tuple(p.vertices) for p in fig.data.polygons])
Vfa = np.array(Vf)
def hull_perim(P):
    P = sorted(set(map(tuple, np.round(P, 4))))
    if len(P) < 3:
        return 0.0
    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo = []; up = []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    h = np.array(lo[:-1] + up[:-1]); return float(np.linalg.norm(h - np.roll(h, 1, 0), axis=1).sum())
for name in ('still_linen', 'still_wool'):
    o = bpy.data.objects.get(name)
    if o is None:
        continue
    X = np.array([o.matrix_world @ v.co for v in o.data.vertices]); z0 = X[:, 2].min()
    print('LINEN %s: hem at %.2f m' % (name, z0))
    for lo_, hi_ in ((z0, z0 + 0.05), (0.25, 0.35), (0.45, 0.55), (0.65, 0.75), (0.85, 0.95)):
        m = (X[:, 2] >= lo_) & (X[:, 2] < hi_)
        if m.sum() < 10:
            continue
        mb = (Vfa[:, 2] >= lo_) & (Vfa[:, 2] < hi_)
        d = np.array([tf.find_nearest(Vector(p))[3] for p in X[m]])
        print('LINEN   %.2f-%.2f m: the cloth round %.2f m against the legs %.2f m; off them: median %.1f cm, 90%% %.1f cm' % (
            lo_, hi_, hull_perim(X[m][:, :2]), hull_perim(Vfa[mb][:, :2]) if mb.sum() > 3 else 0, np.median(d) * 100, np.percentile(d, 90) * 100))
