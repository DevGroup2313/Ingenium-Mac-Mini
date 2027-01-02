"""fabrica_layers.py OUT_DIR [SIZE] : Fabrica's loom, hand press and tower of floors, rendered in layers for the app (Ingenium 9.18).

The owner's words (1 January 2027): "I approve of all the previews for Fabrica's 3D instruments, I want you to build the loom, the hand
press, and the tower of floors into the app in addition to the Fabrica tree." And (the same day): "I want all of the 3D instruments to be
interactive and clickable everywhere and animated and responsive to clicks and hovers."

Each instrument is built exactly as in the previews she approved (ing_fabrica.py: the same parts, camera, light and render), in the metal
of ING_METAL (the one gold when it is "gold", silver when it is unset), by Day and by Night, at SIZE pixels (1600 by default, so that the
card stays crisp on a screen of two pixels to the point; each picture is cut to what it holds). In OUT_DIR/<name>_<look>/:

  the loom and the tower
    base.png    the instrument without its moving part (the loom's shuttle, the tower's newest floor), not even its shadow, and without
                the line that holds it (the thread, the cable), whose light and shadow stay
    shade.png   the same ground with the moving part casting its shadow (unseen itself), around it: the page takes the shadow from the
                two pictures, so that the shadow goes with the part
    <part>.png  the moving part alone, cut where anything stands in front of it
    line.png    the thread or the cable alone, for its colour and width (the page draws it, since it lengthens and shortens)
  the press
    base.png    the press without its screw, platen, hub, bar and balls (their shadows kept, so that at rest it is the approved picture)
    screw.png   the screw, its thread and the platen alone, lit without the head above them (they only go down; the head is laid over)
    screw_hs.png  the same, with the head's shadow on them: the page takes the head's shadow, which stays where the head is
    head.png    the head alone, laid over the screw
    bar0.png .. bar15.png  the hub, bar and balls at sixteen steps of one pull, toward the person as a pressman pulls it, by 75 degrees
                in all, the platen going down by 0.16 with them; the steps are closer together at the two ends, where the pull is slow
  meta.json     where each picture lies in the whole one (x0, y0, x1, y1 in pixels), and the points the page draws from

The silver is polished and deeper (FAB_SILVER=rich, the default), at her word of the silver previews (1 January 2027): "I approve the
gold previews of the Fabrica page's 3D instruments but the silver ones look too pale and faded, please fix that". It is the recipe she
approved for Vesta's hourglass for the same words ("it looks too pale and faded in silver"; lands/vesta/hourglass_real.py,
HGSILVER=rich HGSK=0.78 HGSR=0.10 HGCARDS=1.4): every silver a shade deeper and sharper, and dark cards round the instrument, seen in the
metal and never by the camera, casting no shadow, so that every part shows a dark band beside its bright edge. The gold is untouched.
FAB_SILVER=plain gives the silver of the first previews.

The press's screw is made 0.12 longer at its top, inside the head, so that it never leaves the head when the platen goes down: at rest the
head hides it, as in the approved picture.

    ING_METAL=gold ING_THREADS=3 blender -b -P fabrica_layers.py -- OUT_DIR [1600]"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import ing_common as I
import ing_fabrica as F
C = I.C
ARGS = sys.argv[sys.argv.index("--") + 1:]
OUT = ARGS[0]; SIZE = int(ARGS[1]) if len(ARGS) > 1 else 1600
SAMPLES = int(os.environ.get("ING_SAMPLES", "128"))
LAYER = {"loom": ["shuttle"], "tower": ["newfloor"]}
LINE = {"loom": ["thread"], "tower": ["cable"]}
SLIDE = ["screw", "screwx", "thread", "platen"]; TURN = ["hub", "bar", "ball0", "ball1"]; HEAD = ["head", "headb"]
NBAR, ANGLE, DROP = 16, 75.0, 0.16
SHUTTLE_RUN, FLOOR_DOWN = 1.1, 0.3

RICH = os.environ.get("FAB_SILVER", "rich") == "rich"
RICH_K, RICH_R, RICH_CARDS = (float(os.environ.get(k, d)) for k, d in (("FAB_SK", "0.78"), ("FAB_SR", "0.10"), ("FAB_CARDS", "1.4")))
def rich_silver(s):
    """the silver polished and deeper (the hourglass's recipe, above); called after the parts are listed, so that no pass shows a card"""
    for mat in bpy.data.materials:
        if mat.name.startswith("silver") and mat.node_tree:
            for nd in mat.node_tree.nodes:
                if nd.type == "BSDF_PRINCIPLED":
                    c = nd.inputs["Base Color"].default_value
                    nd.inputs["Base Color"].default_value = (c[0] * RICH_K, c[1] * RICH_K, c[2] * RICH_K * 1.01, 1.0)
                    nd.inputs["Roughness"].default_value = RICH_R
    if RICH_CARDS <= 0: return
    dark = bpy.data.materials.new("fab_card"); dark.use_nodes = True; dn = dark.node_tree.nodes; dn.clear()
    do = dn.new("ShaderNodeOutputMaterial"); de = dn.new("ShaderNodeEmission")
    de.inputs["Color"].default_value = (0.012, 0.011, 0.016, 1); de.inputs["Strength"].default_value = 1.0
    dark.node_tree.links.new(de.outputs[0], do.inputs["Surface"])
    K = RICH_CARDS
    for name, loc, rot, w, h in (("card_l", (-2.6, 1.4, 1.0), (math.radians(90), 0, math.radians(-62)), 1.1 * K, 2.2),
                                 ("card_r", (2.8, 0.9, 1.0), (math.radians(90), 0, math.radians(70)), 1.1 * K, 2.2),
                                 ("card_top", (0.0, 0.6, 4.2), (0, 0, 0), 1.6 * K, 0.9)):
        me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1.0); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(name, me); s.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = (w, h, 1.0)
        o.data.materials.append(dark); o.visible_camera = False; o.visible_shadow = False
    bpy.context.view_layer.update()

