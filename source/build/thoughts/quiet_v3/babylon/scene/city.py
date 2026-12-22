"""The river walls with their gates, and the houses of the west bank, for the Babylon stills (bridge_scene.py).

What is known (babsrc/facts.md): "a fence of baked bricks runs along each bank"; "at the end of each road there was a gate in the
riverside fence, one gate for each alley; these gates also were of bronze, and these too opened on the river" (H 1.180); the city
"full of houses three and four stories high", its streets straight, "both the others and the cross-streets which lead to the river"
(H 1.180); the streets "cross at right angles, about 16 degrees west of north", houses of crude brick with no windows to the street
(K, Merkes). What is a reconstruction: the walls' height and thickness, their towers and stepped battlements, the gates' arches and
stairs, each house's plan, the plaster on the houses, the stair heads and reed shades on the roofs.

Everything goes through ctx: ctx.bm(mat) gives the bmesh that collects a material's parts; ctx.M the materials; ctx.R the random
numbers; ctx.near(x, y) True where a camera may come close (doors and small things only there)."""
import math
import bmesh
from mathutils import Vector

T_WALL = 8.0            # the river walls' thickness (reconstruction)
WALK = 4.5              # their walkway over the city's ground (reconstruction)
GRID = math.radians(16.0)   # the streets: 16 degrees west of north (K)


def rbox(bm, cx, cy, z0, w, d, h, ang=0.0, batter=0.0):
    """a box w (along its own x) by d by h from z0, turned by ang about the vertical; its sides leaning in by batter"""
    ca, sa = math.cos(ang), math.sin(ang)
    def P(x, y, z):
        return (cx + ca * x - sa * y, cy + sa * x + ca * y, z)
    bw, bd = w / 2, d / 2
    tw, td = max(0.02, bw - batter * h), max(0.02, bd - batter * h)
    vs = [bm.verts.new(P(*p)) for p in ((-bw, -bd, z0), (bw, -bd, z0), (bw, bd, z0), (-bw, bd, z0),
                                        (-tw, -td, z0 + h), (tw, -td, z0 + h), (tw, td, z0 + h), (-tw, td, z0 + h))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([vs[i] for i in f])


def arch_block_x(bm, y0, y1, xc, w, z_sp, z_top, segs=14):
    """as arch_block, for a wall running along x (its thickness y0..y1): the opening w wide about xc"""
    r = w / 2.0
    prof = [(xc - r, z_sp)]
    for i in range(1, segs):
        a = math.pi - math.pi * i / segs
        prof.append((xc + r * math.cos(a), z_sp + r * math.sin(a)))
    prof.append((xc + r, z_sp))
    outline = prof + [(xc + r, z_top), (xc - r, z_top)]
    front = [bm.verts.new((x, y0, z)) for (x, z) in outline]
    back = [bm.verts.new((x, y1, z)) for (x, z) in outline]
    bm.faces.new(front); bm.faces.new(list(reversed(back)))
    n = len(outline)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], back[i], back[j], front[j]))


def arch_block(bm, x0, x1, yc, w, z_sp, z_top, segs=14):
    """a block through a wall (x0..x1 its thickness) with a round arch cut out of its underside: the opening w wide, springing at
    z_sp; the block's top at z_top. Its sides at yc -+ w/2 meet the wall's ends"""
    r = w / 2.0
    prof = [(yc - r, z_sp)]
    for i in range(1, segs):
        a = math.pi - math.pi * i / segs
        prof.append((yc + r * math.cos(a), z_sp + r * math.sin(a)))
    prof.append((yc + r, z_sp))
    outline = prof + [(yc + r, z_top), (yc - r, z_top)]          # going round: the arch, then the top back
    front = [bm.verts.new((x0, y, z)) for (y, z) in outline]
    back = [bm.verts.new((x1, y, z)) for (y, z) in outline]
    bm.faces.new(front); bm.faces.new(list(reversed(back)))
    n = len(outline)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], back[i], back[j], front[j]))


