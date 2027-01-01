"""The Roman Forum's west end, with the Temple of Concord, for Concordia's head (Blender 4.5, Cycles), 29 December 2026.

Her words (29 December 2026): "Please build the Roman Forum with the Temple of Concord. Please show me the previews first before building
them into the app". A reconstruction of the Forum as it might have looked about AD 200, seen from the square, looking west to the foot of
the Capitoline: the Temple of Concord in the middle (a porch of six Corinthian columns before a cella wider than it is deep, statues along
its roof), the Temple of Vespasian and Titus and the Temple of Saturn to its left, the Arch of Septimius Severus to its right, the Rostra
before them, the Tabularium's arcades behind, and on the hill the Temple of Jupiter Optimus Maximus and the Arx with their pines. Sizes
follow common reconstructions and are approximate; where no source records a detail, it is a plausible one, not a record.

    blender -b -P forum1.py -- <out.png> <width> <height> <samples> <day|night>

The sky is left clear (film transparent), so each app's own sky stands behind; <out>_mist####.png (the mist pass) lets the haze take the
sky's colour. Units are metres; +y looks west, to the Capitoline; +x is north (right); the square's paving is z = 0."""
import bpy, bmesh, math, os, random, sys, time, glob
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # Ingenium's own copy of the helpers (b7lib.py)
import b7lib as L

T0 = time.time()
def tick(w):
    print("TIME %-14s %6.1f s" % (w, time.time() - T0), flush=True)
A = sys.argv[sys.argv.index("--") + 1:]
OUT, RW, RH, SAMP, MODE = A[0], int(A[1]), int(A[2]), int(A[3]), A[4]
NIGHT = MODE == "night"
def envf(k, d):
    return float(os.environ.get(k, d))
R = random.Random(17)
PH = "/home/user/tools/assets/tex"

bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene
COLL = SC.collection

# ------------------------------------------------------------------ materials
M = {}
def tex_mat(name, aid, scale, tint=(1, 1, 1), rough=None, nor=0.5, sat=1.0, val=1.0, foot=None, metal=0.0, spec=0.5):
    m, nt, out = L.new_mat(name); b = L.principled(nt, out)
    v = L.wpos(nt, scale)
    d = L.boxtex(nt, f"{PH}/{aid}_diff.jpg", v)
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat; hs.inputs["Value"].default_value = val
    nt.links.new(d.outputs[0], hs.inputs["Color"])
    c = L.mix_rgb(nt, hs.outputs[0], (*tint, 1.0))
    # a broad, soft variation over each wall, so no two blocks of a face read the same
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.08; nz.inputs["Detail"].default_value = 2.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"]); var = L.maprange(nt, nz.outputs["Fac"], 0.3, 0.7, 0.92, 1.05)
    vc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(var, vc.inputs[i]) for i in range(3)]
    c = L.mix_rgb(nt, c, vc.outputs[0])
    if foot is not None:
        c = L.weathered(nt, c, foot, foot=1.4, dark=0.84, streak=0.07)
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = envf("AODIST", "1.2"); ao.samples = 8
    g = L.maprange(nt, ao.outputs["AO"], 0.15, 1.0, envf("AOMIN", "0.62"), 1.0)
    gc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(g, gc.inputs[i]) for i in range(3)]
    c = L.mix_rgb(nt, c, gc.outputs[0])
    nt.links.new(c, b.inputs["Base Color"])
    if rough is None:
        r = L.boxtex(nt, f"{PH}/{aid}_rough.jpg", v, nc=True); nt.links.new(r.outputs[0], b.inputs["Roughness"])
    else:
        b.inputs["Roughness"].default_value = rough
    n = L.boxtex(nt, f"{PH}/{aid}_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nor
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    b.inputs["Metallic"].default_value = metal; b.inputs["Specular IOR Level"].default_value = spec
    M[name] = m
    return m

tex_mat("marble", "marble_01", 2.4, tint=(1.0, 0.985, 0.955), rough=0.38, nor=0.22, sat=0.55, val=1.06, foot=0.0)
tex_mat("marble_warm", "marble_01", 1.7, tint=(1.0, 0.965, 0.90), rough=0.42, nor=0.25, sat=0.6, val=1.02)
tex_mat("granite", "marble_01", 0.9, tint=(0.56, 0.56, 0.59), rough=0.32, nor=0.2, sat=0.15, val=0.8)
tex_mat("travertine", "white_sandstone_blocks_02", 3.2, tint=(1.0, 0.965, 0.89), nor=0.55, sat=0.65, val=1.02, foot=0.0)
tex_mat("tuff", "large_sandstone_blocks", 4.2, tint=(0.88, 0.80, 0.68), nor=0.6, sat=0.7, val=0.95, foot=4.0)
def mat_paving():
    """the Forum's travertine paving: large slabs in courses, thin joints, each slab its own shade, worn smooth"""
    m, nt, out = L.new_mat("paving"); b = L.principled(nt, out)
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.5; br.squash = 1.0
    br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.02; br.inputs["Mortar Smooth"].default_value = 0.3
    br.inputs["Brick Width"].default_value = 2.6; br.inputs["Row Height"].default_value = 1.5; br.inputs["Bias"].default_value = 0.0
    br.inputs["Color1"].default_value = (0.80, 0.73, 0.60, 1); br.inputs["Color2"].default_value = (0.70, 0.64, 0.53, 1)
    br.inputs["Mortar"].default_value = (0.38, 0.34, 0.28, 1)
    nt.links.new(L.wpos(nt, 1.0), br.inputs["Vector"])
    d = L.boxtex(nt, f"{PH}/white_sandstone_blocks_02_diff.jpg", L.wpos(nt, 1.3))
    bw = nt.nodes.new("ShaderNodeRGBToBW"); nt.links.new(d.outputs[0], bw.inputs[0]); var = L.maprange(nt, bw.outputs[0], 0.2, 0.8, 0.86, 1.08)
    vc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(var, vc.inputs[i]) for i in range(3)]
    c = L.mix_rgb(nt, br.outputs["Color"], vc.outputs[0])
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.88; b.inputs["Specular IOR Level"].default_value = 0.2
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.02
    nt.links.new(br.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    M["paving"] = m
mat_paving()
tex_mat("roof", "clay_roof_tiles", 2.6, tint=(1.0, 0.90, 0.82), nor=0.7, sat=0.85)
tex_mat("brick", "large_red_bricks", 2.2, tint=(1.0, 0.92, 0.86), nor=0.6, sat=0.85, foot=0.0)
tex_mat("stucco", "clay_plaster", 2.6, tint=(1.0, 0.975, 0.93), nor=0.4, sat=0.25, val=1.12, foot=0.0)
M["gilt"] = L.mat_flat("gilt", (0.86, 0.64, 0.30), rough=0.26, metal=1.0)
M["tympanum"] = L.mat_flat("tympanum", (0.20, 0.30, 0.52), rough=0.8)
M["bronze"] = L.mat_flat("bronze", (0.36, 0.25, 0.15), rough=0.38, metal=1.0)
M["dark"] = L.mat_flat("dark", (0.045, 0.040, 0.036), rough=0.95)
M["shade"] = L.mat_flat("shade", (0.16, 0.14, 0.12), rough=0.9)
M["glow"] = L.mat_flat("glow", (0.9, 0.55, 0.25), rough=0.8, emit=((1.0, 0.50, 0.17), envf("DOORGLOW", "1.3") if NIGHT else 0.0))
M["flame"] = L.mat_flat("flame", (1.0, 0.45, 0.1), rough=0.9, emit=((1.0, 0.42, 0.08), envf("FLAME", "5.0") if NIGHT else 0.0))
M["leaf"] = L.mat_leaf("leaf", [(0.0, (0.10, 0.16, 0.07)), (1.0, (0.20, 0.26, 0.10))], rough=0.6, transl=0.2)
M["leaf_c"] = L.mat_leaf("leaf_c", [(0.0, (0.06, 0.11, 0.06)), (1.0, (0.12, 0.18, 0.09))], rough=0.6, transl=0.15)
M["trunk"] = L.mat_flat("trunk", (0.25, 0.19, 0.14), rough=0.95)
for nm_, col_ in (("robe_w", (0.80, 0.76, 0.68)), ("robe_r", (0.52, 0.16, 0.12)), ("robe_b", (0.24, 0.30, 0.42)), ("robe_o", (0.66, 0.48, 0.22)), ("robe_g", (0.34, 0.38, 0.26))):
    M[nm_] = L.mat_flat(nm_, col_, rough=0.9)

def mat_ground():
    m, nt, out = L.new_mat("ground"); b = L.principled(nt, out)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.06; nz.inputs["Detail"].default_value = 6.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"])
    col = L.ramp(nt, nz.outputs["Fac"], [(0.0, (0.16, 0.20, 0.09)), (0.42, (0.22, 0.25, 0.11)), (0.6, (0.33, 0.29, 0.18)), (1.0, (0.40, 0.35, 0.24))], constant=False)
    nt.links.new(col, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.97
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.4; nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    M["ground"] = m
mat_ground()

# ------------------------------------------------------------------ geometry, built in world space, one mesh for each material
BMS = {}
def bm_of(mat):
    if mat not in BMS:
        BMS[mat] = bmesh.new()
    return BMS[mat]

def xf(p, F):
    """a point of a building's own plan (x across its front, y back from it, z up) into the world: F = (ox, oy, oz, turn)"""
    if F is None:
        return p
    ox, oy, oz, rz = F; c, s = math.cos(rz), math.sin(rz)
    return (ox + c * p[0] - s * p[1], oy + s * p[0] + c * p[1], oz + p[2])

def quad(bm, a, b, c, d, smooth=False):
    f = bm.faces.new((a, b, c, d)); f.smooth = smooth; return f

def box(mat, x0, x1, y0, y1, z0, z1, F=None):
    bm = bm_of(mat)
    vs = [bm.verts.new(xf(p, F)) for p in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([vs[i] for i in f])

def prism_y(mat, poly, y0, y1, F=None):
    """a convex outline in (x, z), swept from y0 back to y1"""
    bm = bm_of(mat); n = len(poly)
    a = [bm.verts.new(xf((x, y0, z), F)) for x, z in poly]; b = [bm.verts.new(xf((x, y1, z), F)) for x, z in poly]
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    if area < 0:
        a.reverse(); b.reverse()
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for i in range(n):
        bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]))

