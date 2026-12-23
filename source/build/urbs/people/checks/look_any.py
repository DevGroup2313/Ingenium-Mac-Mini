# look_any.py: the saved robed figure rendered as the cloth checks are (Cycles), one clip, some frames, from a given side and height
import bpy, sys, math, os
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; clip, frames, yaw, eye, out = a[0], [int(x) for x in a[1].split(',')], float(a[2]), float(a[3]), a[4]
dist = float(a[5]) if len(a) > 5 else 1.75
sc = bpy.context.scene; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for tr in rig.animation_data.nla_tracks:
    tr.mute = tr.name != clip
for o in bpy.data.objects:
    if o.type == 'MESH' and o.data.shape_keys and o.data.shape_keys.animation_data:
        for tr in o.data.shape_keys.animation_data.nla_tracks:
            tr.mute = tr.name != clip
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 32; sc.cycles.use_denoising = True
sc.render.resolution_x = 420; sc.render.resolution_y = 640; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
w = bpy.data.worlds.new('sky'); w.use_nodes = True; sc.world = w
bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.42, 0.55, 0.78, 1); bg.inputs[1].default_value = 0.9
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(sun)
sun.data.energy = 4.2; sun.data.angle = math.radians(0.6); sun.data.color = (1.0, 0.95, 0.86); sun.rotation_euler = (math.radians(42), 0, math.radians(-35))
gm = bpy.data.meshes.new('ground'); gm.from_pydata([(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)], [], [(0, 1, 2, 3)])
gnd = bpy.data.objects.new('ground', gm); sc.collection.objects.link(gnd)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.angle = math.radians(62)
tgt = Vector((0, 0, 0.98)); th = math.radians(yaw)
cam.location = Vector((math.sin(th) * dist, -math.cos(th) * dist, eye)); cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
for f in frames:
    sc.frame_set(f); sc.render.filepath = '%s_%d.png' % (out, f); bpy.ops.render.render(write_still=True); print('LOOKANY', sc.render.filepath)
