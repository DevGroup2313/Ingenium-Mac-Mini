"""window_plate.py SPEC.json ARCADE MODE OUT.exr : the tall arches of one of the elven valley's two great arcades made real windows, built in 3D and
rendered (Blender 5.3 as a Python module), to stand in the arcade's own arches in the valley's picture (1 January 2027).

The owner's words (1 January 2027): through the arches, "windows filled with rocks"; of them painted dark, "no texture, definition or depth ...
too clean and painted on"; of a gallery behind them, "They are floating on air and thick stony walls inside of the would-be windows, these are
just not correct." So each arch is what it looks like, a window of the hall: a solid sill wall of the arcade's own stone from the floor to the
sill (the hall stands on masonry, not on air), a projecting sill course, and above it plate tracery (an outer frame, a mullion, two pointed
lights each crossed by two transoms, a round light in the head), glazed with small diamond panes of old glass in lead, each pane set a little
askew as old glass is, so each catches the sky and the shore a little differently. By Day the glass is dark and flecked with the sky; by Night
the moon's sky in it, and (MODE lamps) a third of the windows lit warm from within, the tracery and the lead dark against the light.
MODE: day_sun | day_sky | moon_sun | moon_sky | lamps. Units, camera and light as gallery_plate.py's."""
import bpy, bmesh, json, math, os, sys, hashlib

spec = json.load(open(sys.argv[1]))
A = spec['arcades'][int(sys.argv[2])]
MODE, OUT = sys.argv[3], sys.argv[4]
DEPTH = float(sys.argv[5]) if len(sys.argv) > 5 else 64.0       # how far behind the columns the back wall stands (points)
SS = int(os.environ.get('SS', '3'))
SPP = int(os.environ.get('SPP', '128'))
TEX = os.environ['PH_TEX']
TILT = math.radians(3.0)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
yb, ys0, yap0, top = A['base'], A['ys'], A['yap'], A['top']
x0, x1 = A['x']
bays = A['bays']                                  # [xl, xr, offset of this arch's height (rows)]
MARGIN = 80.0
XL, XR = x0 - MARGIN, x1 + MARGIN
ZTOP = yb - top + 120.0                           # the arcade's front rises well above the stretch drawn (its shadow reaches far in)
T = float(A['half'])                              # half the front's thickness: a column's half width
D = DEPTH


def arch_poly(xl, xr, off, zfoot, n=24):
    """the outline of one pointed arch opening (x, z), its feet at zfoot, as spec.py measured it: two arcs of one circle, springing at the
    columns and meeting at the apex"""
    a = (xr - xl) / 2.0
    h = max(ys0 - yap0, 2.0)
    R = (h * h + a * a) / (2 * a)
    xm = (xl + xr) / 2.0
    pts = [(xl, zfoot), (xr, zfoot)]
    for i in range(n + 1):                       # from the right column up to the apex, then down to the left column
        u = a * (1 - i / n)
        y = ys0 - math.sqrt(max(R * R - (u + R - a) ** 2, 0.0)) + off
        pts.append((xm + u, yb - y))
    for i in range(1, n + 1):
        u = a * i / n
        y = ys0 - math.sqrt(max(R * R - (u + R - a) ** 2, 0.0)) + off
        pts.append((xm - u, yb - y))
    return pts


def pointed(xm, w, z0, z1, n=16):
    """a pointed doorway or lancet (x, z): straight sides from z0, a pointed head reaching z1 (equilateral)"""
    a = w / 2.0
    R = w
    h = math.sqrt(R * R - a * a) * 0.92
    zs = z1 - h
    pts = [(xm - a, z0), (xm + a, z0)]
    for i in range(n + 1):
        u = a * (1 - i / n)
        pts.append((xm + u, zs + math.sqrt(max(R * R - (u + R - a) ** 2, 0.0)) * (h / math.sqrt(R * R - a * a))))
    for i in range(1, n + 1):
        u = a * i / n
        pts.append((xm - u, zs + math.sqrt(max(R * R - (u + R - a) ** 2, 0.0)) * (h / math.sqrt(R * R - a * a))))
    return pts


