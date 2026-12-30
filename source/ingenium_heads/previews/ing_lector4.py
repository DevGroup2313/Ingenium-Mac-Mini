"""ing_lector4.py NAME OUT [day|night|both] [SIZE] : Lector's instrument, new designs beside the four of ing_lector3 (30 December 2026).

Her words of those four (the cipher disc, the treasure binding, the reading dial, the scroll movement): "The lector preview designs seem a
bit too familiar and repetitive. I want to see different designs in addition to these ones to choose from." So these are not dials:
each is a reader's own object, drawn as it would be made, with real glass, real vellum and real ink.
  lens     the reading glass: a crystal lens in a gilt rim on a jointed gilt arm, held over an open manuscript, its letters seen larger
           through the glass
  lectern  the lectern: a turned gilt stand on three scrolled feet, its sloping desk holding an open book, a small oil lamp lit at its side
  quill    the inkwell and the quill: a cut-crystal well of violet ink in a gilt stand, its lid thrown back, a white quill standing in it,
           a letter folded and sealed in violet wax with the star, a gilt pen beside it
Gold by default (ING_METAL=gold), silver without it. The text on the pages is Lector's own description, put into Latin.
    ING_METAL=gold PYTHONPATH=<PIL> blender -b -P ing_lector4.py -- lens OUT both 1100"""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix
import ing_common as I
C = I.C

TMP = os.environ.get("ING_TMP", "/tmp")
TEXT = ("Lector legit applicationes tuas partem post partem, et cogitat clara voce dum legit, et scribit documenta quae tibi opus sunt. "
        "Operatur in hoc instrumento, aut cum exemplari alterius computatri tui. Quattuor gradibus: elige applicationes, lege eas partem "
        "post partem, scribe documenta, deinde serva ea ut Word, PDF aut paginam interretialem. ")


# ---------------- materials ----------------
def vellum(look, img):
    m, nt, b = C._bsdf("vellum_" + look + os.path.basename(img))
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(img); tx.interpolation = "Cubic"
    uv = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(uv.outputs["UV"], tx.inputs["Vector"])
    nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
    C._set(b, "Roughness", 0.62); C._set(b, "Subsurface Weight", 0.08); C._set(b, "Sheen Weight", 0.2)
    I._bump(nt, b, 180, 0.02)
    return m


def glass_clear(look):
    m, nt, b = C._bsdf("lensglass_" + look)
    C._set(b, "Base Color", (1, 1, 1, 1)); C._set(b, "Transmission Weight", 1.0); C._set(b, "Roughness", 0.0); C._set(b, "IOR", 1.52)
    C._set(b, "Dispersion", 0.02)
    return m


def ink_liquid(look):
    m, nt, b = C._bsdf("inkliq_" + look)
    C._set(b, "Base Color", (0.035, 0.012, 0.09, 1)); C._set(b, "Roughness", 0.04); C._set(b, "Coat Weight", 1.0); C._set(b, "Coat Roughness", 0.02)
    C._set(b, "Specular IOR Level", 0.6)
    return m


def leather(look):
    m, nt, b = C._bsdf("leather_" + look)
    C._set(b, "Base Color", ((0.12, 0.035, 0.20, 1) if look == "day" else (0.07, 0.02, 0.12, 1))); C._set(b, "Roughness", 0.55)
    C._set(b, "Coat Weight", 0.25); C._set(b, "Coat Roughness", 0.35); I._bump(nt, b, 90, 0.18)
    return m


def silk(look):
    m, nt, b = C._bsdf("silk_" + look)
    C._set(b, "Base Color", ((0.30, 0.10, 0.62, 1) if look == "day" else (0.22, 0.08, 0.48, 1))); C._set(b, "Roughness", 0.35)
    C._set(b, "Sheen Weight", 0.8); C._set(b, "Sheen Tint", (0.8, 0.7, 1.0, 1)) if "Sheen Tint" in b.inputs else None
    return m


def wax(look):
    m, nt, b = C._bsdf("wax_" + look)
    C._set(b, "Base Color", ((0.24, 0.05, 0.40, 1) if look == "day" else (0.18, 0.04, 0.32, 1))); C._set(b, "Roughness", 0.3)
    C._set(b, "Subsurface Weight", 0.25); C._set(b, "Coat Weight", 0.3)
    return m


