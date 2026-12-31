# fit_normals.py: the normals that each garment's moving shapes carry, fitted over every frame of each clip.
#
# The city lights a garment with its rest normals plus, for each moving shape, that shape's change of normal times the shape's
# weight. Blender's exporter takes each change from the rest shape with that one moving shape added at full weight, which is no shape
# the cloth ever takes; summed, those changes strayed by more than 30 degrees at 5 to 17 % of the points (the patchy, jagged cloth in
# the city). Here the changes are fitted instead, by least squares, so that at every frame of the clip the summed normal comes as close
# as it can to the cloth's true normal at that frame (as Blender computes it, before the skeleton turns it); then written into the GLB
# in place of the exporter's.
import json
import struct

import bpy
import numpy as np
from mathutils import kdtree, Vector

_DT = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5122: np.int16, 5121: np.uint8, 5120: np.int8}
_NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}


def _read_glb(p):
    b = open(p, 'rb').read()
    magic, _, length = struct.unpack_from('<III', b, 0)
    assert magic == 0x46546C67, 'not a GLB'
    off = 12; ch = []
    while off < length:
        n_, t_ = struct.unpack_from('<II', b, off); ch.append((t_, b[off + 8:off + 8 + n_])); off += 8 + n_
    return json.loads(ch[0][1].decode('utf8')), bytearray(ch[1][1] if len(ch) > 1 else b'')


def _write_glb(p, js, bn):
    while len(bn) % 4:
        bn.append(0)
    js['buffers'][0]['byteLength'] = len(bn)
    jb = json.dumps(js, separators=(',', ':')).encode('utf8')
    jb += b' ' * ((4 - len(jb) % 4) % 4)
    with open(p, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(jb) + 8 + len(bn)))
        f.write(struct.pack('<II', len(jb), 0x4E4F534A)); f.write(jb)
        f.write(struct.pack('<II', len(bn), 0x004E4942)); f.write(bytes(bn))


def _acc(js, bn, i):
    a = js['accessors'][i]; n = a['count']; c = _NC[a['type']]; dt = _DT[a['componentType']]
    out = np.zeros((n, c), dt)
    if 'bufferView' in a:
        bv = js['bufferViews'][a['bufferView']]; o = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
        st = bv.get('byteStride', 0); isz = np.dtype(dt).itemsize * c
        if not st or st == isz:
            out = np.frombuffer(bytes(bn), dt, n * c, o).reshape(n, c).copy()
        else:
            for k in range(n):
                out[k] = np.frombuffer(bytes(bn), dt, c, o + k * st)
    if 'sparse' in a:
        sp = a['sparse']; m = sp['count']
        ib = js['bufferViews'][sp['indices']['bufferView']]; vb = js['bufferViews'][sp['values']['bufferView']]
        idx = np.frombuffer(bytes(bn), _DT[sp['indices']['componentType']], m, ib.get('byteOffset', 0) + sp['indices'].get('byteOffset', 0))
        out[idx] = np.frombuffer(bytes(bn), dt, m * c, vb.get('byteOffset', 0) + sp['values'].get('byteOffset', 0)).reshape(m, c)
    if a.get('normalized'):
        out = out.astype(np.float64) / float(np.iinfo(dt).max)
    return out.astype(np.float64)


def _add(js, bn, arr):
    arr = np.ascontiguousarray(arr, np.float32)
    while len(bn) % 4:
        bn.append(0)
    off = len(bn); bn += arr.tobytes()
    js['bufferViews'].append({'buffer': 0, 'byteOffset': off, 'byteLength': arr.nbytes, 'target': 34962})
    js['accessors'].append({'bufferView': len(js['bufferViews']) - 1, 'componentType': 5126, 'count': int(len(arr)), 'type': 'VEC3',
                            'min': arr.min(0).tolist(), 'max': arr.max(0).tolist()})
    return len(js['accessors']) - 1


def _ang(A, B):
    An = A / np.maximum(np.linalg.norm(A, axis=-1, keepdims=True), 1e-9)
    return np.degrees(np.arccos(np.clip((An * B).sum(-1), -1, 1)))


