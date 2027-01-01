"""Vesta's head (Blender, Cycles), 31 December 2026: a round temple of Vesta across a still lake, the scene of the whole card.

Her words (31 December 2026), of Vesta's head: "The Vesta page is far too plain and must also be included", then "Give Vesta one"; and of
a first preview, a dream place on the far shore of the pool, its sky pale and its land fading behind the words: "I hate everything about
the Vesta preview, it is just plain ugly and crappy. I HAVE TOLD YOU THAT I HATE THE HALF FADED 3D CARD LOOK! I HATE IT!" So, as the heads
of Concordia, Mentes, Lector and Vocatio: one whole scene, clear across the card, with no fading and no veil anywhere. Across the lake a
round temple in the manner of the Temple of Vesta at Tivoli (a ring of Corinthian columns round a round cella, on a podium, under a low
conical roof) stands on a low terrace, cypresses and stone pines round it; wooded hills behind, far mountains in the haze. By Day the
afternoon sun; by Night the moon, and the hearth's fire glowing in the open door (Vesta was the goddess of the hearth). The sky is left
clear and set afterwards from the very photographs the other heads use (the kit's compose2.py by Day, compose3.py by Night); the lake is
drawn by the card itself, Vesta's live pool (modules/r291.js), which reflects this picture and keeps its stones, the day's steps.
A reconstruction in spirit only: no measured temple is copied, and the sizes are approximate.

The eye is the pool's own (from (0.12, 1.12, 5.7) towards (0.32, 0.55, -1.0) in the pool's frame, 31 degrees from top to bottom, its middle
drawn at 0.768 of the card's width), so the shore stands on the pool's horizon. It reads the Forum's kit, as Delphi and Ephesus do, from
/home/user/tools/forum (the kit's files and its foliage pictures, foliage_tex.py), Poly Haven's textures (CC0) in /home/user/tools/assets/tex
and its skies in /home/user/tools/assets/skies. Beside the picture it writes <out>_mist.png, how far each point is, for the haze.
    blender -b -P vesta.py -- <out.png> <width> <height> <samples> <day|night>"""
import bpy, bmesh, math, os, random, sys, time
from mathutils import Vector, Matrix

FORUM = "/home/user/tools/forum"
os.environ.setdefault("DOORGLOW", "0.5")
_src = open(os.path.join(FORUM, "forum2.py"), encoding="utf-8").read()
_kit = _src[:_src.index("# ------------------------------------------------------------------ the scene")]
_kit = _kit.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % FORUM)
exec(compile(_kit, os.path.join(FORUM, "forum2.py"), "exec"))
_rest = open(os.path.join(FORUM, "forum2_rest.py"), encoding="utf-8").read()
exec(compile(_rest[_rest.index("def card(bm, uvl, shl"):_rest.index("OLIVE = coll_of(")], os.path.join(FORUM, "forum2_rest.py"), "exec"))
R = random.Random(71)
LIGHTS = []
tick("kit")

# ------------------------------------------------------------------ Vesta's own materials
stone("cliff", "rock_face_03", 7.0, (0.86, 0.82, 0.77), rough=0.92, nor=1.6, sat=0.35, val=1.0, course=None, foot=None, bevel=0.0, grime=0.5)
stone("marble_w", "marble_01", 1.6, (1.0, 0.985, 0.96), rough=0.45, nor=0.25, sat=0.4, val=1.06, course=None, foot=None, bevel=0.012, grime=0.7)

