"""Export the Home header's Babylon (babylon7.py, the city as built for Cycles) as raw geometry for the live city (Urbs).
Runs babylon7.py up to the plants, makes its eight palms, and writes:
  city.bin: per chunk, positions (float32, three.js axes: x, y up, z = -Blender y), indices (uint32), per-vertex material id and part id
  palms.bin: the eight palm variants (positions, normals, uvs, material id), and the instances of every plant kind
  city.json: the manifest (chunks, materials, plant instances, lights by night, the ground's extent)
Usage: bpyenv/bin/python export_city.py <outdir>"""
import sys, os, json, struct, math, time
OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "babylon7.py"), encoding="utf-8").read()
cut = src.index("# ------------------------------------------------------------------ the plants")
code = src[:cut] + '''
PALMS = bpy.data.collections.new("palms"); HIDE.children.link(PALMS)
for i in range(8):
    L.palm_mesh("palm%d" % i, random.Random(100 + i), R.uniform(9.0, 15.5), PALM_MATS, PALMS, i)
'''

# ------------------------------------------------------------------ for Urbs only (the header's own picture is made as before)
# The owner's words on the walkable city (18 December 2026): "THE TREES LOOK WEIRD AND UNNATURAL WHY ARE THEY RANDOMLY COMING OUT OF
# CONCRETE". The header's planting was made to be seen from across the river; walked through, its trees stood on the paving and in the
# houses. So here every tree stands in earth: the gate square's palms in two long beds with a kerb of baked brick, the bushes in a border
# round each pool (now with still water in it), the garden quay's palms in beds of their own, a palace tree in its own bed; a tree left
# on the paving, in a house or in a lane too narrow for it is taken away; and outside the Hanging Gardens the olives and cypresses become
# date palms, the tree of the Babylonian plain (Herodotus 1.193: palms over the whole plain, and no olive).
REC = """
_BOXES = []
_box0 = B.box
def _box_rec(*a, **k):
    yaw = k.get("yaw", a[8] if len(a) > 8 else 0.0)
    _BOXES.append((a[0], a[1], a[2], a[3], a[4], a[5], a[6], yaw))
    return _box0(*a, **k)
B.box = _box_rec
"""
PLANT = """
import math as _m
_R2 = random.Random(77)
_SOFT = {"soil", "paving", "leafvine", "window", "dark", "cloth", "rug", "skin", "robe", "flame", "sail", "gold", "stain", "bitumen"}
def _bed(x0, x1, y0, y1, k=0.32, hgt=0.10):
    hid = B.next_id()
    B.box((x0 + x1) / 2, (y0 + y1) / 2, ZC, x1 - x0 - 2 * k, y1 - y0 - 2 * k, hgt, "soil", hid)
    for (cx, cy, w, d) in (((x0 + x1) / 2, y0 + k / 2, x1 - x0, k), ((x0 + x1) / 2, y1 - k / 2, x1 - x0, k),
                           (x0 + k / 2, (y0 + y1) / 2, k, y1 - y0 - 2 * k), (x1 - k / 2, (y0 + y1) / 2, k, y1 - y0 - 2 * k)):
        B.box(cx, cy, ZC, w, d, hgt + 0.16, "quay", hid, bevel=0.03)
    return (x0 + k, x1 - k, y0 + k, y1 - k)
BEDS = []; POOLS = []
_y1 = 280.0
for side in (SQ[0] + 4.0, SQ[1] - 4.0):                      # the gate square: two long beds, broken by the pools' borders
    BEDS.append(_bed(side - 1.7, side + 1.7, FRONT + 2.0, _y1 - 46.2))
    BEDS.append(_bed(side - 1.7, side + 1.7, _y1 - 33.8, _y1 - 6.0))
for sx in (SQ[0] + 9.0, SQ[1] - 9.0):                         # each pool: a border of earth round it, and its water
    BEDS.append(_bed(sx - 5.6, sx + 5.6, _y1 - 45.6, _y1 - 34.4))
    B.box(sx, _y1 - 40.0, ZC + 0.47, 6.1, 6.1, 0.15, "bitumen", B.next_id())
    POOLS.append((sx, _y1 - 40.0, ZC + 0.62, 6.1))
for side in (GQ[0] + 3.5, GQ[1] - 3.5):                       # the garden quay's two rows of palms
    BEDS.append(_bed(side - 1.7, side + 1.7, FRONT + 2.0, GA[2] - 3.0))
_GRID = {}
for _i, _b in enumerate(_BOXES):
    if _b[6] in _SOFT or _b[5] < 0.8:
        continue
    _rr = 0.5 * _m.hypot(_b[3], _b[4])
    for _gx in range(int(_m.floor((_b[0] - _rr) / 10.0)), int(_m.floor((_b[0] + _rr) / 10.0)) + 1):
        for _gy in range(int(_m.floor((_b[1] - _rr) / 10.0)), int(_m.floor((_b[1] + _rr) / 10.0)) + 1):
            _GRID.setdefault((_gx, _gy), []).append(_i)
def _inside(px, py, r, b):
    dx, dy = px - b[0], py - b[1]; c, s = _m.cos(-b[7]), _m.sin(-b[7])
    lx, ly = dx * c - dy * s, dx * s + dy * c
    return abs(lx) < b[3] / 2 + r and abs(ly) < b[4] / 2 + r
def _blocked(px, py, pz, r):
    seen = set()
    for gx in range(int(_m.floor((px - r) / 10.0)), int(_m.floor((px + r) / 10.0)) + 1):
        for gy in range(int(_m.floor((py - r) / 10.0)), int(_m.floor((py + r) / 10.0)) + 1):
            for i in _GRID.get((gx, gy), ()):
                if i in seen:
                    continue
                seen.add(i); b = _BOXES[i]
                if b[2] > pz + 3.0 or b[2] + b[5] < pz + 0.3:
                    continue
                if _inside(px, py, r, b):
                    return True
    return False
_SOILB = [b for b in _BOXES if b[6] == "soil"]
def _on_soil(px, py, pz):
    for b in _SOILB:
        if abs(b[2] + b[5] - pz) < 0.6 and _inside(px, py, 0.0, b):
            return True
    return False
_PAVB = [b for b in _BOXES if b[6] == "paving"]
def _on_pave(px, py, pz):
    for b in _PAVB:
        if abs(b[2] + b[5] - pz) < 0.6 and _inside(px, py, 0.0, b):
            return True
    return False
def _free(nb):
    return not any(nb[0] < b[1] + 0.6 and b[0] - 0.6 < nb[1] and nb[2] < b[3] + 0.6 and b[2] - 0.6 < nb[3] for b in BEDS)
def _in(q, px, py, m=0.0):
    return q[0] - m < px < q[1] + m and q[2] - m < py < q[3] + m
_kept = {k: [] for k in ("palm", "olive", "cypress", "bush")}; _gone = {}; _made = 0
for _k in ("palm", "olive", "cypress", "bush"):
    for _p in PTS[_k]:
        px, py, pz = _p[0]
        r = {"palm": 0.7, "olive": 1.5, "cypress": 1.0, "bush": 0.6}[_k]
        if _on_soil(px, py, pz) or any(_in(b, px, py) for b in BEDS):
            _kept[_k].append(_p); continue                                   # in earth already
        if any(_in(f, px, py, 1.0) for f in FLAT[:2]) or _in(FLAT[3], px, py, 2.0):
            _gone[_k] = _gone.get(_k, 0) + 1; continue                          # the gate square, the garden quay: their rows only; no tree in Etemenanki's court
        if _on_pave(px, py, pz) or _in(FLAT[2], px, py, -1.0):                  # the river walk, the palace court: a bed of its own, or none
            h = 1.25 if _k == "palm" else 1.7
            nb = (px - h, px + h, py - h, py + h)
            if _k != "bush" and not _blocked(px, py, pz, h + 0.4) and _free(nb):
                BEDS.append(_bed(*nb))
                if _k == "palm":
                    _kept[_k].append(_p)
                else:
                    _kept["palm"].append(((px, py, pz), (0, 0, _R2.uniform(0, 6.283)), (_R2.uniform(0.95, 1.3),) * 3, _R2.randrange(8))); _made += 1
                continue
            _gone[_k] = _gone.get(_k, 0) + 1; continue
        if _blocked(px, py, pz, r + (1.8 if _k in ("palm", "bush") else 2.4)):
            _gone[_k] = _gone.get(_k, 0) + 1; continue                          # in a house, or in a lane too narrow
        if _k in ("olive", "cypress"):                                          # outside the gardens: a date palm
            _kept["palm"].append(((px, py, pz), (0, 0, _R2.uniform(0, 6.283)), (_R2.uniform(0.95, 1.35),) * 3, _R2.randrange(8))); _made += 1
            continue
        _kept[_k].append(_p)
for _k in _kept:
    PTS[_k][:] = _kept[_k]
print("URBS planting: beds", len(BEDS), "taken away", _gone, "olives and cypresses made palms", _made,
      "now", {k: len(PTS[k]) for k in _kept}, flush=True)
"""
# The arches. For the header, seen from across the river, each arched opening was a stack of four dark blocks narrowing upward;
# walked up to, their stepped edges looked jagged. Babylon's arches were true round arches of baked brick (the Ishtar Gate's passage
# among them), so here each is one thin solid with a half-circle head. Each arch is its own part (its own number, far above the
# houses' numbers, so no house changes colour), so the room seen through it has its floor at the arch's own sill.
ARCH = """
_ARCH_N = [0]
def _arch(pt, cx, z0, w, hs, t, mat="dark", seg=18):
    r = w / 2.0
    ol = [(cx - r, z0), (cx + r, z0), (cx + r, z0 + hs)]
    for i in range(1, seg):
        a = math.pi * i / seg
        ol.append((cx + r * math.cos(a), z0 + hs + r * math.sin(a)))
    ol.append((cx - r, z0 + hs))
    bm = B.bm
    fr = [bm.verts.new(pt(lx, 0.0, z)) for (lx, z) in ol]
    bk = [bm.verts.new(pt(lx, t, z)) for (lx, z) in ol]
    fs = [bm.faces.new(fr), bm.faces.new(list(reversed(bk)))]
    for i in range(len(ol)):
        j = (i + 1) % len(ol)
        fs.append(bm.faces.new([fr[i], bk[i], bk[j], fr[j]]))
    _ARCH_N[0] += 1
    B._tag(fs, mat, 2000000 + _ARCH_N[0])
    return fs
"""
SWAPS = [
    # a house's arcade on its top floor
    ("""                for ww, zo, hh in ((1.15, 0.0, 1.55), (0.95, 1.55, 0.22), (0.66, 1.77, 0.18), (0.32, 1.95, 0.14)):
                    bx(ax, fy(za + zo) - 0.02, za + zo, ww, 0.1, hh, "dark")
""", """                _arch(lambda lx, off, z: P(lx, fy(z) - 0.07 + off) + (z,), ax, za, 1.15, 1.515, 0.1)
"""),
    # the Ishtar Gate's passage (springing lowered so its crown stays under the gold band)
    ("""    for ww, z0, hh in ((5.2, 0.0, 9.0), (4.6, 9.0, 0.9), (3.6, 9.9, 0.7), (2.2, 10.6, 0.5)):
        B.box(xc, yf + 0.96, ZC + z0, ww, 0.1, hh, "dark", hid)
""", """    _arch(lambda lx, off, z: (lx, yf + 0.91 + off, z), xc, ZC, 5.2, 8.5, 0.1)
"""),
    # the inner gate's passage
    ("""    for ww, z0, hh in ((6.4, 0.0, 12.0), (5.6, 12.0, 1.0), (4.2, 13.0, 0.8), (2.6, 13.8, 0.6)):
        B.box(xc, yf + 17.46, ZC + z0, ww, 0.1, hh, "dark", hid)
""", """    _arch(lambda lx, off, z: (lx, yf + 17.41 + off, z), xc, ZC, 6.4, 11.2, 0.1)
"""),
    # the Hanging Gardens' arcades
    ("""            for ww, z0, hh in ((2.3, 0.4, 2.9), (1.9, 3.3, 0.4), (1.3, 3.7, 0.3), (0.6, 4.0, 0.2)):
                B.box(ax, yk - 0.01, zk + z0, ww, 0.08, hh, "dark", hid)
""", """            _arch(lambda lx, off, z: (lx, yk - 0.05 + off, z), ax, zk + 0.4, 2.3, 2.65, 0.08)
"""),
    # the palace's river gate
    ("""    for ww, z0, hh in ((4.6, 0.0, 7.5), (4.0, 7.5, 0.8), (3.0, 8.3, 0.6), (1.8, 8.9, 0.4)):
        B.box(gx, yf - 3.02, ZC + z0, ww, 0.1, hh, "dark", hid)
""", """    _arch(lambda lx, off, z: (lx, yf - 3.07 + off, z), gx, ZC, 4.6, 7.0, 0.1)
"""),
    # a moored boat: the owner saw a mast and its yard across it, the hull hidden below the quay, as a cross. Boats at a quay lie with
    # the yard lowered, so here the yard and its furled sail lie along the deck beside a shorter mast
    ("""    B.box(x + c * 1.5, y + s * 1.5, 1.5, 0.28, 0.28, 11.0, "wood", hid, yaw=yaw)
    B.box(x + c * 1.5, y + s * 1.5, 10.6, 0.6, 7.5, 0.5, "sail", hid, yaw=yaw, bevel=0.2)
""", """    B.box(x + c * 1.5, y + s * 1.5, 1.5, 0.26, 0.26, 8.5, "wood", hid, yaw=yaw)
    B.box(x - c * 1.2 - s * 0.55, y - s * 1.2 + c * 0.55, 3.1, 7.5, 0.55, 0.45, "sail", hid, yaw=yaw, bevel=0.18)
"""),
]
for _old, _new in SWAPS:
    assert code.count(_old) == 1, "swap: " + _old.strip().splitlines()[0]
    code = code.replace(_old, _new, 1)
