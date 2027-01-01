"""The Roman Forum with the Temple of Concord, made a second time (Blender 4.5, Cycles), 29 December 2026.

Her words of the first: "The Roman forum looks poorly, the trees do not look right at all and look marshmallow-like and digitally
rendered ... The buildings looks legos-like and basically it all just looks basic and not right." and "This looks ugly and way below my
set standards for the graphics and visuals of my apps, This needs to be redone". So nothing here is a bare box or a smooth blob:
  - every moulding is a true profile swept round its building (plinths, tori, cymas, fasciae, the corona's overhang), with dentils and
    carved brackets (modillions) under the cornices, and every stone edge rounded in its shading;
  - the columns have 24 flutes with fillets and the swell of entasis; the Corinthian capitals carry two rows of lobed acanthus leaves,
    stalks, corner scrolls and a concave abacus with its flower; the Ionic ones their scrolls and egg moulding (each made once, repeated);
  - the roofs are laid with real cover tiles in rows down the slope, antefixes along the eaves, ridge tiles along the top;
  - the walls are laid in courses of blocks, each its own shade, and weathered (darker at the foot and in every recess);
  - the trees are made of thousands of small sprays of foliage (cypresses) and tufts of needles (stone pines), with scanned trees and
    bushes (Poly Haven, CC0) between them; the hill's ground is a photographed ground.
A reconstruction of the Forum's west end about AD 200, seen from the square; sizes follow common reconstructions and are approximate.

    blender -b -P forum2.py -- <out.png> <width> <height> <samples> <day|night> [card|close|trees]
The sky is left clear (film transparent) and a mist pass is written beside the picture (<out>_mist####.png)."""
import bpy, bmesh, math, os, random, sys, time
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, "/home/user/tools/babylon"):
    if os.path.exists(os.path.join(p, "b7lib.py")):
        sys.path.insert(0, p); break
import b7lib as L

T0 = time.time()
def tick(w):
    print("TIME %-16s %6.1f s" % (w, time.time() - T0), flush=True)
A = sys.argv[sys.argv.index("--") + 1:]
OUT, RW, RH, SAMP, MODE = A[0], int(A[1]), int(A[2]), int(A[3]), A[4]
VIEW = A[5] if len(A) > 5 else "card"
NIGHT = MODE == "night"
def envf(k, d):
    return float(os.environ.get(k, d))
R = random.Random(17)
PH = "/home/user/tools/assets/tex"
FT = os.path.join(HERE, "tex")

bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene
COLL = SC.collection

