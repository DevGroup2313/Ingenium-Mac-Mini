"""Mirabilia: true light and true stuff. Skies photographed in high range light the scenes (Poly Haven, CC0); a sun lamp
stands in for the photograph's own sun, so that its shadows are clean; stone and earth keep the colour they are given."""
import urllib.request
from lib import *
import lib, photo, noise as nz

HDR = os.path.join(CACHE, 'hdri')
SKIES = dict(cumulus='kloofendal_48d_partly_cloudy_puresky', evening='kloppenheim_06_puresky', gold='evening_road_01_puresky', soft='sunflowers_puresky', bay='table_mountain_1_puresky', bay2='table_mountain_2_puresky',
             clear='qwantani_puresky', dusk='industrial_sunset_02_puresky', heavy='citrus_orchard_puresky', moon='kloppenheim_02_puresky', moonrise='qwantani_moonrise_puresky', stars='rogland_clear_night')


def get(url, path):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=300) as r: b = r.read()
        open(path + '.part', 'wb').write(b); os.replace(path + '.part', path)
    return path


def hdri(name, res='4k'):
    aid = SKIES.get(name, name); p = f'{HDR}/{aid}_{res}.hdr'
    if os.path.exists(p): return p
    j = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.polyhaven.com/files/' + aid, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read())['hdri']
    return get(j[res]['hdr']['url'], p)


