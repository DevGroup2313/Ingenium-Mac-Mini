"""Ephesus, made anew: the Library of Celsus at the foot of Curetes Street, for the head of Lector (Blender 4.5, Cycles), 30 December 2026.

Her words of the first making: "Also the city landscape looks bad and not up to standards at all." So, in this second making: the eye
comes down the street to some 86 m from the Library, so its front is the picture's subject; every statue (the four virtues in their
niches, those on their bases along the street) is the scanned statue of a robed figure holding a book, in marble, and the drawn
figures of the first making are gone; people stand only where they are far enough to read as people; the street gains the Temple of
Hadrian on its right (its arch over the middle columns) and the Octagon on its left by the square; cypresses and pines stand behind
the colonnades; the hillside's houses are roofed in tile over a stone footing; by Night the Library is lit from below by lamps at its
steps, its windows only faintly lit, torches along the colonnades.

The next head of her list after Mentes (proposed with it: "Lector (Ephesus: the Library of Celsus)"), shown to her first as a preview.
Made to the standard of the Forum's second making (forum2.py, whose kit this reads), seen as the classic view down Curetes Street:
  - the Library's east front (about 21 m wide and 17 m high, Strocka): nine steps the width of the building; on the lower storey four
    pairs of columns on pedestals, each pair an aedicula framing a niche with a statue of a virtue (Sophia, Episteme, Ennoia, Arete),
    three doors between them, the middle one the greatest; on the upper storey the aediculae moved by one column axis (Kunsthistorisches
    Museum, Vienna), so a single column stands at each end and three aediculae stand over the doors, each framing a great window, the
    middle one under a pointed pediment and the two beside it under segmental pediments (Strocka);
  - Curetes Street running down to it, paved in marble, a colonnade on each side with its shops, statues on their bases, people;
  - the Gate of Mazaeus and Mithridates on the square's right, at right angles to the Library; the houses of the hillside on the left
    climbing among cypresses and pines; the lower city and the hills beyond, in the haze.
A reconstruction: sizes approximate, the street drawn straight and shorter than it runs; the lower columns (Composite) drawn with the
kit's Corinthian capitals. The sky is left clear (film transparent) and a mist pass is written beside the picture; compose2.py (Day)
and compose3.py (Night, MOONDISK) set the real photographed sky behind it.
    blender -b -P ephesus.py -- <out.png> <width> <height> <samples> <day|night>"""
import bpy, bmesh, math, os, random, sys, time
from mathutils import Vector, Matrix

FORUM = "/home/user/tools/forum"
os.environ.setdefault("DOORGLOW", "0.5")      # lamplight through a doorway: warm and low, not a white panel
os.environ.setdefault("WINGLOW", "0.05")     # the Library's great windows by Night: a faint warmth, not lit panels
_src = open(os.path.join(FORUM, "forum2.py"), encoding="utf-8").read()
_kit = _src[:_src.index("# ------------------------------------------------------------------ the scene")]
_kit = _kit.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % FORUM)
exec(compile(_kit, os.path.join(FORUM, "forum2.py"), "exec"))
_rest = open(os.path.join(FORUM, "forum2_rest.py"), encoding="utf-8").read()
exec(compile(_rest[_rest.index("def card(bm, uvl, shl"):_rest.index("OLIVE = coll_of(")], os.path.join(FORUM, "forum2_rest.py"), "exec"))
SKIES = "/home/user/tools/assets/skies"
DAYSKY = os.environ.get("DAYSKY", "/tmp/claude-0/-home-user/849da2ad-4522-5e13-8c2d-2920338262e7/scratchpad/sky_src/kloofendal_48d_partly_cloudy_puresky.jpg")
R = random.Random(41)
LIGHTS = []
tick("kit")

# ------------------------------------------------------------------ Ephesus's own materials
stone("stucco", "clay_plaster", 2.8, (1.0, 0.97, 0.92), rough=0.9, nor=0.4, sat=0.3, val=1.22, course=None, foot=2.4, bevel=0.06, grime=0.55)
stone("stucco2", "clay_plaster", 2.6, (1.0, 0.93, 0.84), rough=0.9, nor=0.4, sat=0.45, val=1.12, course=None, foot=2.4, bevel=0.06, grime=0.55)
stone("ashlar", "large_sandstone_blocks", 2.6, (0.93, 0.87, 0.78), rough=0.82, nor=0.55, sat=0.55, val=0.98, course=(1.8, 0.7, 0.008), foot=1.5, grime=0.8)
stone("pavonazzetto", "marble_01", 1.3, (0.96, 0.86, 0.86), rough=0.38, nor=0.2, sat=0.8, val=0.95, course=None, foot=None, bevel=0.01, grime=0.6)
M["window"] = L.mat_flat("window", (0.035, 0.03, 0.025), rough=0.9)
M["winglow"] = L.mat_flat("winglow", (0.9, 0.62, 0.32), rough=0.9, emit=((1.0, 0.56, 0.22), envf("WINGLOW", "0.8") if NIGHT else 0.0))
M["door"] = L.mat_flat("door", (0.34, 0.21, 0.10), rough=0.4, metal=0.9)
M["awning"] = L.mat_flat("awning", (0.62, 0.40, 0.29), rough=0.9)
for i, col in enumerate(((0.36, 0.25, 0.17), (0.24, 0.23, 0.28), (0.50, 0.43, 0.31), (0.30, 0.30, 0.23), (0.40, 0.19, 0.14))):
    M["robe%d" % i] = L.mat_flat("robe%d" % i, col, rough=0.9)
M["skin"] = L.mat_flat("skin", (0.42, 0.28, 0.19), rough=0.7)

