"""Babylon about 575 BC: the Euphrates at the stone bridge, with the precinct of the tower beyond the east bank, by Day and by Night.
Built from Koldewey's measurements (The Excavations at Babylon, 1914; the notes in babsrc/facts.md), rendered by Cycles as a design
preview; the same scene later bakes the live city's light. Never committed while it is being tried (scratchpad).

    blender --background --factory-startup --python bridge_scene.py -- OUT.png WIDTH HEIGHT SAMPLES day|night [VIEW] [--blend]

Axes: x east, y north, z up, metres; the river's surface at z = 0, the river flowing from north to south (K: "its general direction was
from north to south"). What follows Koldewey (K) or Herodotus (H) says so; what is a reconstruction says so too.
- The bridge (K): seven river piers, 9 m wide and 9 m apart, 21 m long, "a very marked batter", "the ground-plan of the pier follows
  the water-line of a ship", its point "facing the current on the north"; bricks 31 x 31 cm; courses of wooden baulks 50 cm apart and
  2 m above; the piers "roofed over with stone, on which the rafters for the roadway were laid" (K's inference); the whole 123 m.
  By Day the roadway of square-hewn logs; by Night the logs taken away (H 1.186).
- The gateway between the land pier and the first river pier (K): "an inner court and two massive fronting towers", in asphalt.
- The river walls of baked brick in bitumen (H 1.180, 1.179; K's embankment walls); their towers, height and thickness: reconstruction.
- The precinct of the tower: the east side "409 metres in round numbers", the north side "almost similar" (K); H 1.181: "a square of
  four hundred and forty yards each way, with gates of bronze". Its walls' height and form: reconstruction.
- The tower: its ruins "show 90 metres" a side (K); "The original complete height of the tower of Babylon we do not know" (K). Its
  stages here: a reconstruction, as Koldewey's own drawing (Fig. 119) is, which shows it unfinished.
- The houses across the river: crude (sun-dried) brick, close set, no windows to the street (K, Merkes); their height: reconstruction.
- The palms: H 1.193; the round boats of hide over willow (H 1.194)."""
import bpy, json, bmesh, math, random, sys, os, time
from mathutils import Vector, Matrix, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'palm'))
import palmlib as PL
sys.path.insert(0, HERE)
import water as WTR
import surfaces as SURF
import city as CITY

A = sys.argv[sys.argv.index('--') + 1:]
OUT, RW, RH, SAMP, LOOK = A[0], int(A[1]), int(A[2]), int(A[3]), A[4]
VIEW = A[5] if len(A) > 5 and not A[5].startswith('--') else 'quay'
SAVE_BLEND = '--blend' in A
NIGHT = LOOK == 'night'
ATLAS = os.path.join(HERE, '..', 'palm', 'atlas')
T0 = time.time()
R = random.Random(575)
# the sun at Babylon (32.54 N) on 5 April (Nisannu), 16:45 local solar time: 19.0 degrees high, bearing 264.9 (computed)
SUN_EL, SUN_AZ = 19.0, 264.9          # by Day: the sun's height and compass bearing, degrees


def rss_mb():
    try:
        for ln in open('/proc/self/status'):
            if ln.startswith('VmRSS:'):
                return int(ln.split()[1]) // 1024
    except OSError:
        pass
    return -1


def tick(what):
    print('TIME %-18s %7.1f s  rss %d MB' % (what, time.time() - T0, rss_mb()), flush=True)


for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
SC = bpy.context.scene
COLL = SC.collection


# ------------------------------------------------------------------ materials
def srgb(r, g, b):
    f = lambda c: (c / 255.0) / 12.92 if c / 255.0 <= 0.04045 else (((c / 255.0) + 0.055) / 1.055) ** 2.4
    return (f(r), f(g), f(b), 1.0)


def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out


def triplanar_coords(nt):
    """three flat coordinates from the world position, chosen by the surface's facing: (y, z) on walls facing east or west, (x, z) on
    walls facing north or south, (x, y) on tops; each a vector the brick and noise textures read"""
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Position'], sp.inputs[0])
    sn = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Normal'], sn.inputs[0])
    def comb(a, b):
        c = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(sp.outputs[a], c.inputs[0]); nt.links.new(sp.outputs[b], c.inputs[1])
        return c.outputs[0]
    vx, vy, vz = comb('Y', 'Z'), comb('X', 'Z'), comb('X', 'Y')
    def absn(k):
        a = nt.nodes.new('ShaderNodeMath'); a.operation = 'ABSOLUTE'; nt.links.new(sn.outputs[k], a.inputs[0]); return a.outputs[0]
    ax, ay, az = absn('X'), absn('Y'), absn('Z')
    # is it a top (|nz| > 0.7)? else east-west (|nx| > |ny|)?
    top = nt.nodes.new('ShaderNodeMath'); top.operation = 'GREATER_THAN'; nt.links.new(az, top.inputs[0]); top.inputs[1].default_value = 0.7
    ew = nt.nodes.new('ShaderNodeMath'); ew.operation = 'GREATER_THAN'; nt.links.new(ax, ew.inputs[0]); nt.links.new(ay, ew.inputs[1])
    m1 = nt.nodes.new('ShaderNodeMix'); m1.data_type = 'VECTOR'
    nt.links.new(ew.outputs[0], m1.inputs['Factor']); nt.links.new(vy, m1.inputs[4]); nt.links.new(vx, m1.inputs[5])
    m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'VECTOR'
    nt.links.new(top.outputs[0], m2.inputs['Factor']); nt.links.new(m1.outputs[1], m2.inputs[4]); nt.links.new(vz, m2.inputs[5])
    return m2.outputs[1], sp.outputs['Z']


def wet_band(nt, z_out, colour_socket):
    """the foot of a wall at the river: darker and a little green where the water reaches, up to about a metre"""
    mr = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(z_out, mr.inputs['Value'])
    mr.inputs['From Min'].default_value = 0.15; mr.inputs['From Max'].default_value = 1.4
    mr.inputs['To Min'].default_value = 0.0; mr.inputs['To Max'].default_value = 1.0
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
    inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(mr.outputs[0], inv.inputs[1])
    nt.links.new(inv.outputs[0], mix.inputs['Factor'])
    nt.links.new(colour_socket, mix.inputs[6]); mix.inputs[7].default_value = srgb(118, 116, 92)
    return mix.outputs[2]


def brick_mat(name, base, var, mortar, bw=0.33, bh=0.085, ms=0.012, wet=True, rough=0.88):
    """baked brick in bitumen (K, H 1.179): square bricks seen on edge, so every face shows the same long thin face (K: 31 to 33 cm,
    about 8 cm thick). Each brick its own shade, between a pinkish and a yellow buff, some darker (fired harder); edges not straight
    and worn round; the joints of bitumen dark, dusty and a little sunk; stains running down from the top and the dust of years"""
    m, nt, out = new_mat(name)
    vec, z = triplanar_coords(nt)
    def node(t, **kw):
        n = nt.nodes.new(t)
        for k, v in kw.items():
            setattr(n, k, v)
        return n
    def link(a, b):
        nt.links.new(a, b)
    def vmath(op, a, b=None, val=None):
        n = node('ShaderNodeVectorMath', operation=op); link(a, n.inputs[0])
        if b is not None:
            link(b, n.inputs[1])
        if val is not None:
            n.inputs[1].default_value = val
        return n.outputs[0]
    def math_(op, a, b=None, val=None, val0=None):
        n = node('ShaderNodeMath', operation=op)
        if val0 is not None:
            n.inputs[0].default_value = val0
        else:
            link(a, n.inputs[0])
        if b is not None:
            link(b, n.inputs[1])
        if val is not None:
            n.inputs[1].default_value = val
        return n.outputs[0]
    # the edges wander: the coordinates pushed about by a little noise before the bricks are laid out
    dn = node('ShaderNodeTexNoise'); link(vec, dn.inputs['Vector']); dn.inputs['Scale'].default_value = 6.0
    dn.inputs['Detail'].default_value = 3.0
    dc = vmath('SUBTRACT', dn.outputs['Color'], val=(0.5, 0.5, 0.5))
    v2 = vmath('ADD', vec, vmath('MULTIPLY', dc, val=(0.018, 0.010, 0.018)))
    def bricks(offset, smooth):
        vin = vmath('ADD', v2, val=offset)
        br = node('ShaderNodeTexBrick', offset=0.5, offset_frequency=2); link(vin, br.inputs['Vector'])
        br.inputs['Scale'].default_value = 1.0; br.inputs['Brick Width'].default_value = bw; br.inputs['Row Height'].default_value = bh
        br.inputs['Mortar Size'].default_value = ms; br.inputs['Mortar Smooth'].default_value = smooth; br.inputs['Bias'].default_value = 0.0
        br.inputs['Color1'].default_value = (0, 0, 0, 1); br.inputs['Color2'].default_value = (1, 1, 1, 1)
        br.inputs['Mortar'].default_value = (0.5, 0.5, 0.5, 1)
        return br
    b1 = bricks((0.0, 0.0, 0.0), 0.55)               # layout, its joints, a random number for each brick
    b2 = bricks((7 * bw, 13 * bh, 0.0), 0.55)        # the same bricks, a second random number for each
    r1 = b1.outputs['Color']; r2 = b2.outputs['Color']; joint = b1.outputs['Fac']
    # the brick's own colour: between a pinkish and a yellow buff, and lighter or darker
    c_mix = node('ShaderNodeMix', data_type='RGBA'); link(r1, c_mix.inputs['Factor'])
    c_mix.inputs[6].default_value = base; c_mix.inputs[7].default_value = var
    sep2 = node('ShaderNodeSeparateColor'); link(r2, sep2.inputs[0])
    shade = node('ShaderNodeMath', operation='MULTIPLY_ADD'); link(sep2.outputs[0], shade.inputs[0])
    shade.inputs[1].default_value = 0.42; shade.inputs[2].default_value = 0.70
    # the colour times the shade (0.70 to 1.12)
    cs = node('ShaderNodeVectorMath', operation='SCALE'); link(c_mix.outputs[2], cs.inputs[0]); link(shade.outputs[0], cs.inputs['Scale'])
    # the surface's grain: fine pits and specks, a coarser mottling
    g1 = node('ShaderNodeTexNoise'); link(vec, g1.inputs['Vector']); g1.inputs['Scale'].default_value = 90.0; g1.inputs['Detail'].default_value = 6.0
    g2 = node('ShaderNodeTexVoronoi', feature='F1'); link(vec, g2.inputs['Vector']); g2.inputs['Scale'].default_value = 55.0
    pits = node('ShaderNodeMapRange'); link(g2.outputs['Distance'], pits.inputs['Value'])
    pits.inputs['From Min'].default_value = 0.0; pits.inputs['From Max'].default_value = 0.16
    pits.inputs['To Min'].default_value = 0.55; pits.inputs['To Max'].default_value = 1.0
    gm = node('ShaderNodeMix', data_type='RGBA', blend_type='OVERLAY'); gm.inputs['Factor'].default_value = 0.30
    link(cs.outputs[0], gm.inputs[6]); link(g1.outputs['Color'], gm.inputs[7])
    pm = node('ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); pm.inputs['Factor'].default_value = 1.0
    link(gm.outputs[2], pm.inputs[6]); link(pits.outputs[0], pm.inputs[7])
    # the joints: bitumen, dark brown-grey, dusty
    jn = node('ShaderNodeTexNoise'); link(vec, jn.inputs['Vector']); jn.inputs['Scale'].default_value = 25.0; jn.inputs['Detail'].default_value = 4.0
    jc = node('ShaderNodeMix', data_type='RGBA'); link(jn.outputs['Fac'], jc.inputs['Factor'])
    jc.inputs[6].default_value = mortar; jc.inputs[7].default_value = srgb(112, 98, 80)
    jmask = node('ShaderNodeMapRange'); link(joint, jmask.inputs['Value'])
    jmask.inputs['From Min'].default_value = 0.35; jmask.inputs['From Max'].default_value = 0.85
    withj = node('ShaderNodeMix', data_type='RGBA'); link(jmask.outputs[0], withj.inputs['Factor'])
    link(pm.outputs[2], withj.inputs[6]); link(jc.outputs[2], withj.inputs[7])
    # the years: broad lighter and darker patches, streaks running down, dust settled
    wv = vmath('MULTIPLY', vec, val=(1.0, 0.12, 1.0))     # drawn out along the height (the second of the wall's two coordinates)
    st = node('ShaderNodeTexNoise'); link(wv, st.inputs['Vector']); st.inputs['Scale'].default_value = 1.2; st.inputs['Detail'].default_value = 5.0
    big = node('ShaderNodeTexNoise'); link(vec, big.inputs['Vector']); big.inputs['Scale'].default_value = 0.35; big.inputs['Detail'].default_value = 4.0
    sm = node('ShaderNodeMapRange'); link(st.outputs['Fac'], sm.inputs['Value'])
    sm.inputs['From Min'].default_value = 0.35; sm.inputs['From Max'].default_value = 0.75
    sm.inputs['To Min'].default_value = 0.80; sm.inputs['To Max'].default_value = 1.06
    bm_ = node('ShaderNodeMapRange'); link(big.outputs['Fac'], bm_.inputs['Value'])
    bm_.inputs['From Min'].default_value = 0.3; bm_.inputs['From Max'].default_value = 0.7
    bm_.inputs['To Min'].default_value = 0.86; bm_.inputs['To Max'].default_value = 1.10
    k = node('ShaderNodeMath', operation='MULTIPLY'); link(sm.outputs[0], k.inputs[0]); link(bm_.outputs[0], k.inputs[1])
    aged = node('ShaderNodeVectorMath', operation='SCALE'); link(withj.outputs[2], aged.inputs[0]); link(k.outputs[0], aged.inputs['Scale'])
    dust = node('ShaderNodeMix', data_type='RGBA'); dust.inputs['Factor'].default_value = 0.16
    link(aged.outputs[0], dust.inputs[6]); dust.inputs[7].default_value = srgb(176, 158, 128)
    col = dust.outputs[2]
    if wet:
        col = wet_band(nt, z, col)
    P = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(col, P.inputs['Base Color'])
    rr = node('ShaderNodeMapRange'); link(jmask.outputs[0], rr.inputs['Value'])
    rr.inputs['To Min'].default_value = rough; rr.inputs['To Max'].default_value = 0.62
    link(rr.outputs[0], P.inputs['Roughness'])
    # relief: the brick's face proud of the joint, its edges rounded, its grain and pits
    inv = math_('SUBTRACT', joint, val0=1.0)
    hgt = node('ShaderNodeMath', operation='MULTIPLY_ADD'); link(g1.outputs['Fac'], hgt.inputs[0]); hgt.inputs[1].default_value = 0.10
    link(inv, hgt.inputs[2])
    hgt2 = node('ShaderNodeMath', operation='MULTIPLY_ADD'); link(pits.outputs[0], hgt2.inputs[0]); hgt2.inputs[1].default_value = 0.08
    link(hgt.outputs[0], hgt2.inputs[2])
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.75; bump.inputs['Distance'].default_value = 0.012
    link(hgt2.outputs[0], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], P.inputs['Normal'])
    nt.links.new(P.outputs[0], out.inputs['Surface'])
    return m


def plain_mat(name, colour, rough=0.85, noise=0.25, scale=1.5, bumpk=0.3):
    m, nt, out = new_mat(name)
    vec, z = triplanar_coords(nt)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nt.links.new(vec, nz.inputs['Vector']); nz.inputs['Scale'].default_value = scale
    nz.inputs['Detail'].default_value = 10.0
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs['Factor'].default_value = noise
    mx.inputs[6].default_value = colour; nt.links.new(nz.outputs['Color'], mx.inputs[7])
    P = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(mx.outputs[2], P.inputs['Base Color'])
    P.inputs['Roughness'].default_value = rough
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = bumpk; nt.links.new(nz.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], P.inputs['Normal'])
    nt.links.new(P.outputs[0], out.inputs['Surface'])
    return m