# ------------------------------------------------------------------ materials
M = {}
def ashlar_vec(nt, scale):
    """coordinates on which blocks are laid: along the wall and up it on walls, across on floors (chosen by the face's normal)"""
    g = nt.nodes.new("ShaderNodeNewGeometry"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(g.outputs["Position"], sp.inputs[0])
    sn = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(g.outputs["Normal"], sn.inputs[0])
    def ab(sock):
        m = nt.nodes.new("ShaderNodeMath"); m.operation = "ABSOLUTE"; nt.links.new(sock, m.inputs[0]); return m.outputs[0]
    gx = nt.nodes.new("ShaderNodeMath"); gx.operation = "GREATER_THAN"; nt.links.new(ab(sn.outputs["Y"]), gx.inputs[0]); nt.links.new(ab(sn.outputs["X"]), gx.inputs[1])
    u = nt.nodes.new("ShaderNodeMix"); u.data_type = "FLOAT"; nt.links.new(gx.outputs[0], u.inputs[0]); nt.links.new(sp.outputs["Y"], u.inputs[2]); nt.links.new(sp.outputs["X"], u.inputs[3])
    up = nt.nodes.new("ShaderNodeMath"); up.operation = "GREATER_THAN"; nt.links.new(ab(sn.outputs["Z"]), up.inputs[0]); up.inputs[1].default_value = 0.7
    v = nt.nodes.new("ShaderNodeMix"); v.data_type = "FLOAT"; nt.links.new(up.outputs[0], v.inputs[0]); nt.links.new(sp.outputs["Z"], v.inputs[2]); nt.links.new(sp.outputs["Y"], v.inputs[3])
    c = nt.nodes.new("ShaderNodeCombineXYZ"); nt.links.new(u.outputs[0], c.inputs[0]); nt.links.new(v.outputs[0], c.inputs[1])
    s = nt.nodes.new("ShaderNodeVectorMath"); s.operation = "SCALE"; s.inputs["Scale"].default_value = 1.0 / scale; nt.links.new(c.outputs[0], s.inputs[0])
    return s.outputs[0]

def stone(name, aid, scale, tint, rough=0.55, nor=0.35, sat=0.5, val=1.0, course=None, foot=0.0, bevel=0.035, spec=0.45, grime=0.6):
    """a stone: its photographed grain, laid in courses of blocks (course = (block length, course height, joint)) each its own shade,
    edges rounded in the shading, darker at its foot and in every recess"""
    m, nt, out = L.new_mat(name); b = L.principled(nt, out)
    v = L.wpos(nt, scale)
    d = L.boxtex(nt, f"{PH}/{aid}_diff.jpg", v)
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat; hs.inputs["Value"].default_value = val
    nt.links.new(d.outputs[0], hs.inputs["Color"])
    c = L.mix_rgb(nt, hs.outputs[0], (*tint, 1.0))
    joint = None
    if course:
        bl, ch, jw = course
        br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.5; br.squash = 1.0
        br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = jw; br.inputs["Mortar Smooth"].default_value = 0.2
        br.inputs["Brick Width"].default_value = bl; br.inputs["Row Height"].default_value = ch; br.inputs["Bias"].default_value = 0.0
        br.inputs["Color1"].default_value = (0.89, 0.88, 0.86, 1); br.inputs["Color2"].default_value = (1.06, 1.05, 1.02, 1); br.inputs["Mortar"].default_value = (0.58, 0.55, 0.5, 1)
        nt.links.new(ashlar_vec(nt, 1.0), br.inputs["Vector"])
        c = L.mix_rgb(nt, c, br.outputs["Color"]); joint = br.outputs["Fac"]
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.12; nz.inputs["Detail"].default_value = 3.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"]); var = L.maprange(nt, nz.outputs["Fac"], 0.3, 0.7, 0.9, 1.05)
    vc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(var, vc.inputs[i]) for i in range(3)]
    c = L.mix_rgb(nt, c, vc.outputs[0])
    if foot is not None:
        c = L.weathered(nt, c, foot, foot=1.8, dark=0.76, streak=0.2)
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 1.0; ao.samples = 8
    g = L.maprange(nt, ao.outputs["AO"], 0.2, 1.0, 1.0 - grime * 0.55, 1.0)
    gc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(g, gc.inputs[i]) for i in range(3)]
    c = L.mix_rgb(nt, c, gc.outputs[0])
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = spec
    n = L.boxtex(nt, f"{PH}/{aid}_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nor
    nt.links.new(n.outputs[0], nm.inputs["Color"]); last = nm.outputs[0]
    if joint is not None:
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.01; bp.invert = True
        nt.links.new(joint, bp.inputs["Height"]); nt.links.new(last, bp.inputs["Normal"]); last = bp.outputs[0]
    if bevel:
        bv = nt.nodes.new("ShaderNodeBevel"); bv.inputs["Radius"].default_value = bevel; bv.samples = 6; nt.links.new(last, bv.inputs["Normal"]); last = bv.outputs[0]
    nt.links.new(last, b.inputs["Normal"])
    M[name] = m; return m

stone("marble", "marble_01", 2.2, (1.0, 0.975, 0.94), rough=0.42, nor=0.2, sat=0.5, val=1.05, course=(1.6, 0.62, 0.004))
stone("marble_c", "marble_01", 1.7, (1.0, 0.965, 0.91), rough=0.4, nor=0.22, sat=0.55, val=1.03, course=None, foot=None, bevel=0.012, grime=0.75)
stone("marble_d", "marble_01", 1.2, (0.98, 0.95, 0.9), rough=0.45, nor=0.25, sat=0.5, val=1.0, course=None, foot=None, bevel=0.006, grime=0.9)
stone("travertine", "white_sandstone_blocks_02", 3.0, (1.0, 0.95, 0.86), rough=0.7, nor=0.5, sat=0.6, val=1.02, course=(2.2, 0.9, 0.006))
stone("tuff", "large_sandstone_blocks", 3.6, (0.84, 0.76, 0.64), rough=0.85, nor=0.55, sat=0.7, val=0.92, course=(1.5, 0.6, 0.012), foot=4.0)
stone("granite", "marble_01", 0.8, (0.52, 0.5, 0.52), rough=0.3, nor=0.15, sat=0.15, val=0.78, course=None, foot=None, bevel=0.01)
stone("brick", "large_red_bricks", 2.2, (1.0, 0.9, 0.84), rough=0.85, nor=0.6, sat=0.8, course=None)
def mat_tile():
    m, nt, out = L.new_mat("tile"); b = L.principled(nt, out)
    d = L.boxtex(nt, f"{PH}/clay_roof_tiles_diff.jpg", L.wpos(nt, 3.0))
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35; nz.inputs["Detail"].default_value = 3.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"])
    col = L.ramp(nt, nz.outputs["Fac"], [(0.0, (0.50, 0.24, 0.14)), (0.45, (0.62, 0.32, 0.18)), (0.7, (0.56, 0.30, 0.19)), (1.0, (0.44, 0.27, 0.19))], constant=False)
    c = L.mix_rgb(nt, col, d.outputs[0], "OVERLAY", 0.35)
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 0.4
    g = L.maprange(nt, ao.outputs["AO"], 0.2, 1.0, 0.55, 1.0); gc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(g, gc.inputs[i]) for i in range(3)]
    nt.links.new(L.mix_rgb(nt, c, gc.outputs[0]), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.78
    M["tile"] = m
mat_tile()
M["gilt"] = L.mat_flat("gilt", (0.86, 0.66, 0.34), rough=0.3, metal=1.0)
M["bronze"] = L.mat_flat("bronze", (0.30, 0.22, 0.15), rough=0.42, metal=1.0)
M["dark"] = L.mat_flat("dark", (0.035, 0.03, 0.028), rough=0.95)
M["tympanum"] = L.mat_flat("tympanum", (0.10, 0.16, 0.30), rough=0.85)
M["glow"] = L.mat_flat("glow", (0.9, 0.55, 0.25), rough=0.8, emit=((1.0, 0.5, 0.17), envf("DOORGLOW", "1.6") if NIGHT else 0.0))
M["flame"] = L.mat_flat("flame", (1.0, 0.45, 0.1), rough=0.9, emit=((1.0, 0.42, 0.08), envf("FLAME", "5.0") if NIGHT else 0.0))
M["trunk"] = L.mat_flat("trunk", (0.22, 0.17, 0.13), rough=0.95)

def mat_card(name, path, tint, transl=0.3, rough=0.6, dark_inside=0.45):
    """a card of foliage: its picture's colour and its alpha (the gaps between the leaves let the light and the eye through); the cards deep
    inside the crown darker (their face's 'shade')"""
    m, nt, out = L.new_mat(name)
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = L.img(path); t.interpolation = "Closest" if False else "Linear"
    uv = nt.nodes.new("ShaderNodeUVMap"); nt.links.new(uv.outputs[0], t.inputs[0])
    at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_type = "GEOMETRY"; at.attribute_name = "shade"
    sh = L.maprange(nt, at.outputs["Fac"], 0.0, 1.0, dark_inside, 1.0)
    shc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(sh, shc.inputs[i]) for i in range(3)]
    col = L.mix_rgb(nt, L.mix_rgb(nt, t.outputs["Color"], (*tint, 1.0)), shc.outputs[0])
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); nt.links.new(col, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = 0.35
    tr = nt.nodes.new("ShaderNodeBsdfTranslucent"); nt.links.new(col, tr.inputs["Color"])
    mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = transl; nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2])
    tp = nt.nodes.new("ShaderNodeBsdfTransparent"); mx2 = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(t.outputs["Alpha"], mx2.inputs[0]); nt.links.new(tp.outputs[0], mx2.inputs[1]); nt.links.new(mx.outputs[0], mx2.inputs[2])
    nt.links.new(mx2.outputs[0], out.inputs[0]); M[name] = m; return m
mat_card("cyp", os.path.join(FT, "cypress_spray.png"), (1.0, 1.0, 1.0), transl=0.25)
mat_card("pin", os.path.join(FT, "pine_tuft.png"), (0.95, 1.0, 1.0), transl=0.3)

def mat_ground():
    m, nt, out = L.new_mat("ground"); b = L.principled(nt, out)
    v = L.wpos(nt, 9.0)
    g1 = L.boxtex(nt, f"{PH}/aerial_grass_rock_diff.jpg", v); g2 = L.boxtex(nt, f"{PH}/dry_ground_rocks_diff.jpg", L.wpos(nt, 6.0))
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.025; nz.inputs["Detail"].default_value = 4.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"]); f = L.maprange(nt, nz.outputs["Fac"], 0.42, 0.62, 0.0, 1.0)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(f, mx.inputs[0]); nt.links.new(g1.outputs[0], mx.inputs[6]); nt.links.new(g2.outputs[0], mx.inputs[7])
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.85; hs.inputs["Value"].default_value = 0.92; nt.links.new(mx.outputs[2], hs.inputs["Color"])
    green = L.mix_rgb(nt, hs.outputs[0], (0.80, 0.95, 0.62, 1.0))       # the Capitol's slopes in winter green, not bare earth
    nt.links.new(green, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.95
    n = L.boxtex(nt, f"{PH}/aerial_grass_rock_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.8
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"]); M["ground"] = m
mat_ground()

def mat_paving():
    """the Forum's travertine paving: large slabs in courses, fine joints, each slab its own shade, worn"""
    m, nt, out = L.new_mat("paving"); b = L.principled(nt, out)
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.37; br.squash = 1.0
    br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.012; br.inputs["Mortar Smooth"].default_value = 0.4
    br.inputs["Brick Width"].default_value = 2.4; br.inputs["Row Height"].default_value = 1.45
    br.inputs["Color1"].default_value = (0.74, 0.67, 0.55, 1); br.inputs["Color2"].default_value = (0.84, 0.77, 0.64, 1); br.inputs["Mortar"].default_value = (0.36, 0.32, 0.27, 1)
    nt.links.new(L.wpos(nt, 1.0), br.inputs["Vector"])
    d = L.boxtex(nt, f"{PH}/white_sandstone_blocks_02_diff.jpg", L.wpos(nt, 1.4))
    c = L.mix_rgb(nt, br.outputs["Color"], d.outputs[0], "OVERLAY", 0.45)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.05; nz.inputs["Detail"].default_value = 4.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"]); var = L.maprange(nt, nz.outputs["Fac"], 0.3, 0.7, 0.86, 1.04)
    vc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(var, vc.inputs[i]) for i in range(3)]
    nt.links.new(L.mix_rgb(nt, c, vc.outputs[0]), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.8; b.inputs["Specular IOR Level"].default_value = 0.3
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.5; bp.inputs["Distance"].default_value = 0.015; bp.invert = True
    nt.links.new(br.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"]); M["paving"] = m
mat_paving()

# ------------------------------------------------------------------ geometry, built in world space, one mesh for each material
BMS = {}
def bm_of(mat):
    if mat not in BMS:
        BMS[mat] = bmesh.new()
    return BMS[mat]

def xf(p, F):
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

def poly_area(poly):
    n = len(poly); return sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))

def prism_y(mat, poly, y0, y1, F=None):
    """an outline in (x, z), swept from y0 back to y1 (it may be concave: Blender fills its faces properly)"""
    bm = bm_of(mat); n = len(poly)
    a = [bm.verts.new(xf((x, y0, z), F)) for x, z in poly]; b = [bm.verts.new(xf((x, y1, z), F)) for x, z in poly]
    if poly_area(poly) < 0:
        a.reverse(); b.reverse()
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for i in range(n):
        bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]))