def mat_slope():
    """the headland's slopes: the photographed grass and rock ground (as Delphi's slopes), a little greener"""
    m, nt, out = L.new_mat("slope"); b = L.principled(nt, out)
    v = L.wpos(nt, 9.0)
    g1 = L.boxtex(nt, f"{PH}/aerial_grass_rock_diff.jpg", v); g2 = L.boxtex(nt, f"{PH}/dry_ground_rocks_diff.jpg", L.wpos(nt, 6.0))
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.03; nz.inputs["Detail"].default_value = 4.0
    nt.links.new(L.wpos(nt, 1.0), nz.inputs["Vector"]); f = L.maprange(nt, nz.outputs["Fac"], 0.42, 0.66, 0.0, 1.0)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(f, mx.inputs[0]); nt.links.new(g1.outputs[0], mx.inputs[6]); nt.links.new(g2.outputs[0], mx.inputs[7])
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.85; hs.inputs["Value"].default_value = 0.95; nt.links.new(mx.outputs[2], hs.inputs["Color"])
    tone = L.mix_rgb(nt, hs.outputs[0], (envf('GRR', '0.62'), envf('GRG', '0.86'), envf('GRB', '0.46'), 1.0))
    pz = nt.nodes.new("ShaderNodeTexNoise"); pz.inputs["Scale"].default_value = 0.045; pz.inputs["Detail"].default_value = 3.0
    nt.links.new(L.wpos(nt, 1.0), pz.inputs["Vector"]); pk = L.maprange(nt, pz.outputs["Fac"], 0.35, 0.68, 0.80, 1.12)
    pc = nt.nodes.new("ShaderNodeCombineColor"); nt.links.new(pk, pc.inputs[0]); nt.links.new(pk, pc.inputs[1]); nt.links.new(pk, pc.inputs[2])
    tone = L.mix_rgb(nt, tone, pc.outputs[0])
    nt.links.new(tone, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.95
    n = L.boxtex(nt, f"{PH}/aerial_grass_rock_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.8
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"]); M["slope"] = m
mat_slope()

# ------------------------------------------------------------------ the lie of the land: a headland with a cliff to the water, a wooded shore
def _hash(i, j):
    h = (i * 374761393 + j * 668265263) & 0xFFFFFFFF; h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF; return (h & 0xFFFF) / 65535.0
def vnoise(x, y):
    i, j = math.floor(x), math.floor(y); fx, fy = x - i, y - j; sx, sy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b, c, d = _hash(i, j), _hash(i + 1, j), _hash(i, j + 1), _hash(i + 1, j + 1)
    return a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy
def fbm(x, y, octaves=4):
    t, amp, f, norm = 0.0, 1.0, 1.0, 0.0
    for _ in range(octaves):
        t += amp * vnoise(x * f, y * f); norm += amp; amp *= 0.5; f *= 2.03
    return t / norm
def smoothstep(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)

XT = envf("XT", "-5")          # the temple across the water, above the far end of the path of stones (0.72 of the card from the left)
YF = envf("YF", "128")         # where the land meets the water, ahead of the eye
def front(x):                  # the shore line, wandering a little
    return YF + 10.0 * (fbm(x / 70.0 + 3.1, 1.7, 3) - 0.5) + 6.0 * math.exp(-((x - XT) / 30.0) ** 2) * -1.0
def crest(x):                  # how high the land rises behind its shore: a low terrace under the temple, a gentle shore beside it
    head = 2.6 * math.exp(-((x - XT) / 26.0) ** 2)
    low = 2.2 + 2.0 * fbm(x / 40.0, 4.2, 4)
    return max(head, 0.0) + low
QW = envf("QW", "21")            # half the quay's length
YQ = YF - 2.0                    # the quay's face, toward the water
ZQ = 1.7                         # the quay's top above the water
def land_z(x, y):
    d = y - front(x)
    if d <= 0.0:
        return -2.0 - 0.1 * (-d)
    near = math.exp(-((x - XT) / 22.0) ** 2)            # under the temple a low stone bank, elsewhere a gentle shore
    rise = 2.0 + (1.0 - near) * 7.0
    h = crest(x) * smoothstep(0.0, rise, d)
    h += 0.9 * (fbm(x / 7.0, y / 7.0, 3) - 0.5) * smoothstep(0.0, 6.0, d)
    hills = 34.0 * smoothstep(110.0, 330.0, d) * (0.55 + 0.6 * fbm(x / 170.0 + 1.3, 2.1, 4)) + 7.0 * fbm(x / 60.0, y / 60.0, 3) * smoothstep(60.0, 200.0, d)
    hills *= 0.18 + 0.82 * smoothstep(-150.0, -40.0, x)       # low on the left, behind the words: a meadow under open sky, the far mountains beyond
    h += hills                                                                     # the wooded hills behind
    if near > 0.25 and 6.0 < d < 30.0:                    # the terrace levelled for the temple
        h = h * (1.0 - near) + (crest(XT) + 0.4) * near
    q = abs(x - XT)
    if q < QW + 8.0 and y < YQ + 34.0:                    # the quay's terrace: level behind its wall, eased into the shore at its ends
        k = smoothstep(QW + 8.0, QW, q)
        if y < YQ and q < QW:
            return -2.0
        h = h * (1.0 - k) + ZQ * k
    return h

def terrain(x0, x1, y0, y1, nx, ny):
    """the ground as two meshes: rock where it is steep, the grass and rock ground where it is not"""
    xs = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]
    ys = [y0 + (y1 - y0) * (j / ny) ** 1.6 for j in range(ny + 1)]   # finer near the shore, where the eye sees most
    Z = [[land_z(x, y) for x in xs] for y in ys]
    vm = {"cliff": {}, "slope": {}}
    def v(mat, i, j):
        d = vm[mat]
        if (i, j) not in d:
            d[(i, j)] = bm_of(mat).verts.new((xs[i], ys[j], Z[j][i]))
        return d[(i, j)]
    for j in range(ny):
        for i in range(nx):
            a = Vector((xs[i], ys[j], Z[j][i])); b = Vector((xs[i + 1], ys[j], Z[j][i + 1])); c = Vector((xs[i + 1], ys[j + 1], Z[j + 1][i + 1]))
            n = (b - a).cross(c - a); n = n.normalized() if n.length > 1e-9 else Vector((0, 0, 1))
            if max(Z[j][i], Z[j][i + 1], Z[j + 1][i + 1], Z[j + 1][i]) < -0.15:
                continue                                     # under the lake: the card's own water is drawn there
            mat = "cliff" if n.z < 0.62 else "slope"
            quad(bm_of(mat), v(mat, i, j), v(mat, i + 1, j), v(mat, i + 1, j + 1), v(mat, i, j + 1), True)
terrain(-330.0, 330.0, YF - 6.0, 900.0, 330, 170)
def far_range():
    """the mountains far off, beyond the hills: broad shapes only (the haze lies on them afterwards)"""
    bm = bm_of("slope"); rows = []
    for j, (y, hmax) in enumerate(((2600.0, 420.0), (3400.0, 520.0), (4300.0, 640.0))):
        ring = []
        for i in range(181):
            x = -4200.0 + 8400.0 * i / 180.0
            z = hmax * (0.35 + 0.65 * fbm(x / 900.0 + j * 7.1, 3.3 + j, 4) + 0.12 * (1.0 - abs(2.0 * fbm(x / 210.0 + j, 9.1, 3) - 1.0))) * (0.6 + 0.4 * math.cos(x / 4200.0))
            z *= 0.2 + 0.8 * smoothstep(-1300.0, 250.0, x)        # low on the left: open sky stands behind the words
            ring.append((bm.verts.new((x, y + 60.0, z)), bm.verts.new((x, y, -40.0))))
        for i in range(180):
            quad(bm, ring[i][1], ring[i + 1][1], ring[i + 1][0], ring[i][0], True)
far_range()
tick("land")
# the lake: a still mirror from the eye to the shore (the card's live water ripples this reflection and adds the stones' own)
M["lake"] = bpy.data.materials.new("lake"); M["lake"].use_nodes = True; _nt = M["lake"].node_tree; _nt.nodes.clear()
_o = _nt.nodes.new("ShaderNodeOutputMaterial"); _g = _nt.nodes.new("ShaderNodeBsdfGlossy"); _g.inputs["Roughness"].default_value = 0.0
_g.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0); _nt.links.new(_g.outputs[0], _o.inputs["Surface"])
PHOTO = os.environ.get("PHOTO", "")       # 9.15: a real photographed lake round the temple (see below)
_LF = 30000.0 if PHOTO else YF + 4.0; _LW = 30000.0 if PHOTO else 900.0
_bm = bm_of("lake"); quad(_bm, _bm.verts.new((-_LW, -8.0, 0.0)), _bm.verts.new((_LW, -8.0, 0.0)), _bm.verts.new((_LW, _LF, 0.0)), _bm.verts.new((-_LW, _LF, 0.0)), True)