def water_mat():
    """the Euphrates in its spring flood (K: "its full flood covered the entire bed"; H 1.180 "wide, deep, and swift"; H 1.194 no boat
    goes upstream "because of the swiftness of the current"): silty and opaque, so its own colour is a brown of suspended earth, with
    the sky and the walls laid on it at a slant. Its surface, x across the river and y along it: long smooth slicks drawn out by the
    current between rougher water ruffled by the wind; boils where the water wells up from below; fine ripples everywhere; the earth in
    it thicker in some streaks than others."""
    m, nt, out = new_mat('water')
    L = nt.links.new
    P = nt.nodes.new('ShaderNodeBsdfPrincipled')
    P.inputs['IOR'].default_value = 1.333
    P.inputs['Specular IOR Level'].default_value = 0.5
    tc = nt.nodes.new('ShaderNodeTexCoord')

    def mapped(scale, loc=(0.0, 0.0, 0.0), rot_z=0.0):
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale; mp.inputs['Location'].default_value = loc
        mp.inputs['Rotation'].default_value = (0.0, 0.0, rot_z)
        L(tc.outputs['Object'], mp.inputs['Vector']); return mp.outputs[0]

    def noise(vec, scale, detail, rough, distortion=0.0):
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
        n.inputs['Roughness'].default_value = rough; n.inputs['Distortion'].default_value = distortion
        L(vec, n.inputs['Vector']); return n.outputs['Fac']

    def mrange(x, a0, a1, b0=0.0, b1=1.0, smooth=True):
        r = nt.nodes.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP' if smooth else 'LINEAR'
        L(x, r.inputs['Value']); r.inputs['From Min'].default_value = a0; r.inputs['From Max'].default_value = a1
        r.inputs['To Min'].default_value = b0; r.inputs['To Max'].default_value = b1; return r.outputs[0]

    def math_(op, a, b=None, vb=None):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op; L(a, n.inputs[0])
        if b is not None: L(b, n.inputs[1])
        if vb is not None: n.inputs[1].default_value = vb
        return n.outputs[0]

    def madd(a, k, c):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = 'MULTIPLY_ADD'; L(a, n.inputs[0])
        n.inputs[1].default_value = k; n.inputs[2].default_value = c
        return n.outputs[0]

    # the slicks: bands some 25 m across and 150 m and more along the current, gently wandering; about a quarter of the water
    slick = mrange(noise(mapped((0.040, 0.0065, 1.0)), 1.0, 2.0, 0.5, 0.6), 0.56, 0.66)
    # wind-ruffled patches over all of it, larger and rounder (gusts)
    gust = mrange(noise(mapped((0.012, 0.010, 1.0), (13.0, 0.0, 0.0)), 1.0, 2.0, 0.5), 0.30, 0.70)
    # how ruffled the water is: (1 - slick) * (0.55 + 0.45 * gust)
    ruffle = math_('MULTIPLY', madd(slick, -0.85, 1.0), madd(gust, 0.45, 0.55))

    # the surface's heights in metres (Bump with distance 1; a noise's value moves about a fifth of its range, so each factor is
    # five times the height meant): the wind's ripples (wavelengths of 10 to 40 cm, a centimetre high),
    # their larger chop (1 to 3 m, 3 cm), the current's long streaks (across 1 m, along 10 m, 2 cm), the boils (domes 3 to 6 m
    # across, 4 cm)
    rip = noise(mapped((4.2, 3.4, 1.0), (0.0, 0.0, 0.0), 0.35), 1.0, 5.0, 0.62, 0.5)
    rip2 = noise(mapped((9.0, 7.5, 1.0), (5.0, 3.0, 0.0), -0.5), 1.0, 3.0, 0.55, 0.3)
    chop = noise(mapped((0.55, 0.42, 1.0), (0.0, 0.0, 0.0), 0.2), 1.0, 3.0, 0.55, 0.0)
    streaks = noise(mapped((0.9, 0.09, 1.0)), 1.0, 4.0, 0.55, 0.3)
    vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.feature = 'F1'; vor.distance = 'EUCLIDEAN'
    vor.inputs['Scale'].default_value = 1.0; vor.inputs['Randomness'].default_value = 1.0
    L(mapped((0.09, 0.06, 1.0), (3.0, 7.0, 0.0)), vor.inputs['Vector'])
    boil = mrange(vor.outputs['Distance'], 0.10, 0.42, 1.0, 0.0)
    h_wind = math_('MULTIPLY', math_('ADD', math_('MULTIPLY', rip, None, vb=0.050), math_('MULTIPLY', rip2, None, vb=0.020)), ruffle)
    h = math_('ADD', h_wind, math_('MULTIPLY', chop, None, vb=0.150))
    h = math_('ADD', h, math_('MULTIPLY', streaks, None, vb=0.090))
    h = math_('ADD', h, math_('MULTIPLY', boil, None, vb=0.040))
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Distance'].default_value = 1.0; bump.inputs['Strength'].default_value = 1.0
    L(h, bump.inputs['Height']); L(bump.outputs['Normal'], P.inputs['Normal'])
    # roughness: glassy on the slicks, a little frosted where the wind ruffles it
    rr = madd(ruffle, 0.05, 0.01)
    L(rr, P.inputs['Roughness'])
    # its colour: the brown of the earth it carries, thicker in some streaks
    silt = mrange(noise(mapped((0.05, 0.012, 1.0), (40.0, 0.0, 0.0)), 1.0, 3.0, 0.55), 0.3, 0.7)
    cm = nt.nodes.new('ShaderNodeMix'); cm.data_type = 'RGBA'; L(silt, cm.inputs['Factor'])
    cm.inputs[6].default_value = srgb(92, 72, 46); cm.inputs[7].default_value = srgb(118, 92, 58)
    L(cm.outputs[2], P.inputs['Base Color'])
    L(P.outputs[0], out.inputs['Surface'])
    return m


def image(path, colour=True):
    im = bpy.data.images.load(path, check_existing=True)
    if not colour:
        im.colorspace_settings.name = 'Non-Color'
    return im


def frond_mat():
    """the frond atlas: colour with its cut-out, relief, a little light through the leaflets, a waxy sheen"""
    m, nt, out = new_mat('frond')
    m.blend_method = 'HASHED' if hasattr(m, 'blend_method') else None
    uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'
    tc = nt.nodes.new('ShaderNodeTexImage'); tc.image = image(os.path.join(ATLAS, 'frond_col.png')); tc.interpolation = 'Cubic'
    nt.links.new(uv.outputs[0], tc.inputs[0])
    tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = image(os.path.join(ATLAS, 'frond_nrm.png'), False)
    nt.links.new(uv.outputs[0], tn.inputs[0])
    # the relief: x and y from the atlas, z made up; into a normal map node (tangent space of the UV map)
    sep = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(tn.outputs['Color'], sep.inputs[0])
    cmb = nt.nodes.new('ShaderNodeCombineColor'); nt.links.new(sep.outputs[0], cmb.inputs[0]); nt.links.new(sep.outputs[1], cmb.inputs[1])
    cmb.inputs[2].default_value = 1.0
    nm = nt.nodes.new('ShaderNodeNormalMap'); nm.uv_map = 'UVMap'; nm.inputs['Strength'].default_value = 0.8
    nt.links.new(cmb.outputs[0], nm.inputs['Color'])
    P = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(tc.outputs['Color'], P.inputs['Base Color'])
    P.inputs['Roughness'].default_value = 0.5; P.inputs['Specular IOR Level'].default_value = 0.35   # a waxy leaf, its sheen soft
    nt.links.new(nm.outputs[0], P.inputs['Normal'])
    T = nt.nodes.new('ShaderNodeBsdfTranslucent'); nt.links.new(tc.outputs['Color'], T.inputs['Color'])
    mixL = nt.nodes.new('ShaderNodeMixShader'); mixL.inputs[0].default_value = 0.28
    nt.links.new(P.outputs[0], mixL.inputs[1]); nt.links.new(T.outputs[0], mixL.inputs[2])
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    cut = nt.nodes.new('ShaderNodeMath'); cut.operation = 'GREATER_THAN'; cut.inputs[1].default_value = 0.5
    nt.links.new(tc.outputs['Alpha'], cut.inputs[0])
    mixA = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(cut.outputs[0], mixA.inputs[0]); nt.links.new(tr.outputs[0], mixA.inputs[1]); nt.links.new(mixL.outputs[0], mixA.inputs[2])
    nt.links.new(mixA.outputs[0], out.inputs['Surface'])
    return m


def trunk_mat():
    """a date palm's trunk: the cut bases of old fronds in rows, fibre between them, weathered grey-brown"""
    m, nt, out = new_mat('trunk')
    uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (9.0, 3.2, 1.0)
    nt.links.new(uv.outputs[0], mp.inputs['Vector'])
    br = nt.nodes.new('ShaderNodeTexBrick'); br.offset = 0.5; br.offset_frequency = 1
    br.inputs['Brick Width'].default_value = 1.0; br.inputs['Row Height'].default_value = 1.0
    br.inputs['Mortar Size'].default_value = 0.10; br.inputs['Mortar Smooth'].default_value = 0.7
    br.inputs['Color1'].default_value = srgb(122, 100, 74); br.inputs['Color2'].default_value = srgb(96, 80, 62)
    br.inputs['Mortar'].default_value = srgb(58, 46, 34)
    nt.links.new(mp.outputs[0], br.inputs['Vector'])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 40.0; nz.inputs['Detail'].default_value = 10.0
    nt.links.new(mp.outputs[0], nz.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs['Factor'].default_value = 0.45
    nt.links.new(br.outputs['Color'], mx.inputs[6]); nt.links.new(nz.outputs['Color'], mx.inputs[7])
    P = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(mx.outputs[2], P.inputs['Base Color'])
    P.inputs['Roughness'].default_value = 0.92
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.9
    inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(br.outputs['Fac'], inv.inputs[1])
    nt.links.new(inv.outputs[0], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], P.inputs['Normal'])
    nt.links.new(P.outputs[0], out.inputs['Surface'])
    return m


def emit_mat(name, colour, strength):
    m, nt, out = new_mat(name)
    E = nt.nodes.new('ShaderNodeEmission'); E.inputs['Color'].default_value = colour; E.inputs['Strength'].default_value = strength
    nt.links.new(E.outputs[0], out.inputs['Surface'])
    return m


