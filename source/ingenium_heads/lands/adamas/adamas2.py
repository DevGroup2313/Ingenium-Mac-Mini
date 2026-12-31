"""Adamas: the glacier lagoon on its real ground (Jokulsarlon and Breidamerkurjokull, Iceland), a preview (30 December 2026).

The second making: the mountains, the glacier and the lagoon are the real ground, from the Copernicus DEM GLO-30 (dem_prep.py writes
jokulsarlon.npz; heights raised by EXAG, 1.35 by default, as a far landscape is often drawn); the beach, its ice and the bergs are
modelled as before. The eye: CAMX, CAMY (metres from 64.050 N, 16.200 W), AZ (degrees from north, clockwise).

Her words (30 December 2026): "I don't want the Adamas page to be left out, I want it to also get a new landscape but keep the northern
lights and diamond ... I want it done for both Ingenium and Phaistos".

A real 3D scene, built by this script in Blender 4.5 (Cycles): on the black volcanic sand of the beach, clear ice washed up like cut
stones; beyond, the lagoon with its icebergs, some banded with ash; behind, the glacier's tongue breaking into the water, its dark moraine
stripes running back to the snow mountains and the ice cap. A reconstruction in spirit: the distances are drawn closer than they are.

The sky is left clear (film transparent): the head's own sky, its northern lights and its diamond stay as they are, and the land, the
water and the ice stand in front of that sky. The world's light is the head's own sky (APP: ing, phx_sky or phx_blush), so the lagoon
mirrors the sky that stands above it. A mist pass is written beside the picture (<out>_mist####.png).

usage: blender -b -P adamas2.py -- out.png W H SAMPLES day|night [ing|phx_sky|phx_blush]
Textures: Poly Haven (public domain, CC0), fetched by get_adamas_assets.py into /home/user/tools/assets/tex."""
import bpy, bmesh, math, os, random, sys, time
import numpy as np
from mathutils import Vector, noise as mnoise

argv = sys.argv[sys.argv.index("--") + 1:]
OUT, RW, RH, SAMP, MODE = argv[0], int(argv[1]), int(argv[2]), int(argv[3]), argv[4]
APP = argv[5] if len(argv) > 5 else "ing"
NIGHT = MODE == "night"
TEX = "/home/user/tools/assets/tex"
T0 = time.time()
def envf(k, d): return float(os.environ.get(k, d))
def tick(s): print("[%6.1fs] %s" % (time.time() - T0, s), flush=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene; COLL = SC.collection
R = random.Random(int(envf("SEED", "7")))

# ------------------------------------------------------------------ materials
def img(name, nc=False):
    im = bpy.data.images.load(os.path.join(TEX, name), check_existing=True)
    if nc: im.colorspace_settings.name = "Non-Color"
    return im

def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bs = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(bs.outputs[0], out.inputs[0]); return m, nt, bs

def ocoord(nt, scale, kind="Object"):
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale); nt.links.new(tc.outputs[kind], mp.inputs[0]); return mp.outputs[0]

def tbox(nt, name, vec, nc=False, blend=0.3):
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img(name, nc); t.projection = "BOX"; t.projection_blend = blend
    nt.links.new(vec, t.inputs[0]); return t

def node(nt, kind, **inp):
    n = nt.nodes.new(kind)
    for k, v in inp.items(): n.inputs[k].default_value = v
    return n

def mix(nt, fac, a, b, blend="MIX"):
    m = nt.nodes.new("ShaderNodeMix"); m.data_type = "RGBA"; m.blend_type = blend
    for (sock, v) in ((0, fac), (6, a), (7, b)):
        if isinstance(v, (int, float)): m.inputs[sock].default_value = v
        elif isinstance(v, tuple): m.inputs[sock].default_value = v
        else: nt.links.new(v, m.inputs[sock])
    return m.outputs[2]

def mixf(nt, fac, a, b):
    m = nt.nodes.new("ShaderNodeMix"); m.data_type = "FLOAT"
    for (sock, v) in ((0, fac), (2, a), (3, b)):
        if isinstance(v, (int, float)): m.inputs[sock].default_value = v
        else: nt.links.new(v, m.inputs[sock])
    return m.outputs[0]

def mrange(nt, src, a, b, c=0.0, d=1.0, smooth=True):
    m = nt.nodes.new("ShaderNodeMapRange"); m.interpolation_type = "SMOOTHSTEP" if smooth else "LINEAR"
    m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[3].default_value, m.inputs[4].default_value = a, b, c, d
    nt.links.new(src, m.inputs[0]); return m.outputs[0]

