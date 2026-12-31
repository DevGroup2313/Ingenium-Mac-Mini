"""Delphi, for the head of Vocatio (Blender 4.5, Cycles), 31 December 2026.

Her words (31 December 2026): "The Vocatio 3D instrument needs to be made gold and it needs its own 3D landscape". Of the places
proposed for the pages still without one, she approved the whole list ("Approve these places"); for Vocatio, the career studio,
Delphi: where people came to ask which path to take. Made to the standard of the Forum's second making (forum2.py, whose kit this
reads) and of Ephesus (ephesus2.py), seen from the Sacred Way below the sanctuary, looking north-west up the slope of Parnassus:
  - the Temple of Apollo (the temple of the fourth century BC): a Doric peripteral temple of 6 by 15 columns on its three steps
    (about 21.6 by 58.2 m at the stylobate; columns about 10.6 m high and 1.8 m across), its east front towards the eye with its
    pediment, its triglyph frieze, its tiled roof; the Altar of the Chians before its east front;
  - the terrace it stands on, held up on the south by the polygonal wall, with the slender Ionic Stoa of the Athenians against it;
  - the Athenian Treasury below on the left, a small Doric building with two columns between its antae;
  - the Sacred Way winding up to the altar, paved, with a few pilgrims by Day;
  - the theatre above and behind the temple, its rows cut into the hill, facing the valley;
  - the Phaedriades, the two great grey cliffs over the sanctuary, the cleft of the Castalian spring between them;
  - the slopes in pines, cypresses and maquis; the valley of the Pleistos falling away on the left in olive groves, the far
    mountains in the haze.
A reconstruction: sizes approximate, the buildings set closer together than they stand. The sky is left clear (film transparent)
and a mist pass is written beside the picture; compose2.py (Day) and compose3.py (Night, MOONDISK) set the real photographed sky.
    blender -b -P delphi.py -- <out.png> <width> <height> <samples> <day|night>"""
import bpy, bmesh, math, os, random, sys, time
from mathutils import Vector, Matrix

FORUM = "/home/user/tools/forum"
os.environ.setdefault("DOORGLOW", "0.5")
_src = open(os.path.join(FORUM, "forum2.py"), encoding="utf-8").read()
_kit = _src[:_src.index("# ------------------------------------------------------------------ the scene")]
_kit = _kit.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % FORUM)
exec(compile(_kit, os.path.join(FORUM, "forum2.py"), "exec"))
_rest = open(os.path.join(FORUM, "forum2_rest.py"), encoding="utf-8").read()
exec(compile(_rest[_rest.index("def card(bm, uvl, shl"):_rest.index("OLIVE = coll_of(")], os.path.join(FORUM, "forum2_rest.py"), "exec"))
OLIVE = coll_of("olive", L.load_model("island_tree_01", ["island_tree_01_LOD1"], HIDE) + L.load_model("island_tree_02", ["island_tree_02_LOD1"], HIDE))
BUSH = coll_of("bush", L.load_model("searsia_burchellii", ["searsia_burchellii_medium_LOD1", "searsia_burchellii_small_LOD1", "searsia_burchellii_large_LOD2"], HIDE))
SKIES = "/home/user/tools/assets/skies"
DAYSKY = os.environ.get("DAYSKY", os.path.join("/home/user/tools/assets/skies", "kloofendal_48d_partly_cloudy_puresky.jpg"))
R = random.Random(53)
LIGHTS = []
tick("kit")

# ------------------------------------------------------------------ Delphi's own materials
stone("lime", "white_sandstone_blocks_02", 2.6, (0.97, 0.95, 0.91), rough=0.72, nor=0.5, sat=0.45, val=1.05, course=(1.7, 0.62, 0.005), foot=2.0, grime=0.7)
stone("lime_c", "marble_01", 1.6, (0.98, 0.96, 0.92), rough=0.52, nor=0.3, sat=0.4, val=1.02, course=None, foot=None, bevel=0.012, grime=0.8)
stone("lime_d", "marble_01", 1.4, (0.80, 0.79, 0.78), rough=0.5, nor=0.3, sat=0.3, val=0.92, course=None, foot=None, bevel=0.01, grime=0.85)
stone("poly", "large_sandstone_blocks", 1.1, (0.92, 0.88, 0.82), rough=0.8, nor=0.75, sat=0.5, val=1.0, course=None, foot=3.0, bevel=0.05, grime=0.9)
stone("chian", "marble_01", 1.2, (0.30, 0.32, 0.38), rough=0.35, nor=0.2, sat=0.3, val=0.6, course=None, foot=None, bevel=0.01, grime=0.6)
stone("cliff", "rock_face_03", 7.0, (0.83, 0.80, 0.76), rough=0.92, nor=1.7, sat=0.35, val=1.0, course=None, foot=None, bevel=0.0, grime=0.55)
stone("scree", "dry_ground_rocks", 7.0, (0.93, 0.89, 0.81), rough=0.95, nor=0.9, sat=0.6, val=0.97, course=None, foot=None, bevel=0.0, grime=0.3)
M["door"] = L.mat_flat("door", (0.34, 0.21, 0.10), rough=0.4, metal=0.9)
for i, col in enumerate(((0.36, 0.25, 0.17), (0.24, 0.23, 0.28), (0.50, 0.43, 0.31), (0.30, 0.30, 0.23), (0.40, 0.19, 0.14))):
    M["robe%d" % i] = L.mat_flat("robe%d" % i, col, rough=0.9)