def frond3d_mat():
    """the real fronds' leaflets, rachis and spines: each part's own colour (the 'col' attribute frondgeo gives), a little waxy,
    and some light coming through them (yellow-green) where the sun is behind"""
    m, nt, out = new_mat('frond3d')
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'; at.attribute_type = 'GEOMETRY'
    P = nt.nodes.new('ShaderNodeBsdfPrincipled'); P.inputs['Roughness'].default_value = 0.45
    nt.links.new(at.outputs['Color'], P.inputs['Base Color'])
    tr = nt.nodes.new('ShaderNodeBsdfTranslucent')
    tint = nt.nodes.new('ShaderNodeMix'); tint.data_type = 'RGBA'; tint.blend_type = 'MULTIPLY'; tint.inputs['Factor'].default_value = 1.0
    nt.links.new(at.outputs['Color'], tint.inputs[6]); tint.inputs[7].default_value = (1.25, 1.35, 0.70, 1.0)
    nt.links.new(tint.outputs[2], tr.inputs['Color'])
    mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = 0.22
    nt.links.new(P.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    return m


M = {
    'brick': brick_mat('brick', srgb(196, 164, 118), srgb(176, 140, 98), srgb(34, 28, 24)),
    'brick_small': brick_mat('brick_small', srgb(188, 154, 110), srgb(166, 132, 92), srgb(30, 25, 22), bw=0.31, bh=0.082),
    'mudbrick': brick_mat('mudbrick', srgb(170, 146, 112), srgb(160, 136, 104), srgb(150, 128, 98), bw=0.36, bh=0.13, ms=0.018,
                          wet=False, rough=0.95),
    'plaster': plain_mat('plaster', srgb(186, 164, 130), rough=0.93, noise=0.3, scale=0.8),
    'earth': plain_mat('earth', srgb(128, 108, 80), rough=0.97, noise=0.4, scale=2.5, bumpk=0.5),
    'limestone': plain_mat('limestone', srgb(176, 166, 146), rough=0.75, noise=0.35, scale=3.0, bumpk=0.4),
    'wood': plain_mat('wood', srgb(108, 80, 54), rough=0.75, noise=0.4, scale=6.0),
    'bitumen': plain_mat('bitumen', srgb(30, 26, 22), rough=0.4, noise=0.15, scale=4.0),
    'water': WTR.water_material(bpy, srgb, NIGHT),
    'hide': None, 'rim': None, 'reed': None, 'cask': None, 'hoop': None, 'stalk': None,
    'frond': frond_mat(),
    'frond3d': frond3d_mat(),
    'trunk': trunk_mat(),
    'boots': plain_mat('boots', srgb(96, 80, 60), rough=0.95, noise=0.55, scale=24.0, bumpk=0.9),
    'flowers': plain_mat('flowers', srgb(212, 176, 96), rough=0.7, noise=0.25, scale=30.0),     # the spring's flowering strands, golden
    'flame': emit_mat('flame', srgb(255, 170, 80), 30.0),
    'door': plain_mat('door', srgb(70, 50, 34), rough=0.8, noise=0.35, scale=9.0, bumpk=0.4),
    'reedmat': plain_mat('reedmat', srgb(176, 152, 104), rough=0.9, noise=0.45, scale=30.0, bumpk=0.6),
    'reedwet': plain_mat('reedwet', srgb(112, 98, 68), rough=0.5, noise=0.5, scale=40.0, bumpk=0.4),
    'breccia': plain_mat('breccia', srgb(150, 92, 78), rough=0.6, noise=0.5, scale=4.0, bumpk=0.2),
    'capstone': plain_mat('capstone', srgb(150, 140, 120), rough=0.85, noise=0.55, scale=2.2, bumpk=0.6),
    'jar': plain_mat('jar', srgb(170, 118, 82), rough=0.8, noise=0.35, scale=6.0, bumpk=0.3),
    'basket': plain_mat('basket', srgb(164, 132, 86), rough=0.9, noise=0.6, scale=40.0, bumpk=0.8),
    'dung': plain_mat('dung', srgb(92, 74, 52), rough=0.95, noise=0.5, scale=30.0, bumpk=0.8),
    'darkroom': plain_mat('darkroom', srgb(16, 13, 11), rough=0.95, noise=0.2, scale=2.0, bumpk=0.0),
    'dates': plain_mat('dates', srgb(92, 48, 28), rough=0.36, noise=0.8, scale=24.0, bumpk=1.0),
    'sackcloth': plain_mat('sackcloth', srgb(176, 158, 124), rough=0.95, noise=0.45, scale=70.0, bumpk=0.7),
    # washing on the roofs (a reconstruction): linen unbleached and whitened, wool dyed as the townspeople's (townsfolk.py WOOL)
    'wash0': plain_mat('wash0', srgb(214, 204, 182), rough=0.9, noise=0.3, scale=60.0, bumpk=0.4),
    'wash1': plain_mat('wash1', srgb(232, 226, 210), rough=0.9, noise=0.25, scale=60.0, bumpk=0.4),
    'wash2': plain_mat('wash2', srgb(140, 62, 50), rough=0.92, noise=0.3, scale=60.0, bumpk=0.4),
    'wash3': plain_mat('wash3', srgb(60, 72, 100), rough=0.92, noise=0.3, scale=60.0, bumpk=0.4),
    'wash4': plain_mat('wash4', srgb(168, 136, 80), rough=0.92, noise=0.3, scale=60.0, bumpk=0.4),
}
M.update(SURF.make(bpy, srgb, NIGHT))


def bronze_mat():
    """the gates' bronze (H 1.180), weathered: a brown metal with a dull green-grey bloom in patches"""
    m, nt, out = new_mat('bronze')
    vec, z = triplanar_coords(nt)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nt.links.new(vec, nz.inputs['Vector']); nz.inputs['Scale'].default_value = 3.0
    nz.inputs['Detail'].default_value = 8.0
    r = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(nz.outputs['Fac'], r.inputs['Value'])
    r.inputs['From Min'].default_value = 0.45; r.inputs['From Max'].default_value = 0.7
    P = nt.nodes.new('ShaderNodeBsdfPrincipled'); P.inputs['Metallic'].default_value = 1.0
    P.inputs['Base Color'].default_value = srgb(122, 86, 54); P.inputs['Roughness'].default_value = 0.45
    Q = nt.nodes.new('ShaderNodeBsdfPrincipled'); Q.inputs['Base Color'].default_value = srgb(96, 112, 96)
    Q.inputs['Roughness'].default_value = 0.85
    mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(r.outputs[0], mx.inputs[0])
    nt.links.new(P.outputs[0], mx.inputs[1]); nt.links.new(Q.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    return m


M['bronze'] = bronze_mat()

def haze_wrap(mat):
    """aerial perspective inside the surface, for camera rays only: the surface mixed towards the light of the sky at the horizon by
    1 - e^(-beta * its distance from the camera); the sky's colour there taken between its colour away from the sun and towards it
    (measured, bab/test/horizon.py), so a leaflet far off is hazed and the gaps between leaflets still show the true sky"""
    nt = mat.node_tree
    # (the haze shines for camera rays only, so it is never a light: kept out of the light tree, which otherwise takes in every
    # triangle of the city and runs out of memory)
    mat.cycles.emission_sampling = 'NONE'
    out = [n for n in nt.nodes if n.bl_idname == 'ShaderNodeOutputMaterial'][0]
    if mat.name == 'frond':
        mixA = [n for n in nt.nodes if n.bl_idname == 'ShaderNodeMixShader' and n.inputs[0].is_linked][0]
        link = [l for l in nt.links if l.to_node == mixA and l.to_socket == mixA.inputs[2]][0]
        target = mixA.inputs[2]
    else:
        link = [l for l in nt.links if l.to_node == out and l.to_socket.name == 'Surface'][0]
        target = out.inputs['Surface']
    src = link.from_socket; nt.links.remove(link)
    cam = nt.nodes.new('ShaderNodeCameraData'); lp = nt.nodes.new('ShaderNodeLightPath')
    beta = 0.00048 if not NIGHT else 0.0005             # the dust in the air of the plain (Day), a light mist over the river (Night)
    m1 = nt.nodes.new('ShaderNodeMath'); m1.operation = 'MULTIPLY'; nt.links.new(cam.outputs['View Distance'], m1.inputs[0]); m1.inputs[1].default_value = -beta
    ex = nt.nodes.new('ShaderNodeMath'); ex.operation = 'EXPONENT'; nt.links.new(m1.outputs[0], ex.inputs[0])
    f = nt.nodes.new('ShaderNodeMath'); f.operation = 'SUBTRACT'; f.inputs[0].default_value = 1.0; nt.links.new(ex.outputs[0], f.inputs[1])
    fc = nt.nodes.new('ShaderNodeMath'); fc.operation = 'MULTIPLY'; nt.links.new(f.outputs[0], fc.inputs[0]); nt.links.new(lp.outputs['Is Camera Ray'], fc.inputs[1])
    em = nt.nodes.new('ShaderNodeEmission')
    if not NIGHT:
        geo = nt.nodes.new('ShaderNodeNewGeometry')
        sa, se = math.radians(SUN_AZ), math.radians(SUN_EL)
        dp = nt.nodes.new('ShaderNodeVectorMath'); dp.operation = 'DOT_PRODUCT'; nt.links.new(geo.outputs['Incoming'], dp.inputs[0])
        dp.inputs[1].default_value = (-math.sin(sa), -math.cos(sa), 0.0)     # incoming points back to the camera: minus the view
        t = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(dp.outputs['Value'], t.inputs['Value'])
        t.inputs['From Min'].default_value = -1.0; t.inputs['From Max'].default_value = 1.0
        t3 = nt.nodes.new('ShaderNodeMath'); t3.operation = 'POWER'; nt.links.new(t.outputs[0], t3.inputs[0]); t3.inputs[1].default_value = 3.0
        col = nt.nodes.new('ShaderNodeMix'); col.data_type = 'RGBA'; nt.links.new(t3.outputs[0], col.inputs['Factor'])
        # the horizon of the photographed sky, measured for this sun (bab/test/horizon_hdri.py): away from the sun, towards it
        col.inputs[6].default_value = (0.300, 0.305, 0.383, 1.0); col.inputs[7].default_value = (0.804, 0.910, 1.115, 1.0)
        nt.links.new(col.outputs[2], em.inputs['Color'])
    else:
        em.inputs['Color'].default_value = (0.003, 0.004, 0.009, 1.0)
    mix = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(fc.outputs[0], mix.inputs[0])
    nt.links.new(src, mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], target)


def boat_mats():
    """the round boats' materials, read in the coordinates of each boat (its object's origin at its centre) or each cask"""
    def base(name):
        m, nt, out = new_mat(name)
        tc = nt.nodes.new('ShaderNodeTexCoord')
        sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
        P = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(P.outputs[0], out.inputs['Surface'])
        return m, nt, tc, sp, P

    def op(nt, kind, a, b=None, c=None):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = kind
        for i, v in enumerate((a, b, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                nt.links.new(v, n.inputs[i])
        return n.outputs[0]

    def noise(nt, vec, scale, detail=4.0, rough=0.5, mscale=None):
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
        n.inputs['Roughness'].default_value = rough
        if mscale is not None:
            mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = mscale; nt.links.new(vec, mp.inputs['Vector'])
            vec = mp.outputs[0]
        nt.links.new(vec, n.inputs['Vector']); return n.outputs['Fac']

    def ramp(nt, fac, c0, c1):
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = c0; r.color_ramp.elements[1].color = c1
        nt.links.new(fac, r.inputs['Fac']); return r.outputs['Color']

    def smooth(nt, v, e0, e1):
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; nt.links.new(v, mr.inputs['Value'])
        mr.inputs['From Min'].default_value = e0; mr.inputs['From Max'].default_value = e1; return mr.outputs[0]

    def mixc(nt, f, a, b, blend='MIX'):
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = blend
        nt.links.new(f, mx.inputs['Factor']) if not isinstance(f, (int, float)) else None
        if isinstance(f, (int, float)):
            mx.inputs['Factor'].default_value = f
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple):
                mx.inputs[i].default_value = v
            else:
                nt.links.new(v, mx.inputs[i])
        return mx.outputs[2]

    def bump(nt, h, strength, dist, P):
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = strength; bp.inputs['Distance'].default_value = dist
        nt.links.new(h, bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], P.inputs['Normal'])

    # hide (H 1.194 "hides over these"): dark leather sewn in eight panels from the bottom to the rim, stretched over the willow frame
    # (its upright ribs and two hoops show through as ridges); mottled; wet, darker and muddy for a hand's breadth above the water
    m, nt, tc, sp, P = base('hide')
    ang = op(nt, 'ARCTAN2', sp.outputs['Y'], sp.outputs['X'])
    wob = op(nt, 'MULTIPLY_ADD', noise(nt, tc.outputs['Object'], 1.2), 0.10, -0.05)
    pnl = op(nt, 'FRACT', op(nt, 'MULTIPLY_ADD', ang, 8.0 / (2 * math.pi), wob))
    dse = op(nt, 'MULTIPLY', op(nt, 'ABSOLUTE', op(nt, 'SUBTRACT', pnl, 0.5)), 2.0)
    seam = smooth(nt, dse, 0.982, 0.996)
    stitch = smooth(nt, op(nt, 'SINE', op(nt, 'MULTIPLY', sp.outputs['Z'], 2 * math.pi / 0.028)), 0.2, 0.7)
    seam_st = op(nt, 'MULTIPLY', smooth(nt, dse, 0.970, 0.985), stitch)
    ribf = op(nt, 'FRACT', op(nt, 'MULTIPLY_ADD', ang, 36.0 / (2 * math.pi), op(nt, 'MULTIPLY', wob, 0.4)))
    rib = smooth(nt, op(nt, 'MULTIPLY', op(nt, 'ABSOLUTE', op(nt, 'SUBTRACT', ribf, 0.5)), 2.0), 0.55, 1.0)
    hoop = op(nt, 'MAXIMUM', smooth(nt, op(nt, 'ABSOLUTE', op(nt, 'SUBTRACT', sp.outputs['Z'], 0.06)), 0.03, 0.0),
              smooth(nt, op(nt, 'ABSOLUTE', op(nt, 'SUBTRACT', sp.outputs['Z'], 0.24)), 0.03, 0.0))
    grain = noise(nt, tc.outputs['Object'], 140.0, 4.0, 0.6)
    var = noise(nt, tc.outputs['Object'], 2.5, 3.0)
    mott = noise(nt, tc.outputs['Object'], 7.0, 5.0, 0.65)
    col = ramp(nt, var, srgb(44, 32, 23), srgb(80, 59, 40))
    col = mixc(nt, op(nt, 'MULTIPLY', mott, 0.5), col, srgb(58, 48, 36), 'MULTIPLY')
    col = mixc(nt, op(nt, 'MULTIPLY', op(nt, 'ADD', rib, hoop), 0.25), col, srgb(96, 74, 52))
    col = mixc(nt, op(nt, 'MAXIMUM', seam, seam_st), col, srgb(26, 19, 14))
    wet = op(nt, 'SUBTRACT', 1.0, smooth(nt, sp.outputs['Z'], 0.03, 0.12))
    mud = op(nt, 'MULTIPLY', op(nt, 'SUBTRACT', 1.0, smooth(nt, sp.outputs['Z'], 0.0, 0.07)), smooth(nt, mott, 0.35, 0.6))
    col = mixc(nt, op(nt, 'MULTIPLY', wet, 0.6), col, srgb(26, 21, 16))
    col = mixc(nt, op(nt, 'MULTIPLY', mud, 0.7), col, srgb(84, 70, 48))
    nt.links.new(col, P.inputs['Base Color'])
    nt.links.new(op(nt, 'MULTIPLY_ADD', wet, -0.36, 0.62), P.inputs['Roughness'])
    hgt = op(nt, 'ADD', op(nt, 'ADD', op(nt, 'MULTIPLY', grain, 0.30), op(nt, 'MULTIPLY', seam, 0.8)),
             op(nt, 'MULTIPLY', op(nt, 'ADD', rib, hoop), 1.2))
    bump(nt, hgt, 0.7, 0.006, P)
    M['hide'] = m
    # the rim: the hide's edge folded over the frame's top hoop and laced down with rawhide thongs (a reconstruction)
    m, nt, tc, sp, P = base('rim')
    rho = nt.nodes.new('ShaderNodeVectorMath'); rho.operation = 'LENGTH'
    cxy = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(sp.outputs['X'], cxy.inputs[0]); nt.links.new(sp.outputs['Y'], cxy.inputs[1])
    nt.links.new(cxy.outputs[0], rho.inputs[0])
    arc = op(nt, 'MULTIPLY', op(nt, 'ARCTAN2', sp.outputs['Y'], sp.outputs['X']), rho.outputs['Value'])
    lace = smooth(nt, op(nt, 'SINE', op(nt, 'MULTIPLY', op(nt, 'ADD', arc, op(nt, 'MULTIPLY', sp.outputs['Z'], 0.6)), 2 * math.pi / 0.09)), 0.80, 0.97)
    col = ramp(nt, noise(nt, tc.outputs['Object'], 5.0, 4.0), srgb(46, 34, 24), srgb(82, 60, 41))
    col = mixc(nt, op(nt, 'MULTIPLY', noise(nt, tc.outputs['Object'], 30.0, 3.0), 0.4), col, srgb(70, 58, 44), 'MULTIPLY')
    col = mixc(nt, lace, col, srgb(150, 124, 88))
    nt.links.new(col, P.inputs['Base Color']); P.inputs['Roughness'].default_value = 0.58
    bump(nt, op(nt, 'ADD', lace, op(nt, 'MULTIPLY', noise(nt, tc.outputs['Object'], 120.0, 4.0), 0.3)), 0.6, 0.006, P)
    M['rim'] = m
    # the reeds the boat is filled with (H 1.194): cut stalks laid in bundles, each bundle lying its own way; pale straw, the gaps dark
    m, nt, tc, sp, P = base('reed')
    vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 2.2; vor.inputs['Randomness'].default_value = 0.9
    nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
    sepc = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(vor.outputs['Color'], sepc.inputs[0])
    rot = nt.nodes.new('ShaderNodeVectorRotate'); rot.rotation_type = 'Z_AXIS'
    nt.links.new(tc.outputs['Object'], rot.inputs['Vector']); nt.links.new(op(nt, 'MULTIPLY', sepc.outputs[0], math.pi), rot.inputs['Angle'])
    wv = nt.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'X'
    wv.inputs['Scale'].default_value = 2 * math.pi / (20 * 0.016); wv.inputs['Distortion'].default_value = 2.5
    wv.inputs['Detail'].default_value = 3.0; wv.inputs['Detail Scale'].default_value = 2.0; wv.inputs['Detail Roughness'].default_value = 0.6
    nt.links.new(rot.outputs[0], wv.inputs['Vector'])
    clump = noise(nt, rot.outputs[0], 1.0, 3.0, 0.5, mscale=(16.0, 1.5, 16.0))
    col = ramp(nt, op(nt, 'MULTIPLY_ADD', clump, 0.7, op(nt, 'MULTIPLY', sepc.outputs[1], 0.3)), srgb(132, 110, 70), srgb(222, 200, 142))
    gap = smooth(nt, wv.outputs['Fac'], 0.15, 0.55)
    col = mixc(nt, op(nt, 'MULTIPLY', op(nt, 'SUBTRACT', 1.0, gap), 0.75), col, srgb(64, 52, 34))
    edge = smooth(nt, vor.outputs['Distance'], 0.0, 0.08)
    col = mixc(nt, op(nt, 'MULTIPLY', op(nt, 'SUBTRACT', 1.0, edge), 0.6), col, srgb(70, 58, 38))
    nt.links.new(col, P.inputs['Base Color']); P.inputs['Roughness'].default_value = 0.66
    bump(nt, op(nt, 'ADD', gap, op(nt, 'MULTIPLY', clump, 0.6)), 1.0, 0.012, P)
    M['reed'] = m
    # the casks: palm wood (H 1.194 "casks of palm wood"), staves with a grain running up them
    m, nt, tc, sp, P = base('cask')
    ang = op(nt, 'ARCTAN2', sp.outputs['Y'], sp.outputs['X'])
    stv = op(nt, 'FRACT', op(nt, 'MULTIPLY', ang, 14.0 / (2 * math.pi)))
    joint = smooth(nt, op(nt, 'MULTIPLY', op(nt, 'ABSOLUTE', op(nt, 'SUBTRACT', stv, 0.5)), 2.0), 0.90, 0.98)
    grain = noise(nt, tc.outputs['Object'], 1.0, 6.0, 0.55, mscale=(60.0, 60.0, 5.0))
    col = ramp(nt, grain, srgb(84, 60, 40), srgb(136, 104, 70))
    col = mixc(nt, op(nt, 'MULTIPLY', op(nt, 'FRACT', op(nt, 'MULTIPLY', ang, 3.7)), 0.25), col, srgb(70, 52, 36))
    col = mixc(nt, joint, col, srgb(40, 30, 22))
    nt.links.new(col, P.inputs['Base Color']); P.inputs['Roughness'].default_value = 0.68
    bump(nt, op(nt, 'SUBTRACT', grain, op(nt, 'MULTIPLY', joint, 0.8)), 0.5, 0.004, P)
    M['cask'] = m
    # single reed stalks (curves laid on the heap): straw, each stalk its own shade
    m, nt, out = new_mat('stalk')
    hi = nt.nodes.new('ShaderNodeHairInfo')
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = srgb(150, 128, 84); rp.color_ramp.elements[1].color = srgb(226, 206, 150)
    rp.color_ramp.elements.new(0.18).color = srgb(112, 96, 64)
    nt.links.new(hi.outputs['Random'], rp.inputs['Fac'])
    P = nt.nodes.new('ShaderNodeBsdfPrincipled'); P.inputs['Roughness'].default_value = 0.5
    if 'Sheen Weight' in P.inputs:
        P.inputs['Sheen Weight'].default_value = 0.2
    nt.links.new(rp.outputs['Color'], P.inputs['Base Color']); nt.links.new(P.outputs[0], out.inputs['Surface'])
    M['stalk'] = m
    # hoops of twisted withy round the casks
    M['hoop'] = plain_mat('hoop', srgb(150, 126, 86), rough=0.8, noise=0.4, scale=40.0, bumpk=0.8)


boat_mats()

for _k, _m in M.items():
    if _k != 'flame':
        haze_wrap(_m)
tick('materials')

# ------------------------------------------------------------------ geometry helpers
def obj_from_bm(bm, name, mat):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); COLL.objects.link(ob)
    if isinstance(mat, (list, tuple)):
        for mm in mat:
            me.materials.append(mm)
    else:
        me.materials.append(mat)
    return ob


BOXES = {}


