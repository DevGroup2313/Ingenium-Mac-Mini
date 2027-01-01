# backface.py: the cloak drawn flat, its outside white and its inside magenta, at a frame, from the front turned by yaw; the share of
# the cloak's pixels where its inside shows, and where they are (rows and columns in the picture)
import bpy, sys, math, numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; clip, f, yaw, out = a[0], int(a[1]), float(a[2]), a[3]
sc = bpy.context.scene; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for o in bpy.data.objects:
    ad = o.animation_data if o.type == 'ARMATURE' else (o.data.shape_keys.animation_data if o.type == 'MESH' and o.data.shape_keys else None)
    if ad is not None:
        for tr in ad.nla_tracks:
            tr.mute = tr.name != clip
sc.frame_set(f + 1); sc.frame_set(f)
def emis(name, col):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o_ = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = col
    nt.links.new(e.outputs[0], o_.inputs[0]); return m, nt, e, o_
mc, nt, _, oo = emis('cloakcheck', (1, 1, 1, 1))
g = nt.nodes.new('ShaderNodeNewGeometry'); mx = nt.nodes.new('ShaderNodeMixShader')
e1 = nt.nodes.new('ShaderNodeEmission'); e1.inputs[0].default_value = (1, 1, 1, 1)
e2 = nt.nodes.new('ShaderNodeEmission'); e2.inputs[0].default_value = (1, 0, 1, 1)
nt.links.new(g.outputs['Backfacing'], mx.inputs[0]); nt.links.new(e1.outputs[0], mx.inputs[1]); nt.links.new(e2.outputs[0], mx.inputs[2])
nt.links.new(mx.outputs[0], oo.inputs[0])
md, _, _, _ = emis('dark', (0.05, 0.05, 0.05, 1))
for o in bpy.data.objects:
    if o.type == 'MESH':
        o.data.materials.clear(); o.data.materials.append(mc if o.name == 'cloak' else md)
        for p in o.data.polygons:
            p.material_index = 0
nk = rig.matrix_world @ rig.pose.bones['neck01'].head
cam_d = bpy.data.cameras.new('c'); cam_d.lens = 50; cam = bpy.data.objects.new('c', cam_d); sc.collection.objects.link(cam); sc.camera = cam
fw = Vector((math.sin(math.radians(yaw)), -math.cos(math.radians(yaw)), 0))     # he faces -y
tgt = Vector((nk.x, nk.y, nk.z - 0.25)); cam.location = tgt - fw * -1.0 * 0 + Vector((-fw.x, -fw.y, 0)) * -1.6
cam.location = tgt + Vector((fw.x, fw.y, 0)) * 1.6
d = (tgt - cam.location).normalized(); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 4; sc.cycles.use_denoising = False; sc.render.filter_size = 0.01
sc.render.resolution_x = 600; sc.render.resolution_y = 600; sc.render.filepath = out
sc.world = bpy.data.worlds.new('w') if sc.world is None else sc.world; sc.world.use_nodes = True
bg = sc.world.node_tree.nodes.get('Background'); bg.inputs[0].default_value = (0, 0, 0, 1)
sc.view_settings.view_transform = 'Standard'
bpy.ops.render.render(write_still=True)
from PIL import Image
A = np.asarray(Image.open(out).convert('RGB')).astype(int)
white = (A[..., 0] > 200) & (A[..., 1] > 200) & (A[..., 2] > 200); mag = (A[..., 0] > 200) & (A[..., 1] < 80) & (A[..., 2] > 200)
ys, xs = np.nonzero(mag)
print('BACKFACE %s f%d yaw %g: cloak pixels %d, inside showing %d (%.1f %%); inside rows %s cols %s' % (clip, f, yaw, int(white.sum() + mag.sum()), int(mag.sum()),
      100 * mag.sum() / max(1, white.sum() + mag.sum()), (ys.min(), ys.max()) if len(ys) else '-', (xs.min(), xs.max()) if len(xs) else '-'))
