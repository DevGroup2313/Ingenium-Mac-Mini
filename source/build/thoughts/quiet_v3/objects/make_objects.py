"""The things that may float in the middle of the Quiet Screen's water in place of the lantern (18 December 2026; her words:
"I would like to see another object instead of the lantern in the middle of the water"). Blender 4.5, Cycles. Second version.

    blender -b -P make_objects.py -- <out_dir> [lily,float,boat] [samples] [width]

Each is drawn as the screen sees it: from 10 degrees above the water (the eye 0.42 over the water, the lantern about 2.3 away),
by day and by night (a look of its own for each), and again from as far below the water, which is its reflection (written
already turned over). What is under the water is the screen's to hide: each is kept down to SLAB below the waterline, so that
the screen can let it sink a little, or rise a little, or rock, and hide what is under the water itself. For that, each
picture's front waterline is written too: for 64 columns across the picture, how high in it the water meets the thing's
front (as found by cutting the thing at the water and seeing where the cut lies in the picture).

Written: <id>_<day|night>.png, <id>_<day|night>_r.png and <id>.json: for each picture, how wide and high it is in metres, its
pixels, where the middle of the thing's waterline is in it (ax, ay: from its left and its bottom, as parts of it), and the
front waterline (wl: 64 heights from the bottom, as parts of it; the columns past the waterline's ends repeat its end).

* The water lily (Nymphaea alba, the white water lily of European ponds): four round pads with their slit, waxy, their edges
  a little red; the flower open by day, white about a golden crown of stamens, and closed into a bud by night, as the
  day-flowering water lilies close at dusk; a second bud beside it.
* The glass float (the hollow balls of green glass that held up fishing nets, in a net of tarred cord): a thin shell of
  sea-green, hand-blown glass, its seal at the top, a little under the water.
* The paper boat (folded from one sheet, as children fold them): cream paper, its folds sharp, a little crumpled, darker
  where the water has wet it."""
import bpy, bmesh, math, os, sys, json, random
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = A[0] if A else "/tmp/objects"
WHICH = A[1].split(",") if len(A) > 1 else ["lily", "float", "boat"]
SAMPLES = int(A[2]) if len(A) > 2 else 128
RES = int(A[3]) if len(A) > 3 else 768
EL = math.radians(10.0)            # the eye's height over the thing: 10 degrees
SLAB = {"lily": 0.0, "float": 0.014, "boat": 0.010}
NCOL = 64
os.makedirs(OUT, exist_ok=True)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 12; sc.cycles.transmission_bounces = 12; sc.cycles.glossy_bounces = 6
    sc.cycles.transparent_max_bounces = 12
    sc.render.film_transparent = True; sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'None'
    return sc


def mat(name, base, rough=0.5, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = tuple(base) + (1.0,); b.inputs["Roughness"].default_value = rough
    for k, v in kw.items():
        b.inputs[k].default_value = v
    return m


def obj_from(bm, name, mats, smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats:
        me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = smooth
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    return o


def bake(o):
    """its modifiers applied and its place made part of its mesh"""
    bpy.context.view_layer.objects.active = o
    for md in list(o.modifiers):
        bpy.ops.object.modifier_apply(modifier=md.name)
    o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4)


def waterline(o):
    """the points where the thing meets the water (its mesh cut at the water), in the world: along each edge of the cut, a
    point every half millimetre, so that every column of the picture has the near side of the cut as well as the far"""
    bm = bmesh.new(); bm.from_mesh(o.data)
    r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0.0), plane_no=(0, 0, 1))
    pts = []
    for e in r["geom_cut"]:
        if isinstance(e, bmesh.types.BMEdge):
            a, b = e.verts[0].co, e.verts[1].co
            if abs(a.z) < 1e-6 and abs(b.z) < 1e-6:
                n = max(1, int((b - a).length / 0.0005))
                pts += [a.lerp(b, i / n) for i in range(n + 1)]
    bm.free()
    return pts


def cut(o, z0):
    """only what is above z0 is kept"""
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z0), plane_no=(0, 0, 1), clear_inner=True)
    bm.to_mesh(o.data); bm.free()