def mat_paving2():
    m, nt, out = L.new_mat("paving2"); b = L.principled(nt, out)
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.41; br.squash = 1.0
    br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.018; br.inputs["Mortar Smooth"].default_value = 0.3
    br.inputs["Brick Width"].default_value = 1.9; br.inputs["Row Height"].default_value = 1.1; br.inputs["Bias"].default_value = 0.0
    br.inputs["Color1"].default_value = (0.66, 0.62, 0.56, 1); br.inputs["Color2"].default_value = (0.95, 0.92, 0.86, 1); br.inputs["Mortar"].default_value = (0.22, 0.2, 0.18, 1)
    nt.links.new(L.wpos(nt, 1.0), br.inputs["Vector"])
    d = L.boxtex(nt, f"{PH}/marble_01_diff.jpg", L.wpos(nt, 0.55))
    c = L.mix_rgb(nt, br.outputs["Color"], d.outputs[0], "MULTIPLY", 0.85)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.08; nz.inputs["Detail"].default_value = 6.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"]); var = L.maprange(nt, nz.outputs["Fac"], 0.3, 0.7, 0.8, 1.08)
    vc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(var, vc.inputs[i]) for i in range(3)]
    col = L.mix_rgb(nt, c, vc.outputs[0])
    nt.links.new(col, b.inputs["Base Color"])
    rg = L.maprange(nt, nz.outputs["Fac"], 0.3, 0.7, 0.42, 0.78); nt.links.new(rg, b.inputs["Roughness"]); b.inputs["Specular IOR Level"].default_value = 0.42
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.85; bp.inputs["Distance"].default_value = 0.02; bp.invert = True
    nt.links.new(br.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"]); M["paving"] = m
mat_paving2()

# ------------------------------------------------------------------ the lie of the land
SQ0, SQ1 = 92.0, 118.0          # the square before the Library (y)
GRADE = 0.07                    # Curetes Street falls toward the square
def street_z(y):
    return GRADE * max(0.0, SQ0 - y)

def hill_z(x, y):
    """the hillside on the left (Bülbüldağ) rising away from the street; the lower city beyond the Library falling gently"""
    z = street_z(min(y, SQ0))
    if x < -14.0:
        z += 0.16 * (-x - 14.0) + 0.00035 * (-x - 14.0) ** 2
    if x > 16.0 and y < SQ0:
        z += 0.10 * (x - 16.0)
    if y > SQ1 + 10.0:
        z -= 0.03 * (y - SQ1 - 10.0)
    return z

def ground_mesh(x0, x1, y0, y1, nx, ny, mat, fn):
    bm = bm_of(mat); vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny
            row.append(bm.verts.new((x, y, fn(x, y))))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))

# the street and the square, paved in marble slabs
ground_mesh(-10.0, 10.0, -6.0, SQ0, 4, 40, "paving", lambda x, y: street_z(y))
ground_mesh(-26.0, 34.0, SQ0, SQ1 + 14.0, 12, 8, "paving", lambda x, y: 0.0)
# the land round about: the hillside, the slopes, the lower city's ground
ground_mesh(-420.0, -10.0, -40.0, 700.0, 60, 90, "ground", lambda x, y: hill_z(x, y) - 0.05)
ground_mesh(10.0, 420.0, -40.0, SQ0, 50, 30, "ground", lambda x, y: hill_z(x, y) - 0.05)
ground_mesh(-10.0, 420.0, SQ1 + 14.0, 700.0, 50, 60, "ground", lambda x, y: hill_z(x, y) - 0.05)
ground_mesh(34.0, 420.0, SQ0, SQ1 + 14.0, 30, 6, "ground", lambda x, y: -0.05)

# the far hills beyond the plain, in the haze
def far_hills():
    bm = bm_of("ground"); n = 90; rows = []
    for j, yy in enumerate((2400.0, 3000.0, 3800.0)):
        row = []
        for i in range(n + 1):
            x = -5200.0 + 10400.0 * i / n
            h = 130.0 + 90.0 * math.sin(x / 700.0 + j) + 60.0 * math.sin(x / 260.0 + 2 * j) + 40.0 * R.random()
            row.append(bm.verts.new((x, yy, (h if j else h * 0.6) - 60.0)))
        rows.append(row)
    base = [bm.verts.new((-5200.0 + 10400.0 * i / n, 2000.0, -60.0)) for i in range(n + 1)]
    rows.insert(0, base)
    for j in range(len(rows) - 1):
        for i in range(n):
            bm.faces.new((rows[j][i], rows[j][i + 1], rows[j + 1][i + 1], rows[j + 1][i]))
far_hills()

# ------------------------------------------------------------------ shapes Ephesus adds
def window(mat_open, F, x, y, z, w, h, frame="marble", depth=0.5, lit=False):
    box(("winglow" if lit else mat_open), x - w / 2, x + w / 2, y - 0.06, y + depth, z, z + h, F)
    box(frame, x - w / 2 - 0.16, x + w / 2 + 0.16, y - 0.14, y + 0.05, z + h, z + h + 0.26, F)
    box(frame, x - w / 2 - 0.1, x + w / 2 + 0.1, y - 0.1, y + 0.05, z - 0.14, z, F)

def person(x, y, z):
    ht = R.uniform(1.58, 1.80); col = "robe%d" % R.randrange(5)
    lathe(col, x, y, [(0.26, 0.0), (0.24, ht * 0.45), (0.2, ht * 0.75), (0.16, ht * 0.82), (0.08, ht * 0.84)], segs=10, z0=z)
    blob("skin" if R.random() < 0.5 else col, (x, y, z + ht * 0.9), (0.11, 0.11, 0.13), sub=1)

