"""Alexandria: the Library and its lighthouse, for the head of Mentes (Blender 4.5, Cycles), 30 December 2026.

Her choice (30 December 2026): "Mentes next", of the proposal: Mentes before the Library of Alexandria and its lighthouse. Made to the
standard of the Forum's second making (forum2.py, whose kit this reads: photographed stone laid in courses of blocks, mouldings swept
round each building, fluted columns with carved capitals, real cover tiles, modelled figures), with what Alexandria adds:
  - the Pharos in its three stages (square and battered, eight-sided, round with its lantern and its fire, a statue on top) on its
    walled court at the tip of its island, each stage of coursed blocks with its cornice and rows of windows, Tritons at the corners;
  - the Museion and its Library on the quay: an Ionic temple front between long stoas, statues, two obelisks, palms, people on the quay;
  - the Great Harbour: water that mirrors the real photographed sky of the picture (by Night the moon's path and the lighthouse's fire
    laid on its ripples), ships at anchor and under sail, each with a shaped hull, mast, yard, sail furled or set, and stays;
  - the city behind of whitewashed houses, the Serapeum on its height, the island's shore of tumbled stone.
A reconstruction of the Great Harbour in the first century; places drawn closer together than they stood, sizes approximate.

    blender -b -P alex1.py -- <out.png> <width> <height> <samples> <day|night>
The sky is left clear (film transparent) and a mist pass is written beside the picture (<out>_mist####.png); compose2.py (Day) and
compose3.py (Night) set the real photographed sky behind it, the same sky the water mirrors here."""
import bpy, bmesh, math, os, random, sys, time
from mathutils import Vector, Matrix

FORUM = "/home/user/tools/forum"
_src = open(os.path.join(FORUM, "forum2.py"), encoding="utf-8").read()
_kit = _src[:_src.index("# ------------------------------------------------------------------ the scene")]
_kit = _kit.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % FORUM)
exec(compile(_kit, os.path.join(FORUM, "forum2.py"), "exec"))
_rest = open(os.path.join(FORUM, "forum2_rest.py"), encoding="utf-8").read()
exec(compile(_rest[_rest.index("def card(bm, uvl, shl"):_rest.index("OLIVE = coll_of(")], os.path.join(FORUM, "forum2_rest.py"), "exec"))
SKIES = "/home/user/tools/assets/skies"
DAYSKY = os.environ.get("DAYSKY", "/tmp/claude-0/-home-user/849da2ad-4522-5e13-8c2d-2920338262e7/scratchpad/sky_src/kloofendal_48d_partly_cloudy_puresky.jpg")
R = random.Random(23)
tick("kit")

# ------------------------------------------------------------------ Alexandria's own materials
stone("pharos", "white_sandstone_blocks_02", 2.4, (0.99, 0.955, 0.9), rough=0.62, nor=0.45, sat=0.5, val=1.02, course=(2.6, 1.05, 0.006), foot=8.0, grime=0.6)
stone("stucco", "clay_plaster", 2.8, (1.0, 0.975, 0.93), rough=0.9, nor=0.4, sat=0.3, val=1.3, course=None, foot=2.4, bevel=0.06, grime=0.5)
stone("stucco2", "clay_plaster", 2.6, (1.0, 0.94, 0.85), rough=0.9, nor=0.4, sat=0.45, val=1.22, course=None, foot=2.4, bevel=0.06, grime=0.5)
stone("quay", "large_sandstone_blocks", 2.8, (0.95, 0.88, 0.76), rough=0.82, nor=0.6, sat=0.6, val=1.0, course=(2.0, 0.8, 0.008), foot=0.0, grime=0.8)
stone("rock", "large_sandstone_blocks", 1.4, (0.78, 0.72, 0.62), rough=0.92, nor=0.9, sat=0.6, val=0.88, course=None, foot=0.0, bevel=0.0, grime=0.9)
stone("redgranite", "marble_01", 0.9, (0.78, 0.47, 0.40), rough=0.32, nor=0.15, sat=1.0, val=0.8, course=None, foot=None, bevel=0.01)

