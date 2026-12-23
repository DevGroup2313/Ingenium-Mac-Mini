"""The palms of Urbs (8.75): a real date palm in place of babylon7's drawn one.

The owner's words (19 December 2026): "The trees and trunk also look really fake and crappy and need to be fixed as well, not just
the river." The drawn palm had about 4,400 faces and a trunk of drawn scales. This palm is PlantCatalog's "Realistic HD Date palm
(16/78)" (Phoenix dactylifera, old, 18.2 m), from Sketchfab under CC BY 4.0: about 167,000 faces, every leaflet modelled, its
trunk, crown and leaflets textured from photographs. Credit, as the licence asks: This work is based on "Realistic HD Date palm
(16/78)" (https://sketchfab.com/3d-models/realistic-hd-date-palm-1678-2f34e3f54bef40eb8d94ca6507c2f822) by PlantCatalog
(https://sketchfab.com/PlantCatalog) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/).

What this makes from it, for a city of some 260 palms drawn live on a phone as on a computer:
- four palms, its crown and fronds set on trunks of four heights (the drawn palms' own, so the city keeps its skyline); the crown
  stored once and lifted onto each trunk by the page as it loads;
- each in three copies: near (every leaflet, with fewer faces), middle (a little over half the leaflets) and far (one in seven),
  so a palm costs what its distance allows. In the middle and far copies each leaflet is one flat quad along its own length, made
  wider as fewer are kept (1.6 and 4.2 times), so a crown seen across a square or across the river keeps the fullness a real crown
  has from there; each leaflet in the model is a piece of its own (some 10,400 of them, 8 faces each, about 50 cm by 3 cm);
- the trunk made anew, round, after the model's own girth at every height (the model's trunk alone has 71,565 faces; its bark
  photograph and relief map give the detail instead, laid as the model lays them);
- the textures: the trunk's bark and its relief map, the crown's boots and their relief map, the stalks, and the three leaflets in
  one small sheet.
Writes out/palms.bin (the crown in its three copies and the four trunks in theirs, as indexed buffers), the "palms" entry of
out/city_web.json (the old "palms_lod" removed; palms_lod.bin is no longer read), and assets/web: trunk.jpg, trunk_n.jpg,
palm_crown.jpg, palm_crown_n.jpg, palm_stalk.jpg (both stalks' photographs are near the same; the first serves for both),
palm_leaf.jpg.
usage: bpyenv/bin/python -I palm_plantcatalog.py <the model's scene.gltf> <the urbs folder>"""
import sys, os, json, math
import numpy as np
import bpy
from PIL import Image

SRC, U = sys.argv[1], sys.argv[2]
OUT, TEX = os.path.join(U, 'out'), os.path.join(U, 'assets', 'web')
TOPS = [10.2, 11.4, 13.2, 15.0]                       # the trunk's top, metres: as the drawn palms stood
LODS = {  # leaflets kept, leaflet ratio (near) or width (as quads), stalk ratio, crown ratio, trunk segments, trunk ring step (m)
    'near': (1.00, 0.30, 0.35, 0.60, 32, 0.25),
    'mid': (0.55, 1.6, 0.12, 0.15, 12, 1.00),
    'far': (0.14, 4.2, 0.04, 0.05, 6, 2.50),
}
CROP = (0.24, 0.68)                                   # the rows of the leaflet pictures the leaflets use (from the top)
rng = np.random.default_rng(20261219)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
parts = {}
for o in [o for o in bpy.data.objects if o.type == 'MESH']:
    n = o.name.lower()
    k = 'trunk' if 'trunk' in n else 'crown' if 'crown' in n else 'stalk' if 'stk' in n else \
        ('leaf_a' if '01a' in n else 'leaf_b' if '01b' in n else 'leaf_c') if 'lft' in n else None
    if k is None:
        continue
    me = o.data.copy(); me.transform(o.matrix_world)
    parts.setdefault(k, []).append(me)
print({k: [len(m.polygons) for m in v] for k, v in parts.items()})


def arrays(me):
    """a mesh's triangles as flat arrays: positions, normals and uvs per corner (Blender's frame)"""
    me.calc_loop_triangles()
    nt = len(me.loop_triangles)
    lv = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('vertices', lv)
    ll = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('loops', ll)
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co)
    cn = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get('vector', cn)
    uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers.active.data.foreach_get('uv', uv)
    return co.reshape(-1, 3)[lv], cn.reshape(-1, 3)[ll], uv.reshape(-1, 2)[ll]