def pedestal(x0, x1, y0, y1, z0, h, F, mat="marble"):
    """a pedestal: a moulded base, its die, a moulded crown"""
    sweep_rect("marble_d", x0, x1, y0, y1, z0, [(0.12, 0.0), (0.12, 0.12), (0.06, 0.18)] + p_ogee(0.06, 0.18, 0.0, 0.34, 3) + [(0.0, 0.34)], F, cap=False)
    box(mat, x0, x1, y0, y1, z0 + 0.3, z0 + h - 0.3, F)
    sweep_rect("marble_d", x0, x1, y0, y1, z0 + h - 0.32, [(0.0, 0.0)] + p_ogee(0.0, 0.0, 0.1, 0.16, 3) + [(0.14, 0.2), (0.14, 0.32), (0.0, 0.32)], F)

def door_frame(F, x, z0, w, h, y=0.0, mat="marble_d", hood=True):
    """a doorway: the opening, its moulded frame standing out, a cornice over it on brackets"""
    box("door", x - w / 2, x + w / 2, y - 0.04, y + 0.6, z0, z0 + h, F)
    if True:          # the bronze leaves' panels and their studs (closed by Night too: the lamps at the steps light them)
        for c in range(2):
            for r in range(4):
                px0 = x - w / 2 + w * (c / 2) + 0.12; px1 = x - w / 2 + w * ((c + 1) / 2) - 0.12
                pz0 = z0 + 0.25 + (h - 0.5) * r / 4 + 0.08; pz1 = z0 + 0.25 + (h - 0.5) * (r + 1) / 4 - 0.08
                box("door", px0, px1, y - 0.09, y - 0.04, pz0, pz1, F)
        box("bronze", x - 0.03, x + 0.03, y - 0.1, y - 0.04, z0, z0 + h, F)
    t = 0.32
    for (a, b) in ((x - w / 2 - t, x - w / 2), (x + w / 2, x + w / 2 + t)):
        box(mat, a, b, y - 0.18, y + 0.02, z0, z0 + h, F)
    box(mat, x - w / 2 - t, x + w / 2 + t, y - 0.18, y + 0.02, z0 + h, z0 + h + t, F)
    if hood:
        box("marble_d", x - w / 2 - t - 0.25, x + w / 2 + t + 0.25, y - 0.55, y + 0.02, z0 + h + t + 0.45, z0 + h + t + 0.62, F)
        box("marble", x - w / 2 - t - 0.1, x + w / 2 + t + 0.1, y - 0.3, y + 0.02, z0 + h + t, z0 + h + t + 0.45, F)
        for sx in (-1, 1):
            box("marble_c", x + sx * (w / 2 + t + 0.05) - 0.12, x + sx * (w / 2 + t + 0.05) + 0.12, y - 0.5, y, z0 + h - 0.2, z0 + h + t + 0.45, F)

def seg_pediment(x0, x1, zc, rise, y0, D, F, depth=1.2):
    """a segmental pediment: the cornice's profile swept round an arc from x0 to x1 rising by rise, its tympanum filled behind it"""
    w = (x1 - x0) / 2.0; xm = (x0 + x1) / 2.0
    Rr = (w * w + rise * rise) / (2.0 * rise); zc0 = zc + rise - Rr
    a0 = math.asin(min(1.0, w / Rr)); n = 28
    prof = [(0.0, 0.0), (0.6 * D, 0.0), (0.6 * D, 0.22 * D), (0.65 * D, 0.22 * D)] + [(0.65 * D + 0.16 * D * (3 * t * t - 2 * t ** 3), 0.22 * D + 0.22 * D * t) for t in (0.25, 0.5, 0.75, 1.0)]
    bm = bm_of("marble")
    rows = []
    for k in range(n + 1):
        a = -a0 + 2 * a0 * k / n
        nx, nz = math.sin(a), math.cos(a)
        rows.append([bm.verts.new(xf((xm + (Rr + up) * nx, y0 - o, zc0 + (Rr + up) * nz), F)) for o, up in prof])
    for k in range(n):
        for i in range(len(prof) - 1):
            quad(bm, rows[k][i], rows[k + 1][i], rows[k + 1][i + 1], rows[k][i + 1])
    # the tympanum: the segment under the arc, set back
    tb = bm_of("marble")
    pts = [(xm + Rr * math.sin(-a0 + 2 * a0 * k / n), zc0 + Rr * math.cos(-a0 + 2 * a0 * k / n)) for k in range(n + 1)]
    prism_y("marble", [(x0, zc)] + pts[1:-1] + [(x1, zc)], y0 + 0.05, y0 + depth, F)

def tri_pediment(x0, x1, zc, hh, y0, D, F, depth=1.2):
    """a pointed pediment: its tympanum, its raking cornice up each slope"""
    xm = (x0 + x1) / 2.0
    prism_y("marble", [(x0, zc), (x1, zc), (xm, zc + hh)], y0 + 0.05, y0 + depth, F)
    raking(x0, x1, xm, zc, hh, y0, D, F)

# ------------------------------------------------------------------ the scanned statue (a robed figure holding a book), set on its feet
_ZMIN = {}
def scan(mat, x, y, z, h, rot=0.0, F=None):
    c = figure_src(mat)
    if not c:
        return
    if mat not in _ZMIN:
        zs = []
        for o in c.objects:
            for b in o.bound_box:
                zs.append(o.location.z + o.scale.z * b[2])
        _ZMIN[mat] = min(zs) if zs else 0.0
    place(c, x, y, z - _ZMIN[mat] * h, rot, F, s=h)