def tube(bm, pts, r, seg=6, mi=0):
    """a cord along a line of points"""
    rings = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(len(pts) - 1, i + 1)]; t = (b - a).normalized()
        u = t.cross(Vector((0, 0, 1)))
        if u.length < 1e-4:
            u = t.cross(Vector((1, 0, 0)))
        u.normalize(); v = t.cross(u)
        rings.append([bm.verts.new(p + (u * math.cos(2 * math.pi * k / seg) + v * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)])
    for i in range(len(rings) - 1):
        for k in range(seg):
            f = bm.faces.new((rings[i][k], rings[i][(k + 1) % seg], rings[i + 1][(k + 1) % seg], rings[i + 1][k])); f.material_index = mi


def noise_tex(nt, scale, detail=3.0, rough=0.5):
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail
    n.inputs["Roughness"].default_value = rough
    return n


# ---------------------------------------------------------------- the water lily
def pad(bm, r, notch, rot, cx, cy, seed, mi=0, rim_mi=5):
    """a round pad with its slit, lying on the water, its edge turned up a little and, along its last few millimetres, red"""
    rnd = random.Random(seed); na, nr = 120, 14; a0 = math.radians(notch / 2)
    ph = [rnd.uniform(0, 6.28) for _ in range(4)]
    c = bm.verts.new((cx, cy, 0.0012)); rings = []
    for i in range(1, nr + 1):
        f = i / nr; ring = []
        for j in range(na + 1):
            a = a0 + (2 * math.pi - 2 * a0) * j / na
            wob = 1 + 0.016 * math.sin(a * 5 + ph[0]) + 0.010 * math.sin(a * 9 + ph[1]) + 0.005 * math.sin(a * 17 + ph[2])
            # the slit's two lobes a little rounded where they meet it
            lobe = 1 - 0.05 * math.exp(-((a - a0) / 0.25) ** 2) - 0.05 * math.exp(-((2 * math.pi - a0 - a) / 0.25) ** 2)
            x, y = r * f * wob * lobe * math.cos(a), r * f * wob * lobe * math.sin(a)
            x, y = x * math.cos(rot) - y * math.sin(rot), x * math.sin(rot) + y * math.cos(rot)
            z = 0.0012 + 0.0030 * f ** 8 + 0.0010 * math.sin(a * 3 + ph[3]) * f ** 2
            ring.append(bm.verts.new((cx + x, cy + y, z)))
        rings.append(ring)
    for j in range(na):
        bm.faces.new((c, rings[0][j], rings[0][j + 1])).material_index = mi
    for i in range(nr - 1):
        for j in range(na):
            bm.faces.new((rings[i][j], rings[i + 1][j], rings[i + 1][j + 1], rings[i][j + 1])).material_index = mi if i < nr - 2 else rim_mi


def petal(bm, L, W, rise, curl, cup, az, r0, z0, mi, nu=18, nv=8):
    """one petal: a pointed blade rising from the centre at `rise`, curling up toward its tip, cupped across"""
    th = rise; px, pz = r0, z0; spine = []
    for i in range(nu + 1):
        spine.append((px, pz, th)); ds = L / nu; px += math.cos(th) * ds; pz += math.sin(th) * ds; th = rise + curl * (i + 1) / nu
    ca, sa = math.cos(az), math.sin(az); grid = []
    for i, (sx, sz, th) in enumerate(spine):
        t = i / nu; w = W * max(0.0, math.sin(math.pi * min(1.0, t ** 0.80))) ** 0.75 * (1.0 - 0.12 * t) + 0.0005
        nrm = (-math.sin(th), math.cos(th)); row = []
        for j in range(nv + 1):
            s = -1 + 2 * j / nv; off = cup * s * s * w
            rx, rz = sx + nrm[0] * off, sz + nrm[1] * off; ty = s * w
            row.append(bm.verts.new((rx * ca - ty * sa, rx * sa + ty * ca, rz)))
        grid.append(row)
    for i in range(nu):
        for j in range(nv):
            bm.faces.new((grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1])).material_index = mi


