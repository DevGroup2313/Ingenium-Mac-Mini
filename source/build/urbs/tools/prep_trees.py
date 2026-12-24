"""The header's trees made light enough for the live city (Urbs). Version 4.

The same Poly Haven scans (CC0) that babylon7.py plants, at the level of detail it uses: island_tree_01 and _02 as its olives,
othonna_cerarioides a and b as its cypresses, searsia_burchellii medium, small and large as its bushes.

Leaves
  The olives: the scan's trunk and boughs, but its broad leaves (about 20 cm long at the size the city plants it) give way to olive
  sprigs (tools/olive_sprigs.py): short twigs with pairs of narrow leaves, dark grey-green above and silvery below, each set where one
  of the scan's leaves grew, in its plane, pointing the way it pointed.
  The cypresses and bushes: every leaf a card of its own picture, the smallest box round the leaf on the leaf sheet (turned with the
  leaf), laid in the leaf's own plane; their colour made a living green.
  One set of cards per tree, in a random order: near at hand all of them are drawn, further off the first part of them, each grown
  (in the page) so the crown stays as full.

Light inside the crown
  How open each leaf, twig and piece of bark is to the sky: the crown is measured as a cloud of leaf area on a grid, and from every
  point rays go out to the sky through it (more from above than from the side). A leaf deep in the crown is shaded, one on its top is
  not. Kept in each vertex, with the wind's numbers.

Wind
  Each vertex carries its own phase, how far it is from its stalk (0 at the stalk, 1 at the tip), and the openness above.

Writes OUT/trees.bin and OUT/trees.json and the pictures into TEX/. Read as a library only: nothing in the downloaded files runs.
python -I prep_trees.py DL_DIR OUT_DIR TEX_DIR
"""
import bpy, json, math, os, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull
from scipy import ndimage
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # this folder's own tools (not the downloads)
import olive_sprigs

DL = OUT = TEX = None      # set when run as a tool (below); tools/trees_plantcatalog.py (8.80) uses these functions and sets TEX itself

# group, species, object, cards (near, mid, far), bark triangles (near, mid, far), small-branch triangles (near, mid), pictures, sprigs
SPEC = [
    ('olive', 'island_tree_01', 'island_tree_01_LOD1', (9000, 3600, 1300), (4200, 2000, 900), (9000, 3000), 'bark_island_01', 'olive_sprig', 'twigs_island', True),
    ('olive', 'island_tree_02', 'island_tree_02_LOD1', (7200, 2900, 1100), (3600, 1800, 800), (8000, 2600), 'bark_island_02', 'olive_sprig', 'twigs_island', True),
    ('cypress', 'othonna_cerarioides', 'othonna_cerarioides_a_LOD1', (7000, 2800, 1300), (3000, 1500, 700), (0, 0), 'othonna_bark', 'othonna', None, False),
    ('cypress', 'othonna_cerarioides', 'othonna_cerarioides_b_LOD1', (4528, 2200, 1000), (2400, 1200, 600), (0, 0), 'othonna_bark', 'othonna', None, False),
    ('bush', 'searsia_burchellii', 'searsia_burchellii_medium_LOD1', (9000, 3600, 1400), (3600, 1800, 800), (0, 0), 'searsia_bark', 'searsia', None, False),
    ('bush', 'searsia_burchellii', 'searsia_burchellii_small_LOD1', (3437, 1700, 800), (2200, 1100, 500), (0, 0), 'searsia_bark', 'searsia', None, False),
    ('bush', 'searsia_burchellii', 'searsia_burchellii_large_LOD2', (10000, 4000, 1700), (4200, 2000, 900), (0, 0), 'searsia_bark', 'searsia', None, False),
]
LEVELS = ('near', 'mid', 'far')
GROW_MAX = 3.4
SPRIG_LEN = 3.0          # a sprig's length, in lengths of the scan's own leaf (5 cm in the scan, about 9 cm as planted: a sprig of about 27 cm)
OFF_S = 0.5              # card corners are kept as offsets from the card's middle, in this many units at most