# ------------------------------------------------------------------ the temple: a ring of Corinthian columns round a round cella, on a podium
YT = YQ + envf("SETBACK", "15.0")
ZT = ZQ
if PHOTO:       # in a photographed lake the temple stands on a round island of stone, its steps going down into the water all round
    _R0, _T, _NS = 8.9, 0.85, 3; _rise = ZQ / _NS; _prof = [(_R0 + _NS * _T, -(ZQ + 0.6))]     # three deep steps of weathered travertine
    for _k in range(_NS):
        _prof += [(_R0 + (_NS - _k) * _T, (_k + 1) * _rise - ZQ - 0.02), (_R0 + (_NS - _k - 1) * _T, (_k + 1) * _rise - ZQ - 0.02)]
    lathe("travertine", XT, YQ + envf("SETBACK", "15.0"), _prof, segs=128, z0=ZQ)
QUAY = not PHOTO
if QUAY: box("travertine", XT - QW, XT + QW, YQ - 0.9, YQ + 0.6, -1.2, ZQ)                                                     # the quay's wall
if QUAY:
    box("marble_w", XT - QW - 0.25, XT + QW + 0.25, YQ - 1.15, YQ + 0.9, ZQ, ZQ + 0.22)                                 # its coping
    for k in range(8):                                                                                                # its steps, into the water
        box("marble_w", XT - 4.6, XT + 4.6, YQ - 1.15 - 0.62 * (k + 1), YQ - 1.15, -1.0, ZQ + 0.22 - k * (ZQ + 0.5) / 8.0)
    for s_ in (-1, 1):                                                                                                # the steps' cheeks
        box("travertine", XT + s_ * 4.6 - (0.0 if s_ > 0 else 0.7), XT + s_ * 4.6 + (0.7 if s_ > 0 else 0.0), YQ - 1.15 - 0.62 * 8, YQ - 1.15, -1.0, ZQ + 0.45)
    box("stone_paved" if "stone_paved" in M else "marble_w", XT - 2.4, XT + 2.4, YQ + 0.9, YT - 8.2 - 2.6, ZQ, ZQ + 0.06)  # the walk to the temple