def flower(bm, open_, M, seed=7, size=1.0):
    """M: material indices (sepal, petal, stamen, centre). Open: four green sepals lying out, then four whorls of white petals,
    each rising more steeply than the one outside it, about a golden crown. Closed: all of them drawn up into a pointed bud"""
    rnd = random.Random(seed)
    if open_:
        whorls = [(4, 0.058, 0.021, 4, 0.40, 0.20, 0.0, M[0]), (6, 0.062, 0.022, 12, 0.50, 0.24, 0.40, M[1]),
                  (7, 0.058, 0.021, 26, 0.55, 0.26, 0.10, M[1]), (7, 0.050, 0.019, 42, 0.55, 0.28, 0.55, M[1]),
                  (6, 0.040, 0.016, 60, 0.45, 0.28, 0.25, M[1])]
    else:
        whorls = [(4, 0.056, 0.022, 70, 0.32, 0.32, 0.0, M[0]), (6, 0.056, 0.021, 76, 0.26, 0.32, 0.40, M[1]),
                  (7, 0.052, 0.019, 80, 0.22, 0.32, 0.10, M[1]), (7, 0.046, 0.017, 83, 0.18, 0.32, 0.55, M[1]),
                  (6, 0.038, 0.015, 85, 0.14, 0.32, 0.25, M[1])]
    for n, L, W, rise, curl, cup, off, mi in whorls:
        for k in range(n):
            az = 2 * math.pi * (k + off) / n + rnd.uniform(-0.07, 0.07)
            petal(bm, L * size * rnd.uniform(0.92, 1.05), W * size * rnd.uniform(0.90, 1.06), math.radians(rise + rnd.uniform(-5, 5)),
                  curl, cup, az, 0.004 * size, 0.004, mi)
    if open_:
        for k in range(80):                                                          # the stamens, a golden crown
            az = 2 * math.pi * k / 80 + rnd.uniform(-0.03, 0.03); rr = (0.0070 + 0.0040 * (k % 3) / 2) * size
            el = math.radians(62 + rnd.uniform(-8, 8)); Ls = (0.012 + rnd.uniform(-0.002, 0.002)) * size
            a = Vector((rr * math.cos(az), rr * math.sin(az), 0.007))
            b = a + Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el))) * Ls
            tube(bm, [a, (a + b) / 2, b], 0.00048 * size, seg=4, mi=M[2])
        c = bmesh.ops.create_circle(bm, cap_ends=True, segments=24, radius=0.0074 * size)
        for v in c["verts"]:
            v.co.z = 0.0105 - 0.0018 * (1 - (v.co.x ** 2 + v.co.y ** 2) / (0.0074 * size) ** 2)
        for f in {f for v in c["verts"] for f in v.link_faces}:
            f.material_index = M[3]


def build_lily(look):
    open_ = look == "day"
    bm = bmesh.new()
    pad(bm, 0.110, 22, 0.6, -0.040, 0.045, 1, 0)
    pad(bm, 0.085, 24, 2.4, 0.112, -0.004, 2, 0)
    pad(bm, 0.064, 20, -1.2, -0.125, -0.062, 3, 0)
    pad(bm, 0.048, 26, 4.0, 0.066, 0.125, 4, 0)
    for (fx, fy, op, sd, sz) in ((0.010, -0.020, open_, 7, 1.22), (-0.150, 0.040, False, 11, 0.70)):
        fb = bmesh.new(); flower(fb, op, (1, 2, 3, 4), seed=sd, size=sz)
        bmesh.ops.translate(fb, verts=fb.verts, vec=(fx, fy, 0.0))
        tmp = bpy.data.meshes.new("tmp"); fb.to_mesh(tmp); fb.free(); bm.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    pm = bpy.data.materials.new("lilypad"); pm.use_nodes = True; nt = pm.node_tree; N, Lk = nt.nodes, nt.links
    b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.30; b.inputs["Specular IOR Level"].default_value = 0.55
    tc = N.new("ShaderNodeTexCoord")
    nz = noise_tex(nt, 140.0, 4.0); Lk.new(tc.outputs["Object"], nz.inputs["Vector"])
    nz2 = noise_tex(nt, 22.0, 2.0); Lk.new(tc.outputs["Object"], nz2.inputs["Vector"])
    mx = N.new("ShaderNodeMath"); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = 0.6
    Lk.new(nz.outputs["Fac"], mx.inputs[0]); Lk.new(nz2.outputs["Fac"], mx.inputs[2])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.45; cr.elements[0].color = (0.040, 0.085, 0.022, 1)
    cr.elements[1].position = 1.05; cr.elements[1].color = (0.105, 0.175, 0.045, 1)
    Lk.new(mx.outputs[0], ramp.inputs["Fac"]); Lk.new(ramp.outputs["Color"], b.inputs["Base Color"])
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.08; bump.inputs["Distance"].default_value = 0.0004
    Lk.new(nz.outputs["Fac"], bump.inputs["Height"]); Lk.new(bump.outputs["Normal"], b.inputs["Normal"])
    rim = mat("rim", (0.15, 0.060, 0.035), 0.38)
    sepal = mat("sepal", (0.20, 0.27, 0.12), 0.50, **{"Subsurface Weight": 0.20})
    pet = mat("petal", (0.94, 0.93, 0.90), 0.50, **{"Subsurface Weight": 0.50, "Subsurface Scale": 0.004})
    sta = mat("stamen", (0.95, 0.66, 0.08), 0.55)
    cen = mat("centre", (0.88, 0.70, 0.14), 0.45)
    o = obj_from(bm, "lily", [pm, sepal, pet, sta, cen, rim])
    so = o.modifiers.new("solid", 'SOLIDIFY'); so.thickness = 0.0007; so.offset = 0
    return [o]