def flame(look):
    m = bpy.data.materials.new("flame_" + look); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (1.0, 0.62, 0.22, 1); e.inputs["Strength"].default_value = 24.0 if look == "night" else 9.0
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs["Emission"], o.inputs["Surface"])
    return m


def feather_mat(look, img):
    """a white quill's vane: fine barbs (the picture's alpha), a little light through them"""
    m = bpy.data.materials.new("feather_" + look); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial"); b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (0.95, 0.93, 0.90, 1) if look == "day" else (0.78, 0.76, 0.80, 1)
    b.inputs["Roughness"].default_value = 0.55
    try: b.inputs["Subsurface Weight"].default_value = 0.35; b.inputs["Sheen Weight"].default_value = 0.6
    except Exception: pass
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(img); tx.image.colorspace_settings.name = "Non-Color"
    uv = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(uv.outputs["UV"], tx.inputs["Vector"])
    nt.links.new(tx.outputs["Color"], mx.inputs["Fac"]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    try: m.blend_method = "HASHED"
    except Exception: pass
    return m


# ---------------- pictures drawn for the pages and the feather ----------------
def page_image(path, side, look):
    """a page of the manuscript: Lector's description in Latin, a gilt initial on violet on the left page, a rubric, ruled margins"""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 900, 1260
    bg = (238, 226, 198)
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    rnd = random.Random(5 + side)
    # the vellum's own unevenness
    for i in range(1400):
        x, y = rnd.randrange(W), rnd.randrange(H); c = rnd.randrange(-9, 6)
        d.point((x, y), fill=(bg[0] + c, bg[1] + c, bg[2] + c - 2))
    fdir = I.FONTS or ""
    def f(name, size):
        for fn in sorted(os.listdir(fdir)) if os.path.isdir(fdir) else []:
            if name in fn:
                return ImageFont.truetype(os.path.join(fdir, fn), size)
        return ImageFont.load_default()
    body = f("Cormorant_Garamond_Light_SemiBold", 34); caps = f("Cinzel_Regular", 30); big = f("Cinzel_Regular", 150)
    ink = (38, 20, 52); rub = (112, 36, 120); gold = (196, 150, 70)
    x0, x1, y = 90, W - 90, 110
    d.line([(x0 - 20, 80), (x0 - 20, H - 80)], fill=(205, 190, 160), width=1); d.line([(x1 + 20, 80), (x1 + 20, H - 80)], fill=(205, 190, 160), width=1)
    d.text((x0, y), "LECTOR" if side == 0 else "DOCVMENTA", font=caps, fill=rub); y += 66
    words = (TEXT * 6).split(" ")
    wi = 0
    if side == 0:
        # the initial: a gilt letter on a violet ground, in a gilt frame
        d.rectangle([x0, y, x0 + 190, y + 190], fill=(70, 30, 110), outline=gold, width=6)
        d.text((x0 + 95, y + 98), "L", font=big, fill=gold, anchor="mm")
        for k in range(6):
            d.ellipse([x0 + 20 + k * 28, y + 168, x0 + 28 + k * 28, y + 176], fill=gold)
    while y < H - 140:
        xs = x0 + (215 if (side == 0 and y < 110 + 66 + 200) else 0); line = ""
        while wi < len(words):
            t = (line + " " + words[wi]).strip()
            if d.textlength(t, font=body) > (x1 - xs):
                break
            line = t; wi += 1
        d.text((xs, y), line, font=body, fill=ink); y += 46
    d.text((W // 2, H - 90), "i" if side == 0 else "ii", font=body, fill=rub, anchor="mm")
    im.save(path)
    return path


def feather_image(path):
    """the vane's barbs, white where there is feather: fine lines leaning from the shaft toward the tip, frayed at the edge"""
    from PIL import Image, ImageDraw
    W, H = 2048, 256
    im = Image.new("L", (W, H), 255); d = ImageDraw.Draw(im); rnd = random.Random(11)
    for i in range(0, W, 3):
        t = i / W
        width = (math.sin(math.pi * min(1.0, t * 1.15)) ** 0.7) * (H - 8)
        if t < 0.08: width *= t / 0.08
        L = width * (0.82 + 0.18 * rnd.random())
        if rnd.random() < 0.04: L *= 0.6          # a split in the vane, as a real quill has
        x2 = i + L * 0.55
        d.line([(i, 0), (x2, L)], fill=int(150 + 60 * rnd.random()), width=2)
    im.save(path)
    return path


# ---------------- an open book ----------------
def open_book(look, W=0.62, H=0.86, rise=0.06, thick=0.07, loc=(0, 0, 0), tilt=0.0, rotz=0.0):
    """two curved page blocks rising from the gutter, gilt edges, a leather cover beneath, a violet ribbon from the gutter"""
    parts = []
    for side in (0, 1):
        img = page_image(os.path.join(TMP, "lec4_page%d.png" % side), side, look)
        mat = vellum(look, img)
        sg = -1 if side == 0 else 1
        nx, ny = 40, 2
        verts, faces, uvs = [], [], []
        for i in range(nx + 1):
            u = i / nx; x = sg * W * u
            z = thick + rise * math.sin(math.pi * 0.5 * min(1.0, u * 1.9)) * (1.0 - 0.25 * u) - 0.02 * (1 - u) ** 6
            for j in range(ny + 1):
                v = j / ny; y = -H / 2 + H * v
                verts.append((x, y, z))
        for i in range(nx):
            for j in range(ny):
                a = i * (ny + 1) + j
                faces.append((a, a + ny + 1, a + ny + 2, a + 1) if side else (a, a + 1, a + ny + 2, a + ny + 1))
        me = bpy.data.meshes.new("page%d" % side); me.from_pydata(verts, [], faces); me.update()
        uvl = me.uv_layers.new(name="UVMap")
        for poly in me.polygons:
            for li in poly.loop_indices:
                vi = me.loops[li].vertex_index; i, j = vi // (ny + 1), vi % (ny + 1)
                u = i / nx; uvl.data[li].uv = ((1 - u) if side == 0 else u, j / ny)
        o = bpy.data.objects.new("page%d" % side, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat)
        for p in me.polygons: p.use_smooth = True
        parts.append(o)
        # the page block's fore-edge, gilt
        e = C.box("edge%d" % side, (0.012, H - 0.01, thick + rise * 0.55), I.silver(look, True), loc=(sg * (W + 0.003), 0, (thick + rise * 0.55) / 2), bevel=0.003)
        parts.append(e)
        # the block itself under the curve, its long edges gilt
        for yy in (-H / 2 + 0.004, H / 2 - 0.004):
            b = C.box("blk%d" % side, (W - 0.02, 0.01, thick + rise * 0.5), I.silver(look, True), loc=(sg * W / 2, yy, (thick + rise * 0.5) / 2), bevel=0.002)
            parts.append(b)
    cov = C.box("cover", (2 * W + 0.08, H + 0.08, 0.022), leather(look), loc=(0, 0, -0.011), bevel=0.008); parts.append(cov)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(C.sphere("boss", 0.022, I.silver(look, True), loc=(sx * (W - 0.02), sy * (H / 2 + 0.01), -0.01), segs=24))
    # the ribbon: from the gutter's head, over the lower page, out past its foot
    pts = [(0.0, H / 2 - 0.05, thick + 0.01), (0.03, 0.1, thick + 0.012), (0.05, -H / 2 + 0.02, thick + 0.01), (0.06, -H / 2 - 0.05, thick - 0.05), (0.07, -H / 2 - 0.08, -0.12)]
    cu = bpy.data.curves.new("ribbon", "CURVE"); cu.dimensions = "3D"; cu.extrude = 0.014; cu.resolution_u = 16
    sp = cu.splines.new("NURBS"); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    sp.use_endpoint_u = True; sp.order_u = 4
    rb = bpy.data.objects.new("ribbon", cu); bpy.context.scene.collection.objects.link(rb); rb.data.materials.append(silk(look)); parts.append(rb)
    root = bpy.data.objects.new("book", None); bpy.context.scene.collection.objects.link(root)
    for p in parts: p.parent = root
    root.location = loc; root.rotation_euler = (tilt, 0, rotz)
    return root


# ---------------- the reading glass ----------------
def build_lens(s, look):
    g, gp = I.silver(look), I.silver(look, True)
    # the stand: a gilt tray on four feet, a violet enamel panel let into it, a rope round its edge
    C.box("tray", (2.0, 1.36, 0.07), g, loc=(0, 0, 0.115), bevel=0.02)
    C.box("panel", (1.82, 1.18, 0.012), I.enamel(look), loc=(0, 0, 0.152), bevel=0.004)
    for sx in (-1, 1):
        for sy in (-1, 1):
            C.lathe("foot", [(0, 0), (0.06, 0), (0.075, 0.03), (0.05, 0.06), (0.065, 0.08), (0, 0.08)], 48, gp).location = (sx * 0.9, sy * 0.58, 0)
    C.box("moulding", (2.06, 1.42, 0.03), gp, loc=(0, 0, 0.09), bevel=0.012)
    # the book on a low sloping rest
    C.box("rest", (1.6, 1.06, 0.04), g, loc=(0, 0.02, 0.19), bevel=0.01)
    open_book(look, W=0.66, H=0.92, loc=(0, 0.02, 0.215), tilt=math.radians(6))
    # the arm: a turned column at the back right, a knuckle, an arm over the left page, a second knuckle, the fork, the lens
    cx, cy = 0.86, 0.5
    C.lathe("col", [(0, 0.15), (0.075, 0.15), (0.08, 0.19), (0.05, 0.23), (0.036, 0.3), (0.03, 0.9), (0.04, 0.94), (0.03, 0.98), (0.028, 1.32), (0, 1.32)], 64, g).location = (cx, cy, 0)
    C.sphere("knuckle1", 0.055, gp, loc=(cx, cy, 1.36), segs=48)
    for sx in (-1, 1):
        C.cyl("k1p", 0.05, 0.012, gp, loc=(cx + sx * 0.03, cy, 1.36), rot=(0, math.radians(90), 0), verts=40)
    lx, ly, lz = -0.34, 0.06, 0.47              # the lens's centre, low over the left page
    # the lens: tilted to face the eye a little, a crystal in a gilt rim with a rope round it
    lens_root = bpy.data.objects.new("lensroot", None); s.collection.objects.link(lens_root)
    R0 = 0.30
    lens = C.lathe("lens", [(0, -0.026), (R0 * 0.5, -0.02), (R0 * 0.8, -0.011), (R0, -0.003), (R0, 0.003), (R0 * 0.8, 0.011), (R0 * 0.5, 0.02), (0, 0.026)], 128, glass_clear(look))
    rim = C.lathe("rim", [(R0 - 0.004, -0.02), (R0 + 0.03, -0.02), (R0 + 0.036, 0.0), (R0 + 0.03, 0.02), (R0 - 0.004, 0.02), (R0 - 0.01, 0.0)], 160, gp)
    rp = I.rope("lensrope", R0 + 0.045, 0.016, gp, z=0.0)
    fork = C.tube("fork", [(0.0, R0 + 0.05, 0.0), (0.0, R0 + 0.16, 0.0)], 0.018, g, res=6)
    jewel_ = I.gem("lensgem", 0.03, I.crystal(look), loc=(0.0, R0 + 0.05, 0.03))
    for o in (lens, rim, rp, fork, jewel_):
        o.parent = lens_root
    lens_root.location = (lx, ly, lz); lens_root.rotation_euler = (math.radians(14), 0, math.radians(-8))
    bpy.context.view_layer.update()
    fe = lens_root.matrix_world @ Vector((0.0, R0 + 0.16, 0.0))
    ex, ey, ez = (cx + fe.x) / 2 + 0.1, (cy + fe.y) / 2 + 0.12, max(1.42, fe.z + 0.18)
    C.tube("arm1", [(cx, cy, 1.36), (ex, ey, ez)], 0.028, g, res=6)
    C.sphere("knuckle2", 0.045, gp, loc=(ex, ey, ez), segs=48)
    C.tube("arm2", [(ex, ey, ez), tuple(fe)], 0.024, g, res=6)
    C.sphere("knuckle3", 0.03, gp, loc=tuple(fe), segs=32)
    # a small gilt plate on the tray's front with the name
    C.box("plate", (0.5, 0.02, 0.06), gp, loc=(0, -0.69, 0.115), bevel=0.006)
    t = I.text_flat("name", "LECTOR", (0, -0.702, 0.115), 0.042, I.enamel(look), "caps"); t.rotation_euler = (math.radians(90), 0, 0)


# ---------------- the lectern ----------------
def build_lectern(s, look):
    g, gp = I.silver(look), I.silver(look, True)
    # three scrolled feet about a turned knop
    for k in range(3):
        a = math.radians(90 + 120 * k); ca, sa = math.cos(a), math.sin(a)
        pts = [(0.08 * ca, 0.08 * sa, 0.34), (0.3 * ca, 0.3 * sa, 0.28), (0.52 * ca, 0.52 * sa, 0.12), (0.6 * ca, 0.6 * sa, 0.03), (0.56 * ca, 0.56 * sa, 0.0)]
        C.tube("leg%d" % k, pts, 0.034, g, res=6)
        C.torus("scroll%d" % k, 0.05, 0.018, gp, loc=(0.6 * ca, 0.6 * sa, 0.06), rot=(math.radians(90), 0, a + math.pi / 2), major=48, minor=12)
        C.sphere("toe%d" % k, 0.035, gp, loc=(0.6 * ca, 0.6 * sa, 0.0), segs=24)
    # the stem: a vase, knops and collars, the rope at its waist
    prof = [(0, 0.26), (0.14, 0.26), (0.15, 0.3), (0.10, 0.36), (0.12, 0.42), (0.16, 0.52), (0.15, 0.62), (0.08, 0.72), (0.06, 0.8), (0.085, 0.84), (0.085, 0.88),
            (0.05, 0.92), (0.042, 1.4), (0.07, 1.46), (0.07, 1.5), (0.05, 1.54), (0.045, 1.86), (0.09, 1.9), (0.09, 1.95), (0, 1.95)]
    C.lathe("stem", [(r * 1.35, z) for r, z in prof], 96, g)
    I.rope("stemrope", 0.125, 0.026, gp, z=0.86)
    I.rope("stemrope2", 0.07, 0.02, gp, z=1.48)
    # the desk: a gilt frame sloping toward the eye, an enamel panel, a ledge for the book's foot
    desk = bpy.data.objects.new("desk", None); s.collection.objects.link(desk)
    parts = [C.box("deskplate", (1.66, 1.16, 0.05), g, loc=(0, 0, 0), bevel=0.012),
             C.box("deskpanel", (1.5, 1.0, 0.01), I.enamel(look), loc=(0, 0, 0.028), bevel=0.003),
             C.box("ledge", (1.6, 0.05, 0.1), gp, loc=(0, -0.59, 0.05), bevel=0.01)]
    # the crest over the desk's head: a gilt half-moon with an enamel field and the star engraved in it, a rope along its arc
    def half_disc(name, r, y0, y1, mat, z0=0.0):
        bm = bmesh.new(); n = 48
        f = [bm.verts.new((r * math.cos(math.pi * k / n), y0, z0 + r * math.sin(math.pi * k / n))) for k in range(n + 1)]
        b_ = [bm.verts.new((r * math.cos(math.pi * k / n), y1, z0 + r * math.sin(math.pi * k / n))) for k in range(n + 1)]
        bm.faces.new(f); bm.faces.new(list(reversed(b_)))
        for k in range(n):
            bm.faces.new((f[k], b_[k], b_[k + 1], f[k + 1]))
        bm.faces.new((f[n], b_[n], b_[0], f[0]))
        me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat)
        return o
    parts.append(half_disc("crest", 0.34, 0.56, 0.62, g, 0.02))
    parts.append(half_disc("crestfield", 0.27, 0.545, 0.56, I.enamel(look), 0.05))
    st = I.engraved_star("creststar", 0.15, look, loc=(0, 0.54, 0.17), rings=False)
    se = bpy.data.objects.new("starpivot", None); bpy.context.scene.collection.objects.link(se); se.location = (0, 0.54, 0.17)
    bpy.context.view_layer.update()
    for o in (st if isinstance(st, (list, tuple)) else [st]):
        o.parent = se; o.matrix_parent_inverse = se.matrix_world.inverted()
    se.rotation_euler = (math.radians(90), 0, 0); parts.append(se)
    arc = [(0.36 * math.cos(math.pi * k / 40), 0.59, 0.02 + 0.36 * math.sin(math.pi * k / 40)) for k in range(41)]
    parts.append(C.tube("crestrim", arc, 0.016, gp, res=6))
    for p in parts: p.parent = desk
    bk = open_book(look, W=0.72, H=1.0, loc=(0, -0.02, 0.03)); bk.parent = desk
    desk.location = (0, 0.02, 2.06); desk.rotation_euler = (math.radians(28), 0, 0)
    C.lathe("deskcollar", [(0, 1.94), (0.12, 1.94), (0.13, 1.98), (0.09, 2.02), (0, 2.02)], 48, gp)
    # the lamp: a Roman lucerna on a bracket at the stem's side, its flame lit
    bx = 0.5
    C.tube("bracket", [(0.06, 0.0, 1.5), (0.25, 0.0, 1.6), (bx, 0.0, 1.52)], 0.022, g, res=6)
    C.lathe("lampbody", [(0, 0.0), (0.12, 0.0), (0.165, 0.045), (0.155, 0.09), (0.1, 0.112), (0.045, 0.105), (0, 0.105)], 48, gp).location = (bx, 0.0, 1.46)
    C.tube("nozzle", [(bx, -0.09, 1.52), (bx, -0.22, 1.528), (bx, -0.26, 1.535)], 0.034, gp, res=6)
    C.torus("lamphandle", 0.05, 0.012, gp, loc=(bx, 0.16, 1.55), rot=(0, math.radians(90), 0), major=32, minor=10)
    fl = C.lathe("flame", [(0, 0), (0.026, 0.014), (0.032, 0.055), (0.018, 0.11), (0, 0.17)], 24, flame(look)); fl.location = (bx, -0.275, 1.54)
    fl.visible_shadow = False
    L = bpy.data.lights.new("lamplight", "POINT"); L.energy = 30.0 if look == "night" else 6.0; L.color = (1.0, 0.62, 0.3); L.shadow_soft_size = 0.02
    lo = bpy.data.objects.new("lamplight", L); s.collection.objects.link(lo); lo.location = (bx, -0.275, 1.61)


# ---------------- the inkwell and the quill ----------------
def build_quill(s, look):
    g, gp = I.silver(look), I.silver(look, True)
    # the stand: a gilt tray with rounded ends, a bead round its rim, on four ball feet, a groove for the pen at its front
    prof = []
    for k in range(65):
        a = 2 * math.pi * k / 64; x, y = math.cos(a), math.sin(a)
        r = 1.0 / max(abs(x) ** 4 + abs(y / 0.55) ** 4, 1e-6) ** 0.25
        prof.append((r * x * 0.95, r * y * 0.95))
    bm = bmesh.new()
    top = [bm.verts.new((x, y, 0.16)) for x, y in prof[:-1]]; bot = [bm.verts.new((x * 0.96, y * 0.96, 0.08)) for x, y in prof[:-1]]
    bm.faces.new(top)
    for i in range(len(top)):
        j = (i + 1) % len(top); bm.faces.new((bot[i], bot[j], top[j], top[i]))
    bm.faces.new(list(reversed(bot)))
    me = bpy.data.meshes.new("tray"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("tray", me); s.collection.objects.link(o); me.materials.append(g)
    md = o.modifiers.new("bv", "BEVEL"); md.width = 0.015; md.segments = 3
    for p in me.polygons: p.use_smooth = True
    beads = []
    for i in range(0, len(prof) - 1):
        x, y = prof[i]
        for t in (0.0, 0.5):
            x2, y2 = prof[i + 1]; xx, yy = x + (x2 - x) * t, y + (y2 - y) * t
            beads.append(C.sphere("bead", 0.016, gp, loc=(xx * 1.005, yy * 1.005, 0.165), segs=12))
    for sx in (-1, 1):
        for sy in (-1, 1):
            C.sphere("ball", 0.05, gp, loc=(sx * 0.7, sy * 0.36, 0.05), segs=32)
    C.box("groove", (1.3, 0.09, 0.012), I.enamel(look), loc=(0, -0.36, 0.166), bevel=0.003)
    # a gilt pen in the groove
    C.tube("pen", [(-0.5, -0.36, 0.2), (0.45, -0.37, 0.2)], 0.016, gp, res=6)
    nib = C.lathe("nib", [(0, 0), (0.016, 0), (0.0, 0.11)], 24, I.silver(look, True))
    nib.location = (0.45, -0.37, 0.2); nib.rotation_euler = (0, math.radians(90), 0)
    # the inkwell: cut crystal, its edges bevelled into facets, a well of violet ink, a gilt collar, its domed lid thrown back
    ix, iy = 0.28, 0.05
    w = C.box("well", (0.44, 0.44, 0.36), I.crystal(look) if False else glass_cut(look), loc=(ix, iy, 0.16 + 0.18), bevel=0.06)
    w.modifiers["bevel"].segments = 2
    C.cyl("ink", 0.12, 0.2, ink_liquid(look), loc=(ix, iy, 0.16 + 0.2), verts=64)
    C.lathe("collar", [(0.125, 0.52), (0.15, 0.52), (0.16, 0.54), (0.15, 0.56), (0.125, 0.56)], 64, gp).location = (ix, iy, 0)
    lid = C.lathe("lid", [(0, 0.0), (0.16, 0.0), (0.165, 0.012), (0.13, 0.05), (0.07, 0.08), (0.03, 0.09), (0.035, 0.11), (0.0, 0.12)], 64, gp)
    lid.location = (ix, iy + 0.17, 0.56); lid.rotation_euler = (math.radians(-112), 0, 0)
    C.cyl("hinge", 0.014, 0.08, gp, loc=(ix, iy + 0.16, 0.56), rot=(0, math.radians(90), 0), verts=24)
    # the quill: a white feather rising from the well, its shaft into the ink
    fimg = feather_image(os.path.join(TMP, "lec4_feather.png"))
    fm = feather_mat(look, fimg)
    base = Vector((ix - 0.02, iy - 0.01, 0.3)); tipv = Vector((-0.7, 0.3, 1.85))
    d = (tipv - base); Ln = d.length; dn = d.normalized()
    side = dn.cross(Vector((0, -1, 0))).normalized(); up = side.cross(dn).normalized()
    shaft_pts = []
    for i in range(25):
        t = i / 24; p = base + d * t + up * (0.06 * math.sin(math.pi * t))
        shaft_pts.append(tuple(p))
    C.tube("rachis", shaft_pts, 0.013, I.ivory_shaft(look) if hasattr(I, "ivory_shaft") else shaft_mat(look), res=4)
    # the vanes: shaped as a real quill's are (narrow at the foot, broadest a third of the way up, rounding to the tip, the inner vane
    # narrower than the outer), each a curved surface finished with the barbs' fine lines and a little light through it
    fm2 = vane_mat(look, fimg)
    for sg in (-1, 1):
        verts, faces = [], []
        n, m = 70, 4
        for i in range(n + 1):
            t = 0.30 + 0.70 * i / n; p = base + d * t + up * (0.06 * math.sin(math.pi * t))
            q = (t - 0.30) / 0.70
            wmax = 0.19 * (0.58 if sg < 0 else 1.0)
            w = wmax * (math.sin(math.pi * min(1.0, q * 1.08)) ** 0.55) * (1.0 - 0.15 * q)
            for k in range(m + 1):
                f = k / m
                droop = -0.035 * f * f * math.sin(math.pi * q) + 0.012 * f
                pt = p + side * (sg * w * f) + up * droop + dn * (0.05 * f)
                verts.append(tuple(pt))
        for i in range(n):
            for k in range(m):
                a = i * (m + 1) + k; faces.append((a, a + m + 1, a + m + 2, a + 1))
        me = bpy.data.meshes.new("vane"); me.from_pydata(verts, [], faces); me.update()
        uvl = me.uv_layers.new(name="UVMap")
        for poly in me.polygons:
            for li in poly.loop_indices:
                vi = me.loops[li].vertex_index; i, k = vi // (m + 1), vi % (m + 1)
                uvl.data[li].uv = (i / n, k / m)
        vo = bpy.data.objects.new("vane", me); s.collection.objects.link(vo); me.materials.append(fm2)
        for p in me.polygons: p.use_smooth = True
        sd = vo.modifiers.new("sub", "SUBSURF"); sd.levels = 1; sd.render_levels = 2
    # a letter folded and sealed in violet wax, with the star, tied with a violet ribbon
    lx, ly = -0.42, -0.02
    lt = C.box("letter", (0.62, 0.42, 0.04), vellum(look, page_image(os.path.join(TMP, "lec4_letter.png"), 1, look)), loc=(lx, ly, 0.19), bevel=0.006)
    lt.rotation_euler = (0, 0, math.radians(-8))
    seal = C.lathe("seal", [(0, 0), (0.07, 0), (0.078, 0.008), (0.072, 0.02), (0.05, 0.026), (0, 0.026)], 48, wax(look)); seal.location = (lx + 0.02, ly - 0.02, 0.21)
    I.engraved_star("sealstar", 0.042, look, loc=(lx + 0.02, ly - 0.02, 0.237), rings=False)
    C.tube("tie", [(lx - 0.34, ly + 0.05, 0.2), (lx - 0.1, ly + 0.02, 0.214), (lx + 0.3, ly - 0.06, 0.214), (lx + 0.36, ly - 0.08, 0.19)], 0.008, silk(look), res=4)


def vane_mat(look, img):
    """a white feather's vane: solid, its barbs drawn as fine lines in its colour and its relief, light passing a little through it"""
    m, nt, b = C._bsdf("vane_" + look)
    C._set(b, "Base Color", ((0.96, 0.95, 0.93, 1) if look == "day" else (0.80, 0.79, 0.84, 1))); C._set(b, "Roughness", 0.5)
    C._set(b, "Subsurface Weight", 0.3); C._set(b, "Sheen Weight", 0.7)
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(img); tx.image.colorspace_settings.name = "Non-Color"
    uv = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(uv.outputs["UV"], tx.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.002
    nt.links.new(tx.outputs["Color"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.82; mr.inputs["To Max"].default_value = 1.0
    nt.links.new(tx.outputs["Color"], mr.inputs["Value"])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1.0
    mx.inputs["A"].default_value = b.inputs["Base Color"].default_value
    cc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(mr.outputs["Result"], cc.inputs[k]) for k in range(3)]
    nt.links.new(cc.outputs["Color"], mx.inputs["B"]); nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    return m


def glass_cut(look):
    m, nt, b = C._bsdf("cutglass_" + look)
    C._set(b, "Base Color", (0.97, 0.96, 1.0, 1)); C._set(b, "Transmission Weight", 1.0); C._set(b, "Roughness", 0.0); C._set(b, "IOR", 1.56); C._set(b, "Dispersion", 0.04)
    return m


def shaft_mat(look):
    m, nt, b = C._bsdf("shaft_" + look)
    C._set(b, "Base Color", ((0.92, 0.88, 0.80, 1) if look == "day" else (0.74, 0.71, 0.70, 1))); C._set(b, "Roughness", 0.3); C._set(b, "Subsurface Weight", 0.3)
    return m


B = {"lens": build_lens, "lectern": build_lectern, "quill": build_quill}
CAM = {"lens": dict(el=24.0, az=-16.0, lens=80), "lectern": dict(el=14.0, az=-18.0, lens=80), "quill": dict(el=22.0, az=-20.0, lens=80)}


def build_for(name):
    """(Ingenium 9.11) for ing_layers.py"""
    return B[name]


if __name__ == "__main__":
    name = sys.argv[sys.argv.index("--") + 1]; sys.argv.pop(sys.argv.index("--") + 1)
    I.main(B[name], "lec4_" + name, CAM[name], face=False)
