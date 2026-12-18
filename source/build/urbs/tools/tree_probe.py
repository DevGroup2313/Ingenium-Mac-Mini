"""How a tree's leaves are built: loose parts per material, triangles per part, part sizes. python -I tree_probe.py FILE.blend OBJECT"""
import bpy, sys
import numpy as np
path, name = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(path, link=False) as (src, dst):
    dst.objects = [n for n in src.objects if n == name]
ob = dst.objects[0]; me = ob.data; me.calc_loop_triangles()
nv = len(me.vertices)
tri = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', tri); tri = tri.reshape(-1, 3)
tm = np.zeros(len(me.loop_triangles), np.int32); me.loop_triangles.foreach_get('material_index', tm)
co = np.zeros(nv * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
# union-find over the triangles' vertices
par = np.arange(nv)
def find(a):
    while par[a] != a:
        par[a] = par[par[a]]; a = par[a]
    return a
for a, b, c in tri:
    ra, rb, rc = find(a), find(b), find(c)
    par[rb] = ra; par[rc] = ra
roots = np.array([find(i) for i in range(nv)])
for mi, m in enumerate(me.materials):
    t = tri[tm == mi]
    if not len(t): continue
    r = roots[t[:, 0]]
    u, cnt = np.unique(r, return_counts=True)
    ext = []
    for k in u[:400]:
        vs = np.unique(t[r == k].ravel()); e = co[vs].max(0) - co[vs].min(0); ext.append(np.sort(e)[::-1])
    ext = np.array(ext)
    print('%s: %d tris in %d parts; tris per part median %d max %d; part size median %s' % (m.name, len(t), len(u), np.median(cnt), cnt.max(), np.round(np.median(ext, 0), 3)))