def mat_slope():
    """the slopes of Parnassus: the photographed grass and rock ground, drier than the Forum's winter green"""
    m, nt, out = L.new_mat("slope"); b = L.principled(nt, out)
    v = L.wpos(nt, 9.0)
    g1 = L.boxtex(nt, f"{PH}/aerial_grass_rock_diff.jpg", v); g2 = L.boxtex(nt, f"{PH}/dry_ground_rocks_diff.jpg", L.wpos(nt, 6.0))
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.025; nz.inputs["Detail"].default_value = 4.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"]); f = L.maprange(nt, nz.outputs["Fac"], 0.40, 0.64, 0.0, 1.0)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(f, mx.inputs[0]); nt.links.new(g1.outputs[0], mx.inputs[6]); nt.links.new(g2.outputs[0], mx.inputs[7])
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.8; hs.inputs["Value"].default_value = 0.95; nt.links.new(mx.outputs[2], hs.inputs["Color"])
    tone = L.mix_rgb(nt, hs.outputs[0], (0.93, 0.95, 0.76, 1.0))
    nt.links.new(tone, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.95
    n = L.boxtex(nt, f"{PH}/aerial_grass_rock_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.8
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"]); M["slope"] = m
mat_slope()

# ------------------------------------------------------------------ the lie of the land
def noise2(x, y, s):
    return (math.sin(x / s * 1.7 + math.sin(y / s * 0.6) * 2.0) * 0.5 + math.sin(y / s * 1.3 + x / s * 0.4) * 0.3
            + math.sin((x + y) / s * 2.9) * 0.2)

def smoothstep(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)

# value noise on a hashed lattice, smoothly joined: shapes that never repeat (sines repeat, and a cliff of sines looks made)
def _hash(i, j):
    n = (i * 374761393 + j * 668265263) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0

def vnoise(x, y):
    i, j = math.floor(x), math.floor(y); fx, fy = x - i, y - j
    fx = fx * fx * (3.0 - 2.0 * fx); fy = fy * fy * (3.0 - 2.0 * fy)
    a, b, c, d = _hash(i, j), _hash(i + 1, j), _hash(i, j + 1), _hash(i + 1, j + 1)
    return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy

def fbm(x, y, octaves=4):
    """about -1 to 1"""
    s, amp, f, norm = 0.0, 1.0, 1.0, 0.0
    for k in range(octaves):
        s += amp * (2.0 * vnoise(x * f + 31.7 * k, y * f - 17.3 * k) - 1.0); norm += amp; amp *= 0.5; f *= 2.07
    return s / norm

def ridged(x, y, octaves=3):
    """0 to 1, near 1 along creases that wander"""
    s, amp, f, norm = 0.0, 1.0, 1.0, 0.0
    for k in range(octaves):
        v = 1.0 - abs(2.0 * vnoise(x * f + 5.3 * k, y * f + 11.9 * k) - 1.0); s += amp * v * v; norm += amp; amp *= 0.55; f *= 2.13
    return s / norm

def base_z(x, y):
    """Parnassus rising to the north (y), a little to the east; steeper under the cliffs; the valley falling away to the south and west"""
    z = 0.14 * y + 0.03 * x
    if y > 90.0:
        z += 0.12 * (y - 90.0)
    if y > 160.0:      # the scree apron rising to the cliffs' foot
        z += 14.0 * smoothstep(160.0, 206.0, y)
    if y < -60.0:
        z -= 0.25 * (-60.0 - y)
    if x < -120.0:
        z -= 0.16 * (-120.0 - x) * smoothstep(-40.0, 80.0, -y + 40.0)
    # ridges and gullies running down the mountainside, stronger away from the sanctuary
    away = smoothstep(60.0, 220.0, math.hypot(x, y - 20.0))
    z += away * (7.0 * noise2(x, y, 48.0) + 3.0 * noise2(x * 1.9, y * 1.4, 17.0) + 5.0 * math.sin(x / 37.0 + 1.5 * math.sin(y / 61.0)))
    return z

TX0, TX1, TY0, TY1 = -50.0, 50.0, -22.0, 27.0       # the temple's terrace, its south edge the polygonal wall
def land_z(x, y):
    z = base_z(x, y)
    # the terrace, flat at 0, eased into the slope on its west, east and north sides (on its south the wall drops)
    wx = smoothstep(TX0 - 14.0, TX0, x) * (1.0 - smoothstep(TX1, TX1 + 14.0, x))
    wy = (1.0 - smoothstep(TY1, TY1 + 10.0, y)) * (1.0 if y >= TY0 else 0.0)
    w = wx * wy
    return z * (1.0 - w)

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
            f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i])); f.smooth = True

# the terrace's paving, the slopes about it, the scree under the cliffs, the valley
ground_mesh(TX0, TX1, TY0, TY1, 20, 10, "paving", lambda x, y: 0.0)
ground_mesh(-700.0, 700.0, TY1, 130.0, 140, 30, "slope", lambda x, y: land_z(x, y) - 0.04)
ground_mesh(-700.0, TX0, TY0, TY1, 80, 10, "slope", lambda x, y: land_z(x, y) - 0.04)
ground_mesh(TX1, 700.0, TY0, TY1, 80, 10, "slope", lambda x, y: land_z(x, y) - 0.04)
ground_mesh(-700.0, 700.0, -900.0, TY0 - 0.5, 140, 90, "slope", lambda x, y: land_z(x, y) - 0.04)
ground_mesh(-700.0, 700.0, 130.0, 250.0, 140, 24, "scree", lambda x, y: land_z(x, y) - 0.04)
tick("land")

# ------------------------------------------------------------------ the Phaedriades: two great cliffs, the Castalian cleft between them