def stepped_merlon(bm, x, y, z, ang, depth=1.0):
    """a stepped merlon (three steps, as Mesopotamian battlements are drawn: reconstruction)"""
    for (w, h, zz) in ((1.5, 0.70, 0.0), (1.05, 0.40, 0.70), (0.55, 0.36, 1.10)):
        rbox(bm, x, y, z + zz, depth, w, h, ang)


def river_wall(ctx, xf, s, y0, y1, ground, gates, bridge_gap, towers_every=19.0, tw=6.4, tp=2.0):
    """the wall along one bank: its river face at x = xf, its land on the side s (+1 east, -1 west); gates: the y of each gate (the
    end of a cross-street); bridge_gap: (ya, yb) left open for the bridge's gateway. Returns the walkway's height"""
    M, bm_b = ctx.M, ctx.bm(ctx.M['brick_ph'])
    top = ground + WALK
    xc = xf + s * T_WALL / 2.0
    GW = 3.4                                                    # a gate's opening
    cuts = sorted([(g - GW / 2, g + GW / 2) for g in gates] + [bridge_gap])
    ya = y0
    for (c0, c1) in cuts + [(y1, y1)]:
        if c0 > ya:
            rbox(bm_b, xc, (ya + c0) / 2, -3.0, T_WALL, c0 - ya, top + 3.0)
        ya = max(ya, c1)
    # towers: projecting into the river, rising over the walkway (reconstruction), not at the gates or the bridge
    tys = []
    y = y0 + towers_every / 2
    while y < y1:
        if all(abs(y - g) > 6.0 for g in gates) and not (bridge_gap[0] - 8 < y < bridge_gap[1] + 8):
            rbox(bm_b, xf - s * tp / 2 + s * (T_WALL - 0.6) / 2, y, -3.0, tp + T_WALL - 0.6, tw, top + 3.0 + 2.6, batter=0.0)
            tys.append(y)
            for k in (-1, 0, 1):
                stepped_merlon(bm_b, xf - s * (tp - 0.5), y + k * 2.1, top + 2.6, 0.0)
        y += towers_every
    # the battlements along the river edge of the walkway
    y = y0 + 1.2
    while y < y1:
        if all(abs(y - t) > tw / 2 + 0.6 for t in tys) and not (bridge_gap[0] - 0.5 < y < bridge_gap[1] + 0.5):
            stepped_merlon(bm_b, xf + s * 0.5, y, top, 0.0)
        y += 2.45
    # the gates: an arch at the river face over a stair that climbs through the wall to the street; bronze doors in the arch;
    # a landing before it at the water, steps down into the river
    bm_z = ctx.bm(M['bronze']); bm_p = ctx.bm(M['pier_ph'])
    for i, g in enumerate(gates):
        arch_block(bm_b, xf, xf + s * 2.6, g, GW, 0.55 + 3.1, top)
        arch_block(bm_b, xf + s * T_WALL, xf + s * (T_WALL - 1.8), g, GW, ground + 2.3, top)     # the arch on the street's side
        n = 15
        for k in range(n):
            xs = xf + s * (0.6 + (k + 0.5) * (T_WALL - 0.6) / n)
            zt = 0.55 + (ground - 0.55) * (k + 1) / n
            rbox(bm_p, xs, g, -3.0, (T_WALL - 0.6) / n + 0.02, GW, zt + 3.0)
        rbox(bm_p, xf + s * 0.3, g, -3.0, 0.62, GW, 3.55)        # the threshold under the doors
        # the landing and its steps into the water
        rbox(bm_p, xf - s * 1.3, g, -3.0, 2.6, GW + 2.4, 3.55)
        for k in range(3):
            rbox(bm_p, xf - s * (2.6 + 0.35 * (k + 0.5)), g, -3.0, 0.36, GW + 1.2, 3.55 - 0.2 * (k + 1))
        # the doors: two leaves of bronze; some gates shut, some open, their leaves swung in against the passage's sides
        lw, lh = GW / 2 - 0.04, 3.05
        shut = ctx.R.random() < 0.5
        if any(abs(g - yo) < 1.0 for yo in getattr(ctx, 'open_gates', ())):
            shut = False
        if shut:
            for sgn in (-1, 1):
                rbox(bm_z, xf + s * 0.7, g + sgn * (lw / 2 + 0.02), 0.58, 0.10, lw, lh)
        else:
            for sgn in (-1, 1):
                rbox(bm_z, xf + s * (0.75 + lw / 2), g + sgn * (GW / 2 - 0.08), 0.58, lw, 0.10, lh)
    return top


