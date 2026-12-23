# self_x.py: at frames of a clip, where the cloak passes through itself (pairs of its faces that cross, not sharing a point)
import bpy, sys, numpy as np
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index('--') + 1:]; clip = a[0]; frames = [int(x) for x in a[1].split(',')]; name = a[2] if len(a) > 2 else 'cloak'
sc = bpy.context.scene; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for o in bpy.data.objects:
    ad = o.animation_data if o.type == 'ARMATURE' else (o.data.shape_keys.animation_data if o.type == 'MESH' and o.data.shape_keys else None)
    if ad is not None:
        for tr in ad.nla_tracks:
            tr.mute = tr.name != clip
ob = bpy.data.objects[name]; sc.frame_set(frames[0] + 1)
for f in frames:
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles()
    X = [ob.matrix_world @ v.co for v in me.vertices]; T = [tuple(t.vertices) for t in me.loop_triangles]; e.to_mesh_clear()
    bt = BVHTree.FromPolygons(X, T, all_triangles=True); pr = bt.overlap(bt)
    bad = [(i, j) for i, j in pr if i < j and not (set(T[i]) & set(T[j]))]
    nk = np.array(rig.matrix_world @ rig.pose.bones['neck01'].head)
    if bad:
        C = np.array([np.mean([np.array(X[k]) for k in T[i]], 0) for i, _ in bad]) - nk
        sd = np.array(rig.matrix_world @ rig.pose.bones['upperleg01.L'].head) - np.array(rig.matrix_world @ rig.pose.bones['upperleg01.R'].head); sd[2] = 0; sd /= np.linalg.norm(sd)
        u = C @ sd
        print('SELFX %s f%d %s: %d crossing pairs of %d faces; on his left %d, right %d; height below the neck: median %.2f m, range %.2f..%.2f' % (
            clip, f, name, len(bad), len(T), int((u > 0.05).sum()), int((u < -0.05).sum()), -np.median(C[:, 2]), -C[:, 2].max(), -C[:, 2].min()))
    else:
        print('SELFX %s f%d %s: none of %d faces cross' % (clip, f, name, len(T)))