def box(cx, cy, z0, w, d, h, mat, batter=0.0):
    """a box from z0 up h, its sides leaning in by batter (metres per metre of height) on every side"""
    bm = BOXES.setdefault(mat, bmesh.new())
    bw, bd = w / 2, d / 2
    tw, td = max(0.05, bw - batter * h), max(0.05, bd - batter * h)
    vs = [bm.verts.new(p) for p in ((cx - bw, cy - bd, z0), (cx + bw, cy - bd, z0), (cx + bw, cy + bd, z0), (cx - bw, cy + bd, z0),
                                    (cx - tw, cy - td, z0 + h), (cx + tw, cy - td, z0 + h), (cx + tw, cy + td, z0 + h), (cx - tw, cy + td, z0 + h))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([vs[i] for i in f])


def prism(outline, z0, h, mat, batter=0.0):
    """an upright prism over a closed outline (counter-clockwise, seen from above), its sides leaning in by batter"""
    bm = BOXES.setdefault(mat, bmesh.new())
    n = len(outline)
    c = Vector((sum(p[0] for p in outline) / n, sum(p[1] for p in outline) / n, 0))
    bot = [bm.verts.new((p[0], p[1], z0)) for p in outline]
    top = []
    for p in outline:
        v = Vector((p[0], p[1], 0)); d = (v - c); L = d.length
        k = max(0.0, (L - batter * h)) / L if L > 1e-6 else 1.0
        q = c + d * k
        top.append(bm.verts.new((q.x, q.y, z0 + h)))
    bm.faces.new(top)
    bm.faces.new(list(reversed(bot)))
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((bot[i], bot[j], top[j], top[i]))


def flush_boxes():
    for mat, bm in BOXES.items():
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        obj_from_bm(bm, 'parts_' + mat.name, mat)
    BOXES.clear()


# ------------------------------------------------------------------ the river and its banks
GROUND_E, GROUND_W = 4.0, 3.4          # the city's ground over the river on each bank (reconstruction)
X_E, X_W = 57.0, -60.0                 # the faces of the river walls at the bridge: the bridge between them (K: 123 m in all)
# the water itself is laid out around the camera, once the view is known (water.py; below, before the camera)
# the bed under the water: far below, so only the water is seen
box(0, 0, -8.0, 3000, 3000, 0.5, M['earth'])

# the river walls (H 1.180: "a fence of baked bricks runs along each bank"); towers along them (reconstruction after K's Fig. 119)
def river_wall(xface, side, y0, y1, top, thick=8.0, tower_every=19.0, tw=7.0, tp=2.6):
    x0 = xface if side > 0 else xface - thick                 # side > 0: the wall's land side is east (+x)
    box(x0 + thick / 2, (y0 + y1) / 2, -3.0, thick, y1 - y0, top + 3.0, M['brick'], batter=0.0)
    y = y0 + tower_every / 2
    while y < y1:
        if abs(y) > 18.0:                                     # not where the bridge meets the wall
            tx = xface - side * tp / 2
            box(tx, y, -3.0, tp + 0.4, tw, top + 3.0 + 1.6, M['brick'], batter=0.04)
        y += tower_every
    # its parapet: battlements along the river side (reconstruction)
    px = xface + side * 0.6
    y = y0
    while y < y1:
        box(px, y + 0.9, top, 1.2, 1.8, 1.4, M['brick'])
        y += 3.6

class _Ctx:
    pass
CTX = _Ctx(); CTX.M = M; CTX.R = R
CTX.bm = lambda mat: BOXES.setdefault(mat, bmesh.new())
def WB(u, v):
    """the west bank's grid (city.west_bank): u across the streets towards the river, v along them; the origin at the river wall's
    land face where the bridge's street meets it"""
    ca, sa = math.cos(CITY.GRID), math.sin(CITY.GRID)
    return (X_W - CITY.T_WALL + ca * u - sa * v, sa * u + ca * v)


STREET_CAM = WB(-75.0, -72.6) + (GROUND_W + 1.62,)
NEAR = {'quay': (X_W - 2.0, -74.0), 'bridge': (-28.5, -1.6), 'river_ne': (-22.0, -96.0), 'river': (-30.0, -150.0),
        'boat': (-25.0, -138.5), 'palm': (X_E + 30.0, -62.0), 'tower': (264.0, 56.0), 'street': (-120.0, -90.0)}.get(VIEW, (0.0, 0.0))
CTX.near = lambda x, y: math.hypot(x - NEAR[0], y - NEAR[1]) < 260.0
CTX.props = []                                             # places by doors for jars and baskets
CTX.lampspots = []                                         # pegs beside the doors, where a lamp may stand at night
CTX.towerspots = []                                        # the river walls' towers' tops (city.river_wall)
CTX.doorspots = []                                         # the doors: (x, y, outward x, outward y, width, floor, open)
CTX.roofspots = []                                         # on each house's roof, near the parapet over its street
CTX.washspots = []                                         # washing lines on some roofs near the camera (city.py, house())
CTX.open_gates = (-72.0 / math.cos(CITY.GRID),)      # the river gate at the end of the street of the street view stands open
CROSS_V = [-330.0, -265.0, -205.0, -140.0, -72.0, 0.0, 68.0, 136.0, 205.0, 270.0, 340.0, 410.0]
GATES_W = [v / math.cos(CITY.GRID) for v in CROSS_V if abs(v) > 10.0]
GATES_E = [-150.0, -84.0, 80.0, 150.0, 222.0, 300.0]          # the east bank's cross-streets: their places a reconstruction
TOP_E = CITY.river_wall(CTX, X_E, +1, -700, 800, GROUND_E, GATES_E, (-8.3, 8.3))
TOP_W = CITY.river_wall(CTX, X_W, -1, -700, 800, GROUND_W, GATES_W, (-5.5, 5.5))
# over the bridge's west end: an arch through the whole wall for the roadway (reconstruction)
CITY.arch_block(BOXES.setdefault(M['brick_ph'], bmesh.new()), X_W, X_W - CITY.T_WALL, 0.0, 11.0, GROUND_W + 2.2, TOP_W, segs=18)
# the ground behind the walls: the west bank's streets and courts of trodden earth; the east bank's
box(X_E + 8 + 700, 0, -3.0, 1400, 1500, GROUND_E + 3.0, M['earth_ph'])
box(X_W - 8 - 700, 0, -3.0, 1400, 1500, GROUND_W + 3.0, M['street'])
tick('river and walls')

# ------------------------------------------------------------------ the bridge (K)
DECK = GROUND_E                       # the roadway's level, the logs' top (reconstruction: the east bank's ground)
PIER_TOP = DECK - 1.30                 # the piers' stone caps (0.55), the rafters on them (0.45), the logs (0.30)
piers = []
for k in range(1, 8):                  # seven piers, 9 m wide (along x), 9 m apart, 21 m long (along y)
    xe = X_E - 9.0 - 18.0 * (k - 1)    # the pier's east face
    cx = xe - 4.5
    piers.append(cx)
    # the outline of a ship's water-line: a point upstream (north), convex sides, a slightly curved stern
    out = []
    for i in range(25):
        t = i / 24.0                                     # from the stern (south) up the east side to the bow
        y = -10.5 + 21.0 * t
        if t < 0.08:
            hw = 4.5 * (0.86 + 0.14 * math.sin(t / 0.08 * math.pi / 2))
        else:
            hw = 4.5 * math.cos(((t - 0.08) / 0.92) ** 2.2 * math.pi / 2) ** 0.55
        out.append((cx + hw, y))
    out = out + [(2 * cx - p[0], p[1]) for p in reversed(out[1:-1])]
    out = [out[0]] + out[1:]
    pts = []
    seen = set()
    for p in out:
        key = (round(p[0], 4), round(p[1], 4))
        if key not in seen:
            seen.add(key); pts.append(p)
    # order counter-clockwise: east side going north, then west side going south
    east = [p for p in pts if p[0] >= cx - 1e-6]
    west = [p for p in pts if p[0] < cx - 1e-6]
    east.sort(key=lambda p: p[1]); west.sort(key=lambda p: -p[1])
    ring = east + west
    if k < 7:
        prism(ring, -4.0, PIER_TOP + 4.0, M['pier_ph'], batter=0.07)       # "a very marked batter"
        prism([(cx + (p[0] - cx) * 0.93, p[1] * 0.97) for p in ring], PIER_TOP, 0.55, M['capstone_ph'])    # the stone cap (K)
        # the courses of wooden baulks (K): their ends in the faces, 50 cm apart, two courses 2 m apart
        for zc in (0.9, 2.9):
            for yb in [y * 0.5 for y in range(-16, 17)]:
                if abs(yb) < 9.5:
                    for sgn in (-1, 1):
                        hw = 4.5 * math.cos(((yb + 10.5) / 21.0 * 0.92) ** 2.2 * math.pi / 2) ** 0.55 if yb > -10.0 else 4.3
                        box(cx + sgn * (hw - 0.07 * (zc + 4.0)), yb, zc, 0.10, 0.22, 0.22, M['wood'])
# the west end pier on the bank (K: "may have been the end pier on the bank at that side"): its land pier merges into the wall
# the gateway at the east end (K): two massive towers in front, an inner court
for sy in (-1, 1):
    box(X_E + 6.0, sy * 12.5, -3.0, 14.0, 9.0, GROUND_E + 3.0 + 13.0, M['brick_ph'], batter=0.02)
    for k in range(-2, 3):
        CITY.stepped_merlon(BOXES.setdefault(M['brick_ph'], bmesh.new()), X_E - 0.5, sy * 12.5 + k * 1.9, GROUND_E + 13.0, 0.0)
# the inner court's far side: a wall across with its arched inner gate (reconstruction)
CITY.arch_block(BOXES.setdefault(M['brick_ph'], bmesh.new()), X_E + 25.0, X_E + 29.0, 0.0, 7.0, GROUND_E + 5.0, GROUND_E + 11.0, segs=16)
for sy in (-1, 1):
    box(X_E + 27.0, sy * 7.5, GROUND_E, 4.0, 8.0, 11.0, M['brick_ph'])
for sy in (-1, 1):
    box(X_E + 20.0, sy * 9.5, GROUND_E, 14.0, 4.0, 9.5, M['brick_ph'])
# the passage's paving between the towers
box(X_E + 8.0, 0, -3.0, 20.0, 16.0, GROUND_E + 3.0, M['street'])

# by Day: rafters along the bridge on the piers' stone caps (K's inference) and the square-hewn logs laid across them (H 1.186),
# from the west bank's wall to the east bank's gateway; by Night they are taken up (H 1.186). The logs' numbers are drawn by Night
# too, so that the city built after them is the same city by Day and by Night
if not NIGHT:
    for yy in (-3.6, -1.2, 1.2, 3.6):
        box((X_W + X_E) / 2, yy, PIER_TOP + 0.55, X_E - X_W + 1.0, 0.55, 0.45, M['wood'])
n = int((X_E - X_W) / 0.42)
LOGTOP = []                            # (each log's x and the height of its top: for what lies on them)
for i in range(n):
    xx = X_W + (i + 0.5) * ((X_E - X_W) / n)
    a1, a2, a3 = R.uniform(-0.35, 0.35), R.uniform(-0.010, 0.010), R.uniform(-0.035, 0.012)
    a4, a5, a6 = R.uniform(-0.6, 0.6), R.uniform(-0.02, 0.02), R.uniform(-0.008, 0.008)
    LOGTOP.append((xx, 0.40 + a3, PIER_TOP + 1.0 + a2 + 0.30 + a5))
    if not NIGHT:
        CITY.rbox(BOXES.setdefault(M['logs'], bmesh.new()), xx, a1, PIER_TOP + 1.0 + a2, 0.40 + a3, 9.0 + a4, 0.30 + a5, a6)
tick('bridge')

# ------------------------------------------------------------------ the precinct of the tower and the tower
# K (THE PERIBOLOS OF ETEMENANKI): the enclosing wall "almost a square", "for the greater part a double wall, in which uniform broad
# chambers are constructed by means of cross walls"; "all the buildings consisted largely of crude brick"; on the outside "both
# towers and spaces are of the same breadth"; "Two doors in the north and ten elaborate gateways with an inner court and towered
# facade"; "the four at the south are placed at the end of deep recesses formed by the outer wall being carried back, thus forming
# roomy forecourts"; the tower's "crude-brick core ... enclosed in a thick wall of burnt brick"; "a great open stairway which led up
# to the tower from the south". The east side 409 m (K). Reconstruction: the walls' height, their battlements, the gateways'
# places along the south and west sides, the tower's stages, its shrine's form.
PX0, PX1, PY0, PY1 = 112.0, 521.0, 22.0, 431.0
WALL_H = 13.0
WALL_T = 9.0
PW = M['mudplaster_lt']
S_GATES = [PX0 + 70.0, PX0 + 150.0, PX0 + 240.0, PX0 + 330.0]      # the four southern gateways (their places: reconstruction)
REC_W, REC_D = 30.0, 16.0                                          # the forecourts' breadth and depth (reconstruction)
TX, TY = PX0 + 150.0, PY0 + 150.0                                  # the tower, in the southern half, its stair to the south gate
# the south side: wall segments between the recesses, each recess's side walls, the gateway at its back
xa = PX0
for gx in S_GATES:
    box((xa + gx - REC_W / 2) / 2, PY0 + WALL_T / 2, GROUND_E, (gx - REC_W / 2) - xa, WALL_T, WALL_H, PW)
    for sgn in (-1, 1):
        box(gx + sgn * (REC_W / 2 + 2.0), PY0 + (REC_D + WALL_T) / 2, GROUND_E, 4.0, REC_D + WALL_T, WALL_H, PW)
    for sgn in (-1, 1):
        box(gx + sgn * (REC_W / 4 + 2.0 + 1.15), PY0 + REC_D + WALL_T / 2, GROUND_E, REC_W / 2 - 2.3 - 2.0, WALL_T, WALL_H, PW)
    CITY.gateway_south(CTX, gx, PY0 + REC_D, GROUND_E, WALL_H, PW, depth=WALL_T)
    xa = gx + REC_W / 2
box((xa + PX1) / 2, PY0 + WALL_T / 2, GROUND_E, PX1 - xa, WALL_T, WALL_H, PW)
# the other three sides
for (x0, x1, y0, y1) in ((PX0, PX0 + WALL_T, PY0, PY1), (PX0, PX1, PY1 - WALL_T, PY1), (PX1 - WALL_T, PX1, PY0, PY1)):
    box((x0 + x1) / 2, (y0 + y1) / 2, GROUND_E, x1 - x0, y1 - y0, WALL_H, PW)
# the towers on the outer faces: as broad as the spaces between them (6 m and 6 m), slightly projecting
for x in [PX0 + 3.0 + i * 12.0 for i in range(40)]:
    if x < PX1 - 3.0 and all(abs(x - g) > REC_W / 2 + 4.0 for g in S_GATES):
        box(x, PY0 - 0.5, GROUND_E, 6.0, 1.0, WALL_H + 1.4, PW)
for y in [PY0 + 3.0 + i * 12.0 for i in range(40)]:
    if y < PY1 - 3.0:
        box(PX0 - 0.5, y, GROUND_E, 1.0, 6.0, WALL_H + 1.4, PW)
# battlements along the outer faces (reconstruction)
_bmP = BOXES.setdefault(PW, bmesh.new())
for x in [PX0 + 1.2 + i * 2.45 for i in range(170)]:
    if x < PX1 - 1.0 and all(abs(x - g) > REC_W / 2 + 4.0 for g in S_GATES):
        CITY.stepped_merlon(_bmP, x, PY0 + 0.5, GROUND_E + WALL_H, math.pi / 2)
for y in [PY0 + 1.2 + i * 2.45 for i in range(170)]:
    if y < PY1 - 1.0:
        CITY.stepped_merlon(_bmP, PX0 + 0.5, y, GROUND_E + WALL_H, 0.0)
# the Procession Street along the south side (K), from the bridge's gateway: limestone flags in the middle, breccia at the sides (K)
box((X_E + 27.0 + PX1) / 2, 2.0, GROUND_E - 0.2, PX1 - X_E - 27.0, 9.0, 0.25, M['limestone'])
for sgn in (-1, 1):
    box((X_E + 27.0 + PX1) / 2, 2.0 + sgn * 6.5, GROUND_E - 0.2, PX1 - X_E - 27.0, 4.0, 0.24, M['breccia'])
# the tower: its stages of burnt brick round a core of crude brick (K), buttressed; the great open stairway from the south (K);
# the shrine on the last stage (H 1.181 "In the last tower there is a great shrine"). Stages: reconstruction
stages = [(91.0, 33.0), (78.0, 18.0), (60.0, 6.0), (51.0, 6.0), (42.0, 6.0), (33.0, 6.0)]
z = GROUND_E
for i, (s_, h) in enumerate(stages):
    box(TX, TY, z, s_, s_, h, M['tower_ph'], batter=0.03 if i == 0 else 0.0)
    nb = int(s_ / 4.2)
    for j in range(nb):
        o = -s_ / 2 + (j + 0.5) * (s_ / nb)
        for (bx, by, bw, bd) in ((TX + o, TY - s_ / 2 - 0.25, 1.6, 0.5), (TX + o, TY + s_ / 2 + 0.25, 1.6, 0.5),
                                 (TX - s_ / 2 - 0.25, TY + o, 0.5, 1.6), (TX + s_ / 2 + 0.25, TY + o, 0.5, 1.6)):
            box(bx, by, z, bw, bd, h * 0.98, M['tower_ph'])
    z += h
# the shrine: walls round a room, its doorway to the south, battlements (its form: reconstruction)
SHRINE_Z = z
SH = 24.0
# (the walls meet without overlapping: two faces in one plane shade each other black)
for (bx, by, bw, bd) in ((TX, TY + SH / 2 - 1.5, SH - 6.0, 3.0), (TX - SH / 2 + 1.5, TY, 3.0, SH), (TX + SH / 2 - 1.5, TY, 3.0, SH)):
    box(bx, by, z, bw, bd, 13.0, M['whitewash'])
for sgn in (-1, 1):
    box(TX + sgn * (2.4 + (SH / 2 - 3.0 - 2.4) / 2), TY - SH / 2 + 1.5, z, SH / 2 - 3.0 - 2.4, 3.0, 13.0, M['whitewash'])
box(TX, TY - SH / 2 + 1.5, z + 6.0, 4.8, 3.0, 7.0, M['whitewash'])
box(TX, TY, z + 12.5, SH - 6.02, SH - 6.02, 0.4, M['whitewash'])
for k in range(-4, 5):
    for (mx, my, ang) in ((TX + k * 2.6, TY - SH / 2 + 0.5, math.pi / 2), (TX + k * 2.6, TY + SH / 2 - 0.5, math.pi / 2),
                          (TX - SH / 2 + 0.5, TY + k * 2.6, 0.0), (TX + SH / 2 - 0.5, TY + k * 2.6, 0.0)):
        CITY.stepped_merlon(BOXES.setdefault(M['whitewash'], bmesh.new()), mx, my, z + 13.0, ang, depth=0.9)
# the stair on the south: a flight from the court to the first stage's top, broad, between its cheeks
SY0 = TY - 91.0 / 2
for i in range(60):
    box(TX, SY0 - 50.0 + i * (50.0 / 60.0) + 0.42, GROUND_E, 9.0, 0.84, (i + 1) * (33.0 / 60.0), M['tower_ph'])
# its cheeks: walls each side of the flight, their tops following the steps, a parapet's height over them
for sx in (-1, 1):
    for k in range(25):
        yk = SY0 - 50.0 + (k + 0.5) * 2.0
        box(TX + sx * 6.5, yk, GROUND_E, 4.0, 2.0, ((k + 1) * 2.0 / 50.0) * 33.0 + 1.4, M['tower_ph'], batter=0.0)
tick('precinct and tower')

# ------------------------------------------------------------------ the houses of the west bank (city.py: H 1.180, K; plans a reconstruction)
MAIN_U = [-470.0, -410.0, -352.0, -290.0, -232.0, -172.0, -112.0, -54.0, 4.0, 62.0, 120.0]
_gw, COURTS, NH = CITY.west_bank(CTX, GROUND_W, X_W - CITY.T_WALL, -340.0, 440.0, -430.0, CROSS_V, MAIN_U)
print('HOUSES', NH, 'courts', len(COURTS))
tick('houses')
flush_boxes()


def hang_cloth(bm_, p0, u, n, t, w, zl, hang, rr):
    """a cloth thrown over a line: its two halves hang down either side, folding a little, wider apart below"""
    nc, nr = 7, 5
    ph = rr.uniform(0.0, 6.28)
    for side in (1, -1):
        hs = hang * (1.0 if side == 1 else rr.uniform(0.75, 1.0))
        grid = []
        for j in range(nr + 1):
            fz = j / nr; row = []
            for i in range(nc + 1):
                fx = i / nc; along = t + w * fx
                off = side * (0.006 + 0.05 * fz) + 0.022 * fz * math.sin(fx * 9.4 + ph)
                row.append(bm_.verts.new((p0[0] + u[0] * along + n[0] * off, p0[1] + u[1] * along + n[1] * off,
                                          zl - hs * fz + 0.012 * fz * math.sin(fx * 6.0 + ph))))
            grid.append(row)
        for j in range(nr):
            for i in range(nc):
                f_ = bm_.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i])); f_.smooth = True


# washing on the roofs (city.py, house(); a reconstruction): two poles, a line between them, cloths thrown over it
_nw = 0
for (p0_, p1_, zr_, sd_) in CTX.washspots:
    wr_ = random.Random(int(sd_ * 1e9))
    dx_, dy_ = p1_[0] - p0_[0], p1_[1] - p0_[1]; L_ = math.hypot(dx_, dy_)
    if L_ < 0.5:
        continue
    ux_, uy_ = dx_ / L_, dy_ / L_; nx_, ny_ = -uy_, ux_; ang_ = math.atan2(dy_, dx_); zl_ = zr_ + 1.85
    for (qx_, qy_) in (p0_, p1_):
        CITY.rbox(BOXES.setdefault(M['logs'], bmesh.new()), qx_, qy_, zr_, 0.07, 0.07, 1.92, ang_)
    CITY.rbox(BOXES.setdefault(M['logs'], bmesh.new()), (p0_[0] + p1_[0]) / 2, (p0_[1] + p1_[1]) / 2, zl_ - 0.006, L_, 0.012, 0.012, ang_)
    t_ = 0.12
    while t_ < L_ - 0.4:
        w_ = wr_.uniform(0.45, 0.95)
        if t_ + w_ > L_ - 0.1:
            break
        q_ = wr_.random()
        mk_ = 'wash0' if q_ < 0.35 else 'wash1' if q_ < 0.6 else ('wash2', 'wash3', 'wash4')[wr_.randrange(3)]
        hang_cloth(BOXES.setdefault(M[mk_], bmesh.new()), p0_, (ux_, uy_), (nx_, ny_), t_, w_, zl_, wr_.uniform(0.55, 1.05), wr_)
        t_ += w_ + wr_.uniform(0.05, 0.25); _nw += 1
print('WASHING lines', len(CTX.washspots), 'cloths', _nw)
flush_boxes()

