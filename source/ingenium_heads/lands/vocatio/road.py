"""road.py, for the head of Vocatio (Blender, Cycles), 31 December 2026: the road to a town of learning.

Her words (31 December 2026), of Vocatio's head before Delphi: "the landscape background looks lackluster and very basic. It does not
really match the page or the theme of the Vocatio page and its meaning and function in the app. It all looks like a very poor match.
Please redesign the 3D landscape for the Vocation page." Vocatio is the career studio, "the compass of your path": your profile, the posts,
programmes and grants you weigh, and where you could go. So its head shows a path and where it leads: a paved road, its milestones counting
the way, winding from your feet through golden fields, vineyards and olive groves, past cypresses, up to a town of learning on its hill
(a domed hall with a columned porch, a bell tower, a college's courts and houses in warm stucco under terracotta roofs, inside its walls),
wooded hills behind it and blue mountains far off. By Day in the morning sun under a real photographed sky; by Night under the moon, the
road's lanterns and the town's windows lit, the dome's lantern glowing. An original place: no real town is copied; sizes are approximate.
The words stand on open sky and on the calm fields (no tall tree near them), as on Lector's and Delphi's heads; the compass stands on
the right, where the fields and hills run on behind it.
It reads the Forum's kit (../forum), as Delphi and Ephesus do; Poly Haven's textures, trees and skies (CC0).
    blender -b -P road.py -- <out.png> <width> <height> <samples> <day|night>   (2254 940; 64 samples by Day, 96 by Night)
The sky is left clear and set afterwards from the photographed sky (../forum/compose2.py by Day, compose3.py by Night), from the mist pass."""
import bpy, bmesh, math, os, random, sys, time
from mathutils import Vector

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
DAYSKY = os.environ.get("DAYSKY", os.path.join(SKIES, "kloofendal_48d_partly_cloudy_puresky.jpg"))
R = random.Random(29)
LIGHTS = []
tick("kit")

# ------------------------------------------------------------------ materials
stone("lime", "white_sandstone_blocks_02", 2.6, (0.99, 0.93, 0.82), rough=0.72, nor=0.5, sat=0.5, val=1.05, course=(1.7, 0.62, 0.005), foot=2.0, grime=0.7)
stone("lime_c", "marble_01", 1.6, (1.0, 0.96, 0.89), rough=0.52, nor=0.3, sat=0.4, val=1.02, course=None, foot=None, bevel=0.012, grime=0.8)
stone("wall", "large_sandstone_blocks", 1.4, (0.95, 0.86, 0.72), rough=0.82, nor=0.7, sat=0.55, val=1.0, course=None, foot=2.0, bevel=0.04, grime=0.8)
stone("paving_r", "stone_tiles", 1.3, (0.92, 0.85, 0.74), rough=0.8, nor=0.6, sat=0.45, val=0.98, course=None, foot=None, bevel=0.0, grime=0.4)
for k, col in enumerate(((0.90, 0.76, 0.56), (0.95, 0.88, 0.73), (0.86, 0.66, 0.50), (0.93, 0.82, 0.62), (0.98, 0.92, 0.80))):
    M["plaster%d" % k] = L.mat_flat("plaster%d" % k, col, rough=0.9)
M["window"] = L.mat_window("window", NIGHT, frac=0.6, strength=3.2, colour=(1.0, 0.62, 0.26))
M["shutter"] = L.mat_flat("shutter", (0.30, 0.36, 0.26), rough=0.7)
M["lantern"] = L.mat_flat("lantern", (0.16, 0.14, 0.12), rough=0.5, metal=0.6)