# ------------------------------------------------------------------ the Library of Celsus
XL, YL = 6.2, SQ1 - 2.0          # the middle of its front, on the square
FL = (XL, YL, 0.0, 0.0)
def celsus(F):
    W = 10.5
    # the building behind its front: the hall's walls and a low roof behind the attic
    box("marble", -W, W, 0.0, 12.0, 0.0, 16.4, F)
    prism_x("tile", [(0.6, 16.4), (11.6, 16.4), (6.1, 18.6)], -W + 0.4, W - 0.4, F)
    # nine steps the width of the building, the platform above them
    zf = 1.8
    steps("marble", -W - 0.6, W + 0.6, -6.4, 3.8, 0.0, zf, 9, F)
    box("marble", -W - 0.6, W + 0.6, -2.6, 0.2, 0.0, zf, F)
    # the lower storey: four aediculae of paired columns on pedestals, a niche and its virtue in each, three doors between them
    D1, H1, P1 = 0.6, 5.4, 1.5
    zc1 = zf + P1; ztop1 = zc1 + H1
    col1 = column_tpl(D1, H1, "cor", "marble_c")
    col1b = column_tpl(D1, H1, "cor", "pavonazzetto")
    AX = (-9.2, -3.3, 3.3, 9.2); OFF = 0.82
    xs_cols = []
    for k, xc in enumerate(AX):
        pedestal(xc - 1.25, xc + 1.25, -2.15, 0.0, zf, P1, F)
        for s in (-1, 1):
            place(col1b if (k in (1, 2)) else col1, xc + s * OFF, -1.42, zc1, 0.0, F)
            xs_cols.append(xc + s * OFF)
        # the niche in the wall behind the pair, its statue
        box("dark", xc - 0.5, xc + 0.5, -0.06, 0.02, zc1 + 0.1, zc1 + 3.55, F)
        for sx in (-1, 1):
            box("marble_d", xc + sx * 0.5 - 0.09, xc + sx * 0.5 + 0.09, -0.2, 0.02, zc1 + 0.1, zc1 + 3.55, F)
        sweep_rect("marble_d", xc - 0.62, xc + 0.62, -0.22, 0.0, zc1 + 3.55, [(0.0, 0.0), (0.12, 0.08), (0.12, 0.22), (0.0, 0.3)], F, sides=(0,))
        box("marble_d", xc - 0.42, xc + 0.42, -0.95, -0.1, zc1, zc1 + 0.32, F)
        scan("marble_c", xc, -0.45, zc1 + 0.32, 2.5, 0.0, F)
        # the entablature breaking forward over the pair
        entablature(xc - 1.25, xc + 1.25, -2.0, -0.2, ztop1, D1, F)
    # the doors in the bays between the aediculae, the middle one the greatest
    door_frame(F, 0.0, zf, 2.5, 5.3)
    for xb in (-6.25, 6.25):
        door_frame(F, xb, zf, 1.75, 4.4)
    # the wall's own entablature, receding between the pairs
    etop1 = entablature(-W, W, -0.3, 0.2, ztop1, D1, F)
    # the upper storey: the same column axes, paired one axis over, a single column at each end; three aediculae over the doors,
    # each framing a great window; a pointed pediment in the middle, a segmental one each side
    D2, H2, P2 = 0.5, 4.2, 0.8
    zp2 = etop1; zc2 = zp2 + P2; ztop2 = zc2 + H2
    col2 = column_tpl(D2, H2, "cor", "marble_c")
    for x in xs_cols:
        pedestal(x - 0.48, x + 0.48, -1.55, -0.1, zp2, P2, F)
        place(col2, x, -1.05, zc2, 0.0, F)
    pairs = ((xs_cols[1], xs_cols[2]), (xs_cols[3], xs_cols[4]), (xs_cols[5], xs_cols[6]))
    for k, (xa, xb) in enumerate(pairs):
        xm = (xa + xb) / 2.0; ww = (xb - xa) - 1.2
        window("winglow" if NIGHT else "window", F, xm, 0.0, zp2 + 0.7, min(2.4, ww), 3.1, frame="marble_d", lit=NIGHT)
        top = entablature(xa - 0.55, xb + 0.55, -1.45, -0.1, ztop2, D2, F)
        if k == 1:
            tri_pediment(xa - 0.75, xb + 0.75, top, 1.55, -1.45, D2, F)
        else:
            seg_pediment(xa - 0.75, xb + 0.75, top, 1.15, -1.45, D2, F)
    for x in (xs_cols[0], xs_cols[7]):
        entablature(x - 0.55, x + 0.55, -1.45, -0.1, ztop2, D2, F)
    entablature(-W, W, -0.25, 0.2, ztop2, D2, F, front=False)
    # the attic's low wall over the cornice, between the pediments
    box("marble", -W, W, -0.1, 0.6, ztop2 + 2.58 * D2, ztop2 + 2.58 * D2 + 0.9, F)
    if NIGHT:
        for xb, zz in ((0.0, zf + 2.5), (-6.25, zf + 2.0), (6.25, zf + 2.0)):
            LIGHTS.append((xf((xb, -1.6, zz), F), 90.0, (1.0, 0.62, 0.3), 0.6))
        # lamps at the foot of the steps, throwing their light up the front
        for xb in (-10.5, -6.2, -1.6, 1.6, 6.2, 10.5):
            LIGHTS.append((xf((xb, -8.2, 0.9), F), 260.0, (1.0, 0.6, 0.27), 0.25))
            cyl_axis("bronze", xf((xb, -8.2, 0.0), F), xf((xb, -8.2, 0.8), F), 0.07); blob("flame", xf((xb, -8.2, 0.92), F), (0.07, 0.07, 0.15), sub=1)
celsus(FL)
tick("library")

