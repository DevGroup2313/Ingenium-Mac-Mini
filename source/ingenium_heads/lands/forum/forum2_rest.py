# The Forum's second making, its other buildings, the hill and its trees (read by forum2.py into its own namespace).
# Everything here uses forum2.py's makers: true mouldings, instanced columns and capitals, tiled roofs, weathered stone.

def tuscan_tpl(D, H, mat="travertine"):
    def build():
        lathe(mat, 0, 0, join([(0.62 * D, 0.0), (0.62 * D, 0.16 * D)], p_torus(0.52 * D, 0.16 * D, 0.1 * D), [(0.5 * D, 0.38 * D)]), segs=32)
        lathe(mat, 0, 0, [(0.5 * D, 0.38 * D), (0.49 * D, H * 0.4), (0.44 * D, H - 0.42 * D)], segs=32, cap=False)
        lathe(mat, 0, 0, join([(0.44 * D, H - 0.42 * D), (0.48 * D, H - 0.38 * D)], p_ovolo(0.48 * D, H - 0.3 * D, 0.62 * D, H - 0.14 * D, 4)), segs=32)
        box(mat, -0.66 * D, 0.66 * D, -0.66 * D, 0.66 * D, H - 0.14 * D, H)
    return template("tus_%s_%.2f_%.2f" % (mat, D, H), build)