def prism_x(mat, poly, x0, x1, F=None):
    """a convex outline in (y, z), swept from x0 to x1"""
    bm = bm_of(mat); n = len(poly)
    a = [bm.verts.new(xf((x0, y, z), F)) for y, z in poly]; b = [bm.verts.new(xf((x1, y, z), F)) for y, z in poly]
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    if area > 0:
        a.reverse(); b.reverse()
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for i in range(n):
        bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]))

def lathe(mat, cx, cy, prof, segs=24, z0=0.0, F=None, smooth=True, cap=True, flutes=0, fdepth=0.0, sx=1.0, sy=1.0):
    bm = bm_of(mat); rings = []
    for r, z in prof:
        ring = []
        for k in range(segs):
            a = 2 * math.pi * k / segs
            rr = r * (1.0 - fdepth * (0.5 + 0.5 * math.cos(a * flutes))) if flutes else r
            ring.append(bm.verts.new(xf((cx + rr * math.cos(a) * sx, cy + rr * math.sin(a) * sy, z0 + z), F)))
        rings.append(ring)
    for i in range(len(rings) - 1):
        p, q = rings[i], rings[i + 1]
        for k in range(segs):
            quad(bm, p[k], p[(k + 1) % segs], q[(k + 1) % segs], q[k], smooth)
    if cap:
        bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])

def cyl_axis(mat, p0, p1, r, segs=12, smooth=True):
    bm = bm_of(mat); p0, p1 = Vector(p0), Vector(p1); ax = (p1 - p0).normalized()
    u = ax.orthogonal().normalized(); w = ax.cross(u)
    ra = [bm.verts.new(p0 + r * (math.cos(2 * math.pi * k / segs) * u + math.sin(2 * math.pi * k / segs) * w)) for k in range(segs)]
    rb = [bm.verts.new(p1 + r * (math.cos(2 * math.pi * k / segs) * u + math.sin(2 * math.pi * k / segs) * w)) for k in range(segs)]
    for k in range(segs):
        quad(bm, ra[k], ra[(k + 1) % segs], rb[(k + 1) % segs], rb[k], smooth)
    bm.faces.new(list(reversed(ra))); bm.faces.new(rb)

def blob(mat, c, s, sub=2, jitter=0.0, smooth=True, rot=0.0):
    """a rounded mass (an icosphere scaled by s = (sx, sy, sz), roughened by jitter)"""
    bm = bm_of(mat)
    tmp = bmesh.new(); bmesh.ops.create_icosphere(tmp, subdivisions=sub, radius=1.0)
    cr, sr = math.cos(rot), math.sin(rot); vmap = {}
    for v in tmp.verts:
        j = 1.0 + (R.uniform(-jitter, jitter) if jitter else 0.0)
        x, y, z = v.co.x * s[0] * j, v.co.y * s[1] * j, v.co.z * s[2] * j
        vmap[v] = bm.verts.new((c[0] + cr * x - sr * y, c[1] + sr * x + cr * y, c[2] + z))
    for f in tmp.faces:
        nf = bm.faces.new([vmap[v] for v in f.verts]); nf.smooth = smooth
    tmp.free()

# ------------------------------------------------------------------ the orders
def leaf(mat, cx, cy, a, z0, hh, rr, w, D, F):
    bm = bm_of(mat); ca, sa = math.cos(a), math.sin(a); tx, ty = -sa, ca; vs = []
    for t, out, wf in ((0.0, 0.0, 1.0), (0.5, 0.05 * D, 0.95), (0.82, 0.13 * D, 0.7), (1.0, 0.22 * D, 0.25)):
        zz = z0 + t * hh - (0.07 * hh if t == 1.0 else 0.0); rad = rr + out
        mx, my = cx + ca * rad, cy + sa * rad
        vs.append((bm.verts.new(xf((mx - tx * w * wf / 2, my - ty * w * wf / 2, zz), F)), bm.verts.new(xf((mx + tx * w * wf / 2, my + ty * w * wf / 2, zz), F))))
    for i in range(len(vs) - 1):
        quad(bm, vs[i][0], vs[i][1], vs[i + 1][1], vs[i + 1][0], True)

def corinthian(cx, cy, z, D, mat, F):
    r = 0.43 * D; h = 1.15 * D
    lathe(mat, cx, cy, [(r, 0.0), (r * 1.02, 0.06 * h), (r * 1.07, 0.5 * h), (r * 1.2, 0.86 * h), (r * 1.26, 0.9 * h)], segs=24, z0=z, F=F)
    for zz, hh, rr, off in ((0.0, 0.42 * h, r * 1.03, 0.0), (0.24 * h, 0.44 * h, r * 1.10, math.pi / 8)):
        for k in range(8):
            leaf(mat, cx, cy, off + 2 * math.pi * k / 8, z + zz, hh, rr, 0.30 * D, D, F)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        lathe(mat, cx + math.cos(a) * r * 1.42, cy + math.sin(a) * r * 1.42, [(0.07 * D, 0.0), (0.12 * D, 0.06 * D), (0.10 * D, 0.16 * D), (0.04 * D, 0.2 * D)], segs=10, z0=z + 0.68 * h, F=F)
    a = 0.70 * D
    box(mat, cx - a, cx + a, cy - a, cy + a, z + 0.9 * h, z + h, F)
    return z + h