def mat_cliff():
    """the Phaedriades' limestone: the photographed rock face, grey, with ochre and rust stains and dark water streaks running down it
    (noise drawn out up the cliff, so every streak is long and none repeats), darker in its recesses"""
    m, nt, out = L.new_mat("cliffface"); b = L.principled(nt, out)
    v = L.wpos(nt, 7.0)
    d = L.boxtex(nt, f"{PH}/rock_face_03_diff.jpg", v)
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.35; hs.inputs["Value"].default_value = 1.0
    nt.links.new(d.outputs[0], hs.inputs["Color"])
    c = L.mix_rgb(nt, hs.outputs[0], (0.84, 0.81, 0.77, 1.0))
    def streak(sc, off, lo, hi):
        g = nt.nodes.new("ShaderNodeNewGeometry"); vm = nt.nodes.new("ShaderNodeVectorMath"); vm.operation = "MULTIPLY"
        vm.inputs[1].default_value = sc; nt.links.new(g.outputs["Position"], vm.inputs[0])
        va = nt.nodes.new("ShaderNodeVectorMath"); va.operation = "ADD"; va.inputs[1].default_value = off; nt.links.new(vm.outputs[0], va.inputs[0])
        nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 5.0
        nz.inputs["Roughness"].default_value = 0.55; nt.links.new(va.outputs[0], nz.inputs["Vector"])
        return L.maprange(nt, nz.outputs["Fac"], lo, hi, 0.0, 1.0)
    for sc, off, lo, hi, tint in (((0.10, 0.10, 0.007), (3.1, 7.7, 0.0), 0.50, 0.66, (1.0, 0.73, 0.49, 1.0)),      # ochre and rust
                                  ((0.18, 0.18, 0.011), (11.3, 2.9, 5.0), 0.56, 0.71, (0.52, 0.52, 0.54, 1.0))):    # water streaks
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"
        nt.links.new(streak(sc, off, lo, hi), mx.inputs[0]); nt.links.new(c, mx.inputs[6]); mx.inputs[7].default_value = tint; c = mx.outputs[2]
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 3.0; ao.samples = 8
    gr = L.maprange(nt, ao.outputs["AO"], 0.2, 1.0, 0.62, 1.0)
    gc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(gr, gc.inputs[i]) for i in range(3)]
    c = L.mix_rgb(nt, c, gc.outputs[0])
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.92
    n = L.boxtex(nt, f"{PH}/rock_face_03_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 1.6
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"]); M["cliffface"] = m
mat_cliff()

CLIFF_POS = []
def cliff_point(x, t):
    gap = math.exp(-((x - 70.0) / 22.0) ** 2)                 # the cleft: the face falls back between the two cliffs
    # buttresses and bays at no regular spacing, the face as a whole bowed
    butt = 15.0 * fbm(x / 75.0, 0.37, 3) + 5.0 * fbm(x / 19.0, 4.1, 2)
    yb = 206.0 + 26.0 * gap + butt
    # the crest: ragged at every scale, never a repeated tooth
    ztop = (land_z(x, yb) + envf("CLIFFH", "100") + 24.0 * fbm(x / 170.0, 7.7, 3) + 9.0 * fbm(x / 38.0, 2.2, 3) + 3.0 * fbm(x / 8.0, 9.1, 2)
            - 55.0 * gap - 40.0 * smoothstep(250.0, 420.0, x) - 35.0 * smoothstep(-300.0, -700.0, x) - 40.0 * smoothstep(-700.0, -1250.0, x))
    z0 = land_z(x, yb) - 2.0
    z = z0 + (ztop - z0) * t
    # fissures of every depth and spacing, drawn out up the face, and the pillars between them; bedding and ledges across, broken;
    # fine roughness; an overhang under the crest here and there
    crack = ridged(x / 7.0, z / 55.0, 3)
    crack2 = ridged(x / 2.6 + 40.0, z / 18.0, 2)
    cr = 5.0 * crack ** 4 + 1.6 * crack2 ** 4
    ledge = 1.5 * max(0.0, fbm(x / 45.0, z / 4.0, 2)) ** 1.5
    rough = 1.3 * fbm(x / 3.2, z / 3.2, 3)
    over = -3.5 * smoothstep(0.84, 0.97, t) * (0.5 + 0.5 * fbm(x / 20.0, 3.0, 2))
    y = yb + 10.0 * t ** 2.4 + 3.5 * fbm(x / 26.0, z / 22.0, 2) + cr + ledge + rough + over + 30.0 * gap * t
    return Vector((x, y, z))

def cliffs():
    nx, nz = 760, 120; x0, x1 = -1250.0, 420.0
    grid = [[cliff_point(x0 + (x1 - x0) * i / nx, j / nz) for i in range(nx + 1)] for j in range(nz + 1)]
    bm = bm_of("cliffface"); vs = [[bm.verts.new(p) for p in row] for row in grid]
    for j in range(nz):
        for i in range(nx):
            f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i])); f.smooth = True
    # the crest: the mountain's shoulder falling back, ragged
    top = vs[nz]
    back = [bm.verts.new((v.co.x, v.co.y + 70.0 + 12.0 * fbm(v.co.x / 60.0, 5.0, 2), v.co.z + 4.0 + 6.0 * fbm(v.co.x / 45.0, 8.0, 2))) for v in top]
    for i in range(nx):
        bm.faces.new((top[i], top[i + 1], back[i + 1], back[i]))
    for i in range(0, nx, 3):
        CLIFF_POS.append(grid[0][i])
cliffs()
# the scree at the cliffs' foot: boulders fallen from the face, pines among them
for c in CLIFF_POS:
    for k in range(3):
        bx, by = c.x + R.uniform(-4.0, 4.0), c.y - R.uniform(2.0, 30.0)
        s = R.uniform(0.6, 2.6) * (1.0 - (c.y - by) / 40.0)
        blob("cliff", (bx, by, land_z(bx, by) + s * 0.3), (s * R.uniform(0.9, 1.4), s * R.uniform(0.8, 1.2), s * R.uniform(0.5, 0.9)), sub=1, jitter=0.35, smooth=True)
tick("cliffs")

# ------------------------------------------------------------------ the far mountains: Kirphis across the valley, the ranges to the west
def mat_far():
    """the far mountains: maquis and bare rock in broad patches, no near grain (a near texture repeated over a mountain reads as
    camouflage); the haze is laid on afterwards from the mist pass"""
    m, nt, out = L.new_mat("far"); b = L.principled(nt, out)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 6.0; nz.inputs["Roughness"].default_value = 0.6
    nt.links.new(L.wpos(nt, 260.0), nz.inputs["Vector"]); f = L.maprange(nt, nz.outputs["Fac"], 0.38, 0.66, 0.0, 1.0)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(f, mx.inputs[0])
    mx.inputs[6].default_value = (0.11, 0.12, 0.08, 1.0); mx.inputs[7].default_value = (0.36, 0.34, 0.30, 1.0)
    g = L.boxtex(nt, f"{PH}/aerial_rocks_02_diff.jpg", L.wpos(nt, 90.0))
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.4; nt.links.new(g.outputs[0], hs.inputs["Color"])
    gm = L.mix_rgb(nt, hs.outputs[0], (1.0, 1.0, 1.0, 1.0), blend="MIX", fac=0.55)
    c = L.mix_rgb(nt, mx.outputs[2], gm, blend="MULTIPLY", fac=0.6)
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 1.0; M["far"] = m
mat_far()