def arcade(name, F, length, nb, depth, z0, storeys, mat="travertine", back_mat="tuff"):
    """a front of arches between engaged columns, storey on storey: each storey (height, arch half width, spring height, column D, order),
    its arches cut through by a boolean, an entablature over each storey; returns the top"""
    wb = bmesh.new(); cb = bmesh.new(); z = z0; tops = []
    def rb(bm, x0, x1, y0, y1, za, zb):
        vs = [bm.verts.new(xf(p, F)) for p in ((x0, y0, za), (x1, y0, za), (x1, y1, za), (x0, y1, za), (x0, y0, zb), (x1, y0, zb), (x1, y1, zb), (x0, y1, zb))]
        for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
            bm.faces.new([vs[i] for i in f])
    for (h, half, spring, D, order) in storeys:
        rb(wb, 0.0, length, 0.0, 2.0, z, z + h)
        box(back_mat, 0.0, length, depth - 2.0, depth, z, z + h, F)
        bay = length / nb
        for i in range(nb):
            xc = (i + 0.5) * bay
            pts = [(xc - half, z - 0.5)] + [(xc - half * math.cos(math.pi * k / 16), z + spring + half * math.sin(math.pi * k / 16)) for k in range(17)] + [(xc + half, z - 0.5)]
            a = [cb.verts.new(xf((x_, -1.0, z_), F)) for x_, z_ in pts]; b_ = [cb.verts.new(xf((x_, 3.0, z_), F)) for x_, z_ in pts]
            n = len(pts); cb.faces.new(list(reversed(a))); cb.faces.new(b_)
            for k in range(n):
                cb.faces.new((a[k], a[(k + 1) % n], b_[(k + 1) % n], b_[k]))
            # the arch's moulded ring (archivolt) and keystone
            ring_pts = [(xc - (half + 0.28) * math.cos(math.pi * k / 16), z + spring + (half + 0.28) * math.sin(math.pi * k / 16)) for k in range(17)]
            for k in range(16):
                (xa, za), (xb, zb_) = ring_pts[k], ring_pts[k + 1]
                (xi, zi) = (xc - half * math.cos(math.pi * k / 16), z + spring + half * math.sin(math.pi * k / 16))
                (xj, zj) = (xc - half * math.cos(math.pi * (k + 1) / 16), z + spring + half * math.sin(math.pi * (k + 1) / 16))
                prism_y("marble_c", [(xi, zi), (xa, za), (xb, zb_), (xj, zj)], -0.12, 0.05, F)
            box("marble_c", xc - 0.28, xc + 0.28, -0.2, 0.05, z + spring + half - 0.1, z + spring + half + 0.55, F)
        hcol = h - (2.0 * D if order in ("cor", "ion") else 2.3 * D)
        ct = column_tpl(D, hcol, order, "marble_c") if order in ("cor", "ion") else tuscan_tpl(D, hcol)
        for i in range(nb + 1):
            place(ct, i * bay, -0.45 * D, z, 0.0, F)
        sweep_rect("marble", -0.6 * D, length + 0.6 * D, -0.9 * D, 2.0, z + hcol, join([(0.0, 0.0), (0.0, 0.5 * D), (0.06 * D, 0.55 * D), (0.06 * D, 1.15 * D)], p_ogee(0.06 * D, 1.15 * D, 0.32 * D, 1.4 * D, 3), [(0.4 * D, 1.4 * D), (0.4 * D, 1.62 * D), (0.46 * D, 1.62 * D)], p_ogee(0.46 * D, 1.62 * D, 0.58 * D, 1.8 * D, 3)), F)
        z += h; tops.append(z)
    me = bpy.data.meshes.new(name); wb.to_mesh(me); wb.free(); me.materials.append(M[mat])
    ob = bpy.data.objects.new(name, me); COLL.objects.link(ob)
    cm = bpy.data.meshes.new(name + "_cut"); cb.to_mesh(cm); cb.free()
    cut = bpy.data.objects.new(name + "_cut", cm); COLL.objects.link(cut); cut.hide_render = True; cut.display_type = "WIRE"
    mod = ob.modifiers.new("cut", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = cut; mod.solver = "EXACT"
    return z

# the Rostra: the speakers' platform, its face hung with the bronze prows of ships, a balustrade, statues on it
RO = (-22.0, 93.0, 0.0, 0.0)
podium(-12.0, 12.0, 0.0, 11.0, 3.9, RO)
for i in range(9):
    x = -10.4 + i * 2.6
    prism_y("bronze", [(x - 0.55, 1.2), (x + 0.55, 1.2), (x + 0.42, 2.0), (x + 0.12, 2.55), (x - 0.12, 2.55), (x - 0.42, 2.0)], -1.7, -0.1, RO)
    prism_y("bronze", [(x - 0.2, 1.05), (x + 0.2, 1.05), (x + 0.2, 1.35), (x - 0.2, 1.35)], -2.2, -1.6, RO)
for i in range(13):
    x = -11.5 + i * 23.0 / 12
    box("marble_c", x - 0.18, x + 0.18, -0.15, 0.25, 3.9, 4.9, RO)
box("marble_c", -11.8, 11.8, -0.2, 0.3, 4.9, 5.1, RO)
for i, x in enumerate((-8.5, -2.8, 2.8, 8.5)):
    lathe("marble_c", RO[0] + x, RO[1] + 4.0, join([(0.6, 0.0), (0.6, 0.2)], p_ogee(0.6, 0.2, 0.45, 0.5, 3), [(0.45, 1.5)], p_ogee(0.45, 1.5, 0.62, 1.8, 3)), segs=24, z0=3.9)
    figure("bronze", RO[0] + x, RO[1] + 4.0, 5.7, 2.6)
tick("rostra")

# the Arch of Septimius Severus: three arches through a marble block on its plinth, four columns on pedestals before each face,
# the entablature broken out over each column, relief panels, the attic with its inscription field, a bronze chariot on top
AR = (31.0, 112.0, 0.0, 0.0); ARW, ARD, ARH = 23.3, 11.2, 20.9
blk = bmesh.new(); cut_bm = bmesh.new()
vs = [blk.verts.new(xf(p, AR)) for p in ((-ARW / 2, 0, 0.6), (ARW / 2, 0, 0.6), (ARW / 2, ARD, 0.6), (-ARW / 2, ARD, 0.6), (-ARW / 2, 0, 15.6), (ARW / 2, 0, 15.6), (ARW / 2, ARD, 15.6), (-ARW / 2, ARD, 15.6))]
for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
    blk.faces.new([vs[i] for i in f])
for xc, half, zs in ((0.0, 3.5, 8.0), (-7.3, 1.5, 5.2), (7.3, 1.5, 5.2)):
    pts = [(xc - half, 0.0)] + [(xc - half * math.cos(math.pi * k / 20), zs + half * math.sin(math.pi * k / 20)) for k in range(21)] + [(xc + half, 0.0)]
    a = [cut_bm.verts.new(xf((x_, -1.0, z_), AR)) for x_, z_ in pts]; b_ = [cut_bm.verts.new(xf((x_, ARD + 1.0, z_), AR)) for x_, z_ in pts]
    n = len(pts); cut_bm.faces.new(list(reversed(a))); cut_bm.faces.new(b_)
    for k in range(n):
        cut_bm.faces.new((a[k], a[(k + 1) % n], b_[(k + 1) % n], b_[k]))
    for k in range(20):      # the archivolts
        r0, r1 = half, half + 0.45
        p = [(xc - r0 * math.cos(math.pi * k / 20), zs + r0 * math.sin(math.pi * k / 20)), (xc - r1 * math.cos(math.pi * k / 20), zs + r1 * math.sin(math.pi * k / 20)),
             (xc - r1 * math.cos(math.pi * (k + 1) / 20), zs + r1 * math.sin(math.pi * (k + 1) / 20)), (xc - r0 * math.cos(math.pi * (k + 1) / 20), zs + r0 * math.sin(math.pi * (k + 1) / 20))]
        prism_y("marble_c", p, -0.1, 0.02, AR)
me = bpy.data.meshes.new("arch"); blk.to_mesh(me); blk.free(); me.materials.append(M["marble"])
arch_ob = bpy.data.objects.new("arch", me); COLL.objects.link(arch_ob)
cme = bpy.data.meshes.new("arch_cut"); cut_bm.to_mesh(cme); cut_bm.free()
acut = bpy.data.objects.new("arch_cut", cme); COLL.objects.link(acut); acut.hide_render = True; acut.display_type = "WIRE"
mod = arch_ob.modifiers.new("cut", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = acut; mod.solver = "EXACT"
sweep_rect("travertine", -ARW / 2, ARW / 2, 0.0, ARD, 0.0, [(0.3, 0.0), (0.3, 0.45), (0.0, 0.6)], AR, cap=False)
ct = column_tpl(0.95, 9.4, "cor", "marble_c")
for xc in (-10.6, -4.6, 4.6, 10.6):
    for yy in (-0.6, ARD + 0.6):
        podium(xc - 1.0, xc + 1.0, yy - 1.0, yy + 1.0, 3.2, AR, mat="marble", trim="marble_c")
        place(ct, xc, yy, 3.2, 0.0, AR)
        entablature(xc - 0.62, xc + 0.62, yy - 0.62 if yy < 0 else yy - 0.62, yy + 0.62, 12.6, 0.95, AR, front=yy < 0)
for xc in (-7.3, 7.3):     # the relief panels over the side arches, and the Victories over the middle one
    box("marble_c", xc - 2.0, xc + 2.0, -0.12, 0.0, 7.6, 11.6, AR)
    for k in range(5):
        figure("marble_d", xc - 1.6 + k * 0.8, -0.2, 7.8, 1.4, AR)
for s_ in (-1, 1):
    figure("marble_c", s_ * 3.6, -0.3, 10.6, 2.4, AR)
entablature(-ARW / 2, ARW / 2, 0.0, ARD, 12.6, 0.95, AR, front=True)
sweep_rect("marble", -ARW / 2 + 0.2, ARW / 2 - 0.2, 0.2, ARD - 0.2, 15.05, join([(0.0, 0.0), (0.0, ARH - 15.05 - 0.9)], p_ogee(0.0, ARH - 15.95, 0.35, ARH - 15.3, 3), [(0.4, ARH - 15.05)]), AR)
box("marble_c", -8.6, 8.6, 0.0, 0.25, 16.1, 19.6, AR); box("marble", -8.2, 8.2, -0.04, 0.0, 16.5, 19.2, AR)
HORSE = None
box("gilt", -1.7, 1.7, 4.4, 7.0, ARH + 0.5, ARH + 2.0, AR)
figure("gilt", 0.0, 5.8, ARH + 2.0, 3.4, AR)
for hx in (-3.3, -1.1, 1.1, 3.3):
    if HORSE is not None:
        place(HORSE, hx, 2.4, ARH + 0.5, -math.pi / 2, AR, s=3.0)
    else:
        hp = lambda px, py, pz: xf((hx + px, py, ARH + 0.5 + pz), AR)     # a horse abreast: body, neck, head, legs, tail
        blob("gilt", hp(0, 2.6, 1.85), (0.48, 1.25, 0.55), sub=2); tube("gilt", [hp(0, 1.55, 2.1), hp(0, 1.1, 2.8), hp(0, 0.95, 3.25)], lambda t: 0.32 - 0.12 * t, 8)
        blob("gilt", hp(0, 0.62, 3.25), (0.17, 0.42, 0.2), sub=2)
        for lx, ly, front in ((-0.22, 1.7, 1), (0.22, 1.7, 1), (-0.22, 3.5, 0), (0.22, 3.5, 0)):
            tube("gilt", [hp(lx, ly, 1.6), hp(lx, ly - (0.35 if front else 0.0), 0.9 if front else 0.75), hp(lx, ly - (0.1 if front else 0.0), 0.0 if not front else 0.45)], 0.1, 6)
        tube("gilt", [hp(0, 3.75, 2.0), hp(0, 4.1, 1.5), hp(0, 4.15, 0.9)], 0.08, 6)
tick("arch")

# the Tabularium: its wall of tufa in courses with small windows, an arcade storey of arches between engaged Doric columns, an upper
# floor and its tiled roof
TB = (-56.0, 171.0, 4.0, 0.0); TBL = 92.0
box("tuff", 0.0, TBL, 0.0, 16.0, -4.0, 19.0, TB)
for i in range(14):
    x = 3.5 + i * (TBL - 7.0) / 13
    box("dark", x - 0.55, x + 0.55, -0.05, 0.3, 10.8, 13.0, TB); box("travertine", x - 0.75, x + 0.75, -0.15, 0.0, 13.0, 13.25, TB)
sweep_rect("travertine", 0.0, TBL, 0.0, 16.0, 18.4, [(0.0, 0.0), (0.25, 0.3), (0.3, 0.6)], TB)
ztop = arcade("tab_arcade", (TB[0] + 1.0, TB[1], TB[2] + 19.0, 0.0), TBL - 2.0, 11, 9.0, 0.0, [(10.2, 2.15, 4.3, 1.1, "tus")], mat="tuff")
box("tuff", 1.0, TBL - 1.0, 2.0, 15.0, 29.4 + 0.6, 35.0, TB)
for i in range(11):
    xc = 1.0 + (TBL - 2.0) * (i + 0.5) / 11
    box("dark", xc - 0.9, xc + 0.9, 1.95, 2.02, 31.2, 33.6, TB)
gable_x(0.6, TBL - 0.6, 1.6, 15.4, 35.0, 16.0, 0.9, TB)
if NIGHT:
    for i in (1, 3, 4, 7, 9):
        xc = 1.0 + (TBL - 2.0) * (i + 0.5) / 11
        box("glow", xc - 2.0, xc + 2.0, 6.95, 7.0, 19.7 + 4.0, 24.0 + 4.0, (TB[0], TB[1], 0.0, 0.0))
tick("tabularium")

# the Basilica Aemilia along the square's north side: two storeys of arches, columns, a tiled roof
BA = (56.0, 96.0, 0.0, math.radians(-90.0))
arcade("aemilia", BA, 118.0, 20, 12.0, 0.0, [(10.0, 1.75, 4.6, 0.85, "ion"), (8.8, 1.55, 3.8, 0.74, "cor")], mat="travertine", back_mat="travertine")
gable_x(-0.4, 118.4, -1.2, 12.6, 18.8, 15.0, 0.8, BA)
tick("aemilia")

# honorary columns with gilt statues along the Sacra Via (to the left, under the words)
for x, y in ((-60.0, 64.0), (-44.0, 68.0)):
    podium(x - 1.5, x + 1.5, y - 1.5, y + 1.5, 3.4, None, mat="travertine")
    place(column_tpl(1.1, 13.0, "cor", "granite"), x, y, 3.4)
    figure("gilt", x, y, 3.4 + 13.0 + 0.2, 3.0)

# the Capitoline: the hill behind, the Capitolium on its southern summit, the Arx to the north, a portico along the crest
def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
NZ = [(R.uniform(0, 6.28), R.uniform(0.02, 0.06), R.uniform(0.02, 0.06), R.uniform(0.6, 1.6)) for _ in range(6)]
def hill(x, y):
    t = smooth(172.0, 236.0, y)
    cap = 9.0 * math.exp(-(((x + 96.0) / 52.0) ** 2 + ((y - 252.0) / 60.0) ** 2))
    arx = 13.0 * math.exp(-(((x - 70.0) / 44.0) ** 2 + ((y - 262.0) / 55.0) ** 2))
    dip = -3.5 * math.exp(-((x / 26.0) ** 2)); fall = -26.0 * smooth(330.0, 470.0, y); side = -10.0 * smooth(130.0, 230.0, abs(x))
    n = sum(a * math.sin(x * fx + y * fy + ph) for ph, fx, fy, a in NZ)
    return 22.0 * t + (cap + arx + dip + side + n) * t + fall
hb = bm_of("ground"); nx, ny = 160, 120; X0, X1, Y0, Y1 = -320.0, 320.0, 168.0, 600.0
grid = [[hb.verts.new((X0 + (X1 - X0) * i / nx, Y0 + (Y1 - Y0) * j / ny, hill(X0 + (X1 - X0) * i / nx, Y0 + (Y1 - Y0) * j / ny))) for i in range(nx + 1)] for j in range(ny + 1)]
for j in range(ny):
    for i in range(nx):
        quad(hb, grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i], True)
for cx, cy, w, d in ((-96.0, 252.0, 78.0, 70.0), (70.0, 262.0, 44.0, 36.0)):
    z = hill(cx, cy) + 1.5
    box("tuff", cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2, z - 24.0, z, None)
    sweep_rect("travertine", cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2, z - 0.6, [(0.0, 0.0), (0.3, 0.3), (0.35, 0.6)], None)
zj = hill(-96.0, 252.0) + 1.5
temple((-96.0, 230.0, zj, math.radians(-22.0)), 54.0, 60.0, 6, 16.0, 2.0, 5.0, "cor", porch_depth=24.0, pitch=13.0, side_rows=4)
za = hill(70.0, 262.0) + 1.5
temple((70.0, 249.0, za, math.radians(14.0)), 20.0, 28.0, 4, 10.0, 1.2, 3.6, "cor", porch_depth=9.0, pitch=14.0)
PC = (-54.0, 214.0, hill(-20.0, 214.0) + 0.5, 0.0)
podium(0.0, 68.0, 0.0, 8.0, 1.2, PC)
tt = tuscan_tpl(0.7, 6.4, "marble_c")
for i in range(18):
    place(tt, 1.0 + i * 66.0 / 17, 1.0, 1.2, 0.0, PC)
box("stucco" if "stucco" in M else "travertine", 0.0, 68.0, 6.4, 8.0, 1.2, 7.6, PC)
sweep_rect("marble", 0.0, 68.0, 0.2, 8.0, 7.6, [(0.0, 0.0), (0.0, 0.6), (0.3, 0.8), (0.4, 1.1)], PC)
gable_x(0.0, 68.0, 0.2, 8.0, 8.7, 16.0, 0.6, PC)
tick("hill")

# the trees: Italian cypresses of sprays, stone pines of needle tufts (each a thousand cards and more), scanned trees and bushes
def card(bm, uvl, shl, c, n, s, up=Vector((0, 0, 1)), sh=1.0, lift=0.15):
    n = n.normalized(); r_ = n.cross(up)
    r_ = r_.normalized() if r_.length > 1e-4 else Vector((1, 0, 0)); u_ = r_.cross(n).normalized()
    c = c + u_ * s * lift
    vs = [bm.verts.new(c + (-r_ - u_) * s / 2), bm.verts.new(c + (r_ - u_) * s / 2), bm.verts.new(c + (r_ + u_) * s / 2), bm.verts.new(c + (-r_ + u_) * s / 2)]
    f = bm.faces.new(vs); f.material_index = 0; f[shl] = sh
    for lp, uv in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp[uvl].uv = uv

def trunk_tube(bm, pts, r0, r1, segs=8):
    P = [Vector(p) for p in pts]; rings = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = t.orthogonal().normalized(); w = t.cross(u)
        rr = r0 + (r1 - r0) * i / max(1, len(P) - 1)
        rings.append([bm.verts.new(p + rr * (math.cos(2 * math.pi * k / segs) * u + math.sin(2 * math.pi * k / segs) * w)) for k in range(segs)])
    for i in range(len(rings) - 1):
        for k in range(segs):
            f = bm.faces.new((rings[i][k], rings[i][(k + 1) % segs], rings[i + 1][(k + 1) % segs], rings[i + 1][k])); f.material_index = 1; f.smooth = True

def cypress_mesh(name, H, seed):
    rr = random.Random(seed); bm = bmesh.new(); uvl = bm.loops.layers.uv.verify(); shl = bm.faces.layers.float.new("shade")
    Rm = H * rr.uniform(0.075, 0.095); wob = [rr.uniform(0, 6.28) for _ in range(3)]
    trunk_tube(bm, [(0, 0, -0.5), (0, 0, H * 0.5), (0, 0, H * 0.9)], 0.26, 0.05, 7)
    def env(h):
        t = h / H; return Rm * min(1.0, t / 0.2) ** 0.45 * (1.0 - t) ** 0.72 * 1.15
    N = int(1500 * H / 14.0)
    for i in range(N):
        h = H * (0.05 + 0.95 * rr.random() ** 0.85); a = rr.uniform(0, 2 * math.pi)
        w = 1.0 + 0.12 * math.sin(a * 2 + wob[0] + h * 0.4) + 0.08 * math.sin(a * 3 + wob[1])
        d = rr.random() ** 0.3; rad = env(h) * d * w
        c = Vector((rad * math.cos(a), rad * math.sin(a), h))
        nrm = Vector((math.cos(a), math.sin(a), rr.uniform(-0.1, 0.5))) + Vector((rr.gauss(0, 0.5), rr.gauss(0, 0.5), rr.gauss(0, 0.3)))
        s = (0.42 + 0.38 * rr.random()) * (0.75 + 0.25 * min(1.0, env(h) / Rm))
        card(bm, uvl, shl, c, nrm, s, sh=0.3 + 0.7 * d)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(M["cyp"]); me.materials.append(M["trunk"])
    return bpy.data.objects.new(name, me)

def pine_mesh(name, H, seed):
    rr = random.Random(seed); bm = bmesh.new(); uvl = bm.loops.layers.uv.verify(); shl = bm.faces.layers.float.new("shade")
    la = rr.uniform(0, 2 * math.pi); lean = rr.uniform(0.04, 0.12)
    top = Vector((math.cos(la) * lean * H, math.sin(la) * lean * H, H * 0.62))
    trunk_tube(bm, [(0, 0, -0.5), (top.x * 0.2, top.y * 0.2, H * 0.25), (top.x * 0.6, top.y * 0.6, H * 0.45), tuple(top)], 0.36, 0.2, 9)
    Rc = H * rr.uniform(0.36, 0.44); cz = H * 0.84
    nb = rr.randrange(4, 7); ends = []
    for k in range(nb):
        a = la + 2 * math.pi * k / nb + rr.uniform(-0.3, 0.3); d = Rc * rr.uniform(0.35, 0.6)
        e = Vector((top.x + d * math.cos(a), top.y + d * math.sin(a), cz - rr.uniform(0.0, 0.08) * H)); ends.append(e)
        mid = top.lerp(e, 0.5) + Vector((0, 0, H * 0.05))
        trunk_tube(bm, [tuple(top), tuple(mid), tuple(e)], 0.16, 0.06, 6)
    cl = []
    for k in range(rr.randrange(18, 26)):
        a = rr.uniform(0, 2 * math.pi); d = Rc * rr.random() ** 0.6
        cl.append(Vector((top.x + d * math.cos(a), top.y + d * math.sin(a), H - 0.13 * H * (d / Rc) ** 2 - rr.uniform(0.0, 0.05) * H)))
    for c0 in cl:
        for i in range(rr.randrange(42, 62)):
            off = Vector((rr.gauss(0, 0.11 * H), rr.gauss(0, 0.11 * H), rr.gauss(0, 0.035 * H)))
            c = c0 + off; dist = Vector((c.x - top.x, c.y - top.y, 0)).length
            if dist > Rc * 1.05:
                continue
            nrm = Vector((rr.gauss(0, 0.45), rr.gauss(0, 0.45), 1.0)) + Vector((c.x - top.x, c.y - top.y, 0)).normalized() * 0.4 * (dist / Rc)
            sh = 0.35 + 0.65 * max(0.0, min(1.0, (c.z - (H * 0.72)) / (H * 0.28)))
            card(bm, uvl, shl, c, nrm, rr.uniform(0.9, 1.4), up=Vector((1, 0, 0)), sh=sh, lift=0.0)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(M["pin"]); me.materials.append(M["trunk"])
    return bpy.data.objects.new(name, me)

TREE_SRC = {"c": [cypress_mesh("cyp%d" % i, 15.0, 100 + i) for i in range(3)], "p": [pine_mesh("pin%d" % i, 15.0, 200 + i) for i in range(3)]}
def plant(kind, x, y, z, h):
    src = R.choice(TREE_SRC[kind]); o = src.copy(); COLL.objects.link(o)
    o.location = (x, y, z); o.rotation_euler = (0, 0, R.uniform(0, 6.28)); s = h / 15.0; o.scale = (s * R.uniform(0.9, 1.1), s * R.uniform(0.9, 1.1), s)
OLIVE = coll_of("olive", L.load_model("island_tree_01", ["island_tree_01_LOD1"], HIDE) + L.load_model("island_tree_02", ["island_tree_02_LOD1"], HIDE))
BUSH = coll_of("bush", L.load_model("searsia_burchellii", ["searsia_burchellii_medium_LOD1", "searsia_burchellii_small_LOD1", "searsia_burchellii_large_LOD2"], HIDE))
PTS = {"olive": [], "bush": []}
keep_out = [(-96.0, 252.0, 44.0, 40.0), (70.0, 262.0, 26.0, 22.0), (-10.0, 179.0, 50.0, 12.0), (-20.0, 218.0, 40.0, 8.0)]
ntrees = 0
for _ in range(1600):
    x = R.uniform(-178.0, 158.0) if R.random() < 0.85 else R.uniform(-260.0, 260.0); y = 182.0 + 150.0 * R.random() ** 1.25
    if any(abs(x - a) < w and abs(y - b) < d for a, b, w, d in keep_out):
        continue
    z = hill(x, y); k = R.random()
    if k < 0.38:
        plant("c", x, y, z - 0.3, R.uniform(12.0, 18.0))
    elif k < 0.62:
        plant("p", x, y, z - 0.3, R.uniform(12.0, 17.0))
    else:
        PTS["olive"].append(((x, y, z - 0.3), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.3, 2.0),) * 3, R.randrange(2)))
    for k2 in range(2):
        bx, by = x + R.uniform(-7, 7), y + R.uniform(-7, 7)
        PTS["bush"].append(((bx, by, hill(bx, by) - 0.1), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.4, 2.4),) * 3, R.randrange(3)))
    ntrees += 1
    if ntrees >= int(envf("TREES", "520")):
        break
