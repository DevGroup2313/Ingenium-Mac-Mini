"""arch_variants.py VARIANT OUT : the elven valley's own scene (land_hidden.py, as released), rendered again only in two windows of the band (the
two great arcades, with the rock below them), with the tall lower arches of its two great galleries in one of three versions (1 January 2027).
By Night; by Day with LAND_DAY=1. Needs LAND_ASSETS (the scans).

The owner's words (1 January 2027): through the tall arches, "windows filled with rocks ... there are literal walls featuring rocks showing
lighting which makes absolutely no sense"; of three attempts drawn apart from the valley, the last: "the windows look fake and foreign to the
buildings"; asked which of three versions she wanted: "I can't visualise it, I need to see it." So each version is built of the valley's own
pieces (elven_kit's walls, lancets and lamps, the galleries' own stone), in the valley's own scene and light:

  rock     the arches as the valley was designed, open to the rock, but the lamps that lit the rock under them gone (they were set there to
           glow behind water that once fell under the arches; the water was taken out, the lamps stayed, lighting bare rock)
  shade    a roofed room behind the tall arches, as behind the small arches over them: raised over the rock on a solid base of the gallery's
           own stone (so no rock stands in the room), its stone wall a little way back with a tall lancet in each bay (a few lit by Night),
           and porch lamps as the small arches have (they light the room's floor and wall, never rock)
  refined  the arches as they are in the apps, fixed: the lamps under them gone, and the scanned rock behind them rising to the gallery's floor,
           so the bare face of the ledge (flat as a wall, with low rocks set against it) no longer shows
  walled   each tall arch closed with the gallery's own stone, its face on the columns' own line: the arches stay as relief, nothing shows
           through, and no rock stands before it

In every version the rest of the scene is the released one: the additions take nothing from the scene's random numbers, so every tree, house
and rock elsewhere stands where it stood. Only the two great galleries are touched (the high gallery over the left ledge is not)."""
import math
import os
import sys

HERE = '/home/user/Carpe-Diem-Gift/source/quiet_screen_v3/blender'
sys.path.insert(0, HERE)
VAR, OUT = sys.argv[1], sys.argv[2]
assert VAR in ('rock', 'shade', 'walled', 'refined'), VAR
import elven_kit as E
import land_real as LR

NS = {}
GALS = []                                  # the two great galleries as built: (points, floor, foot, inward sides)
orig_gallery = E.gallery
LIT = {0: (1, 4, 8), 1: (2, 5)}             # which bays' lancets are lit by Night (left gallery, right gallery)
count = [0]


def gallery(H, pts, zf, foot, h=4.6, depth=4.2, bid=None, stone=None, r=0.20, upper=True, inner=True, low_h=None):
    nrm = orig_gallery(H, pts, zf, foot, h, depth, bid, stone, r, upper, inner, low_h)
    if zf > 30.0:                            # the high gallery: as it was
        return nrm
    k = count[0]
    count[0] += 1
    GALS.append((list(pts), zf, foot, list(nrm)))
    if VAR in ('rock', 'refined'):
        return nrm
    B = H.B
    col = B.cur.get('col')
    bidv = 0.37 + 0.2 * k
    zu = zf - 0.4
    n = len(pts)
    for i in range(n - 1):
        p, q = pts[i], pts[i + 1]
        ln = math.hypot(q[0] - p[0], q[1] - p[1])
        yaw = math.atan2(q[1] - p[1], q[0] - p[0])
        c, s = math.cos(yaw), math.sin(yaw)
        m = ((nrm[i][0] + nrm[i + 1][0]) / 2.0, (nrm[i][1] + nrm[i + 1][1]) / 2.0)
        sg = 1.0 if (-s * m[0] + c * m[1]) > 0 else -1.0          # which way the frame's depth goes from the eye (inward: +1)
        zb = min(foot(p[0], p[1]), foot(q[0], q[1])) - 2.5
        at = E.At(p[0], p[1], zb, yaw)
        if VAR == 'walled':
            d0, d1 = (-0.05, 0.85) if sg > 0 else (-0.85, 0.05)        # its face on the columns' own line: no rock can stand before it
            E.slab(B, at, -0.02, ln + 0.02, d0, d1, 0.0, zu - zb, bidv, LR.STONE, col)
        else:
            din = 2.2                                              # the room's depth behind the columns (m)
            zr = 2.5 + (zu - zb - 2.5) * 0.30                      # the room's floor, over the rock: a solid base of the gallery's stone below it
            s0, s1 = (-0.05, din) if sg > 0 else (-din, 0.05)
            E.slab(B, at, -0.02, ln + 0.02, s0, s1, 0.0, zr, bidv, LR.STONE, col)        # the base, from the rock to the room's floor
            d0, d1 = (din, din + 0.6) if sg > 0 else (-din - 0.6, -din)
            E.slab(B, at, -0.02, ln + 0.02, d0, d1, 0.0, zu - zb, bidv, LR.STONE, col)   # the room's back wall
            wall = E.At(p[0] + (-s) * (din if sg > 0 else -din), p[1] + c * (din if sg > 0 else -din), zb + zr, yaw)
            lit = i in LIT.get(k, ())
            E.lancet(B, wall, ln / 2.0, 0.9, ln * 0.40, (zu - zb - zr) * 0.66, 1.1 if lit else 0.0, E.GOLD, 1, bidv, col)
            if i % 2 == 0:
                mx, my = p[0] + (q[0] - p[0]) * 0.5 + (-s) * sg * din * 0.5, p[1] + (q[1] - p[1]) * 0.5 + c * sg * din * 0.5
                NS['LA'].add(mx, my, zb + zr + (zu - zb - zr) * 0.45, 130.0, E.GOLD if i % 4 else E.CANDLE, bulb_r=0.10, bulb_e=14.0, soft=0.15)
    print('  arch_variants: gallery %d made %s (its depth runs %s from the eye)' % (k, VAR, 'away' if sg > 0 else 'towards'), flush=True)
    return nrm


