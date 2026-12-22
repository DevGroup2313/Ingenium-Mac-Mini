"""Photographed surfaces for the stills (Poly Haven, CC0; their makers in CREDITS): each a colour photograph, its height map for the
relief and its roughness, projected from the three axes (box projection) at its real size, tinted to Babylon's earth and brick, with
the years laid over it (broad patches, streaks running down, dust, the wet band at a wall's foot, salt at the waterline).

    mats = surfaces.make(bpy, srgb) -> dict of materials: 'brick_ph', 'pier_ph', 'mudplaster', 'mudplaster_lt', 'whitewash',
    'street', 'earth_ph', 'bank'

Babylon's baked bricks were square, 31 to 33 cm a side and about 8 cm thick, laid in bitumen (K; H 1.179 "hot bitumen"): a wall's
face shows their long thin edges, so the photograph of Brown Brick 02 (bricks of about 22 by 7.7 cm in a 1 m square) is stretched to
1.5 m by 1.08 m, and its sandy joints are darkened to bitumen. The houses were of crude (sun-dried) brick (K, Merkes), here plastered
with mud (a reconstruction, as such walls were); the precinct's walls whitewashed (a reconstruction)."""
import os, math

PH1 = '/tmp/claude-0/s/927226695634/scratchpad/assets_ph'
PH2 = '/tmp/claude-0/s/927226695634/scratchpad/assets_ph2'
PH3 = '/tmp/claude-0/s/927226695634/scratchpad/assets_ph3'
CREDITS = {
    'brown_brick_02': ('Brown Brick 02', 'Rob Tuytel'),
    'clay_block_wall': ('Clay Block Wall', 'Amal Kumar'),
    'clay_plaster': ('Clay Plaster', 'Amal Kumar'),
    'damaged_plaster': ('Damaged Plaster', 'Amal Kumar'),
    'clay_floor_001': ('Clay Floor 001', 'Dimitrios Savva (photography), Rico Cilliers (processing)'),
    'brown_mud_dry': ('Brown Mud Dry', 'Rob Tuytel'),
    'rough_wood': ('Rough Wood', 'Rob Tuytel'),
    'cap_blocks': ('Large Sandstone Blocks (its band of plain blocks only)', 'Rob Tuytel'),
}


def _paths(name):
    d = next((q for q in (PH3, PH2) if os.path.exists(os.path.join(q, name + '_Diffuse_2k.jpg'))), PH1)
    return (os.path.join(d, name + '_Diffuse_2k.jpg'), os.path.join(d, name + '_Displacement_2k.jpg'),
            os.path.join(d, name + '_Rough_2k.jpg'))


