"""Walls as hands made them, not as boxes: the city's parts are boxes, one island of faces each. Every island gets a number of its own
('hv', 0 to 1, from where it stands, so the same house has the same number by Day and by Night) for the materials to vary each
house's tone a little. Near the camera (r_fine) each island is rebuilt here: its edges rounded, its faces cut to a grid of about
L metres, and its surface pushed out and in by smooth noise (plaster that bulges and sags, tops and parapets worn into lumps by rain
and wind). Further out (radius) the edges are only rounded. The finer marks (trowel strokes, plaster fallen from the crude brick,
brick joints) are the materials' own (surfaces.py). The noise is a function of place only, so faces that meet move together.

    soften.apply(bpy, objects, (x, y), radius, r_fine) -> list of the objects made
"""
import math, random
import bmesh
from mathutils import Vector, noise

SOFT = {   # material: (bevel width, bulge, tops, foot) in metres; mud plaster rounds, bulges and wears most, burnt brick and cut
           # stone least (the amounts: a reconstruction, for walls some decades old)
    'mudplaster': (0.05, 0.06, 0.12, 0.06), 'mudplaster_lt': (0.05, 0.06, 0.12, 0.06), 'gypsum': (0.045, 0.05, 0.10, 0.05),
    'whitewash': (0.04, 0.04, 0.08, 0.03), 'brick_ph': (0.035, 0.010, 0.03, 0.0), 'pier_ph': (0.035, 0.008, 0.0, 0.0),
    'tower_ph': (0.05, 0.012, 0.03, 0.0), 'brick': (0.035, 0.010, 0.03, 0.0), 'street': (0.02, 0.0, 0.0, 0.0),
    'capstone_ph': (0.03, 0.004, 0.0, 0.0),
}


def _islands(bm):
    """the faces of a mesh grouped by the vertices they share (union and find)"""
    bm.verts.index_update()
    parent = list(range(len(bm.verts)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for f in bm.faces:
        r0 = find(f.verts[0].index)
        for v in f.verts[1:]:
            r = find(v.index)
            if r != r0:
                parent[r] = r0
    groups = {}
    for f in bm.faces:
        groups.setdefault(find(f.verts[0].index), []).append(f)
    return list(groups.values())


def _box(faces):
    xs, ys, zs = [], [], []
    for f in faces:
        for v in f.verts:
            xs.append(v.co.x); ys.append(v.co.y); zs.append(v.co.z)
    return min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)


def _dist2d(p, b):
    dx = max(b[0] - p[0], 0.0, p[0] - b[1])
    dy = max(b[2] - p[1], 0.0, p[1] - b[3])
    return math.hypot(dx, dy)


def _tiles(bm, centre, radius, tile):
    """cut the faces near the camera into patches about tile metres across, so that each is diced on its own and a long wall
    passing beside the camera is not diced finely along its whole length"""
    if not bm.verts:
        return
    lo = [min(v.co[i] for v in bm.verts) for i in range(3)]
    hi = [max(v.co[i] for v in bm.verts) for i in range(3)]
    for ax in range(3):
        a0, a1 = lo[ax], hi[ax]
        if ax < 2:
            a0, a1 = max(a0, centre[ax] - radius), min(a1, centre[ax] + radius)
        c = math.floor(a0 / tile) * tile + tile
        no = [0.0, 0.0, 0.0]; no[ax] = 1.0
        while c < a1:
            co = [0.0, 0.0, 0.0]; co[ax] = c
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)
            c += tile


def _new_object(bpy, ob, bm, name, mat):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = False
    nob = bpy.data.objects.new(name, me)
    for c in ob.users_collection:
        c.objects.link(nob)
    return nob


def _round(nob, width, segments):
    bev = nob.modifiers.new('rounded', 'BEVEL')
    bev.width = width; bev.segments = segments; bev.limit_method = 'ANGLE'; bev.angle_limit = math.radians(35.0)
    bev.profile = 0.5; bev.use_clamp_overlap = True; bev.harden_normals = False


T_STEP = 0.55          # (the thickest a tooth of a street front stands out: city.py's teeth reach 0.52 m)


