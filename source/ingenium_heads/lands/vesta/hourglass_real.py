"""hourglass_real.py -- OUT LOOK SIZE SAMPLES MODE [N] : Vesta's hourglass made real (1 January 2027).

The owner's words (1 January 2027): "The sand from the hourglass and the hourglass 3D instrument itself looks fake and not realistic at all".
What made it fake: posts lathed with a wavy radius (they looked bent and melted), a glass of eleven straight segments (faceted), five rings
inside the lower bulb, lilac sand that glowed by Night, a rod for the stream, and sand cut by straight masks. Here: three straight turned
posts (a base, a cove, a bead, a slender shaft with the slightest swell, a bead, a top), set so that none stands before the neck; a smooth
blown glass, its double bulb drawn through a curve of many points, held in turned collars; gold plates with a fine bead and a violet enamel
band, Ingenium's star engraved in the top; and real sand, pale honey, its grains in its colour and its surface. The sand's shape at each
moment is worked out from its volume: in the top bulb a level that falls while a funnel opens over the neck, never steeper than sand can
stand; in the bottom bulb a cone at sand's angle of rest, growing. Each moment is rendered as it is, through the glass.
MODE base: the whole instrument, the glass empty (ING_METAL=gold for gold; unset for silver).
MODE states: the glass and the sand only (the frame hidden, the two front posts held out so they still hide what is behind them), cropped
to the glass: first the empty glass ("empty"), then N moments of the sand ("s00" ...), for the page to lay over the base."""
import json, math, os, sys
HERE = "/home/user/ingenium-mac-mini/source/ingenium_heads/previews"
sys.path.insert(0, HERE)
args = sys.argv[sys.argv.index("--") + 1:]
out, look, size, samples, mode = args[0], args[1], int(args[2]), int(args[3]), args[4]
N = int(args[5]) if len(args) > 5 else 32
import bpy, bmesh
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import ing_common as I
C = I.C
os.makedirs(out, exist_ok=True)

# ---------------------------------------------------------------- the glass's profile: a smooth curve through its points
def catmull(pts, n=12):
    P = [pts[0]] + list(pts) + [pts[-1]]; outp = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = [np.array(P[j], float) for j in (i - 1, i, i + 1, i + 2)]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            outp.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)))
    outp.append(tuple(pts[-1])); return outp
Z0, ZN, Z1 = 0.12, 0.705, 1.29                     # the glass's bottom end, its neck, its top end
HALF = [(0.115, 0.12), (0.200, 0.134), (0.262, 0.172), (0.297, 0.232), (0.311, 0.305), (0.307, 0.375), (0.286, 0.445), (0.244, 0.515),
        (0.182, 0.580), (0.115, 0.636), (0.062, 0.675), (0.036, 0.696), (0.028, 0.705)]
low = catmull(HALF, 10); up = [(r, 2 * ZN - z) for r, z in reversed(low[:-1])]
PROF = low + up                                      # from the bottom end, round the lower bulb, the neck, the upper bulb, to the top end
WALL = 0.011
zs_ = np.array([p[1] for p in low]); rs_ = np.array([p[0] for p in low])
def R(z):
    z = np.asarray(z, float); zz = np.where(z <= ZN, z, 2 * ZN - z)
    return np.interp(zz, zs_, rs_)
def Ri(z): return np.maximum(R(z) - WALL - 0.004, 0.0)   # inside the glass, with a hair's gap so the sand never touches the glass's own surface

# ---------------------------------------------------------------- the sand's shapes, from its volume
TAN_T = math.tan(math.radians(30.0))   # the funnel over the neck: an inverted cone, a little under sand's angle of rest
Z_INIT = 1.00                            # the level when the glass is turned
TAN_B = math.tan(math.radians(32.0))   # the cone below: sand's angle of rest
ZNT, ZFL = ZN + 0.010, Z0 + 0.008        # the top of the neck (where the top sand drains), the floor of the lower bulb
rr = np.linspace(0, 0.33, 700)[:, None]; zz = np.linspace(Z0, Z1, 1300)[None, :]; DR, DZ = rr[1, 0] - rr[0, 0], zz[0, 1] - zz[0, 0]
INSIDE = rr < Ri(zz)
def top_surface(za, r):
    """the top sand's surface as sand drains: an inverted cone whose point stands over the neck and sinks, never above the first level;
    early it is a small funnel in a level surface, then it reaches the glass, then the whole cone sinks"""
    return np.minimum(Z_INIT, za + r * TAN_T)
def vol_top(za):
    zs = top_surface(za, rr); m = INSIDE & (zz < zs) & (zz > ZNT); return float((2 * np.pi * rr * m).sum() * DR * DZ)