def reduced(me, ratio, keep):
    """a copy of a part with only a share of its separate pieces (leaflets) kept, then fewer faces (Blender's Decimate, collapse)"""
    m = me.copy()
    if keep < 1.0:
        import bmesh
        bm = bmesh.new(); bm.from_mesh(m)
        seen, drop = set(), []
        for f in bm.faces:
            if f.index in seen:
                continue
            isl, stack = [], [f]
            seen.add(f.index)
            while stack:
                g = stack.pop(); isl.append(g)
                for e in g.edges:
                    for h in e.link_faces:
                        if h.index not in seen:
                            seen.add(h.index); stack.append(h)
            if rng.random() > keep:
                drop.extend(isl)
        bmesh.ops.delete(bm, geom=list(set(drop)), context='FACES')
        bm.to_mesh(m); bm.free()
    if ratio < 1.0:
        ob = bpy.data.objects.new('tmp', m); bpy.context.scene.collection.objects.link(ob)
        mod = ob.modifiers.new('dec', 'DECIMATE'); mod.decimate_type = 'COLLAPSE'; mod.ratio = ratio
        dg = bpy.context.evaluated_depsgraph_get()
        m2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        bpy.data.objects.remove(ob); m = m2
    return m


# the trunk's girth and middle at every 0.25 m, from the model's own trunk
P0 = np.concatenate([arrays(m)[0] for m in parts['trunk']])
T0 = float(P0[:, 2].max())
zs = np.arange(0.0, T0 + 1e-6, 0.25)
prof = []
for z in zs:
    s = P0[np.abs(P0[:, 2] - z) < 0.2]
    if len(s) < 8:
        prof.append(prof[-1] if prof else (0.0, 0.0, 0.5)); continue
    c = s[:, :2].mean(0); r = np.percentile(np.hypot(s[:, 0] - c[0], s[:, 1] - c[1]), 80)
    prof.append((float(c[0]), float(c[1]), float(r)))
prof = np.array(prof)
for j in range(3):                                   # smoothed: the bark's relief map carries the bumps, not the outline
    prof[1:-1] = (prof[:-2] + 2 * prof[1:-1] + prof[2:]) / 4
print('trunk top %.2f m, girth %.2f m at the foot, %.2f m at the top' % (T0, 2 * math.pi * prof[0, 2], 2 * math.pi * prof[-1, 2]))


def trunk(top, seg, step):
    """the trunk, round, after the model's profile stretched to its height; the bark laid as the model lays it: three tiles round
    the trunk, each 3.91 m tall, the picture's top downward (its v falls as the trunk rises)"""
    rings = max(2, int(round(top / step)) + 1)
    z = np.linspace(0.0, top, rings)
    zp = z / top * T0
    cx, cy, r = (np.interp(zp, zs, prof[:, i]) for i in range(3))
    th = np.linspace(0.0, 2 * math.pi, seg + 1)
    X = cx[:, None] + r[:, None] * np.cos(th)[None, :]
    Y = cy[:, None] + r[:, None] * np.sin(th)[None, :]
    Z = np.repeat(z[:, None], seg + 1, 1)
    N = np.stack([np.cos(th)[None, :].repeat(rings, 0), np.sin(th)[None, :].repeat(rings, 0), np.zeros((rings, seg + 1))], -1)
    UVu = np.repeat((th / (2 * math.pi) * 3.0)[None, :], rings, 0)
    UVv = -Z / 3.91
    pos = np.stack([X, Y, Z], -1)
    q = []
    for i in range(rings - 1):
        for j in range(seg):
            a, b, c, d = (i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)
            q += [a, b, c, a, c, d]
    q = np.array(q)
    P = pos[q[:, 0], q[:, 1]].astype(np.float32); Nn = N[q[:, 0], q[:, 1]].astype(np.float32)
    T = np.stack([UVu[q[:, 0], q[:, 1]], UVv[q[:, 0], q[:, 1]]], -1).astype(np.float32)
    return P, Nn, T