def blend_path(sp):
    return os.path.join(DL, sp + '_blend', sp + '_1k.blend')


def arrays(me):
    me.calc_loop_triangles()
    nt = len(me.loop_triangles)
    tv = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('vertices', tv)
    tl = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('loops', tl)
    tm = np.empty(nt, np.int32); me.loop_triangles.foreach_get('material_index', tm)
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co)
    uv = np.zeros(len(me.loops) * 2, np.float32)
    if me.uv_layers.active:
        me.uv_layers.active.data.foreach_get('uv', uv)
    cn = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get('vector', cn)
    return tv.reshape(-1, 3), tl.reshape(-1, 3), tm, co.reshape(-1, 3), uv.reshape(-1, 2), cn.reshape(-1, 3)


def to_three(a):
    return np.stack([a[..., 0], a[..., 2], -a[..., 1]], axis=-1)


def kind_of(name):
    n = name.lower()
    if n.endswith('_leaves'):
        return 'leaf'
    if n.endswith('_twigs'):
        return 'twig'
    if n.endswith('_branches'):
        return 'branch'
    return 'bark'


def box2(Q):
    """the smallest box (any turn) round points in the sheet: its four corners, in turn"""
    try:
        h = Q[ConvexHull(Q).vertices]
    except Exception:
        h = Q
    e = np.roll(h, -1, 0) - h
    best = None
    for a in np.unique(np.round(np.mod(np.arctan2(e[:, 1], e[:, 0]), np.pi / 2), 6)):
        c, s_ = math.cos(a), math.sin(a)
        R = np.array([[c, s_], [-s_, c]])
        P = h @ R.T
        lo = P.min(0); hi = P.max(0); area = float(np.prod(hi - lo))
        if best is None or area < best[0]:
            best = (area, R, lo, hi)
    _, R, lo, hi = best
    return np.array([[lo[0], lo[1]], [hi[0], lo[1]], [hi[0], hi[1]], [lo[0], hi[1]]]) @ R


def cards(tv, tl, co, uv, cn, sel, stalk_v):
    """every loose part of the selected triangles as one card in its own plane: corners (n, 4, 3), normals (n, 3), uv corners (n, 4, 2),
    how far each corner is from the stalk (n, 4), and the part's own area (n,)"""
    t = tv[sel]; l = tl[sel]
    nv = len(co)
    g = coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), shape=(nv, nv))
    _, lab = connected_components(g, directed=False)
    part = lab[t[:, 0]]
    order = np.argsort(part, kind='stable'); part_s = part[order]
    starts = np.r_[0, np.nonzero(np.diff(part_s))[0] + 1, len(part_s)]
    C, N, R, TIP, AR = [], [], [], [], []
    for a, b in zip(starts[:-1], starts[1:]):
        tri = order[a:b]
        P = co[t[tri].ravel()].astype(np.float64); Q = uv[l[tri].ravel()].astype(np.float64); NN = cn[l[tri].ravel()]
        X = np.c_[Q, np.ones(len(Q))]
        if np.linalg.matrix_rank(X) < 3:
            continue
        A, *_ = np.linalg.lstsq(X, P, rcond=None)
        u0, v0 = Q.min(0); u1, v1 = Q.max(0)
        if u1 - u0 < 1e-5 or v1 - v0 < 1e-5:
            continue
        q4 = box2(np.unique(np.round(Q, 7), axis=0))
        rect = np.c_[q4, np.ones(4)]
        n = np.cross(A[0], A[1]); ln = np.linalg.norm(n)
        if ln < 1e-12:
            continue
        n /= ln
        if np.dot(n, NN.mean(0)) < 0:
            n = -n
        T3 = P.reshape(-1, 3, 3)
        area = 0.5 * np.linalg.norm(np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0]), axis=1).sum()
        C.append(rect @ A); N.append(n); R.append(q4); AR.append(area)
        TIP.append(np.clip((q4[:, 1] - v0) / (v1 - v0), 0, 1) if stalk_v else [0.55] * 4)
    return np.array(C), np.array(N), np.array(R), np.array(TIP), np.array(AR)