def vol_bot(za):
    m = INSIDE & (zz < za - rr * TAN_B) & (zz > ZFL) & (zz < ZN); return float((2 * np.pi * rr * m).sum() * DR * DZ)
V0 = vol_top(Z_INIT)
def solve(fn, target, lo, hi):
    for _ in range(50):
        mid = (lo + hi) / 2
        if fn(mid) < target: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def state_of(f):
    vt = V0 * (1 - f); vb = V0 * f
    zt = solve(vol_top, vt, ZNT - 0.34 * TAN_T, Z_INIT) if vt > 1e-7 else None
    za = solve(vol_bot, vb, ZFL, ZN + 0.2) if vb > 1e-7 else None
    return zt, za

# ---------------------------------------------------------------- the model
C.reset(); I._F.clear(); s = bpy.context.scene
gold_frame = I.silver(look, True)      # (the gold she approved when ING_METAL=gold; silver otherwise)
satin = I.silver(look, False)
def plate(nm, z0, up=True):
    sgn = 1 if up else -1
    pr = [(0, 0), (0.500, 0), (0.512, 0.006), (0.518, 0.018), (0.512, 0.030), (0.502, 0.036), (0.498, 0.050), (0.488, 0.062),
          (0.470, 0.068), (0.462, 0.078), (0.420, 0.084), (0.0, 0.086)]
    return C.lathe(nm, [(r, z0 + sgn * z) for r, z in pr] if up else [(r, z0 - z) for r, z in reversed(pr)], 160, gold_frame)
plate("base", 0.0, True); plate("cap", 1.405, False)
I.rope("rope", 0.512, 0.016, gold_frame, z=0.018); I.rope("rope2", 0.512, 0.016, gold_frame, z=1.405 - 0.018)
C.torus("band", 0.49, 0.0115, I.enamel(look), loc=(0, 0, 0.046), major=160, minor=16); C.torus("band2", 0.49, 0.0115, I.enamel(look), loc=(0, 0, 1.405 - 0.046), major=160, minor=16)
for nm, zc, sg in (("collar", 0.086, 1), ("collar2", 1.319, -1)):
    C.lathe(nm, [(0.100, zc), (0.152, zc), (0.152, zc + sg * 0.012), (0.142, zc + sg * 0.020), (0.138, zc + sg * 0.046), (0.126, zc + sg * 0.052), (0.100, zc + sg * 0.052)]
            if sg > 0 else [(0.100, zc + sg * 0.052), (0.126, zc + sg * 0.052), (0.138, zc + sg * 0.046), (0.142, zc + sg * 0.020), (0.152, zc + sg * 0.012), (0.152, zc), (0.100, zc)], 128, gold_frame)
I.engraved_star("star", 0.15, look, loc=(0, 0, 1.405), plate_r=0.19, into=[s.objects["cap"]])
# the posts: straight, turned, the same three
POST = [(0, 0.086), (0.040, 0.086), (0.040, 0.116), (0.034, 0.122), (0.030, 0.132), (0.036, 0.142), (0.037, 0.150), (0.033, 0.158), (0.024, 0.170),
        (0.0215, 0.20), (0.0225, 0.40), (0.0235, 0.70), (0.0225, 1.00), (0.0215, 1.21), (0.024, 1.235), (0.033, 1.247), (0.037, 1.255), (0.036, 1.263),
        (0.030, 1.273), (0.034, 1.283), (0.040, 1.289), (0.040, 1.319), (0, 1.319)]
cam_dir = -104.0                                    # the camera stands at azimuth -104 degrees (C.camera with az -14: in front, a little to the left)
PANG = [cam_dir + 180 + 25, cam_dir + 180 + 25 + 120, cam_dir + 180 + 25 + 240]
FRONT = []
for k, a in enumerate(PANG):
    o = C.lathe("post%d" % k, POST, 64, gold_frame); ar = math.radians(a); o.location = (0.415 * math.cos(ar), 0.415 * math.sin(ar), 0)
    if math.cos(math.radians(a - cam_dir)) > 0.2: FRONT.append(o.name)
