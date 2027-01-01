"""road.py, for the head of Vocatio (Blender, Cycles), 31 December 2026: the road ahead, a crossroads, and a town of learning on its hill.

Her words (31 December 2026), of Vocatio's head before Delphi: "the landscape background looks lackluster and very basic. It does not
really match the page or the theme of the Vocatio page and its meaning and function in the app. It all looks like a very poor match.
Please redesign the 3D landscape for the Vocation page." Vocatio is the career studio, "the compass of your path": your profile, the posts,
programmes and grants you weigh, and where you could go. So its head shows a path, a choice and where it leads. You stand on a gravel road
at a crossroads: a wooden signpost with its arms pointing three ways, a milestone at its foot, low dry stone walls along the verges. The road
runs on between cypresses, through a patchwork of fields (ripe wheat, green crops, furrows, pasture, hedgerows between them) and olive
groves, to a town of learning on its hill: a domed hall with a columned porch, a bell tower, a college's long range and houses in warm
stucco under terracotta roofs, inside its walls; wooded hills behind it, blue mountains far off. By Day in the morning sun under a real
photographed sky; by Night under the moon, the road's lanterns and the town's windows lit, the dome's lantern glowing. An original place:
no real town is copied; sizes are approximate.
The card's words stand at its left and the compass at its right: the landscape is seen between them. So the town stands in the middle at the
horizon, and the crossroads and its signpost below it, in the gap under the words' last line; behind the words, open sky, bare far hills and
calm fields, no tall tree (the keep-out is drawn from the card's own layout, 1127 by 470 points).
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
stone("drystone", "dry_ground_rocks", 0.9, (0.93, 0.87, 0.76), rough=0.9, nor=0.9, sat=0.5, val=0.95, course=None, foot=None, bevel=0.03, grime=0.6)
R2 = random.Random(71)                                           # 9.16: the new details draw from their own dice, so the rest stands as it was


def mat_plaster(name, col):
    """9.16: limewashed plaster, weathered: its colour stained in broad patches and streaked down from the eaves, a fine grain that
    catches the light. Her words (1 January 2027): "the city and road look basic and need further definition, texture, depth and
    refinements" """
    m, nt, out = L.new_mat(name); b = L.principled(nt, out)
    v = L.wpos(nt, 1.0)
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 0.32; n1.inputs["Detail"].default_value = 7.0
    n1.inputs["Roughness"].default_value = 0.62; nt.links.new(v, n1.inputs["Vector"])
    f1 = L.maprange(nt, n1.outputs["Fac"], 0.38, 0.72, 0.0, 1.0)
    sc = nt.nodes.new("ShaderNodeMapping"); sc.inputs["Scale"].default_value = (2.6, 2.6, 0.16); nt.links.new(v, sc.inputs["Vector"])
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 1.4; n2.inputs["Detail"].default_value = 3.0; nt.links.new(sc.outputs[0], n2.inputs["Vector"])
    f2 = L.maprange(nt, n2.outputs["Fac"], 0.52, 0.78, 0.0, 0.55)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(f1, mx.inputs[0])
    mx.inputs[6].default_value = (col[0], col[1], col[2], 1.0); mx.inputs[7].default_value = (col[0] * 0.8, col[1] * 0.74, col[2] * 0.68, 1.0)
    my = nt.nodes.new("ShaderNodeMix"); my.data_type = "RGBA"; nt.links.new(f2, my.inputs[0]); nt.links.new(mx.outputs[2], my.inputs[6])
    my.inputs[7].default_value = (col[0] * 0.62, col[1] * 0.58, col[2] * 0.54, 1.0)
    nt.links.new(my.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.92
    n3 = nt.nodes.new("ShaderNodeTexNoise"); n3.inputs["Scale"].default_value = 9.0; n3.inputs["Detail"].default_value = 8.0; nt.links.new(v, n3.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.22; nt.links.new(n3.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    M[name] = m


for k, col in enumerate(((0.90, 0.76, 0.56), (0.95, 0.88, 0.73), (0.86, 0.66, 0.50), (0.93, 0.82, 0.62), (0.98, 0.92, 0.80))):
    mat_plaster("plaster%d" % k, col)
M["window"] = L.mat_window("window", NIGHT, frac=0.6, strength=3.2, colour=(1.0, 0.62, 0.26))
M["lantern"] = L.mat_flat("lantern", (0.16, 0.14, 0.12), rough=0.5, metal=0.6)


def mat_wood():
    """weathered oak for the signpost: brown, its grain along the board"""
    m, nt, out = L.new_mat("wood"); b = L.principled(nt, out)
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.inputs["Scale"].default_value = 9.0; wv.inputs["Distortion"].default_value = 7.0
    wv.inputs["Detail"].default_value = 4.0; nt.links.new(L.wpos(nt, 1.0), wv.inputs["Vector"])
    c = L.ramp(nt, wv.outputs["Fac"], [(0.0, (0.06, 0.038, 0.022)), (0.55, (0.13, 0.08, 0.045)), (1.0, (0.19, 0.125, 0.07))], constant=False)
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.82
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; nt.links.new(wv.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    M["wood"] = m
mat_wood()


def ph(name, kind="diff"):
    return f"{PH}/{name}_{kind}.jpg"


def tex(nt, name, vec, tint=(1.0, 1.0, 1.0)):
    """a photographed ground, box-mapped in world space, tinted"""
    t = L.boxtex(nt, ph(name), vec)
    return L.mix_rgb(nt, t.outputs[0], (tint[0], tint[1], tint[2], 1.0))


def mean_rgb(name, tint):
    """the texture's mean colour (linear), tinted: what it reads as from afar"""
    im = bpy.data.images.load(ph(name), check_existing=True)
    px = im.pixels[:]; n = len(px) // 4; step = max(1, n // 4096)
    acc = [0.0, 0.0, 0.0]; cnt = 0
    for i in range(0, n, step):
        acc[0] += px[4 * i]; acc[1] += px[4 * i + 1]; acc[2] += px[4 * i + 2]; cnt += 1
    return tuple(acc[c] / cnt * tint[c] for c in range(3))


def mat_fields():
    """the patchwork: each field (a cell some 150 metres across) ripe wheat, green crop, furrows or pasture, its photographed ground at its
    own scale; dark hedgerows along the fields' edges; far off, each field its own mean colour (so nothing shimmers)"""
    m, nt, out = L.new_mat("fields"); b = L.principled(nt, out)
    v = L.wpos(nt, 1.0); SC_ = 1.0 / envf("FIELD", "150")
    vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = SC_; nt.links.new(v, vo.inputs["Vector"])
    ve = nt.nodes.new("ShaderNodeTexVoronoi"); ve.feature = "DISTANCE_TO_EDGE"; ve.inputs["Scale"].default_value = SC_; nt.links.new(v, ve.inputs["Vector"])
    sep = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(vo.outputs["Color"], sep.inputs[0])
    r1, r2 = sep.outputs[0], sep.outputs[1]
    sxyz = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(v, sxyz.inputs[0])
    side = L.maprange(nt, sxyz.outputs[0], -1.0, 1.0, 0.70, 0.42)                             # left: wheat (0.70); right: green crop (0.42)
    nearm = L.maprange(nt, sxyz.outputs[1], 170.0, 260.0, 1.0, 0.0)
    mr1 = nt.nodes.new("ShaderNodeMix"); mr1.data_type = "FLOAT"; nt.links.new(nearm, mr1.inputs[0]); nt.links.new(r1, mr1.inputs[2]); nt.links.new(side, mr1.inputs[3])
    r1 = mr1.outputs[0]
    rot = nt.nodes.new("ShaderNodeVectorRotate"); rot.rotation_type = "Z_AXIS"; nt.links.new(v, rot.inputs["Vector"])   # furrows run their own way in each field
    ang = nt.nodes.new("ShaderNodeMath"); ang.operation = "MULTIPLY"; ang.inputs[1].default_value = math.pi; nt.links.new(r2, ang.inputs[0]); nt.links.new(ang.outputs[0], rot.inputs["Angle"])
    sc3 = nt.nodes.new("ShaderNodeVectorMath"); sc3.operation = "SCALE"; sc3.inputs["Scale"].default_value = 1.0 / 3.2; nt.links.new(rot.outputs[0], sc3.inputs[0])
    vg = L.wpos(nt, 3.0)
    kinds = [("leafy_grass", (1.02, 1.2, 0.72), vg), ("leafy_grass", (0.82, 1.06, 0.56), vg), ("withered_grass", (1.16, 0.93, 0.54), vg),
             ("farm_furrows", (1.32, 1.14, 0.94), sc3.outputs[0])]
    cols = [tex(nt, k, vec, t) for k, t, vec in kinds]
    means = [mean_rgb(k, t) for k, t, vec in kinds]
    cd = nt.nodes.new("ShaderNodeCameraData"); far = L.maprange(nt, cd.outputs["View Distance"], envf("NEARF", "140"), envf("FARF", "520"), 0.0, 1.0)
    def pick(socks):
        c = socks[0]
        for i, edge in ((1, 0.30), (2, 0.55), (3, 0.86)):
            mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(L.maprange(nt, r1, edge, edge + 0.001, 0.0, 1.0), mx.inputs[0])
            for sock, src in ((6, c), (7, socks[i])):
                if isinstance(src, tuple): mx.inputs[sock].default_value = (src[0], src[1], src[2], 1.0)
                else: nt.links.new(src, mx.inputs[sock])
            c = mx.outputs[2]
        return c
    near_c, far_c = pick(cols), pick(means)
    shade = L.maprange(nt, sep.outputs[2], 0.0, 1.0, 0.86, 1.10)                              # a field's own light
    sh = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(shade, sh.inputs[i]) for i in range(3)]
    mxf = nt.nodes.new("ShaderNodeMix"); mxf.data_type = "RGBA"; nt.links.new(far, mxf.inputs[0]); nt.links.new(near_c, mxf.inputs[6]); nt.links.new(far_c, mxf.inputs[7])
    c = L.mix_rgb(nt, mxf.outputs[2], sh.outputs[0])
    # crop rows: faint lines along the fields toward the town (a field's own way for the far ones), fading out before they could shimmer
    wr = nt.nodes.new("ShaderNodeTexWave"); wr.wave_type = "BANDS"; wr.bands_direction = "X"; wr.inputs["Scale"].default_value = 0.4
    wr.inputs["Distortion"].default_value = 0.4; wr.inputs["Detail"].default_value = 1.0; nt.links.new(v, wr.inputs["Vector"])
    rowk = L.maprange(nt, wr.outputs["Fac"], 0.0, 1.0, 0.9, 1.06)
    nf = nt.nodes.new("ShaderNodeMath"); nf.operation = "SUBTRACT"; nf.inputs[0].default_value = 1.0; nt.links.new(far, nf.inputs[1])
    rmix = nt.nodes.new("ShaderNodeMix"); rmix.data_type = "FLOAT"; nt.links.new(nf.outputs[0], rmix.inputs[0]); rmix.inputs[2].default_value = 1.0; nt.links.new(rowk, rmix.inputs[3])
    rc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(rmix.outputs[0], rc.inputs[i]) for i in range(3)]
    c = L.mix_rgb(nt, c, rc.outputs[0])
    hedge = L.maprange(nt, ve.outputs["Distance"], 1.4 * SC_, 3.2 * SC_, 1.0, 0.0)               # hedgerows, some 3 metres wide
    hn = nt.nodes.new("ShaderNodeTexNoise"); hn.inputs["Scale"].default_value = 0.6; hn.inputs["Detail"].default_value = 6.0; nt.links.new(v, hn.inputs["Vector"])
    hc = L.ramp(nt, hn.outputs["Fac"], [(0.0, (0.035, 0.06, 0.025)), (0.5, (0.07, 0.11, 0.04)), (1.0, (0.12, 0.16, 0.06))], constant=False)
    mh = nt.nodes.new("ShaderNodeMix"); mh.data_type = "RGBA"; nt.links.new(hedge, mh.inputs[0]); nt.links.new(c, mh.inputs[6]); nt.links.new(hc, mh.inputs[7])
    nt.links.new(mh.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.95
    n = L.boxtex(nt, ph("leafy_grass", "nor"), vg, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.7
    nt.links.new(n.outputs[0], nm.inputs["Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.6
    nt.links.new(hedge, bp.inputs["Height"]); nt.links.new(nm.outputs[0], bp.inputs["Normal"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    M["fields"] = m
mat_fields()


def mat_simple(name, tname, tint, scale, rough=0.92, nor=0.8, lift=None):
    m, nt, out = L.new_mat(name); b = L.principled(nt, out); v = L.wpos(nt, scale)
    c = tex(nt, tname, v, tint)
    if lift:
        c = L.mix_rgb(nt, c, (lift[0][0], lift[0][1], lift[0][2], 1.0), blend="MIX", fac=lift[1])
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    n = L.boxtex(nt, ph(tname, "nor"), v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nor
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"]); M[name] = m
mat_simple("gravel", "gravel_road", (1.0, 1.0, 1.0), 4.2, rough=0.9, nor=1.25, lift=((0.80, 0.66, 0.46), 0.45))   # the road: pale, sunlit limestone gravel
mat_simple("verge", "leafy_grass", (0.95, 1.08, 0.78), 2.5, rough=0.95, nor=0.9)       # its grass verges
mat_simple("rut", "gravel_road", (0.93, 0.88, 0.79), 4.2, rough=0.84, nor=0.7, lift=((0.70, 0.60, 0.47), 0.3))   # 9.16: the wheel tracks, packed and darker
mat_simple("pebble", "dry_ground_rocks", (0.74, 0.68, 0.58), 0.6, rough=0.9, nor=1.0)   # 9.16: the stones at the road's edges, the ground's own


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
    # 9.16: woods in speckled patches and pale fields between, at a finer scale, and a grain that catches the light
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 1.0; n2.inputs["Detail"].default_value = 8.0; n2.inputs["Roughness"].default_value = 0.7
    nt.links.new(L.wpos(nt, 38.0), n2.inputs["Vector"]); f2 = L.maprange(nt, n2.outputs["Fac"], 0.44, 0.62, 0.0, 0.7)
    my = nt.nodes.new("ShaderNodeMix"); my.data_type = "RGBA"; nt.links.new(f2, my.inputs[0]); nt.links.new(mx.outputs[2], my.inputs[6])
    my.inputs[7].default_value = (0.10, 0.13, 0.075, 1.0)
    n3 = nt.nodes.new("ShaderNodeTexVoronoi"); n3.inputs["Scale"].default_value = 1.0; nt.links.new(L.wpos(nt, 90.0), n3.inputs["Vector"])
    f3 = L.maprange(nt, n3.outputs["Distance"], 0.0, 0.32, 0.55, 1.0)
    mz = nt.nodes.new("ShaderNodeMix"); mz.data_type = "RGBA"; nt.links.new(f3, mz.inputs[0]); mz.inputs[6].default_value = (0.36, 0.35, 0.24, 1.0); nt.links.new(my.outputs[2], mz.inputs[7])
    nt.links.new(mz.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 1.0
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; nt.links.new(n2.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    M["far"] = m
mat_far()
tick("materials")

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

TOWN = (envf("TOWNX", "0"), envf("TOWNY", "800"))        # the town's hill, straight ahead (the frame is shifted to set it in the gap)
TX, TY = TOWN
HILL_R, HILL_H = 150.0, envf("HILLH", "58")
WR = 62.0                                                  # the town wall's radius
GATE = (TX, TY - WR)
ROAD = [(-30.0, 2.0), (-16.0, 10.0), (-6.0, 19.0), (0.5, 27.0), (2.0, 30.0), (3.0, 40.0), (4.5, 62.0), (3.0, 100.0), (-6.0, 160.0),
        (-13.0, 235.0), (-6.0, 320.0), (7.0, 400.0), (13.0, 480.0), (6.0, 560.0), (-6.0, 640.0), (-4.0, 720.0), (3.0, 790.0), (2.0, 835.0),
        (-26.0, 858.0), (22.0, 880.0), (-16.0, 900.0), (GATE[0], GATE[1] - 6.0), GATE]
BRANCH = [(2.0, 30.0), (8.0, 33.0), (18.0, 37.0), (36.0, 43.0), (72.0, 50.0), (132.0, 58.0), (212.0, 64.0), (322.0, 70.0)]
XROAD = (2.0, 30.0)


def chaikin(P, n=3):
    for _ in range(n):
        q = [P[0]]
        for a, b in zip(P[:-1], P[1:]):
            q += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        q.append(P[-1]); P = q
    return P


def dense(P, step=2.0):
    out = []
    for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for k in range(n):
            t = k / n; out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    out.append(P[-1]); return out
RP = dense(chaikin(ROAD), 2.0)
BP = dense(chaikin(BRANCH), 2.0)
ALLP = RP + BP


def road_dist(x, y):
    best = 1e18
    for (px, py) in ALLP[::2]:
        d = (px - x) ** 2 + (py - y) ** 2
        if d < best: best = d
    return math.sqrt(best)


def base_z(x, y):
    z = 2.5 * fbm(x / 160.0, y / 160.0) + 1.2 * fbm(x / 60.0, y / 60.0)
    z += -3.0 * smoothstep(60.0, 300.0, y) * (1.0 - smoothstep(500.0, 800.0, y))              # the land dips a little ahead, then rises
    z += (30.0 + 26.0 * fbm(x / 260.0 + 3.0, 1.3)) * smoothstep(1100.0, 1600.0, y)          # the wooded hills behind the town
    z += 12.0 * smoothstep(300.0, 900.0, abs(x)) * smoothstep(150.0, 700.0, y)              # the valley's sides rising
    d = math.hypot(x - TX, (y - TY) * 0.9)
    if d < HILL_R:
        z += HILL_H * (1.0 - smoothstep(0.0, HILL_R, d) ** 0.9)                             # the town's hill
    return z


def land_z(x, y):
    z = base_z(x, y)
    rd = road_dist(x, y) if (abs(x) < 60 or y > 700 or abs(y - 50) < 40) else 99.0
    if rd < 8.0:                                                                            # the road's bed, eased a little lower
        z -= 0.12 * (1.0 - smoothstep(3.0, 8.0, rd))
    return z
TOP_Z = base_z(TX, TY)


def ground_mesh(x0, x1, y0, y1, nx, ny, mat, fn, keep=None, pw=1.35):
    bm = bm_of(mat); vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * (j / ny) ** pw
            row.append(bm.verts.new((x, y, fn(x, y))))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            if keep and not keep((vs[j][i].co.x + vs[j][i + 1].co.x) / 2, (vs[j][i].co.y + vs[j + 1][i].co.y) / 2):
                continue
            f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i])); f.smooth = True
on_hill = lambda x, y: math.hypot(x - TX, (y - TY) * 0.9) < HILL_R * 0.92
ground_mesh(-260.0, 260.0, -4.0, 300.0, 260, 150, "fields", lambda x, y: land_z(x, y) - 0.04, keep=lambda x, y: not on_hill(x, y), pw=1.8)
ground_mesh(-1400.0, -260.0, -4.0, 1100.0, 120, 120, "fields", lambda x, y: land_z(x, y) - 0.04, pw=1.4)
ground_mesh(260.0, 1400.0, -4.0, 1100.0, 120, 120, "fields", lambda x, y: land_z(x, y) - 0.04, pw=1.4)
ground_mesh(-260.0, 260.0, 300.0, 1100.0, 160, 160, "fields", lambda x, y: land_z(x, y) - 0.04, keep=lambda x, y: not on_hill(x, y), pw=1.0)
ground_mesh(-260.0, 260.0, 300.0, 1100.0, 160, 160, "slope", lambda x, y: land_z(x, y) - 0.04, keep=on_hill, pw=1.0)
ground_mesh(-2200.0, 2200.0, 1100.0, 3000.0, 200, 80, "slope", lambda x, y: land_z(x, y) - 0.04)
def far_ranges():
    bm = bm_of("far")
    for (y, hm, sx) in ((3600.0, 240.0, 0.0), (4800.0, 340.0, 9.0), (6200.0, 430.0, 21.0)):
        top, foot = [], []
        for i in range(181):
            x = -8000.0 + 16000.0 * i / 180.0
            z = hm * (0.45 + 0.55 * (fbm(x / 1400.0 + sx, 2.7) * 0.5 + 0.5) + 0.1 * (1.0 - abs(2.0 * fbm(x / 300.0 + sx, 7.7, 3) - 1.0))) * (0.55 + 0.45 * math.cos(x / 8000.0))
            top.append(bm.verts.new((x, y + 80.0, z))); foot.append(bm.verts.new((x, y, -30.0)))
        for i in range(180):
            quad(bm, foot[i], foot[i + 1], top[i + 1], top[i], True)
far_ranges()
tick("land")


# ------------------------------------------------------------------ the roads, their verges and walls, the milestones, the signpost
def ribbon(mat, P, w, lift, off=0.0):
    bm = bm_of(mat); Ls, Rs = [], []
    for i, (x, y) in enumerate(P):
        a = P[max(0, i - 1)]; b = P[min(len(P) - 1, i + 1)]; tx, ty = b[0] - a[0], b[1] - a[1]; ln = math.hypot(tx, ty) or 1.0
        nx, ny = -ty / ln, tx / ln
        p1 = (x + nx * (off + w / 2), y + ny * (off + w / 2)); p0 = (x + nx * (off - w / 2), y + ny * (off - w / 2))
        Ls.append(bm.verts.new((p1[0], p1[1], land_z(*p1) + lift))); Rs.append(bm.verts.new((p0[0], p0[1], land_z(*p0) + lift)))
    for i in range(len(P) - 1):
        quad(bm, Rs[i], Rs[i + 1], Ls[i + 1], Ls[i], True)
for P, w in ((RP, 5.0), (BP, 4.2)):
    ribbon("gravel", P, w, 0.05)
    ribbon("verge", P, 3.4, 0.035, off=w / 2 + 1.6); ribbon("verge", P, 3.4, 0.035, off=-(w / 2 + 1.6))
    PR = [q for q in P if math.hypot(q[0] - XROAD[0], q[1] - XROAD[1]) > 11.0]                  # 9.16: the wheel tracks, worn into the
    runs, cur = [], []                                                                           # gravel, fading out at the crossroads
    for q in P:
        if q in PR:
            cur.append(q)
        elif cur:
            runs.append(cur); cur = []
    if cur:
        runs.append(cur)
    for run in runs:
        if len(run) > 2:
            ribbon("rut", run, 0.5, 0.056, off=w * 0.2); ribbon("rut", run, 0.5, 0.056, off=-w * 0.2)
for P, w, upto in ((RP, 5.0, 170.0), (BP, 4.2, 110.0)):           # 9.16: stones along the road's edges, the gravel's edge broken
    for i in range(1, len(P)):
        x, y = P[i]
        if math.hypot(x, y) > upto:
            continue
        a_ = P[i - 1]; tx, ty = x - a_[0], y - a_[1]; ln = math.hypot(tx, ty) or 1.0; nx_, ny_ = -ty / ln, tx / ln
        for _ in range(2):
            s_ = R2.choice((-1, 1)); o = w / 2 + R2.uniform(-0.3, 0.45); u = R2.uniform(-1.0, 1.0)
            px, py = x + nx_ * s_ * o + tx / ln * u, y + ny_ * s_ * o + ty / ln * u
            r0 = R2.uniform(0.04, 0.13)
            blob("pebble", (px, py, land_z(px, py) + 0.02), (r0 * R2.uniform(1.0, 1.5), r0 * R2.uniform(0.8, 1.2), r0 * 0.45), sub=1)
for P, w, upto in ((RP, 5.0, 190.0), (BP, 4.2, 120.0)):           # low dry stone walls beyond the verges, along the near road, broken here and there
    for i in range(1, len(P)):
        x, y = P[i]; a = P[i - 1]; tx, ty = x - a[0], y - a[1]; ln = math.hypot(tx, ty) or 1.0
        if math.hypot(x, y) > upto or math.hypot(x - XROAD[0], y - XROAD[1]) < 9.0:
            continue
        if i % 2 or R.random() < 0.12:
            continue
        nx, ny = -ty / ln, tx / ln; rot = math.atan2(ty, tx)
        for s in (1, -1):
            px, py = x + nx * s * (w / 2 + 3.6), y + ny * s * (w / 2 + 3.6)
            if road_dist(px, py) < w / 2 + 3.0:                    # never across the other road
                continue
            if R.random() < 0.18:
                continue
            z = land_z(px, py); hgt = R.uniform(0.42, 0.66); ln2 = R.uniform(1.7, 2.2); rj = rot + R.uniform(-0.05, 0.05)
            box("drystone", -ln2, ln2, -0.27, 0.27, -0.25, hgt, (px, py, z, rj))
            box("drystone", -ln2 + 0.1, ln2 - 0.1, -0.3, 0.3, hgt, hgt + 0.05, (px, py, z, rj))
ACC = 0.0; LANT = []
for i in range(1, len(RP)):
    ACC += math.hypot(RP[i][0] - RP[i - 1][0], RP[i][1] - RP[i - 1][1])
    if ACC > 60.0 and RP[i][1] > 60.0:
        ACC = 0.0; x, y = RP[i]; a = RP[i - 1]; tx, ty = x - a[0], y - a[1]; ln = math.hypot(tx, ty) or 1.0; side = 1 if (i // 9) % 2 else -1
        px, py = x + (-ty / ln) * 3.6 * side, y + (tx / ln) * 3.6 * side
        lathe("lime_c", px, py, [(0.30, 0.0), (0.28, 0.85), (0.24, 1.0), (0.0, 1.06)], segs=14, z0=land_z(px, py) - 0.05)   # a milestone
        LANT.append((x + (-ty / ln) * 3.4 * -side, y + (tx / ln) * 3.4 * -side))
for (x, y) in LANT[::2]:
    z = land_z(x, y)
    cyl_axis("lantern", (x, y, z), (x, y, z + 3.2), 0.07, segs=8)
    box("lantern", x - 0.22, x + 0.22, y - 0.22, y + 0.22, z + 3.15, z + 3.25)
    if NIGHT:
        blob("glow", (x, y, z + 3.5), (0.17, 0.17, 0.24), sub=1)
        LIGHTS.append(((x, y, z + 3.5), 380.0, (1.0, 0.66, 0.32), 0.15))
    else:
        box("lantern", x - 0.16, x + 0.16, y - 0.16, y + 0.16, z + 3.25, z + 3.75)

# the signpost at the crossroads: an oak post, three arms (on to the town, the branch road to the right, back the way you came), a cap, a
# milestone at its foot; by Night a lantern hangs from it
SPX, SPY = envf("SIGNX", "-1.6"), envf("SIGNY", "27.0")
SPZ = land_z(SPX, SPY) - 0.1
cyl_axis("wood", (SPX, SPY, SPZ), (SPX, SPY, SPZ + 3.95), 0.085, segs=12)
lathe("wood", SPX, SPY, [(0.115, 0.0), (0.115, 0.05), (0.0, 0.14)], segs=12, z0=SPZ + 3.95)
ARM = [(0.08, -0.105), (1.02, -0.105), (1.2, 0.0), (1.02, 0.105), (0.08, 0.105)]
for ang, hh in ((math.atan2(TY - SPY, TX - SPX), 3.55), (math.radians(envf("ARM2", "8")), 3.18), (math.radians(envf("ARM3", "200")), 2.82)):
    prism_y("wood", ARM, -0.022, 0.022, (SPX, SPY, SPZ + hh, ang))
lathe("wall", SPX + 0.6, SPY - 0.4, [(0.34, 0.0), (0.33, 0.52), (0.28, 0.66), (0.16, 0.74), (0.0, 0.76)], segs=18, z0=land_z(SPX + 0.6, SPY - 0.4) - 0.08)
if NIGHT:
    lx, ly = SPX + 0.35, SPY + 0.0
    cyl_axis("lantern", (SPX, SPY, SPZ + 2.55), (lx, ly, SPZ + 2.55), 0.02, segs=6)
    box("lantern", lx - 0.09, lx + 0.09, ly - 0.09, ly + 0.09, SPZ + 2.18, SPZ + 2.5)
    blob("glow", (lx, ly, SPZ + 2.33), (0.07, 0.07, 0.11), sub=1)
    LIGHTS.append(((lx, ly, SPZ + 2.33), 60.0, (1.0, 0.64, 0.30), 0.08))
tick("roads")

# ------------------------------------------------------------------ the town of learning on its hill
def house(x, y, w, d, h, rot, mat, roof_h=None):
    F = (x, y, land_z(x, y) - 0.5, rot)
    box(mat, -w / 2, w / 2, -d / 2, d / 2, 0.0, h + 0.5, F)
    rh = roof_h if roof_h else 0.42 * d
    prism_x("tile", [(-d / 2 - 0.4, h + 0.5), (d / 2 + 0.4, h + 0.5), (0.0, h + 0.5 + rh)], -w / 2 - 0.3, w / 2 + 0.3, F)
    if R2.random() < 0.55:                                          # 9.16: a chimney
        cxh = R2.uniform(-w / 3, w / 3)
        box(mat, cxh - 0.38, cxh + 0.38, -0.38, 0.38, h + 0.5 + rh * 0.4, h + 0.5 + rh + 1.3, F)
        box("tile", cxh - 0.52, cxh + 0.52, -0.52, 0.52, h + 0.5 + rh + 1.3, h + 0.5 + rh + 1.5, F)
    n = max(1, int(w / 3.2))
    for fl in range(max(1, int(h / 3.4))):
        for k in range(n):
            cx = -w / 2 + (k + 0.5) * w / n
            box("window", cx - 0.45, cx + 0.45, -d / 2 - 0.08, -d / 2 + 0.02, 1.4 + fl * 3.4, 2.7 + fl * 3.4, F)
for k in range(56):                                              # the town wall round the hilltop, with towers
    a0, a1 = 2 * math.pi * k / 56, 2 * math.pi * (k + 1) / 56
    x0, y0 = TX + WR * math.cos(a0), TY + WR * math.sin(a0); x1, y1 = TX + WR * math.cos(a1), TY + WR * math.sin(a1)
    z0 = min(land_z(x0, y0), land_z(x1, y1)) - 1.0
    ht = 8.0; cxw, cyw = (x0 + x1) / 2, (y0 + y1) / 2; ang = math.atan2(y1 - y0, x1 - x0); lnw = math.hypot(x1 - x0, y1 - y0) / 2 + 0.05
    box("wall", -lnw, lnw, -0.85, 0.85, 0.0, ht + 1.0, (cxw, cyw, z0, ang))                  # 9.16: a wall with its thickness
    for j in range(int(lnw)):                                                                 # and its battlements
        m0 = -lnw + 0.3 + j * 2.0
        if m0 + 1.1 < lnw:
            box("wall", m0, m0 + 1.1, -0.85, 0.85, ht + 1.0, ht + 2.2, (cxw, cyw, z0, ang))
    if k % 7 == 0:
        tz = land_z(x0, y0) - 1.0
        lathe("wall", x0, y0, [(3.6, 0.0), (3.6, ht + 5.0), (4.0, ht + 5.2), (4.0, ht + 6.0), (0.0, ht + 6.0)], segs=20, z0=tz)
        lathe("tile", x0, y0, [(4.5, 0.0), (0.0, 6.2)], segs=20, z0=tz + ht + 6.0)             # 9.16: its tiled roof
gz = land_z(*GATE) - 1.0                                          # the gate: two towers and an arch's dark mouth
for s in (-1, 1):
    box("wall", GATE[0] + s * 5.5 - 2.6, GATE[0] + s * 5.5 + 2.6, GATE[1] - 2.6, GATE[1] + 2.6, gz, gz + 14.0)
box("window", GATE[0] - 1.9, GATE[0] + 1.9, GATE[1] - 2.9, GATE[1] - 2.5, gz + 1.0, gz + 6.5)
for k in range(80):                                              # the houses, terraced up the hill inside the wall
    rr = WR * 0.92 * math.sqrt(R.random()); a = R.uniform(0, 2 * math.pi)
    x, y = TX + rr * math.cos(a), TY + rr * math.sin(a)
    if math.hypot(x - TX, y - TY) < 22.0:
        continue
    house(x, y, R.uniform(7, 13), R.uniform(6, 10), R.uniform(6, 11), R.uniform(-0.4, 0.4) + (0.0 if R.random() < 0.6 else math.pi / 2), "plaster%d" % R.randrange(5))
HX, HY = TX - 2.0, TY - 4.0; HZ = land_z(HX, HY) - 0.6         # the hall of learning: a drum under a dome and its lantern, a porch toward the road
lathe("lime", HX, HY, [(15.0, 0.0), (15.0, 3.0)], segs=64, z0=HZ)
lathe("lime", HX, HY, [(11.5, 0.0), (11.5, 16.0), (12.2, 16.4), (12.2, 17.4)], segs=64, z0=HZ + 3.0)
lathe("lime_c", HX, HY, [(11.8, 0.0), (11.0, 3.2), (9.2, 6.4), (6.4, 8.9), (3.2, 10.3), (1.6, 10.6)], segs=64, z0=HZ + 20.4)
lathe("lime_c", HX, HY, [(1.8, 0.0), (1.8, 3.2), (2.3, 3.4), (0.0, 5.2)], segs=24, z0=HZ + 30.8)
lathe("bronze", HX, HY, [(0.35, 0.0), (0.18, 0.8), (0.0, 1.6)], segs=12, z0=HZ + 36.0)
for k in range(16):
    a = 2 * math.pi * (k + 0.5) / 16
    F = (HX + 11.55 * math.cos(a), HY + 11.55 * math.sin(a), HZ + 3.0, a - math.pi / 2)
    box("window", -0.9, 0.9, -0.15, 0.15, 6.0, 11.5, F)
D = 0.9; ct = column_tpl(D, 9.0, "cor", "lime_c")
PY0 = HY - 11.5 - 8.0
box("lime", HX - 10.0, HX + 10.0, PY0 - 1.0, HY - 9.0, HZ, HZ + 3.0)
for k in range(6):
    place(ct, HX - 8.0 + 3.2 * k, PY0, HZ + 3.0)
box("lime_c", HX - 9.0, HX + 9.0, PY0 - 0.8, HY - 10.0, HZ + 12.0, HZ + 14.2)
prism_x("lime_c", [(PY0 - 1.0, HZ + 14.2), (HY - 10.0, HZ + 14.2), (PY0 + (HY - 10.0 - PY0) * 0.5, HZ + 18.0)], HX - 9.4, HX + 9.4)
box("window", HX - 1.6, HX + 1.6, HY - 11.7, HY - 11.4, HZ + 3.0, HZ + 9.5)
BX, BY = TX + 22.0, TY + 6.0; BZ = land_z(BX, BY) - 0.6         # the bell tower beside it
box("plaster1", BX - 3.4, BX + 3.4, BY - 3.4, BY + 3.4, BZ, BZ + 30.0)
box("lime", BX - 3.8, BX + 3.8, BY - 3.8, BY + 3.8, BZ + 30.0, BZ + 31.0)
for s in (-1, 1):
    box("window", BX + s * 1.0 - 0.6, BX + s * 1.0 + 0.6, BY - 3.5, BY - 3.3, BZ + 24.0, BZ + 28.5)
prism_x("tile", [(BY - 4.0, BZ + 31.0), (BY + 4.0, BZ + 31.0), (BY, BZ + 37.0)], BX - 4.0, BX + 4.0)
house(TX - 30.0, TY + 8.0, 26.0, 11.0, 12.0, 0.15, "plaster4")    # the college's long range
for k in range(9):                                                # 9.16: tower houses above the roofs, as hill towns have them
    rr = R2.uniform(26.0, 54.0); a_ = R2.uniform(0, 2 * math.pi); x, y = TX + rr * math.cos(a_), TY + rr * math.sin(a_)
    if abs(x - BX) < 9 and abs(y - BY) < 9:
        continue
    tw, th = R2.uniform(3.8, 5.0), R2.uniform(19.0, 30.0); rot = R2.uniform(-0.3, 0.3); F = (x, y, land_z(x, y) - 0.5, rot); mat = "plaster%d" % R2.randrange(5)
    box(mat, -tw / 2, tw / 2, -tw / 2, tw / 2, 0.0, th, F)
    for fl in range(3, int(th / 4.2)):
        box("window", -0.42, 0.42, -tw / 2 - 0.08, -tw / 2 + 0.02, fl * 4.2, fl * 4.2 + 1.6, F)
    box("lime", -tw / 2 - 0.25, tw / 2 + 0.25, -tw / 2 - 0.25, tw / 2 + 0.25, th, th + 0.5, F)
    if R2.random() < 0.5:
        prism_x("tile", [(-tw / 2 - 0.35, th + 0.5), (tw / 2 + 0.35, th + 0.5), (0.0, th + 0.5 + tw * 0.38)], -tw / 2 - 0.35, tw / 2 + 0.35, F)
    else:
        for s_ in (-1, 1):
            for q in (-1, 1):
                box("lime", s_ * tw / 2 - 0.55 * (s_ > 0) - 0.05 * (s_ < 0), s_ * tw / 2 + 0.55 * (s_ < 0) + 0.05 * (s_ > 0), q * tw / 4 - 0.5, q * tw / 4 + 0.5, th + 0.5, th + 1.5, F)
for ring_r in (WR + 16.0, WR + 34.0, WR + 54.0, WR + 74.0):      # 9.16: the hill's terraces, low dry stone walls round it
    if ring_r > HILL_R - 6.0:
        continue
    nseg = int(2 * math.pi * ring_r / 4.0)
    for k in range(nseg):
        a_ = 2 * math.pi * (k + 0.5) / nseg; x, y = TX + ring_r * math.cos(a_), TY + ring_r * math.sin(a_)
        if road_dist(x, y) < 6.0 or R2.random() < 0.08:
            continue
        box("drystone", -2.05, 2.05, -0.32, 0.32, -0.4, 0.95, (x, y, land_z(x, y), a_ + math.pi / 2))
FARMS = [(95.0, 330.0, 0.3), (-150.0, 470.0, -0.2), (210.0, 560.0, 0.8), (-70.0, 640.0, 0.1), (330.0, 250.0, 1.2), (150.0, 700.0, -0.5)]
tick("town")

# ------------------------------------------------------------------ the eye, and the keep-out behind the card's words
EYE = envf("EYE", "3.2")
_CAM = Vector((envf("CAMX", "0"), envf("CAMY", "0"), 0.0)); _CAM.z = land_z(_CAM.x, _CAM.y) + EYE
PITCH = envf("PITCH", "3.8"); SHIFTX = envf("SHIFTX", "-0.02")
_TG = Vector((TX, TY, _CAM.z + (TY - _CAM.y) * math.tan(math.radians(PITCH))))
_F = (_TG - _CAM).normalized(); _RT = _F.cross(Vector((0.0, 0.0, 1.0))).normalized(); _UP = _RT.cross(_F)
_TH = math.tan(math.radians(envf("FOV", "64")) / 2.0)


def on_screen(x, y, z):
    """where a point falls on the card: u across from the left, v up from the bottom (the frame shifted by SHIFTX)"""
    d = Vector((x, y, z)) - _CAM; zc = d.dot(_F)
    if zc <= 0.0: return (-1.0, -1.0)
    return (0.5 + d.dot(_RT) / zc / (2.0 * _TH) - SHIFTX, 0.5 + d.dot(_UP) / zc / (2.0 * _TH) * RW / RH)


def near_words(x, y, z, h):
    """a thing of height h at (x, y, z) reaching behind the card's words (eyebrow, title, lede, keys, the line under them; the hint at
    the foot): 1127 by 470 points, the words from 40 to 515 across, 34 to 270 down, the hint 425 to 455 down to 470 across"""
    for f in (0.0, 0.5, 1.0):
        u, v = on_screen(x, y, z + h * f)
        if (-0.05 <= u < 0.475 and v > 0.40) or (-0.05 <= u < 0.44 and v < 0.12):
            return True
    return False


def over_town(x, y, z, h):
    """a tree standing in front of the town on the card (the hall, its walls, its gate)"""
    if y > TY - WR - 20.0:
        return False
    u0, v0 = on_screen(x, y, z + h)
    return 0.455 <= u0 < 0.59 and v0 > 0.40


PTS = {"olive": [], "bush": []}
n = 0
for i in range(14, len(RP), 6):                                   # cypresses lining the road, in pairs, from beyond the crossroads
    x, y = RP[i]
    if y < 240.0:
        continue
    a = RP[i - 1]; tx, ty = x - a[0], y - a[1]; ln = math.hypot(tx, ty) or 1.0
    for s in (-1, 1):
        px, py = x + (-ty / ln) * s * R.uniform(5.6, 6.6), y + (tx / ln) * s * R.uniform(5.6, 6.6)
        z = land_z(px, py); h = R.uniform(10.0, 14.0)
        if not near_words(px, py, z, h) and not over_town(px, py, z, h) and R.random() < 0.9:
            plant("c", px, py, z - 0.3, h); n += 1
for k in range(46):                                               # cypresses round the town
    a = R.uniform(0, 2 * math.pi); rr = R.uniform(WR + 6.0, WR + 34.0); px, py = TX + rr * math.cos(a), TY + rr * math.sin(a)
    if py < TY - WR - 10 and abs(px - TX) < 16:
        continue
    z = land_z(px, py)
    if near_words(px, py, z, 16.0):
        continue
    plant("c", px, py, z - 0.3, R.uniform(12.0, 18.0)); n += 1
for _ in range(14000):                                            # the countryside
    x = R.uniform(-1300.0, 1300.0); y = 40.0 + 1900.0 * R.random() ** 1.3
    if road_dist(x, y) < 9.0 or math.hypot(x - TX, y - TY) < WR + 4.0:
        continue
    z = land_z(x, y); k = R.random()
    if y > 1150.0:                                                # the wooded hills
        h = R.uniform(10.0, 15.0)
        if near_words(x, y, z, h): continue
        plant("p" if k < 0.7 else "c", x, y, z - 0.3, h)
    elif fbm(x / 140.0 + 7.0, y / 140.0) > 0.22:                  # an olive grove
        if near_words(x, y, z, 5.0): continue
        PTS["olive"].append(((x, y, z - 0.25), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.1, 1.7),) * 3, R.randrange(2)))
    elif k < 0.05:
        h = R.uniform(10.0, 15.0)
        if near_words(x, y, z, h): continue
        plant("c" if R.random() < 0.6 else "p", x, y, z - 0.3, h)
    else:
        continue
    n += 1
    if n >= int(envf("TREES", "3200")):
        break
for _ in range(900):                                              # 9.16: olives on the hill's terraces, on the side toward the road
    rr = R2.uniform(WR + 10.0, HILL_R - 8.0); a_ = R2.uniform(math.pi * 1.08, math.pi * 1.92); x, y = TX + rr * math.cos(a_), TY + rr * math.sin(a_)
    if road_dist(x, y) < 6.5:
        continue
    z = land_z(x, y)
    if near_words(x, y, z, 4.5) or over_town(x, y, z, 4.5):
        continue
    PTS["olive"].append(((x, y, z - 0.25), (0, 0, R2.uniform(0, 6.28)), (R2.uniform(0.75, 1.05),) * 3, R2.randrange(2)))
for P, w in ((RP, 5.0), (BP, 4.2)):                               # 9.16: low plants at the road's edges
    for i in range(2, len(P)):
        x, y = P[i]
        if math.hypot(x, y) > 150.0 or R2.random() < 0.5:
            continue
        a_ = P[i - 1]; tx, ty = x - a_[0], y - a_[1]; ln = math.hypot(tx, ty) or 1.0; s_ = R2.choice((-1, 1))
        px, py = x + (-ty / ln) * s_ * (w / 2 + R2.uniform(0.6, 1.6)), y + (tx / ln) * s_ * (w / 2 + R2.uniform(0.6, 1.6))
        z = land_z(px, py)
        if near_words(px, py, z, 0.8):
            continue
        PTS["bush"].append(((px, py, z - 0.05), (0, 0, R2.uniform(0, 6.28)), (R2.uniform(0.22, 0.42),) * 3, R2.randrange(3)))
for P, w in ((RP, 5.0), (BP, 4.2)):                               # bushes along the walls' feet
    for i in range(3, len(P), 3):
        x, y = P[i]
        if math.hypot(x, y) > 220.0 or R.random() < 0.55:
            continue
        a = P[i - 1]; tx, ty = x - a[0], y - a[1]; ln = math.hypot(tx, ty) or 1.0; s = R.choice((-1, 1))
        px, py = x + (-ty / ln) * s * (w / 2 + R.uniform(4.2, 6.0)), y + (tx / ln) * s * (w / 2 + R.uniform(4.2, 6.0))
        z = land_z(px, py)
        if near_words(px, py, z, 1.6): continue
        PTS["bush"].append(((px, py, z - 0.1), (0, 0, R.uniform(0, 6.28)), (R.uniform(0.7, 1.3),) * 3, R.randrange(3)))
for name, src in (("olive", OLIVE), ("bush", BUSH)):
    if PTS[name]:
        L.instancer("inst_" + name, PTS[name], src, COLL, coll_mode=True)
for (fx, fy, fr) in FARMS:                                        # the farmhouses, each with a barn and its cypresses
    if near_words(fx, fy, land_z(fx, fy), 9.0) or over_town(fx, fy, land_z(fx, fy), 9.0):
        continue
    house(fx, fy, R.uniform(10, 14), R.uniform(7, 9), R.uniform(6.5, 8.0), fr, "plaster%d" % R.randrange(5))
    house(fx + 9.0 * math.cos(fr) + 4.0, fy + 9.0 * math.sin(fr) + 6.0, 8.0, 6.0, 4.5, fr + math.pi / 2, "plaster2")
    for k in range(R.randrange(2, 5)):
        cx_, cy_ = fx + R.uniform(-14, 14), fy + R.uniform(6, 16); cz_ = land_z(cx_, cy_); h = R.uniform(10, 14)
        if not near_words(cx_, cy_, cz_, h) and not over_town(cx_, cy_, cz_, h):
            plant("c", cx_, cy_, cz_ - 0.3, h); n += 1
tick("trees %d, olives %d, bushes %d" % (n, len(PTS["olive"]), len(PTS["bush"])))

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
    tx_ = wn.nodes.new("ShaderNodeTexEnvironment"); tx_.image = bpy.data.images.load(path); wn.links.new(mp.outputs[0], tx_.inputs["Vector"])
    wn.links.new(tx_.outputs["Color"], bg.inputs[0]); bg.inputs[1].default_value = strength
    return world
if not NIGHT:
    world = world_photo(DAYSKY, envf("DAYAZ", "60"), 0.0, envf("SKYSTR", "0.9"))
else:
    world = world_photo(os.path.join(SKIES, "solitude_night_mirror.jpg"), envf("NIGHTAZ", "298.3"), envf("NIGHTDE", "21.8"), envf("NIGHTSKY", "0.22"))
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH_, EL = math.radians(envf("SUNTURN", "118" if not NIGHT else "205")), math.radians(envf("SUNEL", "21" if not NIGHT else "34"))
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

# ------------------------------------------------------------------ the camera: at a walker's eye on the road, a little up, the frame shifted
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.3; cam.clip_end = 20000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
co.location = tuple(_CAM)
co.rotation_euler = (_TG - _CAM).to_track_quat("-Z", "Y").to_euler()
cam.angle = math.radians(envf("FOV", "64")); cam.sensor_fit = "HORIZONTAL"; cam.shift_x = SHIFTX
for name, p in (("the hall's dome", (HX, HY, HZ + 30.0)), ("the town's foot", (TX, TY - WR, land_z(TX, TY - WR))), ("the crossroads", (XROAD[0], XROAD[1], land_z(*XROAD))),
                ("the signpost's foot", (SPX, SPY, SPZ)), ("the signpost's cap", (SPX, SPY, SPZ + 4.1))):
    u, v = on_screen(*p); print("CAMERA %-20s u=%.3f v=%.3f  (card x=%4.0f y=%4.0f)" % (name, u, v, u * 1127, (1 - v) * 470), flush=True)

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
SC.view_settings.exposure = envf("EXPO", "0.0" if not NIGHT else "0.4")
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