def ionic(cx, cy, z, D, mat, F):
    r = 0.43 * D
    lathe(mat, cx, cy, [(r, 0.0), (r * 1.15, 0.12 * D), (r * 1.18, 0.2 * D), (r * 1.05, 0.26 * D)], segs=24, z0=z, F=F)
    for sx in (-1, 1):   # the two scrolls, rolled from front to back
        p0 = xf((cx + sx * 0.56 * D, cy - 0.55 * D, z + 0.18 * D), F); p1 = xf((cx + sx * 0.56 * D, cy + 0.55 * D, z + 0.18 * D), F)
        cyl_axis(mat, p0, p1, 0.24 * D, 16)
    box(mat, cx - 0.56 * D, cx + 0.56 * D, cy - 0.5 * D, cy + 0.5 * D, z + 0.2 * D, z + 0.36 * D, F)
    box(mat, cx - 0.66 * D, cx + 0.66 * D, cy - 0.62 * D, cy + 0.62 * D, z + 0.36 * D, z + 0.44 * D, F)
    return z + 0.44 * D

def column(cx, cy, zb, H, D, order="cor", shaft="marble_warm", cap="marble", F=None, segs=48, flutes=24):
    r = D / 2; hb = 0.5 * D
    box(cap, cx - 0.7 * D, cx + 0.7 * D, cy - 0.7 * D, cy + 0.7 * D, zb, zb + 0.14 * D, F)
    lathe(cap, cx, cy, [(0.68 * D, 0.14 * D), (0.70 * D, 0.21 * D), (0.66 * D, 0.27 * D), (0.57 * D, 0.30 * D), (0.55 * D, 0.36 * D),
                        (0.59 * D, 0.40 * D), (0.61 * D, 0.44 * D), (0.55 * D, 0.48 * D), (r, 0.5 * D)], segs=24, z0=zb, F=F)
    hc = 1.15 * D if order == "cor" else 0.44 * D
    hs = H - hb - hc
    prof = [(r, 0.0), (r * 1.0, hs * 0.1), (r * 0.99, hs * 0.33), (r * 0.955, hs * 0.6), (r * 0.9, hs * 0.86), (r * 0.86, hs)]
    lathe(shaft, cx, cy, prof, segs=segs, z0=zb + hb, F=F, flutes=flutes, fdepth=0.055 if flutes else 0.0, cap=False)
    zt = zb + hb + hs
    return corinthian(cx, cy, zt, D, cap, F) if order == "cor" else ionic(cx, cy, zt, D, cap, F)

def entab(x0, x1, y0, y1, z, D, mat="marble", F=None, dentils=True, front_only=False):
    """architrave in three bands, frieze, cornice (bed moulding, dentils, modillions, corona, sima): returns its top"""
    e = 0.0
    for k, (h, inset) in enumerate(((0.22 * D, 0.10 * D), (0.25 * D, 0.07 * D), (0.28 * D, 0.04 * D))):
        box(mat, x0 + inset, x1 - inset, y0 + inset, y1 - inset, z + e, z + e + h, F); e += h
    box(mat, x0 + 0.06 * D, x1 - 0.06 * D, y0 + 0.06 * D, y1 - 0.06 * D, z + e, z + e + 0.72 * D, F); e += 0.72 * D
    box(mat, x0 - 0.04 * D, x1 + 0.04 * D, y0 - 0.04 * D, y1 + 0.04 * D, z + e, z + e + 0.14 * D, F); e += 0.14 * D
    if dentils:
        n = int((x1 - x0) / (0.24 * D))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            box(mat, x - 0.06 * D, x + 0.06 * D, y0 - 0.16 * D, y0 - 0.02 * D, z + e, z + e + 0.16 * D, F)
        m = int((x1 - x0) / (0.62 * D))
        for i in range(m + 1):
            x = x0 + (x1 - x0) * i / m
            box(mat, x - 0.11 * D, x + 0.11 * D, y0 - 0.42 * D, y0 - 0.02 * D, z + e + 0.16 * D, z + e + 0.30 * D, F)
    e += 0.16 * D
    box(mat, x0 - 0.18 * D, x1 + 0.18 * D, y0 - 0.20 * D, y1 + 0.18 * D, z + e, z + e + 0.14 * D, F); e += 0.14 * D
    box(mat, x0 - 0.46 * D, x1 + 0.46 * D, y0 - 0.46 * D, y1 + 0.46 * D, z + e, z + e + 0.30 * D, F); e += 0.30 * D
    box(mat, x0 - 0.50 * D, x1 + 0.50 * D, y0 - 0.50 * D, y1 + 0.50 * D, z + e, z + e + 0.16 * D, F); e += 0.16 * D
    return z + e

def statue(x, y, z, h, mat="gilt", F=None, arm=1, wings=False):
    """a standing figure on the roof's corners and crown: a robed body, a head, a raised arm; a Victory carries wings"""
    lathe(mat, x, y, [(0.16 * h, 0.0), (0.15 * h, 0.12 * h), (0.11 * h, 0.45 * h), (0.10 * h, 0.62 * h), (0.12 * h, 0.72 * h), (0.07 * h, 0.80 * h), (0.0, 0.82 * h)], segs=12, z0=z, F=F)
    c = xf((x, y, z + 0.9 * h), F); blob(mat, c, (0.065 * h, 0.065 * h, 0.08 * h), sub=1)
    p0 = xf((x + 0.09 * h * arm, y, z + 0.72 * h), F); p1 = xf((x + 0.2 * h * arm, y - 0.05 * h, z + 1.05 * h), F); cyl_axis(mat, p0, p1, 0.025 * h, 6)
    if wings:
        for s in (-1, 1):
            c = xf((x + s * 0.13 * h, y + 0.08 * h, z + 0.78 * h), F); blob(mat, c, (0.12 * h, 0.02 * h, 0.22 * h), sub=1, rot=(F[3] if F else 0.0))

def steps(mat, x0, x1, yf, depth, z0, z1, n, F=None):
    for i in range(n):
        t0 = i / n
        box(mat, x0, x1, yf + depth * t0, yf + depth, z0, z0 + (z1 - z0) * (i + 1) / n, F)

def podium(x0, x1, y0, y1, h, mat="travertine", F=None, cornice="marble"):
    box(mat, x0 - 0.35, x1 + 0.35, y0 - 0.35, y1 + 0.35, 0.0, 0.55, F)
    box(cornice, x0 - 0.2, x1 + 0.2, y0 - 0.2, y1 + 0.2, 0.55, 0.85, F)
    box(mat, x0, x1, y0, y1, 0.85, h - 0.7, F)
    box(cornice, x0 - 0.25, x1 + 0.25, y0 - 0.25, y1 + 0.25, h - 0.7, h - 0.35, F)
    box(cornice, x0 - 0.4, x1 + 0.4, y0 - 0.4, y1 + 0.4, h - 0.35, h, F)