def stalk(bm_, x, y, z, L, r, a, bend=0.0, tilt=0.0, segs=4, sides=5):
    """a stalk of straw or reed L long and r thick, lying at angle a about the vertical, its middle at x, y, z, bowed sideways by
    bend: a thin tube, its ends narrower (rbox would widen its top to 4 cm at least)"""
    ca, sa = math.cos(a), math.sin(a)
    ax_ = Vector((ca * math.cos(tilt), sa * math.cos(tilt), math.sin(tilt)))
    sd_ = Vector((-sa, ca, 0.0)); up_ = ax_.cross(sd_).normalized()
    rings = []
    for i in range(segs + 1):
        t = i / segs - 0.5
        c = Vector((x, y, z)) + ax_ * (t * L) + sd_ * (bend * (1.0 - 4.0 * t * t))
        rr = r * (0.7 if i in (0, segs) else 1.0)
        rings.append([bm_.verts.new(c + (sd_ * math.cos(2.0 * math.pi * k / sides) + up_ * math.sin(2.0 * math.pi * k / sides)) * rr)
                      for k in range(sides)])
    for i in range(segs):
        for k in range(sides):
            k2 = (k + 1) % sides
            bm_.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    bm_.faces.new(list(reversed(rings[0]))); bm_.faces.new(rings[-1])


GZ_ST = None                     # (the street view: the height of the street's ground at x, y; set below)
DOORS_ST = []
# the cross street's ground near the camera: trodden earth, uneven, the dust banked against the walls, with sherds and chaff
# (K: "the streets are usually unpaved"; the street's level rose with what was thrown into it; the litter: a reconstruction)
if VIEW == 'street':
    import mathutils.noise as MN
    bmg = bmesh.new()
    U0, U1, VC, HW = -112.0, -18.0, -72.0, 4.6
    nu, nv = int((U1 - U0) / 0.16), int(2 * HW / 0.12)
    _gc = WB((U0 + U1) / 2, VC)
    DOORS_ST = [d for d in CTX.doorspots if math.hypot(d[0] - _gc[0], d[1] - _gc[1]) < (U1 - U0) / 2 + 8.0]
    print('STREET DOORS', len(DOORS_ST), 'open', sum(1 for d in DOORS_ST if d[6]))
    def gz(gx, gy, v_):
        """the street's surface: broad swells, smaller bumps, grit; the dust and litter banked against the walls; a track worn down
        its middle by feet and hooves; before each door a hollow worn down to its threshold, for the street has risen and one steps
        down into the house (K, quoted in city.street_face) (the shapes: a reconstruction)"""
        d_ = abs(v_ - VC) / HW
        bank = 0.16 * (min(1.0, max(0.0, (d_ - 0.55) / 0.45)) ** 1.6)
        track = -0.03 * math.exp(-((v_ - VC - 0.3) / 1.2) ** 2)
        z = (GROUND_W + 0.03 + 0.055 * MN.fractal(Vector((gx * 0.25, gy * 0.25, 0.0)), 0.6, 2.0, 3)
             + 0.025 * MN.fractal(Vector((gx * 0.9, gy * 0.9, 0.3)), 0.6, 2.0, 3)
             + 0.010 * MN.fractal(Vector((gx * 3.0, gy * 3.0, 0.0)), 0.6, 2.0, 3) + bank + track)
        for (dx_, dy_, nx_, ny_, wd_, fl_, op_) in DOORS_ST:
            ex, ey = gx - dx_, gy - dy_
            tn = ex * nx_ + ey * ny_; tr = -ex * ny_ + ey * nx_
            if tn < -0.7 or tn > 1.8 or abs(tr) > wd_ + 1.2:
                continue
            w_ = (max(0.0, 1.0 - max(0.0, tn) / 1.7) ** 1.4) * math.exp(-(tr / (0.5 * wd_ + 0.4)) ** 2)
            zt = fl_ - 0.02
            if z > zt:
                z = z * (1.0 - w_) + zt * w_
        return z
    grid = []
    for i in range(nu + 1):
        u_ = U0 + (U1 - U0) * i / nu
        row = []
        for j in range(nv + 1):
            v_ = VC - HW + 2 * HW * j / nv
            gx, gy = WB(u_, v_)
            row.append(bmg.verts.new((gx, gy, gz(gx, gy, v_))))
        grid.append(row)
    for i in range(nu):
        for j in range(nv):
            bmg.faces.new((grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]))
    obj_from_bm(bmg, 'street_ground', M['street_earth'])
    def GZ_ST(x, y, z0):
        dx_ = x - (X_W - CITY.T_WALL); ca_, sa_ = math.cos(CITY.GRID), math.sin(CITY.GRID)
        u_, v_ = ca_ * dx_ + sa_ * y, -sa_ * dx_ + ca_ * y
        if U0 <= u_ <= U1 and abs(v_ - VC) <= HW:
            return gz(x, y, v_)
        return z0
    # (the draws the street's litter used to take from R, taken again so that everything after it stays as it was)
    for _ in range(700):
        u_ = R.uniform(-104.0, -24.0); v_ = VC + R.uniform(-3.4, 3.4)
        gx, gy = WB(u_, v_)
        if math.hypot(gx - STREET_CAM[0], gy - STREET_CAM[1]) > 45.0:
            continue
        q = R.random()
        for _k in range(3 if (q < 0.45 or 0.85 <= q < 0.93) else (2 if q < 0.85 else 0)):
            R.uniform(0, 1)
    # what the street received (K: the street "serves as the depository of all sorts of rubbish"): sherds of pots, broken mud brick,
    # chaff and straw, the dung of asses; more of it against the walls (the kinds and amounts: a reconstruction)
    LR = random.Random(577)

    def lump(bm_, x, y, z, rx, ry, rz, a):
        # a lump (dung, a clod): a little rounded body, not a box
        mt = Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Diagonal((rx, ry, rz, 1.0))
        bmesh.ops.create_icosphere(bm_, subdivisions=1, radius=1.0, matrix=mt)

    _straw = bmesh.new()
    for _ in range(2600):
        u_ = LR.uniform(-104.0, -24.0); side_ = LR.random()
        # (most of it lies along the walls and in the corners; the middle, where feet and hooves pass, is trodden clearer)
        v_ = VC + (LR.uniform(-2.4, 2.4) if side_ < 0.22 else LR.choice((-1, 1)) * (4.4 - 1.9 * LR.random() ** 1.8))
        q = LR.random(); a_ = LR.uniform(0, math.pi); w_ = LR.random(); e_ = LR.random()
        gx, gy = WB(u_, v_)
        if math.hypot(gx - STREET_CAM[0], gy - STREET_CAM[1]) > 48.0:
            continue
        zz = gz(gx, gy, v_)
        if q < 0.42:      # a sherd of a pot
            CITY.rbox(BOXES.setdefault(M['jar'], bmesh.new()), gx, gy, zz - 0.008, 0.04 + 0.09 * w_, 0.03 + 0.06 * e_, 0.012, a_)
        elif q < 0.70:    # chaff and bits of straw
            stalk(_straw, gx, gy, zz + 0.0012, 0.06 + 0.20 * w_, 0.0022, a_, bend=0.012 * (e_ - 0.5))
        elif q < 0.86:    # a broken brick of mud, or of burnt brick
            mb_ = M['mudbrick'] if e_ < 0.6 else M['brick_ph']
            CITY.rbox(BOXES.setdefault(mb_, bmesh.new()), gx, gy, zz - 0.05, 0.08 + 0.16 * w_, 0.06 + 0.10 * e_, 0.07 + 0.05 * w_, a_)
        elif q < 0.90:    # the dung of an ass
            for t_ in range(3):
                lump(BOXES.setdefault(M['dung'], bmesh.new()), gx + 0.04 * math.cos(a_ + t_ * 2.1), gy + 0.04 * math.sin(a_ + t_ * 2.1),
                     zz + 0.004, 0.028, 0.022, 0.016, a_ + t_)
    bmesh.ops.recalc_face_normals(_straw, faces=_straw.faces); obj_from_bm(_straw, 'straw', M['reedmat'])
    flush_boxes()
    tick('street ground')

# ------------------------------------------------------------------ the palms
import frondgeo as FGM
import numpy as np
FG = {var: [FGM.build(var, s_) for s_ in (7, 11, 19)] for var in FGM.VARIANTS}


def palm_object(seed, name):
    """a palm with real fronds (palmlib.palm3d, frondgeo): its trunk, frond bases and strands from palmlib's lists, its fronds from
    arrays; one mesh, built straight from arrays (a crown holds some three hundred thousand points)"""
    m, H, fronds = PL.palm3d(seed, FG)
    P0 = np.array(m.p, dtype=np.float64); tris = np.array(m.idx, dtype=np.int64).reshape(-1, 3)
    part = np.array(m.part, dtype=np.int64); uv0 = np.array(m.uv, dtype=np.float64)
    nv0 = len(P0)
    Vs, Fs, Cs = [], [], []
    off = nv0
    for pts, g in fronds:
        Vs.append(pts); Fs.append(g['f'] + off); Cs.append(g['col']); off += len(pts)
    V = np.concatenate([P0] + Vs)
    V = np.stack([V[:, 0], -V[:, 2], V[:, 1]], axis=1)          # y up (palmlib) to z up
    quads = np.concatenate(Fs)
    nt_, nq = len(tris), len(quads)
    loop_v = np.concatenate([tris.ravel(), quads.ravel()]).astype(np.int32)
    starts = np.concatenate([np.arange(nt_) * 3, nt_ * 3 + np.arange(nq) * 4]).astype(np.int32)
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel())
    me.loops.add(len(loop_v)); me.loops.foreach_set('vertex_index', loop_v)
    me.polygons.add(nt_ + nq); me.polygons.foreach_set('loop_start', starts)
    me.update(calc_edges=True)
    for mm in (M['trunk'], M['frond'], M['boots'], M['flowers'], M['frond3d']):
        me.materials.append(mm)
    mi = np.concatenate([part[tris[:, 0]], np.full(nq, 4)]).astype(np.int32)
    me.polygons.foreach_set('material_index', mi)
    me.polygons.foreach_set('use_smooth', np.ones(nt_ + nq, dtype=bool))
    uvl = me.uv_layers.new(name='UVMap')
    uvv = np.concatenate([uv0, np.zeros((len(V) - nv0, 2))])
    uvl.data.foreach_set('uv', uvv[loop_v].astype(np.float32).ravel())
    col = np.concatenate([np.full((nv0, 3), 0.5)] + Cs)
    ca = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT')
    ca.data.foreach_set('color', np.concatenate([col, np.ones((len(col), 1))], axis=1).astype(np.float32).ravel())
    me.validate(); me.update()
    print('PALM', name, 'fronds', len(fronds), 'points', len(V), 'faces', nt_ + nq)
    ob = bpy.data.objects.new(name, me)
    return ob, H


PALMS = [palm_object(2000 + i * 13, 'palm%d' % i) for i in range(8)]
pcoll = bpy.data.collections.new('palm_variants'); SC.collection.children.link(pcoll)
for ob, H in PALMS:
    pcoll.objects.link(ob)
pcoll.hide_render = True; pcoll.hide_viewport = True


def plant(x, y, z):
    ob, H = PALMS[R.randrange(len(PALMS))]
    inst = bpy.data.objects.new('p', ob.data)
    inst.location = (x, y, z); inst.rotation_euler = (0, 0, R.uniform(0, 2 * math.pi))
    s = R.uniform(0.85, 1.12); inst.scale = (s, s, s)
    COLL.objects.link(inst)

# gardens on the west bank between the wall and the houses, and in their courts; on the east bank before the precinct
# the west bank: one in some of the houses' courts (reconstruction)
for (cx_, cy_, cu_, cv_) in COURTS:
    if min(cu_, cv_) > 4.5 and R.random() < 0.45:
        plant(cx_ + R.uniform(-0.6, 0.6), cy_ + R.uniform(-0.6, 0.6), GROUND_W)
for i in range(28):
    plant(R.uniform(X_E + 30.0, PX0 - 10.0), R.uniform(PY0 + 10.0, 430), GROUND_E)
for i in range(30):
    plant(R.uniform(X_E + 30.0, 540.0), R.uniform(-330, -30), GROUND_E)
# for the close view of the palms: three standing near the camera
if VIEW == 'palm':
    for (px, py) in ((X_E + 34.0, -44.0), (X_E + 24.0, -36.0), (X_E + 44.0, -30.0)):
        plant(px, py, GROUND_E)
# far groves beyond, to the horizon
for i in range(260):
    a = R.uniform(0, 2 * math.pi); r = R.uniform(700, 1400)
    plant(math.cos(a) * r, math.sin(a) * r, GROUND_W)
tick('palms')

# ------------------------------------------------------------------ the round boats (H 1.194): hide over willow, round as a shield
BOATS = []
BOATMEN_BLEND = '/tmp/claude-0/s/927226695634/scratchpad/bab/people/boatmen.blend'
DONKEY_GLB = '/tmp/claude-0/s/927226695634/scratchpad/bab/assets/donkey/m_258569ef.glb'   # "Donkey in Profile", iRahulRajput, CC BY 4.0


def lathe_into(bm, profile, seg, cx=0.0, cy=0.0, z0=0.0, mi=0, smooth=True):
    """a surface turned about the vertical through (cx, cy) from (radius, height) points, bottom to top, added to bm with material
    slot mi; the fans to the axis stay flat (the ends of a cask), the rest smooth"""
    rows = []
    for (rr, zz) in profile:
        if rr < 1e-4:
            rows.append([bm.verts.new((cx, cy, z0 + zz))])
        else:
            rows.append([bm.verts.new((cx + rr * math.cos(2 * math.pi * k / seg), cy + rr * math.sin(2 * math.pi * k / seg), z0 + zz))
                         for k in range(seg)])
    for j in range(len(rows) - 1):
        A, B = rows[j], rows[j + 1]
        for k in range(seg):
            if len(A) == 1:
                f = bm.faces.new((A[0], B[k], B[(k + 1) % seg])); f.smooth = False
            elif len(B) == 1:
                f = bm.faces.new((A[k], B[0], A[(k + 1) % seg])); f.smooth = False
            else:
                f = bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k])); f.smooth = smooth
            f.material_index = mi
    return bm


def lathe(profile, seg, cx, cy, z0=0.0):
    return lathe_into(bmesh.new(), profile, seg, cx, cy, z0)


def ring_into(bm, R_, rt, z, seg=48, sides=8, cx=0.0, cy=0.0, mi=0):
    """a tube of radius rt round a circle of radius R_ at height z"""
    rows = []
    for k in range(seg):
        a0 = 2 * math.pi * k / seg
        c = Vector((cx + R_ * math.cos(a0), cy + R_ * math.sin(a0), z)); rad = Vector((math.cos(a0), math.sin(a0), 0))
        rows.append([bm.verts.new(c + rad * (rt * math.cos(2 * math.pi * q / sides)) + Vector((0, 0, rt * math.sin(2 * math.pi * q / sides))))
                     for q in range(sides)])
    for k in range(seg):
        A, B = rows[k], rows[(k + 1) % seg]
        for q in range(sides):
            f = bm.faces.new((A[q], A[(q + 1) % sides], B[(q + 1) % sides], B[q])); f.smooth = True; f.material_index = mi


def placed(ob, x, y, z=0.0, rz=0.0):
    ob.location = (x, y, z); ob.rotation_euler = (0.0, 0.0, rz)
    return ob


# the men (bab/people/boatmen.py: MPFB 2 bodies on the MakeHuman CC0 assets) and the ass, kept out of the scene and set in as instances
CREW, MEN_SIDE, DONKEY = [], {0: -1, 1: 1, 2: 1, 3: -1}, None


def wrap_new_materials(colls):
    for c in colls:
        for o in c.all_objects:
            if o.type != 'MESH':
                continue
            for slot in o.material_slots:
                mm = slot.material
                if mm is None or mm.get('hazed') or not mm.use_nodes:
                    continue
                outs = [n for n in mm.node_tree.nodes if n.bl_idname == 'ShaderNodeOutputMaterial']
                if outs and outs[0].inputs['Surface'].is_linked:
                    haze_wrap(mm); mm['hazed'] = True


if os.path.exists(BOATMEN_BLEND):
    with bpy.data.libraries.load(BOATMEN_BLEND, link=False) as (src, dst):
        dst.collections = sorted(c for c in src.collections if c.startswith('boatman_'))
    CREW = list(dst.collections)