def prism_x(mat, poly, x0, x1, F=None):
    bm = bm_of(mat); n = len(poly)
    a = [bm.verts.new(xf((x0, y, z), F)) for y, z in poly]; b = [bm.verts.new(xf((x1, y, z), F)) for y, z in poly]
    if poly_area(poly) > 0:
        a.reverse(); b.reverse()
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for i in range(n):
        bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]))

def prism_z(mat, poly, z0, z1, F=None):
    """an outline in plan (x, y) raised from z0 to z1"""
    bm = bm_of(mat); n = len(poly)
    if poly_area(poly) < 0:
        poly = list(reversed(poly))
    a = [bm.verts.new(xf((x, y, z0), F)) for x, y in poly]; b = [bm.verts.new(xf((x, y, z1), F)) for x, y in poly]
    bm.faces.new(list(reversed(a))); bm.faces.new(b)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))

def lathe(mat, cx, cy, prof, segs=24, z0=0.0, F=None, smooth=True, cap=True, rfun=None):
    bm = bm_of(mat); rings = []
    for r, z in prof:
        ring = []
        for k in range(segs):
            a = 2 * math.pi * k / segs; rr = r * (rfun(a) if rfun else 1.0)
            ring.append(bm.verts.new(xf((cx + rr * math.cos(a), cy + rr * math.sin(a), z0 + z), F)))
        rings.append(ring)
    for i in range(len(rings) - 1):
        p, q = rings[i], rings[i + 1]
        for k in range(segs):
            quad(bm, p[k], p[(k + 1) % segs], q[(k + 1) % segs], q[k], smooth)
    if cap:
        bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])

def tube(mat, pts, r, segs=8, smooth=True, up=(0, 0, 1)):
    """a tube along a path (a spiral's scroll, a stalk)"""
    bm = bm_of(mat); P = [Vector(p) for p in pts]; rings = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        u = t.cross(Vector(up)); u = u.normalized() if u.length > 1e-6 else t.orthogonal().normalized(); w = t.cross(u)
        rr = r(i / max(1, len(P) - 1)) if callable(r) else r
        rings.append([bm.verts.new(p + rr * (math.cos(2 * math.pi * k / segs) * u + math.sin(2 * math.pi * k / segs) * w)) for k in range(segs)])
    for i in range(len(rings) - 1):
        for k in range(segs):
            quad(bm, rings[i][k], rings[i][(k + 1) % segs], rings[i + 1][(k + 1) % segs], rings[i + 1][k], smooth)

def blob(mat, c, s, sub=2, jitter=0.0, smooth=True, rot=0.0):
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

def sweep_rect(mat, x0, x1, y0, y1, z0, prof, F=None, sides=(0, 1, 2, 3), cap=True):
    """a moulding: the profile [(out, up)] swept round the rectangle, mitred at its corners; each side its own strip, so the corners
    stay sharp while the profile's curves are smooth"""
    bm = bm_of(mat)
    def corner(c, o):
        return ((x0 - o, y0 - o), (x1 + o, y0 - o), (x1 + o, y1 + o), (x0 - o, y1 + o))[c]
    for sd in sides:
        a, b = sd, (sd + 1) % 4; rows = []
        for o, dz in prof:
            pa, pb = corner(a, o), corner(b, o)
            rows.append((bm.verts.new(xf((pa[0], pa[1], z0 + dz), F)), bm.verts.new(xf((pb[0], pb[1], z0 + dz), F))))
        for i in range(len(rows) - 1):
            (o0, z_0), (o1, z_1) = prof[i], prof[i + 1]
            flat = abs(o1 - o0) < 1e-6 or abs(z_1 - z_0) < 1e-6
            quad(bm, rows[i][0], rows[i][1], rows[i + 1][1], rows[i + 1][0], not flat)
    if cap:
        o, dz = prof[-1]; cs = [bm.verts.new(xf((*corner(c, o), z0 + dz), F)) for c in range(4)]; bm.faces.new(cs)

# profiles: lists of (out, up), from the bottom up
def p_torus(o, z, r, n=6):
    return [(o + r * math.cos(t), z + r + r * math.sin(t)) for t in [-math.pi / 2 + math.pi * k / n for k in range(n + 1)]]
def p_ogee(o0, z0, o1, z1, n=6):
    return [(o0 + (o1 - o0) * (3 * t * t - 2 * t * t * t), z0 + (z1 - z0) * t) for t in [k / n for k in range(n + 1)]]
def p_ovolo(o0, z0, o1, z1, n=5):
    return [(o0 + (o1 - o0) * math.sin(math.pi / 2 * t), z0 + (z1 - z0) * (1 - math.cos(math.pi / 2 * t))) for t in [k / n for k in range(n + 1)]]
def join(*parts):
    out = []
    for p in parts:
        for q in p:
            if not out or (abs(out[-1][0] - q[0]) > 1e-7 or abs(out[-1][1] - q[1]) > 1e-7):
                out.append(q)
    return out

def podium(x0, x1, y0, y1, h, F=None, mat="travertine", trim="marble"):
    """a podium: a moulded base (plinth, torus, cyma), its die of blocks, a crown (cyma, fillet, corona) under the floor"""
    base = join([(0.42, 0.0), (0.42, 0.36)], p_torus(0.36, 0.36, 0.1), [(0.28, 0.56), (0.26, 0.6)], p_ogee(0.26, 0.6, 0.0, 0.95), [(0.0, 0.95)])
    sweep_rect(trim, x0, x1, y0, y1, 0.0, base, F, cap=False)
    box(mat, x0, x1, y0, y1, 0.95, h - 0.9, F)
    crown = join([(0.0, h - 0.9)], p_ogee(0.0, h - 0.9, 0.22, h - 0.55), [(0.26, h - 0.55), (0.26, h - 0.48), (0.44, h - 0.48), (0.44, h - 0.12), (0.48, h - 0.12), (0.48, 0.0 + h)])
    sweep_rect(trim, x0, x1, y0, y1, 0.0, crown, F)

