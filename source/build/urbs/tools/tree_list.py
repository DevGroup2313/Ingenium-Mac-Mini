"""List what a downloaded .blend holds (objects, their triangles, materials and image files), reading it as a library: nothing in
it runs. python -I tree_list.py FILE.blend"""
import bpy, sys
path = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(path, link=False) as (src, dst):
    dst.objects = list(src.objects)
for ob in dst.objects:
    if ob is None or ob.type != 'MESH':
        print('  (other)', getattr(ob, 'name', None), getattr(ob, 'type', None)); continue
    me = ob.data; me.calc_loop_triangles()
    mats = [m.name if m else None for m in me.materials]
    dims = tuple(round(d, 2) for d in ob.dimensions)
    print('%-40s tris %8d verts %8d dims %s mats %s' % (ob.name, len(me.loop_triangles), len(me.vertices), dims, mats))
for m in bpy.data.materials:
    imgs = [n.image.filepath for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image] if m.use_nodes else []
    print('material', m.name, 'blend', getattr(m, 'blend_method', None), imgs)