E.gallery = gallery
orig_render_all = LR.render_all
cleared = [False]


def render_all(sc, out, *a, **kw):
    """before the first render: each loose rock (rock_*) that stands before the new wall, or in the new room, is left out. Found by looking
    from the eye through every bay of the two great galleries, at the new wall's face (walled) or the room's back wall (shade)"""
    if VAR in ('shade', 'walled') and not cleared[0]:
        cleared[0] = True
        import bpy
        from mathutils import Vector
        eye = Vector((0.0, 0.0, NS['L'].CAM_H))
        hid, other = set(), {}
        back = -0.05 if VAR == 'walled' else 2.2
        for rd in range(3):
            bpy.context.view_layer.update()
            dg = bpy.context.evaluated_depsgraph_get()
            for pts, zf, foot, nrm in GALS:
                zu = zf - 0.4
                for i in range(len(pts) - 1):
                    p, q = pts[i], pts[i + 1]
                    m = ((nrm[i][0] + nrm[i + 1][0]) / 2.0, (nrm[i][1] + nrm[i + 1][1]) / 2.0)
                    zb = min(foot(p[0], p[1]), foot(q[0], q[1])) - 2.5
                    for fa in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92):
                        for j in range(30):
                            z = zb + 1.0 + (zu - zb - 1.2) * j / 29.0
                            x = p[0] + (q[0] - p[0]) * fa + m[0] * back
                            y = p[1] + (q[1] - p[1]) * fa + m[1] * back
                            d = Vector((x, y, z)) - eye
                            dist = d.length
                            d.normalize()
                            ok, loc, nr, idx, ob, mx = sc.ray_cast(dg, eye, d, distance=dist - 0.12)
                            if ok and ob is not None:
                                if ob.name.startswith('rock_'):
                                    if ob.name not in hid:
                                        ob.hide_render = True
                                        ob.hide_viewport = True
                                        hid.add(ob.name)
                                elif ob.name not in ('halls',):
                                    other[ob.name] = other.get(ob.name, 0) + 1
        print('  arch_variants: loose rocks left out before the arches: %d %s; other things met there: %s' % (len(hid), sorted(hid)[:12], other), flush=True)
    return orig_render_all(sc, out, *a, **kw)


LR.render_all = render_all
src = open(os.path.join(HERE, 'land_hidden.py'), encoding='utf-8').read()
a = "for (x, y, z) in UNDER:\n"
assert src.count(a) == 1
src = src.replace(a, "for (x, y, z) in []:                       # arch_variants: no lamp under the arches (they lit bare rock)\n")
if VAR == 'refined':
    # behind the galleries' arches the scanned rock stopped low (15.5 m on the left, 11.5 m on the right), so above it the bare face of the ledge
    # showed, flat as a wall; the rock now rises to just under each gallery's floor, one natural face of rock behind the columns
    a2 = "            z1 = min(z1, 15.5 if p[0] < 0 else 11.5)\n"
    assert src.count(a2) == 1
    src = src.replace(a2, "            z1 = min(z1, 24.6 if p[0] < 0 else 19.0)          # arch_variants refined: the rock up to the galleries' floors\n")
os.environ.setdefault('LAND_WINDOWS', 'left:-26.0,-12.2,-0.6,6.6;right:9.3,19.1,-0.6,5.6')
sys.argv = [os.path.join(HERE, 'land_hidden.py'), OUT, os.environ.get('ARCH_MODE', 'final')]
NS.update(__name__='__main__', __file__=os.path.join(HERE, 'land_hidden.py'))
exec(compile(src, os.path.join(HERE, 'land_hidden.py'), 'exec'), NS)