class Lot:
    def __init__(self, u0, u1, v0, v1):
        self.u0, self.u1, self.v0, self.v1 = u0, u1, v0, v1


def west_bank(ctx, ground, x_wall_land, y_min, y_max, x_min, cross_v, main_u):
    """the houses of the west bank on a grid turned 16 degrees west of north, its origin at the wall's land face at y = 0 (so the
    cross-street at v = 0 meets the bridge); cross_v: the v of each cross-street (they reach the river); main_u: the u of each
    street running north and south. Returns the gates' y (where the cross-streets meet the wall) and the courts' centres"""
    R, M = ctx.R, ctx.M
    ca, sa = math.cos(GRID), math.sin(GRID)
    ox, oy = x_wall_land, 0.0
    def W(u, v):
        return (ox + ca * u - sa * v, oy + sa * u + ca * v)
    gates = [ (sa * (sa * v / ca) + ca * v) for v in cross_v]     # y = 1.04 v where x = the wall's land face
    courts = []
    walls_m = (M['gypsum'], M['gypsum'], M['gypsum'], M['mudplaster'], M['mudplaster_lt'])
    n_h = 0
    for (va, vb) in zip(cross_v[:-1], cross_v[1:]):
        wa, wb = R.uniform(4.5, 7.5), R.uniform(4.5, 7.5)       # the streets' widths
        bv0, bv1 = va + wa / 2, vb - wb / 2
        for (ua, ub) in zip(main_u[:-1], main_u[1:]):
            bu0, bu1 = ua + R.uniform(2.5, 4.0), ub - R.uniform(2.5, 4.0)
            # the block: two rows of houses back to back, each fronting a street running north-south
            umid = (bu0 + bu1) / 2 + R.uniform(-3, 3)
            for (r0, r1) in ((bu0, umid), (umid, bu1)):
                v = bv0
                while v < bv1 - 4.0:
                    wv = min(R.uniform(8.0, 17.0), bv1 - v)
                    if bv1 - (v + wv) < 5.0:
                        wv = bv1 - v
                    du = r1 - r0
                    cu, cv = (r0 + r1) / 2, v + wv / 2
                    x, y = W(cu, cv)
                    hu, hv = (du - 0.15) / 2, (wv - 0.15) / 2
                    xmax = max(W(cu + a_ * hu, cv + b_ * hv)[0] for a_ in (-1, 1) for b_ in (-1, 1))
                    if xmax < x_wall_land - 8.0 and x > x_min and y_min < y < y_max:
                        vside = -1 if abs(v - bv0) < 1e-6 else (1 if abs(v + wv - bv1) < 1e-6 else 0)
                        house(ctx, x, y, du - 0.15, wv - 0.15, ground, GRID, walls_m[R.randrange(len(walls_m))], courts,
                              door_side=(-1 if r0 == bu0 else 1), vside=vside)
                        n_h += 1
                    elif y_min < y < y_max and x > x_min:
                        # the grid meets the river's street at a slant: the houses there are cut by the street's line, their
                        # fronts along it (as in any town whose grid meets an older line)
                        poly = [W(cu + a_ * hu, cv + b_ * hv) for (a_, b_) in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                        cp = clip_x(poly, x_wall_land - 8.0)
                        if len(cp) >= 3 and poly_area(cp) > 35.0:
                            house_poly(ctx, cp, ground, walls_m[R.randrange(len(walls_m))], x_wall_land - 8.0)
                            n_h += 1
                    v += wv
    return gates, courts, n_h


def clip_x(poly, xlim):
    """the part of a convex polygon with x <= xlim (Sutherland and Hodgman, one plane)"""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        pin, qin = p[0] <= xlim, q[0] <= xlim
        if pin:
            out.append(p)
        if pin != qin:
            t = (xlim - p[0]) / (q[0] - p[0])
            out.append((xlim, p[1] + t * (q[1] - p[1])))
    return out


def poly_area(poly):
    return 0.5 * abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly))))


