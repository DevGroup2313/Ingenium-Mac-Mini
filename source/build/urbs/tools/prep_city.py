"""The exported Babylon (export_city.py) made ready for the live city: per vertex a colour (the Cycles materials' own colours, one per
house from its number), a kind (which fine grain it takes, and whether it glows by night) and its height over its part's foot (where a
wall darkens toward the ground). The townspeople of the far view (box figures made to be seen from the river) and the stains laid over
walls are left out: walked among, they would read as dolls. Writes city_web.bin and city_web.json.
Usage: python3 -I prep_city.py <outdir of export_city.py>"""
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mark_windows
import torch_stands
D = sys.argv[1]
man = json.load(open(os.path.join(D, "city.json")))
raw = open(os.path.join(D, "city.bin"), "rb").read()
MATS = man["mats"]
MI = {n: i for i, n in enumerate(MATS)}

def h01(x, salt=0):
    """a value 0..1 fixed for each number"""
    x = (np.asarray(x, dtype=np.uint64) * np.uint64(2654435761) + np.uint64(salt * 97 + 13)) & np.uint64(0xFFFFFFFF)
    x ^= x >> np.uint64(15); x = (x * np.uint64(2246822519)) & np.uint64(0xFFFFFFFF); x ^= x >> np.uint64(13)
    return (x & np.uint64(0xFFFFFF)).astype(np.float64) / float(0x1000000)

def ramp_const(t, stops):
    out = np.zeros((len(t), 3))
    for p, c in stops:
        out[t >= p] = c
    return out

def ramp_lin(t, stops):
    ps = np.array([s[0] for s in stops]); cs = np.array([s[1] for s in stops], dtype=np.float64)
    return np.stack([np.interp(t, ps, cs[:, k]) for k in range(3)], axis=1)

# kinds: the low three bits the grain (0 none, 1 plaster, 2 brick, 3 glaze, 4 sand, 5 wood, 6 leaves, 7 steps); 8 with them a floor
# laid by its own photograph (4 alone the city's ground of packed earth, 12 the limestone paving, 8 the gardens' earth), or an opening
# with a room behind it (14 a window, 15 a doorway, arch or slit); 16 a window lit by night; 32 a flame; 64 metal (gold); 128 a little
# glossy (bitumen)
PLASTER = [(0.0, (0.68, 0.63, 0.54)), (0.14, (0.60, 0.52, 0.41)), (0.28, (0.52, 0.43, 0.32)), (0.42, (0.45, 0.36, 0.27)), (0.54, (0.64, 0.56, 0.44)),
           (0.66, (0.56, 0.58, 0.58)), (0.76, (0.64, 0.51, 0.44)), (0.86, (0.61, 0.48, 0.32)), (0.94, (0.71, 0.66, 0.57))]
SPEC = {
    "plaster": ("rc", PLASTER, 1), "roof": ("rl", [(0.0, (0.60, 0.53, 0.42)), (0.5, (0.52, 0.45, 0.35))], 1),
    "mud": ("c", (0.70, 0.63, 0.54), 2), "brick": ("c", (0.95, 0.86, 0.72), 2), "brick_pale": ("c", (1.0, 0.97, 0.88), 2),
    "quay": ("c", (0.80, 0.68, 0.54), 2), "zig": ("c", (1.0, 0.98, 0.88), 2), "glaze": ("c", (1.0, 1.0, 1.0), 3),
    "wood": ("c", (0.16, 0.10, 0.06), 5), "door": ("rc", [(0.0, (0.17, 0.11, 0.07)), (0.55, (0.10, 0.25, 0.50)), (0.8, (0.20, 0.38, 0.52))], 5),
    "window": ("c", (0.018, 0.014, 0.011), 14), "dark": ("c", (0.02, 0.016, 0.012), 15),
    "cloth": ("rc", [(0.0, (0.86, 0.83, 0.75)), (0.30, (0.11, 0.18, 0.42)), (0.48, (0.82, 0.56, 0.20)), (0.62, (0.55, 0.16, 0.10)),
                     (0.75, (0.36, 0.56, 0.74)), (0.88, (0.74, 0.68, 0.56))], 0),
    "reed": ("c", (0.40, 0.31, 0.17), 5), "paving": ("rl", [(0.0, (0.80, 0.80, 0.80)), (0.5, (0.74, 0.74, 0.74))], 12),
    "soil": ("c", (0.80, 0.80, 0.80), 8), "bitumen": ("c", (0.035, 0.03, 0.026), 128), "sail": ("c", (0.86, 0.83, 0.76), 0),
    "gold": ("c", (1.0, 0.77, 0.36), 64), "steps": ("c", (0.56, 0.47, 0.37), 7), "steps_zig": ("c", (0.72, 0.64, 0.52), 7),
    "leafvine": ("rl", [(0.0, (0.10, 0.20, 0.07)), (1.0, (0.16, 0.26, 0.09))], 6), "flame": ("c", (0.05, 0.035, 0.025), 32),
    "rug": ("rc", [(0.0, (0.42, 0.08, 0.06)), (0.2, (0.09, 0.14, 0.34)), (0.38, (0.62, 0.42, 0.12)), (0.55, (0.78, 0.50, 0.46)),
                   (0.72, (0.40, 0.56, 0.70)), (0.86, (0.80, 0.76, 0.66))], 0),
}
DROP = {"skin", "robe", "stain", "leafvine"}
out = open(os.path.join(D, "city_web.bin"), "wb"); off = 0; web = {"chunks": [], "lights": man["lights"], "plants": man["plants"],
       "ZC": man["ZC"], "D0": man["D0"], "FRONT": man["FRONT"], "MOUND": man["MOUND"], "flat": man["flat"], "pools": man.get("pools", []), "palms": man["palms"]}   # then lod_palms.py adds palms_lod