def math_(nt, op, a, b=0.0):
    m = nt.nodes.new("ShaderNodeMath"); m.operation = op
    for i, v in enumerate((a, b)):
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: nt.links.new(v, m.inputs[i])
    return m.outputs[0]

def normal_map(nt, tex, strength):
    nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = strength; nt.links.new(tex.outputs[0], nm.inputs["Color"]); return nm.outputs[0]

def mat_sand():
    """the black volcanic sand: dark and fine, glistening where the lagoon has wetted it"""
    m, nt, bs = new_mat("sand"); v = ocoord(nt, 0.45)
    d = tbox(nt, "coast_sand_05_diff.jpg", v); n = tbox(nt, "coast_sand_05_nor.jpg", v, True); r = tbox(nt, "coast_sand_05_rough.jpg", v, True)
    hs = node(nt, "ShaderNodeHueSaturation", Saturation=0.18, Value=0.34); nt.links.new(d.outputs[0], hs.inputs["Color"])
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Position"], sep.inputs[0])
    wet = mrange(nt, sep.outputs[2], 0.20, 0.02)                      # 1 at the water's edge, 0 a hand's breadth above it
    col = mix(nt, wet, hs.outputs[0], (0.012, 0.012, 0.013, 1.0), "MULTIPLY")
    col = mix(nt, math_(nt, "MULTIPLY", wet, 0.55), hs.outputs[0], col)
    nt.links.new(col, bs.inputs["Base Color"])
    rr = mrange(nt, r.outputs[0], 0.0, 1.0, 0.62, 0.95, False)
    nt.links.new(mixf(nt, wet, rr, 0.12), bs.inputs["Roughness"])
    nt.links.new(normal_map(nt, n, 0.9), bs.inputs["Normal"])
    return m

def mat_ice(name, clear, ash=0.0, deep=0.0):
    """ice: clear stones on the beach, white and blue bergs in the lagoon; some banded with the volcanoes' ash"""
    m, nt, bs = new_mat(name); v = ocoord(nt, 1.0)
    nz = node(nt, "ShaderNodeTexNoise", Scale=2.2, Detail=6.0, Roughness=0.62); nt.links.new(v, nz.inputs["Vector"])
    white, blue = (0.90, 0.965, 0.99, 1.0), (0.42 - 0.2 * deep, 0.78 - 0.2 * deep, 0.95, 1.0)
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.35
    body = mix(nt, mrange(nt, lw.outputs["Facing"], 0.15, 0.95), blue, white)          # bluer where one looks into the ice
    body = mix(nt, math_(nt, "MULTIPLY", nz.outputs["Fac"], 0.35), body, blue)
    if ash > 0:                                                                          # bands of ash laid in the ice as it formed
        tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs[0])
        wv = node(nt, "ShaderNodeTexWave", Scale=0.55, Distortion=4.0, Detail=3.0); wv.wave_type = "BANDS"; wv.bands_direction = "Z"
        nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
        band = mrange(nt, wv.outputs["Fac"], 0.80, 0.97, 0.0, ash)
        body = mix(nt, band, body, (0.035, 0.034, 0.036, 1.0))
    nt.links.new(body, bs.inputs["Base Color"])
    rough = mrange(nt, nz.outputs["Fac"], 0.3, 0.7, 0.03 if clear else 0.10, 0.16 if clear else 0.42)
    nt.links.new(rough, bs.inputs["Roughness"])
    bs.inputs["IOR"].default_value = 1.31
    bs.inputs["Transmission Weight"].default_value = 0.94 if clear else 0.30
    bs.inputs["Subsurface Weight"].default_value = 0.06 if clear else 0.45
    bs.inputs["Subsurface Radius"].default_value = (0.18, 0.55, 1.0)
    bs.inputs["Subsurface Scale"].default_value = 0.25 if clear else 1.4
    bmp = node(nt, "ShaderNodeBump", Strength=0.10 if clear else 0.25, Distance=0.05); nt.links.new(nz.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs[0], bs.inputs["Normal"])
    return m