def gable_roof_y(x0, x1, y0, y1, zc, pitch, D, mat="roof", F=None, pediment=True, front_statues=True, smat="gilt"):
    """a roof whose ridge runs from front (y0) to back; on its front a pediment with its raking cornice, tympanum and statues"""
    xm = (x0 + x1) / 2; hh = (x1 - x0) / 2 * math.tan(math.radians(pitch)); o = 0.5 * D
    prism_y(mat, [(x0 - o, zc), (x1 + o, zc), (xm, zc + hh + o * math.tan(math.radians(pitch)))], (y0 + 1.0) if pediment else (y0 - 0.3 * D), y1 + o, F)
    if not pediment:
        return zc + hh
    prism_y("tympanum", [(x0 + 0.1 * D, zc), (x1 - 0.1 * D, zc), (xm, zc + hh - 0.12 * D)], y0 + 0.12 * D, y0 + 2.0, F)      # tympanum, painted
    for side in (-1, 1):   # the raking cornices
        xa = x0 - 0.5 * D if side < 0 else x1 + 0.5 * D
        prism_y("marble", [(xa, zc - 0.05 * D), (xm, zc + hh + 0.02 * D), (xm, zc + hh + 0.5 * D), (xa, zc + 0.42 * D)][::(1 if side < 0 else -1)], y0 - 0.5 * D, y0 + 1.2, F)
    for k in range(5):     # the figures in the tympanum, standing in a row
        t = (k + 1) / 6.0; x = x0 + (x1 - x0) * t; ht = hh * (1.0 - abs(t - 0.5) * 2.0) * 0.72
        if ht > 0.8:
            statue(x, y0 - 0.05 * D, zc + 0.05 * D, ht, "marble", F, arm=(1 if k % 2 else -1))
    if front_statues:
        statue(xm, y0 - 0.1 * D, zc + hh + 0.45 * D, 2.6 * D, smat, F, arm=1)
        for xa in (x0 - 0.1 * D, x1 + 0.1 * D):
            statue(xa, y0 - 0.1 * D, zc + 0.45 * D, 2.1 * D, smat, F, arm=(1 if xa > xm else -1), wings=True)
    return zc + hh

def gable_roof_x(x0, x1, y0, y1, zc, pitch, D, mat="roof", F=None):
    """a roof whose ridge runs across (along x)"""
    ym = (y0 + y1) / 2; hh = (y1 - y0) / 2 * math.tan(math.radians(pitch)); o = 0.5 * D
    prism_x(mat, [(y0 - o, zc), (y1 + o, zc), (ym, zc + hh + o * math.tan(math.radians(pitch)))], x0 - o, x1 + o, F)
    for xa in (x0 - 0.6 * D, x1 + 0.6 * D):    # the hipped ends' marble cheeks
        prism_x("marble", [(y0, zc), (y1, zc), (ym, zc + hh)], xa, xa + 1.2 * D * (1 if xa < x0 else -1), F)
    return zc + hh

def temple(F, width, depth, ncols, H, D, podh, order="cor", porch_depth=None, shaft="marble_warm", cella=None, pitch=13.0,
           stair_depth=None, door=True, roof_statues=True, side_cols=2, cella_mat="marble"):
    """a prostyle temple on its podium in its own plan: the front at y = 0, x from -width/2 to width/2. cella: (x0, x1, y0, y1)
    when the cella is not the porch's width (Concord's is wider than deep)"""
    w2 = width / 2; pd = porch_depth if porch_depth else depth * 0.4
    sd = stair_depth if stair_depth else podh * 1.6
    cx0, cx1, cy0, cy1 = cella if cella else (-w2 + 0.3, w2 - 0.3, pd, depth)
    podium(min(-w2, cx0) - 0.8, max(w2, cx1) + 0.8, -0.8, max(depth, cy1) + 0.8, podh, F=F)
    steps("marble", -w2 + 0.5, w2 - 0.5, -sd, sd, 0.0, podh, max(8, int(podh / 0.3)), F)
    zb = podh
    # the columns: a row across the front, and down each side to the cella
    xs = [(-w2 + D * 0.9) + i * (width - 1.8 * D) / (ncols - 1) for i in range(ncols)]
    rows = max(2, int(pd / (xs[1] - xs[0])) + 1)
    pts = [(x, D * 0.9) for x in xs]
    for j in range(1, rows):
        y = D * 0.9 + j * (pd - 1.8 * D) / max(1, rows - 1)
        if j < rows:
            pts += [(xs[0], y), (xs[-1], y)]
            if side_cols > 2 and j == 1:
                pts += [(xs[1], y), (xs[-2], y)]
    for x, y in pts:
        ztop = column(x, y, zb, H, D, order, shaft, "marble", F, segs=48 if order == "cor" else 32, flutes=24 if order == "cor" else 0)
    # the cella: walls of marble, its door in the middle of the front, bronze doors and (by night) the light within
    box(cella_mat, cx0, cx1, cy0, cy1, zb, zb + H, F)
    box("travertine", cx0 - 0.15, cx1 + 0.15, cy0 - 0.15, cy1 + 0.15, zb, zb + 0.8, F)
    npil = max(2, int((cx1 - cx0) / 4.2))
    for i in range(npil + 1):      # pilasters along the cella's front and its sides' first bays
        x = cx0 + (cx1 - cx0) * i / npil
        box("marble_warm", x - 0.55, x + 0.55, cy0 - 0.28, cy0, zb + 0.8, zb + H - 0.2, F)
        box("marble", x - 0.75, x + 0.75, cy0 - 0.4, cy0, zb + H - 1.2, zb + H - 0.2, F)
    box("marble", cx0, cx1, cy0 - 0.12, cy0, zb + H * 0.5, zb + H * 0.5 + 0.35, F)
    if door:
        dw, dh = min(5.2, (cx1 - cx0) * 0.2), H * 0.62
        box("dark", -dw / 2 - 0.9, dw / 2 + 0.9, cy0 - 0.25, cy0 + 0.02, zb, zb + dh + 1.0, F)
        box("marble", -dw / 2 - 0.9, dw / 2 + 0.9, cy0 - 0.35, cy0 - 0.22, zb + dh, zb + dh + 1.0, F)
        for s in (-1, 1):
            box("marble", s * (dw / 2 + 0.45) - 0.45, s * (dw / 2 + 0.45) + 0.45, cy0 - 0.35, cy0 - 0.22, zb, zb + dh, F)
        if NIGHT:
            box("glow", -dw / 2, dw / 2, cy0 - 0.27, cy0 - 0.24, zb + 0.1, zb + dh - 0.1, F)
        else:
            for s in (-1, 1):
                box("bronze", s * dw / 4 - dw / 4 + 0.03, s * dw / 4 + dw / 4 - 0.03, cy0 - 0.29, cy0 - 0.24, zb + 0.1, zb + dh - 0.1, F)
    z = zb + H
    top = entab(-w2, w2, 0.0, pd + 0.5, z, D, "marble", F)
    entab(cx0, cx1, cy0, cy1, z, D, "marble", F, dentils=False)
    gable_roof_y(-w2, w2, 0.0, pd + 0.5, top, pitch, D, F=F, front_statues=roof_statues)
    if (cx1 - cx0) > width + 2.0:
        gable_roof_x(cx0, cx1, cy0, cy1, top, pitch, D, F=F)
        if roof_statues:
            for xa in (cx0, cx1):
                statue(xa, cy0, top + 0.3 * D, 2.0 * D, "gilt", F, arm=(1 if xa > 0 else -1))
    else:
        gable_roof_y(cx0, cx1, cy0 - 0.4, cy1, top, pitch, D, F=F, pediment=False)
    return F

