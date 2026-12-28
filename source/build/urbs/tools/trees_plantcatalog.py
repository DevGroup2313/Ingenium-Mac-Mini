"""The trees of the Hanging Gardens of Urbs (8.80): real tamarisks and poplars in place of the stand-ins.

The owner's words (19 December 2026): "The trees and trunk also look really fake and crappy and need to be fixed as well, not just
the river." The palms have been a real date palm since 8.75 (palm_plantcatalog.py). The gardens' other trees were still stand-ins
made from Poly Haven's scans (prep_trees.py): island trees given olive sprigs for leaves, and a succulent (Othonna cerarioides)
standing for cypresses. Herodotus writes (1.193, in G. C. Macaulay's translation) that the Babylonian land "does not even attempt to
bear" trees, "either fig or vine or olive". In their places now, from PlantCatalog's models on Sketchfab (CC BY 4.0):
- where babylon7 planted olives, tamarisks: "Realistic HD French tamarisk" 15/20 and 20/20 (Tamarix gallica, old, 4.0 and 4.1 m),
  kept 4.6 and 4.3 units tall, so that as babylon7 planted them they stand some 5.2 to 7.3 m;
- where it planted cypresses, poplars: "Realistic HD Lombardy poplar" 2/75 and "Realistic HD Black poplar" 2/105 (Populus nigra
  'Italica' and Populus nigra, young, 13.9 and 12.8 m), kept 1.9 and 1.75 units tall, so that as planted they stand some 7 to 10 m.
Each is made ready the way prep_trees.py makes the scans ready, with its functions: every leaf (a poplar's) or spray (a tamarisk's)
a card in its own plane, in a random order, the first part of them drawn further off, each grown so the crown stays as full; how
open each is to the sky through the crown; the bark thinned in three levels. Here the card is the leaf's own box on its picture,
upright on the sheet (a turned box could reach into the next leaf on the sheet), and the stalk is at the picture's top, as these
pictures are drawn. The leaf pictures of each kind are set side by side in one sheet: the tamarisk's two sprays (its sprays marked
"health", with yellow and brown spots, take the plain ones' pictures), the poplars' four leaves. Each sheet's colour is turned a
little (prep_trees.greener): the poplars' yellow olive (mean #566615) to a deeper living green, the tamarisk's grey green kept
cool; the brown of stems and twigs is only a little darker. The leaf stalks, the buds and the
cut ends are left out: none is larger than a few millimetres to a centimetre. The bushes (searsia, Poly Haven) are kept as they are:
their records and buffers are carried over from the trees.json and trees.bin there now, which are kept first in out/trees_878/.

Credits, as the licence asks:
This work is based on "Realistic HD French tamarisk (15/20)" (https://sketchfab.com/3d-models/realistic-hd-french-tamarisk-1520-8b947e2199d44b148238bb7d7b13961c) by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
This work is based on "Realistic HD French tamarisk (20/20)" (https://sketchfab.com/3d-models/realistic-hd-french-tamarisk-2020-22a1d762dbb048b6b8d2221d6635b298) by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
This work is based on "Realistic HD Lombardy poplar (2/75)" (https://sketchfab.com/3d-models/realistic-hd-lombardy-poplar-275-538e02e6536e431d8a0fc9b764a4157d) by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
This work is based on "Realistic HD Black poplar (2/105)" (https://sketchfab.com/3d-models/realistic-hd-black-poplar-2105-645ca858c68d4bd589fa1f274dc315f2) by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)

usage: bpyenv/bin/python -I trees_plantcatalog.py <downloads> <the urbs folder>
  <downloads>/m_<key>/x/scene.gltf (with its textures/), each model's glTF as Sketchfab gives it, unpacked, for the keys below.
  glTF is data: nothing in the downloads runs.
"""
import bpy, json, math, os, shutil, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # this folder's own tools (not the downloads)
import prep_trees as P

DLR, U = sys.argv[-2], sys.argv[-1]
OUT = os.path.join(U, 'out')
TEX = os.path.join(U, 'assets', 'web', 'trees')
P.TEX = TEX
KEEP = os.path.join(OUT, 'trees_878')             # trees.json, trees.bin and the scans' pictures as they were before this tool
WORK = os.path.join(OUT, 'trees_work')            # the sheets put together, before prep_trees.sheet makes them ready
os.makedirs(WORK, exist_ok=True)
OFF_S = P.OFF_S
GROW_MAX = P.GROW_MAX

