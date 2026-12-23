# glb_feet.py: the packed figure as the city gets it, imported; at a time in a clip, the bones' heads and the lowest of each garment
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; path, clip, t = a[0], a[1], float(a[2])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=path)
sc = bpy.context.scene; fps = sc.render.fps / sc.render.fps_base
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
acts = {ac.name: ac for ac in bpy.data.actions}
print('GLBF actions', sorted(acts)[:10], 'fps', fps)
def pick(prefix):
    for n_, ac in acts.items():
        if n_ == prefix or n_.startswith(prefix + '_') or n_.startswith(prefix):
            yield n_, ac
for o in bpy.data.objects:
    ad = o.animation_data if o.type == 'ARMATURE' else (o.data.shape_keys.animation_data if o.type == 'MESH' and o.data.shape_keys else None)
    if ad is None:
        continue
    for tr in ad.nla_tracks:
        tr.mute = not tr.name.startswith(clip)
    ad.action = None
for o in bpy.data.objects:
    ad = o.animation_data if o.type == 'ARMATURE' else (o.data.shape_keys.animation_data if o.type == 'MESH' and o.data.shape_keys else None)
    if ad is not None:
        print('GLBF', o.name, 'tracks', [tr.name for tr in ad.nla_tracks][:6])
f = 1 + t * fps; sc.frame_set(int(f), subframe=f - int(f)); dg = bpy.context.evaluated_depsgraph_get()
for b in ('root', 'upperleg01.L', 'lowerleg01.L', 'foot.L', 'upperleg01.R', 'lowerleg01.R', 'foot.R'):
    if b in arm.pose.bones:
        print('GLBF bone', b, np.round(np.array(arm.matrix_world @ arm.pose.bones[b].head), 3))
for o in bpy.data.objects:
    if o.type == 'MESH':
        e = o.evaluated_get(dg); me = e.to_mesh(); X = np.array([o.matrix_world @ v.co for v in me.vertices]); e.to_mesh_clear()
        print('GLBF mesh %-22s z %.3f..%.3f  x %.3f..%.3f' % (o.name, X[:, 2].min(), X[:, 2].max(), X[:, 0].min(), X[:, 0].max()))