def px(s, cam, p):
    v = world_to_camera_view(s, cam, Vector(p)); return [round(v.x * SIZE, 2), round((1.0 - v.y) * SIZE, 2)]
def rad(s, cam, p, r):   # the size in pixels of a length r at p, across the picture
    a, b = px(s, cam, p), px(s, cam, (p[0] + r, p[1], p[2])); return round(math.hypot(b[0] - a[0], b[1] - a[1]), 2)
def bbox(s, cam, obs):
    dg = bpy.context.evaluated_depsgraph_get(); xs, ys = [], []
    for o in obs:
        e = o.evaluated_get(dg); m = e.to_mesh()
        for v in m.vertices:
            q = px(s, cam, e.matrix_world @ v.co); xs.append(q[0]); ys.append(q[1])
        e.to_mesh_clear()
    return [min(xs), min(ys), max(xs), max(ys)]
def union(bs): return [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]
def crop_of(b, pad):
    return [max(0, int(math.floor(b[0])) - pad), max(0, int(math.floor(b[1])) - pad), min(SIZE, int(math.ceil(b[2])) + pad), min(SIZE, int(math.ceil(b[3])) + pad)]
def shoot(s, path, look, cr):
    L, T, R, B = cr   # (half a pixel in, so that Blender's whole pixels are exactly these)
    os.environ["ING_BORDER"] = "%r,%r,%r,%r" % ((L + 0.5) / SIZE, (SIZE - B + 0.5) / SIZE, (R + 0.5) / SIZE, (SIZE - T + 0.5) / SIZE)
    I.render(s, path, look, SIZE, SAMPLES); os.environ.pop("ING_BORDER", None)
ALL = []
def set_pass(keep=None, hide=(), camoff=(), noglossy=()):
    """keep: None for the picture as it is; else the names seen alone, every other part a holdout (a hole where it stands in front)"""
    for o in ALL:
        n = o.name
        o.hide_render = n in hide; o.visible_camera = n not in camoff; o.visible_glossy = n not in noglossy
        o.visible_shadow = True; o.is_holdout = keep is not None and n not in keep