RC, NC, D, H, PODH = 6.7, 18, 0.66, 7.0, 2.3
lathe("travertine", XT, YT, [(8.2, -3.0), (8.2, PODH - 0.35), (8.4, PODH - 0.2), (8.4, PODH)], segs=72, z0=ZT)        # the podium
for k in range(9):                                                                                                    # its steps, toward the water
    t = k / 9.0; w = 2.7 - 0.1 * k
    box("marble_w", XT - w, XT + w, YT - 8.2 - 2.6 + 2.6 * t, YT - 7.6, ZT, ZT + PODH * (k + 1) / 9.0)
ct = column_tpl(D, H, "cor", "marble_c")
for k in range(NC):
    a = -math.pi / 2 + 2 * math.pi * (k + 0.5) / NC
    place(ct, XT + RC * math.cos(a), YT + RC * math.sin(a), ZT + PODH, a)
ZE = ZT + PODH + H
lathe("marble_w", XT, YT, [(RC - 0.5 + o, z) for (o, z) in entab_prof(D)], segs=96, z0=ZE, cap=False)                 # the entablature, round
lathe("marble_w", XT, YT, [(RC - 0.55, 0.0), (RC - 0.55, 2.58 * D)], segs=72, z0=ZE, cap=False)
lathe("marble_w", XT, YT, [(4.9, 0.0), (4.9, H)], segs=72, z0=ZT + PODH, cap=False)                                     # the cella
dw, dh = 1.15, 4.4                                                                                                     # its door, toward the water
box("glow" if NIGHT else "dark", XT - dw, XT + dw, YT - 4.98, YT - 4.55, ZT + PODH, ZT + PODH + dh)
box("marble_c", XT - dw - 0.35, XT + dw + 0.35, YT - 5.12, YT - 4.9, ZT + PODH + dh, ZT + PODH + dh + 0.45)
for s in (-1, 1):
    box("marble_c", XT + s * (dw + 0.17) - 0.17, XT + s * (dw + 0.17) + 0.17, YT - 5.1, YT - 4.9, ZT + PODH, ZT + PODH + dh)
ZR = ZE + 2.58 * D
lathe("tile", XT, YT, [(RC + 0.75, 0.0), (RC * 0.82, 0.95), (RC * 0.55, 2.1), (RC * 0.25, 3.05), (0.5, 3.6), (0.0, 3.7)], segs=96, z0=ZR)  # the roof
lathe("bronze", XT, YT, [(0.42, 0.0), (0.3, 0.35), (0.12, 0.9), (0.22, 1.1), (0.0, 1.35)], segs=16, z0=ZR + 3.6)           # its finial
tick("temple")