if os.path.exists(DONKEY_GLB):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=DONKEY_GLB)
    new_obs = [o for o in bpy.data.objects if o not in before]
    DONKEY = bpy.data.collections.new('donkey')
    for o in new_obs:
        for uc in list(o.users_collection):
            uc.objects.unlink(o)
        DONKEY.objects.link(o)
    bpy.context.view_layer.update()
    lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in new_obs:
        if o.type == 'MESH':
            for cb in o.bound_box:
                w_ = o.matrix_world @ Vector(cb); lo = Vector(map(min, lo, w_)); hi = Vector(map(max, hi, w_))
    DONKEY.instance_offset = ((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z)      # its hooves at the instance's origin
    print('DONKEY', [round(v, 2) for v in lo], [round(v, 2) for v in hi])
wrap_new_materials(CREW + ([DONKEY] if DONKEY else []))


def instance(coll, x, y, z, rz, name):
    e = bpy.data.objects.new(name, None); e.instance_type = 'COLLECTION'; e.instance_collection = coll
    COLL.objects.link(e); return placed(e, x, y, z, rz)


# the reeds heaped over the rim towards the middle ("filled with reeds"): radius as a share of the boat's, height over the water
MOUND = [(0.90, 0.30), (0.80, 0.44), (0.60, 0.58), (0.35, 0.66), (0.0, 0.70)]


def mound_z(rho, r):
    pts = [(a * r, z) for a, z in MOUND]
    for (r0, z0_), (r1, z1_) in zip(pts, pts[1:]):
        if r1 <= rho <= r0:
            t = (r0 - rho) / max(r0 - r1, 1e-6); return z0_ + (z1_ - z0_) * t
    return pts[0][1] if rho > pts[0][0] else pts[-1][1]


def reed_strands(r, heap, count, name):
    """cut reeds laid on the heap in bundles (cells of about half a metre, each lying its own way), 0.5 to 1.4 m long, 5 to 7 mm
    thick, a little arched; heap(lx, ly) gives the heap's height there"""
    cells = {}
    cv = bpy.data.hair_curves.new(name)
    sizes = [4] * count
    cv.add_curves(sizes)
    pos = cv.attributes['position'].data
    rad = cv.attributes.get('radius') or cv.attributes.new('radius', 'FLOAT', 'POINT')
    k = 0
    for i in range(count):
        while True:
            lx, ly = R.uniform(-0.86 * r, 0.86 * r), R.uniform(-0.86 * r, 0.86 * r)
            if lx * lx + ly * ly < (0.84 * r) ** 2:
                break
        key = (int(math.floor(lx / 0.5)), int(math.floor(ly / 0.5)))
        if key not in cells:
            cells[key] = R.uniform(0, math.pi)
        a_ = cells[key] + math.radians(R.uniform(-9, 9))
        L = R.uniform(0.5, 1.4); dx_, dy_ = math.cos(a_) * L, math.sin(a_) * L
        lift = R.uniform(0.004, 0.03); arch = R.uniform(0.0, 0.03); rr_ = R.uniform(0.0025, 0.0035)
        for j in range(4):
            t_ = j / 3.0 - 0.5
            px, py = lx + dx_ * t_, ly + dy_ * t_
            rho_ = math.hypot(px, py)
            if rho_ > 0.90 * r:                       # never over the rim
                px, py = px * 0.90 * r / rho_, py * 0.90 * r / rho_
            pos[k].vector = (px, py, heap(px, py) + lift + arch * (1 - 4 * t_ * t_))
            rad.data[k].value = rr_
            k += 1
    ob = bpy.data.objects.new(name, cv); COLL.objects.link(ob)
    cv.materials.append(M['stalk'])
    return ob


def round_boat(x, y, r, psi, idx, cargo=True):
    """the hull a bowl of hide, its sides nearly upright and drawn in a little at the rim (a frame of willow under it), about 0.35 m of
    it above the water; a thick rim of willow rods; the reeds it is filled with heaped a little; the palm-wood casks stood on them;
    two men standing, each with a paddle, and a live ass, two in the larger boats (H 1.194). Local +x (turned by psi) is the side
    kept clear for the men and the ass."""
    c, s_ = math.cos(psi), math.sin(psi)
    W = lambda lx, ly: (x + c * lx - s_ * ly, y + s_ * lx + c * ly)
    bm = bmesh.new()
    # a bowl: widest at the water, its side curving in to the rim (as the round boats of the Euphrates and Tigris are built)
    hull = [(0.0, -0.95), (0.35 * r, -0.92), (0.62 * r, -0.84), (0.82 * r, -0.66), (0.94 * r, -0.42), (0.995 * r, -0.15),
            (1.0 * r, 0.0), (0.985 * r, 0.13), (0.955 * r, 0.24), (0.915 * r, 0.33)]
    lathe_into(bm, hull, 64, mi=0)
    ring_into(bm, 0.915 * r, 0.06, 0.35, seg=96, sides=10, mi=1)                # the rim: bundled willow rods, 6 cm thick
    if cargo:
        # the reeds: the profile drawn finer, and the heap made uneven round the boat
        prof = []
        for (a0, z0_), (a1, z1_) in zip(MOUND, MOUND[1:]):
            for t_ in (0.0, 0.34, 0.67):
                prof.append(((a0 + (a1 - a0) * t_) * r, z0_ + (z1_ - z0_) * t_))
        prof.append((0.0, MOUND[-1][1]))
        v0 = len(bm.verts)
        lathe_into(bm, prof, 48, mi=2)
        bm.verts.ensure_lookup_table()
        ph1, ph2 = R.uniform(0, 6.28), R.uniform(0, 6.28)

        def heap(lx, ly):
            rho_ = math.hypot(lx, ly); th_ = math.atan2(ly, lx)
            k_ = math.sin(math.pi * min(1.0, rho_ / (0.90 * r)))
            return mound_z(rho_, r) + k_ * (0.05 * math.sin(3 * th_ + ph1) + 0.025 * math.sin(7 * th_ + ph2))
        for v in bm.verts[v0:]:
            v.co.z = heap(v.co.x, v.co.y) - 0.015
    placed(obj_from_bm(bm, 'boat', [M['hide'], M['rim'], M['reed']]), x, y, 0.0, psi)
    BOATS.append((x, y, r))
    if cargo:
        n_st = int(1100 * r * r) if idx < 2 else int(260 * r * r)      # the two near boats in full, the rest lighter
        placed(reed_strands(r, heap, n_st, 'reeds%d' % idx), x, y, 0.0, psi)
    if not cargo:
        return
    two = r >= 2.8
    dx = (0.10 * r, 0.36 * r) if two else (0.27 * r,)
    # the casks: palm wood, swelling at the middle, in a cluster on the far side (the ass and the men on the near side)
    px_max = min(dx) - 0.30 - 0.25 - 0.05
    n = max(3, int(r * r * 0.9))
    spots, tries = [], 0
    while len(spots) < n and tries < 600:
        tries += 1
        a_ = R.uniform(0, 2 * math.pi); d_ = R.uniform(0.0, r * 0.66)
        lx, ly = math.cos(a_) * d_, math.sin(a_) * d_
        if lx > px_max or any((lx - qx) ** 2 + (ly - qy) ** 2 < 0.52 ** 2 for qx, qy in spots):
            continue
        spots.append((lx, ly))
        hgt = R.uniform(0.62, 0.78); rad = R.uniform(0.20, 0.25)
        prof = [(0.0, 0.0), (rad * 0.86, 0.0)] + [(rad * (0.86 + 0.14 * math.sin(math.pi * i / 6)), hgt * i / 6) for i in range(1, 6)] + \
               [(rad * 0.86, hgt), (0.0, hgt)]
        cb = bmesh.new(); lathe_into(cb, prof, 18, mi=0)
        for t_ in (0.17, 0.83):
            rr_ = rad * (0.86 + 0.14 * math.sin(math.pi * t_)) + 0.008
            ring_into(cb, rr_, 0.011, hgt * t_, seg=24, sides=6, mi=1)
        wx, wy = W(lx, ly)
        ob_ = placed(obj_from_bm(cb, 'cask', [M['cask'], M['hoop']]), wx, wy, mound_z(d_, r) - 0.05, R.uniform(0, 6.28))
        ob_.rotation_euler.x = math.radians(R.uniform(-4, 4)); ob_.rotation_euler.y = math.radians(R.uniform(-4, 4))
    # the ass (or two), standing along the boat on the reeds
    if DONKEY is not None:
        for j, ax_ in enumerate(dx):
            wx, wy = W(ax_, R.uniform(-0.08, 0.08))
            head = math.pi / 2 if R.random() < 0.5 else -math.pi / 2
            instance(DONKEY, wx, wy, mound_z(abs(ax_), r) - 0.03, psi + head + math.radians(R.uniform(-10, 10)), 'ass%d_%d' % (idx, j))
    # the two men at the rim on the clear side, facing along it, the paddle over the side (one drawing, one thrusting)
    if CREW:
        pair = ((0, 1), (3, 2))[idx % 2]
        for man, phi_deg in zip(pair, (-38.0, 38.0)):
            if man >= len(CREW):
                continue
            phi = math.radians(phi_deg + R.uniform(-4, 4)); rho = 0.75 * r
            lx, ly = rho * math.cos(phi), rho * math.sin(phi)
            th = phi + math.pi if MEN_SIDE[man] < 0 else phi
            wx, wy = W(lx, ly)
            instance(CREW[man], wx, wy, mound_z(rho, r) - 0.02, psi + th, 'boatman%d_%d' % (idx, man))


BOAT_SPOTS = ((X_W + 6.3, -72.4, 2.0, 180.0), (-19.7, -130.6, 2.2, 255.0), (-22.3, -95.5, 3.0, 200.0), (-30.0, 80.0, 2.6, None), (-12.0, 150.0, 3.4, None),
              (10.0, -90.0, 2.2, None), (-45.0, -40.0, 3.0, None), (25.0, 230.0, 4.2, None), (X_W + 6.0, -146.0, 2.4, 300.0),
              (X_W + 6.5, 66.0, 2.8, None), (X_W + 5.0, 160.0, 2.0, None))
for _i, (bx, by, br_, bpsi) in enumerate(BOAT_SPOTS):
    round_boat(bx, by, br_, math.radians(bpsi if bpsi is not None else R.uniform(0, 360)), _i)
flush_boxes()
tick('boats')

# ------------------------------------------------------------------ light: Day the sun of an afternoon in spring; Night the moon and lamps
def sun_euler(elev, az):
    """a sun lamp's rotation for light from the bearing az (degrees clockwise from north) at elev degrees over the horizon: the lamp
    shines down its own -z; tilted about x by (90 - elev) it shines towards +y (north), so turned about z by -(az + 180) it shines
    away from az"""
    return Euler((math.radians(90.0 - elev), 0.0, -math.radians((az + 180.0) % 360.0)), 'XYZ')


world = bpy.data.worlds.new('world'); SC.world = world; world.use_nodes = True
wn = world.node_tree; bg = wn.nodes['Background']
if not NIGHT:
    # the photographed sky of La Citadelle (Poly Haven, Kloofendal 48d Partly Cloudy, CC0), its sun taken out (world/ph/hdri/
    # sky_nosun.exr; sky.json holds the sun's place and light as measured in the photograph), turned about the vertical so its sun
    # stands at our bearing; the sun itself is the lamp, at the light measured from the photograph's sun, warmer for its low height
    PHS = '/tmp/claude-0/s/927226695634/scratchpad/world/ph/hdri'
    SKYJ = json.load(open(os.path.join(PHS, 'sky.json')))
    env = wn.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(PHS, 'sky_nosun.exr'))
    tcw = wn.nodes.new('ShaderNodeTexCoord'); mpw = wn.nodes.new('ShaderNodeMapping'); mpw.vector_type = 'VECTOR'
    mpw.inputs['Rotation'].default_value = (0, 0, math.radians(SUN_AZ - SKYJ['sun_azimuth']))
    wn.links.new(tcw.outputs['Generated'], mpw.inputs['Vector']); wn.links.new(mpw.outputs['Vector'], env.inputs['Vector'])
    wn.links.new(env.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.0
    E = SKYJ['sun_irradiance_rgb']; Esun = 0.2126 * E[0] + 0.7152 * E[1] + 0.0722 * E[2]
    sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = Esun; sun.angle = math.radians(0.53)
    sun.color = (1.0, 0.80, 0.58)
    so = bpy.data.objects.new('sun', sun); COLL.objects.link(so)
    so.rotation_euler = sun_euler(SUN_EL, SUN_AZ)
else:
    bg.inputs[0].default_value = srgb(14, 19, 34); bg.inputs[1].default_value = 1.0
    moon = bpy.data.lights.new('moon', 'SUN'); moon.energy = 0.20; moon.angle = math.radians(0.52); moon.color = (0.74, 0.82, 1.0)
    mo = bpy.data.objects.new('moon', moon); COLL.objects.link(mo)
    mo.rotation_euler = sun_euler(42.0, 215.0)
    # lamps: on the gate's towers, along the east wall's top, in the precinct's gates, a few in the houses' courts
    def lamp(x, y, z, k=1.0, dish=False, soft=0.10):
        """a light with its small flame; dish: set on the ground in an open clay lamp (the lamps: a reconstruction; H 1.193: the
        Babylonians' only oil was sesame oil)"""
        L = bpy.data.lights.new('lamp', 'POINT'); L.energy = 420.0 * k; L.color = (1.0, 0.62, 0.30); L.shadow_soft_size = soft
        lo = bpy.data.objects.new('lamp', L); lo.location = (x, y, z + 0.07); COLL.objects.link(lo)
        f = bmesh.new(); bmesh.ops.create_uvsphere(f, u_segments=8, v_segments=6, radius=0.022 if dish else 0.05)
        bmesh.ops.scale(f, vec=(1.0, 1.0, 1.9), verts=f.verts)
        bmesh.ops.translate(f, verts=f.verts, vec=(x, y, z + 0.06))
        fo = obj_from_bm(f, 'flame', M['flame']); fo.visible_shadow = False
        if dish:
            d = bmesh.new()
            prof = [(0.0, 0.0), (0.05, 0.0), (0.075, 0.02), (0.08, 0.04), (0.065, 0.045), (0.0, 0.03)]
            rows = [[d.verts.new((x + r_ * math.cos(2 * math.pi * q / 16), y + r_ * math.sin(2 * math.pi * q / 16), z + z_))
                     for q in range(16)] for (r_, z_) in prof]
            for j_ in range(len(rows) - 1):
                for q in range(16):
                    d.faces.new((rows[j_][q], rows[j_][(q + 1) % 16], rows[j_ + 1][(q + 1) % 16], rows[j_ + 1][q]))
            obj_from_bm(d, 'lampdish', M['jar'])
    for sy in (-1, 1):
        lamp(X_E + 0.6, sy * 9.0, GROUND_E + 6.6)
    for yy in range(-300, 420, 38):
        if abs(yy) > 20:
            lamp(X_E + 1.0, yy, GROUND_E + 2.2, 0.6)
    for gx in S_GATES:
        for sx in (-1, 1):
            lamp(gx + sx * 6.0, PY0 + REC_D - 3.5, GROUND_E + 3.0)
    # a light inside the shrine on the top, seen through its doorway; two lamps on the ends of the stair's cheeks (reconstruction)
    lamp(TX, TY - SH / 2 + 7.0, SHRINE_Z + 2.0, 3.0)
    for sx in (-1, 1):
        lamp(TX + sx * 6.5, SY0 - 50.0 - 1.4, GROUND_E, 0.16, dish=True)
    NLR = random.Random(193)                                # the far lamps' own numbers (H 1.193: sesame oil)
    for i in range(26):
        lamp(NLR.uniform(-400, X_W - 25), NLR.uniform(-300, 400), GROUND_W + NLR.choice((7.2, 10.2, 3.0)), 0.5)
    # the stars and the night sky's glow: a faint noise of points in the background
    tc = wn.nodes.new('ShaderNodeTexCoord'); vo = wn.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 900.0
    wn.links.new(tc.outputs['Generated'], vo.inputs['Vector'])
    ramp = wn.nodes.new('ShaderNodeMapRange'); ramp.inputs['From Min'].default_value = 0.0; ramp.inputs['From Max'].default_value = 0.02
    ramp.inputs['To Min'].default_value = 3.0; ramp.inputs['To Max'].default_value = 0.0
    wn.links.new(vo.outputs['Distance'], ramp.inputs['Value'])
    add = wn.nodes.new('ShaderNodeMix'); add.data_type = 'RGBA'; add.blend_type = 'ADD'; add.inputs['Factor'].default_value = 1.0
    # the night sky: deep blue overhead, lighter towards the horizon (the glow of the plain), the stars added
    sep = wn.nodes.new('ShaderNodeSeparateXYZ'); wn.links.new(tc.outputs['Generated'], sep.inputs['Vector'])
    grad = wn.nodes.new('ShaderNodeMapRange'); grad.inputs['From Min'].default_value = 0.0; grad.inputs['From Max'].default_value = 0.45
    wn.links.new(sep.outputs['Z'], grad.inputs['Value'])
    skyc = wn.nodes.new('ShaderNodeValToRGB')
    skyc.color_ramp.elements[0].color = srgb(30, 40, 66); skyc.color_ramp.elements[1].color = srgb(7, 10, 22)
    wn.links.new(grad.outputs[0], skyc.inputs['Fac'])
    wn.links.new(skyc.outputs['Color'], add.inputs[6])
    wn.links.new(ramp.outputs[0], add.inputs[7]); wn.links.new(add.outputs[2], bg.inputs[0])
tick('light')

# ------------------------------------------------------------------ the camera and the render
VIEWS = {
    # from the west bank's wall top, looking east-north-east across the river: the bridge, the east bank's gate, the tower beyond
    # standing on the landing of a river gate (H 1.180) of the west bank, at the water, looking north-east: the bridge, the east
    # bank's wall and gateway, the tower beyond
    'quay': ((X_W + 1.5, -76.2, 0.55 + 1.65), (90 - 3.0, 0, -33.0), 72.0),
    # on the bridge, a third of the way over from the west bank, looking east along it: the people crossing, the east bank's
    # gateway at its end, the tower beyond to the left
    # (by night the logs are taken up, H 1.186: the view stands on the stone of the fifth pier)
    'bridge': ((piers[4], -1.6, (DECK if not NIGHT else PIER_TOP + 0.55) + 1.62), (90 - 0.5, 0, -86.0), 66.0),
    # seated in a round boat on the river below the bridge, looking north-east: the piers, the east gateway, the tower beyond
    'river_ne': ((-22.0, -96.0, 1.35), (90 + 2.5, 0, -40.0), 58.0),
    # seated in a round boat in mid-river below the bridge, looking up the river (bearing 15): the east bank's wall in the low sun
    # on the right, the west bank's in shade on the left, the bridge across, the tower beyond on the right
    'river': ((-30.0, -150.0, 1.35), (90 + 2.0, 0, -15.0), 66.0),
    # close to the nearest round boat, to judge it
    'boat': ((-25.0, -138.5, 2.1), (90 - 8.0, 0, -34.0), 38.0),
    # on the east bank among palms, looking north (a close view to judge the fronds)
    'palm': ((X_E + 30.0, -62.0, GROUND_E + 1.65), (90 + 12.0, 0, 0.0), 60.0),
    # at the precinct's south gate, the tower ahead
    # in the principal court, inside the southern gateway on the tower's axis, looking up the great stairway (K) to the shrine
    'tower': ((PX0 + 150.0 + 2.5, PY0 + 34.0, GROUND_E + 1.65), (90 + 16.0, 0, 0.0), 76.0),
    # in the street behind the west bank's river wall, looking north along it: houses on the left, the wall on the right, palms
    # in a cross street of the west bank, looking east along it to its gate in the river wall (H 1.180: "the cross-streets which
    # lead to the river"; at the end of each a gate of bronze), open, the river and the east bank beyond
    'street': (STREET_CAM, (90 + 1.0, 0, -74.0), 62.0),
}
pos, rot, fov = VIEWS[VIEW]

# the bridge by Day: what the crossing leaves on the logs (a reconstruction): the dung of the asses, straw, chaff; most of it pushed
# to the sides and lodged in the gaps between the logs, a little in the middle where hooves and feet pass
if VIEW == 'bridge' and not NIGHT:
    import numpy as np
    BR_ = random.Random(1186); _bs = bmesh.new(); _bd = BOXES.setdefault(M['dung'], bmesh.new()); _nb = 0
    _lx = np.array([t[0] for t in LOGTOP])
    for _ in range(9000):
        x_ = BR_.uniform(X_W + 1.0, X_E - 1.0)
        y_ = BR_.uniform(-1.2, 1.2) if BR_.random() < 0.3 else BR_.choice((-1, 1)) * (4.3 - 2.4 * BR_.random() ** 1.6)
        q_, a_, w_ = BR_.random(), BR_.uniform(0.0, math.pi), BR_.random()
        if math.hypot(x_ - pos[0], y_ - pos[1]) > 40.0:
            continue
        j_ = int(np.argmin(np.abs(_lx - x_)))
        if abs(_lx[j_] - x_) > LOGTOP[j_][1] / 2 - 0.02:     # in a gap between two logs: chaff lodged there
            if q_ < 0.5:
                stalk(_bs, x_, y_, LOGTOP[j_][2] - 0.012, 0.05 + 0.12 * w_, 0.0022, math.pi / 2 + BR_.gauss(0.0, 0.3))
            continue
        zt_ = LOGTOP[j_][2]
        if q_ < 0.62:       # straw and chaff
            stalk(_bs, x_, y_, zt_ + 0.0012, 0.06 + 0.22 * w_, 0.0022, a_, bend=0.012 * (BR_.random() - 0.5))
        elif q_ < 0.70:     # the dung of an ass
            for t_ in range(3):
                mt = (Matrix.Translation((x_ + 0.04 * math.cos(a_ + t_ * 2.1), y_ + 0.04 * math.sin(a_ + t_ * 2.1), zt_ + 0.006)) @
                      Matrix.Rotation(a_ + t_, 4, 'Z') @ Matrix.Diagonal((0.028, 0.022, 0.016, 1.0)))
                bmesh.ops.create_icosphere(_bd, subdivisions=1, radius=1.0, matrix=mt)
        _nb += 1
        if _nb >= 900:
            break
    print('DECK LITTER', _nb)
    bmesh.ops.recalc_face_normals(_bs, faces=_bs.faces); obj_from_bm(_bs, 'deckstraw', M['reedmat'])
    flush_boxes()


# ------------------------------------------------------------------ smoke from the courts, by Day (a reconstruction: K, "all business is
# carried on in the open air, in the courts"; the cooking fires there): thin wisps drifting to the south-east
def smoke_material():
    m = bpy.data.materials.new('smoke'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); pv = nt.nodes.new('ShaderNodeVolumePrincipled')
    pv.inputs['Color'].default_value = (0.62, 0.62, 0.65, 1.0); pv.inputs['Anisotropy'].default_value = 0.3
    nt.links.new(pv.outputs[0], out.inputs['Volume'])
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    oi = nt.nodes.new('ShaderNodeObjectInfo')

    def mth(op, a, b=None, clamp=False):
        n_ = nt.nodes.new('ShaderNodeMath'); n_.operation = op; n_.use_clamp = clamp
        for i_, v_ in enumerate((a, b)):
            if v_ is None:
                continue
            if isinstance(v_, (int, float)):
                n_.inputs[i_].default_value = v_
            else:
                nt.links.new(v_, n_.inputs[i_])
        return n_.outputs[0]
    X, Y, Z = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    xs = mth('SUBTRACT', X, mth('MULTIPLY', mth('MULTIPLY', Z, Z), 0.18))           # the drift: bent over by the wind as it rises
    r = mth('ADD', mth('MULTIPLY', Z, 0.05), 0.012)                                  # wider as it rises (all in heights of the column)
    rad = mth('DIVIDE', mth('SQRT', mth('ADD', mth('MULTIPLY', xs, xs), mth('MULTIPLY', Y, Y))), r)
    core = mth('POWER', mth('SUBTRACT', 1.0, rad, clamp=True), 1.6)
    fade = mth('MULTIPLY', mth('MULTIPLY', Z, 12.0, clamp=True), mth('POWER', mth('SUBTRACT', 1.0, Z, clamp=True), 1.4))
    cv = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(mth('MULTIPLY', xs, 18.0), cv.inputs[0]); nt.links.new(mth('MULTIPLY', Y, 18.0), cv.inputs[1])
    nt.links.new(mth('MULTIPLY', Z, 7.0), cv.inputs[2])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'; nz.inputs['Detail'].default_value = 5.0
    nz.inputs['Roughness'].default_value = 0.55; nt.links.new(cv.outputs[0], nz.inputs['Vector'])
    nt.links.new(mth('MULTIPLY', oi.outputs['Random'], 50.0), nz.inputs['W'])
    nn = mth('MULTIPLY', mth('SUBTRACT', nz.outputs['Fac'], 0.38), 2.6, clamp=True)
    dens = mth('MULTIPLY', mth('MULTIPLY', mth('MULTIPLY', core, fade), nn), 0.6)
    nt.links.new(dens, pv.inputs['Density'])
    return m


if not NIGHT:
    SMOKE_M = smoke_material()
    SR = random.Random(1193)
    _vb = -rot[2]                                                       # the camera's bearing
    _cand = []
    for (cx_, cy_, cu_, cv_) in COURTS:
        d_ = math.hypot(cx_ - pos[0], cy_ - pos[1])
        b_ = math.degrees(math.atan2(cx_ - pos[0], cy_ - pos[1]))
        if 25.0 < d_ < 350.0 and abs((b_ - _vb + 180.0) % 360.0 - 180.0) < fov / 2 - 3.0:
            _cand.append((cx_, cy_))
    SR.shuffle(_cand)
    _drift = math.atan2(-0.5, 0.866)                                    # towards bearing 120 (the wind from the north-west)
    for i_, (cx_, cy_) in enumerate(_cand[:5]):
        H_ = SR.uniform(16.0, 24.0)
        bm_ = bmesh.new()
        bmesh.ops.create_cube(bm_, size=1.0)
        bmesh.ops.scale(bm_, vec=(0.34, 0.16, 1.0), verts=bm_.verts)
        bmesh.ops.translate(bm_, vec=(0.085, 0.0, 0.5), verts=bm_.verts)
        me_ = bpy.data.meshes.new('smoke%d' % i_); bm_.to_mesh(me_); bm_.free(); me_.materials.append(SMOKE_M)
        ob_ = bpy.data.objects.new('smoke%d' % i_, me_); COLL.objects.link(ob_)
        ob_.location = (cx_ + SR.uniform(-1.0, 1.0), cy_ + SR.uniform(-1.0, 1.0), GROUND_W)
        ob_.rotation_euler = (0.0, 0.0, _drift + SR.uniform(-0.15, 0.15)); ob_.scale = (H_, H_, H_)
    print('SMOKE', min(5, len(_cand)), 'of', len(_cand))

# ------------------------------------------------------------------ the townspeople (bab/people/townsfolk.py: H 1.195 and reconstructions)
TOWN_BLEND = '/tmp/claude-0/s/927226695634/scratchpad/bab/people/townsfolk.blend'
TOWN_BY = {}
if os.path.exists(TOWN_BLEND):
    with bpy.data.libraries.load(TOWN_BLEND, link=False) as (src, dst):
        dst.collections = [c for c in src.collections if c.startswith('town_')]
    for c in dst.collections:
        TOWN_BY[int(c.name.split('_')[1].split('.')[0])] = c
    wrap_new_materials(list(TOWN_BY.values()))
WALKERS = [k for k in (1, 2, 5, 6, 7, 9, 4, 1, 7, 14, 17) if k in TOWN_BY]
STANDERS = [k for k in (0, 3, 8, 10, 15, 16) if k in TOWN_BY]
TAKEN = []
TAKEN_K = []
PR = random.Random(1195)


def person(k, x, y, z, bearing, s=None, clear=3.2):
    """one of the townspeople, facing the bearing (0 north, 90 east); never within 0.9 m of another, nor close before the camera"""
    if k not in TOWN_BY:
        return None
    if math.hypot(x - pos[0], y - pos[1]) < clear:
        return None
    for (px, py) in TAKEN:
        if (px - x) ** 2 + (py - y) ** 2 < 0.81:
            return None
    for ((px, py), pk) in zip(TAKEN, TAKEN_K):
        if pk == k and (px - x) ** 2 + (py - y) ** 2 < 36.0:
            return None
    TAKEN.append((x, y)); TAKEN_K.append(k)
    if GZ_ST is not None:                                  # on the street's own uneven ground
        z = GZ_ST(x, y, z)
    e = instance(TOWN_BY[k], x, y, z, math.radians(180.0 - bearing), 'tp%d_%d' % (k, len(TAKEN)))
    f = s or PR.uniform(0.95, 1.04)
    e.scale = (f, f, f)
    return e


def walk_line(p0, p1, z, n, spread, kinds=None, both=True):
    """n people walking along the line p0 to p1 (both ways unless both is False), within spread of it"""
    b = math.degrees(math.atan2(p1[0] - p0[0], p1[1] - p0[1]))
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); nx, ny = (p1[1] - p0[1]) / L, -(p1[0] - p0[0]) / L
    tries = 0
    while n > 0 and tries < 400:
        tries += 1
        t = PR.random(); o = PR.uniform(-spread, spread)
        x = p0[0] + (p1[0] - p0[0]) * t + nx * o; y = p0[1] + (p1[1] - p0[1]) * t + ny * o
        k = PR.choice(kinds or WALKERS)
        bb = b + (180.0 if (both and PR.random() < 0.5) else 0.0) + PR.uniform(-10, 10)
        if person(k, x, y, z, bb):
            n -= 1