# ---------------------------------------------------------------- the glass float
def build_float(look):
    R = 0.085; zc = 0.40 * R
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=R, location=(0, 0, zc))
    g = bpy.context.active_object; g.name = "glass"
    rnd = random.Random(5)
    for v in g.data.vertices:                                                     # hand-blown: not quite round
        p = v.co; a = math.atan2(p.y, p.x); e = math.asin(max(-1, min(1, p.z / R)))
        v.co = p * (1 + 0.010 * math.sin(3 * a + 0.7) * math.cos(e) + 0.006 * math.sin(2 * e + 1.3))
    for p in g.data.polygons:
        p.use_smooth = True
    gm = bpy.data.materials.new("glass"); gm.use_nodes = True; nt = gm.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.50, 0.84, 0.70, 1); b.inputs["Transmission Weight"].default_value = 1.0
    b.inputs["IOR"].default_value = 1.52; b.inputs["Roughness"].default_value = 0.0
    tc = nt.nodes.new("ShaderNodeTexCoord"); nz = noise_tex(nt, 18.0, 2.0); nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.06; bump.inputs["Distance"].default_value = 0.002
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    g.data.materials.append(gm)
    sol = g.modifiers.new("shell", 'SOLIDIFY'); sol.thickness = 0.0045; sol.offset = -1; sol.use_even_offset = True
    bake(g)
    # the seal: a small button of glass at the top
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.013, depth=0.006, location=(0, 0, zc + R + 0.0012))
    s = bpy.context.active_object; s.data.materials.append(gm)
    for p in s.data.polygons:
        p.use_smooth = True
    bv = s.modifiers.new("bevel", 'BEVEL'); bv.width = 0.002; bv.segments = 3
    bake(s)
    # the net: tarred cord in diamonds over the ball, gathered at the top, a little uneven
    bm = bmesh.new(); n = 8; Rn = R + 0.0024
    for fam in (-1, 1):
        for k in range(n):
            pts = []; j0 = rnd.uniform(-0.04, 0.04)
            for i in range(64):
                lat = -0.62 + (math.pi / 2 - 0.17 + 0.62) * i / 63
                lon = 2 * math.pi * k / n + j0 + fam * 0.92 * (lat + 0.62)
                pts.append(Vector((Rn * math.cos(lat) * math.cos(lon), Rn * math.cos(lat) * math.sin(lon), zc + Rn * math.sin(lat))))
            tube(bm, pts, 0.0017, seg=6)
    for lat in (-0.62, 0.02, math.pi / 2 - 0.17):
        pts = []
        for i in range(129):
            lon = 2 * math.pi * i / 128
            pts.append(Vector((Rn * math.cos(lat) * math.cos(lon), Rn * math.cos(lat) * math.sin(lon), zc + Rn * math.sin(lat))))
        tube(bm, pts, 0.0020, seg=6)
    cord = bpy.data.materials.new("cord"); cord.use_nodes = True; nt = cord.node_tree; cb = nt.nodes["Principled BSDF"]
    cb.inputs["Roughness"].default_value = 0.80
    nz = noise_tex(nt, 900.0)
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color = (0.055, 0.040, 0.026, 1)
    ramp.color_ramp.elements[1].color = (0.16, 0.115, 0.072, 1)
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], cb.inputs["Base Color"])
    net = obj_from(bm, "net", [cord])
    return [g, s, net]