def sprig_cards(C, N, TIP, tiles, k, seed):
    """olive sprigs where k of the scan's leaves grew: each a card in that leaf's plane, its base at the leaf's stalk, pointing the
    way the leaf pointed, about SPRIG_LEN of the leaf's length long; a sprig picture chosen at random for each, some of them mirrored"""
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(C), min(k, len(C)), replace=False)
    c = C[idx]; tip = TIP[idx]; n = N[idx]
    lo = (tip < 0.5)[..., None]; hi = ~lo
    base = (c * lo).sum(1) / np.maximum(lo.sum(1), 1); top = (c * hi).sum(1) / np.maximum(hi.sum(1), 1)
    d = top - base; ll = np.linalg.norm(d, axis=1, keepdims=True); d /= np.maximum(ll, 1e-9)
    L = np.median(ll) * SPRIG_LEN * rng.uniform(0.85, 1.15, (len(c), 1))
    print('  the scan\'s leaf %.3f long (median); sprigs %.3f' % (np.median(ll), np.median(ll) * SPRIG_LEN), flush=True)
    s = np.cross(n, d); s /= np.maximum(np.linalg.norm(s, axis=1, keepdims=True), 1e-9)
    asp = tiles['aspect']
    W = L * asp
    b0 = base - d * L * 0.12
    corners = np.stack([b0 - s * W / 2, b0 + s * W / 2, b0 + d * L + s * W / 2, b0 + d * L - s * W / 2], axis=1)
    T = np.array(tiles['tiles'])[rng.integers(len(tiles['tiles']), size=len(c))]          # u0, v0, u1, v1
    flip = rng.random(len(c)) < 0.5
    u0 = np.where(flip, T[:, 2], T[:, 0]); u1 = np.where(flip, T[:, 0], T[:, 2])
    uvc = np.stack([np.c_[u0, T[:, 1]], np.c_[u1, T[:, 1]], np.c_[u1, T[:, 3]], np.c_[u0, T[:, 3]]], axis=1)
    tipc = np.tile(np.array([0.0, 0.0, 1.0, 1.0]), (len(c), 1))
    return corners, n, uvc, tipc


def openness(points, field, lo, h):
    """how open each point is to the sky through the crown: rays from it through the cloud of leaf area, more from above"""
    D = []
    nf = 64; ga = math.pi * (3 - math.sqrt(5))
    for i in range(nf):
        z = 1 - (i + 0.5) / nf * 2; r = math.sqrt(max(0.0, 1 - z * z)); a = ga * i
        if z > -0.25:
            D.append((r * math.cos(a), r * math.sin(a), z))
    D = np.array(D); w = np.clip(0.35 + 0.65 * D[:, 2], 0.08, None)
    steps = np.arange(1, int(2.2 * max(field.shape)) + 1) * 0.7 + 0.5
    out = np.empty(len(points))
    for a in range(0, len(points), 400):
        P = (points[a:a + 400] - lo) / h                                       # in cells
        S = P[:, None, None, :] + D[None, :, None, :] * steps[None, None, :, None]
        dens = ndimage.map_coordinates(field, S.reshape(-1, 3).T, order=1, mode='constant', cval=0.0).reshape(S.shape[:3])
        tau = dens.sum(2) * 0.7 * h * 0.5                                       # G = 0.5: leaves face every way
        out[a:a + 400] = (np.exp(-tau) * w).sum(1) / w.sum()
    return out