def mat_water():
    """the lagoon: milky with the glacier's flour, still, mirroring the sky and the ice"""
    m, nt, bs = new_mat("water")
    bs.inputs["Base Color"].default_value = (0.020, 0.050, 0.058, 1.0) if not NIGHT else (0.010, 0.020, 0.028, 1.0)
    bs.inputs["Roughness"].default_value = 0.035; bs.inputs["IOR"].default_value = 1.33
    v = ocoord(nt, 1.0, "Object")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.35, 0.9, 1.0); nt.links.new(v, mp.inputs[0])
    nz = node(nt, "ShaderNodeTexNoise", Scale=1.6, Detail=8.0, Roughness=0.55); nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Position"], sep.inputs[0])
    far = mrange(nt, sep.outputs[1], 30.0, 900.0, 0.06, 0.006, False)                 # ripples near, glass far
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Distance"].default_value = 0.2
    nt.links.new(far, bmp.inputs["Strength"]); nt.links.new(nz.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs[0], bs.inputs["Normal"])
    return m

def mat_land(name):
    """the mountains and the moraine: dark basalt, moss low down, snow where the slope lets it lie"""
    m, nt, bs = new_mat(name)
    v = ocoord(nt, 1.0 / 28.0)
    rd = tbox(nt, "rock_face_03_diff.jpg", v); rn = tbox(nt, "rock_face_03_nor.jpg", v, True)
    rock = node(nt, "ShaderNodeHueSaturation", Saturation=0.22, Value=0.46); nt.links.new(rd.outputs[0], rock.inputs["Color"])
    md = tbox(nt, "aerial_rocks_02_diff.jpg", ocoord(nt, 1.0 / 60.0))
    moss = node(nt, "ShaderNodeHueSaturation", Saturation=0.55, Value=0.42); nt.links.new(md.outputs[0], moss.inputs["Color"])
    sd = tbox(nt, "snow_02_diff.jpg", ocoord(nt, 1.0 / 18.0)); sn = tbox(nt, "snow_02_nor.jpg", ocoord(nt, 1.0 / 18.0), True)
    snow = mix(nt, 0.82, sd.outputs[0], (0.93, 0.955, 0.985, 1.0))
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nsep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Normal"], nsep.inputs[0])
    big = node(nt, "ShaderNodeTexNoise", Scale=0.0016, Detail=6.0, Roughness=0.6); nt.links.new(geo.outputs["Position"], big.inputs["Vector"])
    hz = math_(nt, "ADD", sep.outputs[2], math_(nt, "MULTIPLY", math_(nt, "SUBTRACT", big.outputs["Fac"], 0.5), 520.0))
    lie = mrange(nt, nsep.outputs[2], 0.80, 0.93)                                     # snow lies where the slope is gentle
    high = mrange(nt, hz, 120.0, 520.0)                                                # and more of it higher up
    snowf = math_(nt, "MINIMUM", math_(nt, "MULTIPLY", lie, math_(nt, "ADD", high, 0.25)), 1.0)
    low = mrange(nt, hz, 260.0, 40.0)
    ground = mix(nt, math_(nt, "MULTIPLY", low, mrange(nt, nsep.outputs[2], 0.45, 0.85)), rock.outputs[0], moss.outputs[0])
    col = mix(nt, snowf, ground, snow)
    nt.links.new(col, bs.inputs["Base Color"])
    nt.links.new(mixf(nt, snowf, 0.86, 0.55), bs.inputs["Roughness"])
    bs.inputs["Subsurface Weight"].default_value = 0.0
    nrm = nt.nodes.new("ShaderNodeMix"); nrm.data_type = "VECTOR"; nt.links.new(snowf, nrm.inputs[0])
    nt.links.new(normal_map(nt, rn, 1.0), nrm.inputs[4]); nt.links.new(normal_map(nt, sn, 0.6), nrm.inputs[5])
    nt.links.new(nrm.outputs[1], bs.inputs["Normal"])
    return m

