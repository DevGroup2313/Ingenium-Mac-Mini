"""ing_lector2.py NAME OUT [day|night|both] [SIZE] : Lector's instrument made anew (30 December 2026), four designs in two palettes.

Her words (30 December 2026), of the fan of papers before Ephesus: "The design of the lector page 3D instrument is basic and the colour
palette reads harshly againsts the rest of the landscape. Please redesign it and provide me with different options and looks."
Lector reads your apps and writes documents from them, and its head now stands before the Library of Celsus. So each design is a thing
of reading and of that library, in gold (ING_METAL=gold, as Concordia's movement and Mentes's turret):
  capsa     a gilt scroll case on a turned foot, its lid lifted back, scrolls standing in it with their tags, one drawn up to be read
  armarium  a gilt cabinet of niches under a pediment, as the Library's walls kept its books: scrolls lying in each niche, doors open
  quires    the fan of papers made anew: leaves of vellum with gilt edges, fanned from a gilt pin and sealed with wax and the star
  codex     an open codex on a gilt folding lectern, its leaves curving from the spine, a ribbon between them, the star on the lectern
Two palettes (LECTOR_PAL): "wine" (gold, ivory vellum, a deep wine enamel and leather, sepia ink; by Night the leaves deep sepia and
the ink lit amber, as lamplight) and "violet" (gold with Ingenium's violet enamel and ink, as the turret and the movement).
    ING_METAL=gold LECTOR_PAL=wine blender -b -P ing_lector2.py -- capsa OUT both 900"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Matrix, Vector
import ing_common as I
from ing_valves import stand_up
C = I.C
PAL = os.environ.get("LECTOR_PAL", "wine")

# ---------- the palette ----------
def gold(look, polish=False):
    return I.silver(look, polish)          # gold, with ING_METAL=gold
def vellum(look):
    m, nt, b = C._bsdf("vellum_%s_%s" % (PAL, look))
    if look == "day":
        C._set(b, "Base Color", (0.91, 0.83, 0.67, 1)); C._set(b, "Roughness", 0.62); C._set(b, "Sheen Weight", 0.3)
    else:
        C._set(b, "Base Color", ((0.105, 0.068, 0.046, 1) if PAL == "wine" else (0.075, 0.04, 0.17, 1))); C._set(b, "Roughness", 0.55)
    C._set(b, "Subsurface Weight", 0.06); I._bump(nt, b, 180, 0.03); return m
def papyrus2(look):
    m, nt, b = C._bsdf("papyrus2_%s_%s" % (PAL, look))
    if look == "day":
        C._set(b, "Base Color", (0.80, 0.66, 0.45, 1)); C._set(b, "Roughness", 0.66)
    else:
        C._set(b, "Base Color", ((0.085, 0.052, 0.034, 1) if PAL == "wine" else (0.06, 0.03, 0.14, 1))); C._set(b, "Roughness", 0.6)
    I._bump(nt, b, 140, 0.05); return m
def ink(look):
    if PAL == "violet":
        return I.ink(look)
    m, nt, b = C._bsdf("sepia_" + look)
    if look == "day":
        C._set(b, "Base Color", (0.16, 0.075, 0.035, 1)); C._set(b, "Roughness", 0.5)
    else:
        C._set(b, "Base Color", (0.95, 0.72, 0.42, 1)); C._set(b, "Emission Color", (1.0, 0.66, 0.34, 1)); C._set(b, "Emission Strength", 0.55); C._set(b, "Roughness", 0.5)
    return m
def accent(look):
    if PAL == "violet":
        return I.enamel(look)
    m, nt, b = C._bsdf("wine_enamel_" + look)
    C._set(b, "Base Color", ((0.13, 0.022, 0.026, 1) if look == "day" else (0.10, 0.016, 0.02, 1))); C._set(b, "Roughness", 0.3)
    C._set(b, "Coat Weight", 0.35); C._set(b, "Coat Roughness", 0.18); I._bump(nt, b, 260, 0.04); return m
def leather(look):
    m, nt, b = C._bsdf("leather_%s_%s" % (PAL, look))
    if PAL == "wine":
        rgb = (0.17, 0.035, 0.032) if look == "day" else (0.11, 0.022, 0.022)
    else:
        rgb = (0.10, 0.04, 0.27) if look == "day" else (0.07, 0.03, 0.19)
    C._set(b, "Base Color", (*rgb, 1)); C._set(b, "Roughness", 0.55); C._set(b, "Coat Weight", 0.2); I._bump(nt, b, 90, 0.12); return m
def ribbon(look):
    if PAL == "violet":
        return I.violet_metal(look)
    m, nt, b = C._bsdf("wine_ribbon_" + look)
    C._set(b, "Base Color", ((0.36, 0.06, 0.06, 1) if look == "day" else (0.30, 0.05, 0.05, 1))); C._set(b, "Roughness", 0.4); C._set(b, "Sheen Weight", 0.6); return m
def wax(look):
    m, nt, b = C._bsdf("wax_%s_%s" % (PAL, look))
    if PAL == "wine":
        rgb = (0.34, 0.035, 0.035) if look == "day" else (0.24, 0.024, 0.026)
    else:
        rgb = (0.30, 0.12, 0.62) if look == "day" else (0.22, 0.08, 0.48)
    C._set(b, "Base Color", (*rgb, 1)); C._set(b, "Roughness", 0.3); C._set(b, "Subsurface Weight", 0.15); I._bump(nt, b, 60, 0.15); return m
def roll_end(look):
    """a scroll's end: the papyrus wound round itself, ring within ring"""
    m, nt, b = C._bsdf("rollend_%s_%s" % (PAL, look))
    if look == "day":
        base, dark = (0.84, 0.73, 0.53), (0.30, 0.21, 0.12)
    elif PAL == "wine":
        base, dark = (0.15, 0.10, 0.065), (0.06, 0.035, 0.025)
    else:
        base, dark = (0.11, 0.065, 0.22), (0.04, 0.02, 0.09)
    tc = nt.nodes.new("ShaderNodeTexCoord"); w = nt.nodes.new("ShaderNodeTexWave"); w.wave_type = "RINGS"
    w.inputs["Scale"].default_value = 46.0; w.inputs["Distortion"].default_value = 1.6; w.inputs["Detail"].default_value = 2.0
    try: w.rings_direction = "Z"
    except Exception: pass
    nt.links.new(tc.outputs["Object"], w.inputs["Vector"])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(w.outputs["Fac"], mx.inputs[0])
    mx.inputs[6].default_value = (*dark, 1); mx.inputs[7].default_value = (*base, 1)
    nt.links.new(mx.outputs[2], b.inputs["Base Color"]); C._set(b, "Roughness", 0.7); return m