def leaf_field(centres, areas, extra_pts, extra_area, lo, hi, cells=44):
    h = float((hi - lo).max()) / cells
    shape = tuple(np.ceil((hi - lo) / h).astype(int) + 3)
    f = np.zeros(shape)
    for P, A in ((centres, areas), (extra_pts, extra_area)):
        if len(P):
            ix = np.clip(np.floor((P - lo) / h).astype(int), 0, np.array(shape) - 1)
            np.add.at(f, (ix[:, 0], ix[:, 1], ix[:, 2]), A)
    f = ndimage.gaussian_filter(f / h ** 3, 0.8)
    return f, h


def crown_normals(c, n, crown_c):
    """each card's normal leans outward from the crown's middle, so the crown takes the light as one body"""
    cen = c.mean(1)
    radial = cen - crown_c
    radial[:, 2] *= 1.4
    radial /= np.maximum(np.linalg.norm(radial, axis=1, keepdims=True), 1e-6)
    nl = n * np.sign(np.sum(n * radial, axis=1, keepdims=True) + 1e-9)
    nn = 0.42 * nl + 0.58 * radial
    return nn / np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-6)


def leaf_set(c, n, uvc, tipc, open_, crown_c, seed, grow0):
    """one set of cards for every level: random order (so the first part is an even share of the crown), the middle of each card as
    its place and the corners as offsets (grown in the page)"""
    k = len(c)
    rng = np.random.default_rng(seed)
    order = rng.permutation(k)
    c = c[order]; n = n[order]; uvc = uvc[order]; tipc = tipc[order]; open_ = open_[order]
    cen = c.mean(1, keepdims=True)
    off = (c - cen) * grow0
    nn = crown_normals(c, n, crown_c)
    phase = rng.random(k)
    pos = to_three(np.repeat(cen, 4, axis=1).reshape(-1, 3)).astype(np.float32)
    offt = to_three(off.reshape(-1, 3))
    nrm = np.repeat(to_three(nn), 4, axis=0)
    wind = np.stack([np.repeat(phase, 4), tipc.reshape(-1), np.repeat(open_, 4), np.zeros(k * 4)], axis=-1)
    q = np.arange(k, dtype=np.uint32)[:, None] * 4
    ix = (q + np.array([0, 1, 2, 0, 2, 3], np.uint32)).reshape(-1)
    return dict(pos=pos, off=offt, nrm=nrm, uv=uvc.reshape(-1, 2), wind=wind, idx=ix, n=k, maxoff=float(np.abs(offt).max()))


def bark_level(tv, tl, co, uv, sel, target, name):
    """the bark's triangles as a mesh of their own, thinned by Decimate (collapse), smooth, then read back with its uvs. Where the bark
    is many loose pieces (a bush's twigs), the largest are kept first, up to four times the budget, as Decimate cannot thin a piece of
    a few triangles any further"""
    t = tv[sel]; l = tl[sel]
    g = coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), shape=(len(co), len(co)))
    _, lab = connected_components(g, directed=False)
    part = lab[t[:, 0]]
    ids, cnt = np.unique(part, return_counts=True)
    if len(ids) > 1 and len(t) > target * 4:
        lo = np.full((part.max() + 1, 3), np.inf); hi = np.full((part.max() + 1, 3), -np.inf)
        P3 = co[t]
        np.minimum.at(lo, part, P3.min(1)); np.maximum.at(hi, part, P3.max(1))
        size = np.linalg.norm(hi[ids] - lo[ids], axis=1)
        order = np.argsort(-size)
        keep_n = np.searchsorted(np.cumsum(cnt[order]), target * 4) + 1
        keep = set(ids[order[:keep_n]].tolist())
        m = np.array([q in keep for q in part])
        t = t[m]; l = l[m]
    used, inv = np.unique(t.ravel(), return_inverse=True)
    me = bpy.data.meshes.new(name + '_bark')
    me.vertices.add(len(used)); me.vertices.foreach_set('co', co[used].ravel())
    nt = len(t)
    me.loops.add(nt * 3); me.polygons.add(nt)
    me.loops.foreach_set('vertex_index', inv.astype(np.int32))
    me.polygons.foreach_set('loop_start', np.arange(0, nt * 3, 3, dtype=np.int32))
    me.polygons.foreach_set('loop_total', np.full(nt, 3, np.int32))
    uvl = me.uv_layers.new(name='UV'); uvl.data.foreach_set('uv', uv[l.ravel()].ravel())
    me.update(calc_edges=True); me.validate()
    ob = bpy.data.objects.new(name + '_bark', me); bpy.context.scene.collection.objects.link(ob)
    ratio = min(1.0, target / max(nt, 1))
    if ratio < 1.0:
        md = ob.modifiers.new('dec', 'DECIMATE'); md.decimate_type = 'COLLAPSE'; md.ratio = ratio; md.use_collapse_triangulate = True
    dg = bpy.context.evaluated_depsgraph_get()
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me2.shade_smooth()
    tv2, tl2, _, co2, uv2, cn2 = arrays(me2)
    Pb = co2[tv2.ravel()]
    P = to_three(Pb); Nn = to_three(cn2[tl2.ravel()]); UVc = uv2[tl2.ravel()]
    key = np.c_[np.round(P, 4), np.round(Nn, 2), np.round(UVc, 4)]
    uk, first, inv2 = np.unique(key, axis=0, return_index=True, return_inverse=True)
    out = dict(pos=P[first].astype(np.float32), nrm=Nn[first], uv=UVc[first].astype(np.float32), blender=Pb[first],
               idx=inv2.reshape(-1).astype(np.uint32), n=len(tl2), of=int(sel.sum()))
    bpy.data.objects.remove(ob); bpy.data.meshes.remove(me)
    return out