def mat_glacier():
    """the glacier: white and blue, crevassed, its dark moraine stripes running down the flow"""
    m, nt, bs = new_mat("glacier")
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nsep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Normal"], nsep.inputs[0])
    st = nt.nodes.new("ShaderNodeCombineXYZ"); nt.links.new(math_(nt, "MULTIPLY", sep.outputs[0], 1.0 / 420.0), st.inputs[0])
    nt.links.new(math_(nt, "MULTIPLY", sep.outputs[1], 1.0 / 5200.0), st.inputs[1])
    stripes = node(nt, "ShaderNodeTexNoise", Scale=3.0, Detail=3.0, Roughness=0.5); nt.links.new(st.outputs[0], stripes.inputs["Vector"])
    stripe = mrange(nt, stripes.outputs["Fac"], 0.54, 0.60)
    cr = nt.nodes.new("ShaderNodeCombineXYZ"); nt.links.new(math_(nt, "MULTIPLY", sep.outputs[0], 1.0 / 260.0), cr.inputs[0])
    nt.links.new(math_(nt, "MULTIPLY", sep.outputs[1], 1.0 / 26.0), cr.inputs[1])
    crev = node(nt, "ShaderNodeTexNoise", Scale=1.0, Detail=4.0, Roughness=0.6); nt.links.new(cr.outputs[0], crev.inputs["Vector"])
    cf = mrange(nt, crev.outputs["Fac"], 0.30, 0.22)                                 # the crevasses' blue shadow
    face = mrange(nt, nsep.outputs[2], 0.35, 0.10)                                   # the calving front: blue ice
    ice = mix(nt, math_(nt, "MAXIMUM", cf, face), (0.86, 0.92, 0.97, 1.0), (0.30, 0.62, 0.86, 1.0))
    col = mix(nt, math_(nt, "MULTIPLY", stripe, 0.88), ice, (0.06, 0.06, 0.065, 1.0))
    nt.links.new(col, bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = 0.42
    bs.inputs["Subsurface Weight"].default_value = 0.25; bs.inputs["Subsurface Radius"].default_value = (0.2, 0.55, 1.0); bs.inputs["Subsurface Scale"].default_value = 3.0
    bmp = node(nt, "ShaderNodeBump", Strength=0.35, Distance=2.0); nt.links.new(crev.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs[0], bs.inputs["Normal"])
    return m

# ------------------------------------------------------------------ terrain (numpy)
def vnoise(x, y, seed):
    G = np.random.RandomState(seed).rand(258, 258)
    xi, yi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64); xf, yf = x - xi, y - yi
    u, v = xf * xf * (3 - 2 * xf), yf * yf * (3 - 2 * yf); xi %= 256; yi %= 256
    a, b, c, d = G[xi, yi], G[xi + 1, yi], G[xi, yi + 1], G[xi + 1, yi + 1]
    return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v

def ridged(x, y, octaves=8, lac=2.07, gain=0.52, seed=11):
    s = np.zeros_like(x); w = np.ones_like(x); amp, f, norm = 1.0, 1.0, 0.0
    for o in range(octaves):
        n = 1.0 - np.abs(2.0 * vnoise(x * f + 17.3 * o, y * f - 9.1 * o, seed + o) - 1.0); n = n * n
        s += n * amp * w; w = np.clip(n * 1.6, 0.0, 1.0); norm += amp; amp *= gain; f *= lac
    return s / norm

def fbm(x, y, octaves=6, seed=3):
    s = np.zeros_like(x); amp, f, norm = 1.0, 1.0, 0.0
    for o in range(octaves):
        s += amp * vnoise(x * f + 5.1 * o, y * f + 2.3 * o, seed + o); norm += amp; amp *= 0.5; f *= 2.0
    return s / norm

def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0.0, 1.0); return t * t * (3 - 2 * t)

def grid_mesh(name, X, Y, Z, mat):
    ny, nx = Z.shape
    me = bpy.data.meshes.new(name)
    verts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
    ii = np.arange(ny * nx).reshape(ny, nx)
    quads = np.stack([ii[:-1, :-1].ravel(), ii[:-1, 1:].ravel(), ii[1:, 1:].ravel(), ii[1:, :-1].ravel()], 1)
    me.vertices.add(len(verts)); me.vertices.foreach_set("co", verts.astype(np.float32).ravel())
    me.loops.add(quads.size); me.loops.foreach_set("vertex_index", quads.astype(np.int32).ravel())
    me.polygons.add(len(quads)); me.polygons.foreach_set("loop_start", (np.arange(len(quads)) * 4).astype(np.int32))
    me.polygons.foreach_set("loop_total", np.full(len(quads), 4, np.int32))
    me.update(calc_edges=True); me.validate()
    me.polygons.foreach_set("use_smooth", np.ones(len(quads), bool))
    ob = bpy.data.objects.new(name, me); COLL.objects.link(ob); me.materials.append(mat); return ob

DEM = np.load(os.environ.get("DEMNPZ", "/home/user/tools/assets/dem/jokulsarlon.npz"))
LAG = np.load(os.environ.get("LAGNPY", "/home/user/tools/assets/dem/lagoon_mask.npy"))
EXAG = envf("EXAG", "1.35")
CX, CY, AZ = envf("CAMX", "-2200"), envf("CAMY", "-1250"), math.radians(envf("AZ", "15"))
FWD = np.array([math.sin(AZ), math.cos(AZ)])