# ---------------------------------------------------------------- the paper boat
def build_boat(look):
    """the classic boat folded from a sheet: a hull with two pointed ends and a flat bottom, and in its middle the doubled
    paper standing up as a sail. Its facets are flat (the folds are sharp); each is cut into small pieces and moved a
    fraction of a millimetre, as paper that has been handled is"""
    L, hT, hB = 0.100, 0.040, -0.006                # half length at the top, the top edge's height, the bottom's height
    bx, by, gy, sh, sx, sy = 0.050, 0.022, 0.034, 0.092, 0.046, 0.004
    P = {"T-": (-L, 0, hT), "T+": (L, 0, hT), "G+": (0, gy, hT), "G-": (0, -gy, hT),
         "B-+": (-bx, by, hB), "B++": (bx, by, hB), "B--": (-bx, -by, hB), "B+-": (bx, -by, hB),
         "S-+": (-sx, sy, hT - 0.002), "S++": (sx, sy, hT - 0.002), "S--": (-sx, -sy, hT - 0.002), "S+-": (sx, -sy, hT - 0.002),
         "A+": (0, 0.0015, sh), "A-": (0, -0.0015, sh)}
    tris = [("T-", "B-+", "G+"), ("B-+", "B++", "G+"), ("B++", "T+", "G+"),            # the sides
            ("T-", "G-", "B--"), ("B--", "G-", "B+-"), ("B+-", "G-", "T+"),
            ("T-", "B--", "B-+"), ("T+", "B++", "B+-"),                                  # the ends
            ("B--", "B+-", "B++"), ("B--", "B++", "B-+"),                                # the bottom
            ("S-+", "S++", "A+"), ("S--", "A-", "S+-"),                                  # the sail, both leaves
            ("G+", "S-+", "T-"), ("G+", "T+", "S++"), ("G+", "S++", "S-+"),              # the hull's top folded in to the sail
            ("G-", "T-", "S--"), ("G-", "S+-", "T+"), ("G-", "S--", "S+-")]
    # the creases left by the folding: down the middle of each leaf of the sail, and along each side of the hull where the brim
    # was folded up (each a shallow groove, about a millimetre wide)
    creases = [(Vector((0, sy, sh - 0.004)), Vector((0, sy * 0.5, hT)), 1), (Vector((0, -sy, sh - 0.004)), Vector((0, -sy * 0.5, hT)), 1),
               (Vector((-0.070, gy * 0.55, hT - 0.013)), Vector((0.070, gy * 0.55, hT - 0.013)), -1),
               (Vector((-0.070, -gy * 0.55, hT - 0.013)), Vector((0.070, -gy * 0.55, hT - 0.013)), -1),
               (Vector((-0.032, sy, hT + 0.016)), Vector((0.032, sy, hT + 0.016)), 1),
               (Vector((-0.032, -sy, hT + 0.016)), Vector((0.032, -sy, hT + 0.016)), 1)]

    def crease(p, nrm):
        d = Vector((0, 0, 0))
        for a, b, sg in creases:
            ab = b - a; t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared)); q = a + ab * t
            d += nrm * (-sg * 0.00035 * math.exp(-((p - q).length / 0.0011) ** 2))
        return d
    rnd = random.Random(3); bm = bmesh.new()
    for tri in tris:
        a, b, c = (Vector(P[k]) for k in tri); n = 16; V = {}; nrm = (b - a).cross(c - a).normalized()
        for i in range(n + 1):
            for j in range(n + 1 - i):
                p = a + (b - a) * (i / n) + (c - a) * (j / n); V[(i, j)] = bm.verts.new(p + crease(p, nrm))
        for i in range(n):
            for j in range(n - i):
                bm.faces.new((V[(i, j)], V[(i + 1, j)], V[(i, j + 1)]))
                if j < n - i - 1:
                    bm.faces.new((V[(i + 1, j)], V[(i + 1, j + 1)], V[(i, j + 1)]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    for v in bm.verts:                                                         # handled paper: never quite flat
        p = v.co
        d = 0.00045 * math.sin(p.x * 210 + 1.1) * math.sin(p.y * 260 + 0.4) + 0.00035 * math.sin(p.x * 95 - p.z * 180 + 2.0)
        v.co = p + Vector((0, 0, d)) + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * 0.00008
    pm = bpy.data.materials.new("paper"); pm.use_nodes = True; nt = pm.node_tree; N, Lk = nt.nodes, nt.links
    b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.78; b.inputs["Subsurface Weight"].default_value = 0.15
    b.inputs["Subsurface Scale"].default_value = 0.002
    geo = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(geo.outputs["Position"], sp.inputs[0])
    wet = N.new("ShaderNodeMapRange"); wet.inputs["From Min"].default_value = 0.010; wet.inputs["From Max"].default_value = 0.0
    Lk.new(sp.outputs["Z"], wet.inputs["Value"])                                   # 0 above a centimetre, 1 at the water
    fib = noise_tex(nt, 700.0, 6.0, 0.6); tc = N.new("ShaderNodeTexCoord"); Lk.new(tc.outputs["Object"], fib.inputs["Vector"])
    dry = N.new("ShaderNodeValToRGB"); dry.color_ramp.elements[0].color = (0.80, 0.765, 0.68, 1); dry.color_ramp.elements[1].color = (0.90, 0.865, 0.78, 1)
    Lk.new(fib.outputs["Fac"], dry.inputs["Fac"])
    mixc = N.new("ShaderNodeMix"); mixc.data_type = 'RGBA'; mixc.inputs["B"].default_value = (0.52, 0.50, 0.45, 1)
    Lk.new(wet.outputs["Result"], mixc.inputs["Factor"]); Lk.new(dry.outputs["Color"], mixc.inputs["A"])
    Lk.new(mixc.outputs["Result"], b.inputs["Base Color"])
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.10; bump.inputs["Distance"].default_value = 0.0002
    Lk.new(fib.outputs["Fac"], bump.inputs["Height"]); Lk.new(bump.outputs["Normal"], b.inputs["Normal"])
    tr = N.new("ShaderNodeBsdfTranslucent"); tr.inputs["Color"].default_value = (0.85, 0.82, 0.74, 1)
    mx = N.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.18
    Lk.new(b.outputs[0], mx.inputs[1]); Lk.new(tr.outputs[0], mx.inputs[2]); Lk.new(mx.outputs[0], N["Material Output"].inputs[0])
    o = obj_from(bm, "boat", [pm], smooth=False)
    so = o.modifiers.new("solid", 'SOLIDIFY'); so.thickness = 0.00025; so.offset = 0
    o.rotation_euler = (0, 0, math.radians(-24))
    return [o]


# ---------------------------------------------------------------- light, camera, renders
def world(day):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N, Lk = nt.nodes, nt.links
    N.clear(); tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(tc.outputs["Generated"], sp.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.25; mr.inputs["From Max"].default_value = 0.6
    Lk.new(sp.outputs["Z"], mr.inputs["Value"])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    if day:
        cols = [(0.0, (0.035, 0.075, 0.085)), (0.30, (0.10, 0.16, 0.20)), (0.33, (0.62, 0.70, 0.78)), (1.0, (0.34, 0.52, 0.80))]
    else:
        cols = [(0.0, (0.003, 0.005, 0.010)), (0.30, (0.010, 0.014, 0.030)), (0.33, (0.040, 0.046, 0.085)), (1.0, (0.012, 0.016, 0.040))]
    while len(cr.elements) < len(cols):
        cr.elements.new(0.5)
    for e, (p, c) in zip(cr.elements, cols):
        e.position = p; e.color = c + (1.0,)
    Lk.new(mr.outputs["Result"], ramp.inputs["Fac"])
    bg = N.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 1.0
    out = N.new("ShaderNodeOutputWorld"); Lk.new(ramp.outputs["Color"], bg.inputs["Color"]); Lk.new(bg.outputs[0], out.inputs[0])


def sun(day):
    ld = bpy.data.lights.new("key", 'SUN'); o = bpy.data.objects.new("key", ld); bpy.context.scene.collection.objects.link(o)
    if day:
        ld.energy = 3.2; ld.color = (1.0, 0.95, 0.88); ld.angle = math.radians(1.5); az, el = math.radians(-50), math.radians(38)
    else:
        ld.energy = 1.1; ld.color = (0.72, 0.80, 1.0); ld.angle = math.radians(1.0); az, el = math.radians(-35), math.radians(26)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))        # toward the light: left, front, above
    o.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    return o


def camera(objs, below):
    sc = bpy.context.scene; cd = bpy.data.cameras.new("cam"); cd.type = 'ORTHO'
    co = bpy.data.objects.new("cam", cd); sc.collection.objects.link(co); sc.camera = co
    s = -1 if below else 1
    fwd = Vector((0, math.cos(EL), -s * math.sin(EL)))                               # the way the camera looks
    rot = fwd.to_track_quat('-Z', 'Y'); co.rotation_euler = rot.to_euler()
    bpy.context.view_layer.update()
    r = rot @ Vector((1, 0, 0)); u = rot @ Vector((0, 1, 0))
    xs, ys = [], []
    for o in objs:
        for v in o.data.vertices:
            p = o.matrix_world @ v.co; xs.append(p.dot(r)); ys.append(p.dot(u))
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); m = 0.04 * max(x1 - x0, y1 - y0)
    x0 -= m; x1 += m; y0 -= m; y1 += m
    W_, H_ = x1 - x0, y1 - y0; cd.ortho_scale = max(W_, H_)
    sc.render.resolution_x = RES if W_ >= H_ else int(round(RES * W_ / H_))
    sc.render.resolution_y = int(round(RES * H_ / W_)) if W_ >= H_ else RES
    c = r * ((x0 + x1) / 2) + u * ((y0 + y1) / 2)
    co.location = c - fwd * 3.0; cd.clip_start = 0.01; cd.clip_end = 10.0
    bpy.context.view_layer.update()
    a = world_to_camera_view(sc, co, Vector((0, 0, 0)))
    return co, {"w": W_, "h": H_, "px": sc.render.resolution_x, "py": sc.render.resolution_y, "ax": a.x, "ay": a.y}