def one(name, look):
    global ALL
    C.reset(); I._F.clear(); s = bpy.context.scene; F.B[name](s, look)
    I.lights(s, look)
    cam = C.camera(s, **dict(dist=7.0, el=12.0, az=-16.0, lens=80)); C.fit(s, cam, 1.08)   # (ing_fabrica.py's camera, as approved)
    if name == "press":
        C.cyl("screwx", 0.08, 0.12, I.steel(look), loc=(0, 0.1, 1.36), verts=48)
    bpy.context.view_layer.update()
    ALL = [o for o in s.objects if o.type in ("MESH", "CURVE", "FONT") and not o.hide_render]
    ob = {o.name: o for o in ALL}
    if not I.GOLD and RICH: rich_silver(s)
    d = os.path.join(OUT, "%s_%s" % (name, look)); os.makedirs(d, exist_ok=True)
    meta = {"size": SIZE, "name": name, "look": look, "metal": "gold" if I.GOLD else ("silver" if RICH else "silver plain"), "pics": {}}
    def pic(tag, cr, **kw):
        set_pass(**kw); shoot(s, os.path.join(d, tag + ".png"), look, cr); meta["pics"][tag] = cr
    whole = bbox(s, cam, ALL)
    if name in ("loom", "tower"):
        mv, ln = LAYER[name], LINE[name]
        pic("base", crop_of(whole, 24), hide=mv, camoff=ln)   # (the thread glows: its light on the cloth stays, as approved)
        bm = bbox(s, cam, [ob[n] for n in mv])
        pic("shade", crop_of(bm, int(0.06 * SIZE)), camoff=mv + ln, noglossy=mv)
        pic(mv[0], crop_of(bm, 14), keep=mv, hide=ln)
        pic("line", crop_of(bbox(s, cam, [ob[n] for n in ln]), 8), keep=ln, hide=mv)
        c = ob[mv[0]].location.copy()
        if name == "loom":   # the shuttle runs to the far side of the warp and back; its thread runs from the cloth to its near tip
            meta["at"] = px(s, cam, tuple(c)); meta["to"] = px(s, cam, (c.x - SHUTTLE_RUN, c.y, c.z))
            tip = (c.x - 0.22, c.y, c.z); meta["tip"] = px(s, cam, tip); meta["tip_to"] = px(s, cam, (tip[0] - SHUTTLE_RUN, tip[1], tip[2]))
            fell = (0.85 - 0.75, 0.0, 0.95); meta["fell"] = px(s, cam, fell); meta["line_w"] = rad(s, cam, fell, 0.012)
            Wd = 1.7 - 0.24; z8 = 0.58 + 8 * 0.045   # the newest row of the band, at the cloth's edge
            meta["row"] = [px(s, cam, (-Wd / 2, -0.01, z8)), px(s, cam, (Wd / 2, -0.01, z8)), rad(s, cam, (0, -0.01, z8), 0.018)]
            meta["star"] = px(s, cam, (0, -0.1, 0.5)) + [rad(s, cam, (0, -0.1, 0.5), 0.085)]
        else:   # the newest floor is let down on its cable and drawn up again; each floor's stone lights in turn
            meta["at"] = px(s, cam, tuple(c)); meta["to"] = px(s, cam, (c.x, c.y, c.z - FLOOR_DOWN))
            jz = ob["jib"].location.z - 0.02; top = (0.66, 0.0, jz)
            meta["hook"] = px(s, cam, top); meta["end"] = px(s, cam, (0.66, 0.0, c.z + 0.06)); meta["end_to"] = px(s, cam, (0.66, 0.0, c.z + 0.06 - FLOOR_DOWN))
            meta["line_w"] = rad(s, cam, top, 0.008)
            meta["lamps"] = [px(s, cam, tuple(ob["lt%d" % k].location)) + [rad(s, cam, tuple(ob["lt%d" % k].location), 0.026)] for k in range(6)]
            meta["star"] = px(s, cam, (0, -0.6, 0.1)) + [rad(s, cam, (0, -0.6, 0.1), 0.085)]
        meta["whole"] = whole
    else:
        sl, tn, hd = SLIDE, TURN, HEAD
        piv = bpy.data.objects.new("pivot", None); s.collection.objects.link(piv); piv.location = (0, 0.1, 0); bpy.context.view_layer.update()
        for n in tn:
            o = ob[n]; mw = o.matrix_world.copy(); o.parent = piv; o.matrix_parent_inverse = piv.matrix_world.inverted(); o.matrix_world = mw
        rest = {n: ob[n].location.copy() for n in sl}
        def step(e):   # e from 0 (at rest) to 1 (the bottom of the pull)
            piv.rotation_euler = (0, 0, math.radians(-ANGLE * e)); piv.location = (0, 0.1, -DROP * e)
            for n in sl: ob[n].location = rest[n] - Vector((0, 0, DROP * e))
            bpy.context.view_layer.update()
        E = [(lambda u: u * u * (3 - 2 * u))(k / (NBAR - 1.0)) for k in range(NBAR)]
        bars = []
        for e in E: step(e); bars.append(bbox(s, cam, [ob[n] for n in tn]))
        step(0.0)
        pic("base", crop_of(whole, 24), camoff=sl + tn)
        bs = bbox(s, cam, [ob[n] for n in sl])
        pic("screw", crop_of(bs, 12), keep=sl, hide=hd, camoff=tn)
        pic("screw_hs", crop_of(bs, 12), keep=sl, camoff=tn + hd)
        pic("head", crop_of(bbox(s, cam, [ob[n] for n in hd]), 8), keep=hd)
        cr = crop_of(union(bars), 12)
        for k, e in enumerate(E):
            step(e); pic("bar%d" % k, cr, keep=tn)
        step(0.0)
        meta["steps"] = [round(e, 5) for e in E]; meta["angle"] = ANGLE; meta["drop"] = DROP
        p0 = (0, 0.1, 0.62); meta["at"] = px(s, cam, p0); meta["to"] = px(s, cam, (p0[0], p0[1], p0[2] - DROP))
        meta["hub_top"] = px(s, cam, (0, 0.1, 0.9))
        meta["star"] = px(s, cam, (0, 0.05, 0.153)) + [rad(s, cam, (0, 0.05, 0.153), 0.17)]
        meta["whole"] = union([whole] + bars)
    json.dump(meta, open(os.path.join(d, "meta.json"), "w"), indent=1)
    print("fabrica_layers:", name, look, meta["metal"], json.dumps(meta["pics"]))

for name in os.environ.get("FAB_ONLY", "loom,press,tower").split(","):
    for look in os.environ.get("FAB_LOOKS", "day,night").split(","):
        one(name, look)