assert code.count("B = L.Builder(MAT_ORDER)\n") == 1, "builder line"
code = code.replace("B = L.Builder(MAT_ORDER)\n", "B = L.Builder(MAT_ORDER)\n" + REC + ARCH, 1)
assert code.count("# the city's ground, under everything") == 1, "ground line"
code = code.replace("# the city's ground, under everything", PLANT + "\n# the city's ground, under everything", 1)
sys.argv = [os.path.join(HERE, "babylon7.py"), "--", "/dev/null", "64", "64", "1", "day", "pano"]
G = {"__name__": "__main__", "__file__": os.path.join(HERE, "babylon7.py")}
t0 = time.time()
exec(compile(code, G["__file__"], "exec"), G)
print("built in %.1f s" % (time.time() - t0), flush=True)
import bpy, bmesh
import numpy as np
os.makedirs(OUT, exist_ok=True)

def mesh_arrays(ob, hid_name="hid"):
    """triangulated, world coordinates; one vertex per face corner is wasteful, so faces keep their shared vertices (flat shading
    is done on the device from the surface's own slope)"""
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    hl = bm.faces.layers.int.get(hid_name)
    bm.verts.ensure_lookup_table()
    P = np.array([tuple(ob.matrix_world @ v.co) for v in bm.verts], dtype=np.float32)
    # split vertices by material and part, so each vertex carries one of each
    key = {}; pos = []; mat = []; hid = []; idx = []
    for f in bm.faces:
        m = f.material_index; h = f[hl] if hl is not None else 0
        tri = []
        for v in f.verts:
            k = (v.index, m, h)
            j = key.get(k)
            if j is None:
                j = key[k] = len(pos); pos.append(P[v.index]); mat.append(m); hid.append(h)
            tri.append(j)
        idx.append(tri)
    bm.free()
    pos = np.array(pos, dtype=np.float32).reshape(-1, 3)
    pos = np.stack([pos[:, 0], pos[:, 2], -pos[:, 1]], axis=1).astype(np.float32)   # Blender z up -> three.js y up
    return pos, np.array(idx, dtype=np.uint32).reshape(-1), np.array(mat, dtype=np.uint8), np.array(hid, dtype=np.uint32)