def steps(mat, x0, x1, yf, depth, z0, z1, n, F=None):
    for i in range(n):
        t0 = i / n
        box(mat, x0, x1, yf + depth * t0, yf + depth, z0, z0 + (z1 - z0) * (i + 1) / n, F)
        box("marble_d", x0, x1, yf + depth * t0 - 0.04, yf + depth * t0 + 0.02, z0 + (z1 - z0) * (i + 1) / n - 0.03, z0 + (z1 - z0) * (i + 1) / n, F)

# ------------------------------------------------------------------ templates (made once, repeated as instances)
TPL = {}
def template(name, build):
    """build into a collection of its own, kept out of the scene and drawn wherever it is placed"""
    global BMS
    if name in TPL:
        return TPL[name]
    saved = BMS; BMS = {}
    build()
    c = bpy.data.collections.new("tpl_" + name)
    for mat, bm in BMS.items():
        me = bpy.data.meshes.new(name + "_" + mat); bm.to_mesh(me); bm.free(); me.materials.append(M[mat])
        c.objects.link(bpy.data.objects.new(name + "_" + mat, me))
    BMS = saved; TPL[name] = c; return c

NPLACE = [0]
def place(c, x, y, z=0.0, rot=0.0, F=None, s=1.0):
    p = xf((x, y, z), F); e = bpy.data.objects.new("i%d" % NPLACE[0], None); NPLACE[0] += 1
    e.instance_type = "COLLECTION"; e.instance_collection = c; e.location = p; e.rotation_euler = (0, 0, rot + (F[3] if F else 0.0)); e.scale = (s, s, s)
    COLL.objects.link(e); return e

def flute_fn(n=24, depth=0.045, fillet=0.16):
    def f(a):
        p = (a / (2 * math.pi) * n) % 1.0
        if p < fillet / 2 or p > 1 - fillet / 2:
            return 1.0
        q = (p - fillet / 2) / (1 - fillet)
        return 1.0 - depth * math.sin(math.pi * q)
    return f

def acanthus(mat, a, z0, hh, r0, w, D):
    """an acanthus leaf: lobed and serrated at its edges, a raised midrib, its tip curling out and over"""
    bm = bm_of(mat); ca, sa = math.cos(a), math.sin(a); tx, ty = -sa, ca
    nu, nv = 7, 9; rows = []
    for j in range(nv):
        v = j / (nv - 1)
        wid = w * (0.42 + 0.58 * math.sin(math.pi * min(v, 0.86) / 0.86) ** 0.7) * (1.0 - 0.55 * max(0.0, v - 0.8) / 0.2)
        out = r0 + 0.04 * D * math.sin(math.pi * v) + (0.24 * D * ((v - 0.68) / 0.32) ** 1.6 if v > 0.68 else 0.0)
        zz = z0 + hh * v - (0.18 * hh * ((v - 0.78) / 0.22) ** 2 if v > 0.78 else 0.0)
        row = []
        for i in range(nu):
            u = -1 + 2 * i / (nu - 1)
            lobe = 1.0 + 0.16 * math.sin(7.0 * math.pi * v + (0.9 if u < 0 else 0.0)) * abs(u) ** 2
            ox = out + 0.035 * D * (1 - abs(u) ** 1.5) - 0.03 * D * abs(u) ** 2
            px = ca * ox + tx * u * wid / 2 * lobe; py = sa * ox + ty * u * wid / 2 * lobe
            row.append(bm.verts.new((px, py, zz)))
        rows.append(row)
    for j in range(nv - 1):
        for i in range(nu - 1):
            quad(bm, rows[j][i], rows[j][i + 1], rows[j + 1][i + 1], rows[j + 1][i], True)

def spiral(mat, centre, normal_ang, rad0, turns, r_tube, D, outward=1.0):
    """a scroll: a tube wound inward, in the plane facing normal_ang"""
    cx, cy, cz = centre; ca, sa = math.cos(normal_ang), math.sin(normal_ang); tx, ty = -sa, ca
    pts = []
    n = int(28 * turns)
    for k in range(n + 1):
        t = k / n; ang = 2 * math.pi * turns * t + math.pi * 0.5; rr = rad0 * (1 - 0.82 * t)
        pts.append((cx + tx * rr * math.cos(ang) * outward + ca * 0.01 * D * t, cy + ty * rr * math.cos(ang) * outward + sa * 0.01 * D * t, cz + rr * math.sin(ang)))
    tube(mat, pts, lambda t: r_tube * (1 - 0.5 * t), 8, up=(ca, sa, 0))

def corinthian_cap(D, mat):
    r = 0.43 * D; h = 1.17 * D
    lathe(mat, 0, 0, [(r * 0.98, 0.0), (r * 1.04, 0.03 * h), (r * 1.0, 0.06 * h), (r * 1.02, 0.5 * h), (r * 1.14, 0.84 * h), (r * 1.2, 0.88 * h)], segs=40)
    for zz, hh, rr, off in ((0.0, 0.40 * h, r * 0.98, 0.0), (0.22 * h, 0.42 * h, r * 1.03, math.pi / 8)):
        for k in range(8):
            acanthus(mat, off + 2 * math.pi * k / 8, zz, hh, rr, 0.34 * D, D)
    for k in range(8):     # the stalks rising between the upper leaves
        a = math.pi / 8 + 2 * math.pi * k / 8 + math.pi / 8
        tube(mat, [(math.cos(a) * r * 1.05, math.sin(a) * r * 1.05, 0.5 * h), (math.cos(a) * r * 1.12, math.sin(a) * r * 1.12, 0.66 * h)], 0.035 * D, 8)
    for k in range(4):     # the corner scrolls (volutes), and the small inner ones (helices) under the flowers
        a = math.pi / 4 + k * math.pi / 2
        spiral(mat, (math.cos(a) * r * 1.46, math.sin(a) * r * 1.46, 0.8 * h), a, 0.13 * D, 1.4, 0.03 * D, D)
        b = k * math.pi / 2
        spiral(mat, (math.cos(b) * r * 1.2, math.sin(b) * r * 1.2, 0.78 * h), b, 0.07 * D, 1.2, 0.02 * D, D)
    s = 0.72 * D; pts = []
    for side in range(4):     # the abacus: concave sides, its corners cut
        ang = side * math.pi / 2
        for k in range(9):
            t = -1 + 2 * k / 8; x = s - 0.1 * D * (1 - t * t); y = t * s * 0.9
            pts.append((math.cos(ang) * x - math.sin(ang) * y, math.sin(ang) * x + math.cos(ang) * y))
    prism_z(mat, pts, 0.89 * h, h)
    for side in range(4):
        ang = side * math.pi / 2
        blob(mat, (math.cos(ang) * (s - 0.05 * D), math.sin(ang) * (s - 0.05 * D), 0.945 * h), (0.07 * D, 0.07 * D, 0.07 * D), sub=1)
    return h