def far_ranges():
    bm = bm_of("far"); n = 120
    for j, (yy, h0) in enumerate(((-1500.0, 260.0), (-2600.0, 520.0), (-4200.0, 760.0))):
        row_lo, row_hi = [], []
        for i in range(n + 1):
            x = -9000.0 + 12000.0 * i / n
            h = h0 + 140.0 * math.sin(x / 900.0 + j) + 90.0 * math.sin(x / 330.0 + 2.1 * j) + 40.0 * R.random()
            row_lo.append(bm.verts.new((x, yy, -260.0))); row_hi.append(bm.verts.new((x, yy - 120.0, h - 120.0)))
        for i in range(n):
            bm.faces.new((row_lo[i], row_lo[i + 1], row_hi[i + 1], row_hi[i]))
    # to the west, down the valley: the long ridges to the Gulf
    for j, xx in enumerate((-2200.0, -3600.0)):
        lo, hi = [], []
        for i in range(n + 1):
            y = -4000.0 + 5200.0 * i / n
            h = 180.0 + 120.0 * math.sin(y / 700.0 + j) + 60.0 * math.sin(y / 260.0) + 30.0 * R.random()
            lo.append(bm.verts.new((xx, y, -300.0))); hi.append(bm.verts.new((xx - 100.0, y, h - 140.0)))
        for i in range(n):
            bm.faces.new((lo[i], lo[i + 1], hi[i + 1], hi[i]))
far_ranges()
tick("far")

# ------------------------------------------------------------------ the Doric order
def doric_tpl(D, H, mat="lime_c"):
    key = "doric_%s_%.2f_%.2f" % (mat, D, H)
    def build():
        r0 = D / 2; ha = 0.17 * D; he = 0.16 * D; hs = H - ha - he
        # the shaft: no base, twenty flutes meeting at sharp edges, the swell of entasis, narrowing to about four fifths at the top
        prof = [(r0 * (1.0 - 0.21 * t) + 0.012 * D * math.sin(math.pi * t), hs * t) for t in (0.0, 0.08, 0.2, 0.35, 0.5, 0.65, 0.8, 0.92, 1.0)]
        lathe(mat, 0, 0, prof, segs=160, cap=False, rfun=flute_fn(n=20, depth=0.055, fillet=0.0))
        rt = r0 * 0.79
        # the necking: three fine rings; the echinus swelling out to the abacus; the square abacus
        for k in range(3):
            lathe(mat, 0, 0, [(rt * 1.01, hs - 0.06 * D - k * 0.035 * D), (rt * 1.035, hs - 0.05 * D - k * 0.035 * D), (rt * 1.01, hs - 0.04 * D - k * 0.035 * D)], segs=48)
        ech = [(rt * 1.0, hs), (rt * 1.06, hs + 0.02 * D), (rt * 1.18, hs + 0.06 * D), (rt * 1.34, hs + 0.11 * D), (rt * 1.46, hs + 0.15 * D), (rt * 1.5, hs + ha)]
        lathe(mat, 0, 0, ech, segs=64)
        a = 0.62 * D
        box(mat, -a, a, -a, a, hs + ha, hs + ha + he)
    return template(key, build)