g = C.lathe("glass", PROF, 160, C.glass(rgb=(0.99, 0.99, 0.995), rough=0.003, ior=1.5)); g.name = "glass"
so = g.modifiers.new("wall", "SOLIDIFY"); so.thickness = WALL; so.offset = -1; so.use_even_offset = True
# the sand: pale honey, its grains in its colour and its surface
SANDCOL = os.environ.get("SAND", "natural")
def sand_mat():
    m, nt, b = C._bsdf("sand_" + look); N_ = nt.nodes; L_ = nt.links
    tc = N_.new("ShaderNodeTexCoord"); nz = N_.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 700.0; nz.inputs["Detail"].default_value = 2.0
    L_.new(tc.outputs["Object"], nz.inputs["Vector"])
    vo = N_.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 900.0; L_.new(tc.outputs["Object"], vo.inputs["Vector"])
    ramp = N_.new("ShaderNodeValToRGB"); E = ramp.color_ramp.elements
    if SANDCOL == "purple":
        # her words (1 January 2027): "make the sand inside of the hourglass purple, and make it the default look but keep the natural
        # sand colour look as an alternate option": grains of Ingenium's violet, deep in the shade, amethyst in the light, a few paler
        if os.environ.get("PURPLEV", "2") == "1":
            E[0].position, E[0].color = 0.30, (0.085, 0.030, 0.240, 1); E[1].position, E[1].color = 0.74, (0.560, 0.380, 0.960, 1)
            e = E.new(0.52); e.color = (0.250, 0.110, 0.640, 1)
        elif os.environ.get("PURPLEV", "3") == "3":   # fuller still, toward Ingenium's own violet (the second still read periwinkle)
            E[0].position, E[0].color = 0.30, (0.022, 0.004, 0.080, 1); E[1].position, E[1].color = 0.76, (0.250, 0.075, 0.640, 1)
            e = E.new(0.52); e.color = (0.090, 0.018, 0.300, 1)
        else:      # a deeper, fuller violet: the first read lavender under the studio's light
            E[0].position, E[0].color = 0.30, (0.030, 0.008, 0.105, 1); E[1].position, E[1].color = 0.76, (0.300, 0.140, 0.720, 1)
            e = E.new(0.52); e.color = (0.115, 0.036, 0.360, 1)
    else:
        E[0].position, E[0].color = 0.30, (0.34, 0.21, 0.09, 1); E[1].position, E[1].color = 0.72, (0.86, 0.68, 0.42, 1)
        e = E.new(0.5); e.color = (0.62, 0.43, 0.20, 1)
    mixc = N_.new("ShaderNodeMath"); mixc.operation = "MULTIPLY_ADD"; mixc.inputs[1].default_value = 0.6; L_.new(nz.outputs["Fac"], mixc.inputs[0]); L_.new(vo.outputs["Distance"], mixc.inputs[2])
    L_.new(mixc.outputs[0], ramp.inputs["Fac"]); L_.new(ramp.outputs["Color"], b.inputs["Base Color"])
    bp = N_.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.45; bp.inputs["Distance"].default_value = 0.0015; L_.new(vo.outputs["Distance"], bp.inputs["Height"])
    L_.new(bp.outputs["Normal"], b.inputs["Normal"]); C._set(b, "Roughness", 0.92 if SANDCOL != "purple" else 0.80); C._set(b, "Specular IOR Level", 0.35 if SANDCOL != "purple" else 0.45)
    return m
SAND = sand_mat()
def sand_mesh(nm, prof):
    o = C.lathe(nm, prof, 128, SAND); return o
def top_prof(za):
    r = np.linspace(0, 0.32, 160); zsv = top_surface(za, r); ok = (r < Ri(zsv)) & (zsv > ZNT)
    if not ok.any(): return None
    i0 = int(np.nonzero(ok)[0].min()); k = int(np.nonzero(ok)[0].max())
    pts = ([(0.0, ZNT), (float(r[i0]), ZNT)] if i0 > 0 else []) + [(float(r[i]), float(zsv[i])) for i in range(i0, k + 1)]
    zw = float(zsv[k]); walls = [(float(Ri(z)), float(z)) for z in np.linspace(zw, ZNT, 50)[1:]]
    return pts + walls + [(0.0, ZNT)]
def bot_prof(za):
    r = np.linspace(0, 0.32, 160); zc = za - r * TAN_B; pts = [(0.0, za)]
    for i in range(1, len(r)):
        z = zc[i]
        if z <= ZFL: pts.append((float((za - ZFL) / TAN_B), ZFL)); return pts + [(0.0, ZFL)]
        if r[i] >= Ri(z):
            walls = [(float(Ri(zq)), float(zq)) for zq in np.linspace(z, ZFL, 40)]; return pts + walls + [(0.0, ZFL)]
        pts.append((float(r[i]), float(z)))
    return pts + [(0.0, ZFL)]