tot_t = 0; tot_v = 0; lit_n = 0; win_n = 0; tris = []
for c in man["chunks"]:
    nv = c["nv"]
    pos = np.frombuffer(raw, np.float32, nv * 3, c["pos"][0]).reshape(-1, 3)
    idx = np.frombuffer(raw, np.uint32, c["ni"], c["idx"][0]).reshape(-1, 3)
    mat = np.frombuffer(raw, np.uint8, nv, c["mat"][0])
    hid = np.frombuffer(raw, np.uint32, nv, c["hid"][0]).astype(np.int64)
    ground = c["name"] == "ground"
    # the people of the far view, whole (every part that holds skin or a robe), and the stains
    if not ground:
        people = set(np.unique(hid[(mat == MI["skin"]) | (mat == MI["robe"])]).tolist())
        drop_v = np.isin(hid, list(people)) | (mat == MI["stain"]) | (mat == MI["leafvine"])     # the vines: squares of green, false up close
        keep_t = ~drop_v[idx].any(axis=1)
        idx = idx[keep_t]
    used = np.zeros(nv, bool); used[idx.reshape(-1)] = True
    remap = -np.ones(nv, np.int64); remap[used] = np.arange(used.sum())
    pos, mat, hid = pos[used], mat[used], hid[used]; idx = remap[idx]
    n = len(pos)
    col = np.zeros((n, 3)); kind = np.zeros(n, np.uint8)
    if ground:
        col[:] = (0.80, 0.80, 0.80); kind[:] = 4
    else:
        for name, (how, val, k) in SPEC.items():
            sel = mat == MI[name]
            if not sel.any():
                continue
            t = h01(hid[sel], salt=MI[name])
            if how == "c":
                col[sel] = val
            elif how == "rc":
                col[sel] = ramp_const(t, val)
            else:
                col[sel] = ramp_lin(t, val)
            kind[sel] = k
        # brick: each part a touch lighter or darker (0.95 to 1.03), as the Cycles material
        for name in ("mud", "brick", "brick_pale", "quay", "zig"):
            sel = mat == MI[name]
            col[sel] *= (0.95 + 0.08 * h01(hid[sel], salt=7))[:, None]
        # the windows lit by night: about a quarter of them, each window (one box) on its own
        wt = np.where(mat[idx[:, 0]] == MI["window"])[0]
        if len(wt):
            parent = {}
            def find(a):
                while parent.get(a, a) != a:
                    parent[a] = parent.get(parent[a], parent[a]); a = parent[a]
                return a
            for t in wt:
                a, b, cc = (int(x) for x in idx[t])
                ra, rb, rc = find(a), find(b), find(cc)
                parent[rb] = ra; parent[find(rc)] = ra
            groups = {}
            for t in wt:
                groups.setdefault(find(int(idx[t][0])), []).append(t)
            for g, ts in groups.items():
                vs = np.unique(idx[ts].reshape(-1)); cen = pos[vs].mean(0)
                key = int(math.floor(cen[0] / 0.9)) * 73856093 ^ int(math.floor(cen[1] / 0.9)) * 19349663 ^ int(math.floor(cen[2] / 0.9)) * 83492791
                win_n += 1
                if h01(np.array([key & 0x7FFFFFFF]), salt=3)[0] < 0.24:
                    kind[vs] |= 16; lit_n += 1
    # the height of each vertex over its part's foot (decimetres, to 25.5 m)
    foot = np.full(n, 255, np.uint8)
    if not ground:
        order = np.argsort(hid, kind="stable"); hs = hid[order]
        starts = np.r_[0, np.flatnonzero(np.diff(hs)) + 1]
        miny = np.minimum.reduceat(pos[order, 1], starts)
        base = np.empty(n); base[order] = np.repeat(miny, np.diff(np.r_[starts, n]))
        foot = np.clip(np.round((pos[:, 1] - base) * 10.0), 0, 255).astype(np.uint8)
    enc = np.clip(np.round(np.sqrt(np.clip(col, 0, 1)) * 255.0), 0, 255).astype(np.uint8)   # stored as the square root: finer in the darks
    if not ground:
        mark_windows.mark(pos, idx, kind, enc)     # each window's corners: where they stand on it (8.61)
    ix = idx.astype(np.uint16 if n < 65536 else np.uint32).reshape(-1)
    rec = {"name": c["name"], "nv": int(n), "ni": int(len(ix)), "i32": bool(n >= 65536)}
    for nm, a in (("pos", pos.astype(np.float32)), ("idx", ix), ("col", enc), ("kind", kind), ("foot", foot)):
        b = np.ascontiguousarray(a).tobytes(); rec[nm] = [off, len(b)]; out.write(b); off += len(b)
        pad = (-off) % 4
        if pad: out.write(b"\0" * pad); off += pad
    rec["box"] = [float(x) for x in pos.min(0)] + [float(x) for x in pos.max(0)]
    web["chunks"].append(rec); tot_t += len(ix) // 3; tot_v += n
    tris.append(pos.astype(np.float64)[idx.astype(np.int64)])
out.close()
torch_stands.place(web["lights"], np.concatenate(tris))     # what holds each lamp, the lamps that hung in the air moved to a wall (8.61)
json.dump(web, open(os.path.join(D, "city_web.json"), "w"))
print("city for the web: %d vertices, %d triangles, %.1f MB; windows %d, lit by night %d" % (tot_v, tot_t, off / 1e6, win_n, lit_n))