# ------------------------------------------------------------------ the scene
tick("start")
G = 0.0
box("paving", -260.0, 260.0, -40.0, 182.0, -0.4, G, None)
# the Temple of Concord (Tiberius's, AD 10): a porch of six columns, the cella wider than deep, behind it the Tabularium
CON = (0.0, 118.0, 0.0, 0.0)
temple(CON, 25.0, 38.0, 6, 14.6, 1.55, 6.2, "cor", porch_depth=13.5, cella=(-23.0, 23.0, 13.5, 37.5), pitch=14.0)
# the Temple of Vespasian and Titus, narrow, squeezed against the Tabularium
VES = (-37.0, 127.0, 0.0, 0.0)
temple(VES, 21.0, 33.0, 6, 14.2, 1.45, 5.6, "cor", porch_depth=11.0, pitch=13.0, roof_statues=True)
# the Temple of Saturn: Ionic, grey granite shafts, the highest podium, turned toward the square
SAT = (-76.0, 104.0, 0.0, math.radians(30.0))
temple(SAT, 22.0, 40.0, 6, 11.4, 1.42, 8.8, "ion", porch_depth=13.0, shaft="granite", pitch=13.0, roof_statues=True)
tick("temples")

# the Rostra: the speakers' platform with the prows of ships along its face, statues on its parapet
RO = (-22.0, 93.0, 0.0, 0.0)
box("travertine", -12.0, 12.0, 0.0, 11.0, 0.0, 3.4, RO); box("marble", -12.3, 12.3, -0.3, 11.2, 3.4, 3.75, RO)
box("marble", -12.0, 12.0, -0.1, 0.35, 3.75, 4.6, RO)
for i in range(10):
    x = -10.8 + i * 2.4
    prism_y("bronze", [(x - 0.55, 1.7), (x + 0.55, 1.7), (x + 0.15, 2.6), (x - 0.15, 2.6)], -1.6, 0.0, RO)
for i, x in enumerate((-9.0, -3.0, 3.0, 9.0)):
    lathe("marble", RO[0] + x, RO[1] + 3.0, [(0.55, 0.0), (0.5, 1.2), (0.6, 1.35)], segs=12, z0=3.75)
    statue(RO[0] + x, RO[1] + 3.0, 5.1, 2.4, "bronze", None, arm=(1 if i % 2 else -1))

# the Arch of Septimius Severus (AD 203): three arches, four columns on each face, a bronze chariot on its attic
AR = (31.0, 112.0, 0.0, 0.0)
ARW, ARD, ARH = 23.3, 11.2, 20.9
arch_bm = bmesh.new()
def arch_cutter(bm, xc, half, zs, y0, y1, segs=16):
    pts = [(xc - half, -0.5)] + [(xc - half * math.cos(math.pi * k / segs), zs + half * math.sin(math.pi * k / segs)) for k in range(segs + 1)] + [(xc + half, -0.5)]
    a = [bm.verts.new(xf((x, y0, z), AR)) for x, z in pts]; b = [bm.verts.new(xf((x, y1, z), AR)) for x, z in pts]
    n = len(pts); bm.faces.new(list(reversed(a))); bm.faces.new(b)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
cut_bm = bmesh.new()
arch_cutter(cut_bm, 0.0, 3.5, 8.0, -1.0, ARD + 1.0)
for s in (-1, 1):
    arch_cutter(cut_bm, s * 7.3, 1.5, 5.2, -1.0, ARD + 1.0)