def twig_set(tv, tl, co, uv, cn, sel, budget, seed):
    """the olive's small branches as they are: a share of the pieces chosen at random so they spread through the whole crown, in a
    random order of pieces, so the first part of them is an even share for the middle distance"""
    t = tv[sel]; l = tl[sel]
    g = coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), shape=(len(co), len(co)))
    _, lab = connected_components(g, directed=False)
    ids, inv, cnt = np.unique(lab[t[:, 0]], return_inverse=True, return_counts=True)
    order = np.random.default_rng(seed).permutation(len(ids))
    nkeep = np.searchsorted(np.cumsum(cnt[order]), budget)
    rank = np.full(len(ids), -1); rank[order[:nkeep]] = np.arange(nkeep)
    r = rank[inv.reshape(-1)]
    m = r >= 0
    t = t[m]; l = l[m]; r = r[m]
    srt = np.argsort(r, kind='stable'); t = t[srt]; l = l[srt]; r = r[srt]
    Pb = co[t.ravel()]
    P = to_three(Pb); Nn = to_three(cn[l.ravel()]); UVc = uv[l.ravel()]
    key = np.c_[np.round(P, 4), np.round(Nn, 2), np.round(UVc, 4)]
    _, first, inv2 = np.unique(key, axis=0, return_index=True, return_inverse=True)
    # the triangles stay in the order of their pieces, so the first part of the index is the first pieces
    return dict(pos=P[first].astype(np.float32), nrm=Nn[first], uv=UVc[first].astype(np.float32), blender=Pb[first],
                idx=inv2.reshape(-1).astype(np.uint32), n=len(t), of=int(sel.sum()), piece_tris=np.cumsum(np.bincount(r)))