def make(bpy, srgb, night=False):
    def img(path, colour=True):
        im = bpy.data.images.load(path, check_existing=True)
        if not colour:
            im.colorspace_settings.name = 'Non-Color'
        return im

    def material(name, tex, tile, tint, sat=0.8, val=1.0, tint_k=0.35, joints=None, bump_k=0.7, bump_d=0.02, rough_k=(0.75, 1.0),
                 wet=False, salt=False, streaks=0.0, dust=0.12, macro=0.10, rot=0.0, foot=0.0, disp=None, loss=None, wash=None,
                 edge=0.0, dirt=0.0, hvk=0.0, mottle=0.0):
        """tile: (metres along the face, metres up the face); joints: (low, high, colour) to darken the photograph's joints
        (its height under low..high) to colour. The rest make a wall as hands made it (soften.py dices the near walls for it):
        disp: (photo, bulge, strokes, tops) true relief in metres: the photograph's own height, broad bulges and sags, the
        trowel's strokes, lumps on the tops (eroded parapets); loss: plaster fallen away, the crude brick behind it showing, most
        at the foot and the corners, dict(cover, foot, depth); wash: a gypsum wash worn through to the mud plaster under it,
        dict(cover, foot, white, thin): a thin white layer over the plaster's own grain, worn through to it (or, older form,
        dict(cover, foot, under)); mottle: patches about a metre across, lighter and darker; edge: corners worn pale; dirt: dust and grime gathered in corners and at the foot; hvk: each
        house's own tone (soften.py's 'hv')"""
        m = bpy.data.materials.new(name); m.use_nodes = True
        nt = m.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        L = nt.links.new
        out = nt.nodes.new('ShaderNodeOutputMaterial')

        def node(t, **kw):
            n = nt.nodes.new(t)
            for k, v in kw.items():
                setattr(n, k, v)
            return n

        def math_(op, a, b=None, va=None, vb=None):
            n = node('ShaderNodeMath', operation=op)
            if va is not None: n.inputs[0].default_value = va
            else: L(a, n.inputs[0])
            if b is not None: L(b, n.inputs[1])
            if vb is not None: n.inputs[1].default_value = vb
            return n.outputs[0]

        def mrange(x, a0, a1, b0=0.0, b1=1.0):
            r = node('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); L(x, r.inputs['Value'])
            r.inputs['From Min'].default_value = a0; r.inputs['From Max'].default_value = a1
            r.inputs['To Min'].default_value = b0; r.inputs['To Max'].default_value = b1; return r.outputs[0]

        def mixc(fac, a, b, blend='MIX'):
            n = node('ShaderNodeMix', data_type='RGBA', blend_type=blend)
            if isinstance(fac, float): n.inputs['Factor'].default_value = fac
            else: L(fac, n.inputs['Factor'])
            for sock, v in ((n.inputs[6], a), (n.inputs[7], b)):
                if isinstance(v, tuple): sock.default_value = v
                else: L(v, sock)
            return n.outputs[2]

        tc = node('ShaderNodeTexCoord')
        mp = node('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (1.0 / tile[0], 1.0 / tile[0], 1.0 / tile[1])
        mp.inputs['Rotation'].default_value = (0.0, 0.0, rot)
        L(tc.outputs['Object'], mp.inputs['Vector'])
        pc, pd, pr = _paths(tex)

        def teximg(path, colour):
            t = node('ShaderNodeTexImage', projection='BOX', interpolation='Cubic'); t.projection_blend = 0.18
            t.image = img(path, colour); L(mp.outputs[0], t.inputs['Vector']); return t

        tC, tD, tR = teximg(pc, True), teximg(pd, False), teximg(pr, False)
        col = tC.outputs['Color']
        hs = node('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = sat; hs.inputs['Value'].default_value = val
        L(col, hs.inputs['Color']); col = hs.outputs['Color']
        col = mixc(tint_k, col, tint, 'MIX') if tint_k > 0 else col
        hgt = tD.outputs['Color']
        if joints:
            j = mrange(hgt, joints[0], joints[1], 0.78, 0.0)
            col = mixc(j, col, joints[2])
        # the years: broad patches lighter and darker, streaks down the wall, dust
        geo = node('ShaderNodeNewGeometry')
        big = node('ShaderNodeTexNoise'); L(geo.outputs['Position'], big.inputs['Vector'])
        big.inputs['Scale'].default_value = 0.09; big.inputs['Detail'].default_value = 4.0
        k = mrange(big.outputs['Fac'], 0.3, 0.7, 1.0 - macro, 1.0 + macro)
        if mottle > 0:
            mo = node('ShaderNodeTexNoise'); L(geo.outputs['Position'], mo.inputs['Vector'])
            mo.inputs['Scale'].default_value = 0.8; mo.inputs['Detail'].default_value = 3.0; mo.inputs['Roughness'].default_value = 0.55
            k = math_('MULTIPLY', k, mrange(mo.outputs['Fac'], 0.32, 0.68, 1.0 - mottle, 1.0 + mottle))
        if streaks > 0:
            sv = node('ShaderNodeVectorMath', operation='MULTIPLY'); L(geo.outputs['Position'], sv.inputs[0])
            sv.inputs[1].default_value = (1.6, 1.6, 0.10)
            st = node('ShaderNodeTexNoise'); L(sv.outputs[0], st.inputs['Vector']); st.inputs['Scale'].default_value = 1.0
            st.inputs['Detail'].default_value = 6.0
            k = math_('MULTIPLY', k, mrange(st.outputs['Fac'], 0.35, 0.75, 1.0 - streaks, 1.0 + 0.3 * streaks))
        if hvk > 0:
            at = node('ShaderNodeAttribute', attribute_type='GEOMETRY', attribute_name='hv')
            k = math_('MULTIPLY', k, mrange(at.outputs['Fac'], 0.0, 1.0, 1.0 - hvk, 1.0 + hvk))
        aged = node('ShaderNodeVectorMath', operation='SCALE'); L(col, aged.inputs[0]); L(k, aged.inputs['Scale'])
        col = mixc(dust, aged.outputs[0], srgb(186, 168, 136))
        sz = node('ShaderNodeSeparateXYZ'); L(geo.outputs['Position'], sz.inputs[0])
        edgem = None
        if edge > 0 or loss or wash:
            # the corners: where a rounder normal (the Bevel node's) parts from the face's own; within 24 cm of a corner, but within
            # 4 cm on a piece no thicker than 55 cm (soften.py's 'thk'), so that a narrow face, such as the 11 to 17 cm step of a
            # tooth of a street front, keeps its own colour and is not worn across its whole width
            bv = node('ShaderNodeBevel', samples=6)
            at_t = node('ShaderNodeAttribute', attribute_type='GEOMETRY', attribute_name='thk')
            thin_ = math_('MULTIPLY', math_('GREATER_THAN', at_t.outputs['Fac'], None, vb=0.001),
                          math_('LESS_THAN', at_t.outputs['Fac'], None, vb=0.55))
            L(math_('SUBTRACT', None, math_('MULTIPLY', thin_, None, vb=0.20), va=0.24), bv.inputs['Radius'])
            dp = node('ShaderNodeVectorMath', operation='DOT_PRODUCT'); L(bv.outputs['Normal'], dp.inputs[0])
            L(geo.outputs['Normal'], dp.inputs[1])
            edgem = mrange(dp.outputs['Value'], 0.990, 0.90, 0.0, 1.0)
        lm = None
        if wash:
            # the gypsum wash (K) worn through to the mud plaster under it: at the foot, at the corners, in patches
            wn = node('ShaderNodeTexNoise'); L(geo.outputs['Position'], wn.inputs['Vector'])
            wn.inputs['Scale'].default_value = 0.9; wn.inputs['Detail'].default_value = 7.0; wn.inputs['Roughness'].default_value = 0.65
            t = math_('SUBTRACT', None, mrange(sz.outputs['Z'], foot + 0.05, foot + 1.1, wash['foot'], 0.0), va=wash['cover'])
            t = math_('SUBTRACT', t, math_('MULTIPLY', edgem, None, vb=0.12))
            wm = mrange(math_('SUBTRACT', wn.outputs['Fac'], t), 0.0, 0.05, 0.0, 1.0)      # 1 where the wash is worn away
            if 'white' in wash:
                # a thin wash: white, the plaster's grain still showing through it, thicker and thinner by the brush
                bn_ = node('ShaderNodeTexNoise'); L(geo.outputs['Position'], bn_.inputs['Vector'])
                bn_.inputs['Scale'].default_value = 2.6; bn_.inputs['Detail'].default_value = 3.0
                th = mrange(bn_.outputs['Fac'], 0.3, 0.7, wash['thin'] * 0.5, wash['thin'] * 1.6)
                lum = node('ShaderNodeRGBToBW'); L(tC.outputs['Color'], lum.inputs[0])
                washed = mixc(th, wash['white'], col)
                shade = math_('MULTIPLY', mrange(lum.outputs[0], 0.10, 0.55, 0.86, 1.06), math_('POWER', k, None, vb=0.6))
                sc_ = node('ShaderNodeVectorMath', operation='SCALE'); L(washed, sc_.inputs[0]); L(shade, sc_.inputs['Scale'])
                col = mixc(wm, sc_.outputs[0], col)
            else:
                under = mixc(0.55, col, wash['under'], 'MULTIPLY')
                col = mixc(wm, col, under)
        if loss:
            # plaster fallen away and the crude brick behind it (K: the houses of crude brick), most at the foot and the corners
            ln = node('ShaderNodeTexNoise'); L(geo.outputs['Position'], ln.inputs['Vector'])
            ln.inputs['Scale'].default_value = 0.65; ln.inputs['Detail'].default_value = 6.0; ln.inputs['Roughness'].default_value = 0.62
            t = math_('SUBTRACT', None, mrange(sz.outputs['Z'], foot + 0.05, foot + 0.8, loss['foot'], 0.0), va=loss['cover'])
            t = math_('SUBTRACT', t, math_('MULTIPLY', edgem, None, vb=0.10))
            df = math_('SUBTRACT', ln.outputs['Fac'], t)
            lm = mrange(df, 0.0, 0.022, 0.0, 1.0)
            rim = math_('SUBTRACT', mrange(df, -0.03, 0.0, 0.0, 1.0), lm)
            bc, bd, br_ = _paths('brown_brick_02')
            bmp = node('ShaderNodeMapping'); bmp.inputs['Scale'].default_value = (1.0 / 1.43, 1.0 / 1.43, 1.0 / 0.95)
            L(tc.outputs['Object'], bmp.inputs['Vector'])
            def btex(path, colour):
                t_ = node('ShaderNodeTexImage', projection='BOX', interpolation='Cubic'); t_.projection_blend = 0.18
                t_.image = img(path, colour); L(bmp.outputs[0], t_.inputs['Vector']); return t_
            bC, bD = btex(bc, True), btex(bd, False)
            bhs = node('ShaderNodeHueSaturation'); bhs.inputs['Saturation'].default_value = 0.22; bhs.inputs['Value'].default_value = 0.95
            L(bC.outputs['Color'], bhs.inputs['Color'])
            mudb = mixc(0.62, bhs.outputs['Color'], srgb(150, 128, 98))
            mudb = mixc(mrange(bD.outputs['Color'], 0.22, 0.45, 0.6, 0.0), mudb, srgb(112, 96, 74))
            col = mixc(lm, col, mudb)
            lighter = node('ShaderNodeVectorMath', operation='SCALE'); L(col, lighter.inputs[0]); lighter.inputs['Scale'].default_value = 1.18
            col = mixc(math_('MULTIPLY', rim, None, vb=0.5), col, lighter.outputs[0])
        if edge > 0:
            pale = node('ShaderNodeVectorMath', operation='SCALE'); L(col, pale.inputs[0]); pale.inputs['Scale'].default_value = 1.15
            col = mixc(math_('MULTIPLY', edgem, None, vb=edge), col, pale.outputs[0])
        if dirt > 0:
            ao = node('ShaderNodeAmbientOcclusion', samples=6, inside=False); ao.inputs['Distance'].default_value = 0.7
            dm = mrange(ao.outputs['AO'], 0.30, 0.95, 1.0, 0.0)
            col = mixc(math_('MULTIPLY', dm, None, vb=dirt), col, srgb(132, 114, 88), 'MULTIPLY')
        if salt:
            # salt carried up from the water and left white at the wall's foot, patchy (a reconstruction)
            sn = node('ShaderNodeTexNoise'); L(geo.outputs['Position'], sn.inputs['Vector']); sn.inputs['Scale'].default_value = 1.3
            sn.inputs['Detail'].default_value = 8.0
            band = math_('MULTIPLY', mrange(sz.outputs['Z'], 1.0, 2.6, 1.0, 0.0), mrange(sz.outputs['Z'], 0.25, 0.7))
            sm = math_('MULTIPLY', band, mrange(sn.outputs['Fac'], 0.45, 0.70))
            col = mixc(math_('MULTIPLY', sm, None, vb=0.55), col, srgb(214, 206, 190))
        if wet:
            w = mrange(sz.outputs['Z'], foot + 0.12, foot + 0.9, 1.0, 0.0)
            col = mixc(math_('MULTIPLY', w, None, vb=0.62), col, srgb(70, 64, 50), 'MULTIPLY')
        P = node('ShaderNodeBsdfPrincipled'); L(col, P.inputs['Base Color'])
        rr = mrange(tR.outputs['Color'], 0.0, 1.0, rough_k[0], rough_k[1]); L(rr, P.inputs['Roughness'])
        bump = node('ShaderNodeBump'); bump.inputs['Strength'].default_value = bump_k; bump.inputs['Distance'].default_value = bump_d
        L(hgt, bump.inputs['Height']); L(bump.outputs['Normal'], P.inputs['Normal'])
        L(P.outputs[0], out.inputs['Surface'])
        if disp:
            # the finer relief as bump (the bulges and the worn tops are in the geometry itself: soften.py)
            kp, kb, ks, kt = disp
            h = math_('MULTIPLY', math_('SUBTRACT', hgt, None, vb=0.5), None, vb=kp)
            if ks > 0:
                sv2 = node('ShaderNodeVectorMath', operation='MULTIPLY'); L(geo.outputs['Position'], sv2.inputs[0])
                sv2.inputs[1].default_value = (0.7, 0.7, 3.2)
                sn2 = node('ShaderNodeTexNoise'); L(sv2.outputs[0], sn2.inputs['Vector']); sn2.inputs['Scale'].default_value = 1.4
                sn2.inputs['Detail'].default_value = 3.0
                h = math_('ADD', h, math_('MULTIPLY', math_('SUBTRACT', sn2.outputs['Fac'], None, vb=0.5), None, vb=ks))
            if lm is not None:
                h = math_('SUBTRACT', h, math_('MULTIPLY', lm, None, vb=loss['depth']))
                h = math_('ADD', h, math_('MULTIPLY', lm, math_('MULTIPLY', math_('SUBTRACT', bD.outputs['Color'], None, vb=0.5),
                                                                None, vb=0.012)))
            dn = node('ShaderNodeDisplacement'); dn.inputs['Midlevel'].default_value = 0.0; dn.inputs['Scale'].default_value = 1.0
            L(h, dn.inputs['Height']); L(dn.outputs['Displacement'], out.inputs['Displacement'])
            m.displacement_method = 'BUMP'
        m['credit'] = tex
        return m

    bit = srgb(84, 72, 58)                     # old bitumen, dusty and sun-bleached
    J = (0.22, 0.45, bit)
    return {
        'brick_ph': material('brick_ph', 'brown_brick_02', (1.43, 0.80), srgb(204, 172, 126), sat=0.78, val=1.02, tint_k=0.30,
                             joints=J, bump_k=0.8, bump_d=0.02, rough_k=(0.78, 0.95), wet=True, salt=True,
                             streaks=0.20, dust=0.10, macro=0.26, mottle=0.13, disp=(0.014, 0.012, 0.0, 0.03), edge=0.22,
                             dirt=0.35, hvk=0.05),
        'pier_ph': material('pier_ph', 'brown_brick_02', (1.40, 0.78), srgb(196, 164, 120), sat=0.78, val=0.98, tint_k=0.30,
                            joints=J, bump_k=0.8, bump_d=0.02, rough_k=(0.78, 0.95), wet=True, salt=True,
                            streaks=0.18, dust=0.08, macro=0.14, disp=(0.014, 0.010, 0.0, 0.0), edge=0.18, dirt=0.3),
        'tower_ph': material('tower_ph', 'brown_brick_02', (1.45, 0.80), srgb(206, 176, 130), sat=0.72, val=1.03, tint_k=0.32,
                             joints=J, bump_k=0.8, bump_d=0.02, rough_k=(0.78, 0.95), streaks=0.18, dust=0.12, salt=True,
                             macro=0.28, mottle=0.14, disp=(0.014, 0.012, 0.0, 0.03), edge=0.22, dirt=0.4, hvk=0.04),
        # the houses (K, the Great House in Merkes): "The mud-brick walls were plastered with mud, and over this was a wash of white
        # gypsum mortar". The mud plaster: Clay Plaster (Poly Haven), a rough hand-laid earthen plaster, nearly its own colour; the
        # wash: thin, white, on the plaster's own grain, worn through to it at the foot, at the corners and in patches; here and
        # there the plaster fallen from the crude brick (the wear and its amounts: a reconstruction). Bare mud on some houses.
        'mudplaster': material('mudplaster', 'clay_plaster', (2.5, 2.5), srgb(172, 148, 114), sat=0.9, val=1.12, tint_k=0.34,
                               bump_k=1.5, bump_d=0.018, rough_k=(0.85, 1.0), streaks=0.10, dust=0.08, macro=0.20, mottle=0.10,
                               wet=True, foot=3.4, disp=(0.006, 0.0, 0.004, 0.0), loss=dict(cover=0.72, foot=0.16, depth=0.02),
                               edge=0.25, dirt=0.5, hvk=0.12),
        'mudplaster_lt': material('mudplaster_lt', 'clay_plaster', (2.7, 2.7), srgb(190, 168, 132), sat=0.85, val=1.28,
                                  tint_k=0.34, rot=0.9, bump_k=1.5, bump_d=0.018, rough_k=(0.85, 1.0), streaks=0.10, dust=0.10,
                                  macro=0.18, mottle=0.10, wet=True, foot=3.4, disp=(0.006, 0.0, 0.004, 0.0),
                                  wash=dict(cover=0.42, foot=0.22, white=srgb(232, 226, 210), thin=0.16),
                                  loss=dict(cover=0.74, foot=0.16, depth=0.02), edge=0.25, dirt=0.5, hvk=0.12),
        # the precinct's walls: the same, the wash kept fresher (a reconstruction)
        'whitewash': material('whitewash', 'clay_plaster', (2.6, 2.6), srgb(178, 154, 118), sat=0.85, val=1.15, tint_k=0.32,
                              rot=0.4, bump_k=1.4, bump_d=0.016, rough_k=(0.8, 0.95), streaks=0.10, dust=0.08, macro=0.12,
                              mottle=0.06, wet=True, foot=4.0, disp=(0.006, 0.0, 0.004, 0.0),
                              wash=dict(cover=0.80, foot=0.18, white=srgb(236, 230, 216), thin=0.10),
                              loss=dict(cover=0.82, foot=0.08, depth=0.02), edge=0.2, dirt=0.45, hvk=0.05),
        'street': material('street', 'clay_floor_001', (2.0, 2.0), srgb(170, 150, 118), sat=0.6, val=1.2, tint_k=0.35,
                           bump_k=0.5, bump_d=0.02, rough_k=(0.88, 1.0), dust=0.18, macro=0.12, disp=(0.008, 0.01, 0.0, 0.0),
                           dirt=0.3),
        # the houses' street walls: mud plaster under "a wash of white gypsum mortar" (K, the Great House in Merkes), worn and
        # splashed at the foot by the street's dust (the wear: a reconstruction). foot: the west bank's ground
        'gypsum': material('gypsum', 'clay_plaster', (2.6, 2.6), srgb(176, 152, 116), sat=0.85, val=1.15, tint_k=0.36, rot=0.4,
                           bump_k=1.5, bump_d=0.018, rough_k=(0.82, 0.97), wet=True, streaks=0.12, dust=0.10, macro=0.16,
                           mottle=0.08, foot=3.4, disp=(0.006, 0.0, 0.004, 0.0),
                           wash=dict(cover=0.70, foot=0.26, white=srgb(234, 228, 212), thin=0.12),
                           loss=dict(cover=0.76, foot=0.12, depth=0.022), edge=0.25, dirt=0.5, hvk=0.08),
        # the stone over the bridge's piers (K: "very probable that the brick piers were roofed over with stone"; H 1.186: stones
        # "binding them together with iron and lead"): cut blocks, from Large Sandstone Blocks (the kind of stone: a reconstruction)
        'capstone_ph': material('capstone_ph', 'cap_blocks', (2.6, 2.6), srgb(184, 172, 148), sat=0.55, val=1.1, tint_k=0.35,
                                bump_k=0.8, bump_d=0.02, rough_k=(0.75, 0.95), streaks=0.15, dust=0.12, macro=0.12,
                                disp=(0.012, 0.006, 0.0, 0.0), edge=0.22, dirt=0.3),
        # the bridge's square-hewn logs (H 1.186): Rough Wood, its grain along each log, weathered grey-brown on every face by
        # sun and handling (they are taken up every night, H 1.186), each log its own tone (the kind of wood is not known: a
        # reconstruction)
        'logs': material('logs', 'rough_wood', (1.1, 1.1), srgb(136, 116, 94), sat=0.55, val=1.0, tint_k=0.30,
                         bump_k=1.2, bump_d=0.012, rough_k=(0.72, 0.95), dust=0.12, macro=0.16, mottle=0.12, edge=0.1,
                         dirt=0.6, hvk=0.28),
        # the doors: palm boards smeared with bitumen (Strabo xvi.1.5, quoted by Koldewey), worn at the edges to the wood
        'doorleaf': material('doorleaf', 'rough_wood', (0.5, 1.4), srgb(40, 31, 24), sat=0.7, val=0.6, tint_k=0.80, rot=1.5708,
                             bump_k=0.9, bump_d=0.004, rough_k=(0.36, 0.62), dust=0.10, macro=0.14, mottle=0.12, edge=0.30, dirt=0.25),
        # the street's trodden earth: Brown Mud Dry, pale with dust (K: "the streets are usually unpaved")
        'street_earth': material('street_earth', 'brown_mud_dry', (1.5, 1.5), srgb(188, 168, 132), sat=0.7, val=1.22, tint_k=0.18,
                                 bump_k=1.1, bump_d=0.03, rough_k=(0.9, 1.0), dust=0.16, macro=0.22, mottle=0.14, dirt=0.35),
        'earth_ph': material('earth_ph', 'brown_mud_dry', (1.3, 1.3), srgb(160, 138, 104), sat=0.7, val=1.15, tint_k=0.30,
                             bump_k=0.8, bump_d=0.03, rough_k=(0.88, 1.0), dust=0.15, macro=0.16),
    }
