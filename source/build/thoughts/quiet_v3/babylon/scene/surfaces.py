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
CREDITS = {
    'brown_brick_02': ('Brown Brick 02', 'Rob Tuytel'),
    'clay_block_wall': ('Clay Block Wall', 'Amal Kumar'),
    'clay_plaster': ('Clay Plaster', 'Amal Kumar'),
    'damaged_plaster': ('Damaged Plaster', 'Amal Kumar'),
    'clay_floor_001': ('Clay Floor 001', 'Dimitrios Savva (photography), Rico Cilliers (processing)'),
    'brown_mud_dry': ('Brown Mud Dry', 'Rob Tuytel'),
}


def _paths(name):
    d = PH2 if os.path.exists(os.path.join(PH2, name + '_Diffuse_2k.jpg')) else PH1
    return (os.path.join(d, name + '_Diffuse_2k.jpg'), os.path.join(d, name + '_Displacement_2k.jpg'),
            os.path.join(d, name + '_Rough_2k.jpg'))


def make(bpy, srgb, night=False):
    def img(path, colour=True):
        im = bpy.data.images.load(path, check_existing=True)
        if not colour:
            im.colorspace_settings.name = 'Non-Color'
        return im

    def material(name, tex, tile, tint, sat=0.8, val=1.0, tint_k=0.35, joints=None, bump_k=0.7, bump_d=0.02, rough_k=(0.75, 1.0),
                 wet=False, salt=False, streaks=0.0, dust=0.12, macro=0.10, rot=0.0):
        """tile: (metres along the face, metres up the face); joints: (low, high, colour) to darken the photograph's joints
        (its height under low..high) to colour"""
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
        if streaks > 0:
            sv = node('ShaderNodeVectorMath', operation='MULTIPLY'); L(geo.outputs['Position'], sv.inputs[0])
            sv.inputs[1].default_value = (1.6, 1.6, 0.10)
            st = node('ShaderNodeTexNoise'); L(sv.outputs[0], st.inputs['Vector']); st.inputs['Scale'].default_value = 1.0
            st.inputs['Detail'].default_value = 6.0
            k = math_('MULTIPLY', k, mrange(st.outputs['Fac'], 0.35, 0.75, 1.0 - streaks, 1.0 + 0.3 * streaks))
        aged = node('ShaderNodeVectorMath', operation='SCALE'); L(col, aged.inputs[0]); L(k, aged.inputs['Scale'])
        col = mixc(dust, aged.outputs[0], srgb(186, 168, 136))
        sz = node('ShaderNodeSeparateXYZ'); L(geo.outputs['Position'], sz.inputs[0])
        if salt:
            # salt carried up from the water and left white at the wall's foot, patchy (a reconstruction)
            sn = node('ShaderNodeTexNoise'); L(geo.outputs['Position'], sn.inputs['Vector']); sn.inputs['Scale'].default_value = 1.3
            sn.inputs['Detail'].default_value = 8.0
            band = math_('MULTIPLY', mrange(sz.outputs['Z'], 1.0, 2.6, 1.0, 0.0), mrange(sz.outputs['Z'], 0.25, 0.7))
            sm = math_('MULTIPLY', band, mrange(sn.outputs['Fac'], 0.45, 0.70))
            col = mixc(math_('MULTIPLY', sm, None, vb=0.55), col, srgb(214, 206, 190))
        if wet:
            w = mrange(sz.outputs['Z'], 0.12, 0.9, 1.0, 0.0)
            col = mixc(math_('MULTIPLY', w, None, vb=0.62), col, srgb(70, 64, 50), 'MULTIPLY')
        P = node('ShaderNodeBsdfPrincipled'); L(col, P.inputs['Base Color'])
        rr = mrange(tR.outputs['Color'], 0.0, 1.0, rough_k[0], rough_k[1]); L(rr, P.inputs['Roughness'])
        bump = node('ShaderNodeBump'); bump.inputs['Strength'].default_value = bump_k; bump.inputs['Distance'].default_value = bump_d
        L(hgt, bump.inputs['Height']); L(bump.outputs['Normal'], P.inputs['Normal'])
        L(P.outputs[0], out.inputs['Surface'])
        m['credit'] = tex
        return m

    bit = srgb(84, 72, 58)                     # old bitumen, dusty and sun-bleached
    J = (0.22, 0.45, bit)
    return {
        'brick_ph': material('brick_ph', 'brown_brick_02', (1.43, 0.80), srgb(204, 172, 126), sat=0.78, val=1.02, tint_k=0.30,
                             joints=J, bump_k=0.8, bump_d=0.02, rough_k=(0.78, 0.95), wet=True, salt=True,
                             streaks=0.26, dust=0.10, macro=0.18),
        'pier_ph': material('pier_ph', 'brown_brick_02', (1.40, 0.78), srgb(196, 164, 120), sat=0.78, val=0.98, tint_k=0.30,
                            joints=J, bump_k=0.8, bump_d=0.02, rough_k=(0.78, 0.95), wet=True, salt=True,
                            streaks=0.18, dust=0.08, macro=0.14),
        'tower_ph': material('tower_ph', 'brown_brick_02', (1.45, 0.80), srgb(206, 176, 130), sat=0.72, val=1.03, tint_k=0.32,
                             joints=J, bump_k=0.8, bump_d=0.02, rough_k=(0.78, 0.95), streaks=0.30, dust=0.12,
                             macro=0.20),
        'mudplaster': material('mudplaster', 'clay_block_wall', (2.0, 2.0), srgb(178, 156, 124), sat=0.62, val=1.25, tint_k=0.30,
                               bump_k=0.9, bump_d=0.03, rough_k=(0.85, 1.0), streaks=0.20, dust=0.10, macro=0.14),
        'mudplaster_lt': material('mudplaster_lt', 'clay_plaster', (2.0, 2.0), srgb(196, 178, 146), sat=0.55, val=1.5, tint_k=0.40,
                                  bump_k=0.6, bump_d=0.02, rough_k=(0.85, 1.0), streaks=0.25, dust=0.12, macro=0.12),
        'whitewash': material('whitewash', 'damaged_plaster', (1.85, 1.85), srgb(226, 218, 200), sat=0.25, val=1.05, tint_k=0.45,
                              bump_k=0.6, bump_d=0.02, rough_k=(0.8, 0.95), streaks=0.18, dust=0.10, macro=0.08),
        'street': material('street', 'clay_floor_001', (2.0, 2.0), srgb(170, 150, 118), sat=0.6, val=1.2, tint_k=0.35,
                           bump_k=0.5, bump_d=0.02, rough_k=(0.88, 1.0), dust=0.18, macro=0.12),
        'earth_ph': material('earth_ph', 'brown_mud_dry', (1.3, 1.3), srgb(160, 138, 104), sat=0.7, val=1.15, tint_k=0.30,
                             bump_k=0.8, bump_d=0.03, rough_k=(0.88, 1.0), dust=0.15, macro=0.16),
    }