def prism(bm, poly, z0, h):
    """a solid standing on a convex polygon (counter-clockwise or not)"""
    if sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly))) < 0:
        poly = list(reversed(poly))
    lo = [bm.verts.new((x, y, z0)) for (x, y) in poly]
    hi = [bm.verts.new((x, y, z0 + h)) for (x, y) in poly]
    bm.faces.new(list(reversed(lo))); bm.faces.new(hi)
    n = len(poly)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((lo[i], lo[j], hi[j], hi[i]))


def house_poly(ctx, poly, ground, mat, x_front):
    """a house cut by the street's line x = x_front: its walls, its parapet along every side, a door in its front"""
    R = ctx.R
    st = R.choices((2, 3, 4), (0.18, 0.47, 0.35))[0]
    h = st * 3.15 + R.uniform(-0.3, 0.3)
    prism(ctx.bm(mat), poly, ground, h)
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    t = 0.32; ph = R.uniform(0.7, 1.0)
    n = len(poly)
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 0.4:
            continue
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        ix, iy = cx - mx, cy - my; il = math.hypot(ix, iy) or 1.0
        rbox(ctx.bm(mat), mx + ix / il * t / 2, my + iy / il * t / 2, ground + h, L, t, ph, math.atan2(y1 - y0, x1 - x0))
    # the front on the street: a door and lintel if there is room
    fr = [p for p in poly if abs(p[0] - x_front) < 1e-6]
    if len(fr) == 2 and ctx.near(x_front, (fr[0][1] + fr[1][1]) / 2):
        ya, yb = sorted((fr[0][1], fr[1][1]))
        if yb - ya > 3.0:
            yd = R.uniform(ya + 1.2, yb - 1.2)
            rbox(ctx.bm(ctx.M['door']), x_front + 0.015, yd, ground, 0.06, 1.0, 1.95, 0.0)
            rbox(ctx.bm(ctx.M['wood']), x_front + 0.05, yd, ground + 1.95, 0.14, 1.5, 0.18, 0.0)
    if R.random() < 0.4:
        rbox(ctx.bm(mat), cx, cy, ground + h, 2.4, 2.6, 2.3, 0.0)