def dome(name, cap=6.0, res='4k'):
    """The sky without its sun: (path of a copy with the sun taken down, the sun's place in it as (x 0..1, height in degrees))."""
    p = f'{HDR}/{SKIES.get(name, name)}_{res}_dome{cap}.npy'; q = p[:-4] + '.exr'
    if not os.path.exists(p):
        import OpenEXR
        a = photo.readhdr(hdri(name, res)); L = a @ np.array([.2126, .7152, .0722], np.float32); y, x = np.unravel_index(np.argmax(cv2_blur(L)), L.shape); h, w = L.shape; k = np.minimum(1, cap / np.maximum(L, 1e-6))[..., None]
        OpenEXR.File({'compression': OpenEXR.ZIP_COMPRESSION, 'type': OpenEXR.scanlineimage}, {'RGB': (a * k).astype(np.float16)}).write(q); np.save(p, np.array([x / w, 90 - 180 * y / h, float(np.median(L[:h // 2]))]))
    return (q, *np.load(p))


def cv2_blur(L):
    import cv2
    return cv2.GaussianBlur(L, (0, 0), 3)


def light(sky_='cumulus', az=125, el=38, sun_=8.0, col='#ffe9c9', s=1.0, turn=None, cap=6.0, soft=.6, tint=None, res='4k'):
    """Light a scene with a photographed sky. The sky is turned so that its own sun stands at az (0 behind the picture, 90 its
    right, 180 behind the camera); the lamp takes the sun's part, at height el."""
    q, x, e0, med = dome(sky_, cap, res); w = bpy.context.scene.world; nt = w.node_tree
    if nt is None: w.use_nodes = True; nt = w.node_tree
    N, L = nt.nodes, nt.links; N.clear(); o = N.new('ShaderNodeOutputWorld'); b = N.new('ShaderNodeBackground'); g = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); i = N.new('ShaderNodeTexEnvironment'); i.image = bpy.data.images.load(q, check_existing=True); i.image.colorspace_settings.name = 'Linear Rec.709'
    # in Blender the middle of the panorama faces -Y... its x runs with the angle from there; put the photograph's sun at az
    th = math.radians(turn if turn is not None else az); a_img = (x - .5) * TAU                  # the sun's angle from the middle of the picture, to the right
    m.inputs['Rotation'].default_value = (0, 0, th - a_img + math.pi * .5); L.new(g.outputs['Generated'], m.inputs[0]); L.new(m.outputs[0], i.inputs[0]); c = i.outputs[0]
    if tint: t = N.new('ShaderNodeMix'); t.data_type = 'RGBA'; t.blend_type = 'MULTIPLY'; t.inputs[0].default_value = 1; L.new(c, t.inputs[6]); t.inputs[7].default_value = rgb(tint); c = t.outputs[2]
    L.new(c, b.inputs[0]); b.inputs[1].default_value = s; L.new(b.outputs[0], o.inputs[0])
    try: w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 1024
    except Exception: pass
    if sun_: lib.sun(az, el, sun_, col, soft)
    return i, m


# ---------------------------------------------------------------- true stuff
_files, _means = {}, {}


def tex(aid, kind='Diffuse', res='2k', ext='jpg'):
    d = os.path.join(CACHE, 'tex', aid); p = f'{d}/{kind}_{res}.{ext}'
    if os.path.exists(p): return p
    if aid not in _files: _files[aid] = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.polyhaven.com/files/' + aid, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read())
    j = _files[aid]; k = kind if kind in j else next((q for q in j if q.lower().startswith(kind.lower()[:4])), None)
    if k is None: return None
    r = res if res in j[k] else sorted(j[k])[0]; e = ext if ext in j[k][r] else 'jpg'; return get(j[k][r][e]['url'], f'{d}/{kind}_{res}.{e}')


def mean(aid):
    """The average colour of a scan, in linear light: what it is divided by, so that a wall takes the colour it is told."""
    if aid not in _means:
        q = os.path.join(CACHE, 'tex', aid, 'mean.json')
        if os.path.exists(q): _means[aid] = json.load(open(q))
        else:
            from PIL import Image
            a = np.asarray(Image.open(tex(aid)).convert('RGB').resize((256, 256), Image.BOX), np.float64) / 255; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); _means[aid] = [float(x) for x in a.reshape(-1, 3).mean(0)]; json.dump(_means[aid], open(q, 'w'))
    return _means[aid]


def mat(aid, scale=2.0, col=None, own=.35, con=1.0, bump=1.0, rough=None, res='2k', vary=0, hue=0, tint=False, pal=None, grime=None, drip=0, top=None, coat=0, metal=0, coord='Object', wet=None, emit=0, blotch=None, flip=None, key=None, brick=None, under=None, stain=None, moss=None):
    """A scanned surface that keeps the colour it is given. col is its mean colour; own is how much of the scan's own colouring
    stays (0 none, 1 all); con its contrast. tint reads each part's shade from the mesh; vary and hue shift every copy a
    little; pal=[...] lets each copy take one of several colours. grime=(colour, distance, amount) darkens the corners; drip
    runs weather down the wall; top=(id, scale, colour, from, to) lies on what faces up; blotch=(colour, size, amount)."""
    # coord='M' lays the scan flat on every wall, in metres. brick=(width, height, joint, how much the blocks differ, [colours]);
    # under=(scan, scale, colour, how much shows) lets another skin show through in patches; stain=(colour, size, amount) is the
    # weather of years, seen from afar; moss=(colour, amount) grows where it is damp and low.
    k = key or 'T' + repr((aid, scale, col, own, con, bump, rough, res, vary, hue, tint, pal, grime, drip, top, coat, metal, coord, wet, emit, blotch, brick, under, stain, moss))
    if k in lib._mats: return lib._mats[k]
    m = bpy.data.materials.new('t%d' % len(lib._mats)); lib._mats[k] = m; nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    N, L = nt.nodes, nt.links; bs = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None) or N.new('ShaderNodeBsdfPrincipled'); out = next((n for n in N if n.type == 'OUTPUT_MATERIAL'), None) or N.new('ShaderNodeOutputMaterial'); L.new(bs.outputs[0], out.inputs[0]); tc = N.new('ShaderNodeTexCoord'); geo = N.new('ShaderNodeNewGeometry'); P = geo.outputs['Position'] if coord == 'World' else tc.outputs['Object' if coord == 'M' else coord]; UVM = None
    if coord == 'M': UVM = N.new('ShaderNodeUVMap'); UVM.uv_map = 'M'; UVM = UVM.outputs[0]

    def link(v, s):
        if hasattr(v, 'links'): L.new(v, s)
        else: s.default_value = v

    def mix(f, a, b, mode='MIX'):
        n = N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = mode; n.clamp_result = False
        for s, v in ((n.inputs[0], f), (n.inputs[6], a), (n.inputs[7], b)): link(v, s)
        return n.outputs[2]

    def math_(op, *a, clamp=False):
        n = N.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
        for i, v in enumerate(a): link(v, n.inputs[i])
        return n.outputs[0]

    def ramp(v, a, b, c=0.0, d=1.0, smooth=False):
        n = N.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP' if smooth else 'LINEAR'
        for i, q in enumerate((v, a, b, c, d)): link(q, n.inputs[i])
        return n.outputs[0]

    def noise_(sc, det=5, rough_=.55, stretch=None):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = rough_; v = P
        if stretch: mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L.new(P, mp.inputs[0]); v = mp.outputs[0]
        L.new(v, n.inputs['Vector']); return n.outputs[0]

    def img(a, kind, sc, data, ext='jpg'):
        p = tex(a, kind, res, ext)
        if p is None: return None
        i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p, check_existing=True); i.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; i.projection = 'FLAT' if UVM else 'BOX'; i.projection_blend = 0 if UVM else .18; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / sc,) * 3
        if flip: mp.inputs['Rotation'].default_value = flip
        L.new(UVM or P, mp.inputs[0]); L.new(mp.outputs[0], i.inputs[0]); return i.outputs[0]

    def even(a, sc, colour, own_, con_):
        """The scan divided by its own mean, then given the colour asked for."""
        c = img(a, 'Diffuse', sc, False); q = mean(a); d = N.new('ShaderNodeVectorMath'); d.operation = 'DIVIDE'; L.new(c, d.inputs[0]); d.inputs[1].default_value = q; c = d.outputs[0]
        if con_ != 1: g = N.new('ShaderNodeGamma'); g.inputs[1].default_value = con_; L.new(c, g.inputs[0]); c = g.outputs[0]
        if own_ < 1: bw = N.new('ShaderNodeVectorMath'); bw.operation = 'DOT_PRODUCT'; L.new(c, bw.inputs[0]); bw.inputs[1].default_value = (.2126, .7152, .0722); c = mix(own_, mix(1.0, (1, 1, 1, 1), bw.outputs['Value'], 'MULTIPLY'), c)
        return mix(1.0, c, colour, 'MULTIPLY')
    base = rgb(col) if col else (*mean(aid), 1); oi = N.new('ShaderNodeObjectInfo')
    if pal:
        r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = rgb(pal[0]); e[1].position = 1 / len(pal); e[1].color = rgb(pal[1 % len(pal)])
        for i in range(2, len(pal)): x = e.new(i / len(pal)); x.color = rgb(pal[i])
        L.new(oi.outputs['Random'], r.inputs[0]); base = r.outputs[0]
    c = even(aid, scale, base, own, con); hgt = img(aid, 'Displacement', scale, True, 'png'); rg = img(aid, 'Rough', scale, True) if rough is None else None; joint = None
    if under:
        q = ramp(math_('ADD', noise_(1 / 2.6, 8, .62), math_('MULTIPLY', math_('SUBTRACT', noise_(1 / .5, 6, .6), .5), .35)), .60 - under[3] * .22, .62 - under[3] * .22); c = mix(q, c, even(under[0], under[1], rgb(under[2]) if under[2] else (*mean(under[0]), 1), .8, 1.1)); h2 = img(under[0], 'Displacement', under[1], True, 'png'); hgt = math_('ADD', math_('MULTIPLY', hgt, math_('SUBTRACT', 1.0, q)), math_('MULTIPLY', math_('SUBTRACT', h2, .55), q)) if h2 and hgt else hgt
    if brick:
        w_, h_, j_, a_ = brick[:4]; b = N.new('ShaderNodeTexBrick'); b.offset = .5; L.new(UVM or P, b.inputs['Vector'])
        for n_, v_ in (('Color1', (0, 0, 0, 1)), ('Color2', (1, 1, 1, 1)), ('Mortar', (.5, .5, .5, 1)), ('Scale', 1.0), ('Mortar Size', j_), ('Mortar Smooth', .25), ('Bias', 0.0), ('Brick Width', w_), ('Row Height', h_)): b.inputs[n_].default_value = v_
        rd = b.outputs['Color']; joint = b.outputs['Fac']; c = mix(1.0, c, ramp(rd, 0, 1, 1 - a_, 1 + a_ * .8), 'MULTIPLY')
        if len(brick) > 4:
            r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = rgb(brick[4][0]); e[1].position = 1 / len(brick[4]); e[1].color = rgb(brick[4][1 % len(brick[4])])
            for i in range(2, len(brick[4])): x = e.new(i / len(brick[4])); x.color = rgb(brick[4][i])
            L.new(math_('FRACT', math_('MULTIPLY', rd, 7.31)), r.inputs[0]); q = N.new('ShaderNodeVectorMath'); q.operation = 'DIVIDE'; L.new(r.outputs[0], q.inputs[0]); q.inputs[1].default_value = rgb(col)[:3] if col else mean(aid); c = mix(1.0, c, q.outputs[0], 'MULTIPLY')
        c = mix(math_('MULTIPLY', joint, .75), c, mix(1.0, c, (.30, .26, .21, 1), 'MULTIPLY'))
    if tint: v = N.new('ShaderNodeVertexColor'); v.layer_name = 'Col'; c = mix(1.0, c, v.outputs[0], 'MULTIPLY')
    if vary or hue:
        q = math_('FRACT', math_('MULTIPLY', oi.outputs['Random'], 37.7)); c = mix(1.0, c, ramp(q, 0, 1, 1 - vary, 1 + vary), 'MULTIPLY') if vary else c
        if hue: h = N.new('ShaderNodeHueSaturation'); L.new(ramp(math_('FRACT', math_('MULTIPLY', oi.outputs['Random'], 91.3)), 0, 1, .5 - hue, .5 + hue), h.inputs['Hue']); L.new(c, h.inputs['Color']); c = h.outputs[0]
    if blotch: c = mix(math_('MULTIPLY', ramp(noise_(1 / blotch[1], 7), .47, .62), blotch[2]), c, mix(1.0, c, rgb(blotch[0]), 'MULTIPLY'))
    if stain: c = mix(math_('MULTIPLY', ramp(noise_(1 / stain[1], 9, .62, (1, 1, .45)), .46, .66), stain[2]), c, mix(1.0, c, rgb(stain[0]), 'MULTIPLY'))
    if moss: s_ = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], s_.inputs[0]); q = math_('ADD', noise_(1 / 3.5, 9, .66), math_('MULTIPLY', s_.outputs[2], .16)); c = mix(math_('MULTIPLY', ramp(q, .56, .70), moss[1]), c, mix(.55, mix(1.0, c, rgb(moss[0]), 'MULTIPLY'), rgb(moss[0])))
    if drip: c = mix(math_('MULTIPLY', ramp(noise_(1.0, 6, .6, (2.6, 2.6, .16)), .5, .74), drip), c, mix(1.0, c, (.42, .36, .30, 1), 'MULTIPLY'))
    if grime:
        a = N.new('ShaderNodeAmbientOcclusion'); a.samples = 5; a.inputs['Distance'].default_value = grime[1]; q = math_('ADD', math_('SUBTRACT', 1.0, a.outputs['AO']), math_('MULTIPLY', math_('SUBTRACT', noise_(1.4 / grime[1], 5), .5), .5)); c = mix(math_('MULTIPLY', ramp(q, .22, .85), grime[2]), c, mix(1.0, c, rgb(grime[0]), 'MULTIPLY'))
    if top:
        s = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], s.inputs[0]); q = math_('ADD', s.outputs[2], math_('MULTIPLY', math_('SUBTRACT', noise_(2.2 / top[1], 7), .5), .55)); c = mix(ramp(q, top[3], top[4], smooth=True), c, even(top[0], top[1], rgb(top[2]) if top[2] else (*mean(top[0]), 1), .8, 1))
    L.new(c, bs.inputs['Base Color']); bs.inputs['Coat Weight'].default_value = coat; bs.inputs['Coat Roughness'].default_value = .12; bs.inputs['Metallic'].default_value = metal
    if rg: L.new(rg, bs.inputs['Roughness'])
    else: bs.inputs['Roughness'].default_value = rough if rough is not None else .85
    if bump and joint and hgt: hgt = math_('SUBTRACT', hgt, math_('MULTIPLY', joint, .9))
    if bump and hgt: b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = .022 * scale * bump; L.new(hgt, b.inputs['Height']); L.new(b.outputs[0], bs.inputs['Normal'])
    if emit: L.new(c, bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = emit
    return m


def tone(me, gain=(1, 1, 1), sat=1.0, con=1.0, rough=None, keep=None):
    """Grade a shared model's own colours, in place: gain is a multiplier for red, green and blue in linear light."""
    for m in me.materials:
        if m is None or m.node_tree is None or m.get('toned'): continue
        if keep and not any(k in m.name.lower() for k in keep): continue
        N, L = m.node_tree.nodes, m.node_tree.links; bs = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None)
        if bs is None: continue
        s = bs.inputs['Base Color']; src = s.links[0].from_socket if s.links else None; m['toned'] = 1
        if src is None: c = s.default_value; s.default_value = (*[c[i] * gain[i] for i in range(3)], 1); continue
        if con != 1: g = N.new('ShaderNodeGamma'); g.inputs[1].default_value = con; L.new(src, g.inputs[0]); src = g.outputs[0]
        if sat != 1: h = N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; L.new(src, h.inputs['Color']); src = h.outputs[0]
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.clamp_result = False; x.inputs[0].default_value = 1; L.new(src, x.inputs[6]); x.inputs[7].default_value = (*gain, 1); L.new(x.outputs[2], s)
        if rough is not None:
            r = bs.inputs['Roughness']
            for l in list(r.links): L.remove(l)
            r.default_value = rough
    return me