def profile(sc, co, pts, flip):
    """the front waterline in the picture: for each of NCOL columns, the lowest point of the cut (as parts of the picture's
    height, from its bottom; for the reflection, from the bottom of the picture once turned over)"""
    col = [None] * NCOL
    for p in pts:
        q = world_to_camera_view(sc, co, p); x, y = q.x, (1 - q.y) if flip else q.y
        i = int(x * NCOL)
        if 0 <= i < NCOL:
            col[i] = y if col[i] is None else min(col[i], y)
    have = [i for i in range(NCOL) if col[i] is not None]
    if not have:                                  # nothing reaches the water: nothing of it is ever hidden (the lily's pads lie on it)
        return [2.0 if flip else -1.0] * NCOL
    for i in range(NCOL):                                                         # gaps filled between, ends repeated
        if col[i] is None:
            lo = max([j for j in have if j < i], default=None); hi = min([j for j in have if j > i], default=None)
            if lo is None:
                col[i] = col[hi]
            elif hi is None:
                col[i] = col[lo]
            else:
                f = (i - lo) / (hi - lo); col[i] = col[lo] * (1 - f) + col[hi] * f
    return [round(v, 5) for v in col]


BUILD = {"lily": build_lily, "float": build_float, "boat": build_boat}
for oid in WHICH:
    meta = {"slab": SLAB[oid]}
    for look in ("day", "night"):
        for below in (False, True):
            reset(); objs = BUILD[oid](look); pts = []
            for o in objs:
                bake(o)
            for o in objs:
                pts += waterline(o)
                cut(o, -SLAB[oid])
            world(look == "day"); sun(look == "day")
            co, info = camera(objs, below)
            sc = bpy.context.scene
            info["wl"] = profile(sc, co, pts, below)
            if below:
                sc.render.resolution_x //= 2; sc.render.resolution_y //= 2
                info["px"], info["py"] = sc.render.resolution_x, sc.render.resolution_y
                info["ay"] = 1 - info["ay"]                                           # the picture is turned over
            path = os.path.join(OUT, "%s_%s%s.png" % (oid, look, "_r" if below else ""))
            sc.render.filepath = path; bpy.ops.render.render(write_still=True)
            meta[look + ("_r" if below else "")] = info
            print("rendered", path, {k: v for k, v in info.items() if k != "wl"}, "waterline points", len(pts), flush=True)
    json.dump(meta, open(os.path.join(OUT, oid + ".json"), "w"), indent=1)
print("done", flush=True)