# ------------------------------------------------------------------ the trees: cypresses beside the temple, pines and cypresses on the slopes
def free(x, y):
    return math.hypot(x - XT, y - YT) > 11.0 and not (abs(x - XT) < 4.0 and y < YT)
for x, y, h in ((XT - 12.5, YT + 3.0, 15.0), (XT + 12.0, YT + 4.0, 16.5), (XT - 16.0, YT + 9.0, 13.5), (XT + 17.0, YT + 10.0, 14.0),
                (XT - 9.0, YT + 13.0, 12.0), (XT + 7.0, YT + 14.5, 13.0)):
    plant("c", x, y, land_z(x, y) - 0.3, h)
# behind the words (the left of the card, in the pool camera's tangent across: left of -0.33 at every framing a card has), an open lawn
# runs down to the lake: no tree stands there, so the words read on open ground and sky, as on Lector's and Vocatio's heads
_CE = Vector((0.12, -5.7, 1.12)); _CF = (Vector((0.32, 1.0, 0.55)) - _CE).normalized(); _CR = _CF.cross(Vector((0.0, 0.0, 1.0))).normalized()
def behind_words(x, y, z, rad):
    d = Vector((x, y, z)) - _CE; zc = d.dot(_CF)
    return zc > 0 and (d.dot(_CR) + rad) / zc < envf("WORDSX", "-0.33")
n = 0
for _ in range(30000):
    x = R.uniform(-330.0, 330.0); y = YF + 2.0 + 420.0 * R.random() ** 1.5
    if not free(x, y):
        continue
    d = y - front(x)
    if d < 2.0:
        continue
    z = land_z(x, y)
    if behind_words(x, y, z, 6.0):
        continue
    # none on the bare cliff under the temple; the wood thicker on the low shore to the right and on the far slopes
    if abs(x - XT) < QW + 2.0 and y < YT + 4.0:
        continue                                            # the quay and the temple's terrace stay open toward the water
    if R.random() < 0.92:
        if R.random() < 0.62:
            plant("p", x, y, z - 0.3, R.uniform(9.0, 14.0))
        else:
            plant("c", x, y, z - 0.3, R.uniform(10.0, 16.0))
        n += 1
    if n >= int(envf("TREES", "1700")):
        break
BUSH = coll_of("bush", L.load_model("searsia_burchellii", ["searsia_burchellii_medium_LOD1", "searsia_burchellii_small_LOD1", "searsia_burchellii_large_LOD2"], HIDE))
_bush = []
for _ in range(900):
    x = R.uniform(-330.0, 330.0); d = R.uniform(0.6, 9.0); y = front(x) + d
    if abs(x - XT) < QW + 1.0 and y < YT + 6.0:
        continue
    if behind_words(x, y, land_z(x, y), 2.2):
        continue                                            # the lawn behind the words stays open, so they read clearly
    _bush.append(((x, y, land_z(x, y) - 0.1), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.0, 2.1),) * 3, R.randrange(3)))
L.instancer("inst_bush", _bush, BUSH, COLL, coll_mode=True)
for k in range(70):                                         # stones at the water's edge
    x = R.uniform(-320.0, 320.0)
    if abs(x - XT) < QW + 2.0:
        continue
    y = front(x) + R.uniform(-1.5, 1.2); s_ = R.uniform(0.35, 1.3)
    if behind_words(x, y, 0.0, s_):
        continue
    blob("cliff", (x, y, -0.15 + s_ * 0.25), (s_ * R.uniform(1.0, 1.6), s_ * R.uniform(0.8, 1.2), s_ * R.uniform(0.45, 0.8)), sub=1, jitter=0.3, smooth=True)
tick("trees %d, bushes %d" % (n, len(_bush)))

# ------------------------------------------------------------------ by Night: the hearth's fire inside, torches at the foot of the steps
if NIGHT:
    LIGHTS.append(((XT, YT - 1.0, ZT + PODH + 1.6), 9000.0 * envf("FIREK", "1.0"), (1.0, 0.50, 0.16), 1.2))
    for fz, fr, fh in ((0.3, 0.55, 0.4), (0.7, 0.38, 0.5), (1.1, 0.18, 0.4)):
        blob("flame", (XT, YT - 2.2, ZT + PODH + fz), (fr, fr, fh), sub=1, jitter=0.15)
    for s in (-1, 1):
        x, y = XT + s * 5.6, YQ - 0.4
        z = ZQ + 0.22
        cyl_axis("bronze", (x, y, z), (x, y, z + 2.3), 0.06, segs=8)
        blob("flame", (x, y, z + 2.5), (0.16, 0.16, 0.28), sub=1, jitter=0.1)
        LIGHTS.append(((x, y, z + 2.6), 650.0, (1.0, 0.58, 0.24), 0.25))
