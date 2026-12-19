"""Each window's own frame, for the live city to draw the wall's thickness round it (Ingenium 8.61).
A window is a small box (kind 14, about 0.65 m wide, 0.9 m high, 0.15 m deep); its colour was never drawn (the shader shows the room
behind the opening instead), so its corners carry instead where they stand on the window: red 0 or 1 across it, green 0 or 1 up it, and
blue a number fixed for that window (whether it has a grille). Stored as the square root, as every colour of the city (prep_city.py).
As a step of prep_city.py (mark(pos, idx, kind, enc)), or alone on a finished city_web.bin and city_web.json:
usage: python3 -I mark_windows.py <dir with city_web.bin and city_web.json>"""
import os, sys, json
import numpy as np


def mark(pos, idx, kind, enc):
    """enc: the chunk's encoded colours (n x 3, uint8), changed in place for the windows' vertices; returns the number of windows"""
    wt = np.where((kind[idx[:, 0]] & 15) == 14)[0]
    if not len(wt):
        return 0
    # one window = the triangles that share corners (by position: a box's faces may not share vertices)
    P = np.round(pos * 1000).astype(np.int64)
    keyv = {}
    vid = np.empty(len(pos), np.int64)
    for i, p in enumerate(map(tuple, P)):
        vid[i] = keyv.setdefault(p, len(keyv))
    parent = list(range(len(keyv)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for t in wt:
        a, b, c = (find(int(vid[v])) for v in idx[t])
        parent[b] = a; parent[find(c)] = a
    groups = {}
    for t in wt:
        groups.setdefault(find(int(vid[idx[t][0]])), []).append(t)
    n = 0
    for ts in groups.values():
        vs = np.unique(idx[ts].reshape(-1))
        p = pos[vs].astype(np.float64)
        xz = p[:, [0, 2]] - p[:, [0, 2]].mean(0)
        w, v = np.linalg.eigh(xz.T @ xz)
        ax = v[:, np.argmax(w)]                      # across the window: the longer of its two level sides
        s = xz @ ax
        u = (s - s.min()) / max(s.max() - s.min(), 1e-6)
        h = (p[:, 1] - p[:, 1].min()) / max(np.ptp(p[:, 1]), 1e-6)
        cen = p.mean(0)
        seed = (np.sin(cen[0] * 12.9898 + cen[1] * 4.1414 + cen[2] * 78.233) * 43758.5453) % 1.0
        enc[vs, 0] = np.round(np.sqrt(np.clip(np.round(u), 0, 1)) * 255)
        enc[vs, 1] = np.round(np.sqrt(np.clip(np.round(h), 0, 1)) * 255)
        enc[vs, 2] = int(round(np.sqrt(seed) * 255))
        n += 1
    return n


if __name__ == '__main__':
    D = sys.argv[1]
    web = json.load(open(os.path.join(D, 'city_web.json')))
    buf = bytearray(open(os.path.join(D, 'city_web.bin'), 'rb').read())
    tot = 0
    for c in web['chunks']:
        nv, ni = c['nv'], c['ni']
        pos = np.frombuffer(buf, np.float32, nv * 3, c['pos'][0]).reshape(-1, 3)
        idx = np.frombuffer(buf, np.uint32 if c['i32'] else np.uint16, ni, c['idx'][0]).reshape(-1, 3).astype(np.int64)
        kind = np.frombuffer(buf, np.uint8, nv, c['kind'][0])
        enc = np.frombuffer(buf, np.uint8, nv * 3, c['col'][0]).reshape(-1, 3).copy()
        k = mark(pos, idx, kind, enc)
        if k:
            buf[c['col'][0]:c['col'][0] + nv * 3] = enc.tobytes()
        tot += k
    open(os.path.join(D, 'city_web.bin'), 'wb').write(bytes(buf))
    print('windows marked:', tot)