def house(ctx, x, y, du, dv, ground, ang, mat, courts, door_side=1, vside=0):
    """one house: rooms round a court (a reconstruction after the plans of Merkes), 2 to 4 storeys (H 1.180: 'three and four'), a
    parapet round its flat roof, a low door to its street, on some roofs a stair head and a reed shade"""
    R = ctx.R
    st = R.choices((2, 3, 4), (0.18, 0.47, 0.35))[0]
    h = st * 3.15 + R.uniform(-0.3, 0.3)
    bm = ctx.bm(mat)
    ca, sa = math.cos(ang), math.sin(ang)
    def W(u, v):
        return (x + ca * u - sa * v, y + sa * u + ca * v)
    if du > 11.0 and dv > 11.0:
        cu, cv = du * R.uniform(0.32, 0.42), dv * R.uniform(0.32, 0.42)     # the court
        wu, wv = (du - cu) / 2, (dv - cv) / 2
        for (u, v, a, b) in ((0, -(cv + wv) / 2, du, wv), (0, (cv + wv) / 2, du, wv), (-(cu + wu) / 2, 0, wu, cv), ((cu + wu) / 2, 0, wu, cv)):
            px, py = W(u, v)
            rbox(bm, px, py, ground, a, b, h, ang)
        courts.append((x, y, cu, cv))
    else:
        rbox(bm, x, y, ground, du, dv, h, ang)
    # the parapet
    t = 0.32; ph = R.uniform(0.7, 1.0)
    for (u, v, a, b) in ((0, -dv / 2 + t / 2, du, t), (0, dv / 2 - t / 2, du, t), (-du / 2 + t / 2, 0, t, dv - 2 * t), (du / 2 - t / 2, 0, t, dv - 2 * t)):
        px, py = W(u, v)
        rbox(bm, px, py, ground + h, a, b, ph, ang)
    # a stair head on the roof (K found a stair to "an upper storey, or to the roof")
    if R.random() < 0.45:
        u, v = R.uniform(-du / 4, du / 4), R.choice((-1, 1)) * (dv / 2 - 1.6)
        px, py = W(u, v)
        rbox(bm, px, py, ground + h, 2.4, 2.6, 2.3, ang)
    # a shade of reed mats on poles (reconstruction)
    if R.random() < 0.25 and ctx.near(x, y):
        u, v = R.uniform(-du / 5, du / 5), R.uniform(-dv / 5, dv / 5)
        px, py = W(u, v)
        rbox(ctx.bm(ctx.M['reedmat']), px, py, ground + h + 2.0, 3.2, 2.6, 0.06, ang + R.uniform(-0.1, 0.1))
        for (a, b) in ((-1.5, -1.2), (1.5, -1.2), (1.5, 1.2), (-1.5, 1.2)):
            qx, qy = W(u + a, v + b)
            rbox(ctx.bm(ctx.M['wood']), qx, qy, ground + h, 0.09, 0.09, 2.0, ang)
    # near the camera: the street walls with their projecting corners, and the door, low, on an advanced corner (K, Merkes)
    if ctx.near(x, y):
        street_face(ctx, mat, W, ang, 'u', door_side, du / 2, dv / 2, ground, ground + h + ph, door=True, props=False)
        # a house at the end of its row has a side on a cross-street: its steps, and a door there too, now and then
        if vside:
            street_face(ctx, mat, W, ang, 'v', vside, dv / 2, du / 2, ground, ground + h + ph, door=R.random() < 0.7, props=True)