def crag(me, gain=(1.14, 1.10, .92), near=(('marble_cliff_01', 34, .8), ('marble_cliff_06', 9, .7)), bump=1.0, leaf='#6f7f3e'):
    """A scanned mountain seen close: its own picture gives the colours, scans of real cliffs give the grain, the cracks and the
    relief that the drone could not see. The mesh must be in metres."""
    for m in me.materials:
        if m is None or m.node_tree is None or m.get('toned'): continue
        N, L = m.node_tree.nodes, m.node_tree.links; bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); s = bs.inputs['Base Color']; src = s.links[0].from_socket; m['toned'] = 1; P = N.new('ShaderNodeTexCoord').outputs['Object']

        def mix(f, a, b, mode='MIX'):
            n = N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = mode; n.clamp_result = False
            for q, v in ((n.inputs[0], f), (n.inputs[6], a), (n.inputs[7], b)): (L.new(v, q) if hasattr(v, 'links') else setattr(q, 'default_value', v))
            return n.outputs[2]

        def mt(op, *a):
            n = N.new('ShaderNodeMath'); n.operation = op
            for i, v in enumerate(a): (L.new(v, n.inputs[i]) if hasattr(v, 'links') else setattr(n.inputs[i], 'default_value', v))
            return n.outputs[0]

        def img(a, kind, sc, data, ext='jpg'):
            i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(tex(a, kind, '2k', ext), check_existing=True); i.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; i.projection = 'BOX'; i.projection_blend = .25; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / sc,) * 3; L.new(P, mp.inputs[0]); L.new(mp.outputs[0], i.inputs[0]); return i.outputs[0]
        sp = N.new('ShaderNodeSeparateColor'); L.new(src, sp.inputs[0]); rt = mt('DIVIDE', sp.outputs[1], mt('MAXIMUM', sp.outputs[0], .002)); r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; L.new(rt, r.inputs[0]); r.inputs[1].default_value = .99; r.inputs[2].default_value = 1.12; green = r.outputs[0]; bare = mt('SUBTRACT', 1.0, green)
        c = mix(1.0, src, (*gain, 1), 'MULTIPLY'); rock = c; nrm = None
        for a, sc, k in near:
            d = N.new('ShaderNodeVectorMath'); d.operation = 'DIVIDE'; L.new(img(a, 'Diffuse', sc, False), d.inputs[0]); d.inputs[1].default_value = mean(a); bw = N.new('ShaderNodeVectorMath'); bw.operation = 'DOT_PRODUCT'; L.new(d.outputs[0], bw.inputs[0]); bw.inputs[1].default_value = (.2126, .7152, .0722); g = mix(.35, mix(1.0, (1, 1, 1, 1), bw.outputs['Value'], 'MULTIPLY'), d.outputs[0]); rock = mix(k, rock, mix(1.0, rock, g, 'MULTIPLY')); b = N.new('ShaderNodeBump'); b.inputs['Distance'].default_value = .035 * sc * bump; L.new(bare, b.inputs['Strength']); L.new(img(a, 'Displacement', sc, True, 'png'), b.inputs['Height'])
            if nrm: L.new(nrm, b.inputs['Normal'])
            nrm = b.outputs[0]
        n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 1.1; n1.inputs['Detail'].default_value = 6; n1.inputs['Roughness'].default_value = .7; L.new(P, n1.inputs['Vector']); rr = N.new('ShaderNodeMapRange'); L.new(n1.outputs[0], rr.inputs[0]); rr.inputs[1].default_value = .3; rr.inputs[2].default_value = .72; rr.inputs[3].default_value = .25; rr.inputs[4].default_value = 1.9; gr = mix(1.0, mix(.45, c, rgb(leaf)), rr.outputs[0], 'MULTIPLY'); b = N.new('ShaderNodeBump'); b.inputs['Distance'].default_value = .8; L.new(green, b.inputs['Strength']); L.new(n1.outputs[0], b.inputs['Height']); L.new(nrm, b.inputs['Normal']); L.new(mix(green, rock, gr), s); L.new(b.outputs[0], bs.inputs['Normal'])
        for l in list(bs.inputs['Roughness'].links): L.remove(l)
        bs.inputs['Roughness'].default_value = .95; bs.inputs['Specular IOR Level'].default_value = .25
    return me


def picture(exr, out, expo=1.0, look='AgX - Medium High Contrast', white=(1, 1, 1), sat=1.0, sharp=.35, shade=None, bright=None):
    """The render as a photograph, over its own sky if it has one."""
    import paint, cv2
    from PIL import Image
    c, a, _ = paint.load(exr); return develop(c, out, expo, look, white, sat, sharp)


def develop(c, out=None, expo=1.0, look='AgX - Medium High Contrast', white=(1, 1, 1), sat=1.0, sharp=.35):
    import cv2
    from PIL import Image
    c = photo.film(np.maximum(c, 0) * np.array(white, np.float32) * expo, look)
    if sat != 1: l = (c @ np.array([.2126, .7152, .0722], np.float32))[..., None]; c = np.clip(l + (c - l) * sat, 0, 1)
    if sharp: l = cv2.cvtColor(c.astype(np.float32), cv2.COLOR_RGB2GRAY); c = np.clip(c + (sharp * (l - cv2.GaussianBlur(l, (0, 0), .9)))[..., None], 0, 1)
    if out: Image.fromarray((c * 255 + .5).astype('uint8')).save(out)
    return c