def lagoon_at(x, y):
    Xg, Yg = DEM["X"], DEM["Y"]
    j = int(round((x - Xg[0, 0]) / (Xg[0, 1] - Xg[0, 0]))); i = int(round((Y0 - y) / DY))
    return 0 <= i < LAG.shape[0] and 0 <= j < LAG.shape[1] and bool(LAG[i, j])

Y0 = float(DEM["Y"][0, 0]); DY = float(DEM["Y"][0, 0] - DEM["Y"][1, 0])

def terrain():
    """the real ground: the lagoon pressed under its water, the land near the eye opened to water so the beach is the near shore"""
    X, Y, Z = DEM["X"].astype(np.float64), DEM["Y"].astype(np.float64), DEM["Z"].astype(np.float64)
    wat, gl = DEM["water"], DEM["glacier"].astype(np.float64)
    Z = np.where(wat, -4.0, Z * EXAG)
    dx, dy = X - CX, Y - CY
    ahead = dx * FWD[0] + dy * FWD[1]; across = np.abs(dx * FWD[1] - dy * FWD[0])
    near = (ahead > -150.0) & (ahead < 420.0) & (across < 0.75 * np.maximum(ahead, 0.0) + 160.0)
    Z = np.where(near, np.minimum(Z, -4.0), Z)
    gl = gl * (Y > 2500.0)                                                      # the glacier lies north of the lagoon, not on the plains south of it
    ob = grid_mesh("terrain", X, Y, Z, mat_ground())
    me = ob.data; at = me.attributes.new("glac", "FLOAT", "POINT"); at.data.foreach_set("value", gl.ravel().astype(np.float32))
    return ob

def mat_ground():
    """the land (snow, basalt, moss) where it is land, the glacier (white and blue, crevassed, its moraine stripes) where it is glacier"""
    m, nt, bs = new_mat("ground")
    v = ocoord(nt, 1.0 / 28.0)
    rd = tbox(nt, "rock_face_03_diff.jpg", v); rn = tbox(nt, "rock_face_03_nor.jpg", v, True)
    rock = node(nt, "ShaderNodeHueSaturation", Saturation=0.22, Value=0.46); nt.links.new(rd.outputs[0], rock.inputs["Color"])
    md = tbox(nt, "aerial_rocks_02_diff.jpg", ocoord(nt, 1.0 / 60.0))
    moss = node(nt, "ShaderNodeHueSaturation", Saturation=0.55, Value=0.42); nt.links.new(md.outputs[0], moss.inputs["Color"])
    sd = tbox(nt, "snow_02_diff.jpg", ocoord(nt, 1.0 / 18.0)); sn = tbox(nt, "snow_02_nor.jpg", ocoord(nt, 1.0 / 18.0), True)
    snow = mix(nt, 0.82, sd.outputs[0], (0.93, 0.955, 0.985, 1.0))
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nsep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Normal"], nsep.inputs[0])
    big = node(nt, "ShaderNodeTexNoise", Scale=0.0016, Detail=6.0, Roughness=0.6); nt.links.new(geo.outputs["Position"], big.inputs["Vector"])
    hz = math_(nt, "ADD", sep.outputs[2], math_(nt, "MULTIPLY", math_(nt, "SUBTRACT", big.outputs["Fac"], 0.5), 420.0))
    lie = mrange(nt, nsep.outputs[2], 0.70, 0.88)
    high = mrange(nt, hz, 10.0, 260.0)
    snowf = math_(nt, "MINIMUM", math_(nt, "MULTIPLY", lie, math_(nt, "ADD", high, 0.55)), 1.0)
    low = mrange(nt, hz, 320.0, 40.0)
    ground = mix(nt, math_(nt, "MULTIPLY", low, mrange(nt, nsep.outputs[2], 0.45, 0.85)), rock.outputs[0], moss.outputs[0])
    land = mix(nt, snowf, ground, snow)
    # the glacier
    st = nt.nodes.new("ShaderNodeCombineXYZ"); nt.links.new(math_(nt, "MULTIPLY", sep.outputs[0], 1.0 / 520.0), st.inputs[0]); nt.links.new(math_(nt, "MULTIPLY", sep.outputs[1], 1.0 / 2600.0), st.inputs[1])
    stripes = node(nt, "ShaderNodeTexNoise", Scale=3.0, Detail=3.0, Roughness=0.5); nt.links.new(st.outputs[0], stripes.inputs["Vector"])
    stripe = mrange(nt, stripes.outputs["Fac"], 0.56, 0.62)
    cr = nt.nodes.new("ShaderNodeCombineXYZ"); nt.links.new(math_(nt, "MULTIPLY", sep.outputs[0], 1.0 / 220.0), cr.inputs[0]); nt.links.new(math_(nt, "MULTIPLY", sep.outputs[1], 1.0 / 30.0), cr.inputs[1])
    crev = node(nt, "ShaderNodeTexNoise", Scale=1.0, Detail=4.0, Roughness=0.6); nt.links.new(cr.outputs[0], crev.inputs["Vector"])
    cf = mrange(nt, crev.outputs["Fac"], 0.32, 0.24)
    face = mrange(nt, nsep.outputs[2], 0.55, 0.20)
    ice = mix(nt, math_(nt, "MAXIMUM", math_(nt, "MULTIPLY", cf, 0.7), face), (0.88, 0.93, 0.975, 1.0), (0.32, 0.62, 0.86, 1.0))
    glac = mix(nt, math_(nt, "MULTIPLY", stripe, 0.85), ice, (0.07, 0.07, 0.075, 1.0))
    at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "glac"
    gk = mrange(nt, at.outputs["Fac"], 0.35, 0.75)
    nt.links.new(mix(nt, gk, land, glac), bs.inputs["Base Color"])
    nt.links.new(mixf(nt, gk, mixf(nt, snowf, 0.86, 0.55), 0.40), bs.inputs["Roughness"])
    nrm = nt.nodes.new("ShaderNodeMix"); nrm.data_type = "VECTOR"; nt.links.new(snowf, nrm.inputs[0])
    nt.links.new(normal_map(nt, rn, 1.0), nrm.inputs[4]); nt.links.new(normal_map(nt, sn, 0.6), nrm.inputs[5])
    nt.links.new(nrm.outputs[1], bs.inputs["Normal"])
    return m

