"""ing_lector3.py NAME OUT [day|night|both] [SIZE] : Lector's instrument made anew a second time (30 December 2026), in the compass's family.

Her words (30 December 2026), of the fan of papers: "The design of the lector page 3D instrument is basic and the colour palette reads
harshly againsts the rest of the landscape. Please redesign it and provide me with different options and looks"; and of the first four
designs (a scroll case, a cabinet, a fan of leaves, a codex on a stand): "I also really hate every single one of the designs from your
previews and think that they need to be redone and massively improved on and further refined. These current designs are substandards
and are not up to par to the other pages and their designs". So these four are made as the turret and the movement are made: a turned
case with a twisted rope edge, an enamel band with its words engraved in Cinzel capitals, an engine-turned pearl floor, wheels with
bevelled teeth, jewels in their settings, numeral studs, Ingenium's star engraved flush. Gold by default (ING_METAL=gold), silver
without it, as every instrument will offer both.
  dial       the reading dial: five leaves of vellum, the five kinds of document, fanned round the star, each in a gilt frame with its
             engraved lines and a jewel at its tip, a numeral stud between each two
  scroll     the scroll movement: a scroll wound between two gilt rollers across the face, turned by two enamel wheels from the great
             wheel below, a jewel at every hub, the star at the great wheel's heart
  cipher     the cipher disc (Alberti's reading wheel of 1467): a fixed ring of engraved capitals, a ring of enamel with gilt capitals
             that turns against it, a ring of numerals, the index, the star at the hub
  binding    the treasure binding: a codex closed in a jewelled gold cover, beaded at its edge, enamel plaques at its corners, cabochons in
             their settings, the star engraved in an engine-turned medallion with a rope round it, gilt page edges, two jewelled clasps
    ING_METAL=gold blender -b -P ing_lector3.py -- dial OUT both 1100"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
import ing_common as I
from ing_movement import gear
C = I.C

def case(R0, look, top=0.10):
    C.lathe("case", [(0, -0.16), (R0 - 0.05, -0.16), (R0, -0.10), (R0 + 0.02, 0.0), (R0, 0.07), (R0 - 0.06, top), (0, top)], 180, I.body(look))
    I.rope("rope", R0 + 0.035, 0.05, I.silver(look, True), z=0.0)

def band(r0, r1, z, look, top_word, foot_words, size1=0.085, size2=0.052):
    C.lathe("band", [(r0, z), (r1, z), (r1 + 0.02, z + 0.02), (r1, z + 0.04), (r0, z + 0.04), (r0 - 0.02, z + 0.02)], 180, I.band_mat(look))
    C.torus("bl_o", r1 + 0.025, 0.012, I.silver(look, True), loc=(0, 0, z + 0.03)); C.torus("bl_i", r0 - 0.025, 0.012, I.silver(look, True), loc=(0, 0, z + 0.03))
    rm = (r0 + r1) / 2
    I.letters("w1", top_word, rm, z + 0.043, size1, I.silver(look, True), "caps", start=90.0, spacing=1.32)
    if foot_words:
        I.letters("w2", foot_words, rm, z + 0.043, size2, I.silver(look, True), "caps", start=270.0, inward=True, spacing=1.05)

def chaton(name, x, y, z, r, look):
    C.cyl(name + "c", r * 1.25, 0.03, I.silver(look, True), loc=(x, y, z), verts=32)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        C.box(name + "p%d" % k, (r * 0.3, r * 0.16, r * 0.5), I.silver(look, True), loc=(x + r * 1.05 * math.cos(a), y + r * 1.05 * math.sin(a), z + r * 0.35), rot=(0, 0, a), bevel=r * 0.05)
    I.stone(name + "s", r, look, (x, y, z + r * 0.55))

def night_stars(look, r0, r1, z, n=40, seed=7):
    if look != "night":
        return
    import random
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.random() * 6.283; r = r0 + rnd.random() * (r1 - r0)
        st = C.sphere("ns%d" % k, 0.006 + rnd.random() * 0.007, I.glow(look, 0.8), loc=(r * math.cos(a), r * math.sin(a), z), segs=6)
        if st is not None:
            st.visible_glossy = False; st.visible_shadow = False

# ---------- the reading dial ----------
def build_dial(s, look):
    R0 = 1.3
    case(R0, look)
    band(0.92, 1.18, 0.10, look, "LECTOR", "THE DOCUMENTS OF YOUR APPS")
    C.lathe("floor", [(0, 0.10), (0.885, 0.10), (0.895, 0.11), (0, 0.11)], 160, I.face_mat(look))
    I.engine_rings("eng", 0.24, 0.86, 13, 0.112, look)
    night_stars(look, 0.25, 0.85, 0.113)
    G, Gp, P = I.silver(look), I.silver(look, True), I.face(look, turned=False)
    for i in range(5):
        a = math.pi / 2 + i * 2 * math.pi / 5; t = a + 0.42; ca, sa = math.cos(t), math.sin(t)
        cx, cy = 0.5 * math.cos(a), 0.5 * math.sin(a)
        z = 0.125 + 0.009 * i
        rot = (0, 0, t)
        def at(u, v, dz=0.0):
            return (cx + u * ca - v * sa, cy + u * sa + v * ca, z + dz)
        C.box("lfg%d" % i, (0.6, 0.28, 0.012), Gp, loc=at(0, 0, -0.004), rot=rot, bevel=0.004)
        C.box("lf%d" % i, (0.57, 0.25, 0.008), P, loc=at(0, 0, 0.004), rot=rot, bevel=0.002)
        for k, v in enumerate((-0.075, -0.035, 0.005, 0.045, 0.082)):
            L = 0.3 * (0.66 + 0.34 * ((k * 37 + i * 11) % 10) / 10)
            C.box("ln%d_%d" % (i, k), (L, 0.009, 0.003), I.ink(look), loc=at(-0.06 + L / 2 - 0.12, v, 0.009), rot=rot)
        C.box("ini%d" % i, (0.07, 0.07, 0.004), I.enamel(look), loc=at(-0.215, 0.05, 0.009), rot=rot)
        # the corner folded down at the leaf's outer edge, its back in gilt
        bm = bmesh.new(); q = [bm.verts.new(at(*p_)) for p_ in ((0.285, 0.125, 0.012), (0.205, 0.125, 0.012), (0.285, 0.045, 0.012))]
        bm.faces.new(q); me = bpy.data.meshes.new("fold%d" % i); bm.to_mesh(me); bm.free(); fo = bpy.data.objects.new("fold%d" % i, me)
        bpy.context.scene.collection.objects.link(fo); fo.data.materials.append(Gp)
        C.box("inig%d" % i, (0.04, 0.04, 0.005), Gp, loc=at(-0.215, 0.05, 0.011), rot=rot)
        chaton("jw%d" % i, *at(0.3 + 0.07, 0, -0.004)[:2], z + 0.004, 0.045, look)
        b = a + math.pi / 5
        I.stud("stud%d" % i, (0.74 * math.cos(b), 0.74 * math.sin(b), 0.112), 0.05, look, ["I", "II", "III", "IV", "V"][i])
    boss = C.lathe("boss", [(0, 0.11), (0.24, 0.11), (0.25, 0.14), (0.235, 0.17), (0, 0.17)], 96, Gp)
    I.engraved_star("heart", 0.16, look, loc=(0, 0, 0.17), plate_r=0.215, into=[boss])
    I.point("index", 0.16, 0.06, 0.03, [Gp, I.glow(look)], rot=-math.pi / 2, loc=(0, R0 + 0.02, 0.13))

# ---------- the scroll movement ----------
def build_scroll(s, look):
    R0 = 1.3
    case(R0, look, top=0.06)
    band(1.0, 1.2, 0.06, look, "LECTOR", "READ PART BY PART", size2=0.06)
    C.lathe("floor", [(0, 0.06), (0.97, 0.06), (0.98, 0.07), (0, 0.07)], 160, I.face_mat(look))
    I.engine_rings("eng", 0.2, 0.94, 14, 0.072, look)
    night_stars(look, 0.2, 0.9, 0.072, 30, 3)
    G, Gp, P = I.silver(look), I.silver(look, True), I.face(look, turned=False)
    big = gear("big", 0.5, 28, 0.06, Gp, (0, -0.42, 0.11))
    I.engraved_star("heart", 0.13, look, loc=(0, -0.42, 0.141), plate_r=0.17, into=[big])
    for k, x in enumerate((-0.66, 0.66)):
        gear("g%d" % k, 0.22, 14, 0.05, I.violet_metal(look), (x, -0.05, 0.105), rot=math.pi / 14)
        C.cyl("hub%d" % k, 0.06, 0.04, Gp, loc=(x, -0.05, 0.145), verts=40); I.stone("hj%d" % k, 0.035, look, (x, -0.05, 0.17))
    # the rollers, across the face above the wheels, the scroll wound between them
    W = 1.18; zr = 0.27; rr = 0.085
    for k, x in enumerate((-W / 2, W / 2)):
        C.cyl("roll%d" % k, rr, 0.92, P, loc=(x, 0.22, zr), rot=(math.radians(90), 0, 0), verts=64)
        for e in (-1, 1):
            f = C.lathe("fin%d%d" % (k, e > 0), [(0, 0), (0.05, 0), (0.075, 0.03), (0.05, 0.07), (0.065, 0.11), (0.03, 0.15), (0, 0.16)], 48, Gp)
            f.location = (x, 0.22 + e * 0.46, zr); f.rotation_euler = (math.radians(-90 * e), 0, 0)
        C.torus("rb%d" % k, rr + 0.004, 0.01, Gp, loc=(x, 0.22, zr), rot=(math.radians(90), 0, 0), major=48, minor=8)
    C.box("sheet", (W, 0.86, 0.008), P, loc=(0, 0.22, zr + rr - 0.004), bevel=0.002)
    for k in range(9):
        L = (W - 0.36) * (0.62 + 0.38 * ((k * 37) % 10) / 10)
        C.box("sl%d" % k, (L, 0.012, 0.003), I.ink(look), loc=(-W / 2 + 0.18 + L / 2, 0.55 - k * 0.075, zr + rr + 0.002))
    C.box("rub", (0.34, 0.03, 0.003), I.enamel(look), loc=(-W / 2 + 0.35, 0.6 + 0.04, zr + rr + 0.002))
    C.cyl("seal", 0.085, 0.03, I.enamel(look), loc=(W / 2 - 0.2, -0.06, zr + rr + 0.012), verts=64, bevel=0.01)
    I.engraved_star("sealstar", 0.055, look, loc=(W / 2 - 0.2, -0.06, zr + rr + 0.028), plate_r=0.065)
    C.box("sealrib", (0.03, 0.2, 0.004), I.violet_metal(look), loc=(W / 2 - 0.2, -0.19, zr + rr + 0.003), rot=(0, 0, 0.25))
    for k, (x, y) in enumerate(((-0.9, -0.55), (0.9, -0.55), (-0.45, -0.85), (0.45, -0.85))):
        chaton("cj%d" % k, x, y, 0.08, 0.04, look)

# ---------- the cipher disc ----------
OUTER = "ABCDEFGILMNOPQRSTVXZ1234"
INNER = "GKLNPRTVZ&XYSOMQIHFDBACE"
def ring_letters(name, text, R, z, size, mat, turn=0.0):
    n = len(text); f = I.font("caps")
    for i, ch in enumerate(text):
        a = math.pi / 2 - (i + turn) * 2 * math.pi / n
        cu = bpy.data.curves.new(name + str(i), "FONT"); cu.body = ch; cu.size = size; cu.extrude = 0.006; cu.align_x = "CENTER"; cu.align_y = "CENTER"
        if f: cu.font = f
        o = bpy.data.objects.new(name + str(i), cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(mat)
        o.location = (R * math.cos(a), R * math.sin(a), z); o.rotation_euler = (0, 0, a - math.pi / 2)
def build_cipher(s, look):
    R0 = 1.3
    case(R0, look)
    G, Gp = I.silver(look), I.silver(look, True)
    C.lathe("outer", [(0.92, 0.10), (1.2, 0.10), (1.22, 0.12), (1.2, 0.14), (0.92, 0.14), (0.9, 0.12)], 180, I.face_mat(look))
    ring_letters("ol", OUTER, 1.06, 0.143, 0.1, I.ink(look))
    for k in range(24):
        a = math.pi / 2 - (k + 0.5) * 2 * math.pi / 24
        C.box("ot%d" % k, (0.1, 0.006, 0.005), I.faint(look), loc=(1.06 * math.cos(a), 1.06 * math.sin(a), 0.142), rot=(0, 0, a))
    C.torus("oo", 1.225, 0.012, Gp, loc=(0, 0, 0.13)); C.torus("oi", 0.895, 0.012, Gp, loc=(0, 0, 0.13))
    # the ring that turns: enamel, its capitals in gold, set three letters round from the fixed ring
    C.lathe("inner", [(0.6, 0.14), (0.87, 0.14), (0.885, 0.16), (0.87, 0.18), (0.6, 0.18), (0.585, 0.16)], 180, I.band_mat(look))
    ring_letters("il", INNER, 0.735, 0.183, 0.085, Gp, turn=0.0)
    C.torus("io", 0.885, 0.011, Gp, loc=(0, 0, 0.175)); C.torus("ii", 0.59, 0.011, Gp, loc=(0, 0, 0.175))
    C.lathe("core", [(0, 0.14), (0.57, 0.14), (0.58, 0.16), (0, 0.16)], 160, I.face_mat(look))
    I.engine_rings("eng", 0.27, 0.55, 7, 0.162, look)
    night_stars(look, 0.28, 0.55, 0.163, 18, 5)
    for i, nm in enumerate(["I", "II", "III", "IV"]):
        a = math.pi / 4 + i * math.pi / 2
        I.stud("nu%d" % i, (0.43 * math.cos(a), 0.43 * math.sin(a), 0.16), 0.045, look, nm)
    for i in range(4):
        a = i * math.pi / 2
        chaton("cj%d" % i, 1.06 * math.cos(a + math.pi / 24), 1.06 * math.sin(a + math.pi / 24), 0.14, 0.035, look) if False else None
    boss = C.lathe("boss", [(0, 0.16), (0.22, 0.16), (0.23, 0.19), (0.215, 0.22), (0, 0.22)], 96, Gp)
    I.engraved_star("heart", 0.15, look, loc=(0, 0, 0.22), plate_r=0.2, into=[boss])
    # the index: a gilt arm from the hub across both rings to the fixed one, a jewel at its end
    I.point("idx", 1.0, 0.05, 0.035, [Gp, G], rot=math.pi / 2 + math.radians(15), loc=(0, 0, 0.225))
    a = math.pi / 2 + math.radians(15)
    chaton("ij", 1.0 * math.cos(a), 1.0 * math.sin(a), 0.2, 0.04, look)
    I.point("index", 0.16, 0.06, 0.03, [Gp, I.glow(look)], rot=-math.pi / 2, loc=(0, R0 + 0.02, 0.13))

# ---------- the treasure binding ----------
def build_binding(s, look):
    W, H = 1.5, 2.0; Gp, G = I.silver(look, True), I.silver(look)
    # the boards and the page block between them; the gilt fore-edge
    C.box("back", (W, H, 0.05), G, loc=(0, 0, -0.18), bevel=0.012)
    C.box("pages", (W - 0.1, H - 0.1, 0.13), I.face(look, turned=False), loc=(0.02, 0, -0.09))
    for k in range(18):
        C.box("pe%d" % k, (0.004, H - 0.12, 0.004), I.faint(look), loc=(W / 2 - 0.028, 0, -0.15 + k * 0.007))
    C.box("cover", (W, H, 0.06), G, loc=(0, 0, 0.0), bevel=0.014)
    C.box("spine", (0.12, H, 0.27), I.enamel(look), loc=(-W / 2 - 0.02, 0, -0.09), bevel=0.04)
    for k in range(5):
        C.box("sb%d" % k, (0.13, 0.03, 0.28), Gp, loc=(-W / 2 - 0.02, -H / 2 + 0.25 + k * 0.375, -0.09), bevel=0.01)
    # the beaded edge round the cover
    n_x, n_y = 30, 40
    for i in range(n_x + 1):
        x = -W / 2 + 0.06 + (W - 0.12) * i / n_x
        for y in (-H / 2 + 0.06, H / 2 - 0.06):
            C.sphere("bx%d_%d" % (i, y > 0), 0.018, Gp, loc=(x, y, 0.035), segs=12)
    for j in range(1, n_y):
        y = -H / 2 + 0.06 + (H - 0.12) * j / n_y
        for x in (-W / 2 + 0.06, W / 2 - 0.06):
            C.sphere("by%d_%d" % (j, x > 0), 0.018, Gp, loc=(x, y, 0.035), segs=12)
    # the inner frame: enamel strips between gilt fillets, plaques at the corners each with a small star, cabochons in settings
    fw = 0.16; x0, x1, y0, y1 = -W / 2 + 0.15, W / 2 - 0.15, -H / 2 + 0.15, H / 2 - 0.15
    for (cx, cy, sx, sy) in ((0, y1 - fw / 2, x1 - x0, fw), (0, y0 + fw / 2, x1 - x0, fw), (x0 + fw / 2, 0, fw, y1 - y0), (x1 - fw / 2, 0, fw, y1 - y0)):
        C.box("fr_%g_%g" % (cx, cy), (sx, sy, 0.02), I.enamel(look), loc=(cx, cy, 0.035))
    for (a, b) in ((x0, x1), ):
        pass
    for z_ in (0.046,):
        for (xa, ya, xb, yb) in ((x0, y0, x1, y0), (x0, y1, x1, y1)):
            C.box("fl_%g_%g" % (ya, z_), (x1 - x0, 0.016, 0.014), Gp, loc=(0, ya, z_)); C.box("fl2_%g_%g" % (ya, z_), (x1 - x0 - 2 * fw, 0.016, 0.014), Gp, loc=(0, ya + (fw if ya < 0 else -fw), z_))
        for xa in (x0, x1):
            C.box("fv_%g" % xa, (0.016, y1 - y0, 0.014), Gp, loc=(xa, 0, z_)); C.box("fv2_%g" % xa, (0.016, y1 - y0 - 2 * fw, 0.014), Gp, loc=(xa + (fw if xa < 0 else -fw), 0, z_))
    for (cx, cy) in ((x0 + fw / 2, y0 + fw / 2), (x1 - fw / 2, y0 + fw / 2), (x0 + fw / 2, y1 - fw / 2), (x1 - fw / 2, y1 - fw / 2)):
        C.box("pl_%g_%g" % (cx, cy), (fw + 0.04, fw + 0.04, 0.03), Gp, loc=(cx, cy, 0.045), bevel=0.01)
        I.engraved_star("cs_%g_%g" % (cx, cy), 0.055, look, loc=(cx, cy, 0.062), plate_r=0.07)
    for (cx, cy) in ((0, y1 - fw / 2), (0, y0 + fw / 2), (x0 + fw / 2, 0), (x1 - fw / 2, 0), (x0 + fw / 2, (y1 - fw) * 0.5), (x1 - fw / 2, (y1 - fw) * 0.5), (x0 + fw / 2, (y0 + fw) * 0.5), (x1 - fw / 2, (y0 + fw) * 0.5)):
        chaton("cb_%g_%g" % (cx, cy), cx, cy, 0.05, 0.045, look)
    # the title on the upper strip, the centre medallion with a rope round it and the star engraved in its engine-turned face
    C.box("tplate", (0.86, 0.17, 0.02), I.enamel(look), loc=(0, y1 - fw - 0.13, 0.035), bevel=0.006)
    C.box("tplateg", (0.9, 0.21, 0.012), I.silver(look, True), loc=(0, y1 - fw - 0.13, 0.03), bevel=0.006)
    w = I.text_flat("title", "LECTOR", (0, y1 - fw - 0.13, 0.05), 0.1, Gp, "caps")
    med = C.cyl("med", 0.42, 0.04, I.face_mat(look), loc=(0, -0.05, 0.05), verts=128)
    for k in range(7):
        C.torus("mr%d" % k, 0.08 + 0.045 * k, 0.0022, I.faint(look), loc=(0, -0.05, 0.071), major=128, minor=6)
    I.rope("mrope", 0.44, 0.04, Gp, z=0.065)
    I.engraved_star("heart", 0.26, look, loc=(0, -0.05, 0.072), plate_r=0.3)
    # two clasps over the fore-edge, each with its stone
    for k, y in enumerate((-0.55, 0.55)):
        C.box("cl%d" % k, (0.32, 0.12, 0.03), Gp, loc=(W / 2 + 0.06, y, 0.0), bevel=0.012)
        C.box("clb%d" % k, (0.03, 0.12, 0.25), Gp, loc=(W / 2 + 0.215, y, -0.1), bevel=0.01)
        chaton("cc%d" % k, W / 2 + 0.1, y, 0.02, 0.035, look)
    # the stand: a turned gilt foot under the book as it stands
    C.box("ledge", (W + 0.3, 0.2, 0.55), G, loc=(0, -H / 2 - 0.1, -0.1), bevel=0.03)
    C.box("ledge2", (W + 0.4, 0.08, 0.65), Gp, loc=(0, -H / 2 - 0.22, -0.1), bevel=0.02)

B = {"dial": build_dial, "scroll": build_scroll, "cipher": build_cipher, "binding": build_binding}
CAM = {"dial": dict(el=14.0, az=-14.0), "scroll": dict(el=14.0, az=-14.0), "cipher": dict(el=14.0, az=-14.0), "binding": dict(el=10.0, az=-22.0)}


def build_for(name):
    """(Ingenium 9.11) for ing_layers.py: Lector's reading dial and scroll movement carry ids of their own in the app (rdial, rscroll), as
    the Settings page's combination dial is already named dial"""
    return B[{"rdial": "dial", "rscroll": "scroll"}.get(name, name)]


if __name__ == "__main__":
    name = sys.argv[sys.argv.index("--") + 1]; sys.argv.pop(sys.argv.index("--") + 1)
    I.main(B[name], "lec3_" + name, CAM[name], face=True)