blk = bmesh.new()
for x0, x1, y0, y1, z0, z1 in ((-ARW / 2, ARW / 2, 0.0, ARD, 0.0, 15.6),):
    vs = [blk.verts.new(xf(p, AR)) for p in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        blk.faces.new([vs[i] for i in f])
me = bpy.data.meshes.new("arch"); blk.to_mesh(me); blk.free(); me.materials.append(M["marble"])
arch_ob = bpy.data.objects.new("arch", me); COLL.objects.link(arch_ob)
cme = bpy.data.meshes.new("arch_cut"); cut_bm.to_mesh(cme); cut_bm.free()
cut_ob = bpy.data.objects.new("arch_cut", cme); COLL.objects.link(cut_ob); cut_ob.hide_render = True; cut_ob.display_type = "WIRE"
mod = arch_ob.modifiers.new("cut", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = cut_ob; mod.solver = "EXACT"
for xc in (-10.6, -4.6, 4.6, 10.6):    # four columns standing on pedestals before each face
    box("marble", xc - 1.05, xc + 1.05, -1.6, 0.4, 0.0, 3.2, AR)
    column(xc, -0.6, 3.2, 9.4, 0.95, "cor", "marble_warm", "marble", AR, segs=32)
    box("marble", xc - 0.95, xc + 0.95, -1.4, 0.2, 12.6, 15.6, AR)
entab(-ARW / 2, ARW / 2, 0.0, ARD, 13.0, 0.95, "marble", AR, dentils=True)
box("marble", -ARW / 2 + 0.2, ARW / 2 - 0.2, 0.2, ARD - 0.2, 15.6, ARH, AR)          # the attic, its inscription panel
box("marble_warm", -9.0, 9.0, -0.12, 0.25, 16.4, 20.0, AR)
box("marble", -ARW / 2, ARW / 2, -0.1, ARD + 0.1, ARH, ARH + 0.5, AR)
# the chariot: the emperor in a car drawn by horses abreast, gilt bronze
box("gilt", -1.6, 1.6, 4.6, 7.0, ARH + 0.5, ARH + 2.2, AR)
statue(AR[0], AR[1] + 5.8, ARH + 2.2, 3.4, "gilt", None, arm=1)
for i, hx in enumerate((-3.3, -1.1, 1.1, 3.3)):
    c = xf((hx, 2.6, ARH + 2.7), AR); blob("gilt", c, (0.55, 1.35, 0.62), sub=2)
    cyl_axis("gilt", xf((hx, 1.5, ARH + 3.0), AR), xf((hx, 0.9, ARH + 4.3), AR), 0.3, 8)
    c = xf((hx, 0.7, ARH + 4.4), AR); blob("gilt", c, (0.26, 0.55, 0.3), sub=1)
    for lx, ly, rear in ((-0.3, 1.6, 0), (0.3, 1.6, 0), (-0.3, 3.6, 1), (0.3, 3.6, 1)):
        top = xf((hx + lx, ly, ARH + 2.4), AR); bot = xf((hx + lx, ly - (0.0 if rear else 0.7), ARH + (0.5 if rear else 1.3)), AR)
        cyl_axis("gilt", top, bot, 0.12, 6)
tick("arch")

# the Tabularium: its wall of tufa blocks with small windows, an arcade of half-columns above, a floor over it
TB = (-14.0, 171.0, 4.0, 0.0)
tab_bm = bmesh.new(); TBW = 92.0
def tb_box(x0, x1, y0, y1, z0, z1):
    vs = [tab_bm.verts.new(xf(p, TB)) for p in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        tab_bm.faces.new([vs[i] for i in f])
tb_box(-TBW / 2, TBW / 2, 0.0, 16.0, -4.0, 19.0)
for i in range(14):    # the small windows of the lower wall
    x = -TBW / 2 + 4.0 + i * (TBW - 8.0) / 13
    box("dark", x - 0.6, x + 0.6, -0.06, 0.02, 11.0, 13.2, TB)
nb = 11; bay = 7.6; xa0 = -nb * bay / 2
ar_cut = bmesh.new()
for i in range(nb):
    xc = xa0 + bay * (i + 0.5)
    half, zs = 2.15, 23.6
    pts = [(xc - half, 19.6)] + [(xc - half * math.cos(math.pi * k / 14), zs + half * math.sin(math.pi * k / 14)) for k in range(15)] + [(xc + half, 19.6)]
    a = [ar_cut.verts.new(xf((x, -1.0, z), TB)) for x, z in pts]; b = [ar_cut.verts.new(xf((x, 3.2, z), TB)) for x, z in pts]
    n = len(pts); ar_cut.faces.new(list(reversed(a))); ar_cut.faces.new(b)
    for k in range(n):
        ar_cut.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
tb_box(xa0 - 3.0, -xa0 + 3.0, 0.0, 3.0, 19.0, 29.4)
tb_box(xa0 - 3.0, -xa0 + 3.0, 6.5, 16.0, 19.0, 29.4)        # the gallery's back wall, in the arches' shade
me = bpy.data.meshes.new("tabularium"); tab_bm.to_mesh(me); tab_bm.free(); me.materials.append(M["tuff"])
tab_ob = bpy.data.objects.new("tabularium", me); COLL.objects.link(tab_ob)
cme = bpy.data.meshes.new("tab_cut"); ar_cut.to_mesh(cme); ar_cut.free()
tcut = bpy.data.objects.new("tab_cut", cme); COLL.objects.link(tcut); tcut.hide_render = True; tcut.display_type = "WIRE"
mod = tab_ob.modifiers.new("cut", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = tcut; mod.solver = "EXACT"
box("tuff", xa0 - 3.0, -xa0 + 3.0, 3.0, 6.5, 19.0, 19.6, TB)                                   # the gallery's floor
for i in range(nb + 1):     # the Doric half-columns between the arches
    xc = xa0 + bay * i
    box("travertine", xc - 0.62, xc + 0.62, -0.55, 0.0, 19.6, 27.6, TB)
    box("travertine", xc - 0.78, xc + 0.78, -0.7, 0.0, 27.6, 28.0, TB)
box("travertine", xa0 - 3.0, -xa0 + 3.0, -0.8, 3.0, 28.0, 29.4, TB)
box("travertine", xa0 - 3.2, -xa0 + 3.2, -1.0, 3.2, 29.4, 29.9, TB)
box("tuff", xa0 - 1.0, -xa0 + 1.0, 2.0, 15.0, 29.9, 35.0, TB)                                   # the upper floor
for i in range(nb):
    xc = xa0 + bay * (i + 0.5)
    box("dark", xc - 1.0, xc + 1.0, 1.96, 2.02, 31.0, 33.6, TB)
prism_x("roof", [(1.4, 35.0), (15.6, 35.0), (8.5, 37.4)], xa0 - 1.6, -xa0 + 1.6, TB)
if NIGHT:
    for i in (1, 3, 4, 7, 9):
        xc = xa0 + bay * (i + 0.5)
        box("glow", xc - 2.0, xc + 2.0, 6.4, 6.45, 19.7, 24.0, TB)
tick("tabularium")

# the Capitoline: the hill rising behind, the Capitolium on its southern summit, the Arx to the north, a saddle between
def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
NZ = [(R.uniform(0, 6.28), R.uniform(0.02, 0.06), R.uniform(0.02, 0.06), R.uniform(0.6, 1.6)) for _ in range(6)]
def hill(x, y):
    t = smooth(172.0, 236.0, y)
    base = 22.0 * t
    cap = 9.0 * math.exp(-(((x + 62.0) / 52.0) ** 2 + ((y - 262.0) / 60.0) ** 2))
    arx = 13.0 * math.exp(-(((x - 58.0) / 44.0) ** 2 + ((y - 268.0) / 55.0) ** 2))
    dip = -3.5 * math.exp(-((x / 26.0) ** 2))
    fall = -26.0 * smooth(330.0, 470.0, y)
    side = -10.0 * smooth(120.0, 220.0, abs(x))
    n = sum(a * math.sin(x * fx + y * fy + ph) for ph, fx, fy, a in NZ)
    return base + (cap + arx + dip + side + n) * t + fall
hb = bm_of("ground"); nx, ny = 150, 110; X0, X1, Y0, Y1 = -300.0, 300.0, 168.0, 560.0
grid = [[hb.verts.new((X0 + (X1 - X0) * i / nx, Y0 + (Y1 - Y0) * j / ny, hill(X0 + (X1 - X0) * i / nx, Y0 + (Y1 - Y0) * j / ny))) for i in range(nx + 1)] for j in range(ny + 1)]
for j in range(ny):
    for i in range(nx):
        quad(hb, grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i], True)
# terraces held by walls where the temples stand
for cx, cy, w, d in ((-96.0, 252.0, 78.0, 70.0), (70.0, 262.0, 44.0, 36.0)):
    z = hill(cx, cy) + 1.5
    box("tuff", cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2, z - 22.0, z, None)
# the Temple of Jupiter Optimus Maximus: six columns across, three rows deep, its roof gilt
zj = hill(-96.0, 252.0) + 1.5
temple((-96.0, 230.0, zj, math.radians(-22.0)), 54.0, 60.0, 6, 16.0, 2.0, 5.0, "cor", porch_depth=24.0, pitch=13.0, side_cols=4)
# the Temple of Juno Moneta on the Arx
za = hill(70.0, 262.0) + 1.5
temple((70.0, 249.0, za, math.radians(14.0)), 20.0, 28.0, 4, 10.0, 1.2, 3.6, "cor", porch_depth=9.0, pitch=14.0)
tick("hill")

# the Area Capitolina's portico along the crest, and two small shrines, so the hill's top reads as a sanctuary, not bare grass
PC = (-20.0, 214.0, hill(-20.0, 214.0) + 0.5, 0.0)
box("travertine", -34.0, 34.0, 0.0, 7.0, -6.0, 0.8, PC)
for i in range(18):
    column(-32.0 + i * 64.0 / 17, 0.9, 0.8, 7.0, 0.7, "cor", "marble_warm", "marble", PC, segs=20, flutes=0)
box("marble", -33.5, 33.5, 0.2, 7.2, 7.8, 8.9, PC); box("stucco", -34.0, 34.0, 5.5, 7.0, 0.8, 7.8, PC)
prism_x("roof", [(0.0, 8.9), (7.6, 8.9), (3.8, 10.4)], -34.6, 34.6, PC)
for cx, cy, rot in ((-46.0, 206.0, 0.2), (30.0, 210.0, -0.25)):
    temple((cx, cy, hill(cx, cy + 6.0) + 0.6, rot), 9.0, 13.0, 4, 6.0, 0.6, 2.0, "cor", porch_depth=4.2, pitch=15.0, roof_statues=False, door=False)
# trees on the hill: tall cypresses and the round heads of stone pines
HIDE = bpy.data.collections.new("hide"); COLL.children.link(HIDE)
def coll_of(name, objs):
    c = bpy.data.collections.new(name); HIDE.children.link(c)
    for o in objs:
        for c0 in o.users_collection:
            c0.objects.unlink(o)
        c.objects.link(o)
    return c
OLIVE = coll_of("olive", L.load_model("island_tree_01", ["island_tree_01_LOD1"], HIDE) + L.load_model("island_tree_02", ["island_tree_02_LOD1"], HIDE))
BUSH = coll_of("bush", L.load_model("searsia_burchellii", ["searsia_burchellii_medium_LOD1", "searsia_burchellii_small_LOD1", "searsia_burchellii_large_LOD2"], HIDE))
PTS = {"olive": [], "bush": []}
def cypress(x, y, z, h):
    cyl_axis("trunk", (x, y, z - 0.5), (x, y, z + 1.4), 0.22, 6)
    for k in range(7):     # a column of tufts, narrowing to a point, each a little off the axis
        t = k / 6.0; rr = h * 0.1 * (1.0 - 0.75 * t) + 0.25
        blob("leaf_c", (x + R.uniform(-0.25, 0.25), y + R.uniform(-0.25, 0.25), z + 1.2 + t * (h - 2.4)), (rr, rr, h * 0.16), sub=2, jitter=0.16)
def pine(x, y, z, h):
    cyl_axis("trunk", (x, y, z - 0.5), (x + R.uniform(-1, 1), y + R.uniform(-1, 1), z + h * 0.8), 0.32, 7)
    c = (x, y, z + h * 0.86); rr = h * R.uniform(0.32, 0.42)
    for k in range(7):
        a = 2 * math.pi * k / 7 + R.uniform(0, 0.5); d = rr * R.uniform(0.35, 0.65)
        blob("leaf", (c[0] + d * math.cos(a), c[1] + d * math.sin(a), c[2] + R.uniform(-0.6, 0.6)), (rr * 0.5, rr * 0.5, rr * 0.2), sub=2, jitter=0.12)
    blob("leaf", (c[0], c[1], c[2] + 0.6), (rr * 0.6, rr * 0.6, rr * 0.22), sub=2, jitter=0.1)
keep_out = [(-96.0, 252.0, 44.0, 40.0), (70.0, 262.0, 26.0, 22.0), (-14.0, 179.0, 50.0, 12.0), (-20.0, 218.0, 40.0, 8.0), (-46.0, 212.0, 8.0, 10.0), (30.0, 216.0, 8.0, 10.0)]
ntrees = 0
for _ in range(900):
    x = R.uniform(-240.0, 240.0) if R.random() < 0.4 else R.choice((-1, 1)) * R.uniform(30.0, 200.0); y = R.uniform(184.0, 360.0)
    if any(abs(x - a) < w and abs(y - b) < d for a, b, w, d in keep_out):
        continue
    z = hill(x, y)
    if R.random() < 0.4:
        cypress(x, y, z, R.uniform(11.0, 17.0))
    elif R.random() < 0.25:
        pine(x, y, z, R.uniform(12.0, 18.0))
    else:
        PTS["olive"].append(((x, y, z - 0.3), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.3, 2.0),) * 3, R.randrange(2)))
    ntrees += 1
    for k in range(3):       # bushes between them
        bx, by = x + R.uniform(-7, 7), y + R.uniform(-7, 7)
        PTS["bush"].append(((bx, by, hill(bx, by) - 0.1), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.4, 2.4),) * 3, R.randrange(3)))
    if ntrees >= int(envf("TREES", "320")):
        break