# ------------------------------------------------------------------ the Gate of Mazaeus and Mithridates, on the square's right
def gate(F):
    """three arches, the middle one the greatest, between engaged piers; a moulded attic over them for the dedication"""
    w = 15.0; d = 3.0; h = 7.4
    box("marble", -w / 2, w / 2, 0.0, d, 0.0, h, F)
    for x, aw, ah in ((-4.7, 2.6, 4.6), (0.0, 3.6, 5.6), (4.7, 2.6, 4.6)):
        pts = [(x - aw / 2, 0.0), (x + aw / 2, 0.0)] + [(x + aw / 2 * math.cos(a), ah - aw / 2 + aw / 2 * math.sin(a)) for a in [i * math.pi / 12 for i in range(13)]]
        prism_y("dark", pts, -0.02, d + 0.02, F)
        sweep_rect("marble_d", x - aw / 2 - 0.3, x + aw / 2 + 0.3, -0.15, 0.0, ah - aw / 2 - 0.2, [(0.0, 0.0), (0.12, 0.1), (0.12, 0.25), (0.0, 0.3)], F, sides=(0,))
    for x in (-7.0, -2.6, 2.6, 7.0):
        box("marble_c", x - 0.4, x + 0.4, -0.35, 0.0, 0.0, h - 0.6, F)
    sweep_rect("marble", -w / 2, w / 2, -0.4, d, h - 0.6, entab_prof(0.45), F)
    box("marble", -w / 2 + 0.2, w / 2 - 0.2, -0.1, d - 0.2, h + 0.55, h + 2.2, F)
    sweep_rect("marble_d", -w / 2 + 0.2, w / 2 - 0.2, -0.1, d - 0.2, h + 2.2, [(0.0, 0.0), (0.18, 0.12), (0.18, 0.32), (0.0, 0.36)], F)
gate((XL + 19.0, YL - 9.0, 0.0, -math.pi / 2.0))

# ------------------------------------------------------------------ Curetes Street: a colonnade on each side, its shops, statues, people
def portico(side, y0, y1):
    """a run of the street's colonnade on one side (side -1 left, +1 right), stepping down with the street, shops behind"""
    xcol = side * 8.6; xwall = side * 12.8; n = int((y1 - y0) / 3.6)
    zb = street_z(y1)
    D, H = 0.46, 4.6
    ct = column_tpl(D, H, "ion", "marble_c")
    box("marble", min(xcol, xwall) - 0.6, max(xcol, xwall) + 0.6, y0, y1, zb - 0.4, zb + 0.35)
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n
        place(ct, xcol, y, zb + 0.35, 0.0)
    xa, xb = (xcol, xwall) if side < 0 else (xwall, xcol)
    xa, xb = min(xcol, xwall), max(xcol, xwall)
    sweep_rect("marble", xa - 0.25 if side > 0 else xa, xb + 0.25 if side < 0 else xb, y0, y1, zb + 0.35 + H, entab_prof(D))
    top = zb + 0.35 + H + 2.58 * D
    wall_x0, wall_x1 = (xwall - 0.7, xwall) if side < 0 else (xwall, xwall + 0.7)
    box("stucco" if R.random() < 0.5 else "stucco2", wall_x0, wall_x1, y0, y1, zb, top + 1.7)
    m = 0
    for y in [y0 + 1.8 + 3.6 * k for k in range(max(1, int((y1 - y0) / 3.6)))]:
        if R.random() < 0.8:
            box("glow" if (NIGHT and R.random() < 0.22) else "door", wall_x0 - 0.02, wall_x1 + 0.02, y - 0.75, y + 0.75, zb + 0.35, zb + 3.0)
            m += 1
    # the roof: tiles falling back from the colonnade to the wall
    if side < 0:
        prism_y("tile", [(xwall - 0.7, top + 1.0), (xcol + 0.6, top), (xcol + 0.6, top + 0.35), (xwall - 0.7, top + 1.6)], y0, y1)
    else:
        prism_y("tile", [(xcol - 0.6, top), (xwall + 0.7, top + 1.0), (xwall + 0.7, top + 1.6), (xcol - 0.6, top + 0.35)], y0, y1)
    if NIGHT:
        for y in (y0 + 3.0, (y0 + y1) / 2, y1 - 3.0):
            if R.random() < 0.7:
                p = (xcol - side * 0.3, y, zb + 3.2); LIGHTS.append((p, 60.0, (1.0, 0.5, 0.18), 0.2))
                blob("flame", p, (0.07, 0.07, 0.16), sub=1)
    return top

CAMY0 = envf("CAMY", "22")
for side in (-1, 1):
    for y0 in ((66.0, 78.0) if side < 0 else (42.0, 74.0)):
        if y0 < CAMY0 + 4.0:
            continue
        portico(side, y0, min(y0 + (14.0 if side < 0 else (14.0 if y0 < 60 else 14.0)), SQ0 - (0.0 if side < 0 else 4.0)))
tick("porticoes")
# the street's left edge below the colonnade: a low terrace wall of pale ashlar with a moulded coping, the hillside's grass above it
for y0 in range(int(CAMY0) - 6, 66, 6):
    zb = street_z(y0 + 6.0)
    box("ashlar", -9.4, -8.6, float(y0), float(y0) + 6.0, zb - 0.3, zb + 1.5)
    box("marble_d", -9.55, -8.45, float(y0), float(y0) + 6.0, zb + 1.5, zb + 1.68)