for x, y, kind in ((-104.0, 150.0, "c"), (-97.0, 157.0, "c"), (-120.0, 126.0, "p"), (84.0, 150.0, "c"), (90.0, 158.0, "p")):
    plant(kind, x, y, 0.0, 15.0)
for name, src in (("olive", OLIVE), ("bush", BUSH)):
    if PTS[name]:
        L.instancer("inst_" + name, PTS[name], src, COLL, coll_mode=True)
tick("trees %d" % ntrees)

# by Night: braziers at the top of each temple's stair, torches along the Rostra, lamps in the arcades, the Capitol's porches lit
LIGHTS = []
if NIGHT:
    for F_, x, y, zz in ((CON, -7.5, -1.2, 6.2), (CON, 7.5, -1.2, 6.2), (VES, -6.0, -1.2, 5.6), (VES, 6.0, -1.2, 5.6), (SAT, -7.0, -1.2, 8.8), (SAT, 7.0, -1.2, 8.8)):
        p = xf((x, y, zz), F_)
        lathe("bronze", p[0], p[1], [(0.55, 0.0), (0.14, 0.2), (0.11, 1.6), (0.68, 1.9), (0.74, 2.2)], segs=12, z0=p[2])
        LIGHTS.append(((p[0], p[1], p[2] + 3.0), 2000.0, (1.0, 0.55, 0.2), 0.45))
        for fz, fr, fh in ((2.35, 0.42, 0.34), (2.75, 0.3, 0.42), (3.15, 0.16, 0.4)):
            blob("flame", (p[0] + R.uniform(-0.06, 0.06), p[1], p[2] + fz), (fr, fr, fh), sub=1, jitter=0.12)
    for x in (-11.0, -3.6, 3.6, 11.0):
        p = xf((x, -0.6, 5.1), RO); LIGHTS.append(((p[0], p[1] - 0.6, p[2] + 1.4), 380.0, (1.0, 0.58, 0.24), 0.2))
        blob("flame", (p[0], p[1] - 0.6, p[2] + 1.15), (0.13, 0.13, 0.22), sub=1, jitter=0.1)
    for i in (1, 3, 4, 7, 9):
        xc = TB[0] + 1.0 + (TBL - 2.0) * (i + 0.5) / 11; LIGHTS.append(((xc, TB[1] + 4.5, TB[2] + 22.0), 900.0, (1.0, 0.6, 0.28), 1.0))
    for F_, y, e in (((-96.0, 230.0, zj, math.radians(-22.0)), 6.0, 9000.0), ((70.0, 249.0, za, math.radians(14.0)), 3.0, 3500.0)):
        p = xf((0.0, y, 8.0), F_); LIGHTS.append((p, e, (1.0, 0.6, 0.28), 2.0))
    p = xf((0.0, -2.5, 3.0), AR); LIGHTS.append((p, 1400.0, (1.0, 0.58, 0.25), 0.5))
