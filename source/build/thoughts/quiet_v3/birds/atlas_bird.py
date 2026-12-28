"""The Quiet Screen's birds, drawn from a real 3D bird (4.4). For each way the eye can see a bird in flight (its bearing round the
bird, az, from its beak toward its right wing, and how far below it the eye is, el), this renders the bird's wing beat (NB frames
along one beat, each blurred over half its step, as a camera would) and its glide; each picture is kept as what the screen needs
to light the bird itself by any light of the day: its own colours (with how much of the sky reaches each part), which way each
part faces, and how much of each pixel the bird covers. The screen lights them (quiet_screen.html, birdCell).
Usage: blender -b <bird.blend> --factory-startup -P atlas_bird.py -- <out_dir> <texture.png> <cell_w> <cell_h> <samples> <spec.json>
spec.json: {"action": ..., "glide": ..., "cycle": frames, "top": frame, "anchor": [x,y,z], "half_span": units, "forward": "-x",
            "az": [...], "el": [...], "nb": 12, "threads": n}"""
import bpy, math, os, sys, json, time
import numpy as np
from mathutils import Vector, Matrix
import OpenImageIO as oiio

A = sys.argv[sys.argv.index("--") + 1:]
OUT, TEX, CW, CH, SAMPLES = A[0], A[1], int(A[2]), int(A[3]), int(A[4])
SPEC = json.load(open(A[5]))
os.makedirs(OUT, exist_ok=True)
T0 = time.time()
def tick(s): print("[%6.1fs] %s" % (time.time() - T0, s), flush=True)

sc = bpy.context.scene
for o in list(bpy.data.objects):
    if o.type in ("CAMERA", "LIGHT"): bpy.data.objects.remove(o, do_unlink=True)
for im in bpy.data.images:
    if im.source == 'FILE' and not os.path.exists(bpy.path.abspath(im.filepath)): im.filepath = TEX; im.reload()
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
body = next(o for o in bpy.data.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers))
if arm.animation_data is None: arm.animation_data_create()
for t in arm.animation_data.nla_tracks: t.mute = True
def use(name):
    ad = arm.animation_data; ac = bpy.data.actions[name]; ad.action = ac
    if ac.slots: ad.action_slot = ac.slots[0]
    for p in arm.pose.bones:
        if not any(fc.data_path.startswith('pose.bones["%s"]' % p.name) for fc in ac.fcurves):
            p.location = (0, 0, 0); p.rotation_quaternion = (1, 0, 0, 0); p.rotation_euler = (0, 0, 0); p.scale = (1, 1, 1)

# a gentler beat (spec "amp"): each key of the beat brought toward the glide's pose by the same share, so the beat keeps its timing
# and its shape, only smaller (the file's beat is a strong one, as for a climb; a gull crossing the sky beats less deeply)
def gentler(name, glide, k):
    src, g = bpy.data.actions[name], bpy.data.actions[glide]
    if abs(k - 1.0) < 1e-6: return name
    new = src.copy(); new.name = name + "_amp"
    gv = {(fc.data_path, fc.array_index): fc.evaluate(float(SPEC.get("glide_frame", 1))) for fc in g.fcurves}
    for fc in new.fcurves:
        dp = fc.data_path; base = gv.get((dp, fc.array_index))
        if base is None: base = 1.0 if (dp.endswith("rotation_quaternion") and fc.array_index == 0) or dp.endswith("scale") else 0.0
        for kp in fc.keyframe_points:
            kp.co[1] = base + k * (kp.co[1] - base)
            kp.handle_left[1] = base + k * (kp.handle_left[1] - base); kp.handle_right[1] = base + k * (kp.handle_right[1] - base)
    return new.name
SPEC["action"] = gentler(SPEC["action"], SPEC["glide"], float(SPEC.get("amp", 1.0)))

# the bird's own axes: forward, up, and its right (forward x up)
FWD = {"-x": Vector((-1, 0, 0)), "+x": Vector((1, 0, 0)), "-y": Vector((0, -1, 0)), "+y": Vector((0, 1, 0))}[SPEC["forward"]]
UP = Vector((0, 0, 1)); RIGHT = FWD.cross(UP)
P0 = Vector(SPEC["anchor"])
def view_axes(az, el):
    a, e = math.radians(az), math.radians(el)
    c = ((FWD * math.cos(a) + RIGHT * math.sin(a)) * math.cos(e) + UP * math.sin(e)).normalized()
    y = (UP - UP.dot(c) * c).normalized(); x = y.cross(c)
    return x, y, c

# the light: an even white sky all round, so that each part's colour comes with only how much of the sky reaches it
w = bpy.data.worlds.new("even"); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Color"].default_value = (1, 1, 1, 1); bg.inputs["Strength"].default_value = 1.0
nt.links.new(bg.outputs[0], nt.nodes.new("ShaderNodeOutputWorld").inputs[0])
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = False
sc.cycles.use_adaptive_sampling = False
sc.render.threads_mode = 'FIXED'; sc.render.threads = int(SPEC.get("threads", 2))
sc.render.film_transparent = True; sc.render.resolution_x = CW; sc.render.resolution_y = CH; sc.render.resolution_percentage = 100
sc.render.filter_size = 1.2
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
vl = sc.view_layers[0]
vl.use_pass_diffuse_color = True; vl.use_pass_diffuse_direct = True; vl.use_pass_diffuse_indirect = True; vl.use_pass_normal = True
sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth = '32'; sc.render.image_settings.exr_codec = 'ZIP'
sc.render.use_motion_blur = True; sc.render.motion_blur_position = 'CENTER'
sc.render.motion_blur_shutter = 0.5 * SPEC["cycle"] / SPEC["nb"]
body.cycles.use_motion_blur = True; body.cycles.use_deform_motion = True; body.cycles.motion_steps = 2