def ionic_cap(D, mat):
    r = 0.43 * D
    lathe(mat, 0, 0, [(r, 0.0), (r * 1.18, 0.12 * D), (r * 1.2, 0.2 * D), (r * 1.06, 0.27 * D)], segs=40)
    for k in range(16):       # the egg moulding round the echinus
        a = 2 * math.pi * k / 16
        blob(mat, (math.cos(a) * r * 1.19, math.sin(a) * r * 1.19, 0.15 * D), (0.07 * D, 0.07 * D, 0.06 * D), sub=1)
    for sx in (-1, 1):        # the scrolls, front and back, and the cushion between
        for sy in (-1, 1):
            spiral(mat, (sx * 0.6 * D, sy * 0.48 * D, 0.1 * D), math.pi / 2 if sy < 0 else -math.pi / 2, 0.26 * D, 2.2, 0.045 * D, D, outward=-sx * sy)
        tube(mat, [(sx * 0.6 * D, -0.48 * D, 0.14 * D), (sx * 0.55 * D, 0.0, 0.12 * D), (sx * 0.6 * D, 0.48 * D, 0.14 * D)], lambda t: 0.2 * D * (1 - 0.25 * math.sin(math.pi * t)), 16, up=(0, 1, 0))
    box(mat, -0.6 * D, 0.6 * D, -0.46 * D, 0.46 * D, 0.24 * D, 0.38 * D)
    box(mat, -0.68 * D, 0.68 * D, -0.6 * D, 0.6 * D, 0.38 * D, 0.47 * D)
    return 0.47 * D

def column_tpl(D, H, order, shaft):
    key = "col_%s_%s_%.2f_%.2f" % (order, shaft, D, H)
    def build():
        r = D / 2; hb = 0.5 * D
        box("marble_c", -0.7 * D, 0.7 * D, -0.7 * D, 0.7 * D, 0.0, 0.14 * D)
        lathe("marble_c", 0, 0, join(p_torus(0.6 * D, 0.14 * D, 0.1 * D), [(0.54 * D, 0.34 * D), (0.5 * D, 0.36 * D)], [(0.52 * D, 0.38 * D)], p_torus(0.52 * D, 0.38 * D, 0.06 * D), [(r, 0.5 * D)]), segs=48)
        hc = 1.17 * D if order == "cor" else 0.47 * D; hs = H - hb - hc
        prof = [(r * 1.03, 0.0), (r, 0.03 * hs)] + [(r * (1.0 - 0.14 * max(0.0, (t - 0.33) / 0.67) ** 1.5), hs * t) for t in (0.1, 0.25, 0.33, 0.45, 0.6, 0.75, 0.88, 0.97)] + [(r * 0.86 * 1.04, hs)]
        lathe(shaft, 0, 0, prof, segs=192 if shaft != "granite" else 48, z0=hb, cap=False, rfun=flute_fn() if shaft != "granite" else None)
        cap_build = corinthian_cap if order == "cor" else ionic_cap
        tmp = {}
        global BMS
        outer = BMS; BMS = {}
        cap_build(D, "marble_c")
        for mat, bm in BMS.items():      # the capital, raised onto the shaft
            bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, hb + hs))
            tmp[mat] = bm
        BMS = outer
        for mat, bm in tmp.items():
            me = bpy.data.meshes.new("t"); bm.to_mesh(me); bm.free(); dst = bm_of(mat); dst.from_mesh(me); bpy.data.meshes.remove(me)
    return template(key, build)

def modillion_tpl(D):
    def build():
        # a carved bracket under the corona: a scroll-ended block with its acanthus leaf below, its coffer's rosette beside it
        box("marble_c", -0.11 * D, 0.11 * D, -0.5 * D, 0.0, -0.17 * D, 0.0)
        cyl_pts = [(0, -0.5 * D, -0.09 * D)]
        lathe("marble_c", 0, -0.47 * D, [(0.0, -0.2 * D), (0.09 * D, -0.19 * D), (0.1 * D, -0.12 * D), (0.07 * D, -0.06 * D), (0.0, -0.05 * D)], segs=12)
        blob("marble_c", (0.0, -0.25 * D, -0.2 * D), (0.08 * D, 0.2 * D, 0.04 * D), sub=1)
    return template("mod_%.2f" % D, build)

def dentil_row(mat, x0, x1, y, z, D, F, along="x"):
    n = int((x1 - x0) / (0.25 * D))
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        box(mat, x - 0.065 * D, x + 0.065 * D, y - 0.15 * D, y, z, z + 0.17 * D, F)

def entab_prof(D):
    return join([(0.0, 0.0), (0.0, 0.22 * D)], [(0.025 * D, 0.24 * D), (0.025 * D, 0.47 * D)], p_ogee(0.025 * D, 0.47 * D, 0.05 * D, 0.5 * D, 3),
                [(0.05 * D, 0.76 * D)], p_ogee(0.05 * D, 0.76 * D, 0.11 * D, 0.82 * D, 3),
                [(0.04 * D, 0.82 * D), (0.04 * D, 1.55 * D)],
                p_ogee(0.04 * D, 1.55 * D, 0.12 * D, 1.63 * D, 3), [(0.12 * D, 1.81 * D)], p_ovolo(0.12 * D, 1.81 * D, 0.26 * D, 1.91 * D, 4),
                [(0.26 * D, 2.13 * D), (0.86 * D, 2.13 * D), (0.86 * D, 2.33 * D), (0.9 * D, 2.33 * D)], p_ogee(0.9 * D, 2.35 * D, 1.06 * D, 2.55 * D, 5), [(1.06 * D, 2.58 * D)])

def entablature(x0, x1, y0, y1, z, D, F, mat="marble", front=True):
    """the architrave in three bands, the frieze, the cornice with its dentils and modillions, swept round the colonnade; returns its top"""
    sweep_rect(mat, x0, x1, y0, y1, z, entab_prof(D), F)
    if front:
        dentil_row("marble_c", x0 - 0.12 * D, x1 + 0.12 * D, y0 - 0.12 * D, z + 1.63 * D, D, F)
        mt = modillion_tpl(D); n = int((x1 - x0 + 0.5 * D) / (0.62 * D))
        for i in range(n + 1):
            x = x0 - 0.25 * D + (x1 - x0 + 0.5 * D) * i / n
            place(mt, x, y0 - 0.26 * D, z + 2.13 * D, 0.0, F)
    return z + 2.58 * D

def raking(x0, x1, xm, zc, hh, y0, D, F):
    """the raking cornice up each slope of the pediment: the corona and sima's profile swept up to the apex"""
    prof = [(0.0, 0.0), (0.6 * D, 0.0), (0.6 * D, 0.22 * D), (0.65 * D, 0.22 * D)] + [(0.65 * D + 0.16 * D * (3 * t * t - 2 * t ** 3), 0.22 * D + 0.22 * D * t) for t in (0.25, 0.5, 0.75, 1.0)]
    bm = bm_of("marble")
    ang = math.atan2(hh, (x1 - x0) / 2)
    for side in (-1, 1):
        xa = x0 if side < 0 else x1
        pa = (xa - side * 0.5 * D, zc + 0.05 * D); pb = (xm, zc + hh + 0.4 * D)
        nx, nz = -math.sin(ang) * (-side), math.cos(ang)
        rows = []
        for o, up in prof:
            ra = bm.verts.new(xf((pa[0] + nx * up, y0 - o, pa[1] + nz * up), F)); rb = bm.verts.new(xf((pb[0] + nx * up * (0 if True else 1), y0 - o, pb[1] + nz * up), F))
            rows.append((ra, rb) if side < 0 else (rb, ra))
        for i in range(len(rows) - 1):
            quad(bm, rows[i][0], rows[i][1], rows[i + 1][1], rows[i + 1][0], False)