# the slot babylon7 planted (group), the download, its name here, its height as kept (units; babylon7's scale makes metres of it),
# leaf cards (near, middle, far), bark triangles (near, middle, far), the leaf sheet and the bark picture it takes
TREES = [
    ('olive', 'tam15', 'tamarisk_15', 4.6, (6000, 2500, 1000), (3600, 1800, 800), 'tamarisk', 'tamarisk_bark'),
    ('olive', 'tam20', 'tamarisk_20', 4.3, (6000, 2500, 1000), (3600, 1800, 800), 'tamarisk', 'tamarisk_bark'),
    ('cypress', 'lomb2', 'lombardy_poplar_2', 1.9, (9000, 3600, 1400), (4200, 2000, 900), 'poplar', 'poplar_bark_lombardy'),
    ('cypress', 'blk2', 'black_poplar_2', 1.75, (9000, 3600, 1400), (4200, 2000, 900), 'poplar', 'poplar_bark_black'),
]
# each sheet's pictures: which leaf materials take which tile (columns, rows; tile 0 at the top left), and the pictures
SHEETS = {
    'tamarisk': dict(grid=(2, 1), size=1024, tone=(88, 0.9, 0.92), tiles=[('brch_1', 'tam15', 'Tamarix_brch_1_baseColor.png'),
                                                    ('brch_2', 'tam15', 'Tamarix_brch_2_baseColor.png')]),
    'poplar': dict(grid=(2, 2), size=1024, tone=(96, 0.95, 0.82), tiles=[('leaf_01b', 'blk2', 'Pop_nigra_leaf_01b_baseColor.png'),
                                                  ('leaf_01c', 'blk2', 'Pop_nigra_leaf_01c_baseColor.png'),
                                                  ('leaf_01d', 'blk2', 'Pop_nigra_leaf_01d_baseColor.png'),
                                                  ('leaf_01e', 'blk2', 'Pop_nigra_leaf_01e_baseColor.png')]),
}
# the bark pictures, at a size of their own (they are long strips: the poplar's runs the trunk's whole length once)
BARKS = {
    'tamarisk_bark': ('tam15', 'Tamarix_bark_01_baseColor.png', (256, 1024)),
    'poplar_bark_lombardy': ('lomb2', 'Pop_nigra_bark_01_baseColor.png', (128, 2048)),
    'poplar_bark_black': ('blk2', 'Pop_nigra_bark_01_baseColor.png', (128, 2048)),
}


def tex_path(key, f):
    return os.path.join(DLR, 'm_' + key, 'x', 'textures', f)


def kind_of(mname):
    """a material's part: 'leaf' (cards), 'bark', or None (left out: leaf stalks, buds, cut ends)"""
    n = mname.lower().replace(' ', '_')
    if 'brch' in n or 'leaf_01' in n:
        return 'leaf'
    if 'bark' in n or 'dead_br' in n:
        return 'bark'
    return None


def tile_of(sheet, mname):
    n = mname.lower().replace(' ', '_')
    for i, (k, _, _) in enumerate(SHEETS[sheet]['tiles']):
        if k in n:
            return i
    raise SystemExit('no tile on the %s sheet for the material %s' % (sheet, mname))


def load(key, sheet):
    """the model's meshes in the world's frame, as one set of arrays (prep_trees.arrays' form), with each triangle's part and tile"""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(DLR, 'm_' + key, 'x', 'scene.gltf'))
    TV, TL, CO, UV, CN, KD, TI = [], [], [], [], [], [], []
    nv = nl = 0
    left = {}
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        me = o.data.copy(); me.transform(o.matrix_world)
        tv, tl, tm, co, uv, cn = P.arrays(me)
        names = [m.name if m else '' for m in me.materials] or ['']
        kinds = [kind_of(n) for n in names]
        kd = np.array([k or '' for k in kinds])[tm]
        for i, n in enumerate(names):
            if kinds[i] is None:
                left[n] = left.get(n, 0) + int((tm == i).sum())
        ti = np.array([tile_of(sheet, n) if k == 'leaf' else -1 for n, k in zip(names, kinds)], np.int32)[tm]
        TV.append(tv + nv); TL.append(tl + nl); CO.append(co); UV.append(uv); CN.append(cn); KD.append(kd); TI.append(ti)
        nv += len(co); nl += len(uv)
        bpy.data.meshes.remove(me)
    print('  left out:', left, flush=True)
    return (np.concatenate(TV), np.concatenate(TL), np.concatenate(CO), np.concatenate(UV), np.concatenate(CN),
            np.concatenate(KD), np.concatenate(TI))