def prism(name, pts, y0, y1, mat=None):
    """a 2D outline (x, z) drawn out from depth y0 to y1"""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    f = [bm.verts.new((x, y0, z)) for x, z in pts]
    b = [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(list(reversed(f)))
    bm.faces.new(b)
    k = len(pts)
    for i in range(k):
        bm.faces.new((f[i], f[(i + 1) % k], b[(i + 1) % k], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    if mat:
        ob.data.materials.append(mat)
    return ob


def box(name, x0_, x1_, y0_, y1_, z0_, z1_, mat=None):
    return prism(name, [(x0_, z0_), (x1_, z0_), (x1_, z1_), (x0_, z1_)], y0_, y1_, mat)


def cut(target, cutters, name):
    """the cutters taken out of the target (kept as a modifier: the render sees the result); the cutters are not drawn"""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    for c in cutters:
        bm.from_mesh(c.data)
    bm.to_mesh(me)
    bm.free()
    for c in cutters:
        bpy.data.objects.remove(c, do_unlink=True)
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    ob.hide_render = True
    ob.hide_viewport = True
    m = target.modifiers.new('cut', 'BOOLEAN')
    m.operation = 'DIFFERENCE'
    m.object = ob
    m.solver = 'EXACT'
    dg = bpy.context.evaluated_depsgraph_get()
    me2 = bpy.data.meshes.new_from_object(target.evaluated_get(dg))
    target.modifiers.clear()
    old = target.data
    target.data = me2
    bpy.data.meshes.remove(old)
    bpy.data.objects.remove(ob, do_unlink=True)
    return target


# --- materials: photo scans (Poly Haven, CC0), box-projected in the picture's own points
def scan_mat(name, scan, tint, period, rough=1.0, bump=0.6, emit=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bs = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1.0 / period, 1.0 / period, 1.0 / period)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])

    def img(kind, colour=True):
        n = nt.nodes.new('ShaderNodeTexImage')
        n.image = bpy.data.images.load(os.path.join(TEX, scan, '%s_%s_1k.jpg' % (scan, kind)))
        if not colour:
            n.image.colorspace_settings.name = 'Non-Color'
        n.projection = 'BOX'
        n.projection_blend = 0.25
        nt.links.new(mp.outputs['Vector'], n.inputs['Vector'])
        return n
    dif, rgh, dsp = img('diff'), img('rough', False), img('disp', False)
    mix = nt.nodes.new('ShaderNodeVectorMath')
    mix.operation = 'MULTIPLY'
    nt.links.new(dif.outputs['Color'], mix.inputs[0])
    mix.inputs[1].default_value = (tint[0], tint[1], tint[2])
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = 0.02
    nz.inputs['Detail'].default_value = 4.0
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    blot = nt.nodes.new('ShaderNodeMapRange')
    blot.inputs['From Min'].default_value, blot.inputs['From Max'].default_value = 0.3, 0.7
    blot.inputs['To Min'].default_value, blot.inputs['To Max'].default_value = 0.80, 1.04
    nt.links.new(nz.outputs['Fac'], blot.inputs['Value'])
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    foot = nt.nodes.new('ShaderNodeMapRange')
    foot.inputs['From Min'].default_value, foot.inputs['From Max'].default_value = 0.0, 38.0
    foot.inputs['To Min'].default_value, foot.inputs['To Max'].default_value = 0.74, 1.0
    nt.links.new(sep.outputs['Z'], foot.inputs['Value'])
    gm = nt.nodes.new('ShaderNodeMath'); gm.operation = 'MULTIPLY'
    nt.links.new(blot.outputs['Result'], gm.inputs[0]); nt.links.new(foot.outputs['Result'], gm.inputs[1])
    mix2 = nt.nodes.new('ShaderNodeVectorMath'); mix2.operation = 'SCALE'
    nt.links.new(mix.outputs['Vector'], mix2.inputs[0]); nt.links.new(gm.outputs[0], mix2.inputs['Scale'])
    nt.links.new(mix2.outputs['Vector'], bs.inputs['Base Color'])
    mr = nt.nodes.new('ShaderNodeMath')
    mr.operation = 'MULTIPLY'
    mr.inputs[1].default_value = rough
    nt.links.new(rgh.outputs['Color'], mr.inputs[0])
    nt.links.new(mr.outputs[0], bs.inputs['Roughness'])
    bp = nt.nodes.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = bump
    bp.inputs['Distance'].default_value = 0.8
    nt.links.new(dsp.outputs['Color'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], bs.inputs['Normal'])
    nt.links.new(bs.outputs['BSDF'], out.inputs['Surface'])
    return m


def glow_mat(name, colour, strength, base=(0.02, 0.02, 0.025), rough=0.2):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (base[0], base[1], base[2], 1.0)
    bs.inputs['Roughness'].default_value = rough
    bs.inputs['Emission Color'].default_value = (colour[0], colour[1], colour[2], 1.0)
    bs.inputs['Emission Strength'].default_value = strength
    return m


CREAM = (0.86, 0.78, 0.64)                       # the honey-and-cream stone of the valley's halls (land_vale.py), tinted by its scan
stone = scan_mat('stone', 'white_sandstone_blocks_02', CREAM, 34.0)
tracery_m = scan_mat('tracery', 'white_sandstone_blocks_02', (0.84, 0.77, 0.64), 90.0, bump=0.2)
LAMPS = MODE == 'lamps'
import random


def glass_mat(name, lit):
    """old glass: dark, glossy, reflecting what is before it; lit from within (MODE lamps) warm, each pane a little different, brighter low"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bs = nt.nodes['Principled BSDF']
    bs.inputs['IOR'].default_value = 1.52
    pa = nt.nodes.new('ShaderNodeAttribute'); pa.attribute_name = 'pane'; pa.attribute_type = 'GEOMETRY'
    tint = nt.nodes.new('ShaderNodeMix'); tint.data_type = 'RGBA'
    nt.links.new(pa.outputs['Fac'], tint.inputs[0])
    tint.inputs[6].default_value = (0.008, 0.010, 0.013, 1.0); tint.inputs[7].default_value = (0.020, 0.024, 0.019, 1.0)
    nt.links.new(tint.outputs[2], bs.inputs['Base Color'])
    rr = nt.nodes.new('ShaderNodeMapRange')
    rr.inputs['To Min'].default_value, rr.inputs['To Max'].default_value = 0.03, 0.09
    nt.links.new(pa.outputs['Fac'], rr.inputs['Value'])
    nt.links.new(rr.outputs['Result'], bs.inputs['Roughness'])
    if lit and LAMPS:
        at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'pane'; at.attribute_type = 'GEOMETRY'
        tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ')
        nt.links.new(tc.outputs['Object'], sp.inputs['Vector'])
        low = nt.nodes.new('ShaderNodeMapRange')
        low.inputs['From Min'].default_value, low.inputs['From Max'].default_value = 20.0, 170.0
        low.inputs['To Min'].default_value, low.inputs['To Max'].default_value = 1.0, 0.55
        nt.links.new(sp.outputs['Z'], low.inputs['Value'])
        var = nt.nodes.new('ShaderNodeMapRange')
        var.inputs['To Min'].default_value, var.inputs['To Max'].default_value = 0.82, 1.08
        nt.links.new(at.outputs['Fac'], var.inputs['Value'])
        mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'
        nt.links.new(low.outputs['Result'], mu.inputs[0]); nt.links.new(var.outputs['Result'], mu.inputs[1])
        m2 = nt.nodes.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = 5.0
        nt.links.new(mu.outputs[0], m2.inputs[0])
        bs.inputs['Emission Color'].default_value = (1.0, 0.70, 0.40, 1.0)
        nt.links.new(m2.outputs[0], bs.inputs['Emission Strength'])
    return m


glass = glass_mat('glass', False)
glass_lit = glass_mat('glass_lit', True)
lead = glow_mat('lead', (0, 0, 0), 0.0, base=(0.035, 0.036, 0.040), rough=0.45)

# --- the arcade's front: piers and pointed arches where the picture has them
front = box('front', XL, XR, -T, T, -40.0, ZTOP, stone)
cut(front, [prism('arch%d' % i, arch_poly(b[0], b[1], b[2], -60.0), -T - 30, T + 30) for i, b in enumerate(bays)], 'arches')
zs0 = yb - ys0                                    # the arches' springing over the floor
WY = 1.0                                          # the window's plane, a little behind the middle of the wall's thickness
FR, MW = 2.0, 2.2                                 # the tracery's outer frame and its mullion (points)
rng = random.Random(1)


def inside(pts, x, z):
    c = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, zi = pts[i]; xj, zj = pts[j]
        if (zi > z) != (zj > z) and x < (xj - xi) * (z - zi) / (zj - zi + 1e-12) + xi:
            c = not c
        j = i
    return c


def circle(xc_, zc_, r, n=28):
    return [(xc_ + r * math.cos(2 * math.pi * k / n), zc_ + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


me_g, me_gl = bpy.data.meshes.new('panes'), bpy.data.meshes.new('panes_lit')
bm_g, bm_gl = bmesh.new(), bmesh.new()
lay_g, lay_gl = bm_g.faces.layers.float.new('pane'), bm_gl.faces.layers.float.new('pane')
lit_list = []
for i, (xl, xr, off) in enumerate(bays):
    xm, w = (xl + xr) / 2.0, float(xr - xl)
    zs_i = zs0 - off
    zsill = round(0.20 * zs_i)
    # the sill wall, of the arcade's own stone, from the floor to the sill; the sill course over it, standing out
    box('sill%d' % i, xl - 0.5, xr + 0.5, WY - 2.0, WY + 40.0, -40.0, zsill, stone)
    box('course%d' % i, xl - 0.5, xr + 0.5, WY - 4.6, WY + 1.2, zsill - 1.2, zsill + 2.0, stone)
    # the plate tracery: the arch's own outline from the sill up, pierced by two lancets and a round light
    outline = arch_poly(xl, xr, off, zsill)
    plate = prism('plate%d' % i, outline, WY - 1.5, WY + 1.5, tracery_m)
    lw = (w - 2 * FR - MW) / 2.0
    zss = zs_i - 6.0                              # the lancets' springing
    lights = []
    for side in (-1, 1):
        cx = xm + side * (MW / 2.0 + lw / 2.0)
        lights.append(prism('light%d%d' % (i, side), pointed(cx, lw, zsill + 2.2, zss + lw * 0.80), WY - 5, WY + 5))
    hh = (yb - (yap0 + off)) - zs_i
    roc = max(0.34 * (hh - 6.0 - FR), 2.0)
    zoc = zs_i + 6.0 + 1.6 + roc
    lights.append(prism('ocul%d' % i, circle(xm, zoc, roc), WY - 5, WY + 5))
    cut(plate, lights, 'lights%d' % i)
    for side in (-1, 1):
        cx = xm + side * (MW / 2.0 + lw / 2.0)
        for f in (1.0 / 3.0, 2.0 / 3.0):
            zt = zsill + 2.2 + (zss - zsill - 2.2) * f
            box('transom%d%d%d' % (i, side, int(f * 3)), cx - lw / 2 - 0.2, cx + lw / 2 + 0.2, WY - 1.2, WY + 1.2, zt - 0.8, zt + 0.8, tracery_m)
    # the glass: small diamond panes in lead, each a little askew, over the whole window (the tracery in front of it)
    # lit by Night: about a third, spread along the arcade (three of the left's eleven, two of the right's seven), as the city's others
    lit = i in {0: (1, 5, 8), 1: (2, 5)}.get(int(sys.argv[2]), ())
    if lit:
        lit_list.append(i)
    bm, lay = (bm_gl, lay_gl) if lit else (bm_g, lay_g)
    P = 2.5                                       # a pane's diagonal (points)
    gap = 0.14
    zt_top = yb - (yap0 + off)
    u0 = int((xl - zt_top) / P) - 2
    for a_ in range(int((xl + xr) / P) - 200, int((xl + xr) / P) + 200):
        pass
    cx_range = [xl + P * 0.5 * k for k in range(int(w / (P * 0.5)) + 2)]
    for kx in range(int(w / (P * 0.5)) + 2):
        for kz in range(int((zt_top - zsill) / (P * 0.5)) + 2):
            if (kx + kz) % 2:
                continue
            px_, pz_ = xl + P * 0.5 * kx, zsill + P * 0.5 * kz
            if not inside(outline, px_, pz_):
                continue
            r_ = (P - gap) / 2.0
            tx, tz = rng.uniform(-0.085, 0.085), rng.uniform(-0.13, 0.08)      # the pane's tilt (up to about 5 to 7 degrees: old glass is never flat; never so far that it throws the low sun back)
            corners = [(px_, pz_ - r_), (px_ + r_, pz_), (px_, pz_ + r_), (px_ - r_, pz_)]
            vs = [bm.verts.new((cxx, WY + 2.6 + (cxx - px_) * tx + (czz - pz_) * tz, czz)) for cxx, czz in corners]
            f_ = bm.faces.new(vs)
            f_[lay] = rng.random()
    box('lead%d' % i, xl - 0.5, xr + 0.5, WY + 3.4, WY + 4.0, zsill, zt_top + 2.0, lead)
for me, bm, mat, nm in ((me_g, bm_g, glass, 'panes'), (me_gl, bm_gl, glass_lit, 'panes_lit')):
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nm, me); sc.collection.objects.link(ob); ob.data.materials.append(mat)
# behind the windows, the hall's dark inside; over it its roof; the arcade's ends solid
box('hall', XL, XR, WY + 4.0, WY + 160.0, -40.0, ZTOP - 1.0, glow_mat('dark', (0, 0, 0), 0.0, base=(0.02, 0.02, 0.02), rough=0.9))
box('floor', XL + 0.5, XR - 0.5, -T - 20.0, WY + 2.0, -12.0, 0.0, stone)
lit_bays = []
D = 0.0

# --- the light
def sun(az_deg, el_deg, strength, colour, angle=0.53):
    """a sun at the valley's bearing az_deg, elevation el_deg (where it shines from), turned into the arcade's frame (the arcade faces the
    camera along its own bearing az_c, as spec.py found)"""
    azc = math.radians(A['az_c'])
    az, el = math.radians(az_deg), math.radians(el_deg)
    d = (math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el))
    f = (math.sin(azc), math.cos(azc), 0.0)
    r = (math.cos(azc), -math.sin(azc), 0.0)
    dl = (d[0] * r[0] + d[1] * r[1], d[0] * f[0] + d[1] * f[1], d[2])
    ld = bpy.data.lights.new('sun', 'SUN')
    ld.energy = strength
    ld.color = colour
    ld.angle = math.radians(angle)
    ob = bpy.data.objects.new('sun', ld)
    sc.collection.objects.link(ob)
    from mathutils import Vector
    ob.rotation_euler = Vector((dl[0], dl[1], dl[2])).to_track_quat('Z', 'Y').to_euler()
    return ob


def world(kind, strength):
    """the sky the windows reflect: pale at the horizon, deep overhead, the dark lake and shore below"""
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    bg.inputs['Strength'].default_value = strength
    if kind == 'day':
        hor, zen, gnd = (0.80, 0.82, 0.86), (0.30, 0.45, 0.80), (0.09, 0.10, 0.09)
    else:
        hor, zen, gnd = (0.10, 0.12, 0.18), (0.03, 0.04, 0.08), (0.010, 0.012, 0.016)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sp = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Generated'], sp.inputs['Vector'])
    up = nt.nodes.new('ShaderNodeMapRange'); up.inputs['From Min'].default_value, up.inputs['From Max'].default_value = 0.0, 0.55
    nt.links.new(sp.outputs['Z'], up.inputs['Value'])
    gr = nt.nodes.new('ShaderNodeMapRange'); gr.inputs['From Min'].default_value, gr.inputs['From Max'].default_value = -0.03, 0.015
    nt.links.new(sp.outputs['Z'], gr.inputs['Value'])
    m1 = nt.nodes.new('ShaderNodeMix'); m1.data_type = 'RGBA'
    nt.links.new(up.outputs['Result'], m1.inputs[0])
    m1.inputs[6].default_value = (hor[0], hor[1], hor[2], 1.0); m1.inputs[7].default_value = (zen[0], zen[1], zen[2], 1.0)
    m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'
    nt.links.new(gr.outputs['Result'], m2.inputs[0])
    m2.inputs[6].default_value = (gnd[0], gnd[1], gnd[2], 1.0)
    nt.links.new(m1.outputs[2], m2.inputs[7])
    nt.links.new(m2.outputs[2], bg.inputs['Color'])


# each light in a render of its own, so each can be toned as the valley's pictures are (the sun warm, the sky as it is)
if MODE in ('day', 'day_sun', 'day_sky'):
    if MODE != 'day_sky':
        sun(139.0, 15.0, float(os.environ.get('SUN_E', '5.0')), (1.0, 0.83, 0.62))
    world('day', 0.0 if MODE == 'day_sun' else float(os.environ.get('SKY_E', '0.45')))
elif MODE in ('moon', 'moon_sun', 'moon_sky'):
    if MODE != 'moon_sky':
        sun(125.0, 30.0, float(os.environ.get('MOON_E', '1.0')), (0.74, 0.81, 1.0), angle=0.55)
    world('night', 0.0 if MODE == 'moon_sun' else float(os.environ.get('NSKY_E', '0.25')))
else:
    world('night', 0.0)

# --- the camera: orthographic, facing the arcade, looking up 3 degrees; the picture's stretch x0..x1, rows top-10 .. base+10
ROW0, ROW1 = top - 10, yb + 10
wpx, hpx = float(x1 - x0), float(ROW1 - ROW0)
xc, zc = (x0 + x1) / 2.0, yb - (ROW0 + ROW1) / 2.0
PXD = spec['size'][0] / (spec['az'][1] - spec['az'][0])               # points per degree
RD = PXD * 180.0 / math.pi                                                # the distance at which one point is one unit
elr = lambda row: spec['el'][0] - row * (spec['el'][0] - spec['el'][1]) / spec['size'][1]
hfov = math.radians(wpx / PXD)
cd = bpy.data.cameras.new('cam')
cd.type = 'PERSP'
cd.sensor_fit = 'HORIZONTAL'
cd.sensor_width = 36.0
cd.lens = 18.0 / math.tan(hfov / 2)
cd.clip_start, cd.clip_end = 10.0, 100000.0
elc = math.radians(elr((ROW0 + ROW1) / 2.0))
cd.shift_y = math.tan(elc) / (2 * math.tan(hfov / 2))
cam = bpy.data.objects.new('cam', cd)
sc.collection.objects.link(cam)
cam.location = (xc, -RD, -RD * math.tan(math.radians(elr(yb))))
cam.rotation_euler = (math.pi / 2, 0.0, 0.0)
sc.camera = cam
r = sc.render
r.engine = 'CYCLES'
r.resolution_x, r.resolution_y = int(wpx * SS), int(hpx * SS)
r.resolution_percentage = 100
r.film_transparent = False
r.image_settings.file_format = 'OPEN_EXR'
r.image_settings.color_depth = '32'
r.filepath = OUT
sc.cycles.device = 'CPU'
sc.cycles.samples = SPP
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8
sc.cycles.diffuse_bounces = 5
sc.view_settings.view_transform = 'Standard'
sc.view_settings.look = 'None'
sc.view_settings.exposure = 0.0
r.threads_mode = 'FIXED'
r.threads = 4
if os.environ.get('STATS'):
    dg = bpy.context.evaluated_depsgraph_get()
    for ob in sc.objects:
        if ob.type == 'MESH' and not ob.hide_render and ob.name in ('front', 'back', 'roof', 'end_l', 'vault'):
            e = ob.evaluated_get(dg); m = e.to_mesh()
            print('STATS', ob.name, 'verts', len(m.vertices), 'faces', len(m.polygons), 'bounds x %.0f..%.0f y %.0f..%.0f z %.0f..%.0f' % (
                min(v.co.x for v in m.vertices), max(v.co.x for v in m.vertices), min(v.co.y for v in m.vertices), max(v.co.y for v in m.vertices),
                min(v.co.z for v in m.vertices), max(v.co.z for v in m.vertices)))
            e.to_mesh_clear()
    for im in bpy.data.images:
        print('IMAGE', im.name, im.size[0], im.size[1], im.has_data)
    sys.exit(0)
bpy.ops.render.render(write_still=True)
print('window_plate: arcade %s, %s, %d x %d, windows lit by night %s of %d -> %s' % (A['x'], MODE, r.resolution_x, r.resolution_y, lit_list, len(bays), OUT))