def mat_hull():
    """the hull: planks along it, tarred dark and a little glossy, paler where the sun has dried them"""
    m, nt, out = L.new_mat("hull"); b = L.principled(nt, out)
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Z"; wv.wave_profile = "SAW"
    wv.inputs["Scale"].default_value = 1.0; nt.links.new(L.wpos(nt, 0.26 * 6.28), wv.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.6; nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"])
    c = L.ramp(nt, nz.outputs["Fac"], [(0.0, (0.055, 0.04, 0.03)), (0.55, (0.085, 0.06, 0.042)), (1.0, (0.13, 0.095, 0.065))], constant=False)
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.5
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.01
    nt.links.new(wv.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"]); M["hull"] = m
mat_hull()

def mat_sail(name, base, stripe):
    """linen, the light through it; its seams and brails in vertical stripes"""
    m, nt, out = L.new_mat(name)
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"; wv.inputs["Scale"].default_value = 1.0
    wv.inputs["Distortion"].default_value = 0.0; nt.links.new(L.wpos(nt, 0.9 * 6.28), wv.inputs["Vector"])
    f = L.maprange(nt, wv.outputs["Fac"], 0.9, 1.0, 0.0, 1.0)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(f, mx.inputs[0])
    mx.inputs[6].default_value = (*base, 1); mx.inputs[7].default_value = (*stripe, 1)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); nt.links.new(mx.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.85
    t = nt.nodes.new("ShaderNodeBsdfTranslucent"); nt.links.new(mx.outputs[2], t.inputs["Color"])
    ms = nt.nodes.new("ShaderNodeMixShader"); ms.inputs[0].default_value = 0.32
    nt.links.new(b.outputs[0], ms.inputs[1]); nt.links.new(t.outputs[0], ms.inputs[2]); nt.links.new(ms.outputs[0], out.inputs[0]); M[name] = m
mat_sail("sail", (0.86, 0.80, 0.68), (0.66, 0.58, 0.46))
mat_sail("sail_red", (0.62, 0.30, 0.20), (0.48, 0.22, 0.15))
M["hullpaint"] = L.mat_flat("hullpaint", (0.42, 0.11, 0.065), rough=0.55)
M["hullblue"] = L.mat_flat("hullblue", (0.09, 0.2, 0.34), rough=0.55)
M["deck"] = L.mat_flat("deck", (0.40, 0.31, 0.22), rough=0.85)
M["mast"] = L.mat_flat("mast", (0.30, 0.22, 0.15), rough=0.75)
M["rope"] = L.mat_flat("rope", (0.16, 0.12, 0.09), rough=0.9)
M["oar"] = L.mat_flat("oar", (0.46, 0.36, 0.25), rough=0.8)
M["window"] = L.mat_flat("window", (0.035, 0.03, 0.025), rough=0.9)
M["winglow"] = L.mat_flat("winglow", (0.9, 0.62, 0.32), rough=0.9, emit=((1.0, 0.56, 0.22), envf("WINGLOW", "2.4") if NIGHT else 0.0))
M["door"] = L.mat_flat("door", (0.20, 0.13, 0.08), rough=0.7)
M["awning"] = L.mat_flat("awning", (0.66, 0.42, 0.30), rough=0.9)
for i, col in enumerate(((0.62, 0.55, 0.45), (0.38, 0.30, 0.26), (0.72, 0.68, 0.60), (0.30, 0.34, 0.42), (0.55, 0.28, 0.20))):
    M["robe%d" % i] = L.mat_flat("robe%d" % i, col, rough=0.9)
M["skin"] = L.mat_flat("skin", (0.42, 0.28, 0.19), rough=0.7)
M["fire"] = L.mat_flat("fire", (1.0, 0.5, 0.12), rough=0.9, emit=((1.0, 0.33, 0.04), envf("FIRE", "6.0") if NIGHT else envf("FIREDAY", "2.5")))
PALM_MATS = [L.mat_trunk("palm_trunk"), L.mat_leaf("palm_leaf", [(0.0, (0.15, 0.24, 0.13)), (0.5, (0.18, 0.27, 0.17)), (1.0, (0.21, 0.29, 0.12))]),
             L.mat_flat("palm_dead", (0.46, 0.38, 0.25), 0.9), L.mat_flat("palm_dates", (0.72, 0.38, 0.10), 0.6)]

def mat_sea():
    """the harbour's water: a deep green-blue, glossy, its surface in fine wind-rows and ripples, so it mirrors the sky and breaks the
    reflections of the fire and the moon into long paths"""
    m, nt, out = L.new_mat("sea")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); nt.links.new(b.outputs[0], out.inputs[0])
    b.inputs["Base Color"].default_value = (0.010, 0.040, 0.050, 1) if not NIGHT else (0.004, 0.010, 0.016, 1)
    b.inputs["Roughness"].default_value = envf("SEAROUGH", "0.03"); b.inputs["IOR"].default_value = 1.33
    b.inputs["Specular IOR Level"].default_value = 0.5
    g = nt.nodes.new("ShaderNodeNewGeometry"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.5, 1.6, 1.0)
    nt.links.new(g.outputs["Position"], mp.inputs[0])
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 0.55; n1.inputs["Detail"].default_value = 7.0
    n1.inputs["Roughness"].default_value = 0.62; n1.inputs["Distortion"].default_value = 0.4; nt.links.new(mp.outputs[0], n1.inputs["Vector"])
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 0.06; n2.inputs["Detail"].default_value = 3.0
    nt.links.new(mp.outputs[0], n2.inputs["Vector"])
    add = nt.nodes.new("ShaderNodeMath"); add.operation = "MULTIPLY_ADD"; nt.links.new(n2.outputs["Fac"], add.inputs[0])
    add.inputs[1].default_value = 3.0; nt.links.new(n1.outputs["Fac"], add.inputs[2])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = envf("SEABUMP", "0.32"); bp.inputs["Distance"].default_value = 0.08
    nt.links.new(add.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"]); M["sea"] = m
mat_sea()

# ------------------------------------------------------------------ shapes Alexandria adds
def frustum(mat, cx, cy, z0, w0, w1, h, F=None):
    """a square stage battered from w0 at its foot to w1 at its head"""
    bm = bm_of(mat); a, b = w0 / 2, w1 / 2
    v0 = [bm.verts.new(xf(p, F)) for p in ((cx - a, cy - a, z0), (cx + a, cy - a, z0), (cx + a, cy + a, z0), (cx - a, cy + a, z0))]
    v1 = [bm.verts.new(xf(p, F)) for p in ((cx - b, cy - b, z0 + h), (cx + b, cy - b, z0 + h), (cx + b, cy + b, z0 + h), (cx - b, cy + b, z0 + h))]
    for i in range(4):
        bm.faces.new((v0[i], v0[(i + 1) % 4], v1[(i + 1) % 4], v1[i]))
    bm.faces.new(list(reversed(v0))); bm.faces.new(v1)

def window(mat_open, F, x, y, z, w, h, frame="pharos", depth=0.5, lit=False):
    """a window in a wall whose face is at y (the frame's -y side outward): the dark opening, a stone lintel and sill standing out"""
    box(("winglow" if lit else mat_open), x - w / 2, x + w / 2, y - 0.06, y + depth, z, z + h, F)
    box(frame, x - w / 2 - 0.18, x + w / 2 + 0.18, y - 0.16, y + 0.05, z + h, z + h + 0.28, F)
    box(frame, x - w / 2 - 0.12, x + w / 2 + 0.12, y - 0.12, y + 0.05, z - 0.16, z, F)

def pharos(P):
    """the lighthouse in its frame P (centre, base height, its turn): the court, the three stages, the lantern, the fire, the god on top;
    returns the place of the fire"""
    # the court: a platform with battered walls of great blocks, a parapet with towers at its corners
    frustum("quay", 0, 0, -2.0, 86.0, 82.0, 9.0, P)
    sweep_rect("pharos", -41.0, 41.0, -41.0, 41.0, 7.0, join([(0.0, 0.0), (0.35, 0.0), (0.35, 0.5)], p_ogee(0.35, 0.5, 0.6, 0.9, 3), [(0.6, 1.0), (0.0, 1.0)]), P)
    for sx, sy, w_, d_ in ((-41, -41, 82, 1.0), (-41, 40, 82, 1.0), (-41, -41, 1.0, 82), (40, -41, 1.0, 82)):
        box("pharos", sx, sx + w_, sy, sy + d_, 8.0, 10.2, P)
    for i in range(41):          # the merlons along the front and the left side
        x = -40.0 + 80.0 * i / 40
        if i % 2 == 0:
            box("pharos", x - 0.7, x + 0.7, -41.0, -40.0, 10.2, 11.2, P); box("pharos", -41.0, -40.0, x - 0.7, x + 0.7, 10.2, 11.2, P)
    for cx_, cy_ in ((-41, -41), (41, -41), (-41, 41), (41, 41)):
        frustum("pharos", cx_, cy_, 7.0, 9.0, 8.4, 10.0, P)
        sweep_rect("pharos", cx_ - 4.2, cx_ + 4.2, cy_ - 4.2, cy_ + 4.2, 17.0, [(0.0, 0.0), (0.4, 0.0), (0.4, 0.7), (0.0, 0.7)], P)
    z = 8.0
    # the first stage: square and strongly battered, its walls of great blocks broken by two moulded string courses; few windows: the
    # stair's lights up the middle of each face, and a handful of loopholes besides (a tower of stone, not a building of floors)
    w0, w1, h1 = 33.0, 26.5, 56.0
    frustum("pharos", 0, 0, z, w0, w1, h1, P)
    sweep_rect("pharos", -w0 / 2, w0 / 2, -w0 / 2, w0 / 2, z, join([(0.9, 0.0), (0.9, 0.9)], p_torus(0.7, 0.9, 0.25), p_ogee(0.5, 1.4, 0.0, 2.4, 4), [(0.0, 2.4)]), P, cap=False)
    for fz in (0.34, 0.67):
        zz = z + h1 * fz; half = (w0 + (w1 - w0) * fz) / 2
        sweep_rect("pharos", -half, half, -half, half, zz, join([(0.0, 0.0), (0.25, 0.1)], p_ogee(0.25, 0.1, 0.55, 0.55, 3), [(0.55, 0.75), (0.0, 0.85)]), P, cap=False)
    rr = random.Random(77)
    for side in range(4):
        rot = side * math.pi / 2; S = (P[0], P[1], P[2], P[3] + rot)
        def face_half(zz):
            return (w0 + (w1 - w0) * (zz - z) / h1) / 2
        for row in range(7):
            zz = z + 9.0 + row * 6.6
            if abs((zz - z) / h1 - 0.34) < 0.04 or abs((zz - z) / h1 - 0.67) < 0.04:
                zz += 2.2
            window("window", S, 0.0, -face_half(zz), zz, 0.75, 1.7, lit=NIGHT and rr.random() < 0.35)
        for k in range(rr.randrange(3, 6)):
            zz = z + rr.uniform(10.0, h1 - 6.0); hx = face_half(zz)
            window("window", S, rr.choice((-1, 1)) * hx * rr.uniform(0.42, 0.7), -hx, zz, 0.55, 1.2, lit=NIGHT and rr.random() < 0.2)
        if side == 0:
            box("door", -2.2, 2.2, -w0 / 2 - 0.04, -w0 / 2 + 0.9, z, z + 6.4, S)
            sweep_rect("pharos", -3.1, 3.1, -w0 / 2 - 0.55, -w0 / 2 + 0.2, z + 6.4, [(0.0, 0.0), (0.0, 0.9), (0.35, 1.1), (0.35, 1.6), (0.0, 1.6)], S, sides=(0,))
    z += h1
    top = entablature(-w1 / 2, w1 / 2, -w1 / 2, w1 / 2, z, 1.25, P, mat="pharos")
    box("pharos", -w1 / 2 - 0.5, w1 / 2 + 0.5, -w1 / 2 - 0.5, -w1 / 2 + 0.5, top, top + 1.4, P)
    box("pharos", -w1 / 2 - 0.5, w1 / 2 + 0.5, w1 / 2 - 0.5, w1 / 2 + 0.5, top, top + 1.4, P)
    box("pharos", -w1 / 2 - 0.5, -w1 / 2 + 0.5, -w1 / 2, w1 / 2, top, top + 1.4, P)
    box("pharos", w1 / 2 - 0.5, w1 / 2 + 0.5, -w1 / 2, w1 / 2, top, top + 1.4, P)
    for cx_, cy_ in ((-1, -1), (1, -1), (-1, 1), (1, 1)):         # Tritons blowing their conches at the four corners
        figure("bronze", cx_ * (w1 / 2 - 0.4), cy_ * (w1 / 2 - 0.4), top + 1.4, 6.0, P, pose=2)
    z = top
    # the second stage: eight-sided, slightly battered, its windows, its cornice
    r8, h2 = 9.4, 26.0
    lathe("pharos", 0, 0, [(r8 * 1.04, 0.0), (r8, h2)], segs=8, z0=z, F=P, smooth=False)
    lathe("pharos", 0, 0, [(r8 * 1.12, 0.0), (r8 * 1.12, 0.8), (r8 * 1.04, 1.1)], segs=8, z0=z, F=P, smooth=False)
    for k in range(8):
        th = 2 * math.pi * (k + 0.5) / 8; rf = r8 * math.cos(math.pi / 8)
        S = (P[0], P[1], P[2], P[3] + th + math.pi / 2)
        for row in range(2):
            window("window", S, 0.0, -rf * 1.0, z + 6.0 + row * 10.0 + (k % 2) * 3.0, 0.7, 1.5, lit=NIGHT and R.random() < 0.35)
    z += h2
    lathe("pharos", 0, 0, [(r8, 0.0), (r8 + 0.25, 0.35), (r8 + 0.25, 0.9), (r8 + 0.9, 1.2), (r8 + 0.9, 1.7), (r8 - 0.3, 1.9)], segs=8, z0=z, F=P, smooth=False)
    z += 1.9
    # the third stage: round, its band of mouldings, the lantern of eight columns round the fire, a dome, the god with his sceptre
    r3, h3 = 5.2, 9.0
    lathe("pharos", 0, 0, [(r3 * 1.03, 0.0), (r3, h3)], segs=40, z0=z, F=P)
    lathe("pharos", 0, 0, [(r3, h3), (r3 + 0.35, h3 + 0.3), (r3 + 0.35, h3 + 0.8), (r3 - 0.2, h3 + 1.0)], segs=40, z0=z, F=P)
    z += h3 + 1.0
    for k in range(8):
        a = 2 * math.pi * k / 8
        cyl_axis("marble_c", xf((4.2 * math.cos(a), 4.2 * math.sin(a), z), P), xf((4.2 * math.cos(a), 4.2 * math.sin(a), z + 6.5), P), 0.38, 12)
    fire_at = xf((0.0, 0.0, z + 2.0), P)
    for fz, fr, fh in ((0.6, 2.3, 1.3), (1.5, 1.9, 1.8), (2.6, 1.3, 1.9), (3.7, 0.7, 1.4)):
        blob("fire", (fire_at[0] + R.uniform(-0.2, 0.2), fire_at[1] + R.uniform(-0.2, 0.2), z + fz), (fr, fr, fh), sub=2, jitter=0.18)
    lathe("bronze", 0, 0, [(2.9, 0.0), (3.1, 0.5), (0.0, 0.6)], segs=24, z0=z, F=P)
    z += 6.5
    lathe("pharos", 0, 0, [(5.0, 0.0), (5.0, 0.7), (4.6, 0.9), (4.0, 1.6), (2.6, 2.6), (0.9, 3.3), (0.0, 3.4)], segs=40, z0=z, F=P)
    figure("gilt", 0.0, 0.0, z + 3.2, 7.2, P, pose=0)
    return fire_at

def stoa(F, x0, x1, depth, H, D, n, order="ion", upper=True, mat_wall="marble"):
    """a stoa in frame F, its colonnade along y=0 from x0 to x1, its back wall at y=depth: steps, columns, entablature, a back wall with
    its doors, an upper storey of windows set back, a tiled roof sloping back"""
    steps("marble", x0 - 0.8, x1 + 0.8, -2.2, 2.2, 0.0, 1.1, 4, F)
    box("marble", x0 - 0.8, x1 + 0.8, 0.0, depth + 0.6, 0.0, 1.1, F)
    ct = column_tpl(D, H, order, "marble_c")
    for i in range(n):
        place(ct, x0 + (x1 - x0) * i / (n - 1), 0.9 * D, 1.1, 0.0, F)
    box(mat_wall, x0, x1, depth, depth + 0.8, 1.1, 1.1 + H + 2.6 * D, F)
    for i in range(int((x1 - x0) / 9.0)):
        x = x0 + 4.5 + 9.0 * i
        box("glow" if NIGHT else "door", x - 1.1, x + 1.1, depth - 0.06, depth + 0.3, 1.1, 4.4, F)
    top = entablature(x0, x1, 0.0, depth, 1.1 + H, D, F)
    if upper:
        box(mat_wall, x0, x1, depth * 0.45, depth + 0.8, top, top + 5.0, F)
        for i in range(int((x1 - x0) / 4.5)):
            window("window", F, x0 + 2.25 + 4.5 * i, depth * 0.45, top + 1.4, 1.0, 2.0, frame="marble", lit=NIGHT and R.random() < 0.25)
        sweep_rect("marble", x0, x1, depth * 0.45, depth + 0.8, top + 5.0, [(0.0, 0.0), (0.3, 0.2), (0.3, 0.5), (0.0, 0.6)], F)
        ztop = top + 5.6
        prism_x("tile", [(depth * 0.45 - 0.8, ztop), (depth + 1.4, ztop), (depth + 1.4, ztop + 1.2), (depth * 0.7, ztop + 2.6)], x0 - 0.5, x1 + 0.5, F)
        prism_x("tile", [(-1.4, top + 0.2), (depth * 0.45, top + 0.2), (depth * 0.45, top + 2.2)], x0 - 0.5, x1 + 0.5, F)
    else:
        prism_x("tile", [(-1.4, top), (depth + 1.0, top), (depth + 1.0, top + 2.8)], x0 - 0.5, x1 + 0.5, F)
    return top

def house(x, y, w, d, h, rot, kind=0):
    """a whitewashed house: its block (each its own shade of lime), a parapet round its flat roof or a tiled roof, its windows and door on
    the faces toward the harbour, now and then an upper room set back, an awning or a little loggia"""
    F = (x, y, 0.0, rot); z0 = ZL; m = "stucco" if R.random() < 0.6 else "stucco2"
    box(m, -w / 2, w / 2, -d / 2, d / 2, z0 - 1.0, z0 + h, F)
    if kind == 0 or R.random() < 0.6:
        for side in ((-w / 2, w / 2, -d / 2, -d / 2 + 0.35), (-w / 2, w / 2, d / 2 - 0.35, d / 2), (-w / 2, -w / 2 + 0.35, -d / 2, d / 2), (w / 2 - 0.35, w / 2, -d / 2, d / 2)):
            box(m, side[0], side[1], side[2], side[3], z0 + h, z0 + h + 0.9, F)
        if R.random() < 0.4:
            box(m, -w / 2 + 1.0, -w / 2 + 1.0 + w * 0.4, -d / 2 + 1.5, d / 2 - 1.0, z0 + h, z0 + h + 3.0, F)
            window("window", F, -w / 2 + 1.0 + w * 0.2, -d / 2 + 1.5, z0 + h + 0.9, 0.9, 1.4, frame=m, lit=NIGHT and R.random() < 0.3)
    else:
        prism_x("tile", [(-d / 2 - 0.4, z0 + h), (d / 2 + 0.4, z0 + h), (0.0, z0 + h + d * 0.28)], -w / 2 - 0.4, w / 2 + 0.4, F)
    floors = max(1, int(h / 3.4))
    for f in range(floors):
        zz = z0 + 0.9 + f * 3.4 + (0.6 if f == 0 else 0.0)
        nwin = max(1, int(w / 3.2))
        for i in range(nwin):
            if R.random() < 0.82:
                window("window", F, -w / 2 + w * (i + 0.5) / nwin, -d / 2, zz, 0.85, 1.5, frame=m, depth=0.3, lit=NIGHT and R.random() < 0.22)
        nw2 = max(1, int(d / 3.4))
        for i in range(nw2):
            if R.random() < 0.6:
                S = (F[0], F[1], 0.0, rot - math.pi / 2)
                window("window", S, -d / 2 + d * (i + 0.5) / nw2, -w / 2, zz, 0.85, 1.5, frame=m, depth=0.3, lit=NIGHT and R.random() < 0.18)
    box("door", -0.8, 0.8, -d / 2 - 0.05, -d / 2 + 0.3, z0, z0 + 2.3, F)
    if R.random() < 0.25:
        prism_x("awning", [(-d / 2 - 1.8, z0 + 2.7), (-d / 2, z0 + 3.2), (-d / 2, z0 + 3.3), (-d / 2 - 1.8, z0 + 2.8)], -w / 4, w / 4, F)

def obelisk(x, y, z, h):
    """an obelisk of red granite on its plinth, its pyramidion gilt"""
    b = h * 0.1
    box("marble", x - b * 0.9, x + b * 0.9, y - b * 0.9, y + b * 0.9, z, z + b * 1.2, None)
    sweep_rect("marble", x - b * 0.9, x + b * 0.9, y - b * 0.9, y + b * 0.9, z + b * 1.2, [(0.0, 0.0), (0.15, 0.1), (0.15, 0.25), (0.0, 0.3)], None)
    z += b * 1.5
    frustum("redgranite", x, y, z, b, b * 0.66, h * 0.92, None)
    bm = bm_of("gilt"); t = b * 0.33; zt = z + h * 0.92
    base = [bm.verts.new(p) for p in ((x - t, y - t, zt), (x + t, y - t, zt), (x + t, y + t, zt), (x - t, y + t, zt))]
    ap = bm.verts.new((x, y, zt + h * 0.06))
    for i in range(4):
        bm.faces.new((base[i], base[(i + 1) % 4], ap))

def person(x, y, z):
    """a figure on the quay: a robe falling to the feet, a head under a cloth, now and then a load on the shoulder"""
    ht = R.uniform(1.58, 1.80); col = "robe%d" % R.randrange(5)
    lathe(col, x, y, [(0.26, 0.0), (0.24, ht * 0.45), (0.2, ht * 0.75), (0.16, ht * 0.82), (0.08, ht * 0.84)], segs=10, z0=z)
    blob("skin" if R.random() < 0.5 else col, (x, y, z + ht * 0.9), (0.11, 0.11, 0.13), sub=1)
    if R.random() < 0.2:
        box("robe1", x - 0.25, x + 0.25, y - 0.2, y + 0.2, z + ht * 0.95, z + ht * 1.15, None)

def ship(x, y, Lh, yaw, sail="furled", kind="merchant", sailmat="sail", wake=False):
    """a ship: its hull of shaped stations (the bilge round, the sheer rising to each end, the keel rising to stem and sternpost), the
    painted wale, the deck below its bulwarks, the sternpost curving into a goose's neck (a merchantman) or a bronze ram at the bow (a
    galley, with its oars), the mast, the yard, the sail furled along it or set and filled, the stays and shrouds; returns the stern's top"""
    F = (x, y, 0.0, yaw); mer = kind == "merchant"
    Bm = Lh * (0.27 if mer else 0.14); Dk = Lh * (0.10 if mer else 0.075); dr = Lh * (0.05 if mer else 0.035)
    n, m = 22, 12; rows = []
    bm = bm_of("hull")
    def st(i):
        t = i / n; u = 2 * t - 1
        half = max(0.06, Bm / 2 * max(0.0, 1 - abs(u) ** (2.6 if u > 0 else 2.0)) ** 0.62)
        zt = Dk + Lh * (0.045 if mer else 0.03) * abs(u) ** 2.2
        zb = -dr * max(0.0, 1 - abs(u) ** 3.2) - 0.05
        return u, half, zt, zb
    for i in range(n + 1):
        u, half, zt, zb = st(i); ring = []
        for k in range(m + 1):
            a = -math.pi / 2 + math.pi * k / m
            ring.append(bm.verts.new(xf((u * Lh / 2, half * math.sin(a), zt - (zt - zb) * (abs(math.cos(a)) ** 0.5)), F)))
        rows.append(ring)
    for i in range(n):
        for k in range(m):
            quad(bm, rows[i][k], rows[i + 1][k], rows[i + 1][k + 1], rows[i][k + 1], True)
    # the wale: a band of colour just below the gunwale, on both sides
    pm = "hullpaint" if R.random() < 0.6 else "hullblue"; bw = bm_of(pm)
    for sgn in (-1, 1):
        strip = []
        for i in range(1, n):
            u, half, zt, zb = st(i)
            y_ = sgn * (half + 0.04)
            strip.append((bw.verts.new(xf((u * Lh / 2, y_, zt - 0.25), F)), bw.verts.new(xf((u * Lh / 2, y_, zt - 0.25 - Lh * 0.018), F))))
        for j in range(len(strip) - 1):
            quad(bw, strip[j][0], strip[j + 1][0], strip[j + 1][1], strip[j][1], True)
    # the deck, below the bulwarks
    bd = bm_of("deck"); pts = []
    for i in range(1, n):
        u, half, zt, zb = st(i); pts.append((u * Lh / 2, -half * 0.94, min(zt, Dk + 0.3) - 0.55))
    for i in range(n - 1, 0, -1):
        u, half, zt, zb = st(i); pts.append((u * Lh / 2, half * 0.94, min(zt, Dk + 0.3) - 0.55))
    bd.faces.new([bd.verts.new(xf(p, F)) for p in pts])
    u, half, zt_s, zb = st(0)
    if mer:
        tube("gilt" if R.random() < 0.5 else pm, [xf(p, F) for p in ((-Lh / 2 + 0.2, 0, zt_s - 0.2), (-Lh / 2 - 0.7, 0, zt_s + 1.2), (-Lh / 2 - 0.6, 0, zt_s + 2.6),
                                                                 (-Lh / 2 + 0.2, 0, zt_s + 3.4), (-Lh / 2 + 0.9, 0, zt_s + 3.0))], lambda t: 0.34 - 0.18 * t, 8)
        box("deck", -Lh / 2 + 1.2, -Lh / 2 + 4.0, -Bm * 0.3, Bm * 0.3, Dk - 0.3, Dk + 1.4, F)      # the little deckhouse aft
        tube("mast", [xf(p, F) for p in ((Lh / 2 - 0.4, 0, Dk + 0.4), (Lh / 2 + 0.6, 0, Dk + 1.3), (Lh / 2 + 1.4, 0, Dk + 2.8))], 0.12, 6)   # the bowsprit
    else:
        u, half, zt_b, zb = st(n)
        bmr = bm_of("bronze"); tip = Vector(xf((Lh / 2 + 2.6, 0, 0.1), F))
        a_ = [bmr.verts.new(xf(p, F)) for p in ((Lh / 2 - 0.4, -0.45, 0.6), (Lh / 2 - 0.4, 0.45, 0.6), (Lh / 2 - 0.4, 0.45, -0.4), (Lh / 2 - 0.4, -0.45, -0.4))]
        tv = bmr.verts.new(tip)
        for j in range(4):
            bmr.faces.new((a_[j], a_[(j + 1) % 4], tv))
        tube(pm, [xf(p, F) for p in ((-Lh / 2 + 0.3, 0, zt_s - 0.2), (-Lh / 2 - 0.6, 0, zt_s + 1.5), (-Lh / 2 - 0.2, 0, zt_s + 3.0))], lambda t: 0.3 - 0.15 * t, 8)
        for sgn in (-1, 1):
            for i in range(int(Lh / 1.25)):
                xo = -Lh * 0.36 + Lh * 0.72 * i / max(1, int(Lh / 1.25) - 1)
                u = 2 * (xo / Lh + 0.5) - 1; half = Bm / 2 * max(0.0, 1 - abs(u) ** 2.4) ** 0.62
                p0 = xf((xo, sgn * (half - 0.3), Dk + 0.2), F); p1 = xf((xo - 0.6, sgn * (half + 4.6), -0.25), F)
                cyl_axis("oar", p0, p1, 0.06, 5)
    if sail == "nomast":
        return xf((-Lh / 2 + 1.0, 0.0, zt_s + 0.6), F)
    # the mast, the yard (its ends drooping a little), the sail
    xm = Lh * 0.06; Hm = Lh * (0.66 if mer else 0.5)
    cyl_axis("mast", xf((xm, 0, Dk - 0.6), F), xf((xm, 0, Dk + Hm), F), 0.22 if mer else 0.16, 10)
    zy = Dk + Hm - 1.0; ly = Bm * (2.7 if mer else 2.4)
    tube("mast", [xf((xm, ly / 2 * s_, zy - 0.35 * abs(s_) ** 2), F) for s_ in (-1.0, -0.5, 0.0, 0.5, 1.0)], 0.13, 6)
    if sail == "furled":
        tube(sailmat, [xf((xm + 0.15, ly / 2 * s_ * 0.92, zy - 0.45 - 0.35 * abs(s_) ** 2), F) for s_ in (-1.0, -0.66, -0.33, 0.0, 0.33, 0.66, 1.0)],
             lambda t: 0.22 + 0.2 * math.sin(math.pi * t), 8)
    else:
        bs = bm_of(sailmat); nu, nv = 10, 8; hs = Hm * 0.62; grid = []
        for j in range(nv + 1):
            v = j / nv; row = []
            for i in range(nu + 1):
                uu = i / nu; s_ = 2 * uu - 1
                belly = Lh * 0.075 * math.sin(math.pi * uu) * math.sin(math.pi * (0.15 + 0.8 * v))
                row.append(bs.verts.new(xf((xm + 0.25 + belly, ly / 2 * s_ * (0.96 - 0.05 * v), zy - 0.4 - 0.35 * abs(s_) ** 2 * (1 - v) - hs * v + 0.25 * math.sin(math.pi * uu) * v), F)))
            grid.append(row)
        for j in range(nv):
            for i in range(nu):
                quad(bs, grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i], True)
        for s_ in (-1, 1):       # the sheets, from the sail's lower corners down to the deck aft
            cyl_axis("rope", Vector(grid[nv][0 if s_ < 0 else nu].co), xf((-Lh * 0.2, s_ * Bm * 0.45, Dk + 0.2), F), 0.03, 4)
    top = xf((xm, 0, Dk + Hm), F)
    cyl_axis("rope", top, xf((Lh / 2 + (1.4 if mer else 0.2), 0, Dk + (2.8 if mer else 0.6)), F), 0.035, 4)
    cyl_axis("rope", top, xf((-Lh / 2 + 0.5, 0, zt_s), F), 0.035, 4)
    for s_ in (-1, 1):
        for dx in (-0.8, 0.8):
            cyl_axis("rope", top, xf((xm + dx, s_ * Bm * 0.47, Dk + 0.2), F), 0.03, 4)
    return xf((-Lh / 2 + 1.0, 0.0, zt_s + 0.6), F)

def boat(x, y, Lh, yaw):
    """a small rowing boat, its two oars shipped"""
    F = (x, y, 0.0, yaw); Bm = Lh * 0.3; Dk = 0.55; n, m = 10, 8; bm = bm_of("hull"); rows = []
    for i in range(n + 1):
        u = 2 * i / n - 1; half = max(0.04, Bm / 2 * max(0.0, 1 - abs(u) ** 2.2) ** 0.6); zt = Dk + 0.25 * abs(u) ** 2; zb = -0.25 * max(0.0, 1 - abs(u) ** 3)
        rows.append([bm.verts.new(xf((u * Lh / 2, half * math.sin(-math.pi / 2 + math.pi * k / m), zt - (zt - zb) * abs(math.cos(-math.pi / 2 + math.pi * k / m)) ** 0.5), F)) for k in range(m + 1)])
    for i in range(n):
        for k in range(m):
            quad(bm, rows[i][k], rows[i + 1][k], rows[i + 1][k + 1], rows[i][k + 1], True)
    for s_ in (-1, 1):
        cyl_axis("oar", xf((0.2, s_ * Bm * 0.4, Dk), F), xf((-Lh * 0.45, s_ * Bm * 0.2, Dk + 0.1), F), 0.04, 5)

# ------------------------------------------------------------------ the scene
def inside(poly, x, y):
    c = False; n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c
def on_land(poly, x, y, w, d, rot, margin=4.0):
    c_, s_ = math.cos(rot), math.sin(rot)
    return all(inside(poly, x + c_ * px - s_ * py, y + s_ * px + c_ * py) for px in (-w / 2 - margin, w / 2 + margin) for py in (-d / 2 - margin, d / 2 + margin))
ZL = 2.4          # the quays and the city's streets above the water
LIGHTS = []
# the water, out to the sea's horizon
box("sea", -6000.0, 6000.0, -200.0, 12000.0, -0.2, 0.0, None)
# the city's shore on the left, and the Museion's quay running out into the harbour before it (the water at the eye's feet)
SHORE = [(-170.0, -90.0), (-130.0, 60.0), (-100.0, 150.0), (-80.0, 214.0), (-24.0, 226.0), (30.0, 224.0), (36.0, 262.0), (33.0, 302.0),
         (-22.0, 318.0), (-58.0, 372.0), (-98.0, 436.0), (-160.0, 470.0), (-320.0, 500.0), (-900.0, 540.0), (-900.0, -90.0)]
prism_z("quay", SHORE, -4.0, ZL - 0.05, None)
prism_z("paving", SHORE, ZL - 0.05, ZL, None)
for i in range(len(SHORE) - 3):          # steps down into the water here and there along the quay
    (xa, ya), (xb, yb) = SHORE[i], SHORE[i + 1]
    if math.hypot(xb - xa, yb - ya) < 30.0:
        continue
    for f in (0.3, 0.7):
        cx_, cy_ = xa + (xb - xa) * f, ya + (yb - ya) * f; ang = math.atan2(yb - ya, xb - xa)
        S = (cx_, cy_, 0.0, ang)
        for k in range(6):
            box("quay", -3.0, 3.0, -0.1 - 0.45 * (6 - k), 0.0, -0.6, ZL * (k + 1) / 6, S)
# the Museion and its Library at the head of the quay: an Ionic temple front facing the harbour between its stoas
LIB = (-2.6, 255.0, ZL, 0.0)
temple(LIB, 23.0, 34.0, 6, 10.2, 1.12, 2.8, "ion", porch_depth=11.0, pitch=14.0)
tick("library")
SL = xf((-15.5, 6.0, 0.0), LIB); stoa((SL[0], SL[1], ZL, LIB[3]), -52.0, 0.0, 9.0, 7.2, 0.8, 13, upper=True)
SR = xf((15.0, 6.0, 0.0), LIB); stoa((SR[0], SR[1], ZL, LIB[3]), 0.0, 16.0, 9.0, 7.2, 0.8, 5, upper=True)
tick("stoas")
for sx in (-17.0, 17.0):
    p = xf((sx, -13.0, 0.0), LIB); obelisk(p[0], p[1], ZL, 17.0)
for k in range(5):
    p = xf((-8.0 + 4.0 * k, -9.0, 0.0), LIB)
    podium(-0.8, 0.8, -0.8, 0.8, 2.2, (p[0], p[1], ZL, LIB[3]), mat="marble", trim="marble")
    figure("bronze" if k % 2 else "marble_c", 0.0, 0.0, 2.2, 2.6, (p[0], p[1], ZL, LIB[3]), pose=k % 3)
NP = 0
for i in range(400):
    x_ = R.uniform(-44.0, 28.0); y_ = R.uniform(229.0, 247.5)
    if abs(x_ + 2.6) < 14.0 and y_ > 238.0:
        continue
    if not inside(SHORE, x_ + 1.0, y_ - 1.0):
        continue
    person(x_, y_, ZL); NP += 1
    if NP >= 46:
        break
tick("quay %d people" % NP)
# the Serapeum on its height behind, the city of whitewashed houses
SER = (-196.0, 430.0, ZL + 13.0, 0.0)
frustum("quay", -196.0, 444.0, 0.0, 74.0, 68.0, ZL + 13.0, None)
steps("marble", -12.0, 12.0, -24.0, 24.0, 0.0, ZL + 13.0, 26, (-196.0, 410.0, 0.0, 0.0))
temple(SER, 26.0, 40.0, 6, 13.0, 1.4, 3.6, "cor", porch_depth=13.0, pitch=14.0)
tick("serapeum")
NH = 0
for gx in range(-12, 1):
    for gy in range(-4, 16):
        x = -66.0 + gx * 21.0 + R.uniform(-5.0, 5.0); y = 140.0 + gy * 22.0 + R.uniform(-5.0, 5.0)
        if math.hypot(x - (-196.0), y - 444.0) < 52.0:
            continue
        if -80.0 < x < 40.0 and 200.0 < y < 330.0:      # the Museion's quarter keeps its own ground
            continue
        w_, d_, r_ = R.uniform(9.0, 16.0), R.uniform(8.0, 13.0), math.radians(R.uniform(-8, 8))
        if not on_land(SHORE, x, y, w_, d_, r_, 6.0):
            continue
        house(x, y, w_, d_, R.choice((6.8, 6.8, 10.2, 10.2, 13.6)), r_, kind=R.randrange(2))
        NH += 1
tick("houses %d" % NH)
# the island of Pharos: its shore of tumbled stones, a strip of houses, the lighthouse on its court at the eastern tip
ISL = [(-900.0, 500.0), (-300.0, 502.0), (-100.0, 498.0), (-12.0, 492.0), (-2.0, 446.0), (88.0, 436.0), (96.0, 522.0),
       (40.0, 534.0), (-120.0, 548.0), (-400.0, 588.0), (-900.0, 628.0)]
prism_z("rock", ISL, -4.0, 1.6, None)
for i in range(len(ISL) - 2):
    (xa, ya), (xb, yb) = ISL[i], ISL[i + 1]
    seg = math.hypot(xb - xa, yb - ya); nb = int(seg / 2.4)
    for k in range(nb):
        f = (k + R.random()) / nb; cx_, cy_ = xa + (xb - xa) * f, ya + (yb - ya) * f
        s = R.uniform(1.0, 2.4)
        blob("rock", (cx_ + R.uniform(-1.5, 1.5), cy_ + R.uniform(-2.5, 0.5), R.uniform(-0.4, 0.4)), (s, s * R.uniform(0.7, 1.2), s * R.uniform(0.45, 0.8)), sub=1, jitter=0.22, rot=R.uniform(0, 6.28))
PH_ = (envf("PHX", "31.5"), envf("PHY", "478"), 0.0, math.radians(envf("PHAROSYAW", "30")))
FIRE = pharos(PH_)
for k in range(150):
    t = k / 150.0; side = int(t * 4); f = t * 4 - side
    lx, ly = ((-44.0 + 88.0 * f, -45.0), (45.0, -44.0 + 88.0 * f), (44.0 - 88.0 * f, 45.0), (-45.0, 44.0 - 88.0 * f))[side]
    p = xf((lx + R.uniform(-1.5, 1.5), ly + R.uniform(-1.5, 1.5), R.uniform(-0.5, 0.3)), PH_); s = R.uniform(1.2, 2.8)
    blob("rock", p, (s, s * R.uniform(0.7, 1.2), s * R.uniform(0.45, 0.75)), sub=1, jitter=0.22, rot=R.uniform(0, 6.28))
tick("pharos")
NI = 0
for i in range(120):
    x = R.uniform(-420.0, -20.0); y = R.uniform(506.0, 548.0) + (0.0 if x > -120 else 0.12 * (-120.0 - x))
    w_, d_, r_ = R.uniform(8.0, 13.0), R.uniform(7.0, 11.0), math.radians(R.uniform(-10, 10))
    if not on_land(ISL, x, y, w_, d_, r_, 3.0):
        continue
    house(x, y, w_, d_, R.choice((6.8, 6.8, 10.2)), r_, kind=R.randrange(2)); NI += 1
    if NI >= 40:
        break
tick("island %d" % NI)
# the Lochias on the right: the palaces' quay, a stoa and a small temple of Isis among palms
LOC = [(72.0, -90.0), (76.0, 140.0), (92.0, 250.0), (122.0, 330.0), (166.0, 386.0), (214.0, 410.0), (900.0, 410.0), (900.0, -90.0)]
prism_z("quay", LOC, -4.0, ZL - 0.05, None)
prism_z("paving", LOC, ZL - 0.05, ZL, None)
stoa((96.0, 120.0, ZL, math.radians(-96.0)), -40.0, 40.0, 9.0, 7.2, 0.8, 16, upper=True)
temple((150.0, 330.0, ZL, math.radians(-60.0)), 16.0, 24.0, 4, 8.6, 0.95, 2.4, "ion", porch_depth=8.0, pitch=14.0)
tick("lochias")
# the ships: merchantmen at anchor and at the quays, a galley under oars, ships coming in under sail, rowing boats
STERNS = []
STERNS.append(ship(74.0, 138.0, 24.0, math.radians(58.0), "furled"))
STERNS.append(ship(30.0, 150.0, 28.0, math.radians(122.0), "furled"))
STERNS.append(ship(-62.0, 168.0, 34.0, math.radians(8.0), "nomast", kind="galley"))
STERNS.append(ship(76.0, 320.0, 27.0, math.radians(206.0), "set", sailmat="sail"))
STERNS.append(ship(-70.0, 418.0, 22.0, math.radians(100.0), "furled"))
STERNS.append(ship(126.0, 520.0, 30.0, math.radians(195.0), "set", sailmat="sail_red"))
STERNS.append(ship(52.0, 262.0, 25.0, math.radians(84.0), "furled"))
STERNS.append(ship(-96.0, 120.0, 26.0, math.radians(30.0), "furled"))
for bx, by, bl, byaw in ((6.0, 86.0, 6.0, 30.0), (-14.0, 160.0, 5.5, 140.0), (18.0, 200.0, 6.5, 95.0), (44.0, 110.0, 6.0, 20.0), (64.0, 190.0, 5.0, 120.0)):
    boat(bx, by, bl, math.radians(byaw))
tick("ships")
# the palms and the cypresses: along the Museion's quay, in the city, on the island and the Lochias
PALMS = bpy.data.collections.new("palms"); HIDE.children.link(PALMS)
for i in range(8):
    L.palm_mesh("palm%d" % i, random.Random(300 + i), R.uniform(10.0, 15.0), PALM_MATS, PALMS, i)
PP = []
def palm_at(x, y, z, s=1.0):
    PP.append(((x, y, z), (0, 0, R.uniform(0, 6.28)), (s,) * 3, R.randrange(8)))
for x in (-40.0, -33.0, 22.0, 28.0):
    palm_at(x, 236.0 + R.uniform(-2.0, 2.0), ZL, R.uniform(0.85, 1.05))
for i in range(60):
    x = R.uniform(-260.0, -60.0); y = R.uniform(120.0, 480.0)
    if inside(SHORE, x, y) and not (-80.0 < x < 40.0 and 200.0 < y < 330.0):
        palm_at(x, y, ZL, R.uniform(0.85, 1.15))
for i in range(80):
    x = R.uniform(-380.0, 0.0); y = R.uniform(500.0, 560.0)
    if inside(ISL, x, y):
        palm_at(x, y, 1.6, R.uniform(0.8, 1.1))
for i in range(60):
    x = R.uniform(80.0, 240.0); y = R.uniform(-40.0, 400.0)
    if inside(LOC, x - 6.0, y) and inside(LOC, x + 6.0, y):
        palm_at(x, y, ZL, R.uniform(0.85, 1.15))
L.instancer("inst_palms", PP, PALMS, COLL, coll_mode=True)
for i in range(30):
    x = R.uniform(-240.0, -80.0); y = R.uniform(240.0, 460.0)
    if inside(SHORE, x, y) and math.hypot(x + 196.0, y - 444.0) > 45.0:
        plant("c", x, y, ZL, R.uniform(11.0, 16.0))
tick("plants %d palms" % len(PP))
# by Night: the lighthouse's fire, the quays' torches, lanterns on the ships, the Library's porch lit
if NIGHT:
    LIGHTS.append((tuple(Vector(FIRE) + Vector((0, 0, 1.8))), envf("BEACON", "36000"), (1.0, 0.42, 0.1), 2.0))
    for (xa, ya), (xb, yb) in ((SHORE[3], SHORE[4]), (SHORE[4], SHORE[5]), (SHORE[5], SHORE[6]), (SHORE[1], SHORE[2]), (SHORE[2], SHORE[3])):
        n_ = max(1, int(math.hypot(xb - xa, yb - ya) / 14.0))
        for k in range(n_):
            f = (k + 0.5) / n_; x, y = xa + (xb - xa) * f, ya + (yb - ya) * f + 1.5
            if not inside(SHORE, x, y):
                x -= 1.5
            cyl_axis("bronze", (x, y, ZL), (x, y, ZL + 2.6), 0.07, 6); blob("flame", (x, y, ZL + 2.85), (0.16, 0.16, 0.3), sub=1, jitter=0.1)
            LIGHTS.append(((x, y, ZL + 3.2), 420.0, (1.0, 0.56, 0.22), 0.3))
    for p in STERNS:
        blob("flame", (p[0], p[1], p[2] + 0.3), (0.12, 0.12, 0.16), sub=1); LIGHTS.append(((p[0], p[1], p[2] + 0.6), 90.0, (1.0, 0.6, 0.3), 0.2))
    p = xf((0.0, 6.0, 9.0), LIB); LIGHTS.append((p, 5200.0, (1.0, 0.6, 0.28), 2.0))
    p = xf((0.0, 6.0, 12.0), SER); LIGHTS.append((p, 7000.0, (1.0, 0.6, 0.28), 2.0))
tick("lights")

# ------------------------------------------------------------------ the meshes
for mat, bm in BMS.items():
    me = bpy.data.meshes.new(mat); bm.to_mesh(me); bm.free(); me.materials.append(M[mat])
    ob = bpy.data.objects.new(mat, me); COLL.objects.link(ob)
    if mat in ("glow", "flame", "fire", "winglow"):
        ob.visible_shadow = False
BMS.clear()
tick("meshes")

# ------------------------------------------------------------------ the sky the water mirrors: the very photograph composed behind it
def world_photo(path, az, de, strength, night):
    world = bpy.data.worlds.new("world"); SC.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
    wo = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); wn.links.new(bg.outputs[0], wo.inputs[0])
    tc = wn.nodes.new("ShaderNodeTexCoord"); mp = wn.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (math.radians(de), 0.0, -math.radians(az - 90.0))
    wn.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    tx = wn.nodes.new("ShaderNodeTexEnvironment"); tx.image = bpy.data.images.load(path); wn.links.new(mp.outputs[0], tx.inputs["Vector"])
    col = tx.outputs["Color"]
    if night:     # the moon kept bright (the photograph clips it at white), so its path shows on the water
        bw = wn.nodes.new("ShaderNodeRGBToBW"); wn.links.new(col, bw.inputs[0])
        mr = wn.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value = 0.9; mr.inputs[2].default_value = 1.0
        mr.inputs[3].default_value = 1.0; mr.inputs[4].default_value = envf("MOONBOOST", "30.0"); wn.links.new(bw.outputs[0], mr.inputs[0])
        mu = wn.nodes.new("ShaderNodeMix"); mu.data_type = "RGBA"; mu.blend_type = "MULTIPLY"; mu.inputs[0].default_value = 1.0
        wn.links.new(col, mu.inputs[6]); wn.links.new(mr.outputs[0], mu.inputs[7]); col = mu.outputs[2]
    wn.links.new(col, bg.inputs[0]); bg.inputs[1].default_value = strength
    return world