# ---------- parts ----------
def band_letters(name, text, R, z, size, mat, span_deg=None, kind="caps"):
    """capitals standing round a drum, facing out, read from left to right across its front"""
    f = I.font(kind); n = len(text); per = size * 0.9 / R
    obs = []
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        a = -math.pi / 2 - per * (n - 1) / 2 + per * i
        cu = bpy.data.curves.new(name + str(i), "FONT"); cu.body = ch; cu.size = size; cu.extrude = 0.006; cu.align_x = "CENTER"; cu.align_y = "CENTER"
        if f: cu.font = f
        o = bpy.data.objects.new(name + str(i), cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(mat)
        o.location = (R * math.cos(a), R * math.sin(a), z); o.rotation_euler = (math.radians(90), 0, a + math.pi / 2); obs.append(o)
    return obs

def scroll(name, x, y, z0, h, r, look, knob=True, tag=None, axis="z", lean=None, paper=None):
    """a scroll: its roll of papyrus, its end wound ring within ring, the knob of its rod; a tag hung from it now and then"""
    G = gold(look, True)
    if axis == "z":
        obs = [C.cyl(name, r, h, paper or vellum(look), loc=(x, y, z0 + h / 2), verts=48),
               C.torus(name + "lip", r * 0.985, r * 0.06, papyrus2(look), loc=(x, y, z0 + h), major=40, minor=6),
               C.cyl(name + "e", r * 0.97, 0.008, roll_end(look), loc=(x, y, z0 + h + 0.004), verts=48)]
        if knob:
            obs += [C.cyl(name + "k", r * 0.26, 0.05, G, loc=(x, y, z0 + h + 0.025), verts=24), C.sphere(name + "kb", r * 0.36, G, loc=(x, y, z0 + h + 0.06), segs=24)]
        if lean:
            bpy.context.view_layer.update(); ax, ang = lean
            M = Matrix.Translation((x, y, z0)) @ Matrix.Rotation(ang, 4, ax) @ Matrix.Translation((-x, -y, -z0))
            for o in obs:
                o.matrix_world = M @ o.matrix_world
        if tag:
            ang, col = tag
            tx, ty = x + r * math.cos(ang), y + r * math.sin(ang)
            C.tube(name + "th", [(tx, ty, z0 + h - 0.01), (tx + 0.04 * math.cos(ang), ty + 0.04 * math.sin(ang), z0 + h - 0.06), (tx + 0.05 * math.cos(ang), ty + 0.05 * math.sin(ang), z0 + h - 0.1)], 0.004, G)
            t = C.box(name + "tg", (0.11, 0.008, 0.06), col, loc=(tx + 0.05 * math.cos(ang), ty + 0.05 * math.sin(ang), z0 + h - 0.14), rot=(0, 0, ang + math.pi / 2), bevel=0.003)
    else:   # lying along y, its end toward the eye (at y0 = the given y)
        C.cyl(name, r, h, vellum(look), loc=(x, y + h / 2, z0), rot=(math.radians(90), 0, 0), verts=40)
        C.cyl(name + "e", r * 0.97, 0.008, roll_end(look), loc=(x, y - 0.004, z0), rot=(math.radians(90), 0, 0), verts=40)
        if knob:
            C.cyl(name + "k", r * 0.26, 0.05, G, loc=(x, y - 0.025, z0), rot=(math.radians(90), 0, 0), verts=20); C.sphere(name + "kb", r * 0.34, G, loc=(x, y - 0.06, z0), segs=20)
        if tag:
            C.tube(name + "th", [(x, y - 0.01, z0 - r), (x + 0.01, y - 0.05, z0 - r - 0.04), (x + 0.01, y - 0.06, z0 - r - 0.08)], 0.004, G)
            C.box(name + "tg", (0.1, 0.008, 0.055), tag[1], loc=(x + 0.01, y - 0.065, z0 - r - 0.12), bevel=0.003)

def lines_on(name, x0, x1, ztop, n, dz, y, look, rot=None, w=0.006):
    obs = []
    for k in range(n):
        L = (x1 - x0) * (0.62 + 0.38 * ((k * 37) % 10) / 10)
        obs.append(C.box("%s%d" % (name, k), (L, 0.003, w), ink(look), loc=(x0 + L / 2, y, ztop - k * dz)))
    return obs

# ---------- capsa: the scroll case ----------
def build_capsa(s, look):
    G, Gp = gold(look), gold(look, True)
    C.lathe("foot", [(0, 0), (0.66, 0), (0.685, 0.03), (0.64, 0.075), (0.6, 0.105), (0, 0.105)], 192, G); I.rope("rope", 0.67, 0.026, Gp, z=0.042)
    prof = [(0.0, 0.1), (0.57, 0.1), (0.6, 0.13), (0.6, 0.18), (0.565, 0.21), (0.555, 0.24), (0.555, 0.98), (0.58, 1.0), (0.588, 1.05),
            (0.562, 1.075), (0.532, 1.075), (0.532, 0.16), (0.0, 0.16)]
    C.lathe("case", prof, 192, G)
    C.lathe("band", [(0.556, 0.5), (0.569, 0.5), (0.569, 0.7), (0.556, 0.7)], 192, accent(look))
    for z in (0.49, 0.71):
        C.torus("fil%d" % int(z * 100), 0.569, 0.013, Gp, loc=(0, 0, z), major=192, minor=10)
    band_letters("w", "LECTOR", 0.575, 0.6, 0.1, Gp)
    st = I.engraved_star("star", 0.085, look, loc=(0, 0, 0), plate_r=0.1); stand_up(st, (0, -0.578, 0.33))
    # the scrolls standing in it: a ring of six round the middle one, a ring of eight outside; their tags in the palette's colours
    R = random.Random(11); spots = [(0.0, 0.0)] + [(0.19 * math.cos(k * math.pi / 3 + 0.3), 0.19 * math.sin(k * math.pi / 3 + 0.3)) for k in range(6)]
    spots += [(0.385 * math.cos(k * math.pi / 6 + 0.1), 0.385 * math.sin(k * math.pi / 6 + 0.1)) for k in range(12)]
    tagcol = [accent(look), vellum(look), ribbon(look)]
    for i, (x, y) in enumerate(spots):
        r = R.uniform(0.084, 0.096); top = R.uniform(1.13, 1.3)
        if i == 9:
            top = 1.58     # the one drawn up to be read
        # the tags hang over the rim on the scrolls of the front, so the case reads as a case of books
        tag = (math.atan2(y, x) if (x or y) else -math.pi / 2, tagcol[i % 3]) if (y < 0.12 and i >= 7) or i == 9 else None
        lean = None if i in (0, 9) else (Vector((-y, x, 0.0)).normalized() if (x or y) else Vector((1, 0, 0)), math.radians(R.uniform(3.0, 8.0)))
        scroll("sc%d" % i, x * 0.97, y * 0.97, 0.16, top - 0.16, r, look, tag=tag, lean=lean, knob=(i % 5 == 0 or i == 9),
               paper=(papyrus2(look) if i % 3 == 1 else None))
    # the drum fluted above and below its band, as the Library's columns are
    for k in range(40):
        a = 2 * math.pi * k / 40
        for z0_, z1_ in ((0.25, 0.47), (0.73, 0.96)):
            C.box("fl%d_%d" % (k, int(z0_ * 100)), (0.022, 0.018, z1_ - z0_), Gp, loc=(0.565 * math.cos(a), 0.565 * math.sin(a), (z0_ + z1_) / 2), rot=(0, 0, a + math.pi / 2), bevel=0.006)
    # a scroll drawn out and unrolled across the foot before the case, its lines of writing toward the eye
    C.cyl("ur_r", 0.07, 0.6, vellum(look), loc=(0.5, -0.78, 0.17), rot=(0, math.radians(90), 0), verts=40)
    for sx in (-1, 1):
        C.cyl("ur_e%d" % (sx > 0), 0.068, 0.008, roll_end(look), loc=(0.5 + sx * 0.304, -0.78, 0.17), rot=(0, math.radians(90), 0), verts=40)
        C.sphere("ur_k%d" % (sx > 0), 0.03, Gp, loc=(0.5 + sx * 0.36, -0.78, 0.17), segs=20)
    sheet = C.box("ur_s", (0.6, 0.5, 0.006), vellum(look), loc=(0.5, -0.5, 0.11), rot=(math.radians(-6), 0, 0))
    for k in range(6):
        L = 0.46 * (0.62 + 0.38 * ((k * 37) % 10) / 10)
        C.box("ur_l%d" % k, (L, 0.016, 0.004), ink(look), loc=(0.5 - 0.23 + L / 2, -0.66 + k * 0.06, 0.12 + 0.006 * k))

# ---------- armarium: the cabinet of niches ----------
def build_armarium(s, look):
    G, Gp = gold(look), gold(look, True)
    W, H, D = 1.5, 1.14, 0.44; z0 = 0.16
    C.box("plinth", (W + 0.16, D + 0.14, 0.1), G, loc=(0, 0, 0.1), bevel=0.02)
    for x in (-W / 2, W / 2):
        for y in (-D / 2, D / 2):
            C.sphere("ft%g%g" % (x, y), 0.055, Gp, loc=(x, y, 0.045), segs=24)
    C.box("back", (W, 0.03, H), accent(look), loc=(0, D / 2 - 0.015, z0 + H / 2))
    rows, cols = 3, 3; ch = H / rows; cw = W / cols
    for x in (-W / 2, W / 2):
        C.box("side%d" % (x > 0), (0.06, D, H + 0.04), G, loc=(x, 0, z0 + H / 2), bevel=0.012)
    for k in range(rows + 1):
        C.box("shelf%d" % k, (W, D, 0.04), G, loc=(0, 0, z0 + k * ch), bevel=0.01)
        C.box("lip%d" % k, (W, 0.02, 0.05), Gp, loc=(0, -D / 2 - 0.005, z0 + k * ch), bevel=0.006)
    for k in range(1, cols):
        C.box("div%d" % k, (0.035, D, H), G, loc=(-W / 2 + cw * k, 0, z0 + H / 2), bevel=0.008)
    # the entablature and the pediment over it, as on the Library's own front: a frieze with LECTOR, a cornice, a pointed gable
    zt = z0 + H
    C.box("frieze", (W + 0.3, D + 0.22, 0.13), accent(look), loc=(0, -0.08, zt + 0.085))
    w = I.text_flat("word", "LECTOR", (0, 0, 0), 0.085, Gp, "caps"); stand_up([w], (0, -D / 2 - 0.195, zt + 0.085))
    C.box("cornice", (W + 0.4, D + 0.3, 0.06), Gp, loc=(0, -0.08, zt + 0.18), bevel=0.018)
    bm = bmesh.new(); hw = (W + 0.4) / 2; ph = 0.38; y0, y1 = -D / 2 - 0.22, D / 2 + 0.06; zb = zt + 0.21
    f0 = [bm.verts.new(p) for p in ((-hw, y0, zb), (hw, y0, zb), (0, y0, zb + ph))]; f1 = [bm.verts.new(p) for p in ((-hw, y1, zb), (hw, y1, zb), (0, y1, zb + ph))]
    bm.faces.new(f0[::-1]); bm.faces.new(f1)
    for i in range(3):
        j = (i + 1) % 3; bm.faces.new((f0[i], f0[j], f1[j], f1[i]))
    me = bpy.data.meshes.new("ped"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("ped", me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(G)
    bm = bmesh.new(); ih = hw - 0.11; ip = ph - 0.09
    t = [bm.verts.new(p) for p in ((-ih, y0 - 0.004, zb + 0.04), (ih, y0 - 0.004, zb + 0.04), (0, y0 - 0.004, zb + 0.04 + ip * ih / hw))]
    bm.faces.new(t[::-1]); me = bpy.data.meshes.new("tymp"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("tymp", me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(accent(look))
    st = I.engraved_star("star", 0.07, look, loc=(0, 0, 0), plate_r=0.085); stand_up(st, (0, y0 - 0.012, zb + 0.13))
    # the scrolls lying in each niche, their ends toward the eye; tags on some
    R = random.Random(5); tagcol = [vellum(look), accent(look), ribbon(look)]
    for rr in range(rows):
        for cc in range(cols):
            x0 = -W / 2 + cw * cc; zb_ = z0 + rr * ch + 0.02
            n = R.choice((3, 4, 5)); pos = []
            r = 0.062
            for k in range(n):
                if k < 3:
                    pos.append((x0 + cw * (k + 0.5) / 3.0, zb_ + r))
                else:
                    pos.append((x0 + cw * (k - 3 + 1.0) / 3.0, zb_ + r * 2.7))
            for k, (x, z) in enumerate(pos):
                tg = (None, tagcol[(rr + cc + k) % 3]) if R.random() < 0.3 else None
                scroll("ar%d%d%d" % (rr, cc, k), x + R.uniform(-0.01, 0.01), -D / 2 + 0.02 + R.uniform(0.0, 0.05), z, D - 0.08, r * R.uniform(0.92, 1.05), look, tag=tg, axis="y")
    # two gilt columns at its front corners carrying the entablature, as an aedicula of the Library's front, on pedestals
    for x in (-W / 2 - 0.07, W / 2 + 0.07):
        C.box("ped%d" % (x > 0), (0.16, 0.16, 0.16), G, loc=(x, -D / 2 - 0.08, z0 + 0.08), bevel=0.012)
        C.lathe("col%d" % (x > 0), [(0, 0), (0.06, 0), (0.065, 0.02), (0.05, 0.05), (0.045, H - 0.2), (0.05, H - 0.17), (0, H - 0.17)], 48, Gp).location = (x, -D / 2 - 0.08, z0 + 0.16)
        C.lathe("cap%d" % (x > 0), [(0, 0), (0.05, 0), (0.075, 0.07), (0.09, 0.1), (0, 0.1)], 32, Gp).location = (x, -D / 2 - 0.08, z0 + H - 0.01 - 0.1 + 0.08)

# ---------- quires: the fan of leaves ----------
def leaf(name, W, H, look, bend=0.03):
    bm = bmesh.new(); nx = 14; vs = []
    for i in range(nx + 1):
        u = i / nx; x = -W / 2 + u * W; yy = bend * math.sin(math.pi * u)
        vs.append((bm.verts.new((x, yy, 0.0)), bm.verts.new((x, yy, H))))
    for i in range(nx):
        bm.faces.new((vs[i][0], vs[i + 1][0], vs[i + 1][1], vs[i][1]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(vellum(look)); so = o.modifiers.new("t", "SOLIDIFY"); so.thickness = 0.012; return o
def build_quires(s, look):
    G, Gp = gold(look), gold(look, True)
    # the stand: a turned foot, a stem with a rope collar, a clip that holds the leaves at their pin
    C.lathe("foot", [(0, 0), (0.42, 0), (0.44, 0.03), (0.38, 0.07), (0.1, 0.11), (0.06, 0.16), (0, 0.16)], 160, G); I.rope("rope", 0.43, 0.022, Gp, z=0.035)
    C.cyl("stem", 0.035, 0.42, G, loc=(0, 0, 0.37), verts=32)
    C.torus("knop", 0.05, 0.02, accent(look), loc=(0, 0, 0.3), major=48, minor=12)
    piv = Vector((0, 0, 0.62))
    W, H = 0.58, 0.92
    angs = (-38, -19, 0, 19, 38); R = random.Random(3)
    for k, a in enumerate(angs):
        depth = -(2 - abs(k - 2)) * 0.05 - (0.012 if a < 0 else 0.0)
        parts = [leaf("lf%d" % k, W, H, look, bend=0.0)]
        # its gilt edges, its lines of writing, a rubric at its head
        parts.append(C.box("lf%d_g" % k, (W, 0.014, 0.014), Gp, loc=(0, 0.0, H)))
        parts += lines_on("lf%d_l" % k, -W / 2 + 0.07, W / 2 - 0.07, H - 0.2, 11, 0.055, -0.009, look, w=0.012)
        parts.append(C.box("lf%d_r" % k, (0.26, 0.004, 0.022), accent(look), loc=(-W / 2 + 0.2, -0.012, H - 0.1)))
        if k == 2:
            ini = C.box("ini", (0.12, 0.006, 0.12), Gp, loc=(-W / 2 + 0.13, -0.014, H - 0.33), bevel=0.004)
            L = I.text_flat("iniL", "L", (0, 0, 0), 0.11, accent(look), "caps"); stand_up([L], (-W / 2 + 0.13, -0.02, H - 0.33)); parts += [ini]
            t = I.text_flat("title", "LECTOR", (0, 0, 0), 0.07, ink(look), "caps"); stand_up([t], (0.03, -0.016, H - 0.1)); parts.append(t)
        bpy.context.view_layer.update()
        M = Matrix.Translation(piv + Vector((0, depth, 0))) @ Matrix.Rotation(math.radians(-a), 4, "Y") @ Matrix.Translation((0, 0, -0.08))
        for o in parts:
            o.matrix_world = M @ o.matrix_world
    # the pin: a gilt rivet through the leaves, the wax seal on it bearing the star, two ribbon tails
    C.cyl("pin", 0.05, 0.16, Gp, loc=(0, -0.03, 0.56), rot=(math.radians(90), 0, 0), verts=48)
    C.cyl("seal", 0.12, 0.035, wax(look), loc=(0, -0.13, 0.56), rot=(math.radians(90), 0, 0), verts=64, bevel=0.012)
    st = I.engraved_star("star", 0.07, look, loc=(0, 0, 0), plate_r=0.085, plate_mat=wax(look)); stand_up(st, (0, -0.152, 0.56))
    for sx in (-1, 1):
        C.tube("rib%d" % sx, [(sx * 0.04, -0.12, 0.47), (sx * 0.09, -0.15, 0.36), (sx * 0.08, -0.14, 0.24), (sx * 0.12, -0.12, 0.14)], 0.016, ribbon(look), res=6)

# ---------- codex: the open book on its folding lectern ----------
def pages(name, side, W, H, look, lift=0.1):
    bm = bmesh.new(); nx = 28; top, bot = [], []
    for i in range(nx + 1):
        u = i / nx; x = side * (0.02 + u * W); z = 0.03 + lift * math.sin(math.pi * min(1, u * 1.15)) ** 0.6 * (1 - 0.25 * u)
        top.append([bm.verts.new((x, y, z)) for y in (-H / 2, H / 2)]); bot.append([bm.verts.new((x, y, 0.0)) for y in (-H / 2, H / 2)])
    for i in range(nx):
        a, b = top[i], top[i + 1]; bm.faces.new((a[0], b[0], b[1], a[1]) if side > 0 else (a[0], a[1], b[1], b[0]))
        c, d = bot[i], bot[i + 1]; bm.faces.new((c[1], d[1], d[0], c[0]) if side > 0 else (c[1], c[0], d[0], d[1]))
        for j in (0, 1):
            bm.faces.new((top[i][j], bot[i][j], bot[i + 1][j], top[i + 1][j]) if (side > 0) == (j == 0) else (top[i][j], top[i + 1][j], bot[i + 1][j], bot[i][j]))
    e = top[-1] + bot[-1][::-1]; bm.faces.new(e if side > 0 else e[::-1])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(vellum(look)); return o
def build_codex(s, look):
    G, Gp = gold(look), gold(look, True)
    W, H = 0.66, 0.94
    book = []
    for sx in (-1, 1):
        book.append(C.box("cover%d" % sx, (W + 0.07, H + 0.08, 0.04), leather(look), loc=(sx * (W / 2 + 0.035), 0, -0.022), bevel=0.012))
        book.append(pages("pg%d" % sx, sx, W, H, look))
        book.append(C.box("edge%d" % sx, (0.012, H, 0.045), Gp, loc=(sx * (W + 0.025), 0, 0.01)))
        for cy in (-1, 1):
            book.append(C.box("cn%d%d" % (sx, cy), (0.12, 0.12, 0.05), Gp, loc=(sx * (W + 0.05 - 0.06), cy * (H / 2 + 0.04 - 0.06), -0.018), bevel=0.012))
    book.append(C.cyl("spine", 0.04, H + 0.08, leather(look), loc=(0, 0, -0.02), rot=(math.radians(90), 0, 0), verts=32))
    for k in range(9):
        L = 0.48 * (0.62 + 0.38 * ((k * 37) % 10) / 10)
        book.append(C.box("ll%d" % k, (L, 0.008, 0.004), ink(look), loc=(-W * 0.5 - 0.02 + (L - 0.48) / 2, 0.32 - k * 0.075, 0.118 - 0.004 * k)))
        book.append(C.box("lr%d" % k, (L, 0.008, 0.004), ink(look), loc=(W * 0.5 + 0.02 + (L - 0.48) / 2, 0.2 - k * 0.07, 0.122 - 0.004 * k)))
    ini = C.box("ini", (0.13, 0.13, 0.006), Gp, loc=(W * 0.3, 0.33, 0.128), bevel=0.004); book.append(ini)
    L = I.text_flat("iniL", "L", (W * 0.3, 0.33, 0.134), 0.12, accent(look), "caps"); book.append(L)
    t = I.text_flat("title", "LECTOR", (W * 0.58, 0.36, 0.13), 0.06, ink(look), "caps"); book.append(t)
    book.append(C.tube("ribbon", [(0.02, H / 2 - 0.12, 0.07), (0.05, H / 2 + 0.06, 0.0), (0.03, H / 2 + 0.3, -0.12), (0.06, H / 2 + 0.45, -0.2)], 0.012, ribbon(look)))
    book.append(C.box("clasp", (0.06, 0.2, 0.045), Gp, loc=(W + 0.1, 0, -0.01), bevel=0.012))
    bpy.context.view_layer.update()
    M = Matrix.Translation((0, 0.02, 1.02)) @ Matrix.Rotation(math.radians(30), 4, "X")
    for o in book:
        o.matrix_world = M @ o.matrix_world
    # the folding lectern: two crossed legs each side, rails between them, a board under the book
    for sx in (-1, 1):
        x = sx * 0.62
        C.tube("lgA%d" % sx, [(x, -0.42, 0.02), (x, 0.0, 0.5), (x, 0.36, 0.95)], 0.032, G, res=6)
        C.tube("lgB%d" % sx, [(x, 0.42, 0.02), (x, 0.0, 0.5), (x, -0.36, 0.95)], 0.032, G, res=6)
        C.sphere("boss%d" % sx, 0.06, Gp, loc=(x, 0.0, 0.5), segs=24)
        for y in (-0.42, 0.42):
            C.sphere("ft%d%g" % (sx, y), 0.045, Gp, loc=(x, y, 0.03), segs=20)
    for y, z in ((-0.36, 0.95), (0.36, 0.95), (-0.42, 0.04), (0.42, 0.04)):
        C.cyl("rail%g%g" % (y, z), 0.022, 1.24, Gp, loc=(0, y, z), rot=(0, math.radians(90), 0), verts=24)
    C.cyl("axle", 0.026, 1.24, G, loc=(0, 0, 0.5), rot=(0, math.radians(90), 0), verts=24)
    st = I.engraved_star("star", 0.07, look, loc=(0, 0, 0), plate_r=0.085, plate_mat=accent(look)); stand_up(st, (0.0, -0.035, 0.5))
    C.cyl("starboss", 0.1, 0.04, Gp, loc=(0, -0.01, 0.5), rot=(math.radians(90), 0, 0), verts=48)

B = {"capsa": build_capsa, "armarium": build_armarium, "quires": build_quires, "codex": build_codex}
CAM = {"capsa": dict(el=27.0, az=-16.0), "armarium": dict(el=12.0, az=-18.0), "quires": dict(el=8.0, az=-10.0), "codex": dict(el=22.0, az=-16.0)}
if __name__ == "__main__":
    name = sys.argv[sys.argv.index("--") + 1]; sys.argv.pop(sys.argv.index("--") + 1)
    I.main(B[name], "lec2_%s_%s" % (name, PAL), CAM[name])
