"""What holds each lamp of the live city (8.61). The lamps were points of light with nothing under them: by Night a glow floating in the
air, by Day nothing at all. For each torch, brazier and lamp this finds the surface under it (a ray straight down) and the nearest wall
beside it (level rays all round), so the city can give it a body: a wooden pole from the ground, a short stand where it sits on a wall
top, an iron bracket where it hangs on a wall, three legs under a brazier. Where a lamp hung in the air, more than 3.2 m over the ground, beside a wall, it is moved to 0.45 m from that wall and given a bracket;
a brazier stands on three legs 0.9 m tall. Writes four numbers after each light's five:
  [x, y, z, power, kind, type, ys, wnx, wnz]
type: -1 nothing to hold (the light alone: a lamp inside, unseen), 0 a cup set on the surface under it, 1 a pole from the ground,
2 an iron bracket on a wall, 3 a brazier on three legs, 4 an iron basket on a wall bracket; ys the height of the surface under it
(null when there is none within 60 m); (wnx, wnz) the wall's face turned toward the lamp (three's axes), for types 2 and 4.
Usage, standalone on a folder written by prep_city.py: python3 -I torch_stands.py <outdir>  (city_web.json and city_web.bin)"""
import sys, os, json, math
import numpy as np

CUP_BELOW = 0.31        # the cup's foot under the light (the flame's foot 0.2 under it, the cup 0.16 tall)
DIRS = 32


def surface_below(P, x, y0, z):
    """the highest surface under (x, y0, z): the triangles whose plan holds the point, their height there"""
    mn = P.min(axis=1); mx = P.max(axis=1)
    c = (mn[:, 0] <= x + 1e-4) & (mx[:, 0] >= x - 1e-4) & (mn[:, 2] <= z + 1e-4) & (mx[:, 2] >= z - 1e-4) & (mn[:, 1] < y0)
    T = P[c]
    if not len(T):
        return None
    a, b, d = T[:, 0], T[:, 1], T[:, 2]
    v0 = b - a; v1 = d - a
    den = v0[:, 0] * v1[:, 2] - v1[:, 0] * v0[:, 2]
    ok = np.abs(den) > 1e-9                     # not standing on edge (walls)
    px = x - a[:, 0]; pz = z - a[:, 2]
    with np.errstate(divide="ignore", invalid="ignore"):
        u = (px * v1[:, 2] - v1[:, 0] * pz) / den
        v = (v0[:, 0] * pz - px * v0[:, 2]) / den
    ins = ok & (u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6)
    if not ins.any():
        return None
    yy = a[ins, 1] + u[ins] * v0[ins, 1] + v[ins] * v1[ins, 1]
    yy = yy[yy < y0 + 1e-6]
    return float(yy.max()) if len(yy) else None


def nearest_wall(P, x, y, z, reach=2.5):
    """the nearest face met by level rays from (x, y, z) all round, within reach: its distance and its face's level normal toward the
    point (Moller and Trumbore's test over the triangles near the point)"""
    mn = P.min(axis=1); mx = P.max(axis=1)
    c = (mn[:, 0] <= x + reach) & (mx[:, 0] >= x - reach) & (mn[:, 2] <= z + reach) & (mx[:, 2] >= z - reach) & (mn[:, 1] <= y) & (mx[:, 1] >= y)
    T = P[c]
    if not len(T):
        return -1.0, 0.0, 0.0
    o = np.array([x, y, z])
    a = T[:, 0]; e1 = T[:, 1] - a; e2 = T[:, 2] - a
    best = (reach + 1, 0.0, 0.0)
    for k in range(DIRS):
        th = 2 * math.pi * k / DIRS
        dv = np.array([math.cos(th), 0.0, math.sin(th)])
        pv = np.cross(dv, e2); det = (e1 * pv).sum(1)
        ok = np.abs(det) > 1e-9
        inv = np.where(ok, 1.0 / np.where(ok, det, 1.0), 0.0)
        tv = o - a
        u = (tv * pv).sum(1) * inv
        qv = np.cross(tv, e1)
        v = (dv[None, :] * qv).sum(1) * inv
        t = (e2 * qv).sum(1) * inv
        hit = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-4) & (t < reach)
        if not hit.any():
            continue
        i = np.flatnonzero(hit)[np.argmin(t[hit])]
        if t[i] < best[0]:
            n = np.cross(e1[i], e2[i]); n[1] = 0.0
            ln = np.linalg.norm(n)
            if ln < 1e-6:
                continue
            n /= ln
            if np.dot(n, dv) > 0:          # turned toward the lamp
                n = -n
            best = (float(t[i]), float(n[0]), float(n[2]))
    if best[0] > reach:
        return -1.0, 0.0, 0.0
    return best


def place(lights, P):
    """gives each light its holder (in place, moving the ones that hung in the air); P the city's triangles, (n, 3, 3) in three's axes"""
    out = []
    for l in lights:
        x, y, z, w, kind = l[:5]
        typ, ys, nx, nz = -1, None, 0.0, 0.0
        if kind != "inside":
            ys = surface_below(P, x, y - 0.1, z)
            if ys is not None and y - 0.1 - ys > 60:
                ys = None
            if kind == "brazier":
                drop = None if ys is None else y - 0.75 - ys
                if drop is not None and drop <= 2.5:
                    typ, y = 3, ys + 0.9 + 0.75
                else:
                    wd, nx, nz = nearest_wall(P, x, y - 0.6, z)
                    if wd > 0:
                        x, z, typ = x - nx * (wd - 0.6), z - nz * (wd - 0.6), 4
            else:
                drop = None if ys is None else y - CUP_BELOW - ys
                if drop is not None and -0.5 <= drop <= 0.08:
                    typ = 0
                elif drop is not None and 0.08 < drop <= 3.2:
                    typ = 1
                else:
                    wd, nx, nz = nearest_wall(P, x, y - CUP_BELOW - 0.18, z)
                    if wd > 0:
                        x, z, typ = x - nx * (wd - 0.45), z - nz * (wd - 0.45), 2
                        ys = surface_below(P, x, y - 0.1, z)
        out.append([round(x, 3), round(y, 3), round(z, 3), w, kind, typ, None if ys is None else round(ys, 3), round(nx, 4), round(nz, 4)])
    lights[:] = out
    return lights


def city_triangles(D):
    web = json.load(open(os.path.join(D, "city_web.json")))
    raw = open(os.path.join(D, "city_web.bin"), "rb").read()
    tris = []
    for c in web["chunks"]:
        pos = np.frombuffer(raw, np.float32, c["nv"] * 3, c["pos"][0]).reshape(-1, 3).astype(np.float64)
        ix = np.frombuffer(raw, np.uint32 if c["i32"] else np.uint16, c["ni"], c["idx"][0]).reshape(-1, 3).astype(np.int64)
        tris.append(pos[ix])
    return web, np.concatenate(tris)


if __name__ == "__main__":
    D = sys.argv[1]
    web, P = city_triangles(D)
    place(web["lights"], P)
    json.dump(web, open(os.path.join(D, "city_web.json"), "w"))
    names = {-1: "none", 0: "cup set down", 1: "pole", 2: "wall bracket", 3: "three legs", 4: "basket on a wall"}
    for l in web["lights"]:
        print("%-8s %8.1f %6.1f %8.1f  %-16s surface %s  wall face (%.2f, %.2f)" % (l[4], l[0], l[1], l[2], names[l[5]], l[6], l[7], l[8]))