def leaf_quads(me, keep, widen):
    """each kept leaflet as one quad along its own length (its first axis), as wide as it is times widen (its second), facing as it
    faces; its picture laid from its base to its tip and across, as the leaflet's own was"""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me)
    uvl = bm.loops.layers.uv.active
    seen, P, N, T = set(), [], [], []
    for f in bm.faces:
        if f.index in seen:
            continue
        isl, stack = [], [f]
        seen.add(f.index)
        while stack:
            g = stack.pop(); isl.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen:
                        seen.add(h.index); stack.append(h)
        if rng.random() > keep:
            continue
        pts = np.array([lp.vert.co[:] for g in isl for lp in g.loops])
        uvs = np.array([lp[uvl].uv[:] for g in isl for lp in g.loops])
        nrm = np.array([g.normal[:] for g in isl]).mean(0)
        c = pts.mean(0)
        e1, e2, e3 = np.linalg.svd(pts - c, full_matrices=False)[2]
        if np.dot(e3, nrm) < 0:
            e3 = -e3
        if np.dot(np.cross(e1, e2), e3) < 0:
            e2 = -e2
        d1, d2 = (pts - c) @ e1, (pts - c) @ e2
        a, b = int(d1.argmin()), int(d1.argmax())
        w = max(float(np.abs(d2).max()), 0.004) * widen
        p0, p1 = c + e1 * d1[a], c + e1 * d1[b]
        q = (p0 - e2 * w, p0 + e2 * w, p1 + e2 * w, p1 - e2 * w)
        t = ((0.0, uvs[a, 1]), (1.0, uvs[a, 1]), (1.0, uvs[b, 1]), (0.0, uvs[b, 1]))
        for i in (0, 1, 2, 0, 2, 3):
            P.append(q[i]); T.append(t[i]); N.append(e3)
    bm.free()
    return np.array(P, np.float32), np.array(N, np.float32), np.array(T, np.float32)


def leaf_uv(T, col):
    """a leaflet's uv into its column of the sheet: across the leaflet as it was, along it within the rows the leaflets use"""
    u = (col + 0.02 + 0.96 * np.clip(T[:, 0], 0, 1)) / 3.0
    row = 1.0 - (T[:, 1] - np.floor(T[:, 1]))        # from the picture's top, as the leaflet read it
    t = np.clip((row - CROP[0]) / (CROP[1] - CROP[0]), 0, 1)
    return np.stack([u, 1.0 - t], -1).astype(np.float32)