def doric_temple(F, W, Dp, nf, ns, H, D, steps_h=1.5, pitch=14.0, cella=True, statues=True, mat="lime"):
    """a Doric peripteral temple, its front at local y0 (facing -y): three steps, the peristyle, the cella, the entablature with its
    triglyph frieze, the roof and the pediment; returns the top of the cornice"""
    x0, x1, y0, y1 = -W / 2, W / 2, -Dp / 2, Dp / 2
    for k in range(3):        # the crepidoma, three steps, each set in
        o = (2 - k) * 0.55; zz0 = k * steps_h / 3; zz1 = (k + 1) * steps_h / 3
        box(mat, x0 - o, x1 + o, y0 - o, y1 + o, zz0, zz1, F)
        box("lime_d", x0 - o - 0.02, x1 + o + 0.02, y0 - o - 0.02, y0 - o + 0.02, zz1 - 0.04, zz1, F)
    zb = steps_h
    ct = doric_tpl(D, H)
    inset = 0.62 * D + 0.25
    xs = [x0 + inset + (W - 2 * inset) * i / (nf - 1) for i in range(nf)]
    ys = [y0 + inset + (Dp - 2 * inset) * j / (ns - 1) for j in range(ns)]
    posts = set()
    for x in xs:
        posts.add((x, ys[0])); posts.add((x, ys[-1]))
    for y in ys:
        posts.add((xs[0], y)); posts.add((xs[-1], y))
    for (x, y) in posts:
        place(ct, x, y, zb, 0.0, F)
    if cella:                  # the cella, its porch with two columns between the antae, its great door
        cx0, cx1 = xs[1] - 0.4, xs[-2] + 0.4; cy0, cy1 = ys[2] - 0.6, ys[-3] + 0.6
        box(mat, cx0, cx0 + 1.1, cy0, cy1, zb, zb + H, F); box(mat, cx1 - 1.1, cx1, cy0, cy1, zb, zb + H, F)
        box(mat, cx0, cx1, cy1 - 1.1, cy1, zb, zb + H, F)
        wall_y = cy0 + 5.5
        box(mat, cx0, -1.9, wall_y, wall_y + 1.1, zb, zb + H, F); box(mat, 1.9, cx1, wall_y, wall_y + 1.1, zb, zb + H, F)
        box(mat, -1.9, 1.9, wall_y, wall_y + 1.1, zb + 7.2, zb + H, F)
        box("door", -1.85, 1.85, wall_y + 0.5, wall_y + 0.62, zb, zb + 7.2, F)
        for x in (-2.6, 2.6):
            place(doric_tpl(D * 0.86, H), x, cy0 + 0.6, zb, 0.0, F)
    # the entablature: the architrave, its taenia; the frieze of triglyphs and metopes; the cornice
    za = zb + H; ha = 0.78 * D; hf = 0.8 * D; ex0, ex1, ey0, ey1 = xs[0] - 0.62 * D, xs[-1] + 0.62 * D, ys[0] - 0.62 * D, ys[-1] + 0.62 * D
    box(mat, ex0, ex1, ey0, ey1, za, za + ha, F)
    box("lime_c", ex0 - 0.05, ex1 + 0.05, ey0 - 0.05, ey1 + 0.05, za + ha - 0.12, za + ha, F)
    zf = za + ha
    box("lime_d", ex0 + 0.06, ex1 - 0.06, ey0 + 0.06, ey1 - 0.06, zf, zf + hf, F)
    tw = 0.5 * D
    def trig_row(a0, a1, fixed, along):
        n = int(round((a1 - a0) / ((xs[1] - xs[0]) / 2.0)))
        for k in range(n + 1):
            t = a0 + (a1 - a0) * k / n
            for g in range(3):
                g0 = t - tw / 2 + g * tw / 3 + 0.03; g1 = g0 + tw / 3 - 0.06
                if along == "x":
                    box("lime_c", g0, g1, fixed - 0.07, fixed + 0.0, zf + 0.02, zf + hf - 0.06, F)
                else:
                    box("lime_c", fixed, fixed + 0.07, g0, g1, zf + 0.02, zf + hf - 0.06, F)
    trig_row(ex0 + tw / 2, ex1 - tw / 2, ey0, "x"); trig_row(ex0 + tw / 2, ex1 - tw / 2, ey1 + 0.07, "x")
    trig_row(ey0 + tw / 2, ey1 - tw / 2, ex1, "y"); trig_row(ey0 + tw / 2, ey1 - tw / 2, ex0 - 0.07, "y")
    zc = zf + hf
    cor = [(0.0, 0.0), (0.12 * D, 0.0), (0.12 * D, 0.06 * D), (0.42 * D, 0.10 * D), (0.42 * D, 0.30 * D), (0.46 * D, 0.32 * D), (0.46 * D, 0.40 * D), (0.0, 0.40 * D)]
    sweep_rect("lime_c", ex0, ex1, ey0, ey1, zc, cor, F)
    zt = zc + 0.40 * D
    gable(ex0, ex1, ey0, ey1, zt, pitch, D, F, front=True, statues=statues)
    return zt

# ------------------------------------------------------------------ the sanctuary
TEMPLE = (0.0, 2.5, 0.0, math.radians(90.0))       # its long axis east-west, its east front (local y0) facing the eye
doric_temple(TEMPLE, 21.6, 58.2, 6, 15, 10.6, 1.8)
tick("temple")

# the polygonal wall holding up the terrace on the south, its stones fitted without courses, and the Stoa of the Athenians against it
def poly_wall(x0, x1, y, ztop):
    bm = bm_of("poly")
    x = x0
    while x < x1:
        w = R.uniform(0.9, 2.2)
        z = land_z(x + w / 2, y - 1.5) - 0.3
        while z < ztop:
            h = R.uniform(0.6, 1.4); sk = R.uniform(-0.25, 0.25)
            p = [(x + 0.02, z), (x + w - 0.02, z + sk * 0.3), (x + w - 0.04 + sk, min(ztop, z + h)), (x + 0.04 - sk * 0.5, min(ztop, z + h - sk * 0.2))]
            vs0 = [bm.verts.new((px, y - R.uniform(0.0, 0.08), pz)) for px, pz in p]
            vs1 = [bm.verts.new((px, y + 1.4, pz)) for px, pz in p]
            bm.faces.new(vs0[::-1]); bm.faces.new(vs1)
            for k in range(4):
                bm.faces.new((vs0[k], vs0[(k + 1) % 4], vs1[(k + 1) % 4], vs1[k]))
            z += h
        x += w
poly_wall(TX0, TX1, TY0 - 1.4, 0.0)
box("lime", TX0, TX1, TY0 - 1.5, TY0 + 0.4, -0.05, 0.25)
for k in range(7):          # the Stoa of the Athenians: slender Ionic columns of one stone, before the wall
    x = -16.0 + k * 3.4
    place(column_tpl(0.5, 4.6, "ionic", "lime_c"), x, TY0 - 4.6, land_z(x, TY0 - 4.6) + 0.5)
box("lime", -18.0, 6.5, TY0 - 5.6, TY0 - 1.4, land_z(-6.0, TY0 - 5.0) - 0.2, land_z(-6.0, TY0 - 5.0) + 0.5)
box("lime_c", -18.0, 6.5, TY0 - 5.0, TY0 - 1.4, land_z(-6.0, TY0 - 5.0) + 5.1, land_z(-6.0, TY0 - 5.0) + 5.6)

# the Altar of the Chians before the east front: dark stone, a white crown
AX, AY = 40.5, -1.0
box("chian", AX - 2.3, AX + 2.3, AY - 4.3, AY + 4.3, 0.0, 2.2)
box("lime_c", AX - 2.45, AX + 2.45, AY - 4.45, AY + 4.45, 2.2, 2.45)
for k in range(5):
    box("lime", AX - 4.6 + k * 0.42, AX - 2.3, AY - 3.0, AY + 3.0, 0.0, 0.44 * (k + 1))

