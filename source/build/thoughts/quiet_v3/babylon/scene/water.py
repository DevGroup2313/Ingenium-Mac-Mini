"""The Euphrates' surface for the stills, by Day and by Night.

The mesh is laid out around the camera: rings growing outwards in a geometric progression and spokes across the view, so a pixel
holds about the same number of points near and far. Its heights are wind waves: two tiles of a wind-wave spectrum (peak about 2 m, a
breeze blowing down the river over a long reach), made by inverse FFT, their crests sharpened by the horizontal (choppy) displacement;
each ring reads the tiles low-passed to what its spacing can hold, and the material takes the lost slopes as roughness. The current
(from the north) has its slicks, where the short waves are damped, and its wind-ruffled patches; downstream of each pier of the
bridge a wake of broken water and foam, and against each pier's point a bow wave. No bpy at import: numpy arrays out, then
water_object() and water_material() build the Blender parts.

What a reader may check: the Euphrates at Babylon was "wide, deep, and swift" (H 1.180), its boats could not go upstream "because of
the swiftness of the current" (H 1.194), and the bridge's piers had the shape of a ship's water-line, the point upstream (K). The
waves' size and the wind are a reconstruction (a spring afternoon's breeze)."""
import math
import numpy as np

TAU = 2.0 * math.pi


def _smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def value_noise(x, y, sx, sy, seed, octaves=3):
    """smooth noise in [0, 1] (a lattice of random values, interpolated); sx, sy: lattice cells per metre along x and y"""
    rng = np.random.default_rng(seed)
    G = 512
    lat = rng.random((G, G))
    tot = np.zeros_like(x); amp, norm = 1.0, 0.0
    for o in range(octaves):
        ox, oy = rng.random() * G, rng.random() * G
        u = x * sx * (2 ** o) + ox; v = y * sy * (2 ** o) + oy
        i0 = np.floor(u).astype(np.int64); j0 = np.floor(v).astype(np.int64)
        fu, fv = u - i0, v - j0
        su, sv = fu * fu * (3 - 2 * fu), fv * fv * (3 - 2 * fv)
        i0 %= G; j0 %= G; i1 = (i0 + 1) % G; j1 = (j0 + 1) % G
        a, b, c, d = lat[i0, j0], lat[i1, j0], lat[i0, j1], lat[i1, j1]
        tot += amp * (a + (b - a) * su + (c - a) * sv + (a - b - c + d) * su * sv)
        norm += amp; amp *= 0.5
    return tot / norm


class Tile:
    """a periodic patch of wind waves, L metres square on N x N points: heights and the choppy displacement, at several low-pass
    levels (cut-off wavelengths LEVELS); wind_to: the direction the waves run to (unit x, y)"""
    LEVELS = (0.16, 0.32, 0.64, 1.28, 2.56, 5.12, 10.24)

    def __init__(self, N, L, wind_to, lam_peak, seed, spread=4):
        self.N, self.L = N, L
        rng = np.random.default_rng(seed)
        k1 = TAU * np.fft.fftfreq(N, d=L / N)
        KX, KY = np.meshgrid(k1, k1, indexing='xy')          # array index [j, i]: y = j, x = i
        K = np.sqrt(KX ** 2 + KY ** 2); K[0, 0] = 1e-9
        kp = TAU / lam_peak
        P = K ** -4.0 * np.exp(-1.25 * (kp / K) ** 2)
        c = (KX * wind_to[0] + KY * wind_to[1]) / K
        P *= np.where(c > 0, c, 0.0) ** spread + 0.04          # most run down the wind, a few across and against it
        P[0, 0] = 0.0
        P[K > 0.8 * math.pi * N / L] = 0.0
        H = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) * np.sqrt(P)
        h = np.real(np.fft.ifft2(H))
        s = 1.0 / max(1e-12, h.std())
        self.levels = []
        for lc in self.LEVELS:
            f = np.exp(-(K * lc / TAU) ** 2 * 2.0)
            Hf = H * f * s
            self.levels.append((np.real(np.fft.ifft2(Hf)).astype(np.float32),
                                np.real(np.fft.ifft2(-1j * KX / K * Hf)).astype(np.float32),
                                np.real(np.fft.ifft2(-1j * KY / K * Hf)).astype(np.float32)))

    def sample(self, x, y, lvl):
        """bilinear samples of (h, dx, dy) at the level lvl (an array of floats: 0 the sharpest, fractions between levels)"""
        N, L = self.N, self.L
        u = x / L * N; v = y / L * N
        i0 = np.floor(u).astype(np.int64); j0 = np.floor(v).astype(np.int64)
        fu, fv = (u - i0).astype(np.float32), (v - j0).astype(np.float32)
        i0 %= N; j0 %= N; i1 = (i0 + 1) % N; j1 = (j0 + 1) % N
        lo = np.clip(np.floor(lvl).astype(np.int64), 0, len(self.LEVELS) - 1)
        hi = np.clip(lo + 1, 0, len(self.LEVELS) - 1)
        t = np.clip(lvl - lo, 0.0, 1.0).astype(np.float32)
        out = []
        for q in range(3):
            acc = np.zeros(x.shape, np.float32)
            for li, wgt in ((lo, 1.0 - t), (hi, t)):
                for k in np.unique(li):
                    m = li == k
                    A = self.levels[k][q]
                    a = A[j0[m], i0[m]]; b = A[j0[m], i1[m]]; c = A[j1[m], i0[m]]; d = A[j1[m], i1[m]]
                    val = a + (b - a) * fu[m] + (c - a) * fv[m] + (a - b - c + d) * fu[m] * fv[m]
                    acc[m] += wgt[m] * val
            out.append(acc)
        return out