def street_face(ctx, mat, W, ang, axis, s, f, half, ground, top, door=True, props=False):
    """a house's wall on the street with its projecting corners. K (Merkes): the street walls "on their whole length were furnished
    with projecting corners or steps, an extraordinary characteristic of Neo-Babylonian architecture"; "Where there was a house door
    the corner is advanced so that the door might be placed in a sufficiently wide wall surface". The face lies at axis = s * f (the
    house's own u or v), running -half..half along the other axis; slabs step out from it, a step at a time, then begin again (the
    steps' size and length: reconstruction). The door: its jambs standing out of the wall, a lintel of wood over it, the leaf set
    back between them, on the most advanced step; beside it, now and then, a place for a jar or a basket (props)"""
    R = ctx.R
    step = R.uniform(0.22, 0.30)
    segs, t, k = [], -half, R.randrange(0, 3)
    while t < half - 0.5:
        L = min(R.uniform(2.6, 4.4), half - t)
        if half - (t + L) < 1.2:
            L = half - t
        segs.append((t + L / 2, L, k * step))
        k = (k + 1) % 3
        t += L

    def at(n, r):
        return W(n, r) if axis == 'u' else W(r, n)

    def slab(n0, n1, r, wr, z0, hh, m):
        # a box from n0 to n1 along the face's normal (outwards s), wr wide along the run at r
        cx, cy = at(s * (n0 + n1) / 2, r)
        if axis == 'u':
            rbox(ctx.bm(m), cx, cy, z0, n1 - n0, wr, hh, ang)
        else:
            rbox(ctx.bm(m), cx, cy, z0, wr, n1 - n0, hh, ang)

    for (m_, L, p) in segs:
        if p > 0.02:
            slab(f, f + p, m_, L, ground, top - ground, mat)
    if door:
        cand = [sg for sg in segs if sg[1] >= 2.2]
        if cand:
            m_, L, p = max(cand, key=lambda sg: (sg[2], sg[1]))
            r = m_ + R.uniform(-(L / 2 - 1.1), (L / 2 - 1.1))
            fp = f + p
            slab(fp, fp + 0.16, r - 0.66, 0.30, ground, 2.12, mat)              # the jambs
            slab(fp, fp + 0.16, r + 0.66, 0.30, ground, 2.12, mat)
            slab(fp, fp + 0.20, r, 1.62, ground + 1.96, 0.20, ctx.M['logs'])      # the lintel
            slab(fp, fp + 0.04, r, 1.04, ground, 1.96, ctx.M['logs'])             # the leaf, set back between the jambs
            slab(fp, fp + 0.30, r, 1.10, ground - 0.02, 0.06, ctx.M['street'])    # the threshold, worn
            # where a lamp may stand at night: on top of one of the jambs (a reconstruction)
            # (the side is taken from the place itself, not from R, so the city's layout stays as it was)
            if hasattr(ctx, 'lampspots'):
                side_ = 1 if math.sin(fp * 12.9898 + r * 78.233 + ground * 3.7) > 0 else -1
                ctx.lampspots.append(at(s * (fp + 0.08), r + side_ * 0.66) + (ground + 2.12,))
            if props and R.random() < 0.6:
                side = R.choice((-1, 1))
                ctx.props.append((at(s * (fp + 0.45), r + side * R.uniform(1.0, 1.5)), ang))


def gateway_south(ctx, xc, y_face, ground, wall_h, mat, depth=9.0, gw=4.6, tower_w=8.0, tower_p=2.2, rise=4.0, open_=True):
    """an elaborate gateway of the precinct (K: 'with an inner court and towered facade'): two towers flanking an arched doorway in
    the wall's face at y = y_face (the wall behind it to +y), a small court, an inner arched doorway with its own towers facing the
    court; doors of bronze (H 1.181). Proportions: reconstruction"""
    bm = ctx.bm(mat)
    top = ground + wall_h
    for sgn in (-1, 1):
        # the outer towers and the inner ones (K: the southern gateways have the towered facade on the inner side too)
        rbox(bm, xc + sgn * (gw / 2 + tower_w / 2), y_face - tower_p / 2 + 2.0, ground, tower_w, tower_p + 4.0, wall_h + rise)
        rbox(bm, xc + sgn * (gw / 2 + tower_w / 2), y_face + depth + tower_p / 2 - 2.0, ground, tower_w, tower_p + 4.0, wall_h + rise)
        for k in (-1, 0, 1):
            stepped_merlon(bm, xc + sgn * (gw / 2 + tower_w / 2) + k * 2.4, y_face - tower_p + 0.5, top + rise, 0.0)
        # the court's side walls
        rbox(bm, xc + sgn * (gw / 2 + 3.0), y_face + depth / 2, ground, 2.0, depth, wall_h)
    arch_block_x(bm, y_face - tower_p, y_face + 2.0, xc, gw, ground + 4.2, top + rise * 0.5)
    arch_block_x(bm, y_face + depth - 2.0, y_face + depth + tower_p, xc, gw, ground + 4.2, top + rise * 0.5)
    bz = ctx.bm(ctx.M['bronze'])
    lw, lh = gw / 2 - 0.05, 4.1
    for (yy) in (y_face + 0.4, y_face + depth - 0.4):
        for sgn in (-1, 1):
            if open_:
                rbox(bz, xc + sgn * (gw / 2 - 0.08), yy + lw / 2, ground, 0.12, lw, lh)
            else:
                rbox(bz, xc + sgn * (lw / 2 + 0.03), yy, ground, lw, 0.12, lh)