tick("lights")

# ------------------------------------------------------------------ the meshes
for mat, bm in BMS.items():
    me = bpy.data.meshes.new(mat); bm.to_mesh(me); bm.free(); me.materials.append(M[mat])
    ob = bpy.data.objects.new(mat, me); COLL.objects.link(ob)
    if mat in ("glow", "flame", "winglow"):
        ob.visible_shadow = False
BMS.clear()
tick("meshes")
# 9.15, her words (31 December 2026), of the scene round the temple: "The landscape looks crappy!", after "more texture, more definition and
# depth ... more realistic and lifelike". So the land, the trees and the sky may be a real photograph instead: PHOTO names a photographed
# panorama (Poly Haven, CC0; its tonemapped picture), PHOTOHDR the same panorama's light (its HDR), PHOTOAZ the way it is turned. Then only
# the temple, its quay and the water are drawn here, lit by that very light, and the photograph itself is drawn in the same frame by a second
# quick pass (<out>_photo.png): vesta_photo_compose.py lays the temple on it
if PHOTO:
    KEEP = ("travertine", "marble_w", "marble_c", "stone_paved", "tile", "bronze", "glow", "dark", "flame", "winglow", "lake")
    for _ob in list(SC.objects):
        if _ob.type == "EMPTY" and _ob.instance_collection is not None and "col_" in _ob.instance_collection.name:
            continue                                     # the temple's columns (placed as instances of their template)
        if any("col_" in c.name for c in _ob.users_collection):
            continue                                     # and the template's own parts
        if _ob.type in ("MESH", "CURVE", "EMPTY") and _ob.name.split(".")[0] not in KEEP:
            _ob.hide_render = True

# ------------------------------------------------------------------ the light: the pool's own sky, as an even light; the sun or the moon
SKIES = "/home/user/tools/assets/skies"
def world_photo(path, az, de, strength):
    world = bpy.data.worlds.new("world"); SC.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
    wo = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); wn.links.new(bg.outputs[0], wo.inputs[0])
    tc = wn.nodes.new("ShaderNodeTexCoord"); mp = wn.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (math.radians(de), 0.0, -math.radians(az - 90.0))
    wn.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    tx = wn.nodes.new("ShaderNodeTexEnvironment"); tx.image = bpy.data.images.load(path); wn.links.new(mp.outputs[0], tx.inputs["Vector"])
    wn.links.new(tx.outputs["Color"], bg.inputs[0]); bg.inputs[1].default_value = strength
    return world
if PHOTO:
    world = world_photo(os.environ.get("PHOTOHDR", PHOTO), envf("PHOTOAZ", "290"), 0.0, envf("PHOTOSTR", "1.0"))
elif not NIGHT:     # the sky the picture is set under: Kloofendal's fair-weather clouds (Poly Haven, CC0)
    # 9.18 (1 January 2027): DAYPHOTO names the sky (her words, "The Vesta page has the weird blurry clouds that I dislike": the 8K photograph
    # is read about 1.7 times enlarged across the card; kloofendal_16k.jpg, the same sky at 16K, is not enlarged)
    world = world_photo(os.environ.get("DAYPHOTO", os.path.join(SKIES, "kloofendal_48d_partly_cloudy_puresky.jpg")), envf("DAYAZ", "150"), 0.0, envf("SKYSTR", "0.9"))
