# crumple_full.py: at frames of a clip, how sharply each garment's surface bends between neighbouring faces (the angle between their
# normals): median, 90 %, and the share of edges over 30 and 45 degrees; for the meshes as the city gets them (with their shapes)
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; clip = a[0]; frames = [int(x) for x in a[1].split(',')]
sc = bpy.context.scene
for o in bpy.data.objects:
    ad = o.animation_data if o.type == 'ARMATURE' else (o.data.shape_keys.animation_data if o.type == 'MESH' and o.data.shape_keys else None)
    if ad is not None:
        for tr in ad.nla_tracks:
            tr.mute = tr.name != clip
sc.frame_set(frames[0] + 1)
for f in frames:
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    for o in bpy.data.objects:
        if o.type != 'MESH' or o.name not in ('cloak', 'wool', 'linen', 'cloak_sub'):
            continue
        e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles()
        X = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', X); X = X.reshape(-1, 3)
        P = [tuple(p.vertices) for p in me.polygons]; N = np.empty(len(me.polygons) * 3); me.polygons.foreach_get('normal', N); N = N.reshape(-1, 3)
        ed = {}
        for i, p in enumerate(P):
            for k in range(len(p)):
                key = tuple(sorted((p[k], p[(k + 1) % len(p)]))); ed.setdefault(key, []).append(i)
        ang = np.array([np.degrees(np.arccos(np.clip(N[v[0]] @ N[v[1]], -1, 1))) for v in ed.values() if len(v) == 2])
        el = np.array([np.linalg.norm(X[k[0]] - X[k[1]]) for k in ed.keys()])
        print('CRUMPLE %s f%d %-6s faces %5d edge %.1f mm | median %.1f deg, 90%% %.1f, over 30: %.1f %%, over 45: %.1f %%' % (
            clip, f, o.name, len(P), 1000 * np.median(el), np.median(ang), np.percentile(ang, 90), 100 * (ang > 30).mean(), 100 * (ang > 45).mean()))
        e.to_mesh_clear()