# by the doors near the camera: a storage jar, a basket of dates, a sack of grain (H 1.193: the land "by far the most fertile in grain
# which we know"; palms "yielding fruit, from which food is made and wine and honey"; sesame its only oil) (which, and where: a
# reconstruction; K saw no stalls for selling in Merkes, so these are a household's own)
_jb = BOXES.setdefault(M['jar'], bmesh.new()); _bb = BOXES.setdefault(M['basket'], bmesh.new())
_db = BOXES.setdefault(M['dates'], bmesh.new()); _sb = BOXES.setdefault(M['sackcloth'], bmesh.new())
_dl = bmesh.new()                      # (the loose dates on the nearest heaps: an object of their own, left out of soften)
print('PROPS', len(CTX.props), 'near', sum(1 for ((jx, jy), a_) in CTX.props if math.hypot(jx - pos[0], jy - pos[1]) < 90.0))


def lathe_at(bm_, jx, jy, z0, prof, seg=18, squash=1.0, wob=0.0, seed=0.0):
    rows = []
    for (rr_, zz_) in prof:
        rows.append([bm_.verts.new((jx + rr_ * (1.0 + wob * math.sin(3 * q + seed)) * math.cos(2 * math.pi * q / seg),
                                    jy + squash * rr_ * (1.0 + wob * math.sin(3 * q + seed)) * math.sin(2 * math.pi * q / seg), z0 + zz_))
                     for q in range(seg)])
    for j_ in range(len(rows) - 1):
        for q in range(seg):
            bm_.faces.new((rows[j_][q], rows[j_][(q + 1) % seg], rows[j_ + 1][(q + 1) % seg], rows[j_ + 1][q]))


import mathutils.noise as MN
for ((jx, jy), ang_) in CTX.props:
    if math.hypot(jx - pos[0], jy - pos[1]) < 90.0:
        z0_ = GZ_ST(jx, jy, GROUND_W) - 0.03 if GZ_ST is not None else GROUND_W
        q_ = PR.random()
        if q_ < 0.45:      # a storage jar, its foot set into the ground
            lathe_at(_jb, jx, jy, z0_ - 0.04, [(0.0, 0.0), (0.09, 0.0), (0.19, 0.10), (0.25, 0.30), (0.24, 0.52), (0.15, 0.68),
                                                (0.10, 0.74), (0.10, 0.79), (0.135, 0.81), (0.12, 0.835), (0.085, 0.82), (0.0, 0.70)])
        elif q_ < 0.75:    # a basket of coiled palm leaf (its coils as ribs), heaped with dates (a lumpy heap, not a lid)
            prof_ = [(0.0, 0.0), (0.20, 0.0)]
            for j_ in range(1, 13):
                zz_ = 0.30 * j_ / 12.0
                prof_.append((0.20 + 0.08 * (zz_ / 0.30) ** 0.7 + (0.006 if j_ % 2 else -0.002), zz_))
            prof_ += [(0.295, 0.315), (0.27, 0.31), (0.0, 0.27)]
            lathe_at(_bb, jx, jy, z0_, prof_, seg=28)
            hb_ = bmesh.new()
            bmesh.ops.create_icosphere(hb_, subdivisions=3, radius=1.0)
            bmesh.ops.delete(hb_, geom=[v for v in hb_.verts if v.co.z < -0.05], context='VERTS')
            near_ = math.hypot(jx - pos[0], jy - pos[1]) < 25.0
            for v in hb_.verts:
                p_ = Vector((v.co.x * 0.265, v.co.y * 0.265, max(v.co.z, 0.0) * 0.15))
                p_ += v.co.normalized() * ((0.006 if near_ else 0.022) * abs(MN.noise(p_ * 21.0 + Vector((jx, jy, 0.0)))) +
                                           (0.003 if near_ else 0.008) * MN.noise(p_ * 52.0 + Vector((jy, jx, 0.0))))
                v.co = p_ + Vector((jx, jy, z0_ + 0.27))
            for f in hb_.faces:
                f.smooth = True
            tmp_ = bpy.data.meshes.new('tmpheap'); hb_.to_mesh(tmp_); hb_.free()
            _db.from_mesh(tmp_); bpy.data.meshes.remove(tmp_)
            if near_:      # near the camera: the dates themselves on the heap, each a little glossy oval lying every way
                DR_ = random.Random(hash((round(jx, 2), round(jy, 2), 11)))
                for t_ in range(260):
                    rr_ = 0.262 * math.sqrt(DR_.random()); th_ = DR_.uniform(0.0, 2.0 * math.pi)
                    zz_ = 0.15 * math.sqrt(max(0.0, 1.0 - (rr_ / 0.265) ** 2))
                    sl_ = math.atan2(0.15 * rr_ / 0.265, 0.265 * math.sqrt(max(1e-4, 1.0 - (rr_ / 0.265) ** 2)))   # the heap's slope
                    ln_ = DR_.uniform(0.016, 0.022); dm_ = DR_.uniform(0.009, 0.012)
                    mt = (Matrix.Translation((jx + rr_ * math.cos(th_), jy + rr_ * math.sin(th_), z0_ + 0.27 + zz_ + 0.004)) @
                          Matrix.Rotation(th_, 4, 'Z') @ Matrix.Rotation(sl_, 4, 'Y') @ Matrix.Rotation(DR_.uniform(0, math.pi), 4, 'Z') @
                          Matrix.Rotation(math.pi / 2 + DR_.gauss(0.0, 0.25), 4, 'X') @ Matrix.Diagonal((dm_, dm_, ln_, 1.0)))
                    res_ = bmesh.ops.create_icosphere(_dl, subdivisions=2, radius=1.0, matrix=mt)
                    for v in res_['verts']:
                        for f in v.link_faces:
                            f.smooth = True
        else:              # a sack of grain, tied at its neck, sagging
            lathe_at(_sb, jx, jy, z0_, [(0.0, 0.0), (0.20, 0.0), (0.27, 0.10), (0.28, 0.25), (0.25, 0.42), (0.16, 0.55), (0.06, 0.60),
                                        (0.05, 0.64), (0.08, 0.70), (0.0, 0.70)], squash=0.8, wob=0.07, seed=jy)
if len(_dl.verts):
    obj_from_bm(_dl, 'dates_loose', M['dates'])
else:
    _dl.free()
flush_boxes()