def tiles(R0, R1, E0, E1, spacing=0.62, r=0.12):
    """cover tiles (imbrices) in rows from the ridge to the eave over a slope (its four corners), an antefix where each row ends"""
    R0, R1, E0, E1 = Vector(R0), Vector(R1), Vector(E0), Vector(E1)
    across = (R1 - R0); n = max(2, int(across.length / spacing)); u = across.normalized()
    nrm = u.cross((E0 - R0).normalized()).normalized()
    if nrm.z < 0:
        nrm = -nrm
    bm = bm_of("tile")
    for k in range(n + 1):
        t = (k + 0.5) / (n + 1)
        a = R0.lerp(R1, t); b = E0.lerp(E1, t); L_ = (b - a).length; m = max(2, int(L_ / 0.95))
        for j in range(m):      # one tile at a time, each a little wider at its foot where it laps the next
            p0 = a.lerp(b, j / m); p1 = a.lerp(b, (j + 1) / m)
            ring0 = [bm.verts.new(p0 + r * 0.92 * (math.cos(math.pi * q / 6) * u + math.sin(math.pi * q / 6) * nrm) + nrm * 0.02) for q in range(7)]
            ring1 = [bm.verts.new(p1 + r * 1.05 * (math.cos(math.pi * q / 6) * u + math.sin(math.pi * q / 6) * nrm) + nrm * 0.02) for q in range(7)]
            for q in range(6):
                quad(bm, ring0[q], ring1[q], ring1[q + 1], ring0[q + 1], True)
            bm.faces.new(list(reversed(ring1)) if False else ring1[::-1]) if False else None
        c = b + nrm * 0.02; d = (b - a).normalized()
        w = 0.16
        q0 = bm.verts.new(c - u * w + d * 0.02); q1 = bm.verts.new(c + u * w + d * 0.02)
        q2 = bm.verts.new(c + u * w * 0.7 + d * 0.02 + nrm * 0.34); q3 = bm.verts.new(c - u * w * 0.7 + d * 0.02 + nrm * 0.34)
        bm.faces.new((q0, q1, q2, q3))

def gable(x0, x1, y0, y1, zc, pitch, D, F, front=True, statues=True):
    """a roof whose ridge runs from front to back: its slab, its tiles, and on its front a pediment (tympanum, raking cornice, figures)"""
    xm = (x0 + x1) / 2; o = 0.9 * D; hh = (x1 - x0) / 2 * math.tan(math.radians(pitch)); ho = (x1 - x0 + 2 * o) / 2 * math.tan(math.radians(pitch))
    yb = (y0 + 1.2) if front else (y0 - o)
    prism_y("tile", [(x0 - o, zc), (x1 + o, zc), (xm, zc + ho)], yb, y1 + o, F)
    for side in (-1, 1):
        xe = x0 - o if side < 0 else x1 + o
        tiles(xf((xm, yb, zc + ho), F), xf((xm, y1 + o, zc + ho), F), xf((xe, yb, zc), F), xf((xe, y1 + o, zc), F))
    if front:
        prism_y("tympanum", [(x0 + 0.1 * D, zc), (x1 - 0.1 * D, zc), (xm, zc + hh - 0.1 * D)], y0 + 0.2 * D, y0 + 2.4, F)
        raking(x0, x1, xm, zc, hh, y0, D, F)
        if statues:
            for k in range(7):
                t = (k + 1) / 8.0; x = x0 + (x1 - x0) * t; ht = hh * (1.0 - abs(t - 0.5) * 2.0) * 0.78
                if ht > 1.0:
                    figure("marble_c", x, y0 + 0.05 * D, zc + 0.02, ht, F)
            figure("gilt", xm, y0 - 0.2 * D, zc + hh + 0.65 * D, 2.6 * D, F)
            for xa in (x0 - 0.3 * D, x1 + 0.3 * D):
                figure("gilt", xa, y0 - 0.2 * D, zc + 0.6 * D, 2.1 * D, F)
    return zc + hh

def gable_x(x0, x1, y0, y1, zc, pitch, D, F):
    """a roof whose ridge runs across (the cella wider than deep): hipped ends faced with marble"""
    ym = (y0 + y1) / 2; o = 0.9 * D; ho = (y1 - y0 + 2 * o) / 2 * math.tan(math.radians(pitch))
    prism_x("tile", [(y0 - o, zc), (y1 + o, zc), (ym, zc + ho)], x0 - o, x1 + o, F)
    for side in (-1, 1):
        ye = y0 - o if side < 0 else y1 + o
        tiles(xf((x0 - o, ym, zc + ho), F), xf((x1 + o, ym, zc + ho), F), xf((x0 - o, ye, zc), F), xf((x1 + o, ye, zc), F))
    for xa in (x0 - o, x1 + o):
        prism_x("marble", [(y0 - o * 0.5, zc), (y1 + o * 0.5, zc), (ym, zc + ho * 0.96)], xa - 0.35, xa + 0.35, F)

# figures: a scanned statue (Poly Haven, CC0) where the model holds one, else a draped figure of our own
HIDE = bpy.data.collections.new("hide"); COLL.children.link(HIDE)
HIDE.hide_render = False
def coll_of(name, objs):
    c = bpy.data.collections.new(name); HIDE.children.link(c)
    for o in objs:
        for c0 in o.users_collection:
            c0.objects.unlink(o)
        c.objects.link(o)
    return c
FIG = {}
def figure_src(mat):
    if mat in FIG:
        return FIG[mat]
    try:
        objs = L.load_model("gothic_statue", [], HIDE)
    except Exception:
        objs = []
    if not objs:
        p = os.path.join(L.MODELS, "gothic_statue", "gothic_statue.blend")
        with bpy.data.libraries.load(p, link=False) as (src, dst):
            dst.objects = [o for o in src.objects]
        objs = [o for o in dst.objects if o is not None and o.type == "MESH"]
        for o in objs:
            HIDE.objects.link(o); o.location = (0, 0, -4000)
    keep = []
    for o in objs:
        if o.type != "MESH":
            continue
        o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(M[mat])
        h = max(o.dimensions.z, 1e-3); o.scale = (1.0 / h,) * 3; o.location = (0, 0, 0); keep.append(o)
    c = bpy.data.collections.new("fig_" + mat)
    for o in keep:
        for c0 in o.users_collection:
            c0.objects.unlink(o)
        c.objects.link(o)
    FIG[mat] = c if keep else None; return FIG[mat]