def cards_upright(tv, tl, co, uv, cn, sel, tiles, grid):
    """every loose part of the selected triangles as one card in its own plane, its box on the picture upright (u and v), so it
    never reaches into the next tile of the sheet; corners (n, 4, 3), normals (n, 3), sheet uv corners (n, 4, 2), how far each
    corner is from the stalk (n, 4: 0 at the picture's top, where these pictures have the stalk), and the part's area (n,)"""
    t = tv[sel]; l = tl[sel]; ti = tiles[sel]
    g = coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), shape=(len(co), len(co)))
    _, lab = connected_components(g, directed=False)
    part = lab[t[:, 0]]
    order = np.argsort(part, kind='stable'); part_s = part[order]
    starts = np.r_[0, np.nonzero(np.diff(part_s))[0] + 1, len(part_s)]
    nc, nr = grid
    C, N, R, TIP, AR = [], [], [], [], []
    for a, b in zip(starts[:-1], starts[1:]):
        tri = order[a:b]
        Pp = co[t[tri].ravel()].astype(np.float64); Q = uv[l[tri].ravel()].astype(np.float64); NN = cn[l[tri].ravel()]
        X = np.c_[Q, np.ones(len(Q))]
        if np.linalg.matrix_rank(X) < 3:
            continue
        A, *_ = np.linalg.lstsq(X, Pp, rcond=None)
        u0, v0 = np.clip(Q.min(0), 0, 1); u1, v1 = np.clip(Q.max(0), 0, 1)
        if u1 - u0 < 1e-4 or v1 - v0 < 1e-4:
            continue
        q4 = np.array([[u0, v0], [u1, v0], [u1, v1], [u0, v1]])
        n = np.cross(A[0], A[1]); ln = np.linalg.norm(n)
        if ln < 1e-12:
            continue
        n /= ln
        if np.dot(n, NN.mean(0)) < 0:
            n = -n
        T3 = Pp.reshape(-1, 3, 3)
        area = 0.5 * np.linalg.norm(np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0]), axis=1).sum()
        k = int(ti[tri[0]]); col, row = k % nc, k // nc
        sq = np.c_[(q4[:, 0] + col) / nc, (q4[:, 1] + (nr - 1 - row)) / nr]       # the tile on the sheet (uv's v rises upward)
        C.append(np.c_[q4, np.ones(4)] @ A); N.append(n); R.append(sq); AR.append(area)
        TIP.append((v1 - q4[:, 1]) / (v1 - v0))
    return np.array(C), np.array(N), np.array(R), np.array(TIP), np.array(AR)


def leaf_area(sheet, C, R):
    """each card's leaf as the light meets it: the card's own area times the share of its box the leaf covers on the sheet (a
    tamarisk's spray fills about a third of its box, a poplar's leaf about half; prep_trees takes three quarters for the scans' leaves)"""
    a = np.asarray(Image.open(os.path.join(WORK, sheet + '_alpha.png')), np.float64) / 255.0
    H, W = a.shape
    S = np.zeros((H + 1, W + 1)); S[1:, 1:] = a.cumsum(0).cumsum(1)
    u0 = R[:, :, 0].min(1); u1 = R[:, :, 0].max(1); v0 = R[:, :, 1].min(1); v1 = R[:, :, 1].max(1)
    x0 = np.clip(np.floor(u0 * W), 0, W - 1).astype(int); x1 = np.maximum(np.clip(np.ceil(u1 * W), 0, W).astype(int), x0 + 1)
    y0 = np.clip(np.floor((1 - v1) * H), 0, H - 1).astype(int); y1 = np.maximum(np.clip(np.ceil((1 - v0) * H), 0, H).astype(int), y0 + 1)
    cover = (S[y1, x1] - S[y0, x1] - S[y1, x0] + S[y0, x0]) / ((y1 - y0) * (x1 - x0))
    card = np.linalg.norm(np.cross(C[:, 1] - C[:, 0], C[:, 3] - C[:, 0]), axis=1)
    return cover * card, cover