def fill(rgb, a):
    """the leaves' own colour carried under every cut-away part, taken from solid texels only (so no pale edge from the photograph's
    background creeps in): the picture is halved again and again, each texel the mean of the solid leaf in it (pull); then, coming
    back up, every texel that is not solid leaf takes its smaller copy's colour (push)"""
    m = (a > 200).astype(np.float64)
    c = rgb.astype(np.float64) * m[..., None]; w = m
    levels = [(c, w)]
    while min(c.shape[:2]) > 1:
        H, W = c.shape[:2]
        c = c.reshape(H // 2, 2, W // 2, 2, 3).sum((1, 3)); w = w.reshape(H // 2, 2, W // 2, 2).sum((1, 3))
        levels.append((c, w))
    col = levels[-1][0] / np.maximum(levels[-1][1], 1e-9)[..., None]
    for c, w in reversed(levels[:-1]):
        up = np.repeat(np.repeat(col, 2, 0), 2, 1)
        col = np.where((w > 0)[..., None], c / np.maximum(w, 1e-9)[..., None], up)
    return np.clip(np.round(col), 0, 255).astype(np.uint8)


def greener(rgb, hue_to, sat_k, val_k, keep_brown=0.9):
    """the leaves made a living green: greenish and yellowish texels turned toward hue_to (degrees), their colour deepened by sat_k and
    their light by val_k; brown and grey texels (stalks, twigs) only a little darker"""
    x = rgb.astype(np.float64) / 255.0
    mx = x.max(2); mn = x.min(2); dl = mx - mn
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    hue = np.zeros_like(mx)
    m = dl > 1e-6
    rm = m & (mx == r); gm = m & (mx == g) & ~rm; bm = m & ~rm & ~gm
    hue[rm] = (60 * ((g - b)[rm] / dl[rm])) % 360
    hue[gm] = 60 * ((b - r)[gm] / dl[gm]) + 120
    hue[bm] = 60 * ((r - g)[bm] / dl[bm]) + 240
    sat = np.where(mx > 1e-6, dl / np.maximum(mx, 1e-6), 0)
    leafy = np.clip((hue - 38) / 14, 0, 1) * np.clip((175 - hue) / 20, 0, 1) * np.clip((sat - 0.06) / 0.08, 0, 1)
    h2 = hue + (hue_to - hue) * 0.75
    s2 = np.clip(sat * sat_k, 0, 0.72)
    v2 = mx * val_k
    # back to rgb
    c = v2 * s2; hp = (h2 % 360) / 60; xx = c * (1 - np.abs(hp % 2 - 1)); z = np.zeros_like(c)
    seg = np.floor(hp).astype(int) % 6
    rgb2 = np.select([seg[..., None] == i for i in range(6)],
                     [np.stack(v, -1) for v in ((c, xx, z), (xx, c, z), (z, c, xx), (z, xx, c), (xx, z, c), (c, z, xx))])
    rgb2 = rgb2 + (v2 - c)[..., None]
    out = x * keep_brown * (1 - leafy[..., None]) + rgb2 * leafy[..., None]
    return np.clip(out * 255, 0, 255)


def sheet(name, diff, alpha, size, tint=None, out_name=None):
    """a picture for the live city. A leaf sheet is written as two: its colour (JPEG, the leaves' colour carried under the cut-away
    parts) and its cut (a grey PNG). Kept apart, no browser can drop the colour under the cut, as some do with a picture that holds
    both, and each is made smaller on its own, so a far leaf keeps both its green and its edge"""
    out_name = out_name or name
    p = os.path.join(TEX, out_name + '.jpg')
    im = Image.open(diff).convert('RGB')
    rgb = np.array(im).astype(np.float64)
    if tint:
        rgb = greener(rgb, *tint)
    if not alpha:
        Image.fromarray(rgb.astype(np.uint8)).resize((size, size), Image.LANCZOS).save(p, 'JPEG', quality=86, optimize=True)
        return {out_name: os.path.basename(p)}
    a = np.array(Image.open(alpha).convert('L').resize(im.size, Image.LANCZOS))
    a[np.array(im).min(axis=2) > 215] = 0               # stray white marks on a sheet, not leaves
    Image.fromarray(fill(rgb, a)).resize((size, size), Image.LANCZOS).save(p, 'JPEG', quality=88, optimize=True)
    pa = os.path.join(TEX, out_name + '_a.png')
    Image.fromarray(a).resize((size, size), Image.LANCZOS).save(pa, 'PNG', optimize=True)
    return {out_name: os.path.basename(p), out_name + '_a': os.path.basename(pa)}


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    I1 = DL + '/island_tree_01_blend/textures/'
    OT = DL + '/othonna_cerarioides_blend/textures/'
    SE = DL + '/searsia_burchellii_blend/textures/'
    tex = {}
    t_sprig, tiles = olive_sprigs.make(I1 + 'island_tree_01_leaves_diff_1k.png', I1 + 'island_tree_01_leaves_alpha_1k.png', TEX)
    tex.update(t_sprig)
    tiles = {'tiles': tiles, 'aspect': olive_sprigs.TW / olive_sprigs.TH}
    tex.update(sheet('bark_island_01', I1 + 'island_tree_01_diff_1k.jpg', None, 512))
    tex.update(sheet('bark_island_02', DL + '/island_tree_02_blend/textures/island_tree_02_diff_1k.jpg', None, 512))
    tex.update(sheet('twigs_island', I1 + 'island_tree_01_branches_diff_1k.png', None, 512))
    # the cypress: its grey-green leaves a deeper, cooler green; its stems as they are
    tex.update(sheet('othonna', OT + 'othonna_cerarioides_diff_1k.jpg', OT + 'othonna_cerarioides_alpha_1k.png', 1024, tint=(118, 1.55, 0.72, 0.92)))
    tex.update(sheet('othonna_bark', OT + 'othonna_cerarioides_diff_1k.jpg', None, 512, tint=(100, 1.2, 0.85, 0.85), out_name='othonna_bark'))
    # the bush: its dry grey leaves a living green, its pale twigs a little darker
    tex.update(sheet('searsia', SE + 'searsia_burchellii_diff_1k.jpg', SE + 'searsia_burchellii_alpha_1k.png', 1024, tint=(105, 1.9, 0.72, 0.78)))
    tex.update(sheet('searsia_bark', SE + 'searsia_burchellii_diff_1k.jpg', None, 512, tint=(100, 1.2, 0.8, 0.74), out_name='searsia_bark'))

    bin_f = open(os.path.join(OUT, 'trees.bin'), 'wb'); off = 0
    man = {'tex': tex, 'variants': [], 'offScale': OFF_S}

    def put(a, dtype):
        nonlocal off
        b = np.ascontiguousarray(a, dtype=dtype).tobytes()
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

    loaded = {}
    for group, sp, obname, kc, kb, kt, tbark, tleaf, ttwig, sprig in SPEC:
        if obname not in loaded:
            names = [s[2] for s in SPEC if s[1] == sp]
            with bpy.data.libraries.load(blend_path(sp), link=False) as (src, dst):
                dst.objects = [n for n in src.objects if n in names]
            for o in dst.objects:
                loaded[o.name] = o
        ob = loaded[obname]
        tv, tl, tm, co, uv, cn = arrays(ob.data)
        kinds = np.array([kind_of(m.name if m else '') for m in ob.data.materials])
        tk = kinds[tm]
        leafsel = tk == 'leaf'                     # the bushes' twig cards are left out: their boxes hold other twigs and leaves
        barksel = tk == 'bark'
        twigsel = tk == 'branch'
        stalk_v = sp.startswith('island')
        C, N, R, TIP, AR = cards(tv, tl, co, uv, cn, leafsel, stalk_v)
        crown_c = C.reshape(-1, 3).mean(0)
        top = float(co[:, 2].max())
        seed = 7 + len(man['variants'])

        # the cloud of leaf area the light passes through: every leaf of the scan, and its small branches
        bt = tv[twigsel | barksel]
        tri_c = co[bt].mean(1)
        tri_a = 0.5 * np.linalg.norm(np.cross(co[bt[:, 1]] - co[bt[:, 0]], co[bt[:, 2]] - co[bt[:, 0]]), axis=1)
        lo = np.minimum(C.reshape(-1, 3).min(0), co.min(0)) - 0.3; hi = np.maximum(C.reshape(-1, 3).max(0), co.max(0)) + 0.3
        field, h = leaf_field(C.mean(1), AR * 0.75, tri_c, tri_a * 0.5, lo, hi)

        if sprig:
            c, n, uvc, tipc = sprig_cards(C, N, TIP, tiles, kc[0], seed)
            grow0 = 1.0
        else:
            k = min(kc[0], len(C))
            idx = np.sort(np.random.default_rng(seed).choice(len(C), k, replace=False))
            c, n, uvc, tipc = C[idx], N[idx], R[idx], TIP[idx]
            grow0 = max(1.0, min(GROW_MAX, 0.86 * math.sqrt(len(C) / max(k, 1)))) if k < len(C) else 1.0
        open_ = openness(c.mean(1), field, lo, h)
        Lf = leaf_set(c, n, uvc, tipc, open_, crown_c, seed, grow0)
        lrec = put_common(Lf, True)
        lrec['off'] = put(np.c_[np.clip(np.round(Lf['off'] / OFF_S * 32767), -32767, 32767), np.zeros(len(Lf['off']))], np.int16)
        counts = [min(kc[i], Lf['n']) for i in range(3)]
        grows = [1.0] + [min(GROW_MAX / grow0, 0.93 * math.sqrt(counts[0] / counts[i])) for i in (1, 2)]
        lrec['levels'] = {LEVELS[i]: {'cards': counts[i], 'grow': round(grows[i], 3)} for i in range(3)}
        rec = {'group': group, 'name': obname, 'height': round(top, 3), 'bark': tbark, 'leaf': tleaf, 'twig': ttwig,
               'sprig': bool(sprig), 'leaves': lrec, 'levels': {}}

        for i, lvl in enumerate(LEVELS):
            Lb = bark_level(tv, tl, co, uv, barksel, kb[i], obname + '_' + lvl)
            ob_open = openness(Lb['blender'], field, lo, h)
            Lb['wind'] = np.c_[np.zeros(len(Lb['pos'])), np.zeros(len(Lb['pos'])), ob_open, np.zeros(len(Lb['pos']))]
            rec['levels'][lvl] = {'bark': put_common(Lb, False)}
            print('%-34s %-4s bark %5d of %6d triangles' % (obname, lvl, Lb['n'], Lb['of']), flush=True)
        if ttwig and kt[0] and twigsel.any():
            Lt = twig_set(tv, tl, co, uv, cn, twigsel, kt[0], 11 + len(man['variants']))
            Lt['wind'] = np.c_[np.zeros(len(Lt['pos'])), np.full(len(Lt['pos']), 0.35), openness(Lt['blender'], field, lo, h), np.zeros(len(Lt['pos']))]
            trec = put_common(Lt, False)
            # the middle distance draws the first pieces only: as many triangles as its share
            pt = Lt['piece_tris']
            mid_tris = int(pt[min(len(pt) - 1, np.searchsorted(pt, kt[1]))]) if kt[1] else 0
            trec['levels'] = {'near': int(Lt['n']) * 3, 'mid': mid_tris * 3}
            rec['twigs'] = trec
            print('%-34s small branches %5d of %6d triangles (middle distance %d)' % (obname, Lt['n'], Lt['of'], mid_tris), flush=True)
        print('%-34s %s %5d cards (of %5d leaves), near/mid/far %s grown %s; open to the sky %.2f..%.2f (mean %.2f); offsets up to %.3f' % (
            obname, 'sprigs' if sprig else 'leaves', Lf['n'], len(C), counts, [round(g * grow0, 2) for g in grows],
            open_.min(), open_.max(), open_.mean(), Lf['maxoff']), flush=True)
        man['variants'].append(rec)
    bin_f.close()
    json.dump(man, open(os.path.join(OUT, 'trees.json'), 'w'))
    print('trees.bin %.2f MB; pictures %s' % (off / 1e6, tex))


if __name__ == '__main__':
    DL, OUT, TEX = sys.argv[-3], sys.argv[-2], sys.argv[-1]
    os.makedirs(TEX, exist_ok=True)
    main()