# the Athenian Treasury below on the left: a small Doric building, two columns between its antae, its pediment
TREAS = (-24.0, -52.0, land_z(-24.0, -52.0) + 0.0, math.radians(75.0))
def treasury(F):
    W, Dp, D, H = 6.6, 9.7, 0.82, 5.0
    for k in range(3):
        o = (2 - k) * 0.35
        box("lime_c", -W / 2 - o, W / 2 + o, -Dp / 2 - o, Dp / 2 + o, -0.6 + k * 0.3, -0.3 + k * 0.3, F)
    box("lime_c", -W / 2, -W / 2 + 0.7, -Dp / 2, Dp / 2, 0.3, 0.3 + H, F); box("lime_c", W / 2 - 0.7, W / 2, -Dp / 2, Dp / 2, 0.3, 0.3 + H, F)
    box("lime_c", -W / 2, W / 2, Dp / 2 - 0.7, Dp / 2, 0.3, 0.3 + H, F); box("lime_c", -W / 2, W / 2, -Dp / 2 + 2.6, -Dp / 2 + 3.2, 0.3, 0.3 + H, F)
    for x in (-1.3, 1.3):
        place(doric_tpl(D, H), x, -Dp / 2 + 0.7, 0.3, 0.0, F)
    zt = 0.3 + H
    box("lime_c", -W / 2 - 0.1, W / 2 + 0.1, -Dp / 2 - 0.1, Dp / 2 + 0.1, zt, zt + 0.7, F)
    box("lime_d", -W / 2, W / 2, -Dp / 2, Dp / 2, zt + 0.7, zt + 1.35, F)
    box("lime_c", -W / 2 - 0.25, W / 2 + 0.25, -Dp / 2 - 0.25, Dp / 2 + 0.25, zt + 1.35, zt + 1.6, F)
    gable(-W / 2 - 0.25, W / 2 + 0.25, -Dp / 2 - 0.25, Dp / 2 + 0.25, zt + 1.6, 14.0, D, F, front=True, statues=False)
treasury(TREAS)

# the Sacred Way: paved, winding up from the eye to the altar
def sacred_way(pts, w):
    bm = bm_of("paving"); prev = None
    for i in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        n = max(2, int(math.hypot(xb - xa, yb - ya) / 2.0))
        for k in range(n + (1 if i == len(pts) - 2 else 0)):
            t = k / n; x = xa + (xb - xa) * t; y = ya + (yb - ya) * t
            dx, dy = xb - xa, yb - ya; ln = math.hypot(dx, dy); nx, ny = -dy / ln * w / 2, dx / ln * w / 2
            a = bm.verts.new((x + nx, y + ny, land_z(x + nx, y + ny) + 0.06)); b = bm.verts.new((x - nx, y - ny, land_z(x - nx, y - ny) + 0.06))
            if prev:
                bm.faces.new((prev[0], prev[1], b, a))
            prev = (a, b)
WAY = [(70.0, -96.0), (55.0, -70.0), (38.0, -52.0), (16.0, -40.0), (-4.0, -32.0), (-30.0, -30.0), (-46.0, -24.0), (-50.0, -12.0)]
sacred_way(WAY, 3.2)
sacred_way([(-50.0, -12.0), (-56.0, 6.0), (-52.0, 30.0)], 3.0)
sacred_way([(38.0, -52.0), (44.0, -34.0), (46.0, -24.0), (44.0, -10.0)], 3.0)
tick("sanctuary")

# ------------------------------------------------------------------ the theatre, its rows cut into the hill above the temple
def theatre(cx, cy, face, r0, rows, rise, tread, span):
    """the rows of seats: arcs of stone round the orchestra, each a step higher, facing 'face' (radians)"""
    zc = land_z(cx, cy) - 1.0
    for k in range(rows):
        r = r0 + k * tread; z = zc + k * rise
        n = int(span * r / 1.2)
        bm = bm_of("lime")
        a0 = face - span / 2
        ring_i, ring_o, top_i, top_o = [], [], [], []
        for i in range(n + 1):
            a = a0 + span * i / n; ca, sa = math.cos(a), math.sin(a)
            ring_i.append(bm.verts.new((cx + r * ca, cy + r * sa, z))); ring_o.append(bm.verts.new((cx + (r + tread) * ca, cy + (r + tread) * sa, z)))
            top_i.append(bm.verts.new((cx + r * ca, cy + r * sa, z + rise))); top_o.append(bm.verts.new((cx + (r + tread) * ca, cy + (r + tread) * sa, z + rise)))
        for i in range(n):
            bm.faces.new((top_i[i], top_i[i + 1], top_o[i + 1], top_o[i]))
            bm.faces.new((ring_i[i], ring_i[i + 1], top_i[i + 1], top_i[i]))
        # the stairways dividing the rows into wedges
        if k % 1 == 0:
            for w in range(7):
                a = a0 + span * (w + 0.5) / 7; ca, sa = math.cos(a), math.sin(a)
                box("lime_d", cx + (r + 0.1) * ca - 0.45, cx + (r + 0.1) * ca + 0.45, cy + (r + 0.1) * sa - 0.45, cy + (r + 0.1) * sa + 0.45, z, z + rise + 0.02)
    # the orchestra, its paved circle; the stage building's foundation before it
    lathe("paving", cx, cy, [(0.0, 0.0), (r0, 0.0), (r0, 0.05), (0.0, 0.05)], segs=64, z0=zc)
    fx, fy = cx - math.cos(face) * (r0 + 2.0), cy - math.sin(face) * (r0 + 2.0)
    box("lime", fx - 9.0, fx + 9.0, fy - 2.0, fy + 2.0, zc - 1.0, zc + 1.6)
TH = (-40.0, 110.0); THFACE = math.radians(-52.0)     # its rows face south-east, over the temple to the valley
theatre(TH[0], TH[1], THFACE + math.pi, 9.5, 30, 0.40, 0.78, math.radians(196.0))
tick("theatre")