# a few in the square's edge and by the temples, softening the stone
for x, y, kind in ((-102.0, 150.0, "c"), (-96.0, 158.0, "c"), (62.0, 150.0, "p"), (74.0, 140.0, "c"), (-120.0, 126.0, "p"), (80.0, 160.0, "c")):
    (cypress if kind == "c" else pine)(x, y, 0.0, 14.0 if kind == "c" else 15.0)
for name, src in (("olive", OLIVE), ("bush", BUSH)):
    if PTS[name]:
        L.instancer("inst_" + name, PTS[name], src, COLL, coll_mode=True)
tick("trees %d, olives %d, bushes %d" % (ntrees, len(PTS["olive"]), len(PTS["bush"])))

# honorary columns along the Sacra Via, each with its gilt statue
for x, y in ((-58.0, 66.0), (-44.0, 70.0), (-30.0, 74.0), (24.0, 70.0), (40.0, 66.0)):
    box("travertine", x - 1.4, x + 1.4, y - 1.4, y + 1.4, 0.0, 3.2, None); box("marble", x - 1.55, x + 1.55, y - 1.55, y + 1.55, 3.2, 3.6, None)
    column(x, y, 3.6, 13.0, 1.1, "cor", "granite" if x < 0 else "marble_warm", "marble", None, segs=24, flutes=0)
    statue(x, y, 17.9, 3.0, "gilt", None, arm=(1 if x > 0 else -1))
# people in the square: Romans going about the Forum in white, madder, blue, ochre and green
robes = ["robe_w", "robe_w", "robe_w", "robe_r", "robe_b", "robe_o", "robe_g"]
for k in range(int(envf("PEOPLE", "0"))):
    x, y = R.uniform(-70.0, 60.0), R.uniform(30.0, 104.0)
    if -36.0 < x < -8.0 and 88.0 < y < 106.0:
        continue
    statue(x, y, 0.0, R.uniform(1.6, 1.8), R.choice(robes), None, arm=R.choice((-1, 1)))