man = {"mats": G["MAT_ORDER"], "chunks": [], "ZC": G["ZC"], "D0": G["D0"], "FRONT": G["FRONT"], "MOUND": list(G["MOUND"])}
f = open(os.path.join(OUT, "city.bin"), "wb"); off = 0
city = G["city"] if "city" in G else None
chunks = [o for o in bpy.data.objects if o.name.startswith("city")] if city is None else city
ground = bpy.data.objects.get("ground")
tris = 0
for ob in list(chunks) + ([ground] if ground else []):
    pos, idx, mat, hid = mesh_arrays(ob)
    if ob is ground:
        mat[:] = 255           # the ground: its own material (paving)
    rec = {"name": ob.name, "nv": int(len(pos)), "ni": int(len(idx))}
    for nm, a in (("pos", pos), ("idx", idx), ("mat", mat), ("hid", hid)):
        b = a.tobytes(); rec[nm] = [off, len(b)]; f.write(b); off += len(b)
        pad = (-off) % 4
        if pad: f.write(b"\0" * pad); off += pad
    lo, hi = pos.min(0), pos.max(0); rec["box"] = [float(x) for x in lo] + [float(x) for x in hi]
    man["chunks"].append(rec); tris += len(idx) // 3
f.close()
print("city: %d chunks, %d triangles, %.1f MB" % (len(man["chunks"]), tris, off / 1e6), flush=True)