I.lights(s, look)
if not I.GOLD and os.environ.get("HGSILVER", "") == "rich":
    # polished silver that mirrors a room with dark walls, as silver is photographed: sharper (less rough), a shade deeper, and dark
    # cards round it (seen in the metal, never by the camera), so every plate, post and rope shows a dark band beside its bright edge
    for mat in bpy.data.materials:
        if mat.name.startswith("silver") and mat.node_tree:
            for nd in mat.node_tree.nodes:
                if nd.type == "BSDF_PRINCIPLED":
                    c = nd.inputs["Base Color"].default_value; k = float(os.environ.get("HGSK", "0.86"))
                    nd.inputs["Base Color"].default_value = (c[0] * k, c[1] * k, c[2] * k * 1.01, 1.0)
                    nd.inputs["Roughness"].default_value = float(os.environ.get("HGSR", "0.13"))
    dark = bpy.data.materials.new("hg_card"); dark.use_nodes = True; dn = dark.node_tree.nodes; dn.clear()
    do = dn.new("ShaderNodeOutputMaterial"); de = dn.new("ShaderNodeEmission"); de.inputs["Color"].default_value = (0.012, 0.011, 0.016, 1); de.inputs["Strength"].default_value = 1.0
    dark.node_tree.links.new(de.outputs[0], do.inputs["Surface"])
    import bmesh as _bm
    def card(name, loc, rot, w, h):
        me = bpy.data.meshes.new(name); bmc = _bm.new(); _bm.ops.create_grid(bmc, x_segments=1, y_segments=1, size=1.0); bmc.to_mesh(me); bmc.free()
        ob = bpy.data.objects.new(name, me); s.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = rot; ob.scale = (w, h, 1.0)
        ob.data.materials.append(dark); ob.visible_camera = False; ob.visible_shadow = False
cam = C.camera(s, dist=7.0, el=12.0, az=-14.0, lens=80)
s.render.resolution_x = s.render.resolution_y = size; s.render.resolution_percentage = 100
C.fit(s, cam, 1.08); bpy.context.view_layer.update()
def px(p):
    v = world_to_camera_view(s, cam, Vector(p)); return [round(v.x * size, 2), round((1 - v.y) * size, 2)]
pts = [px(g.matrix_world @ Vector(c)) for c in g.bound_box]
x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
GB = [max(0, int(x0 - 8)), max(0, int(y0 - 8)), min(size, int(x1 + 9)), min(size, int(y1 + 9))]
meta = {"look": look, "size": size, "glass": GB, "neck": px((0, 0, ZN)), "neck_top": px((0, 0, ZNT)), "floor": px((0, 0, ZFL)), "front": FRONT, "V0": V0, "states": []}
if not I.GOLD and os.environ.get("HGSILVER", "") == "rich":
    K = float(os.environ.get("HGCARDS", "1.0"))
    if K > 0:
        card("card_l", (-2.6, 1.4, 1.0), (math.radians(90), 0, math.radians(-62)), 1.1 * K, 2.2)
        card("card_r", (2.8, 0.9, 1.0), (math.radians(90), 0, math.radians(70)), 1.1 * K, 2.2)
        card("card_top", (0.0, 0.6, 4.2), (0, 0, 0), 1.6 * K, 0.9)
def shot(tag, box=None):
    if box:
        q = 0.25; x0_, y0_, x1_, y1_ = box
        os.environ["ING_BORDER"] = "%.9f,%.9f,%.9f,%.9f" % ((x0_ + q) / size, (size - y1_ + q) / size, (x1_ + q) / size, (size - y0_ + q) / size)
    else: os.environ.pop("ING_BORDER", None)
    I.render(s, os.path.join(out, tag + ".png"), look, size, samples); os.environ.pop("ING_BORDER", None)
if mode == "base":
    if os.environ.get("HG_TEST"):   # (a test: one moment of the sand in the whole instrument)
        f = float(os.environ["HG_TEST"]); zf, za = state_of(f)
        if zf: sand_mesh("sandt", top_prof(zf))
        if za: sand_mesh("sandb", bot_prof(za))
    shot("base")
else:
    for o in s.objects:
        if o.type == "MESH" and o.name not in ("glass",) and not o.name.startswith("sand"):
            if o.name in FRONT: o.is_holdout = True
            else: o.hide_render = True
    shot("empty", GB)
    for i in range(N):
        f = i / (N - 1); zf, za = state_of(f)
        for nm in ("sandt", "sandb"):
            if nm in s.objects: bpy.data.objects.remove(s.objects[nm], do_unlink=True)
        if zf and top_prof(zf): sand_mesh("sandt", top_prof(zf))
        if za: sand_mesh("sandb", bot_prof(za))
        shot("s%02d" % i, GB)
        meta["states"].append({"f": round(f, 4), "apex": px((0, 0, za))[1] if za else meta["floor"][1], "top": px((0, 0, max(zf, ZNT)))[1] if zf else meta["neck_top"][1]})
        print("HG state", i, round(f, 3), zf and round(zf, 4), za and round(za, 4), flush=True)
json.dump(meta, open(os.path.join(out, "meta_%s.json" % mode), "w"), indent=1)
print("HG done", mode, look, out)