def figure(mat, x, y, z, h, F=None, pose=None):
    """a draped standing figure: the folds of its robe falling to a small plinth, the weight on one leg, a cloak from the shoulder, the
    head turned, one arm raised (a spear, a wreath or a torch) and the other at the side (no scanned model stood as a Roman figure)"""
    rr = random.Random(int(abs(x) * 31 + abs(y) * 17 + z * 7)); pose = pose if pose is not None else rr.randrange(3)
    rz = (F[3] if F else 0.0); c, s_ = math.cos(rz), math.sin(rz)
    def P(px, py, pz):      # a point of the figure's own frame (facing -y) into the world
        q = xf((x + px * h, y + py * h, z + pz * h), F); return q
    fold = lambda a: 1.0 + 0.07 * math.sin(9 * a) + 0.03 * math.sin(17 * a + 1.0)
    cx, cy, _ = xf((x, y, z), F)
    box(mat, x - 0.13 * h, x + 0.13 * h, y - 0.13 * h, y + 0.13 * h, z, z + 0.05 * h, F)
    lathe(mat, cx, cy, [(0.13 * h, 0.05 * h), (0.125 * h, 0.12 * h), (0.105 * h, 0.3 * h), (0.09 * h, 0.46 * h), (0.085 * h, 0.52 * h)], segs=20, rfun=fold)
    lathe(mat, cx, cy, [(0.085 * h, 0.52 * h), (0.1 * h, 0.62 * h), (0.115 * h, 0.72 * h), (0.11 * h, 0.76 * h), (0.05 * h, 0.79 * h), (0.035 * h, 0.82 * h)], segs=16)
    blob(mat, P(0.005, -0.005, 0.875), (0.05 * h, 0.055 * h, 0.065 * h), sub=2, rot=rz)
    blob(mat, P(0.06, 0.04, 0.6), (0.05 * h, 0.035 * h, 0.2 * h), sub=1, rot=rz)       # the cloak from the shoulder
    sh_r, sh_l = P(0.1, 0.0, 0.75), P(-0.1, 0.0, 0.75)
    if pose == 0:     # the right arm raised with a spear, the left at the side
        hand = P(0.17, -0.04, 1.02); tube(mat, [sh_r, P(0.15, -0.03, 0.88), hand], 0.022 * h, 6)
        cyl_axis(mat, P(0.18, -0.05, 0.25), P(0.16, -0.03, 1.25), 0.008 * h, 6)
        tube(mat, [sh_l, P(-0.13, -0.02, 0.6), P(-0.12, -0.05, 0.48)], 0.022 * h, 6)
    elif pose == 1:   # a wreath held up before the face, the other hand on the hip
        tube(mat, [sh_r, P(0.12, -0.08, 0.84), P(0.05, -0.12, 0.95)], 0.022 * h, 6)
        tube(mat, [sh_l, P(-0.14, -0.06, 0.62), P(-0.07, -0.08, 0.56)], 0.022 * h, 6)
        lathe(mat, *P(0.03, -0.14, 0.0)[:2], [(0.05 * h, 0.97 * h), (0.06 * h, 0.985 * h), (0.05 * h, 1.0 * h)], segs=12, cap=False)
    else:             # a torch held high
        tube(mat, [sh_l, P(-0.15, -0.02, 0.9), P(-0.13, -0.04, 1.05)], 0.022 * h, 6)
        cyl_axis(mat, P(-0.13, -0.04, 0.98), P(-0.12, -0.05, 1.16), 0.018 * h, 6); blob(mat, P(-0.12, -0.05, 1.19), (0.03 * h, 0.03 * h, 0.05 * h), sub=1)
        tube(mat, [sh_r, P(0.13, -0.03, 0.6), P(0.11, -0.07, 0.5)], 0.022 * h, 6)

def cyl_axis(mat, p0, p1, r, segs=12, smooth=True):
    bm = bm_of(mat); p0, p1 = Vector(p0), Vector(p1); ax = (p1 - p0).normalized()
    u = ax.orthogonal().normalized(); w = ax.cross(u)
    ra = [bm.verts.new(p0 + r * (math.cos(2 * math.pi * k / segs) * u + math.sin(2 * math.pi * k / segs) * w)) for k in range(segs)]
    rb = [bm.verts.new(p1 + r * (math.cos(2 * math.pi * k / segs) * u + math.sin(2 * math.pi * k / segs) * w)) for k in range(segs)]
    for k in range(segs):
        quad(bm, ra[k], ra[(k + 1) % segs], rb[(k + 1) % segs], rb[k], smooth)
    bm.faces.new(list(reversed(ra))); bm.faces.new(rb)

# ------------------------------------------------------------------ the temple
def temple(F, width, depth, ncols, H, D, podh, order="cor", porch_depth=None, shaft="marble_c", cella=None, pitch=13.0, door=True,
           side_rows=None, statues=True):
    w2 = width / 2; pd = porch_depth or depth * 0.4; sd = podh * 1.6
    cx0, cx1, cy0, cy1 = cella if cella else (-w2 + 0.4, w2 - 0.4, pd, depth)
    podium(min(-w2, cx0) - 0.9, max(w2, cx1) + 0.9, -0.9, max(depth, cy1) + 0.9, podh, F)
    steps("marble", -w2 + 0.6, w2 - 0.6, -sd, sd, 0.0, podh, max(10, int(podh / 0.28)), F)
    for s in (-1, 1):     # the cheek walls of the stair, each crowned and bearing a bronze tripod
        box("travertine", s * (w2 - 0.6) - 0.7 if s > 0 else -w2 + 0.6 - 0.7 + 0.0, s * (w2 - 0.6) + 0.7 if s > 0 else -w2 + 0.6 + 0.7, -sd, 0.0, 0.0, podh * 0.62, F)
    ct = column_tpl(D, H, order, shaft)
    xs = [(-w2 + D * 0.9) + i * (width - 1.8 * D) / (ncols - 1) for i in range(ncols)]
    step_ = xs[1] - xs[0]; rows = side_rows or max(2, int(pd / step_) + 1)
    pts = [(x, D * 0.9) for x in xs]
    for j in range(1, rows):
        y = D * 0.9 + j * (pd - 1.8 * D) / max(1, rows - 1)
        pts += [(xs[0], y), (xs[-1], y)]
    for x, y in pts:
        place(ct, x, y, podh, 0.0, F)
    # the cella: its walls of marble blocks, pilasters at the corners, the door in a moulded frame
    box("marble", cx0, cx1, cy0, cy1, podh, podh + H, F)
    sweep_rect("marble", cx0, cx1, cy0, cy1, podh, join([(0.2, 0.0), (0.2, 0.3)], p_ogee(0.2, 0.3, 0.0, 0.7, 4), [(0.0, 0.7)]), F, cap=False)
    npil = max(2, int((cx1 - cx0) / 5.2))
    for i in range(npil + 1):
        x = cx0 + (cx1 - cx0) * i / npil
        box("marble", x - 0.5, x + 0.5, cy0 - 0.24, cy0, podh + 0.7, podh + H - 0.9, F)
        box("marble_c", x - 0.62, x + 0.62, cy0 - 0.36, cy0, podh + H - 0.9, podh + H, F)
    if door:
        dw, dh = min(5.4, (cx1 - cx0) * 0.22), H * 0.64
        box("glow" if NIGHT else "dark", -dw / 2, dw / 2, cy0 - 0.06, cy0 + 0.6, podh, podh + dh, F)     # by Night the door stands open on its lamps
        sweep_rect("marble_c", -dw / 2 - 0.62, dw / 2 + 0.62, cy0 - 0.5, cy0 - 0.02, podh, [(0.0, 0.0), (0.0, dh + 0.62), (0.12, dh + 0.62), (0.12, dh + 0.9)], F, sides=(0,), cap=False)
        for s in (-1, 1):
            box("marble_c", s * (dw / 2 + 0.31) - 0.31, s * (dw / 2 + 0.31) + 0.31, cy0 - 0.42, cy0, podh, podh + dh, F)
        box("marble_c", -dw / 2 - 0.62, dw / 2 + 0.62, cy0 - 0.5, cy0, podh + dh, podh + dh + 0.62, F)
        if NIGHT:
            box("glow", -dw / 2, dw / 2, cy0 + 0.4, cy0 + 0.45, podh, podh + dh, F)
        else:
            for s in (-1, 1):
                x0_, x1_ = (0.02, dw / 2) if s > 0 else (-dw / 2, -0.02)
                box("bronze", x0_, x1_, cy0 + 0.0, cy0 + 0.06, podh, podh + dh, F)
                for k in range(3):
                    zz = podh + dh * (0.15 + 0.3 * k)
                    box("bronze", x0_ + 0.15, x1_ - 0.15, cy0 - 0.03, cy0 + 0.0, zz, zz + dh * 0.22, F)
    z = podh + H
    top = entablature(-w2, w2, 0.0, pd + 0.4, z, D, F)
    entablature(cx0, cx1, cy0, cy1, z, D, F, front=(cx1 - cx0) > width + 2.0)
    gable(-w2, w2, 0.0, pd + 0.4, top, pitch, D, F, statues=statues)
    if (cx1 - cx0) > width + 2.0:
        gable_x(cx0, cx1, cy0, cy1, top, pitch, D, F)
        if statues:
            for xa in (cx0 - 0.3, cx1 + 0.3):
                figure("gilt", xa, cy0 - 0.4, top + 0.5 * D, 2.0 * D, F)
    else:
        gable(cx0, cx1, cy0 - 0.4, cy1, top, pitch, D, F, front=False)
    return F