# ------------------------------------------------------------------ the Temple of Hadrian, on the street's right, facing it
def hadrian(F):
    """four Corinthian columns, the two in the middle carrying an arch that rises into the pediment (the Syrian arch), the outer two on
    piers; behind, the porch's back wall with its door and the half-moon of its relief over it"""
    D, H = 0.66, 6.4; zb = 0.0
    W = 4.6
    box("marble", -W - 0.4, W + 0.4, -0.6, 6.0, zb - 0.6, zb + 1.1, F)
    steps("marble", -2.4, 2.4, -2.2, 1.6, zb - 0.6, zb + 1.1, 5, F)
    zc = zb + 1.1 + 0.6
    col = column_tpl(D, H, "cor", "marble_c")
    for x in (-W, -1.55, 1.55, W):
        pedestal(x - 0.55, x + 0.55, -0.45, 0.65, zb + 1.1, 0.6, F)
        place(col, x, 0.1, zc, 0.0, F)
    ztop = zc + H
    for xa, xb in ((-W - 0.55, -1.0), (1.0, W + 0.55)):
        entablature(xa, xb, -0.45, 0.65, ztop, D, F)
    # the arch over the middle: its archivolt sweeps up from the entablature's line into the pediment
    rr = 1.55; n = 18
    pts_o = [(rr * 1.42 * math.cos(math.pi * k / n), ztop + 0.2 + rr * 1.42 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    pts_i = [(rr * math.cos(math.pi * k / n), ztop + 0.2 + rr * math.sin(math.pi * k / n)) for k in range(n + 1)]
    prism_y("marble_d", pts_o + list(reversed(pts_i)), -0.45, 0.65, F)
    zt = ztop + 2.58 * D
    tri_pediment(-W - 0.55, W + 0.55, zt, 2.3, -0.45, D, F, depth=1.0)
    # the porch's back wall, its door, and the relief's half-moon over it
    box("marble", -W - 0.4, W + 0.4, 3.6, 4.4, zb + 1.1, zt, F)
    door_frame(F, 0.0, zb + 1.1, 1.9, 3.9, y=3.6)
    prism_y("marble_d", [(1.4 * math.cos(math.pi * k / 12), zb + 5.6 + 1.4 * math.sin(math.pi * k / 12)) for k in range(13)], 3.45, 3.6, F)
    scan("marble_c", 0.0, 3.2, zb + 5.25, 1.1, 0.0, F)
    # its roof behind, in tile
    prism_x("tile", [(-0.4, zt), (6.0, zt), (2.8, zt + 2.0)], -W - 0.5, W + 0.5, F)
    if NIGHT:
        for x in (-2.8, 2.8):
            LIGHTS.append((xf((x, -1.4, zb + 2.6), F), 140.0, (1.0, 0.58, 0.25), 0.2)); blob("flame", xf((x, -1.4, zb + 2.6), F), (0.07, 0.07, 0.15), sub=1)
hadrian((10.4, 66.0, street_z(66.0) - 0.0, -math.pi / 2.0))
# the shops' wall behind it, carried through
box("stucco2", 12.8, 13.5, 56.0, 60.6, street_z(60.6), street_z(56.0) + 8.0)
box("stucco2", 12.8, 13.5, 71.4, 74.0, street_z(74.0), street_z(71.4) + 8.0)

# ------------------------------------------------------------------ the Octagon, on the street's left by the square: a tomb on its podium
def octagon(F):
    box("marble", -3.4, 3.4, -3.4, 3.4, -0.4, 3.4, F)
    sweep_rect("marble_d", -3.5, 3.5, -3.5, 3.5, 3.4, [(0.0, 0.0), (0.18, 0.12), (0.18, 0.3), (0.0, 0.36)], F)
    cx, cy, cz = xf((0.0, 0.0, 0.0), F)
    lathe("marble", cx, cy, [(2.0, 3.76), (2.0, 9.2)], segs=8, smooth=False)
    col = column_tpl(0.42, 4.6, "cor", "marble_c")
    for k in range(8):
        a = math.pi / 8 + 2 * math.pi * k / 8
        place(col, 2.6 * math.cos(a), 2.6 * math.sin(a), 3.76, 0.0, F)
    lathe("marble_d", cx, cy, [(3.05, 8.36), (3.15, 8.5), (3.15, 9.0), (3.3, 9.2), (3.3, 9.45), (2.0, 9.45)], segs=8, smooth=False)
    lathe("marble", cx, cy, [(3.0, 9.45), (2.4, 10.4), (1.7, 11.4), (1.0, 12.4), (0.3, 13.3), (0.0, 13.5)], segs=8, smooth=False)
octagon((-15.5, 96.0, 0.0, 0.3))

# (Ingenium 9.11) Lector's words stand on the left of the picture: there the hillside keeps no tree nearer than 360 m, so the words stand
# on the sky and the far hill (her words: "The text is ineligible on the Lector page, especially on Day mode")
def behind_words(x, y):
    dx, dy = x - envf("CAMX", "1.5"), y - envf("CAMY", "22")
    if dy <= 1.0: return False
    return dy < 360.0 and 0.5 + (dx / dy) / (2.0 * math.tan(math.radians(envf("FOV", "46")) / 2.0)) < 0.48
# cypresses and pines behind the colonnades, on both sides, and over the square's left
for i in range(70):
    side = -1 if R.random() < 0.55 else 1
    x = side * R.uniform(17.0, 46.0); y = R.uniform(CAMY0 + 12.0, SQ1 + 18.0)
    # none near the eye on the left, where the words stand: that side keeps the sky and the far hillside, calm to read over
    if (side < 0 and y < 84.0) or behind_words(x, y):
        continue
    plant("c" if R.random() < 0.65 else "p", x, y, hill_z(x, y) - 0.3, R.uniform(9.0, 15.0))

# the statues on their bases along the street's edges, and at the square
def statue_base(x, y, h=2.4, mat="marble_c"):
    z = street_z(y) if y < SQ0 else 0.0
    pedestal(x - 0.65, x + 0.65, y - 0.65, y + 0.65, z, 1.8, None)
    scan(mat, x, y, z + 1.8, h, (0.95 if x < 0 else -0.95) + R.uniform(-0.2, 0.2), None)
for y, x in ((52.0, 7.2), (76.0, 7.2), (70.0, -7.2), (84.0, -7.3), (88.0, 7.3), (97.0, -12.0), (99.0, 22.0)):
    if y > CAMY0 + 20.0:
        statue_base(x, y, R.uniform(2.1, 2.4), "marble_c")

# people: draped figures (the form of a real scanned draped statue, in the colours of their clothes), down the street, on the
# square and on the Library's steps; none near the eye
def walker(x, y, z):
    scan("robe%d" % R.randrange(5), x, y, z, R.uniform(1.62, 1.8), R.uniform(-3.1, 3.1), None)
for i in range(16):
    y = R.uniform(max(82.0, CAMY0 + 52.0), SQ1 - 8.0); x = R.uniform(-6.0, 6.0) if y < SQ0 else R.uniform(-14.0, 20.0)
    walker(x, y, street_z(y) if y < SQ0 else 0.0)
for i in range(7):
    k = R.randrange(9); yy = -6.4 + 3.8 * (k + 0.5) / 9.0
    walker(XL + R.uniform(-8.5, 8.5), YL + yy, 1.8 * (k + 1) / 9.0)
if NIGHT:
    for x, y in ((-12.0, SQ0 + 4.0), (22.0, SQ0 + 4.0), (XL - 12.5, YL - 5.0), (XL + 12.5, YL - 5.0)):
        LIGHTS.append(((x, y, 3.0), 90.0, (1.0, 0.5, 0.18), 0.25)); blob("flame", (x, y, 3.0), (0.08, 0.08, 0.18), sub=1)
        cyl_axis("bronze", (x, y, 0.0), (x, y, 2.9), 0.06)

# ------------------------------------------------------------------ the hillside's houses on the left, the lower city's roofs beyond
def house(x, y, w, d, h, rot):
    z0 = hill_z(x, y); F = (x, y, 0.0, rot); m = "stucco" if R.random() < 0.6 else "stucco2"
    box("ashlar", -w / 2 - 0.08, w / 2 + 0.08, -d / 2 - 0.08, d / 2 + 0.08, z0 - 3.0, z0 + 1.0, F)
    box(m, -w / 2, w / 2, -d / 2, d / 2, z0 + 1.0, z0 + h, F)
    box("marble_d", -w / 2 - 0.12, w / 2 + 0.12, -d / 2 - 0.12, d / 2 + 0.12, z0 + h - 0.05, z0 + h + 0.18, F)
    prism_x("tile", [(-d / 2 - 0.45, z0 + h + 0.18), (d / 2 + 0.45, z0 + h + 0.18), (0.0, z0 + h + 0.18 + d * 0.27)], -w / 2 - 0.45, w / 2 + 0.45, F)
    floors = max(1, int(h / 3.4))
    for f in range(floors):
        zz = z0 + 0.9 + f * 3.4
        nwin = max(1, int(w / 3.2))
        for i in range(nwin):
            if R.random() < 0.8:
                window("window", F, -w / 2 + w * (i + 0.5) / nwin, -d / 2, zz, 0.8, 1.4, frame=m, depth=0.3, lit=NIGHT and R.random() < 0.22)
# the terraces climbing the hill on the left
for i in range(260):
    x = R.uniform(-300.0, -18.0); y = R.uniform(-20.0, 480.0)
    if (y > SQ0 - 6.0 and x > -40.0) or (y < 170.0 and x > -1.1 * y - 40.0) or y < 90.0:
        continue
    house(x, y, R.uniform(7.0, 14.0), R.uniform(6.0, 11.0), R.uniform(4.5, 8.5), R.uniform(-0.12, 0.12))
# the lower city beyond the Library, roofs falling toward the plain
for i in range(160):
    x = R.uniform(-140.0, 260.0); y = R.uniform(SQ1 + 22.0, 620.0)
    house(x, y, R.uniform(7.0, 15.0), R.uniform(6.0, 12.0), R.uniform(4.0, 8.0), R.uniform(-0.15, 0.15))
# buildings on the street's right above the colonnade, and toward the agora
for i in range(50):
    x = R.uniform(18.0, 160.0); y = R.uniform(30.0, SQ0 - 8.0)
    house(x, y, R.uniform(8.0, 16.0), R.uniform(7.0, 12.0), R.uniform(5.0, 9.0), R.uniform(-0.1, 0.1))
tick("houses")

# cypresses and pines on the hillside and over the lower city
for i in range(220):
    x = R.uniform(-320.0, -16.0); y = R.uniform(-10.0, 560.0)
    if (y > SQ0 - 6.0 and x > -40.0) or y < 140.0 or behind_words(x, y):
        continue
    plant("c" if R.random() < 0.6 else "p", x, y, hill_z(x, y) - 0.3, R.uniform(11.0, 17.0))
for i in range(40):
    x = R.uniform(-120.0, 260.0); y = R.uniform(SQ1 + 30.0, 600.0)
    plant("c" if R.random() < 0.5 else "p", x, y, hill_z(x, y) - 0.3, R.uniform(10.0, 16.0))
for i in range(30):
    x = R.uniform(18.0, 200.0); y = R.uniform(60.0, SQ0 - 10.0)
    plant("c" if R.random() < 0.5 else "p", x, y, hill_z(x, y) - 0.3, R.uniform(10.0, 16.0))
for i in range(420):
    x = R.uniform(-320.0, -16.0); y = R.uniform(SQ0 - 10.0, 700.0)
    if (x > -40.0 and y < SQ1 + 14.0) or behind_words(x, y):
        continue
    plant("p" if R.random() < 0.6 else "c", x, y, hill_z(x, y) - 0.3, R.uniform(9.0, 16.0))
for i in range(60):
    x = R.uniform(-60.0, 120.0); y = R.uniform(SQ1 + 18.0, 360.0)
    plant("p" if R.random() < 0.5 else "c", x, y, hill_z(x, y) - 0.3, R.uniform(9.0, 15.0))
tick("plants")

# ------------------------------------------------------------------ the meshes
for mat, bm in BMS.items():
    me = bpy.data.meshes.new(mat); bm.to_mesh(me); bm.free(); me.materials.append(M[mat])
    ob = bpy.data.objects.new(mat, me); COLL.objects.link(ob)
    if mat in ("glow", "flame", "winglow"):
        ob.visible_shadow = False
BMS.clear()
tick("meshes")

# ------------------------------------------------------------------ the sky's light: the very photograph composed behind it
def world_photo(path, az, de, strength, night):
    world = bpy.data.worlds.new("world"); SC.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
    wo = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); wn.links.new(bg.outputs[0], wo.inputs[0])
    tc = wn.nodes.new("ShaderNodeTexCoord"); mp = wn.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (math.radians(de), 0.0, -math.radians(az - 90.0))
    wn.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    tx = wn.nodes.new("ShaderNodeTexEnvironment"); tx.image = bpy.data.images.load(path); wn.links.new(mp.outputs[0], tx.inputs["Vector"])
    wn.links.new(tx.outputs["Color"], bg.inputs[0]); bg.inputs[1].default_value = strength
    return world
if not NIGHT:
    world = world_photo(DAYSKY, envf("DAYAZ", "60"), 0.0, envf("SKYSTR", "0.9"), False)
else:
    world = world_photo(os.path.join(SKIES, "solitude_night_mirror.jpg"), envf("NIGHTAZ", "294.3"), envf("NIGHTDE", "29.9"), envf("NIGHTSKY", "0.22"), True)
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH, EL = math.radians(envf("SUNTURN", "60" if not NIGHT else "-3.0")), math.radians(envf("SUNEL", "29" if not NIGHT else "22.0"))
if not NIGHT:     # the morning sun from behind the eye and to its left, on the Library's east front
    sv = Vector((-math.sin(TH) * math.cos(EL), -math.cos(TH) * math.cos(EL), math.sin(EL)))
    sun.energy = envf("SUNSTR", "5.0"); sun.angle = math.radians(0.6); sun.color = (1.0, 0.88, 0.72)
else:             # the moon: over the Library, where the sky's moon is set
    sv = Vector((math.sin(TH) * math.cos(EL), math.cos(TH) * math.cos(EL), math.sin(EL)))
    sun.energy = envf("MOONSTR", "0.28"); sun.angle = math.radians(0.6); sun.color = (0.70, 0.78, 1.0)
so.rotation_euler = (-sv).to_track_quat("-Z", "Y").to_euler()
for i, (p, e, c, sz) in enumerate(LIGHTS):
    lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = e * envf("LAMPK", "1.0"); lt.color = c; lt.shadow_soft_size = sz
    lo = bpy.data.objects.new("l%d" % i, lt); COLL.objects.link(lo); lo.location = p
world.mist_settings.start = envf("MISTSTART", "140"); world.mist_settings.depth = envf("MISTDEPTH", "1800"); world.mist_settings.falloff = "LINEAR"

# ------------------------------------------------------------------ the eye: up Curetes Street, looking down it to the Library
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.5; cam.clip_end = 14000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
co.location = (envf("CAMX", "1.5"), envf("CAMY", "22"), street_z(envf("CAMY", "22")) + envf("EYE", "1.7")); cam.angle = math.radians(envf("FOV", "46"))
co.rotation_euler = (math.radians(90.0 + envf("PITCH", "1.2")), 0.0, math.radians(envf("TURN", "0")))
cam.sensor_fit = "HORIZONTAL"

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy = SC.cycles; cy.device = "CPU"; cy.samples = SAMP; cy.filter_width = 1.2
cy.use_adaptive_sampling = True; cy.adaptive_threshold = envf("ADAPT", "0.02")
cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 3
cy.transparent_max_bounces = 16; cy.light_sampling_threshold = 0.01
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
SC.render.film_transparent = os.environ.get("SHOWSKY") != "1"
SC.view_settings.view_transform = "AgX"
try:
    SC.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
except TypeError as e:
    print("LOOK NOT FOUND", e)
SC.view_settings.exposure = envf("EXPO", "-0.2" if not NIGHT else "0.4")
SC.render.image_settings.file_format = "PNG"; SC.render.image_settings.color_mode = "RGBA"; SC.render.image_settings.color_depth = "16"
SC.render.filepath = OUT
vl = SC.view_layers[0]; vl.use_pass_mist = True
SC.use_nodes = True; ct = SC.node_tree; ct.nodes.clear()
rl = ct.nodes.new("CompositorNodeRLayers"); comp = ct.nodes.new("CompositorNodeComposite"); ct.links.new(rl.outputs["Image"], comp.inputs[0])
fo = ct.nodes.new("CompositorNodeOutputFile"); fo.base_path = os.path.dirname(os.path.abspath(OUT))
fo.format.file_format = "PNG"; fo.format.color_mode = "BW"; fo.format.color_depth = "16"
fo.file_slots[0].path = os.path.splitext(os.path.basename(OUT))[0] + "_mist"
ct.links.new(rl.outputs["Mist"], fo.inputs[0])
tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
print("RENDERED", OUT)