# the Basilica Aemilia along the square's north side: two storeys of arches between engaged columns, a tiled roof above
BA = (56.0, 96.0, 0.0, math.radians(-90.0)); BAL, BAY = 118.0, 5.9
ba_bm = bmesh.new(); bc_bm = bmesh.new()
def raw_box(bm, x0, x1, y0, y1, z0, z1, F):
    vs = [bm.verts.new(xf(p_, F)) for p_ in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([vs[i] for i in f])
def raw_arch(bm, xc, half, zb, zs, y0, y1, F, segs=12):
    pts = [(xc - half, zb)] + [(xc - half * math.cos(math.pi * k / segs), zs + half * math.sin(math.pi * k / segs)) for k in range(segs + 1)] + [(xc + half, zb)]
    a = [bm.verts.new(xf((x_, y0, z_), F)) for x_, z_ in pts]; b = [bm.verts.new(xf((x_, y1, z_), F)) for x_, z_ in pts]
    n = len(pts); bm.faces.new(list(reversed(a))); bm.faces.new(b)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
raw_box(ba_bm, 0.0, BAL, 0.0, 2.2, 0.0, 19.4, BA); raw_box(ba_bm, 0.0, BAL, 9.0, 12.0, 0.0, 19.4, BA)
nbay = int(BAL / BAY)
for i in range(nbay):
    xc = (i + 0.5) * BAL / nbay
    raw_arch(bc_bm, xc, 1.75, -0.5, 6.4, -1.0, 3.2, BA); raw_arch(bc_bm, xc, 1.55, 10.4, 14.2, -1.0, 3.2, BA)
me = bpy.data.meshes.new("aemilia"); ba_bm.to_mesh(me); ba_bm.free(); me.materials.append(M["travertine"])
ba_ob = bpy.data.objects.new("aemilia", me); COLL.objects.link(ba_ob)
cme = bpy.data.meshes.new("ae_cut"); bc_bm.to_mesh(cme); bc_bm.free()
bcut = bpy.data.objects.new("ae_cut", cme); COLL.objects.link(bcut); bcut.hide_render = True; bcut.display_type = "WIRE"
mod = ba_ob.modifiers.new("cut", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = bcut; mod.solver = "EXACT"
for i in range(nbay + 1):
    xc = i * BAL / nbay
    column(xc, -0.45, 0.0, 9.6, 0.82, "ion", "marble_warm", "marble", BA, segs=20, flutes=0)
    column(xc, -0.45, 10.2, 8.4, 0.72, "cor", "marble_warm", "marble", BA, segs=20, flutes=0)
entab(0.0, BAL, -1.0, 2.2, 9.6, 0.62, "marble", BA, dentils=False); entab(0.0, BAL, -1.0, 2.2, 18.6, 0.6, "marble", BA, dentils=True)
prism_x("roof", [(-1.2, 20.0), (12.6, 20.0), (5.7, 23.4)], -0.6, BAL + 0.6, BA)

# ------------------------------------------------------------------ the meshes
for mat, bm in BMS.items():
    me = bpy.data.meshes.new(mat); bm.to_mesh(me); bm.free(); me.materials.append(M[mat])
    ob = bpy.data.objects.new(mat, me); COLL.objects.link(ob)
    if mat in ("glow", "flame"):
        ob.visible_shadow = False
BMS.clear()
tick("meshes")

# ------------------------------------------------------------------ light
world = bpy.data.worlds.new("world"); SC.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
wo = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); wn.links.new(bg.outputs[0], wo.inputs[0])
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH, EL = math.radians(envf("SUNTURN", "48" if not NIGHT else "40")), math.radians(envf("SUNEL", "24" if not NIGHT else "34"))
s = Vector((-math.sin(TH) * math.cos(EL), -math.cos(TH) * math.cos(EL), math.sin(EL)))    # behind the eye, to its left
so.rotation_euler = (-s).to_track_quat("-Z", "Y").to_euler()
if not NIGHT:
    sk = wn.nodes.new("ShaderNodeTexSky"); sk.sky_type = "NISHITA"; sk.sun_disc = False
    sk.sun_elevation = EL; sk.sun_rotation = math.atan2(s.y, s.x); sk.altitude = 0.0; sk.air_density = 1.0; sk.dust_density = envf("DUST", "1.6")
    wn.links.new(sk.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = envf("SKYSTR", "0.2")
    sun.energy = envf("SUNSTR", "5.0"); sun.angle = math.radians(0.8); sun.color = (1.0, 0.88, 0.72)
else:
    bg.inputs[0].default_value = (0.020, 0.022, 0.060, 1.0); bg.inputs[1].default_value = envf("NIGHTSKY", "1.0")
    sun.energy = envf("MOONSTR", "0.55"); sun.angle = math.radians(1.2); sun.color = (0.62, 0.70, 1.0)
    # the lamps: braziers at the top of each temple's stair, torches along the Rostra, lamps in the Tabularium's arcade
    LIGHTS = []
    for F, x, y in ((CON, -7.5, -1.0), (CON, 4.5, -1.0), (VES, -6.0, -1.0), (VES, 6.0, -1.0), (SAT, -7.0, -1.0), (SAT, 7.0, -1.0)):
        z = 6.2 if F is CON else (5.6 if F is VES else 8.8)
        p = xf((x, y, z), F)
        lathe("bronze", p[0], p[1], [(0.5, 0.0), (0.12, 0.2), (0.1, 1.6), (0.65, 1.9), (0.7, 2.2)], segs=10, z0=p[2])
        LIGHTS.append(((p[0], p[1], p[2] + 2.9), 2200.0, (1.0, 0.55, 0.2), 0.4))
        for fz, fr, fh in ((2.35, 0.42, 0.34), (2.75, 0.3, 0.42), (3.15, 0.16, 0.4)):     # the fire in its bowl, tapering
            blob("flame", (p[0] + R.uniform(-0.06, 0.06), p[1], p[2] + fz), (fr, fr, fh), sub=1, jitter=0.12)
    for i, x in enumerate((-11.5, -4.0, 4.0, 11.5)):
        p = xf((x, -0.3, 4.6), RO); LIGHTS.append(((p[0], p[1] - 0.6, p[2] + 1.4), 380.0, (1.0, 0.58, 0.24), 0.2))
        blob("flame", (p[0], p[1] - 0.6, p[2] + 1.15), (0.13, 0.13, 0.22), sub=1, jitter=0.1); blob("flame", (p[0], p[1] - 0.6, p[2] + 1.42), (0.07, 0.07, 0.2), sub=1)
    for i in (1, 3, 4, 7, 9):
        xc = xa0 + bay * (i + 0.5); p = xf((xc, 3.5, 22.0), TB); LIGHTS.append((p, 900.0, (1.0, 0.6, 0.28), 1.0))
    for F, x, y, e in (((-96.0, 230.0, zj, math.radians(-22.0)), 0.0, 6.0, 9000.0), ((70.0, 249.0, za, math.radians(14.0)), 0.0, 3.0, 3500.0)):
        p = xf((x, y, 8.0), F); LIGHTS.append((p, e, (1.0, 0.6, 0.28), 2.0))
    p = xf((0.0, -2.5, 3.0), AR); LIGHTS.append((p, 1400.0, (1.0, 0.58, 0.25), 0.5))
    for i, (p, e, c, sz) in enumerate(LIGHTS):
        lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = e * envf("LAMPK", "1.0"); lt.color = c; lt.shadow_soft_size = sz
        lo = bpy.data.objects.new("l%d" % i, lt); COLL.objects.link(lo); lo.location = p
    fl = BMS.pop("flame", None)
    if fl:
        me = bpy.data.meshes.new("flame"); fl.to_mesh(me); fl.free(); me.materials.append(M["flame"])
        ob = bpy.data.objects.new("flame", me); COLL.objects.link(ob); ob.visible_shadow = False
    br = BMS.pop("bronze", None)
    if br:
        me = bpy.data.meshes.new("bronze2"); br.to_mesh(me); br.free(); me.materials.append(M["bronze"])
        ob = bpy.data.objects.new("bronze2", me); COLL.objects.link(ob)
world.mist_settings.start = envf("MISTSTART", "40"); world.mist_settings.depth = envf("MISTDEPTH", "520"); world.mist_settings.falloff = "LINEAR"

# ------------------------------------------------------------------ the eye: the head's own shape, 1127 by 470
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.5; cam.clip_end = 3000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
co.location = (envf("CAMX", "0"), envf("CAMY", "-15"), envf("CAMZ", "8.0"))
cam.sensor_fit = "HORIZONTAL"; cam.angle = math.radians(envf("FOV", "58"))
co.rotation_euler = (math.radians(90.0 + envf("PITCH", "2.5")), 0.0, math.radians(envf("TURN", "0")))
cam.shift_y = envf("SHIFTY", "0.0")

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy = SC.cycles; cy.device = "CPU"; cy.samples = SAMP; cy.filter_width = 1.3
cy.use_adaptive_sampling = True; cy.adaptive_threshold = envf("ADAPT", "0.02")
cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 3
cy.transparent_max_bounces = 8; cy.light_sampling_threshold = 0.01
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
SC.render.film_transparent = True
SC.view_settings.view_transform = "AgX"
try:
    SC.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
except TypeError as e:
    print("LOOK NOT FOUND", e)
SC.view_settings.exposure = envf("EXPO", "-0.25" if not NIGHT else "0.5")
SC.render.image_settings.file_format = "PNG"; SC.render.image_settings.color_mode = "RGBA"; SC.render.image_settings.color_depth = "16"
SC.render.filepath = OUT
vl = SC.view_layers[0]; vl.use_pass_mist = True
SC.use_nodes = True; ct = SC.node_tree; ct.nodes.clear()
rl = ct.nodes.new("CompositorNodeRLayers"); comp = ct.nodes.new("CompositorNodeComposite"); ct.links.new(rl.outputs["Image"], comp.inputs[0])
fo = ct.nodes.new("CompositorNodeOutputFile"); fo.base_path = os.path.dirname(os.path.abspath(OUT))
fo.format.file_format = "PNG"; fo.format.color_mode = "BW"; fo.format.color_depth = "16"
fo.file_slots[0].path = os.path.splitext(os.path.basename(OUT))[0] + "_mist"
ct.links.new(rl.outputs["Mist"], fo.inputs[0])
if os.environ.get("SAVEBLEND"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["SAVEBLEND"])
tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
print("RENDERED", OUT)