# ------------------------------------------------------------------ the trees: pines and cypresses on the slopes, olives in the valley, maquis
PTS = {"olive": [], "bush": []}
# Her words of Vocatio's card (31 December 2026): "the 3D header card's text and colour scheme also looks bad". The words were read
# over dark pines and bushes on the slope, so their halos smeared. So, as at Ephesus for Lector, no near tree, bush or olive stands
# where the words are read (the block of words on the left and the line along the foot); the far groves in the valley stay.
_CAM = Vector((envf("CAMX", "190"), envf("CAMY", "-180"), envf("CAMZ", "20"))); _TG = Vector((envf("TX", "-52"), envf("TY", "44"), envf("TZ", "66")))
_F = (_TG - _CAM).normalized(); _RT = _F.cross(Vector((0.0, 0.0, 1.0))).normalized(); _UP = _RT.cross(_F)
_TH = math.tan(math.radians(envf("FOV", "64")) / 2.0)
def on_screen(x, y, z):
    d = Vector((x, y, z)) - _CAM; zc = d.dot(_F)
    if zc <= 0.0:
        return (-1.0, -1.0)
    return (0.5 + d.dot(_RT) / zc / (2.0 * _TH), 0.5 + d.dot(_UP) / zc / (2.0 * _TH) * RW / RH)
def under_words(x, y, z, h):
    if (Vector((x, y, z)) - _CAM).length > envf("WORDSFAR", "700"):
        return False
    WU, WV, LU, LV = envf("WORDSU", "0.48"), envf("WORDSV", "0.56"), envf("SAYSU", "0.64"), envf("SAYSV", "0.15")
    for f in (0.0, 0.5, 1.0):
        u, v = on_screen(x, y, z + h * f)
        if (0.0 <= u < WU and v < WV) or (0.0 <= u < LU and v < LV):
            return True
    return False
NWORDS = 0
def clear(x, y):
    if TX0 - 6 < x < TX1 + 6 and TY0 - 8 < y < TY1 + 4:
        return False
    if math.hypot(x - TH[0], y - TH[1]) < 36.0:
        return False
    if math.hypot(x - TREAS[0], y - TREAS[1]) < 10.0:
        return False
    for (xa, ya), (xb, yb) in zip(WAY[:-1], WAY[1:]):
        dx, dy = xb - xa, yb - ya; t = max(0.0, min(1.0, ((x - xa) * dx + (y - ya) * dy) / (dx * dx + dy * dy)))
        if math.hypot(x - (xa + t * dx), y - (ya + t * dy)) < 4.5:
            return False
    return True
n = 0
for _ in range(9000):
    x = R.uniform(-900.0, 380.0) if R.random() < 0.55 else R.uniform(-420.0, 380.0); y = R.uniform(-260.0, 190.0)
    if not clear(x, y):
        continue
    z = land_z(x, y)
    if under_words(x, y, z, 15.0):
        NWORDS += 1
        continue
    if y > 30.0 or (x > 60.0 and y > -40.0):          # the slopes above and beside the sanctuary: pines and cypresses
        k = R.random()
        if k < 0.25:
            plant("p", x, y, z - 0.3, R.uniform(10.0, 15.0))
        elif k < 0.45:
            plant("c", x, y, z - 0.3, R.uniform(11.0, 17.0))
        else:
            PTS["bush"].append(((x, y, z - 0.1), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.3, 2.4),) * 3, R.randrange(3)))
    elif y < -40.0 or x < -60.0:                         # the valley's olive groves, in loose rows
        if R.random() < 0.8:
            PTS["olive"].append(((x, y, z - 0.25), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.2, 1.9),) * 3, R.randrange(2)))
        else:
            plant("c", x, y, z - 0.3, R.uniform(10.0, 15.0))
    n += 1
    if n >= int(envf("TREES", "1700")):
        break
for x, y, kind in ((54.0, -16.0, "c"), (58.0, -8.0, "c"), (-58.0, -30.0, "c"), (-62.0, -18.0, "p"), (26.0, 34.0, "c"), (12.0, 36.0, "c")):
    if not under_words(x, y, land_z(x, y), 15.0):
        plant(kind, x, y, land_z(x, y) - 0.3, 15.0)
print("WORDS: %d trees kept away from the words" % NWORDS, flush=True)
for name, src in (("olive", OLIVE), ("bush", BUSH)):
    if PTS[name]:
        L.instancer("inst_" + name, PTS[name], src, COLL, coll_mode=True)
tick("trees %d" % n)

# ------------------------------------------------------------------ people on the Sacred Way and at the altar (by Day)
if not NIGHT:
    for (x, y), m in (((46.0, -62.0), 0), ((44.0, -60.6), 2), ((30.0, -47.0), 1), ((41.0, -40.0), 3), ((36.5, -6.0), 4), ((37.2, 4.0), 0), ((-6.0, -34.5), 2)):
        figure("robe%d" % m, x, y, land_z(x, y) + 0.05, R.uniform(1.62, 1.78))

# ------------------------------------------------------------------ by Night: the fire on the altar, braziers at the temple's steps, torches up the Way
if NIGHT:
    def brazier(x, y, z, big=False):
        lathe("bronze", x, y, [(0.5, 0.0), (0.14, 0.2), (0.11, 1.5), (0.62, 1.8), (0.68, 2.05)], segs=14, z0=z)
        LIGHTS.append(((x, y, z + 2.9), 1800.0 if not big else 3600.0, (1.0, 0.55, 0.2), 0.45))
        for fz, fr, fh in ((2.25, 0.4, 0.34), (2.62, 0.28, 0.42), (3.0, 0.15, 0.38)):
            blob("flame", (x + R.uniform(-0.05, 0.05), y, z + fz), (fr, fr, fh), sub=1, jitter=0.12)
    for fz, fr, fh in ((2.75, 0.9, 0.5), (3.2, 0.62, 0.62), (3.7, 0.3, 0.5)):
        blob("flame", (AX, AY, fz), (fr, fr * 1.6, fh), sub=1, jitter=0.15)
    LIGHTS.append(((AX, AY, 4.4), 6500.0, (1.0, 0.52, 0.18), 1.0))
    for y in (-8.0, 13.0):
        brazier(32.5, y, 0.0)
    for (x, y) in ((50.0, -66.0), (34.0, -49.0), (8.0, -37.0), (-20.0, -31.0)):
        z = land_z(x, y)
        cyl_axis("bronze", (x, y, z), (x, y, z + 2.4), 0.05, segs=8)
        blob("flame", (x, y, z + 2.6), (0.13, 0.13, 0.24), sub=1, jitter=0.1)
        LIGHTS.append(((x, y, z + 2.7), 420.0, (1.0, 0.58, 0.24), 0.2))
    for x in (-12.0, -2.0):
        LIGHTS.append(((x, TY0 - 3.2, land_z(x, TY0 - 3.2) + 4.0), 260.0, (1.0, 0.6, 0.28), 0.3))