def mat_fields():
    """the fields: a patchwork of parcels (wheat ripe and gold, green crops, ochre stubble, brown earth), vines in rows, all of it on the
    photographed grass and rock ground for its grain"""
    m, nt, out = L.new_mat("fields"); b = L.principled(nt, out)
    v = L.wpos(nt, 1.0)
    vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 0.012; nt.links.new(v, vo.inputs["Vector"])
    cell = L.ramp(nt, vo.outputs["Color"] if False else vo.outputs["Distance"], [(0.0, (0.80, 0.64, 0.30, 1)), (0.25, (0.56, 0.58, 0.26, 1)),
                    (0.45, (0.86, 0.70, 0.36, 1)), (0.62, (0.70, 0.54, 0.30, 1)), (0.80, (0.47, 0.50, 0.22, 1)), (1.0, (0.82, 0.68, 0.34, 1))], constant=True)
    hs = nt.nodes.new("ShaderNodeTexVoronoi"); hs.inputs["Scale"].default_value = 0.012; nt.links.new(v, hs.inputs["Vector"])
    rnd = hs.outputs["Color"]
    sep = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(rnd, sep.inputs[0])
    cr = L.ramp(nt, sep.outputs[0], [(0.0, (0.84, 0.68, 0.32, 1)), (0.22, (0.60, 0.62, 0.28, 1)), (0.40, (0.88, 0.74, 0.40, 1)), (0.58, (0.72, 0.55, 0.30, 1)),
                                     (0.76, (0.50, 0.54, 0.24, 1)), (0.88, (0.62, 0.46, 0.28, 1)), (1.0, (0.86, 0.72, 0.36, 1))], constant=True)
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 0.18; wv.inputs["Distortion"].default_value = 0.6
    nt.links.new(v, wv.inputs["Vector"]); rows = L.maprange(nt, wv.outputs["Fac"], 0.2, 0.9, 0.82, 1.06)
    g1 = L.boxtex(nt, f"{PH}/aerial_grass_rock_diff.jpg", L.wpos(nt, 7.0))
    gm = L.mix_rgb(nt, g1.outputs[0], (1.0, 1.0, 1.0, 1.0), blend="MIX", fac=0.62)
    c = L.mix_rgb(nt, cr, gm, blend="MULTIPLY", fac=0.55)
    rr = nt.nodes.new("ShaderNodeMix"); rr.data_type = "RGBA"; rr.blend_type = "MULTIPLY"; rr.inputs[0].default_value = 1.0
    nt.links.new(c, rr.inputs[6]); cv = nt.nodes.new("ShaderNodeCombineColor"); nt.links.new(rows, cv.inputs[0]); nt.links.new(rows, cv.inputs[1]); nt.links.new(rows, cv.inputs[2])
    nt.links.new(cv.outputs[0], rr.inputs[7])
    nt.links.new(rr.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.95
    n = L.boxtex(nt, f"{PH}/aerial_grass_rock_nor.jpg", L.wpos(nt, 7.0), nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.6
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"]); M["fields"] = m
mat_fields()

def mat_slope():
    """the hills: the photographed grass and rock ground, green with the season"""
    m, nt, out = L.new_mat("slope"); b = L.principled(nt, out)
    v = L.wpos(nt, 9.0)
    g1 = L.boxtex(nt, f"{PH}/aerial_grass_rock_diff.jpg", v)
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.9; nt.links.new(g1.outputs[0], hs.inputs["Color"])
    tone = L.mix_rgb(nt, hs.outputs[0], (0.70, 0.84, 0.52, 1.0))
    nt.links.new(tone, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.95; M["slope"] = m
mat_slope()

def mat_far():
    m, nt, out = L.new_mat("far"); b = L.principled(nt, out)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 6.0
    nt.links.new(L.wpos(nt, 260.0), nz.inputs["Vector"]); f = L.maprange(nt, nz.outputs["Fac"], 0.38, 0.66, 0.0, 1.0)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(f, mx.inputs[0])
    mx.inputs[6].default_value = (0.12, 0.15, 0.09, 1.0); mx.inputs[7].default_value = (0.34, 0.34, 0.28, 1.0)
    nt.links.new(mx.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 1.0; M["far"] = m
mat_far()

# ------------------------------------------------------------------ the lie of the land
def smoothstep(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def _hash(i, j):
    n = (i * 374761393 + j * 668265263) & 0xFFFFFFFF; n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF; return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0
def vnoise(x, y):
    i, j = math.floor(x), math.floor(y); fx, fy = x - i, y - j; fx = fx * fx * (3.0 - 2.0 * fx); fy = fy * fy * (3.0 - 2.0 * fy)
    a, b, c, d = _hash(i, j), _hash(i + 1, j), _hash(i, j + 1), _hash(i + 1, j + 1)
    return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy
def fbm(x, y, octaves=4):
    s, amp, f, norm = 0.0, 1.0, 1.0, 0.0
    for k in range(octaves):
        s += amp * (2.0 * vnoise(x * f + 31.7 * k, y * f - 17.3 * k) - 1.0); norm += amp; amp *= 0.5; f *= 2.07
    return s / norm

TOWN = (envf("TOWNX", "34"), envf("TOWNY", "720"))         # the town's hill, a little right of straight ahead
HILL_R, HILL_H = 150.0, envf("HILLH", "58")
ROAD = [(-60.0, 18.0), (-36.0, 70.0), (-14.0, 140.0), (6.0, 220.0), (2.0, 310.0), (14.0, 410.0), (26.0, 500.0), (32.0, 580.0), (34.0, 640.0), (34.0, 672.0)]
def road_pts(step=4.0):
    out = []
    for (x0, y0), (x1, y1) in zip(ROAD[:-1], ROAD[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for k in range(n):
            t = k / n; out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    out.append(ROAD[-1]); return out
RP = road_pts()
# a smooth curve through the road's points (Chaikin), so it winds
for _ in range(3):
    q = [RP[0]]
    for a, b in zip(RP[:-1], RP[1:]):
        q += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
    q.append(RP[-1]); RP = q
def road_dist(x, y):
    best = 1e9
    for (px, py) in RP[::3]:
        d = (px - x) ** 2 + (py - y) ** 2
        if d < best: best = d
    return math.sqrt(best)
def base_z(x, y):
    z = 4.0 * fbm(x / 160.0, y / 160.0) + 2.0 * fbm(x / 60.0, y / 60.0)
    z += (32.0 + 26.0 * fbm(x / 260.0 + 3.0, 1.3)) * smoothstep(780.0, 1300.0, y)         # the wooded hills behind the town
    z += 10.0 * smoothstep(300.0, 900.0, abs(x)) * smoothstep(150.0, 700.0, y)           # the valley's sides rising
    d = math.hypot(x - TOWN[0], (y - TOWN[1]) * 0.9)
    z += HILL_H * (1.0 - smoothstep(0.0, HILL_R, d) ** 0.9) if d < HILL_R else 0.0     # the town's hill
    return z
def land_z(x, y):
    z = base_z(x, y)
    rd = road_dist(x, y)
    if rd < 9.0:            # the road's bed, eased level across
        z = z * smoothstep(3.0, 9.0, rd) + (base_z(x, y) - 0.15) * (1.0 - smoothstep(3.0, 9.0, rd))
    return z
TOP_Z = land_z(*TOWN)

def ground_mesh(x0, x1, y0, y1, nx, ny, mat, fn, keep=None):
    bm = bm_of(mat); vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * (j / ny) ** 1.35
            row.append(bm.verts.new((x, y, fn(x, y))))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            if keep and not keep((vs[j][i].co.x + vs[j][i + 1].co.x) / 2, (vs[j][i].co.y + vs[j + 1][i].co.y) / 2):
                continue
            f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i])); f.smooth = True
on_hill = lambda x, y: math.hypot(x - TOWN[0], (y - TOWN[1]) * 0.9) < HILL_R * 0.92
ground_mesh(-900.0, 900.0, 0.0, 780.0, 240, 170, "fields", lambda x, y: land_z(x, y) - 0.04, keep=lambda x, y: not on_hill(x, y))
ground_mesh(-900.0, 900.0, 0.0, 780.0, 240, 170, "slope", lambda x, y: land_z(x, y) - 0.04, keep=on_hill)
ground_mesh(-1600.0, 1600.0, 780.0, 2400.0, 200, 90, "slope", lambda x, y: land_z(x, y) - 0.04)
def far_ranges():
    bm = bm_of("far")
    for (y, hm, sx) in ((3400.0, 230.0, 0.0), (4600.0, 330.0, 9.0), (6000.0, 420.0, 21.0)):
        top, foot = [], []
        for i in range(161):
            x = -7000.0 + 14000.0 * i / 160.0
            z = hm * (0.45 + 0.55 * (fbm(x / 1400.0 + sx, 2.7) * 0.5 + 0.5)) * (0.55 + 0.45 * math.cos(x / 7000.0))
            top.append(bm.verts.new((x, y + 80.0, z))); foot.append(bm.verts.new((x, y, -30.0)))
        for i in range(160):
            quad(bm, foot[i], foot[i + 1], top[i + 1], top[i], True)
far_ranges()
tick("land")

# ------------------------------------------------------------------ the road, its milestones, and by Night its lanterns
def road_ribbon(w=6.0):
    bm = bm_of("paving_r"); L_, R_ = [], []
    for i, (x, y) in enumerate(RP):
        a = RP[max(0, i - 1)]; b = RP[min(len(RP) - 1, i + 1)]; tx, ty = b[0] - a[0], b[1] - a[1]; ln = math.hypot(tx, ty) or 1.0
        nx, ny = -ty / ln, tx / ln
        L_.append(bm.verts.new((x + nx * w / 2, y + ny * w / 2, land_z(x + nx * w / 2, y + ny * w / 2) + 0.06)))
        R_.append(bm.verts.new((x - nx * w / 2, y - ny * w / 2, land_z(x - nx * w / 2, y - ny * w / 2) + 0.06)))
    for i in range(len(RP) - 1):
        quad(bm, R_[i], R_[i + 1], L_[i + 1], L_[i], True)
road_ribbon()
ACC = 0.0; LANT = []
for i in range(1, len(RP)):
    ACC += math.hypot(RP[i][0] - RP[i - 1][0], RP[i][1] - RP[i - 1][1])
    if ACC > 46.0:
        ACC = 0.0; x, y = RP[i]; a = RP[i - 1]; tx, ty = x - a[0], y - a[1]; ln = math.hypot(tx, ty) or 1.0; side = 1 if (i // 7) % 2 else -1
        px, py = x + (-ty / ln) * 4.2 * side, y + (tx / ln) * 4.2 * side; z = land_z(px, py)
        lathe("lime_c", px, py, [(0.32, 0.0), (0.30, 0.9), (0.26, 1.05), (0.0, 1.12)], segs=14, z0=z)           # a milestone
        LANT.append((x + (-ty / ln) * 4.0 * -side, y + (tx / ln) * 4.0 * -side))
for (x, y) in LANT[::2]:
    z = land_z(x, y)
    cyl_axis("lantern", (x, y, z), (x, y, z + 3.2), 0.07, segs=8)
    box("lantern", x - 0.22, x + 0.22, y - 0.22, y + 0.22, z + 3.15, z + 3.25)
    if NIGHT:
        blob("glow", (x, y, z + 3.5), (0.17, 0.17, 0.24), sub=1)
        LIGHTS.append(((x, y, z + 3.5), 380.0, (1.0, 0.66, 0.32), 0.15))
    else:
        box("lantern", x - 0.16, x + 0.16, y - 0.16, y + 0.16, z + 3.25, z + 3.75)
tick("road")

# ------------------------------------------------------------------ the town of learning on its hill
TX, TY = TOWN
def house(x, y, w, d, h, rot, mat, roof_h=None):
    F = (x, y, land_z(x, y) - 0.5, rot)
    box(mat, -w / 2, w / 2, -d / 2, d / 2, 0.0, h + 0.5, F)
    rh = roof_h if roof_h else 0.42 * d
    prism_x("tile", [(-d / 2 - 0.4, h + 0.5), (d / 2 + 0.4, h + 0.5), (0.0, h + 0.5 + rh)], -w / 2 - 0.3, w / 2 + 0.3, F)
    n = max(1, int(w / 3.2))
    for fl in range(max(1, int(h / 3.4))):
        for k in range(n):
            cx = -w / 2 + (k + 0.5) * w / n
            box("window", cx - 0.45, cx + 0.45, -d / 2 - 0.08, -d / 2 + 0.02, 1.4 + fl * 3.4, 2.7 + fl * 3.4, F)
# the town wall round the hilltop, with towers
WR = 62.0
for k in range(56):
    a0, a1 = 2 * math.pi * k / 56, 2 * math.pi * (k + 1) / 56
    x0, y0 = TX + WR * math.cos(a0), TY + WR * math.sin(a0); x1, y1 = TX + WR * math.cos(a1), TY + WR * math.sin(a1)
    z0 = min(land_z(x0, y0), land_z(x1, y1)) - 1.0
    bm = bm_of("wall"); ht = 8.0
    vs = [bm.verts.new((x0, y0, z0)), bm.verts.new((x1, y1, z0)), bm.verts.new((x1, y1, z0 + ht + 1.0)), bm.verts.new((x0, y0, z0 + ht + 1.0))]
    bm.faces.new(vs)
    if k % 7 == 0:
        tz = land_z(x0, y0) - 1.0
        lathe("wall", x0, y0, [(3.6, 0.0), (3.6, ht + 5.0), (4.0, ht + 5.2), (4.0, ht + 6.0), (0.0, ht + 6.0)], segs=20, z0=tz)
# the houses, terraced up the hill inside the wall
for k in range(80):
    rr = WR * 0.92 * math.sqrt(R.random()); a = R.uniform(0, 2 * math.pi)
    x, y = TX + rr * math.cos(a), TY + rr * math.sin(a)
    if math.hypot(x - TX, y - TY) < 22.0:
        continue
    house(x, y, R.uniform(7, 13), R.uniform(6, 10), R.uniform(6, 11), R.uniform(-0.4, 0.4) + (0.0 if R.random() < 0.6 else math.pi / 2), "plaster%d" % R.randrange(5))
# the hall of learning: a round drum under a dome with its lantern, a columned porch toward the road
HX, HY = TX - 2.0, TY - 4.0; HZ = land_z(HX, HY) - 0.6
lathe("lime", HX, HY, [(15.0, 0.0), (15.0, 3.0)], segs=64, z0=HZ)                                      # its platform
lathe("lime", HX, HY, [(11.5, 0.0), (11.5, 16.0), (12.2, 16.4), (12.2, 17.4)], segs=64, z0=HZ + 3.0)   # the drum
lathe("lime_c", HX, HY, [(11.8, 0.0), (11.0, 3.2), (9.2, 6.4), (6.4, 8.9), (3.2, 10.3), (1.6, 10.6)], segs=64, z0=HZ + 20.4)  # the dome
lathe("lime_c", HX, HY, [(1.8, 0.0), (1.8, 3.2), (2.3, 3.4), (0.0, 5.2)], segs=24, z0=HZ + 30.8)          # its lantern
lathe("bronze", HX, HY, [(0.35, 0.0), (0.18, 0.8), (0.0, 1.6)], segs=12, z0=HZ + 36.0)
for k in range(16):                                                                                     # the drum's windows
    a = 2 * math.pi * (k + 0.5) / 16
    F = (HX + 11.55 * math.cos(a), HY + 11.55 * math.sin(a), HZ + 3.0, a - math.pi / 2)
    box("window", -0.9, 0.9, -0.15, 0.15, 6.0, 11.5, F)
D = 0.9; ct = column_tpl(D, 9.0, "cor", "lime_c")
PY0 = HY - 11.5 - 8.0
box("lime", HX - 10.0, HX + 10.0, PY0 - 1.0, HY - 9.0, HZ, HZ + 3.0)                                     # the porch's steps and floor
for k in range(6):
    place(ct, HX - 8.0 + 3.2 * k, PY0, HZ + 3.0)
box("lime_c", HX - 9.0, HX + 9.0, PY0 - 0.8, HY - 10.0, HZ + 12.0, HZ + 14.2)                           # its entablature
prism_x("lime_c", [(PY0 - 1.0, HZ + 14.2), (HY - 10.0, HZ + 14.2), (PY0 + (HY - 10.0 - PY0) * 0.5, HZ + 18.0)], HX - 9.4, HX + 9.4)  # its pediment
box("window", HX - 1.6, HX + 1.6, HY - 11.7, HY - 11.4, HZ + 3.0, HZ + 9.5)                              # its door
# the bell tower beside it
BX, BY = TX + 22.0, TY + 6.0; BZ = land_z(BX, BY) - 0.6
box("plaster1", BX - 3.4, BX + 3.4, BY - 3.4, BY + 3.4, BZ, BZ + 30.0)
box("lime", BX - 3.8, BX + 3.8, BY - 3.8, BY + 3.8, BZ + 30.0, BZ + 31.0)
for s in (-1, 1):
    box("window", BX + s * 1.0 - 0.6, BX + s * 1.0 + 0.6, BY - 3.5, BY - 3.3, BZ + 24.0, BZ + 28.5)
prism_x("tile", [(BY - 4.0, BZ + 31.0), (BY + 4.0, BZ + 31.0), (BY, BZ + 37.0)], BX - 4.0, BX + 4.0)
# the college's court on the other side: a long range with its arcade
CX, CY = TX - 30.0, TY + 8.0; CZ = land_z(CX, CY) - 0.6
house(CX, CY, 26.0, 11.0, 12.0, 0.15, "plaster4")
tick("town")

# ------------------------------------------------------------------ the trees: cypresses along the road and round the town, pines on the hills,
# olives in groves; none near behind the words
_CAM = Vector((envf("CAMX", "0"), envf("CAMY", "0"), envf("CAMZ", "9")))
_TG = Vector((TX, TY, _CAM.z + (TY - _CAM.y) * math.tan(math.radians(envf("PITCH", "3.0")))))
_F = (_TG - _CAM).normalized(); _RT = _F.cross(Vector((0.0, 0.0, 1.0))).normalized(); _UP = _RT.cross(_F)
_TH = math.tan(math.radians(envf("FOV", "64")) / 2.0)
def on_screen(x, y, z):
    d = Vector((x, y, z)) - _CAM; zc = d.dot(_F)
    if zc <= 0.0: return (-1.0, -1.0)
    return (0.5 + d.dot(_RT) / zc / (2.0 * _TH), 0.5 + d.dot(_UP) / zc / (2.0 * _TH) * RW / RH)
def near_words(x, y, z, h):
    for f in (0.0, 0.5, 1.0):
        u, v = on_screen(x, y, z + h * f)
        if (0.0 <= u < 0.5 and v > 0.40) or (0.0 <= u < 0.64 and v < 0.13):
            return True
    return False
PTS = {"olive": [], "bush": []}
n = 0
for (x, y) in RP[6::5]:                                                      # cypresses lining the road, in pairs
    for s in (-1, 1):
        px, py = x + s * R.uniform(5.5, 7.0), y + R.uniform(-2, 2)
        z = land_z(px, py); h = R.uniform(11.0, 16.0)
        if not near_words(px, py, z, h) and R.random() < 0.85:
            plant("c", px, py, z - 0.3, h); n += 1
for k in range(46):                                                           # cypresses round the town
    a = R.uniform(0, 2 * math.pi); rr = R.uniform(WR + 6.0, WR + 34.0); px, py = TX + rr * math.cos(a), TY + rr * math.sin(a)
    if py < TY - WR - 10 and abs(px - TX) < 16:
        continue
    z = land_z(px, py); plant("c", px, py, z - 0.3, R.uniform(12.0, 18.0)); n += 1
for _ in range(9000):                                                         # the countryside
    x = R.uniform(-900.0, 900.0); y = 40.0 + 1300.0 * R.random() ** 1.4
    if road_dist(x, y) < 9.0 or math.hypot(x - TX, y - TY) < WR + 4.0:
        continue
    z = land_z(x, y); k = R.random()
    if y > 790.0:                                                             # the wooded hills
        if k < 0.7: plant("p", x, y, z - 0.3, R.uniform(10.0, 15.0))
        else: plant("c", x, y, z - 0.3, R.uniform(10.0, 15.0))
    elif fbm(x / 140.0 + 7.0, y / 140.0) > 0.25:                              # an olive grove
        if near_words(x, y, z, 5.0): continue
        PTS["olive"].append(((x, y, z - 0.25), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.1, 1.7),) * 3, R.randrange(2)))
    elif k < 0.06:
        if near_words(x, y, z, 14.0): continue
        plant("c" if R.random() < 0.6 else "p", x, y, z - 0.3, R.uniform(10.0, 15.0))
    else:
        continue
    n += 1
    if n >= int(envf("TREES", "2400")):
        break
for name, src in (("olive", OLIVE), ("bush", BUSH)):
    if PTS[name]:
        L.instancer("inst_" + name, PTS[name], src, COLL, coll_mode=True)
tick("trees %d" % n)

# ------------------------------------------------------------------ by Night: the town's lights; the hall's lantern
if NIGHT:
    LIGHTS.append(((HX, HY, HZ + 34.0), 2600.0, (1.0, 0.62, 0.28), 1.2))
    blob("glow", (HX, HY, HZ + 33.0), (1.2, 1.2, 1.6), sub=1)
    LIGHTS.append(((HX, PY0 - 4.0, HZ + 6.0), 3000.0, (1.0, 0.6, 0.3), 2.0))
    for k in range(10):
        a = 2 * math.pi * k / 10; LIGHTS.append(((TX + 40 * math.cos(a), TY + 40 * math.sin(a), TOP_Z + 14.0), 1800.0, (1.0, 0.6, 0.3), 3.0))
tick("lights")

# ------------------------------------------------------------------ the meshes
for mat, bm in BMS.items():
    me = bpy.data.meshes.new(mat); bm.to_mesh(me); bm.free(); me.materials.append(M[mat])
    ob = bpy.data.objects.new(mat, me); COLL.objects.link(ob)
    if mat in ("glow", "flame", "winglow"):
        ob.visible_shadow = False
BMS.clear()
tick("meshes")

# ------------------------------------------------------------------ the sky's light, the sun or the moon
def world_photo(path, az, de, strength):
    world = bpy.data.worlds.new("world"); SC.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
    wo = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); wn.links.new(bg.outputs[0], wo.inputs[0])
    tc = wn.nodes.new("ShaderNodeTexCoord"); mp = wn.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (math.radians(de), 0.0, -math.radians(az - 90.0))
    wn.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    tx = wn.nodes.new("ShaderNodeTexEnvironment"); tx.image = bpy.data.images.load(path); wn.links.new(mp.outputs[0], tx.inputs["Vector"])
    wn.links.new(tx.outputs["Color"], bg.inputs[0]); bg.inputs[1].default_value = strength
    return world
if not NIGHT:
    world = world_photo(DAYSKY, envf("DAYAZ", "60"), 0.0, envf("SKYSTR", "0.9"))
else:
    world = world_photo(os.path.join(SKIES, "solitude_night_mirror.jpg"), envf("NIGHTAZ", "298.3"), envf("NIGHTDE", "21.8"), envf("NIGHTSKY", "0.22"))
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH_, EL = math.radians(envf("SUNTURN", "118" if not NIGHT else "205")), math.radians(envf("SUNEL", "22" if not NIGHT else "34"))
sv = Vector((math.sin(TH_) * math.cos(EL), math.cos(TH_) * math.cos(EL), math.sin(EL)))
if not NIGHT:      # the morning sun low from the right, warm, raking across the fields and the town
    sun.energy = envf("SUNSTR", "5.2"); sun.angle = math.radians(0.6); sun.color = (1.0, 0.86, 0.68)
else:
    sun.energy = envf("MOONSTR", "0.30"); sun.angle = math.radians(0.6); sun.color = (0.70, 0.78, 1.0)
so.rotation_euler = (-sv).to_track_quat("-Z", "Y").to_euler()
for i, (p, e, c, sz) in enumerate(LIGHTS):
    lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = e * envf("LAMPK", "1.0"); lt.color = c; lt.shadow_soft_size = sz
    lo = bpy.data.objects.new("l%d" % i, lt); COLL.objects.link(lo); lo.location = p
world.mist_settings.start = envf("MISTSTART", "200"); world.mist_settings.depth = envf("MISTDEPTH", "5000"); world.mist_settings.falloff = "LINEAR"

# ------------------------------------------------------------------ the eye: on a rise above the road, looking along it to the town, a little up
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.5; cam.clip_end = 20000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
co.location = tuple(_CAM)
co.rotation_euler = (_TG - _CAM).to_track_quat("-Z", "Y").to_euler()
cam.angle = math.radians(envf("FOV", "64")); cam.sensor_fit = "HORIZONTAL"; cam.shift_x = envf("SHIFTX", "-0.035")      # the town a little right of the middle
u, v = on_screen(TX, TY, TOP_Z + 20.0); u -= cam.shift_x; print("CAMERA the town's hall at the card's u=%.3f v=%.3f (from the bottom)" % (u, v), flush=True)

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy_ = SC.cycles; cy_.device = "CPU"; cy_.samples = SAMP; cy_.filter_width = 1.2
cy_.use_adaptive_sampling = True; cy_.adaptive_threshold = envf("ADAPT", "0.02")
cy_.use_denoising = True; cy_.denoiser = "OPENIMAGEDENOISE"; cy_.max_bounces = 6; cy_.diffuse_bounces = 3; cy_.glossy_bounces = 3
cy_.transparent_max_bounces = 16; cy_.light_sampling_threshold = 0.01
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
SC.render.film_transparent = True
SC.view_settings.view_transform = "AgX"
try:
    SC.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
except TypeError as e:
    print("LOOK NOT FOUND", e)
SC.view_settings.exposure = envf("EXPO", "-0.2" if not NIGHT else "0.4")
SC.render.image_settings.file_format = "PNG"; SC.render.image_settings.color_mode = "RGBA"; SC.render.image_settings.color_depth = "16"
SC.render.filepath = OUT
if os.environ.get("CHECK") == "1":
    print("CHECK: built, not rendered"); sys.exit(0)
tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
print("RENDERED", OUT)
# the mist: linear from MISTSTART over MISTDEPTH, drawn by a second, quick render, every surface given its distance as grey light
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