else:             # and by Night the Solitude moonlit sky (Poly Haven, CC0), turned round as the other heads turn it, and read higher (as the
    #               other heads read it: solitude_night_sky.jpg, made by vesta_sky.py) so that only its sky stands above the horizon; its moon is
    #               behind the eye, lighting the temple, so no blurred moon is ever seen
    # 9.18: NIGHTPHOTO names the night sky (vesta_night_sky16.py: crisp moonlit clouds in place of the long exposure's smeared ones)
    world = world_photo(os.environ.get("NIGHTPHOTO", os.path.join(SKIES, "solitude_night_sky.jpg")), envf("NIGHTAZ", "297"), envf("NIGHTDE", "0"), envf("NIGHTSKY", "0.22"))
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
TH_, EL = math.radians(envf("SUNTURN", "212" if not NIGHT else "252")), math.radians(envf("SUNEL", "23" if not NIGHT else "27"))
sv = Vector((math.sin(TH_) * math.cos(EL), math.cos(TH_) * math.cos(EL), math.sin(EL)))
if PHOTO:
    sun.energy = 0.0                                     # the photograph's own sun lights the temple
elif not NIGHT:
    sun.energy = envf("SUNSTR", "4.2"); sun.angle = math.radians(0.6); sun.color = (1.0, 0.90, 0.78)
else:
    sun.energy = envf("MOONSTR", "0.30"); sun.angle = math.radians(0.6); sun.color = (0.70, 0.74, 1.0)
so.rotation_euler = (-sv).to_track_quat("-Z", "Y").to_euler()
for i, (p, e, c, sz) in enumerate(LIGHTS):
    lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = e * envf("LAMPK", "1.0"); lt.color = c; lt.shadow_soft_size = sz
    lo = bpy.data.objects.new("l%d" % i, lt); COLL.objects.link(lo); lo.location = p

# ------------------------------------------------------------------ the eye: the pool's own camera (modules/r291.js), its frame as the card's
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.1; cam.clip_end = 6000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
co.location = (0.12, -5.7, 1.12)                        # the pool's (x, y, z) is Blender's (x, -z, y)
tgt = Vector((0.32, 1.0, 0.55))
co.rotation_euler = (tgt - co.location).to_track_quat("-Z", "Y").to_euler()
# the frame, in the pool camera's own measure (the tangent of the angle off its axis, at the card's base framing): from X0 to X1 across
# and Y0 to Y1 up and down, wider than any card shows (the card comes closer and turns as it widens: modules/r291.js, measure)
X0, X1, Y0, Y1 = envf("PX0", "-1.25"), envf("PX1", "0.60"), envf("PY0", "-0.32"), envf("PY1", "0.29")
cam.sensor_fit = "HORIZONTAL"; cam.angle = 2.0 * math.atan((X1 - X0) / 2.0)
cam.shift_x = ((X0 + X1) / 2.0) / (X1 - X0); cam.shift_y = ((Y0 + Y1) / 2.0) / (X1 - X0)
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view
bpy.context.view_layer.update()
_ax = world_to_camera_view(SC, co, tgt); _hz = world_to_camera_view(SC, co, Vector((0.0, 20000.0, 0.0))); _te = world_to_camera_view(SC, co, Vector((XT, YT, ZT + 8.0)))
print("CAMERA the axis at (%.4f, %.4f) (%.4f, %.4f wanted); the far horizon at v=%.4f; the temple at the card's u=%.3f" % (
    _ax.x, _ax.y, -X0 / (X1 - X0), -Y0 / (Y1 - Y0), _hz.y, (X0 + (X1 - X0) * _te.x + 1.022) / 1.331), flush=True)

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy_ = SC.cycles; cy_.device = "CPU"; cy_.samples = SAMP; cy_.filter_width = 1.2
cy_.use_adaptive_sampling = True; cy_.adaptive_threshold = envf("ADAPT", "0.02")
cy_.use_denoising = True; cy_.denoiser = "OPENIMAGEDENOISE"; cy_.max_bounces = 6; cy_.diffuse_bounces = 3; cy_.glossy_bounces = 3
cy_.transparent_max_bounces = 16; cy_.light_sampling_threshold = 0.01
SC.render.film_transparent = bool(PHOTO)
SC.view_settings.view_transform = "AgX"
try:
    SC.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
except TypeError as e:
    print("LOOK NOT FOUND", e)
SC.view_settings.exposure = envf("EXPO", "0.0" if not NIGHT else "0.5")
SC.render.image_settings.file_format = "PNG"; SC.render.image_settings.color_mode = "RGBA"; SC.render.image_settings.color_depth = "16"
SC.render.filepath = OUT          # (the picture alone: this Blender's compositor is not the kit's, so the haze is laid on afterwards)
if os.environ.get("CHECK") == "1":
    print("CHECK: built, not rendered"); sys.exit(0)
