import bpy, sys, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; clip, t = a[0], float(a[1])
sc = bpy.context.scene; fps = sc.render.fps / sc.render.fps_base; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for o in bpy.data.objects:
    ad = o.animation_data if o.type == 'ARMATURE' else (o.data.shape_keys.animation_data if o.type == 'MESH' and o.data.shape_keys else None)
    if ad is not None:
        for tr in ad.nla_tracks:
            tr.mute = tr.name != clip
st = rig.animation_data.nla_tracks[clip].strips[0]
f = st.frame_start + t * fps; sc.frame_set(int(f), subframe=f - int(f)); dg = bpy.context.evaluated_depsgraph_get()
print('BLB fps', fps, 'strip', st.frame_start, st.frame_end, 'frame', round(f, 2), 'rotation modes', sorted(set(pb.rotation_mode for pb in rig.pose.bones)))
for b in ('root', 'upperleg01.L', 'lowerleg01.L', 'foot.L', 'upperleg01.R', 'lowerleg01.R', 'foot.R'):
    print('BLB bone', b, np.round(np.array(rig.matrix_world @ rig.pose.bones[b].head), 3))
for o in bpy.data.objects:
    if o.type == 'MESH' and not o.hide_render:
        e = o.evaluated_get(dg); me = e.to_mesh(); X = np.array([o.matrix_world @ v.co for v in me.vertices]); e.to_mesh_clear()
        if len(X):
            print('BLB mesh %-22s z %.3f..%.3f  x %.3f..%.3f' % (o.name, X[:, 2].min(), X[:, 2].max(), X[:, 0].min(), X[:, 0].max()))