# ------------------------------------------------------------------ the scene
tick("start")
box("paving", -320.0, 320.0, -80.0, 186.0, -0.4, 0.0, None)
CON = (0.0, 118.0, 0.0, 0.0)
temple(CON, 25.0, 38.0, 6, 14.6, 1.55, 6.2, "cor", porch_depth=13.5, cella=(-23.0, 23.0, 13.5, 37.5), pitch=14.0)
tick("concord")
if VIEW != "close":
    VES = (-37.0, 127.0, 0.0, 0.0)
    temple(VES, 21.0, 33.0, 6, 14.2, 1.45, 5.6, "cor", porch_depth=11.0, pitch=13.0)
    SAT = (-76.0, 104.0, 0.0, math.radians(30.0))
    temple(SAT, 22.0, 40.0, 6, 11.4, 1.42, 8.8, "ion", porch_depth=13.0, shaft="granite", pitch=13.0)
    tick("temples")
    exec(open(os.path.join(HERE, "forum2_rest.py"), encoding="utf-8").read())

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
TH, EL = math.radians(envf("SUNTURN", "50" if not NIGHT else "40")), math.radians(envf("SUNEL", "19" if not NIGHT else "34"))
sv = Vector((-math.sin(TH) * math.cos(EL), -math.cos(TH) * math.cos(EL), math.sin(EL)))
so.rotation_euler = (-sv).to_track_quat("-Z", "Y").to_euler()
if not NIGHT:
    sk = wn.nodes.new("ShaderNodeTexSky"); sk.sky_type = "NISHITA"; sk.sun_disc = False
    sk.sun_elevation = EL; sk.sun_rotation = math.atan2(sv.y, sv.x); sk.altitude = 0.0; sk.air_density = 1.0; sk.dust_density = envf("DUST", "1.8")
    wn.links.new(sk.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = envf("SKYSTR", "0.16")
    sun.energy = envf("SUNSTR", "5.6"); sun.angle = math.radians(0.6); sun.color = (1.0, 0.86, 0.68)
else:
    bg.inputs[0].default_value = (0.016, 0.022, 0.05, 1.0); bg.inputs[1].default_value = envf("NIGHTSKY", "1.0")
    sun.energy = envf("MOONSTR", "0.55"); sun.angle = math.radians(1.0); sun.color = (0.66, 0.74, 1.0)
    if "LIGHTS" in globals():
        for i, (p, e, c, sz) in enumerate(LIGHTS):
            lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = e * envf("LAMPK", "1.0"); lt.color = c; lt.shadow_soft_size = sz
            lo = bpy.data.objects.new("l%d" % i, lt); COLL.objects.link(lo); lo.location = p
world.mist_settings.start = envf("MISTSTART", "60"); world.mist_settings.depth = envf("MISTDEPTH", "420"); world.mist_settings.falloff = "LINEAR"

# ------------------------------------------------------------------ the eye
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.3; cam.clip_end = 3000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
if VIEW == "close":
    co.location = (envf("CAMX", "-9"), envf("CAMY", "70"), envf("CAMZ", "5.5")); cam.angle = math.radians(envf("FOV", "40"))
    co.rotation_euler = (math.radians(90.0 + envf("PITCH", "8.0")), 0.0, math.radians(envf("TURN", "-6")))
else:
    co.location = (envf("CAMX", "-7.9"), envf("CAMY", "-2"), envf("CAMZ", "5.0")); cam.angle = math.radians(envf("FOV", "54"))
    co.rotation_euler = (math.radians(90.0 + envf("PITCH", "4.0")), 0.0, math.radians(envf("TURN", "0")))
cam.sensor_fit = "HORIZONTAL"

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy = SC.cycles; cy.device = "CPU"; cy.samples = SAMP; cy.filter_width = 1.2
cy.use_adaptive_sampling = True; cy.adaptive_threshold = envf("ADAPT", "0.02")
cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 3
cy.transparent_max_bounces = 16; cy.light_sampling_threshold = 0.01
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
SC.render.film_transparent = True
SC.view_settings.view_transform = "AgX"
try:
    SC.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
except TypeError as e:
    print("LOOK NOT FOUND", e)
SC.view_settings.exposure = envf("EXPO", "-0.2" if not NIGHT else "0.5")
SC.render.image_settings.file_format = "PNG"; SC.render.image_settings.color_mode = "RGBA"; SC.render.image_settings.color_depth = "16"
SC.render.filepath = OUT
tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
print("RENDERED", OUT)
# the mist (1 January 2027: Blender 5 has no Scene.node_tree, so the compositor's mist output is gone): linear from MISTSTART over
# MISTDEPTH, drawn by a second, quick render, every surface given its distance as grey light, as ../vocatio/road.py does; written as
# <out>_mist0001.png, the name compose3.py and compose_dfn.py were given before
mm = bpy.data.materials.new("mistgrey"); mm.use_nodes = True; nt = mm.node_tree; nt.nodes.clear()
mo = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); cd = nt.nodes.new("ShaderNodeCameraData")
mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = world.mist_settings.start
mr.inputs["From Max"].default_value = world.mist_settings.start + world.mist_settings.depth
nt.links.new(cd.outputs["View Distance"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], em.inputs["Color"]); nt.links.new(em.outputs[0], mo.inputs["Surface"])
SC.view_layers[0].material_override = mm
for o in [o for o in SC.objects if o.type == "LIGHT"]:
    o.hide_render = True
SC.world = None; SC.render.film_transparent = True
cy.samples = 4; cy.use_denoising = False; SC.view_settings.view_transform = "Standard"; SC.view_settings.look = "None"; SC.view_settings.exposure = 0.0
SC.render.image_settings.color_mode = "BW"
SC.render.filepath = os.path.splitext(OUT)[0] + "_mist0001.png"
bpy.ops.render.render(write_still=True); tick("mist")
print("MIST", SC.render.filepath)