def pier_outline_hw(y):
    """the half-width of a pier at y (its centre line y = 0; stern -10.5, point +10.5): as the scene's piers (a ship's water-line)"""
    t = (y + 10.5) / 21.0
    hw = np.where(t < 0.08, 4.5 * (0.86 + 0.14 * np.sin(np.clip(t, 0, 0.08) / 0.08 * math.pi / 2)),
                  4.5 * np.cos(np.clip((t - 0.08) / 0.92, 0, 1) ** 2.2 * math.pi / 2) ** 0.55)
    return np.where((t >= 0) & (t <= 1), hw, 0.0)


def build(cam, bearing, half_angle, x_w, x_e, piers, sigma=0.022, r0=1.2, r1=2200.0, q=1.011, n_ang=1100, seed=1194,
          wind_from=330.0, night=False):
    """the water's mesh for a camera at cam (x, y, z) looking at the compass bearing (degrees), half_angle (degrees) each side of it
    (360 for all around); the river between its walls' faces x_w and x_e; piers: the x of the centre of each river pier of the
    bridge. Returns dict(v (n, 3), f (m, 4), ruff (n,), foam (n,))."""
    cx, cy, cz = cam
    h_eye = max(0.5, cz)
    full = half_angle >= 180.0
    if full:
        th = np.linspace(0.0, TAU, n_ang, endpoint=False)
    else:
        b = math.radians(bearing); ha = math.radians(half_angle)
        th = np.linspace(b - ha, b + ha, n_ang)
    rings = [r0]
    while rings[-1] < r1:
        rings.append(rings[-1] * q)
    rr = np.array(rings)
    nr, na = len(rr), len(th)
    R_, T_ = np.meshgrid(rr, th, indexing='ij')              # [ring, spoke]
    X = cx + R_ * np.sin(T_); Y = cy + R_ * np.cos(T_)       # bearing: clockwise from north (+y)
    # spacing of each ring: along the radius and across
    dr = rr * (q - 1.0)
    dth = (th[1] - th[0]) if na > 1 else 0.01
    spacing = np.maximum(dr, rr * abs(dth))
    lvl_r = np.log2(np.maximum(3.0 * spacing, Tile.LEVELS[0]) / Tile.LEVELS[0])
    LV = np.repeat(lvl_r[:, None], na, axis=1)
    # the waves: wind from the north-west (the season's wind there: a reconstruction), running towards wind_to
    wt = math.radians((wind_from + 180.0) % 360.0)
    wind_to = (math.sin(wt), math.cos(wt))
    t1 = Tile(512, 40.0, wind_to, 1.5, seed, spread=2)
    wt2 = wt + math.radians(17.0)
    t2 = Tile(256, 17.3, (math.sin(wt2), math.cos(wt2)), 0.55, seed + 7, spread=2)
    xf, yf, lf = X.ravel(), Y.ravel(), LV.ravel()
    h1, dx1, dy1 = t1.sample(xf, yf, lf)
    # the second tile turned by 31 degrees, so the two never line up
    ca, sa = math.cos(0.541), math.sin(0.541)
    xr, yr = ca * xf - sa * yf, sa * xf + ca * yf
    lf2 = np.maximum(0.0, lf - 0.0)
    h2, dx2r, dy2r = t2.sample(xr, yr, lf2)
    dx2, dy2 = ca * dx2r + sa * dy2r, -sa * dx2r + ca * dy2r
    # the current's slicks (long bands down the river) and the wind's gusts; ruff 0 on a slick, 1 in a gust
    slick = _smooth(0.55, 0.66, value_noise(xf, yf, 0.040, 0.0065, seed + 1))
    gust = _smooth(0.30, 0.70, value_noise(xf, yf, 0.012, 0.010, seed + 2))
    ruff = (1.0 - 0.85 * slick) * (0.55 + 0.45 * gust)
    # the bridge: wakes below the piers, bow waves against their points
    wake = np.zeros_like(xf); bow = np.zeros_like(xf)
    for pcx in piers:
        dxp = xf - pcx
        t = -10.5 - yf                                        # metres downstream of the stern
        w = 4.2 + 0.10 * np.maximum(t, 0.0)
        wk = np.where(t > -3.0, np.exp(-np.maximum(t, 0.0) / 70.0) * np.exp(-2.0 * (dxp / w) ** 2), 0.0)
        wk *= _smooth(-3.0, 4.0, t)
        wake = np.maximum(wake, wk)
        # the point upstream: the water heaped against the bow and along the upstream half of each side
        hw = pier_outline_hw(yf)
        inside = (yf > 0.0) & (yf < 10.5)
        d_side = np.where(inside, np.abs(dxp) - hw, 99.0)
        d_tip = np.sqrt(dxp ** 2 + (yf - 10.5) ** 2)
        d = np.minimum(np.where(d_side > 0, d_side, 99.0), np.where(yf >= 10.5, d_tip, 99.0))
        bow = np.maximum(bow, np.exp(-d / 0.9) * np.where(yf > 0.0, np.clip(yf / 10.5, 0.3, 1.0), 0.0))
    # the walls' feet: a little broken water and scum where the current rubs along them
    dwall = np.minimum(np.abs(xf - x_w), np.abs(xf - x_e))
    edge = np.exp(-dwall / 0.8)
    amp = sigma * (0.45 + 0.55 * ruff) * (1.0 + 1.3 * wake)
    h = amp * (0.70 * h1 + 0.72 * h2) + 0.11 * bow
    chop = 0.55 * amp
    DX = chop * (0.70 * dx1 + 0.72 * dx2); DY = chop * (0.70 * dy1 + 0.72 * dy2)
    # boils in the wake: low domes, a few centimetres
    boil = value_noise(xf, yf, 0.22, 0.12, seed + 3, octaves=2)
    h += wake * 0.05 * _smooth(0.45, 0.8, boil)
    foam = np.clip(wake * _smooth(0.25, 0.75, value_noise(xf, yf, 0.6, 0.18, seed + 4)) * 1.2 + 0.7 * bow + 0.35 * edge, 0.0, 1.0)
    V = np.stack([xf + DX, yf + DY, h], axis=1)
    # faces between rings and spokes; dropped where all four points lie beyond the walls (under the banks)
    idx = np.arange(nr * na).reshape(nr, na)
    if full:
        a = idx[:-1, :]; b = np.roll(idx[:-1, :], -1, axis=1); c = np.roll(idx[1:, :], -1, axis=1); d = idx[1:, :]
    else:
        a = idx[:-1, :-1]; b = idx[:-1, 1:]; c = idx[1:, 1:]; d = idx[1:, :-1]
    F = np.stack([a.ravel(), d.ravel(), c.ravel(), b.ravel()], axis=1)   # counter-clockwise from above: normals up
    inside = (xf > x_w - 2.0) & (xf < x_e + 2.0)
    keep = inside[F].any(axis=1)
    F = F[keep]
    used = np.zeros(len(V), bool); used[F.ravel()] = True
    remap = -np.ones(len(V), np.int64); remap[used] = np.arange(used.sum())
    return dict(v=V[used], f=remap[F], ruff=ruff[used].astype(np.float32), foam=foam[used].astype(np.float32),
                rings=nr, spokes=na)