def _bounded(W, Y, D0, lim, it=600):
    """least squares |W D - Y| with every entry of D within +-lim, for the columns whose free fit went beyond (accelerated
    projected gradient; the columns are apart, so only W'W and W'Y are needed)"""
    bad = np.nonzero(np.abs(D0).max(0) > lim)[0]
    D = np.clip(D0, -lim, lim)
    if not len(bad):
        return D, 0
    A = W.T @ W; B = W.T @ Y[:, bad]; L = float(np.linalg.eigvalsh(A).max())
    X = D[:, bad].copy(); Z = X.copy(); t = 1.0
    for _ in range(it):
        Xn = np.clip(Z - (A @ Z - B) / L, -lim, lim)
        tn = (1 + np.sqrt(1 + 4 * t * t)) / 2
        Z = Xn + ((t - 1) / tn) * (Xn - X); X = Xn; t = tn
    D[:, bad] = X
    return D, len(bad)


def _scaled(D, n0, j0, lim, s_min=0.12):
    """The city's packer keeps these changes in 8 bits, within -1 and 1. The city normalises the summed normal, so each point's whole
    sum may be scaled down without turning it: the moving shapes' changes by s, and the clip's mean drape (held at weight 1 all
    through the clip) takes up the rest normal's share, s (n0 + D_mean) - n0. s is the largest that brings every change within
    bounds; points that would need s below s_min (where the clip's mean normal turns far from the rest normal) are fitted within
    the bounds instead. Returns the changes, their scales and the points fitted within bounds."""
    K, V, _ = D.shape
    oth = [k for k in range(K) if k != j0]
    m = np.abs(D[oth]).max(axis=(0, 2)) if oth else np.zeros(V)
    M = n0 + D[j0]
    with np.errstate(divide='ignore', invalid='ignore'):
        up = np.where(np.abs(M) > 1e-9, (1.0 + np.sign(M) * n0) / np.abs(M), np.inf)
    s = np.minimum(np.minimum(1.0, lim / np.maximum(m, 1e-9)), 0.999 * up.min(1))
    hard = s < s_min
    s = np.where(hard, 1.0, s)
    Ds = D * s[None, :, None]
    Ds[j0] = s[:, None] * M - n0
    Ds[j0][hard] = D[j0][hard]
    return Ds, s, hard