dg = bpy.context.evaluated_depsgraph_get()
def verts():
    ev = body.evaluated_get(dg); me = ev.to_mesh(); n = len(me.vertices)
    co = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", co); co = co.reshape(n, 3)
    M = np.array(ev.matrix_world); co = co @ M[:3, :3].T + M[:3, 3]; ev.to_mesh_clear(); return co
NB, CYC, TOP = SPEC["nb"], float(SPEC["cycle"]), float(SPEC["top"])
FR = [TOP + k * CYC / NB for k in range(NB)]
def at_frame(f):
    f = f % CYC; sc.frame_set(int(math.floor(f)), subframe=f - math.floor(f)); dg.update()

# how much room the bird needs: every frame, every view, measured on its moving shape
VIEWS = [(az, el) for el in SPEC["el"] for az in SPEC["az"]]
need_x = need_y = 0.0
shapes = []
use(SPEC["action"])
for f in FR: at_frame(f); shapes.append(verts())
use(SPEC["glide"]); sc.frame_set(int(SPEC.get("glide_frame", 1))); dg.update(); shapes.append(verts())
for az, el in VIEWS:
    x, y, c = view_axes(az, el); X = np.array(x); Y = np.array(y)
    for v in shapes:
        d = v - np.array(P0); need_x = max(need_x, float(np.abs(d @ X).max())); need_y = max(need_y, float(np.abs(d @ Y).max()))
need_x *= 1.06; need_y *= 1.06
OS = max(2 * need_x, 2 * need_y * CW / CH)
tick("room: half width %.2f, half height %.2f units; the cell is %.2f units across" % (need_x, need_y, OS))
if os.environ.get("MEASURE"):
    for az, el in VIEWS:
        x, y, c = view_axes(az, el); X = np.array(x); Y = np.array(y); hx = hy = 0
        for v in shapes:
            d = v - np.array(P0); hx = max(hx, float(np.abs(d @ X).max())); hy = max(hy, float(np.abs(d @ Y).max()))
        print("VIEW", az, el, "half width %.2f half height %.2f" % (hx, hy))
    sys.exit(0)

cd = bpy.data.cameras.new("c"); cd.type = 'ORTHO'; cd.ortho_scale = OS; cd.clip_start = 1.0; cd.clip_end = 100.0
cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam

NV, NF = len(VIEWS), NB + 1
ALB = np.zeros((NV * CH, NF * CW, 4), np.float32)     # straight colour (linear), coverage
NRM = np.zeros((NV * CH, NF * CW, 3), np.float32)     # the way each part faces, seen from the camera (x right, y up, z to her); sky
def read(path):
    inp = oiio.ImageInput.open(path); spec = inp.spec(); names = list(spec.channelnames)
    px = np.array(inp.read_image(0, 0, 0, spec.nchannels, oiio.FLOAT)).reshape(spec.height, spec.width, spec.nchannels); inp.close()
    def ch(pfx, comps): return np.stack([px[..., names.index(n)] for n in (pfx + c for c in comps)], -1) if all((pfx + c) in names for c in comps) else None
    out = {}
    for key, comps in (("Combined", "RGBA"), ("DiffCol", "RGB"), ("DiffDir", "RGB"), ("DiffInd", "RGB"), ("Normal", "XYZ")):
        for pfx in ("ViewLayer.%s." % key, "%s." % key):
            v = ch(pfx, comps)
            if v is not None: out[key] = v; break
    return out
cells = 0
for vi, (az, el) in enumerate(VIEWS):
    x, y, c = view_axes(az, el)
    R = Matrix((x, y, c)).transposed(); cam.matrix_world = Matrix.Translation(P0 + c * 40.0) @ R.to_4x4()
    for fi in range(NF):
        if fi < NB: use(SPEC["action"]); at_frame(FR[fi]); sc.render.use_motion_blur = True
        else: use(SPEC["glide"]); sc.frame_set(int(SPEC.get("glide_frame", 1))); sc.render.use_motion_blur = False
        p = os.path.join(OUT, "cell.exr"); sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        P = read(p); a = P["Combined"][..., 3]; on = a > 1e-4; ai = np.where(on, 1.0 / np.maximum(a, 1e-4), 0)[..., None]
        alb = P["DiffCol"] * ai
        # Cycles keeps the light apart from the colour (diffuse = (direct + indirect) x colour), each pass weighted by coverage
        irr = (P["DiffDir"] + P["DiffInd"]).mean(-1) * ai[..., 0]
        n = P["Normal"] * ai; n = n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6)
        nc = np.stack([n @ np.array(x), n @ np.array(y), n @ np.array(c)], -1)
        r0, c0 = vi * CH, fi * CW
        ALB[r0:r0 + CH, c0:c0 + CW, :3] = alb; ALB[r0:r0 + CH, c0:c0 + CW, 3] = a        # OpenImageIO gives rows from the top
        NRM[r0:r0 + CH, c0:c0 + CW, 0] = nc[..., 0]; NRM[r0:r0 + CH, c0:c0 + CW, 1] = nc[..., 1]
        NRM[r0:r0 + CH, c0:c0 + CW, 2] = np.clip(np.where(on, irr, 0), 0, 3.0)
        cells += 1
    tick("view az %d el %d done (%d cells)" % (az, el, cells))
np.save(os.path.join(OUT, "alb.npy"), ALB); np.save(os.path.join(OUT, "nrm.npy"), NRM)
meta = {"cw": CW, "ch": CH, "units": OS, "half_span": SPEC["half_span"], "az": SPEC["az"], "el": SPEC["el"], "nb": NB,
        "frames": NF, "cycle": CYC, "top": TOP, "anchor": list(P0)}
json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=1)
tick("done")
