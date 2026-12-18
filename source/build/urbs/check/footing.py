"""For every tree in an export, find what lies under its foot (the first face hit by a ray cast down from 0.6 m above it)."""
import json, sys, numpy as np, collections
d = sys.argv[1]
j = json.load(open(d + "/city.json")); raw = open(d + "/city.bin", "rb").read()
mats = j["mats"]
tris = []; tmat = []
for c in j["chunks"]:
    P = np.frombuffer(raw, np.float32, c["nv"] * 3, c["pos"][0]).reshape(-1, 3)
    I = np.frombuffer(raw, np.uint32, c["ni"], c["idx"][0]).reshape(-1, 3)
    M = np.frombuffer(raw, np.uint8, c["nv"], c["mat"][0])
    tris.append(P[I]); tmat.append(M[I[:, 0]])
T = np.concatenate(tris); TM = np.concatenate(tmat)
# keep faces near the ground that face up
n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); keepm = np.array([m not in ("skin", "robe", "stain") for m in mats] + [True] * (256 - len(mats)))
up = (n[:, 1] > 1e-6) & keepm[TM]
T = T[up]; TM = TM[up]
lo = T[:, :, [0, 2]].min(1); hi = T[:, :, [0, 2]].max(1)
G = collections.defaultdict(list); S = 4.0
for i in range(len(T)):
    for gx in range(int(np.floor(lo[i, 0] / S)), int(np.floor(hi[i, 0] / S)) + 1):
        for gz in range(int(np.floor(lo[i, 1] / S)), int(np.floor(hi[i, 1] / S)) + 1):
            G[(gx, gz)].append(i)
def under(x, y, z):
    best = None
    for i in G.get((int(np.floor(x / S)), int(np.floor(z / S))), ()):
        a, b, c = T[i]
        # barycentric in xz
        v0 = c[[0, 2]] - a[[0, 2]]; v1 = b[[0, 2]] - a[[0, 2]]; v2 = np.array([x, z]) - a[[0, 2]]
        d00 = v0 @ v0; d01 = v0 @ v1; d11 = v1 @ v1; d20 = v2 @ v0; d21 = v2 @ v1
        den = d00 * d11 - d01 * d01
        if abs(den) < 1e-12: continue
        u = (d11 * d20 - d01 * d21) / den; v = (d00 * d21 - d01 * d20) / den
        if u < -1e-6 or v < -1e-6 or u + v > 1 + 1e-6: continue
        h = a[1] + u * (c[1] - a[1]) + v * (b[1] - a[1])
        if h <= y + 0.6 and (best is None or h > best[0]):
            best = (h, i)
    return best
tally = collections.Counter(); bad = []
for k in ("palm", "olive", "cypress", "bush"):
    for p in j["plants"][k]:
        x, y, z = p[0], p[1], p[2]
        b = under(x, y, z)
        m = "ground sheet" if b is None else (mats[TM[b[1]]] if TM[b[1]] < len(mats) else "ground sheet")
        tally[(k, m)] += 1
        if m not in ("soil", "ground sheet"):
            bad.append((k, m, round(x, 1), round(y, 2), round(z, 1)))
for (k, m), c in sorted(tally.items()): print(f"{k:8s} on {m:14s} {c}")
print("not on earth:", len(bad)); [print(" ", b) for b in bad[:40]]