def beach():
    nx, ny = 260, 180
    xs = np.linspace(-70, 70, nx); ys = np.linspace(-6, 34, ny)
    X, Y = np.meshgrid(xs, ys)
    shore = 19.0 + 5.0 * np.sin(X / 23.0 + 0.6) + 2.0 * np.sin(X / 7.0)                  # where the sand meets the lagoon
    Z = 0.024 * (shore - Y) + 0.06 * (fbm(X / 3.0, Y / 3.0, 4, 81) - 0.5)
    Z += 0.010 * np.sin(Y * 3.1 + X * 0.8) * sstep(shore - 6, shore, Y)                 # the lagoon's small ridges in the sand
    Z -= 0.30 * sstep(shore - 0.5, shore + 5.0, Y)
    ob = grid_mesh("beach", X, Y, Z, mat_sand()); ob.location = (CX, CY, 0.0); ob.rotation_euler = (0.0, 0.0, -AZ); return ob

# ------------------------------------------------------------------ ice
def ice_mesh(name, rx, ry, rz, seed, cuts, rough=0.08, polished=False):
    r = random.Random(seed); bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
    off = Vector((r.random() * 9, r.random() * 9, r.random() * 9))
    for v in bm.verts:
        k = 1.0 + rough * mnoise.noise(v.co * 1.7 + off) + 0.5 * rough * mnoise.noise(v.co * 4.1 + off)
        v.co = Vector((v.co.x * rx * k, v.co.y * ry * k, v.co.z * rz * k))
    if r.random() < 0.3:
        res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=Vector((0, 0, rz * r.uniform(0.35, 0.6))), plane_no=Vector((0, 0, 1)), clear_outer=True)
        edges = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        if edges: bmesh.ops.holes_fill(bm, edges=edges, sides=0)
    for i in range(cuts):
        nrm = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-0.45, 1.0))).normalized()
        ext = math.sqrt((nrm.x * rx) ** 2 + (nrm.y * ry) ** 2 + (nrm.z * rz) ** 2)   # how far the ice reaches along the cut's normal
        d = ext * r.uniform(0.42, 0.84)
        res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=nrm * d, plane_no=nrm, clear_outer=True)
        edges = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        if edges: bmesh.ops.holes_fill(bm, edges=edges, sides=0)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=2, use_grid_fill=True)
    sz = (rx + ry + rz) / 3.0
    for v in bm.verts:
        v.co += Vector((mnoise.noise(v.co / sz * 2.3 + off), mnoise.noise(v.co / sz * 2.3 + off + Vector((5, 0, 0))), mnoise.noise(v.co / sz * 2.3 + off + Vector((0, 5, 0))))) * sz * 0.035
    for f in bm.faces: f.smooth = True
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if not polished:
        try: me.set_sharp_from_angle(angle=math.radians(32))
        except Exception: pass
    return me