def water_object(bpy, g, name='river'):
    me = bpy.data.meshes.new(name)
    V, F = g['v'], g['f']
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel())
    me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32))
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', (np.arange(len(F)) * 4).astype(np.int32))
    me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth', np.ones(len(F), dtype=bool))
    for nm in ('ruff', 'foam'):
        a = me.attributes.new(nm, 'FLOAT', 'POINT'); a.data.foreach_set('value', g[nm])
    me.validate(); me.update()
    return bpy.data.objects.new(name, me)


def water_material(bpy, srgb, night=False):
    """silty water (its own colour the brown-olive of the earth it carries, little of it seen except where one looks down into it),
    the sky and the banks laid on it by its surface (water's index 1.333): glassy on the slicks, a little frosted where the wind ruffles
    it, and further off rougher for the waves too small for the mesh; the finest ripples as relief near the camera; foam in the wakes"""
    m = bpy.data.materials.new('water'); m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    L = nt.links.new
    out = nt.nodes.new('ShaderNodeOutputMaterial')

    def attr(name):
        a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = name; a.attribute_type = 'GEOMETRY'; return a.outputs['Fac']

    def math_(op, a, b=None, va=None, vb=None):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op
        if va is not None: n.inputs[0].default_value = va
        else: L(a, n.inputs[0])
        if b is not None: L(b, n.inputs[1])
        if vb is not None: n.inputs[1].default_value = vb
        return n.outputs[0]

    def mrange(x, a0, a1, b0=0.0, b1=1.0):
        r = nt.nodes.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; L(x, r.inputs['Value'])
        r.inputs['From Min'].default_value = a0; r.inputs['From Max'].default_value = a1
        r.inputs['To Min'].default_value = b0; r.inputs['To Max'].default_value = b1; return r.outputs[0]

    tc = nt.nodes.new('ShaderNodeTexCoord')

    def mapped(scale, loc=(0.0, 0.0, 0.0), rot_z=0.0):
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale; mp.inputs['Location'].default_value = loc
        mp.inputs['Rotation'].default_value = (0.0, 0.0, rot_z); L(tc.outputs['Object'], mp.inputs['Vector']); return mp.outputs[0]

    def noise(vec, scale, detail, rough, distortion=0.0):
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
        n.inputs['Roughness'].default_value = rough; n.inputs['Distortion'].default_value = distortion
        L(vec, n.inputs['Vector']); return n.outputs['Fac']

    ruff = attr('ruff'); foam_a = attr('foam')
    cam = nt.nodes.new('ShaderNodeCameraData'); dist = cam.outputs['View Distance']
    far = mrange(dist, 8.0, 160.0)                                  # 0 near, 1 far
    near = mrange(dist, 4.0, 45.0, 1.0, 0.0)                        # 1 near, 0 from 45 m
    P = nt.nodes.new('ShaderNodeBsdfPrincipled')
    P.inputs['IOR'].default_value = 1.333
    # roughness: 0.012 on a slick, 0.05 in a gust; plus up to 0.07 far off
    rgh = math_('ADD', math_('MULTIPLY_ADD', ruff, None, vb=0.038), math_('MULTIPLY', far, None, vb=0.07))
    madd = [n for n in nt.nodes if n.bl_idname == 'ShaderNodeMath' and n.operation == 'MULTIPLY_ADD'][-1]
    madd.inputs[2].default_value = 0.012
    L(rgh, P.inputs['Roughness'])
    # the finest ripples: relief near the camera only, as much as the wind makes
    rip = noise(mapped((4.2, 3.4, 1.0), (0.0, 0.0, 0.0), 0.35), 1.0, 5.0, 0.6, 0.4)
    rip2 = noise(mapped((11.0, 9.0, 1.0), (5.0, 3.0, 0.0), -0.5), 1.0, 3.0, 0.55, 0.2)
    hgt = math_('ADD', math_('MULTIPLY', rip, None, vb=0.012), math_('MULTIPLY', rip2, None, vb=0.005))
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Distance'].default_value = 1.0
    L(math_('MULTIPLY', near, ruff), bump.inputs['Strength']); L(hgt, bump.inputs['Height'])
    L(bump.outputs['Normal'], P.inputs['Normal'])
    # its colour: the earth it carries, thicker in some streaks (linear reflectance about 3 to 8 per cent)
    silt = mrange(noise(mapped((0.05, 0.012, 1.0), (40.0, 0.0, 0.0)), 1.0, 3.0, 0.55), 0.3, 0.7)
    cm = nt.nodes.new('ShaderNodeMix'); cm.data_type = 'RGBA'; L(silt, cm.inputs['Factor'])
    cm.inputs[6].default_value = srgb(70, 62, 44); cm.inputs[7].default_value = srgb(88, 74, 50)
    L(cm.outputs[2], P.inputs['Base Color'])
    # foam: broken white-beige streaks where the attribute says, torn by a cellular noise
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'F1'; vo.inputs['Scale'].default_value = 1.0
    L(mapped((1.6, 0.55, 1.0), (2.0, 9.0, 0.0)), vo.inputs['Vector'])
    torn = mrange(vo.outputs['Distance'], 0.08, 0.45, 1.0, 0.0)
    fn = noise(mapped((3.0, 1.0, 1.0), (7.0, 1.0, 0.0)), 1.0, 6.0, 0.6, 0.8)
    fmask = math_('MULTIPLY', foam_a, math_('MULTIPLY', torn, mrange(fn, 0.42, 0.62)))
    fmask = mrange(fmask, 0.18, 0.55)
    F_ = nt.nodes.new('ShaderNodeBsdfPrincipled'); F_.inputs['Base Color'].default_value = srgb(214, 206, 186)
    F_.inputs['Roughness'].default_value = 0.85
    mix = nt.nodes.new('ShaderNodeMixShader'); L(fmask, mix.inputs[0]); L(P.outputs[0], mix.inputs[1]); L(F_.outputs[0], mix.inputs[2])
    L(mix.outputs[0], out.inputs['Surface'])
    return m
