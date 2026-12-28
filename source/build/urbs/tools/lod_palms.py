"""The eight palms of export_city.py, each drawn again with fewer faces for the palms far off (Blender's Decimate, collapse), so
the city keeps its hundreds of palms without the cost of every frond at every distance. Reads palms.bin and city.json, writes
palms_lod.bin and adds "palms_lod" to city_web.json.
Usage: bpyenv/bin/python lod_palms.py <outdir> <ratio>"""
import sys, os, json
import numpy as np
import bpy, bmesh
D, RATIO = sys.argv[1], float(sys.argv[2])
man = json.load(open(os.path.join(D, "city.json"))); raw = open(os.path.join(D, "palms.bin"), "rb").read()
web = json.load(open(os.path.join(D, "city_web.json")))
out = open(os.path.join(D, "palms_lod.bin"), "wb"); off = 0; recs = []
for p in man["palms"]:
    nv = p["nv"]
    P = np.frombuffer(raw, np.float32, nv * 3, p["pos"][0]).reshape(-1, 3)
    UV = np.frombuffer(raw, np.float32, nv * 2, p["uv"][0]).reshape(-1, 2)
    M = np.frombuffer(raw, np.uint8, nv, p["mat"][0])
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
    for t in range(nv // 3):
        vs = [bm.verts.new(tuple(map(float, P[3 * t + k]))) for k in range(3)]
        try:
            f = bm.faces.new(vs)
        except ValueError:
            continue
        f.material_index = int(M[3 * t])
        for k, lp in enumerate(f.loops):
            lp[uvl].uv = tuple(map(float, UV[3 * t + k]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
    me = bpy.data.meshes.new(p["name"]); bm.to_mesh(me); bm.free()
    for i in range(4):
        me.materials.append(bpy.data.materials.new("m%d" % i))
    ob = bpy.data.objects.new(p["name"], me); bpy.context.scene.collection.objects.link(ob)
    md = ob.modifiers.new("dec", "DECIMATE"); md.ratio = RATIO; md.use_collapse_triangulate = True
    dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg); m2 = ev.to_mesh()
    m2.calc_loop_triangles()
    uv = m2.uv_layers.active.data if m2.uv_layers.active else None
    Pp = []; N = []; U2 = []; MM = []
    for t in m2.loop_triangles:
        for li in t.loops:
            l = m2.loops[li]; v = m2.vertices[l.vertex_index].co; n = l.normal
            Pp.append((v.x, v.y, v.z)); N.append((n.x, n.y, n.z)); U2.append(tuple(uv[li].uv) if uv else (0.0, 0.0)); MM.append(t.material_index)
    rec = {"name": p["name"], "nv": len(Pp)}
    for nm, a in (("pos", np.array(Pp, np.float32)), ("nrm", np.array(N, np.float32)), ("uv", np.array(U2, np.float32)), ("mat", np.array(MM, np.uint8))):
        b = a.tobytes(); rec[nm] = [off, len(b)]; out.write(b); off += len(b)
        pad = (-off) % 4
        if pad: out.write(b"\0" * pad); off += pad
    recs.append(rec); ev.to_mesh_clear()
    print(p["name"], nv // 3, "->", len(Pp) // 3, "triangles", flush=True)
out.close()
web["palms"] = man["palms"]; web["palms_lod"] = recs
json.dump(web, open(os.path.join(D, "city_web.json"), "w"))
print("palms_lod.bin %.2f MB" % (off / 1e6))