def place(name, me, mat, loc, rot, sink):
    ob = bpy.data.objects.new(name, me); COLL.objects.link(ob); me.materials.append(mat)
    ob.location = (loc[0], loc[1], loc[2] - sink); ob.rotation_euler = rot; return ob

def ice():
    clear = [mat_ice("ice_clear", True), mat_ice("ice_milky", True, deep=0.45)]
    for mm in clear:
        b = mm.node_tree.nodes.get("Principled BSDF")
        b.inputs["Transmission Weight"].default_value = 0.96 if mm.name == "ice_clear" else 0.86; b.inputs["Subsurface Weight"].default_value = 0.04 if mm.name == "ice_clear" else 0.14; b.inputs["Subsurface Scale"].default_value = 0.3
    bergs = [mat_ice("berg_white", False), mat_ice("berg_blue", False, deep=0.9), mat_ice("berg_ash", False, ash=0.95), mat_ice("berg_ash2", False, ash=0.7, deep=0.4)]
    n = 0
    # the stones of ice on the sand: more of them on the right, where the diamond stands, few under the words
    for i in range(int(envf("CHUNKS", "26"))):
        y = R.uniform(2.6, 16.5); side = R.random()
        x = (R.uniform(0.05, 0.62) if side < 0.72 else R.uniform(-0.55, -0.08)) * y
        s = R.uniform(0.16, 0.55) * (0.7 + 0.03 * y) * (1.35 if R.random() < 0.18 else 1.0)
        me = ice_mesh("chunk%d" % i, s * R.uniform(0.9, 1.4), s * R.uniform(0.7, 1.2), s * R.uniform(0.45, 0.85), 100 + i, R.randint(3, 6), 0.22, polished=True)
        zb = 0.024 * (19.0 + 5.0 * math.sin(x / 23.0 + 0.6) + 2.0 * math.sin(x / 7.0) - y)
        wx, wy = CX + x * math.cos(-AZ) - y * math.sin(-AZ), CY + x * math.sin(-AZ) + y * math.cos(-AZ)
        place("chunk%d" % i, me, clear[R.random() < 0.5], (wx, wy, zb), (R.uniform(-0.3, 0.3), R.uniform(-0.3, 0.3), R.uniform(0, 6.28)), s * 0.22); n += 1
    # the bergs on the real lagoon, in the eye's view, more of them near and to the right
    placed = 0; tries = 0
    while placed < int(envf("BERGS", "46")) and tries < 4000:
        tries += 1
        d = 45.0 + (envf("BERGFAR", "4200") - 45.0) * (R.random() ** 1.8)
        ang = math.radians(R.uniform(-26.0, 30.0)) if R.random() < 0.8 else math.radians(R.uniform(-30.0, -8.0))
        dx, dy = math.sin(AZ + ang), math.cos(AZ + ang)
        x, y = CX + dx * d, CY + dy * d
        if not lagoon_at(x, y): continue
        w = R.uniform(3.0, 9.0) * (0.55 + d / 1600.0) * (1.7 if R.random() < 0.12 else 1.0)
        me = ice_mesh("berg%d" % placed, w * R.uniform(0.8, 1.6), w * R.uniform(0.6, 1.1), w * R.uniform(0.45, 0.95), 300 + placed, R.randint(7, 13), 0.12)
        mat = bergs[0] if R.random() < 0.45 else bergs[1] if R.random() < 0.4 else bergs[2] if R.random() < 0.6 else bergs[3]
        place("berg%d" % placed, me, mat, (x, y, 0.0), (R.uniform(-0.12, 0.12), R.uniform(-0.12, 0.12), R.uniform(0, 6.28)), w * R.uniform(0.15, 0.35))
        placed += 1; n += 1
    return n

def water():
    me = bpy.data.meshes.new("water")
    me.from_pydata([(CX - 40000, CY - 40000, 0), (CX + 40000, CY - 40000, 0), (CX + 40000, CY + 40000, 0), (CX - 40000, CY + 40000, 0)], [], [(0, 1, 2, 3)])
    ob = bpy.data.objects.new("water", me); COLL.objects.link(ob); me.materials.append(mat_water()); return ob

# ------------------------------------------------------------------ the scene
tick("start"); terrain(); tick("terrain"); beach(); water(); k = ice(); tick("ice %d" % k)