# birds over the river by day: "Seagull" by Dayvable (CC BY 4.0), a few, gliding (the kind: not attested for the city's time)
GULL_GLB = '/tmp/claude-0/s/927226695634/scratchpad/birds3d/dl/gull_dayvable.glb'
if not NIGHT and os.path.exists(GULL_GLB):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=GULL_GLB)
    gobs = [o for o in bpy.data.objects if o not in before]
    for o in [o for o in gobs if o.name.startswith('Icosphere')]:      # the file's bone-shape helper, not part of the bird
        gobs.remove(o); bpy.data.objects.remove(o, do_unlink=True)
    GULL = bpy.data.collections.new('gull')
    for o in gobs:
        for uc in list(o.users_collection):
            uc.objects.unlink(o)
        GULL.objects.link(o)
    bpy.context.view_layer.update()
    lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in gobs:
        if o.type == 'MESH':
            for cb in o.bound_box:
                w_ = o.matrix_world @ Vector(cb); lo = Vector(map(min, lo, w_)); hi = Vector(map(max, hi, w_))
    span = max(hi.x - lo.x, hi.y - lo.y)
    GULL.instance_offset = ((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, (lo.z + hi.z) / 2)
    print('GULL', [round(v, 2) for v in lo], [round(v, 2) for v in hi])
    wrap_new_materials([GULL])
    BR = random.Random(77)
    yaw0 = -rot[2]
    n_b = 0
    while n_b < 9:
        az = math.radians(yaw0 + BR.uniform(-fov / 2 + 4, fov / 2 - 4)); d_ = BR.uniform(22.0, 140.0)
        bx, by = pos[0] + math.sin(az) * d_, pos[1] + math.cos(az) * d_
        bz = pos[2] + d_ * math.tan(math.radians(BR.uniform(3.0, 16.0)))
        e = instance(GULL, bx, by, bz, BR.uniform(0, 2 * math.pi), 'gull%d' % n_b)
        e.rotation_euler.x = math.radians(BR.uniform(-6, 6)); e.rotation_euler.y = math.radians(BR.uniform(-22, 22))
        f_ = 1.25 / max(span, 1e-3); e.scale = (f_, f_, f_)
        n_b += 1
    tick('birds')

if NIGHT:
    # lamps on the roofs, where the households spent the evening (K: "The evenings and nights were spent on the flat roofs"); laid
    # here, once the camera is known (NLR goes on from the far lamps above)
    _nr = 0
    for (rx, ry, rz) in CTX.roofspots:
        d_ = math.hypot(rx - pos[0], ry - pos[1])
        if 10.0 < d_ < 170.0 and NLR.random() < 0.45:
            lamp(rx, ry, rz + 0.30, 0.5, dish=True, soft=0.2); _nr += 1
    print('ROOF LAMPS', _nr, 'of', len(CTX.roofspots))
    # a watch lamp on every other tower of the river walls (a reconstruction: no source tells of them), their lights along both banks
    # and in the water
    _nt = 0
    for i_, (tx_, ty_, tz_) in enumerate(CTX.towerspots):
        d_ = math.hypot(tx_ - pos[0], ty_ - pos[1])
        if 20.0 < d_ < 800.0 and i_ % 2 == 0:
            lamp(tx_, ty_, tz_ + 0.30, 0.7, dish=True, soft=0.15); _nt += 1
    print('TOWER LAMPS', _nt, 'of', len(CTX.towerspots))
    # a clay lamp by some doors near the camera, and one in each river gate near it (reconstruction)
    _nl = 0
    for (lx, ly, lz) in CTX.lampspots:
        d_ = math.hypot(lx - pos[0], ly - pos[1])
        if d_ < 120.0 and (PR.random() < 0.85 or d_ < 60.0):
            lamp(lx, ly, lz, 0.32, dish=True); _nl += 1
    print('DOOR LAMPS', _nl, 'of', len(CTX.lampspots))
    for g in GATES_W:
        if abs(g - pos[1]) < 160.0:
            lamp(X_W - 1.0, g, 0.55 + 2.4, 0.22, soft=0.45)          # (in the gate's vault: low and soft)
    for g in GATES_E:
        if abs(g - pos[1]) < 160.0:
            lamp(X_E + 1.0, g, 0.55 + 2.4, 0.22, soft=0.45)

if TOWN_BY:
    # crossing the bridge by day (H 1.186: the logs were laid by day for the people to cross)
    if not NIGHT:
        walk_line((X_W + 3.0, 0.0), (X_E - 3.0, 0.0), DECK, 18, 3.3)
        for (x_, y_, b_) in ((X_W + 31.0, 2.6, 92.0), (X_E - 22.0, -2.9, 268.0)):
            person(PR.choice(STANDERS), x_, y_, DECK, b_)
        if DONKEY is not None:
            for (x_, y_, b_) in ((X_W + 40.0, 1.4, 90.0), (X_E - 35.0, -1.8, 270.0)):
                instance(DONKEY, x_, y_, DECK, math.radians(90.0 - b_), 'bridge_ass_%d' % int(x_))
                person(PR.choice((1, 2, 5)), x_ + (1.6 if b_ == 90.0 else -1.6), y_ + 0.6, DECK, b_)
    # at the river gates' landings, a few at the water (a woman with her jar, a porter, a man watching the boats)
    for g in (GATES_W if not NIGHT else ()):
        if abs(g) < 240.0:
            person(PR.choice((6, 4, 0, 10, 7)), X_W + 1.1 + PR.uniform(-0.3, 0.3), g + PR.uniform(-1.6, 1.6), 0.55, PR.uniform(40, 140))
    for g in (GATES_E if not NIGHT else ()):
        if abs(g) < 240.0:
            person(PR.choice((6, 4, 0, 10, 7)), X_E - 1.1 + PR.uniform(-0.3, 0.3), g + PR.uniform(-1.6, 1.6), 0.55, PR.uniform(220, 320))
    if VIEW == 'quay':
        # on this landing: a woman come down to the river with her jar, the boat moored at the steps
        person(6, X_W + 2.2, -72.3, 0.55, 118.0, s=1.0, clear=2.0)
    if VIEW == 'street':
        # the cross street: people going to and from the river gate, two talking by a door, an old man watching
        p0, p1 = WB(-74.0, -72.4), WB(-24.0, -72.4)
        walk_line(WB(-67.0, -72.2), p1, GROUND_W, 11 if not NIGHT else 3, 1.15)
        walk_line(WB(-150.0, -72.2), WB(-76.0, -72.2), GROUND_W, 4 if not NIGHT else 1, 1.15)
        a_ = WB(-58.0, -70.3); b2_ = WB(-58.0, -69.4)
        person(3, a_[0], a_[1], GROUND_W, 74.0 + 90.0 - 15.0)
        person(10, b2_[0] + 0.9, b2_[1] + 0.2, GROUND_W, 74.0 - 90.0 + 25.0 + 180.0)
        c_ = WB(-46.0, -74.6)
        person(0, c_[0], c_[1], GROUND_W, 74.0 - 60.0)
        # by the doors (K: business is done "in the open air ... or at any rate with open doors"): a man sitting by his wall, a
        # mother with her child, a woman sweeping before her door, a porter crouched at a jar; a man calling down the street
        # (who is where: a reconstruction)
        ca_, sa_ = math.cos(CITY.GRID), math.sin(CITY.GRID)
        def _u(d):
            dx_ = d[0] - (X_W - CITY.T_WALL)
            return ca_ * dx_ + sa_ * d[1]
        ds_ = sorted([d for d in DOORS_ST if -68.0 < _u(d) < -28.0], key=_u)
        roles = [11, 15, 12, 13] if not NIGHT else [11, 15]
        for d in ds_:
            if not roles:
                break
            x_, y_, nx_, ny_, wd_, fl_, op_ = d
            if PR.random() < 0.35:
                continue
            k = roles.pop(0); out_ = math.degrees(math.atan2(nx_, ny_)); tx_, ty_ = -ny_, nx_; sd_ = PR.choice((-1, 1))
            if k == 11:
                px_, py_, b_ = x_ + nx_ * 0.36 + tx_ * sd_ * (wd_ / 2 + 0.8), y_ + ny_ * 0.36 + ty_ * sd_ * (wd_ / 2 + 0.8), out_
            elif k == 15:
                px_, py_, b_ = x_ + nx_ * 0.5 + tx_ * sd_ * (wd_ / 2 + 0.45), y_ + ny_ * 0.5 + ty_ * sd_ * (wd_ / 2 + 0.45), out_ + sd_ * 25.0
            elif k == 12:
                px_, py_, b_ = x_ + nx_ * 1.2 + tx_ * 0.3, y_ + ny_ * 1.2 + ty_ * 0.3, out_ + sd_ * 80.0
            else:
                px_, py_, b_ = x_ + nx_ * 1.0 + tx_ * sd_ * (wd_ / 2 + 1.0), y_ + ny_ * 1.0 + ty_ * sd_ * (wd_ / 2 + 1.0), out_ + 180.0
            person(k, px_, py_, GROUND_W, b_, clear=2.5)
        if not NIGHT:
            d_ = WB(-40.0, -71.0)
            person(16, d_[0], d_[1], GROUND_W, 254.0 + PR.uniform(-35, 35))
            # an ass with two baskets slung over its back, led towards the river gate (H 1.194 has asses come down the river in the
            # boats; the load: a reconstruction)
            if DONKEY is not None:
                ax_, ay_ = WB(-37.0, -74.3); az_ = GZ_ST(ax_, ay_, GROUND_W) if GZ_ST else GROUND_W
                hd_ = math.radians(16.0)
                instance(DONKEY, ax_, ay_, az_, hd_, 'street_ass')
                for sd_ in (-1, 1):
                    bx_ = ax_ - 0.05 * math.cos(hd_) - sd_ * 0.36 * math.sin(hd_); by_ = ay_ - 0.05 * math.sin(hd_) + sd_ * 0.36 * math.cos(hd_)
                    lathe_at(BOXES.setdefault(M['basket'], bmesh.new()), bx_, by_, az_ + 0.62,
                             [(0.0, 0.0), (0.15, 0.0), (0.19, 0.20), (0.21, 0.38), (0.215, 0.40), (0.0, 0.36)], seg=16)
                    lathe_at(BOXES.setdefault(M['dates'], bmesh.new()), bx_, by_, az_ + 0.98, [(0.20, 0.0), (0.12, 0.06), (0.0, 0.08)],
                             seg=16, wob=0.06, seed=bx_)
                flush_boxes()
                lx_, ly_ = WB(-35.4, -74.0)
                person(5, lx_, ly_, GROUND_W, 74.0 + 4.0, clear=2.5)
    if VIEW == 'tower':
        # in the principal court: people going up to the stair and standing in the court; three climbing (reconstruction)
        walk_line((TX - 2.0, PY0 + 40.0), (TX - 2.0, SY0 - 54.0), GROUND_E, 7 if not NIGHT else 2, 7.0)
        for i_ in ((12, 26, 41) if not NIGHT else ()):
            yk = SY0 - 50.0 + i_ * (50.0 / 60.0) + 0.42
            person(PR.choice((1, 2, 7)), TX + PR.uniform(-2.5, 2.5), yk, GROUND_E + (i_ + 1) * (33.0 / 60.0), 0.0)
        for (x_, y_) in ((TX - 18.0, PY0 + 52.0), (TX + 15.0, PY0 + 61.0), (TX + 22.0, PY0 + 48.0)):
            person(PR.choice(STANDERS), x_, y_, GROUND_E, PR.uniform(0, 360))
    print('PEOPLE', len(TAKEN))
tick('people')
_g = WTR.build(pos, -rot[2], fov / 2.0 + 16.0, X_W, X_E, piers[:6], night=NIGHT)
_wo = WTR.water_object(bpy, _g); _wo.data.materials.append(M['water']); COLL.objects.link(_wo)
# afloat near the camera: a few reed stalks and bits of straw, lost from the round boats' filling of reeds (H 1.194) and blown off the
# banks (where and how many: a reconstruction); thin, wet and dark, each half under the water, most lying along the stream
if VIEW in ('river', 'river_ne', 'boat', 'quay', 'bridge'):
    FR = random.Random(1194)
    _Vw = _g['v']; _Vn = _Vw[np.hypot(_Vw[:, 0] - pos[0], _Vw[:, 1] - pos[1]) < 60.0]
    _fb = bmesh.new(); _nf = 0
    for _ in range(600):
        d_ = 3.0 + 42.0 * FR.random() ** 1.5
        b_ = math.radians(-rot[2] + FR.uniform(-fov / 2 - 4.0, fov / 2 + 4.0))
        x_, y_ = pos[0] + d_ * math.sin(b_), pos[1] + d_ * math.cos(b_)
        clump = FR.random() < 0.3
        if not (X_W + 1.5 < x_ < X_E - 1.5) or not len(_Vn):
            continue
        k_ = int(np.argmin((_Vn[:, 0] - x_) ** 2 + (_Vn[:, 1] - y_) ** 2))
        if (_Vn[k_, 0] - x_) ** 2 + (_Vn[k_, 1] - y_) ** 2 > 2.0:
            continue
        z_ = float(_Vn[k_, 2])
        if clump:       # a little drift of straw: a few short bits together
            for t_ in range(FR.randrange(3, 7)):
                stalk(_fb, x_ + FR.uniform(-0.18, 0.18), y_ + FR.uniform(-0.18, 0.18), z_ - 0.0008, FR.uniform(0.05, 0.18), 0.0024,
                      FR.uniform(0.0, math.pi), bend=FR.uniform(-0.01, 0.01))
        else:           # a reed stalk
            stalk(_fb, x_, y_, z_ - 0.0015, FR.uniform(0.25, 0.9), 0.0045, math.pi / 2 + FR.gauss(0.0, 0.45),
                  bend=FR.uniform(-0.03, 0.03), segs=6)
        _nf += 1
        if _nf >= 55:
            break
    print('AFLOAT', _nf)
    bmesh.ops.recalc_face_normals(_fb, faces=_fb.faces); obj_from_bm(_fb, 'afloat', M['reedwet'])
print('WATER points', len(_g['v']), 'faces', len(_g['f']))
tick('water')
# ------------------------------------------------------------------ walls as hands made them (soften.py): near the camera, rounded
# edges and true relief (bulging plaster, eroded tops, sunken joints, plaster fallen from the crude brick); every house its own tone
import soften as SOFTEN
_soft = []
_r_soft = {'street': 95.0, 'quay': 120.0, 'bridge': 140.0, 'river': 120.0, 'tower': 210.0}.get(VIEW, 120.0)
if not os.environ.get('BAB_NO_SOFTEN'):
    _soft = SOFTEN.apply(bpy, [o for o in COLL.objects if o.name.startswith('parts_')], pos[:2], _r_soft, r_fine=26.0, r_mid=70.0)
print('SOFTENED', [(o.name, len(o.data.polygons)) for o in _soft])
import numpy as _np
for o_ in _soft:
    a_ = o_.data.attributes.get('thk')       # (each piece's thickness, read by surfaces.py to keep thin pieces' corners crisp)
    if a_ is None:
        continue
    v_ = _np.empty(len(a_.data), dtype=_np.float32); a_.data.foreach_get('value', v_)
    print('THK', o_.name, a_.domain, round(float(v_.min()), 3), round(float(v_.max()), 3), 'thin', int((v_ < 0.55).sum()), 'of', len(v_))
tick('walls softened')
cd = bpy.data.cameras.new('cam'); cd.lens_unit = 'FOV'; cd.angle = math.radians(fov); cd.clip_start = 0.1; cd.clip_end = 5000
cam = bpy.data.objects.new('cam', cd); COLL.objects.link(cam); SC.camera = cam
cam.location = pos; cam.rotation_euler = Euler([math.radians(a) for a in rot], 'XYZ')
if os.environ.get('BAB_DEBUG_RAYS'):
    # a check only: what the camera sees through given pixels of the 1100 x 688 picture
    bpy.context.view_layer.update()
    _dg = bpy.context.evaluated_depsgraph_get(); _m3 = cam.matrix_world.to_3x3(); _th = math.tan(math.radians(fov) / 2)
    _c16, _s16 = math.cos(math.radians(16)), math.sin(math.radians(16))
    for _p in os.environ['BAB_DEBUG_RAYS'].split(';'):
        _px, _py = (float(t_) for t_ in _p.split(','))
        _d = _m3 @ Vector((2 * ((_px + 0.5) / 1100 - 0.5) * _th, 2 * (0.5 - (_py + 0.5) / 688) * _th * 688 / 1100, -1.0)); _d.normalize()
        _hit, _loc, _nor, _idx, _ob, _mw = SC.ray_cast(_dg, cam.location, _d)
        if _hit:
            _mi = _ob.data.polygons[_idx].material_index if (_ob.type == 'MESH' and _idx < len(_ob.data.polygons)) else 0
            _mn = _ob.material_slots[_mi].material.name if len(_ob.material_slots) > _mi and _ob.material_slots[_mi].material else '-'
            print('RAY', _p, _ob.name, _mn, 'u', round(_c16 * (_loc.x - X_W + CITY.T_WALL) + _s16 * _loc.y, 2),
                  'v', round(-_s16 * (_loc.x - X_W + CITY.T_WALL) + _c16 * _loc.y, 2), 'z', round(_loc.z, 2), 'n', [round(c_, 2) for c_ in _nor])
        else:
            print('RAY', _p, 'nothing')
SC.render.engine = 'CYCLES'; SC.cycles.device = 'CPU'; SC.cycles.samples = SAMP
SC.cycles.use_denoising = True; SC.cycles.denoiser = 'OPENIMAGEDENOISE'
SC.cycles.max_bounces = 6; SC.cycles.diffuse_bounces = 3; SC.cycles.glossy_bounces = 3; SC.cycles.transparent_max_bounces = 16
SC.cycles.light_sampling_threshold = 0.01
SC.render.resolution_x = RW; SC.render.resolution_y = RH; SC.render.resolution_percentage = 100
SC.view_settings.view_transform = 'AgX'
try:
    SC.view_settings.look = 'AgX - Base Contrast'
except TypeError as e:
    print('LOOK not set', e)
SC.view_settings.exposure = 0.35 if not NIGHT else 2.25
SC.render.image_settings.file_format = 'PNG'; SC.render.image_settings.color_depth = '8'
# the haze is in the surfaces (haze_wrap); no compositing
SC.use_nodes = False
SC.render.filepath = OUT
if '--probe' in A:
    # print what the camera sees at given points of the picture (fractions across, down): object, place, normal, material
    from bpy_extras.object_utils import world_to_camera_view
    dg = bpy.context.evaluated_depsgraph_get()
    i = A.index('--probe')
    pts = [(float(A[j]), float(A[j + 1])) for j in range(i + 1, len(A) - 1, 2)]
    frame = cam.data.view_frame(scene=SC)
    for (u, v) in pts:
        tr, br, bl, tl = [cam.matrix_world @ p for p in frame]
        top = tl.lerp(tr, u); bot = bl.lerp(br, u); p = top.lerp(bot, v)
        d = (p - cam.matrix_world.translation).normalized()
        hit, loc, nrm, idx, ob, mw = SC.ray_cast(dg, cam.matrix_world.translation, d)
        mat = None
        if hit and ob.type == 'MESH':
            ev = ob.evaluated_get(dg); me = ev.data
            if idx < len(me.polygons) and me.materials:
                mat = me.materials[me.polygons[idx].material_index].name
        print('PROBE', (u, v), hit, ob.name if hit else None, tuple(round(c, 2) for c in loc), tuple(round(c, 2) for c in nrm), mat)
    sys.exit(0)
if SAVE_BLEND:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.splitext(OUT)[0] + '.blend')
tick('ready to render')
# (memory: what the building left behind is given back before Cycles builds its own copy of the scene)
import gc, ctypes
for _bm in list(BOXES.values()):
    try:
        _bm.free()
    except Exception:
        pass
BOXES.clear()
bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
gc.collect()
try:
    ctypes.CDLL('libc.so.6').malloc_trim(0)
except Exception:
    pass
tick('memory given back')
if os.environ.get('BAB_BORDER'):        # a working check of part of the picture only: x0,x1,y0,y1 as fractions (y from the bottom)
    _b = [float(q) for q in os.environ['BAB_BORDER'].split(',')]
    SC.render.use_border = True; SC.render.use_crop_to_border = True
    SC.render.border_min_x, SC.render.border_max_x, SC.render.border_min_y, SC.render.border_max_y = _b
bpy.ops.render.render(write_still=True)
tick('rendered')