tick("lights")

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
    world = world_photo(os.path.join(SKIES, "solitude_night_mirror.jpg"), envf("NIGHTAZ", "298.3"), envf("NIGHTDE", "21.8"), envf("NIGHTSKY", "0.22"), True)
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH_, EL = math.radians(envf("SUNTURN", "125" if not NIGHT else "225")), math.radians(envf("SUNEL", "32" if not NIGHT else "30"))
sv = Vector((math.sin(TH_) * math.cos(EL), math.cos(TH_) * math.cos(EL), math.sin(EL)))
if not NIGHT:      # the morning sun from the east-south-east, raking across the cliffs so every fissure and ledge shows, the temple lit
    sun.energy = envf("SUNSTR", "5.0"); sun.angle = math.radians(0.6); sun.color = (1.0, 0.88, 0.72)
else:              # the moon from the south-west, lighting the cliffs softly; the photograph's moon stands above the temple
    sun.energy = envf("MOONSTR", "0.32"); sun.angle = math.radians(0.6); sun.color = (0.70, 0.78, 1.0)
so.rotation_euler = (-sv).to_track_quat("-Z", "Y").to_euler()
for i, (p, e, c, sz) in enumerate(LIGHTS):
    lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = e * envf("LAMPK", "1.0"); lt.color = c; lt.shadow_soft_size = sz
    lo = bpy.data.objects.new("l%d" % i, lt); COLL.objects.link(lo); lo.location = p
world.mist_settings.start = envf("MISTSTART", "160"); world.mist_settings.depth = envf("MISTDEPTH", "2400"); world.mist_settings.falloff = "LINEAR"

# ------------------------------------------------------------------ the eye: across the valley to the south-east, level with the sanctuary, looking
# north-west at the temple on its terrace, the theatre above it and the cliffs behind, the sky over them
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.5; cam.clip_end = 16000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
cx, cy = envf("CAMX", "190"), envf("CAMY", "-180")
co.location = (cx, cy, envf("CAMZ", "20"))
tgt = Vector((envf("TX", "-52"), envf("TY", "44"), envf("TZ", "66")))
co.rotation_euler = (tgt - co.location).to_track_quat("-Z", "Y").to_euler()
cam.angle = math.radians(envf("FOV", "64")); cam.sensor_fit = "HORIZONTAL"
cam.shift_x = envf("SHIFTX", "0.0"); cam.shift_y = envf("SHIFTY", "0.0")

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy_ = SC.cycles; cy_.device = "CPU"; cy_.samples = SAMP; cy_.filter_width = 1.2
cy_.use_adaptive_sampling = True; cy_.adaptive_threshold = envf("ADAPT", "0.02")
cy_.use_denoising = True; cy_.denoiser = "OPENIMAGEDENOISE"; cy_.max_bounces = 6; cy_.diffuse_bounces = 3; cy_.glossy_bounces = 3
cy_.transparent_max_bounces = 16; cy_.light_sampling_threshold = 0.01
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
OLD_COMPOSITOR = hasattr(SC, "node_tree") and hasattr(SC, "use_nodes")
if OLD_COMPOSITOR:                # Blender 4.5: the mist pass written by the compositor beside the picture
    SC.use_nodes = True; ct = SC.node_tree; ct.nodes.clear()
    rl = ct.nodes.new("CompositorNodeRLayers"); comp = ct.nodes.new("CompositorNodeComposite"); ct.links.new(rl.outputs["Image"], comp.inputs[0])
    fo = ct.nodes.new("CompositorNodeOutputFile"); fo.base_path = os.path.dirname(os.path.abspath(OUT))
    fo.format.file_format = "PNG"; fo.format.color_mode = "BW"; fo.format.color_depth = "16"
    fo.file_slots[0].path = os.path.splitext(os.path.basename(OUT))[0] + "_mist"
    ct.links.new(rl.outputs["Mist"], fo.inputs[0])
if os.environ.get("CHECK") == "1":
    print("CHECK: built, not rendered"); sys.exit(0)
tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
print("RENDERED", OUT)
if not OLD_COMPOSITOR:            # Blender 5: the same mist (linear from MISTSTART over MISTDEPTH) drawn by a second, quick render, every
    #                               surface given its distance as grey light, written as <out>_mist.png
    mm = bpy.data.materials.new("mistgrey"); mm.use_nodes = True; nt = mm.node_tree; nt.nodes.clear()
    mo = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); cd = nt.nodes.new("ShaderNodeCameraData")
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = world.mist_settings.start
    mr.inputs["From Max"].default_value = world.mist_settings.start + world.mist_settings.depth
    nt.links.new(cd.outputs["View Distance"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], em.inputs["Color"]); nt.links.new(em.outputs[0], mo.inputs["Surface"])
    SC.view_layers[0].material_override = mm
    for o in [o for o in SC.objects if o.type == "LIGHT"]:
        o.hide_render = True
    SC.world = None; SC.render.film_transparent = True
    cy_.samples = 4; cy_.use_denoising = False; SC.view_settings.view_transform = "Standard"; SC.view_settings.look = "None"; SC.view_settings.exposure = 0.0
    SC.render.image_settings.color_mode = "BW"
    SC.render.filepath = os.path.splitext(OUT)[0] + "_mist.png"
    bpy.ops.render.render(write_still=True); tick("mist")
    print("MIST", SC.render.filepath)
