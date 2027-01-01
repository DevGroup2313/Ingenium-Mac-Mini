"""ing_matcap.py OUT [SIZE] : the instruments' own gold, as a sphere seen by their own eye in their own light (31 December 2026).

Her words of Vocatio's compass (31 December 2026), after three golds painted for it: "The gold is too harsh and intense again, it looks very
fake. I want the compass to looks refined, realistic and lifelike and match the other 3D instruments of the app." The other instruments are
rendered in Blender (this folder: ing_common.py's gold, the richer gold she approved for Lector, its satin grain, its studio and lights);
the compass is painted in the page, point by point. So a sphere in that very gold is rendered here, by Day and by Night, from the eye the
dial instruments are seen from (ing_turret.py: 14 degrees up, 14 to the left), and the compass reads each of its polished points from it by
the way that point faces (modules/r290.js, vcSilver): its gold is theirs.
    blender -b -P ing_matcap.py -- OUT [SIZE]     (writes OUT/matcap_gold_day.png and OUT/matcap_gold_night.png)
    ING_METAL= blender -b -P ing_matcap.py -- OUT [SIZE]     (9.18: the silver, OUT/matcap_silver_day.png and _night.png, for the Silver
    choice: every instrument of the app in silver, the compass, Fabrica's tree and Custodia's dial with them)"""
import math, os, sys
os.environ.setdefault("ING_METAL", "gold")
os.environ.setdefault("ING_GRAIN", "0")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import ing_common as I
C = I.C
out = sys.argv[sys.argv.index("--") + 1]; rest = sys.argv[sys.argv.index("--") + 2:]
size = int(rest[0]) if rest else 256
os.makedirs(out, exist_ok=True)
for look in ("day", "night"):
    C.reset(); s = bpy.context.scene
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=1.0, location=(0, 0, 0))
    ob = bpy.context.active_object; bpy.ops.object.shade_smooth(); ob.data.materials.append(I.silver(look, True))
    # the same gold, its brushed grain and its stretched highlight left out (ING_GRAIN=0, Anisotropic 0): on the compass they would
    # print as rings, since every point facing one way reads one place of the sphere; the compass keeps its own fine grain
    for n in ob.data.materials[0].node_tree.nodes:
        if n.type == "BSDF_PRINCIPLED" and "Anisotropic" in n.inputs:
            n.inputs["Anisotropic"].default_value = float(os.environ.get("MATCAP_ANISO", "0"))
    I.lights(s, look)
    # seen straight on and flat (orthographic), the sphere filling the frame: each pixel is one way of facing
    cam = C.camera(s, dist=7.0, el=14.0, az=-14.0, lens=80, ortho=2.0)
    I.render(s, os.path.join(out, "matcap_%s_%s.png" % ("gold" if I.GOLD else "silver", look)), look, size, int(os.environ.get("ING_SAMPLES", "96")))
    print("MATCAP", look)
