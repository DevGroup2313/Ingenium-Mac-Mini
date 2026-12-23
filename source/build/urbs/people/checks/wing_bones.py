# wing_full.py: over frames of a clip, how far the cloak reaches beyond the shoulders and arms, each side, at heights below its top
# (in the body's own frame: across from the right hip to the left), cm; and its points' share lying level
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; clip = a[0]; frames = [int(x) for x in a[1].split(',')]
sc = bpy.context.scene; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for o in bpy.data.objects:
    ad = o.animation_data if o.type == 'ARMATURE' else (o.data.shape_keys.animation_data if o.type == 'MESH' and o.data.shape_keys else None)
    if ad is not None:
        for tr in ad.nla_tracks:
            tr.mute = tr.name != clip
cl = bpy.data.objects['cloak']; fig = [o for o in bpy.data.objects if o.type == 'MESH' and 'figure' in o.name][0]
def ev(o):
    dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg); me = e.to_mesh()
    X = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', X); e.to_mesh_clear(); X = X.reshape(-1, 3)
    return (np.array(o.matrix_world) @ np.c_[X, np.ones(len(X))].T).T[:, :3]
sc.frame_set(frames[0] + 1)
for f in frames:
    sc.frame_set(f); C = ev(cl); Fb = ev(fig)
    W = lambda b: np.array(rig.matrix_world @ rig.pose.bones[b].head)
    sd = W('upperleg01.L') - W('upperleg01.R'); sd[2] = 0; sd /= np.linalg.norm(sd); mid = (W('upperleg01.L') + W('upperleg01.R')) / 2
    zt = float(C[:, 2].max()); u_c = (C - mid) @ sd; u_b = (Fb - mid) @ sd
    # the arms as their bones, 5 cm round (the skin under the clothes is taken away in this file, so the mesh cannot be the measure)
    P = []
    for s_ in 'LR':
        for bn in ('shoulder01.', 'upperarm01.', 'upperarm02.', 'lowerarm01.', 'lowerarm02.'):
            if bn + s_ in rig.pose.bones:
                pb = rig.pose.bones[bn + s_]; h_ = np.array(rig.matrix_world @ pb.head); t_ = np.array(rig.matrix_world @ pb.tail)
                P += [h_ + (t_ - h_) * k for k in np.linspace(0, 1, 9)]
    P = np.array(P); u_p = (P - mid) @ sd; RAD = 0.05; row = []
    for lo in (0.05, 0.12, 0.20, 0.28, 0.36):
        zc = zt - lo; m = np.abs(C[:, 2] - zc) < 0.03; mp = np.abs(P[:, 2] - zc) < 0.08
        if m.sum() < 5 or mp.sum() < 2:
            continue
        L = 100 * (u_c[m].max() - (u_p[mp].max() + RAD)); R = 100 * (-u_c[m].min() - (-u_p[mp].min() + RAD))
        row.append('%.2f: L %+.1f R %+.1f' % (lo, L, R))
    print('WINGB %s f%d top %.2f m | %s' % (clip, f, zt, '; '.join(row)))