if not NIGHT:
    world = world_photo(DAYSKY, envf("DAYAZ", "150"), 0.0, envf("SKYSTR", "0.9"), False)
else:
    world = world_photo(os.path.join(SKIES, "solitude_night_mirror.jpg"), envf("NIGHTAZ", "297.4"), envf("NIGHTDE", "23.76"), envf("NIGHTSKY", "0.22"), True)
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH, EL = math.radians(envf("SUNTURN", "62" if not NIGHT else "0.0")), math.radians(envf("SUNEL", "27" if not NIGHT else "15.94"))
if not NIGHT:
    sv = Vector((-math.sin(TH) * math.cos(EL), -math.cos(TH) * math.cos(EL), math.sin(EL)))
    sun.energy = envf("SUNSTR", "5.2"); sun.angle = math.radians(0.6); sun.color = (1.0, 0.87, 0.70)
else:     # the moon: in front of the eye, where the photograph's moon stands
    sv = Vector((math.sin(TH) * math.cos(EL), math.cos(TH) * math.cos(EL), math.sin(EL)))
    sun.energy = envf("MOONSTR", "0.5"); sun.angle = math.radians(0.6); sun.color = (0.70, 0.78, 1.0)
so.rotation_euler = (-sv).to_track_quat("-Z", "Y").to_euler()
for i, (p, e, c, sz) in enumerate(LIGHTS):
    lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = e * envf("LAMPK", "1.0"); lt.color = c; lt.shadow_soft_size = sz
    lo = bpy.data.objects.new("l%d" % i, lt); COLL.objects.link(lo); lo.location = p
world.mist_settings.start = envf("MISTSTART", "150"); world.mist_settings.depth = envf("MISTDEPTH", "1600"); world.mist_settings.falloff = "LINEAR"

# ------------------------------------------------------------------ the eye
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.5; cam.clip_end = 14000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
co.location = (envf("CAMX", "0"), envf("CAMY", "0"), envf("CAMZ", "7.0")); cam.angle = math.radians(envf("FOV", "54"))
co.rotation_euler = (math.radians(90.0 + envf("PITCH", "6.0")), 0.0, math.radians(envf("TURN", "0")))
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
print("FIRE AT", tuple(round(c, 1) for c in FIRE))
tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
print("RENDERED", OUT)