# the palms: smooth, with their uvs and their four materials (trunk, leaf, dead fronds, dates)
pf = open(os.path.join(OUT, "palms.bin"), "wb"); poff = 0; man["palms"] = []
for ob in sorted(G["PALMS"].objects, key=lambda o: o.name):
    me = ob.data; me.calc_loop_triangles()
    uv = me.uv_layers.active.data if me.uv_layers.active else None
    P = []; N = []; UV = []; M = []
    for t in me.loop_triangles:
        for li in t.loops:
            l = me.loops[li]; v = me.vertices[l.vertex_index].co
            P.append((v.x, v.z, -v.y)); n = l.normal if hasattr(l, "normal") else me.vertices[l.vertex_index].normal
            N.append((n.x, n.z, -n.y)); UV.append(tuple(uv[li].uv) if uv else (0.0, 0.0)); M.append(t.material_index)
    rec = {"name": ob.name, "nv": len(P)}
    for nm, a in (("pos", np.array(P, np.float32)), ("nrm", np.array(N, np.float32)), ("uv", np.array(UV, np.float32)), ("mat", np.array(M, np.uint8))):
        b = a.tobytes(); rec[nm] = [poff, len(b)]; pf.write(b); poff += len(b)
        pad = (-poff) % 4
        if pad: pf.write(b"\0" * pad); poff += pad
    man["palms"].append(rec)
pf.close()
# the plants' places (Blender axes turned to three.js), and the lights by night
man["plants"] = {k: [[p[0][0], p[0][2], -p[0][1], p[1][2], p[2][0], (p[3] if len(p) > 3 else 0)] for p in v] for k, v in G["PTS"].items()}
man["lights"] = [[p[0], p[2], -p[1], w, kind] for (p, w, kind) in G["LIGHTS"]]
man["flat"] = G["FLAT"]
man["pools"] = [[x, z + 0.004, -y, w] for (x, y, z, w) in G["POOLS"]]          # still water in the gate square's two basins
json.dump(man, open(os.path.join(OUT, "city.json"), "w"))
print("palms %d variants, %.1f MB; plants %s; lights %d" % (len(man["palms"]), poff / 1e6, {k: len(v) for k, v in man["plants"].items()}, len(man["lights"])), flush=True)