# ------------------------------------------------------------------ light: the head's own sky
SKIES = {   # horizon, zenith (linear), strength, and an aurora's glow by night
    ("ing", False): ((0.82, 0.66, 0.84), (0.46, 0.52, 0.95), 1.0, None),
    ("ing", True): ((0.050, 0.030, 0.105), (0.010, 0.006, 0.030), 1.0, (0.36, 0.16, 0.80)),
    ("phx_sky", False): ((0.74, 0.84, 0.95), (0.30, 0.50, 0.90), 1.0, None),
    ("phx_sky", True): ((0.030, 0.055, 0.120), (0.006, 0.012, 0.040), 1.0, (0.20, 0.75, 0.45)),
    ("phx_blush", False): ((0.95, 0.80, 0.78), (0.62, 0.50, 0.62), 1.0, None),
    ("phx_blush", True): ((0.085, 0.030, 0.035), (0.018, 0.006, 0.008), 1.0, (0.20, 0.75, 0.45)),
}
hz, zn, strength, aur = SKIES[(APP, NIGHT)]
world = bpy.data.worlds.new("world"); SC.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
wo = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); wn.links.new(bg.outputs[0], wo.inputs[0])
tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ"); wn.links.new(tc.outputs["Generated"], sep.inputs[0])
el = mrange(wn, sep.outputs[2], 0.0, 0.55)
sky = mix(wn, el, hz + (1.0,), zn + (1.0,))
if aur is not None:   # the northern lights' glow, low in the north, for the lagoon to mirror
    band = math_(wn, "MULTIPLY", mrange(wn, sep.outputs[2], 0.06, 0.18), mrange(wn, sep.outputs[2], 0.55, 0.22))
    north = mrange(wn, sep.outputs[1], 0.0, 0.6)
    sky = mix(wn, math_(wn, "MULTIPLY", math_(wn, "MULTIPLY", band, north), envf("AURK", "0.10")), sky, aur + (1.0,), "ADD")
wn.links.new(sky, bg.inputs[0]); bg.inputs[1].default_value = strength * envf("SKYK", "1.0")
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH, EL = math.radians(envf("SUNTURN", "-38" if not NIGHT else "28")), math.radians(envf("SUNEL", "17" if not NIGHT else "30"))
sv = Vector((math.sin(TH - AZ) * math.cos(EL), -math.cos(TH - AZ) * math.cos(EL), math.sin(EL)))
sv = Vector((math.cos(-AZ) * sv.x - math.sin(-AZ) * sv.y, math.sin(-AZ) * sv.x + math.cos(-AZ) * sv.y, sv.z)) if False else Vector((math.sin(AZ + TH + math.pi) * math.cos(EL), math.cos(AZ + TH + math.pi) * math.cos(EL), math.sin(EL)))
so.rotation_euler = (-sv).to_track_quat("-Z", "Y").to_euler()
if not NIGHT:
    sun.energy = envf("SUNSTR", "3.4"); sun.angle = math.radians(1.2); sun.color = (1.0, 0.94, 0.86)
else:
    sun.energy = envf("MOONSTR", "0.22"); sun.angle = math.radians(1.0); sun.color = (0.74, 0.80, 1.0)
world.mist_settings.start = envf("MISTSTART", "60"); world.mist_settings.depth = envf("MISTDEPTH", "32000"); world.mist_settings.falloff = "LINEAR"

# ------------------------------------------------------------------ the eye: low on the sand, looking north across the lagoon
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.1; cam.clip_end = 80000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
co.location = (CX, CY, envf("CAMZ", "1.35")); cam.angle = math.radians(envf("FOV", "60"))
co.rotation_euler = (math.radians(90.0 + envf("PITCH", "4.0")), 0.0, -AZ)
cam.sensor_fit = "HORIZONTAL"

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy = SC.cycles; cy.device = "CPU"; cy.samples = SAMP; cy.filter_width = 1.2
cy.use_adaptive_sampling = True; cy.adaptive_threshold = envf("ADAPT", "0.02")
cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.max_bounces = 8; cy.diffuse_bounces = 3; cy.glossy_bounces = 4
cy.transmission_bounces = 8; cy.transparent_max_bounces = 8; cy.caustics_reflective = False; cy.caustics_refractive = False
cy.blur_glossy = 1.0; cy.light_sampling_threshold = 0.01
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
SC.render.film_transparent = True
SC.view_settings.view_transform = "AgX"
try: SC.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
except TypeError as e: print("LOOK NOT FOUND", e)
SC.view_settings.exposure = envf("EXPO", "-0.15" if not NIGHT else "0.9")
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
