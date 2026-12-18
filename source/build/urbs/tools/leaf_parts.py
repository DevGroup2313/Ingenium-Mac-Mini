"""How each species' leaf parts lie on its leaf sheet: vertices per part, and the part's area in the sheet against its box."""
import bpy, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
DL = sys.argv[-1]
for sp, obn in (('othonna_cerarioides', 'othonna_cerarioides_a_LOD1'), ('searsia_burchellii', 'searsia_burchellii_medium_LOD1'), ('island_tree_01', 'island_tree_01_LOD1')):
    with bpy.data.libraries.load(f'{DL}/{sp}_blend/{sp}_1k.blend', link=False) as (src, dst):
        dst.objects = [obn]
    ob = dst.objects[0]; me = ob.data; me.calc_loop_triangles()
    nt = len(me.loop_triangles)
    tv = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('vertices', tv); tv = tv.reshape(-1, 3)
    tl = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('loops', tl); tl = tl.reshape(-1, 3)
    tm = np.empty(nt, np.int32); me.loop_triangles.foreach_get('material_index', tm)
    uv = np.zeros(len(me.loops) * 2, np.float32); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    names = [m.name for m in me.materials]
    for mi, nm in enumerate(names):
        sel = tm == mi
        t = tv[sel]; l = tl[sel]
        if not len(t):
            continue
        g = coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), shape=(len(me.vertices),) * 2)
        _, lab = connected_components(g, directed=False)
        part = lab[t[:, 0]]
        ids, cnt = np.unique(part, return_counts=True)
        # area ratio for 300 parts
        rs = []
        for pid in ids[:300]:
            tri = np.nonzero(part == pid)[0]
            q = uv[l[tri]]                       # (k, 3, 2)
            e1 = q[:, 1] - q[:, 0]; e2 = q[:, 2] - q[:, 0]; a = 0.5 * np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]).sum()
            box = np.prod(q.reshape(-1, 2).max(0) - q.reshape(-1, 2).min(0))
            rs.append(a / max(box, 1e-12))
        print(sp, nm, 'tris', len(t), 'parts', len(ids), 'tris/part median', np.median(cnt), 'uv area / box: median %.2f, 10%% %.2f' % (np.median(rs), np.percentile(rs, 10)))
