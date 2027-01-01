# feet2.py: each foot's lowest point, heel and toe (mm off the ground) over a clip, each point given to the nearer ankle,
# heel and toe taken along that foot's own length; with the ankle's height and the foot's tilt from level
import bpy, sys, math, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; clip = a[0]; step = int(a[1]) if len(a) > 1 else 4; only = [int(x) for x in a[2].split(',')] if len(a) > 2 else None
sc = bpy.context.scene; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for tr in rig.animation_data.nla_tracks:
    tr.mute = tr.name != clip
st = rig.animation_data.nla_tracks[clip].strips[0]; f0, f1 = int(st.frame_start), int(st.frame_end)
fig = [o for o in bpy.data.objects if o.type == 'MESH' and 'figure' in o.name][0]
MW = np.array(rig.matrix_world); rows = []
sc.frame_set(f0 + 1); sc.frame_set(f0)
for f in (only or range(f0, f1 + 1, step)):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); e = fig.evaluated_get(dg); me = e.to_mesh()
    X = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', X); e.to_mesh_clear(); X = X.reshape(-1, 3)
    X = (np.array(fig.matrix_world) @ np.c_[X, np.ones(len(X))].T).T[:, :3]
    low = X[X[:, 2] < 0.16]; out = []
    H = {s: (MW @ np.r_[np.array(rig.pose.bones['foot.' + s].head), 1])[:3] for s in 'LR'}
    T = {s: (MW @ np.r_[np.array(rig.pose.bones['foot.' + s].tail), 1])[:3] for s in 'LR'}
    dl = np.linalg.norm(low[:, :2] - H['L'][:2], axis=1); dr = np.linalg.norm(low[:, :2] - H['R'][:2], axis=1)
    for s, m in (('L', dl < dr), ('R', dr <= dl)):
        s_ = low[m]; d = T[s][:2] - H[s][:2]; d /= np.linalg.norm(d); u = (s_[:, :2] - H[s][:2]) @ d
        heel = s_[u < np.percentile(u, 15)]; toe = s_[u > np.percentile(u, 85)]
        ax = T[s] - H[s]; pitch = math.degrees(math.atan2(ax[2], np.hypot(ax[0], ax[1])))
        out.append('%s low %3.0f heel %3.0f toe %3.0f ankle %3.0f pitch %+5.1f' % (s, 1000 * s_[:, 2].min(), 1000 * heel[:, 2].min(), 1000 * toe[:, 2].min(), 1000 * H[s][2], pitch))
    rows.append('f%3d %s' % (f, ' | '.join(out)))
print('FEET2', clip, f0, f1); print('\n'.join(rows))