def fit_morph_normals(sc, rig, garments, clips, glb, log, lim=0.995):
    """garments: the meshes whose shape keys carry the clips' moving shapes; clips: {name: frames}; the GLB rewritten in place"""
    fitted = {}                                              # (garment, key) -> change of normal, Blender axes, per Blender point
    keep_rig = {t.name: t.mute for t in rig.animation_data.nla_tracks}
    keep_mod = {}; keep_tr = {}; keep_val = {}
    for o in garments:
        keep_mod[o.name] = [(m, m.show_viewport) for m in o.modifiers if m.type == 'ARMATURE']
        keep_tr[o.name] = {t.name: t.mute for t in o.data.shape_keys.animation_data.nla_tracks}
        keep_val[o.name] = {k.name: k.value for k in o.data.shape_keys.key_blocks}
        for m, _ in keep_mod[o.name]:
            m.show_viewport = False
    try:
        for c, n_fr in clips.items():
            for t in rig.animation_data.nla_tracks:
                t.mute = t.name != c
            for o in garments:
                for t in o.data.shape_keys.animation_data.nla_tracks:
                    t.mute = t.name != c
                for k in o.data.shape_keys.key_blocks[1:]:
                    if not k.name.startswith(c + '_'):
                        k.value = 0.0
            keys = {o.name: [k.name for k in o.data.shape_keys.key_blocks[1:] if k.name.startswith(c + '_')] for o in garments}
            N0 = {o.name: np.array(o.data.shape_keys.key_blocks[0].normals_vertex_get()).reshape(-1, 3) for o in garments}
            W = {o.name: [] for o in garments}; NT = {o.name: [] for o in garments}
            for f in range(1, n_fr + 1):
                sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
                for o in garments:
                    ev = o.evaluated_get(dg); me = ev.to_mesh()
                    nt = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('normal', nt); ev.to_mesh_clear()
                    NT[o.name].append(nt.reshape(-1, 3).astype(np.float64))
                    W[o.name].append([o.data.shape_keys.key_blocks[k].value for k in keys[o.name]])
            for o in garments:
                Wm = np.array(W[o.name]); Nt = np.array(NT[o.name]); n0 = N0[o.name]
                DN = np.array([np.array(o.data.shape_keys.key_blocks[k].normals_vertex_get()).reshape(-1, 3) - n0 for k in keys[o.name]])
                e_ex = _ang(n0[None] + np.einsum('fk,kvc->fvc', Wm, DN), Nt)
                Y = (Nt - n0[None]).reshape(len(Wm), -1)
                D, *_ = np.linalg.lstsq(Wm, Y, rcond=None)
                j0 = keys[o.name].index(c + '_mean') if (c + '_mean') in keys[o.name] else None
                if j0 is not None:
                    D, sv, hard = _scaled(D.reshape(len(keys[o.name]), -1, 3), n0, j0, lim)
                    cols = np.nonzero(np.repeat(hard, 3))[0]
                    if len(cols):                                    # the few points that could not be scaled: fitted within bounds
                        Df = D.reshape(len(keys[o.name]), -1)
                        Db, _ = _bounded(Wm, Y[:, cols], Df[:, cols], lim)
                        Df[:, cols] = Db; D = Df.reshape(len(keys[o.name]), -1, 3)
                    nb = int(hard.sum()); s_lo = float(np.percentile(sv, 1))
                else:
                    D, nb = _bounded(Wm, Y, D, lim); D = D.reshape(len(keys[o.name]), -1, 3); s_lo = 1.0
                Dq = np.round(np.clip(D, -1, 1) * 127.0) / 127.0     # as the packer will keep them
                e_ft = _ang(n0[None] + np.einsum('fk,kvc->fvc', Wm, Dq), Nt)
                for j, k in enumerate(keys[o.name]):
                    fitted[(o.name, k)] = D[j]
                log('    normals of', o.name, 'in', c, 'over', len(Wm), 'frames: as exported, 90%% %.1f, 99%% %.1f deg, %.2f %% over 30;'
                    ' fitted (at 8 bits; scale 1%% %.2f; %d points held in), 90%% %.1f, 99%% %.1f deg, %.2f %% over 30' % (
                        np.percentile(e_ex, 90), np.percentile(e_ex, 99), (e_ex > 30).mean() * 100, s_lo, nb,
                        np.percentile(e_ft, 90), np.percentile(e_ft, 99), (e_ft > 30).mean() * 100))
    finally:
        for t in rig.animation_data.nla_tracks:
            t.mute = keep_rig.get(t.name, t.mute)
        for o in garments:
            for m, v in keep_mod[o.name]:
                m.show_viewport = v
            for t in o.data.shape_keys.animation_data.nla_tracks:
                t.mute = keep_tr[o.name].get(t.name, t.mute)
            for k in o.data.shape_keys.key_blocks:
                k.value = keep_val[o.name].get(k.name, k.value)

    # into the GLB: each glTF point matched to its Blender point by its rest place (the exporter splits points at seams and between
    # materials, and may order them its own way)
    js, bn = _read_glb(glb); done = 0; worst = 0.0
    for nd in js.get('nodes', []):
        o = bpy.data.objects.get(nd.get('name', ''))
        if o is None or o not in garments or 'mesh' not in nd:
            continue
        mesh = js['meshes'][nd['mesh']]; names = mesh.get('extras', {}).get('targetNames', [])
        R = np.array([d.co[:] for d in o.data.shape_keys.key_blocks[0].data])
        Rg = np.stack([R[:, 0], R[:, 2], -R[:, 1]], 1)
        kd = kdtree.KDTree(len(Rg))
        for i, p in enumerate(Rg):
            kd.insert(Vector(p), i)
        kd.balance()
        for pr in mesh['primitives']:
            P = _acc(js, bn, pr['attributes']['POSITION'])
            hit = [kd.find(Vector(p)) for p in P]; idx = np.array([h[1] for h in hit]); dist = np.array([h[2] for h in hit])
            worst = max(worst, float(dist.max()))
            for ti, tg in enumerate(pr.get('targets', [])):
                if ti >= len(names) or (o.name, names[ti]) not in fitted:
                    continue
                d = fitted[(o.name, names[ti])][idx]
                tg['NORMAL'] = _add(js, bn, np.stack([d[:, 0], d[:, 2], -d[:, 1]], 1)); done += 1
    _write_glb(glb, js, bn)
    log('    the fitted normals written into', done, 'moving shapes of the GLB (points matched within %.2f mm)' % (worst * 1000))
    return done