# each copy's crown, stalks and leaflets once (they are only lifted for the four heights); then the four palms
crowns = {}
for lod, (keep, rl, rs, rc, seg, step) in LODS.items():
    bits = []
    for k, pm, ratio, kp in (('crown', 2, rc, 1.0), ('stalk', 3, rs, 1.0), ('leaf_a', 1, rl, keep), ('leaf_b', 1, rl, keep), ('leaf_c', 1, rl, keep)):
        for me in parts[k]:
            if k.startswith('leaf') and lod != 'near':
                P, Nn, T = leaf_quads(me, kp, ratio)
            else:
                P, Nn, T = arrays(reduced(me, ratio, kp))
            if k.startswith('leaf'):
                T = leaf_uv(T, 'abc'.index(k[-1]))
            bits.append((P, Nn, T, np.full(len(P), pm, np.uint8)))
    crowns[lod] = bits
    print(lod, 'crown, stalks and leaflets:', sum(len(b[0]) for b in bits) // 3, 'faces')

blob = bytearray()


def put(a):
    while len(blob) % 4:
        blob.append(0)
    o = len(blob); b = np.ascontiguousarray(a).tobytes(); blob.extend(b)
    return [o, len(b)]


def record(Ps, Ns, Ts, Ms):
    """parts into one indexed buffer set, in three's frame (y up): Blender's (x, y, z) is three's (x, z, -y)"""
    P = np.concatenate(Ps); Nn = np.concatenate(Ns); T = np.concatenate(Ts); M = np.concatenate(Ms)
    P = np.stack([P[:, 0], P[:, 2], -P[:, 1]], -1); Nn = np.stack([Nn[:, 0], Nn[:, 2], -Nn[:, 1]], -1)
    Nn = Nn / np.maximum(np.linalg.norm(Nn, axis=1, keepdims=True), 1e-6)
    key = np.concatenate([np.round(P, 4), np.round(Nn, 3), np.round(T, 5), M[:, None]], 1)
    uk, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.reshape(-1); nv = len(uk)
    return {'nv': nv, 'ni': int(len(inv)), 'pos': put(uk[:, 0:3].astype(np.float32)), 'nrm': put(uk[:, 3:6].astype(np.float32)),
            'uv': put(uk[:, 6:8].astype(np.float32)), 'mat': put(uk[:, 8].astype(np.uint8)), 'idx': put(inv.astype(np.uint32))}


# the crown once for each copy (the page lifts it onto each trunk as it loads), the trunks for each height
recs = {'t0': T0, 'crown': {}, 'trunks': []}
for lod in LODS:
    P, Nn, T, M = (list(x) for x in zip(*crowns[lod]))
    recs['crown'][lod] = record(P, Nn, T, M)
    print('crown', lod, recs['crown'][lod]['ni'] // 3, 'faces')
for vi, top in enumerate(TOPS):
    rec = {'name': 'date%d' % vi, 'top': top}
    for lod, (keep, rl, rs, rc, seg, step) in LODS.items():
        Pt, Nt, Tt = trunk(top, seg, step)
        rec[lod] = record([Pt], [Nt], [Tt], [np.zeros(len(Pt), np.uint8)])
    recs['trunks'].append(rec)
    print('trunk %d (%.1f m):' % (vi, top), {l: rec[l]['ni'] // 3 for l in LODS}, 'faces')
open(os.path.join(OUT, 'palms.bin'), 'wb').write(blob)
web = json.load(open(os.path.join(OUT, 'city_web.json')))
web['palms'] = recs; web.pop('palms_lod', None)
json.dump(web, open(os.path.join(OUT, 'city_web.json'), 'w'), separators=(',', ':'))
print('palms.bin', len(blob) // 1024, 'KB')

# the textures
X = os.path.join(os.path.dirname(SRC), 'textures')


def img(name):
    return Image.open(os.path.join(X, name))


def jpg(im, name, size, q=86):
    im.convert('RGB').resize(size, Image.LANCZOS).save(os.path.join(TEX, name), quality=q, optimize=True, progressive=True)
    print(name, os.path.getsize(os.path.join(TEX, name)) // 1024, 'KB')


jpg(img('Phoenix_trunk_baseColor.png'), 'trunk.jpg', (256, 2048))
jpg(img('Phoenix_trunk_normal.png'), 'trunk_n.jpg', (256, 2048), 92)
jpg(img('Phoenix_crown_01_baseColor.png'), 'palm_crown.jpg', (256, 1024))
jpg(img('Phoenix_crown_01_normal.png'), 'palm_crown_n.jpg', (256, 1024), 92)
jpg(img('Phoenix_dac_stk_1_baseColor.png'), 'palm_stalk.jpg', (64, 1024))
sheet = Image.new('RGBA', (192, 512), (0, 0, 0, 0))
for c, k in enumerate('abc'):
    im = img('Phoenix_dact_lft_01%s_baseColor.png' % k).convert('RGBA')
    H = im.height
    strip = im.crop((0, int(CROP[0] * H), im.width, int(math.ceil(CROP[1] * H)))).resize((64, 512), Image.LANCZOS)
    sheet.paste(strip, (64 * c, 0))
# the leaflets are shaped by their own faces: within the rows they use, the pictures have no cut (checked: every pixel of the
# sheet is solid), so the sheet is kept as a photograph. Should a cut ever appear, each leaflet's own colour is carried out under it
# first, so the smaller copies of the sheet do not darken its edges
a = np.asarray(sheet, np.float32)
solid = a[..., 3] > 127
num, den = a[..., :3] * solid[..., None], solid.astype(np.float32)[..., None]


def blur(x, r):
    """a soft blur (three box blurs, each way, with edges held), for arrays of any number"""
    for ax in (0, 1):
        for _ in range(3):
            pad = [(0, 0)] * x.ndim; pad[ax] = (r + 1, r)
            c = np.cumsum(np.pad(x, pad, mode='edge'), axis=ax, dtype=np.float64)
            hi = np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax); lo = np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)
            x = ((hi - lo) / (2 * r + 1)).astype(np.float32)
    return x


done = solid.copy()
for r in (2, 6, 16, 48):
    bn, bd = blur(num, r), blur(den, r)
    hole = ~done & (bd[..., 0] > 1e-3)
    a[..., :3][hole] = bn[hole] / bd[hole]
    done |= hole
print('leaf sheet: %.1f%% of it solid' % (100 * solid.mean()))
jpg(Image.fromarray(np.clip(a[..., :3], 0, 255).astype(np.uint8), 'RGB'), 'palm_leaf.jpg', (192, 512), 90)