def make_sheet(name):
    """the sheet's tiles side by side (colour and cut apart), then made ready by prep_trees.sheet: the colour carried under the cut,
    a JPEG and a grey PNG"""
    s = SHEETS[name]; nc, nr = s['grid']
    ims = [Image.open(tex_path(k, f)).convert('RGBA') for _, k, f in s['tiles']]
    w, h = ims[0].size
    big = Image.new('RGBA', (w * nc, h * nr), (0, 0, 0, 0))
    for i, im in enumerate(ims):
        big.paste(im.resize((w, h), Image.LANCZOS), ((i % nc) * w, (i // nc) * h))
    rgb = os.path.join(WORK, name + '_rgb.png'); a = os.path.join(WORK, name + '_alpha.png')
    col = big.convert('RGB')
    if s.get('tone'):                                   # 8.80: the poplar's yellow olive (mean #566615) turned to a deeper living green, the
        hue_to, sat_k, val_k = s['tone']                # tamarisk's grey green kept cool; brown stems and twigs only a little darker
        col = Image.fromarray(P.greener(np.asarray(col), hue_to, sat_k, val_k).astype(np.uint8))
    col.save(rgb); big.getchannel('A').save(a)
    return P.sheet(name, rgb, a, s['size'])


def make_bark(name):
    key, f, size = BARKS[name]
    p = os.path.join(TEX, name + '.jpg')
    Image.open(tex_path(key, f)).convert('RGB').resize(size, Image.LANCZOS).save(p, 'JPEG', quality=86, optimize=True)
    return {name: os.path.basename(p)}


def main():
    os.makedirs(KEEP, exist_ok=True)
    for f in ('trees.json', 'trees.bin'):
        if not os.path.exists(os.path.join(KEEP, f)):
            shutil.copy(os.path.join(OUT, f), KEEP)
    old = json.load(open(os.path.join(KEEP, 'trees.json')))
    old_bin = open(os.path.join(KEEP, 'trees.bin'), 'rb').read()
    tex = {k: v for k, v in old['tex'].items() if k.startswith('searsia')}
    for k, f in old['tex'].items():                     # the scans' pictures no tree uses now, kept aside
        if k not in tex and os.path.exists(os.path.join(TEX, f)):
            shutil.move(os.path.join(TEX, f), os.path.join(KEEP, f))
    if os.path.exists(os.path.join(TEX, 'olive_sprig.json')):
        shutil.move(os.path.join(TEX, 'olive_sprig.json'), os.path.join(KEEP, 'olive_sprig.json'))
    for s in SHEETS:
        tex.update(make_sheet(s))
    for b in BARKS:
        tex.update(make_bark(b))

    bin_f = open(os.path.join(OUT, 'trees.bin'), 'wb'); off = 0
    man = {'tex': tex, 'variants': [], 'offScale': OFF_S}

    def put(a, dtype=None):
        nonlocal off
        b = a if isinstance(a, (bytes, bytearray)) else np.ascontiguousarray(a, dtype=dtype).tobytes()
        r = [off, len(b)]; bin_f.write(b); off += len(b)
        pad = (-off) % 4
        if pad:
            bin_f.write(b'\0' * pad); off += pad
        return r

    def put_common(L, quant_uv):
        nrm = np.clip(np.round(L['nrm'] * 127), -127, 127).astype(np.int8)
        nrm4 = np.c_[nrm, np.zeros((len(nrm), 1), np.int8)]
        rec = {'nv': int(len(L['pos'])), 'ni': int(len(L['idx'])), 'pos': put(L['pos'], np.float32), 'nrm': put(nrm4, np.int8)}
        if quant_uv:
            rec['uv'] = put(np.clip(np.round(L['uv'] * 65535), 0, 65535), np.uint16); rec['uvq'] = 1
        else:
            rec['uv'] = put(L['uv'], np.float32); rec['uvq'] = 0
        rec['wind'] = put(np.clip(np.round(L['wind'] * 255), 0, 255), np.uint8)
        big = len(L['pos']) > 65535
        rec['idx'] = put(L['idx'], np.uint32 if big else np.uint16); rec['i32'] = int(big)
        return rec

    for group, key, name, H, kc, kb, sheet, bark in TREES:
        print('%s (%s, in the place of the %s)' % (name, key, group), flush=True)
        tv, tl, co, uv, cn, kd, ti = load(key, sheet)
        barksel = kd == 'bark'; leafsel = kd == 'leaf'
        # the tree on its own foot: the bark's lowest ring at the middle, the ground at nought, the height as kept
        bv = np.unique(tv[barksel].ravel()); B = co[bv]
        z0 = float(B[:, 2].min()); top = float(co[:, 2].max())
        foot = B[B[:, 2] < z0 + 0.04 * (top - z0)][:, :2].mean(0)
        s = H / (top - z0)
        co = ((co - np.array([foot[0], foot[1], z0])) * s).astype(np.float32)
        print('  %d triangles: bark %d, leaves %d; %.2f m tall as made, kept %.2f units (scaled %.4f)' % (
            len(tv), barksel.sum(), leafsel.sum(), top - z0, H, s), flush=True)
        C, N, R, TIP, AR = cards_upright(tv, tl, co, uv, cn, leafsel, ti, SHEETS[sheet]['grid'])
        crown_c = C.reshape(-1, 3).mean(0)
        seed = 879 + len(man['variants'])
        bt = tv[barksel]
        tri_c = co[bt].mean(1)
        tri_a = 0.5 * np.linalg.norm(np.cross(co[bt[:, 1]] - co[bt[:, 0]], co[bt[:, 2]] - co[bt[:, 0]]), axis=1)
        mg = 0.08 * H                                   # the margin round the crown, as prep_trees leaves round its scans
        lo = np.minimum(C.reshape(-1, 3).min(0), co.min(0)) - mg; hi = np.maximum(C.reshape(-1, 3).max(0), co.max(0)) + mg
        LA, cover = leaf_area(sheet, C, R)
        print('  the leaf covers %.2f of its card (median); leaf area %.1f square units (the cards %.1f)' % (
            np.median(cover), LA.sum(), AR.sum()), flush=True)
        field, h = P.leaf_field(C.mean(1), LA, tri_c, tri_a * 0.5, lo, hi)

        k = min(kc[0], len(C))
        idx = np.sort(np.random.default_rng(seed).choice(len(C), k, replace=False))
        c, n, uvc, tipc = C[idx], N[idx], R[idx], TIP[idx]
        grow0 = max(1.0, min(GROW_MAX, 0.86 * math.sqrt(len(C) / max(k, 1)))) if k < len(C) else 1.0
        open_ = P.openness(c.mean(1), field, lo, h)
        Lf = P.leaf_set(c, n, uvc, tipc, open_, crown_c, seed, grow0)
        if Lf['maxoff'] > OFF_S:
            raise SystemExit('%s: a card reaches %.3f from its middle, over the %.2f its offsets can hold' % (name, Lf['maxoff'], OFF_S))
        lrec = put_common(Lf, True)
        lrec['off'] = put(np.c_[np.clip(np.round(Lf['off'] / OFF_S * 32767), -32767, 32767), np.zeros(len(Lf['off']))], np.int16)
        counts = [min(kc[i], Lf['n']) for i in range(3)]
        grows = [1.0] + [min(GROW_MAX / grow0, 0.93 * math.sqrt(counts[0] / counts[i])) for i in (1, 2)]
        lrec['levels'] = {P.LEVELS[i]: {'cards': counts[i], 'grow': round(grows[i], 3)} for i in range(3)}
        rec = {'group': group, 'name': name, 'height': round(H, 3), 'bark': bark, 'leaf': sheet, 'twig': None,
               'sprig': False, 'leaves': lrec, 'levels': {}}
        for i, lvl in enumerate(P.LEVELS):
            Lb = P.bark_level(tv, tl, co, uv, barksel, kb[i], name + '_' + lvl)
            ob_open = P.openness(Lb['blender'], field, lo, h)
            Lb['wind'] = np.c_[np.zeros(len(Lb['pos'])), np.zeros(len(Lb['pos'])), ob_open, np.zeros(len(Lb['pos']))]
            rec['levels'][lvl] = {'bark': put_common(Lb, False)}
            print('  %-4s bark %5d of %6d triangles' % (lvl, Lb['n'], Lb['of']), flush=True)
        print('  leaves: %5d cards (of %5d), near/mid/far %s grown %s; open to the sky %.2f..%.2f (mean %.2f); offsets up to %.3f' % (
            Lf['n'], len(C), counts, [round(g * grow0, 2) for g in grows], open_.min(), open_.max(), open_.mean(), Lf['maxoff']),
            flush=True)
        man['variants'].append(rec)

    # the bushes as they were: each buffer copied over, its place in the new file noted
    def carry(r):
        if isinstance(r, dict):
            return {k: (put(old_bin[v[0]:v[0] + v[1]]) if k in ('pos', 'nrm', 'uv', 'wind', 'idx', 'off') and isinstance(v, list)
                        else carry(v)) for k, v in r.items()}
        return r
    for v in old['variants']:
        if v['group'] == 'bush':
            man['variants'].append(carry(v))
            print('%s carried over as it was' % v['name'], flush=True)
    bin_f.close()
    json.dump(man, open(os.path.join(OUT, 'trees.json'), 'w'))
    print('trees.bin %.2f MB; pictures %s' % (off / 1e6, tex))


main()