def _rebuild(bm, cam, width, bulge, tops, foot, L=0.45, Lnear=0.16, segs=3):
    """round the edges, cut the faces to about L metres (finer, down to Lnear, close to the camera), then push the surface out and
    in: broad bulges, parapet tops worn into lumps, the foot of each wall eaten back where water and salt stood (a reconstruction)"""
    # (each piece's thickness: the least breadth across its upright faces; a thin piece, such as a tooth of a street front that
    # stands out 11 to 17 cm, is rounded and bulged in proportion, or its step would read as a pipe)
    thk = bm.faces.layers.float.get('thk') or bm.faces.layers.float.new('thk')
    for grp in _islands(bm):
        vs = list({v for f in grp for v in f.verts}); seen = set(); t = 1e9
        for f in grp:
            n = f.normal
            if abs(n.z) > 0.3:
                continue
            h = math.hypot(n.x, n.y)
            key = (round(n.x / h, 2), round(n.y / h, 2))
            if key in seen:
                continue
            seen.add(key)
            ds = [v.co.x * key[0] + v.co.y * key[1] for v in vs]
            t = min(t, max(ds) - min(ds))
        for f in grp:
            f[thk] = t
    # (a piece no thicker than T_STEP, such as a tooth of a street front, a parapet or a jamb, keeps crisp corners and flat faces: its
    # visible step is only the 11 to 17 cm by which it stands out past its neighbour, and a corner rounded across that step, or a face
    # bulged, makes it read as a pipe and not a step)
    sharp = [e for e in bm.edges if e.is_manifold and e.calc_face_angle(0.0) > math.radians(35.0)]
    groups = {}
    for e in sharp:
        t = min(f[thk] for f in e.link_faces)
        groups.setdefault(round(min(width, max(0.012, 0.12 * t)) if t > T_STEP else 0.008, 3), []).append(e)
    for w_, es in sorted(groups.items()):
        es = [e for e in es if e.is_valid]
        if es:
            bmesh.ops.bevel(bm, geom=es, offset=w_, offset_type='OFFSET', segments=segs, profile=0.5, affect='EDGES',
                            clamp_overlap=True)
    cx, cy = cam
    def lim(e):
        a, b = e.verts[0].co, e.verts[1].co
        d = math.hypot((a.x + b.x) * 0.5 - cx, (a.y + b.y) * 0.5 - cy)
        return max(Lnear, min(L, 0.03 * d))
    for _ in range(10):
        long_ = [e for e in bm.edges if e.calc_length() > lim(e)]
        if not long_:
            break
        bmesh.ops.subdivide_edges(bm, edges=long_, cuts=1, use_grid_fill=True)
    bm.normal_update()
    zfoot = {}
    for grp in _islands(bm):
        z0 = min(v.co.z for f in grp for v in f.verts)
        for f in grp:
            for v in f.verts:
                zfoot[v.index] = z0
    o1, o2, o3 = Vector((13.1, 7.7, 3.3)), Vector((5.2, 1.3, 7.7)), Vector((2.9, 11.4, 6.1))
    moves = []
    for v in bm.verts:
        p, n = v.co, v.normal
        t = min((f[thk] for f in v.link_faces), default=1.0)
        thin = t <= T_STEP
        d = (min(bulge, 0.25 * t) if not thin else min(bulge, 0.012)) * (0.65 * noise.noise(p * 0.32 + o1) +
                                                                       0.35 * noise.noise(p * 0.95 + o1))
        if tops and n.z > 0.3:
            d += tops * min(1.0, (n.z - 0.3) / 0.6) * (0.6 * noise.noise(p * 1.1 + o2) + 0.4 * noise.noise(p * 0.3 + o2) - 0.3)
        if foot and abs(n.z) < 0.6:
            hz = p.z - zfoot.get(v.index, p.z)
            if hz < 0.7:
                d -= (foot if not thin else min(foot, 0.02)) * (1.0 - hz / 0.7) ** 1.6 * (0.55 + 0.45 * noise.noise(p * 1.7 + o3))
        moves.append((v, n * d))
    for v, m in moves:
        v.co += m


def apply(bpy, objects, cam_xy, radius, r_fine=35.0, r_mid=70.0):
    """islands within r_fine of the camera: rebuilt with relief, finely; within r_mid: rebuilt coarsely; within radius: rounded
    only"""
    made = []
    for ob in objects:
        if ob.type != 'MESH' or len(ob.data.materials) != 1 or ob.data.materials[0] is None:
            continue
        mat = ob.data.materials[0]
        base = mat.name.split('.')[0]
        bm = bmesh.new(); bm.from_mesh(ob.data)
        if not bm.faces:
            bm.free(); continue
        lay = bm.faces.layers.float.get('hv') or bm.faces.layers.float.new('hv')
        bm.faces.index_update()
        fine, mid, soft = set(), set(), set()
        for grp in _islands(bm):
            b = _box(grp)
            key = (round((b[0] + b[1]) * 0.5, 1), round((b[2] + b[3]) * 0.5, 1), round(b[4], 1))
            hv = random.Random(hash(key)).random()
            for f in grp:
                f[lay] = hv
            if base in SOFT:
                d = _dist2d(cam_xy, b)
                big = max(b[1] - b[0], b[3] - b[2]) > 40.0          # a ground or a long river wall: rounded only
                if d < r_fine and not big:
                    fine.update(f.index for f in grp)
                elif d < r_mid and not big:
                    mid.update(f.index for f in grp)
                elif d < radius:
                    soft.update(f.index for f in grp)
        if not (fine or mid or soft):
            bm.to_mesh(ob.data); bm.free(); continue
        n = len(bm.faces)
        parts = []
        for keep, tag in ((fine, 'fine_'), (mid, 'mid_'), (soft, 'near_')):
            if keep:
                bk = bm.copy(); bk.faces.ensure_lookup_table()
                bmesh.ops.delete(bk, geom=[bk.faces[i] for i in range(n) if i not in keep], context='FACES')
                parts.append((bk, tag))
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[i] for i in sorted(fine | mid | soft)], context='FACES')
        bm.to_mesh(ob.data); bm.free()
        for (bk, tag) in parts:
            w, bulge, tops, foot = SOFT[base]
            if tag == 'fine_':
                _rebuild(bk, cam_xy, w, bulge, tops, foot)
            elif tag == 'mid_':
                _rebuild(bk, cam_xy, w, bulge, tops, foot, L=1.1, Lnear=1.1, segs=2)
            nob = _new_object(bpy, ob, bk, tag + base, mat)
            if tag in ('fine_', 'mid_'):
                for p_ in nob.data.polygons:
                    p_.use_smooth = True
            else:
                _round(nob, w, 2)
            made.append(nob)
    return made