if os.environ.get("LAKEONLY") != "1":
    tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
    print("RENDERED", OUT)
if PHOTO and os.environ.get("LAKEONLY") != "1":
    _hid = [o for o in SC.objects if o.type in ("MESH", "CURVE", "EMPTY") and not o.hide_render]
    for o in _hid:
        o.hide_render = True
    _w0, _s0, _vt0, _lk0, _ex0, _dn0 = SC.world, cy_.samples, SC.view_settings.view_transform, SC.view_settings.look, SC.view_settings.exposure, cy_.use_denoising
    SC.world = world_photo(PHOTO, envf("PHOTOAZ", "290"), 0.0, 1.0); SC.render.film_transparent = False
    cy_.samples = 4; cy_.use_denoising = False; SC.view_settings.view_transform = "Standard"; SC.view_settings.look = "None"; SC.view_settings.exposure = 0.0
    SC.render.filepath = os.path.splitext(OUT)[0] + "_photo.png"; bpy.ops.render.render(write_still=True); tick("photo")
    print("PHOTO", SC.render.filepath)
    for o in _hid:
        o.hide_render = False
    SC.world = _w0; SC.render.film_transparent = True; cy_.samples = _s0; cy_.use_denoising = _dn0; SC.view_settings.view_transform = _vt0; SC.view_settings.exposure = _ex0
    try:
        SC.view_settings.look = _lk0
    except TypeError:
        pass
# the lake's own outline: the lake made to shine pure green (no other surface can), seen through the leaves and round the quay as the
# eye sees it, written as <out>_lake.png; the card's water is drawn where it shines
_lk = bpy.data.materials.new("lakeglow"); _lk.use_nodes = True; _n = _lk.node_tree; _n.nodes.clear()
_lo = _n.nodes.new("ShaderNodeOutputMaterial"); _le = _n.nodes.new("ShaderNodeEmission"); _le.inputs["Color"].default_value = (0.0, 1.0, 0.0, 1.0)
_le.inputs["Strength"].default_value = 40.0; _n.links.new(_le.outputs[0], _lo.inputs["Surface"])
_lake = bpy.data.objects["lake"]; _lake.data.materials[0] = _lk
_samp, _vt, _look, _exp = cy_.samples, SC.view_settings.view_transform, SC.view_settings.look, SC.view_settings.exposure
cy_.samples = 12; cy_.use_denoising = False; SC.view_settings.view_transform = "Standard"; SC.view_settings.look = "None"; SC.view_settings.exposure = -4.0
SC.render.filepath = os.path.splitext(OUT)[0] + "_lake.png"; bpy.ops.render.render(write_still=True); tick("lake")
print("LAKE", SC.render.filepath)
_lake.data.materials[0] = M["lake"]; cy_.samples = _samp; SC.view_settings.view_transform = _vt; SC.view_settings.exposure = _exp
try:
    SC.view_settings.look = _look
except TypeError:
    pass
# the mist: each point's distance from the eye, from MISTSTART to MISTSTART + MISTDEPTH, as grey (this Blender's compositor is not the
# kit's, so it is drawn by a second, quick render with every surface given that grey as its light)
mm = bpy.data.materials.new("mistgrey"); mm.use_nodes = True; nt = mm.node_tree; nt.nodes.clear()
mo = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); cd = nt.nodes.new("ShaderNodeCameraData")
mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = envf("MISTSTART", "160"); mr.inputs["From Max"].default_value = envf("MISTSTART", "160") + envf("MISTDEPTH", "2400")
nt.links.new(cd.outputs["View Distance"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], em.inputs["Color"]); nt.links.new(em.outputs[0], mo.inputs["Surface"])
SC.view_layers[0].material_override = mm
for o in [o for o in SC.objects if o.type == "LIGHT" or o.name == "lake"]:
    o.hide_render = True
SC.world = None; SC.render.film_transparent = True
cy_.samples = 4; cy_.use_denoising = False; SC.view_settings.view_transform = "Standard"; SC.view_settings.look = "None"; SC.view_settings.exposure = 0.0
SC.render.filepath = os.path.splitext(OUT)[0] + "_mist.png"
bpy.ops.render.render(write_still=True); tick("mist")
print("MIST", SC.render.filepath)
