"""The photographed sky, cut out by key_clouds.py, made into what the live city loads.

python3 -I export_sky.py KEYDIR OUT_TEX OUT_BUF

KEYDIR  key_clouds.py's folder: a.npy (cover), C.npy (the clouds' own light, premultiplied), Sq.npy (the clear sky, a quarter size),
        sun.json, sun_profile.npy (the clear glow round the sun, ring by ring at 0.1 degree), glare.npy (that glow over its 12 degree value)
OUT_TEX cloud_c_hi.jpg, cloud_a_hi.jpg (4096 x 4096) and cloud_c_lo.jpg, cloud_a_lo.jpg (2560 x 2560): the dome as seen from below,
        an even fisheye (the zenith in the middle, the horizon the rim, north up and east to the right, in the photograph's own
        bearings; the live sky turns it). The light is stored as
        E = (x / (x + 1)) ^ (1 / 2.2), x = C, and read back as t = E ^ 2.2, x = t / (1 - t); the cover as it is
OUT_BUF sky_clear.rgbe: the clear sky without its clouds and without the steep glow within 6 degrees of the sun (the live sky draws that
        from the profile, sharper than any picture); sky_day.rgbe: the sky with its clouds as they stand, for the light from all round
        and for what the water mirrors. Both 1024 x 512 laid out as three.js reads an equirectangular picture (row 0 at the bottom), turned
        so the photograph's sun stands where the city's sun stands, the ground under the horizon. sky_photo.json: the glow, the glare
        and the clouds' brightness by their angle from the sun (for clouds carried by the wind nearer or further from it), the turns
"""
import json, math, os, sys
import numpy as np
from PIL import Image

LUM = np.array([0.2126, 0.7152, 0.0722], np.float32)
SUN_AZ_DAY, SUN_AZ_NIGHT = 244.0, 220.0          # the city's sun and moon (urbs.js dirFrom(116, el), dirFrom(140, el)), bearings east of north
PAVING = np.array([0.58, 0.53, 0.45]) * np.array([0.97, 0.96, 0.955])
LIT = 0.5
R_FILL, R_BLEND = 1.6, 1.9                        # within this of the sun the photograph is all glare: the clouds there are filled in


def rgbe(a):
    m = a.max(axis=2)
    e = np.where(m > 1e-12, np.ceil(np.log2(np.maximum(m, 1e-12)) + 1e-7), -128)
    sc = np.where(m > 1e-12, 256.0 / np.exp2(e), 0.0)
    q = np.clip(np.floor(a * sc[..., None] + 0.5), 0, 255).astype(np.uint8)
    return np.dstack([q, np.clip(e + 128, 0, 255).astype(np.uint8)])


def vec(az, el):
    az, el = np.radians(az), np.radians(el)
    return np.stack([np.sin(az) * np.cos(el), np.sin(el), -np.cos(az) * np.cos(el)], -1)


def angle_to(v, s):
    """the angle in degrees between unit vectors, exact near zero"""
    return np.degrees(2 * np.arcsin(np.clip(np.linalg.norm(v - s, axis=-1) / 2, 0, 1)))


def sample(img, el, az):
    hh, ww = img.shape[:2]
    y = np.clip((1 - el / 90.0) * hh - 0.5, 0, hh - 1.001)
    x = (az % 360.0) / 360.0 * ww - 0.5
    y0 = np.floor(y).astype(int); ty = (y - y0)[..., None]
    x0 = np.floor(x).astype(int); tx = (x - x0)[..., None]
    x0 %= ww; x1 = (x0 + 1) % ww; y1 = np.minimum(y0 + 1, hh - 1)
    im = img if img.ndim == 3 else img[..., None]
    v = (im[y0, x0] * (1 - tx) + im[y0, x1] * tx) * (1 - ty) + (im[y1, x0] * (1 - tx) + im[y1, x1] * tx) * ty
    return v if img.ndim == 3 else v[..., 0]


def fill_harmonic(f, hole, iters=4000):
    """fill the hole smoothly from its edge (Laplace, Jacobi steps); f is HxWxC, hole HxW bool"""
    g = f.copy()
    ring = ~hole
    g[hole] = (f[ring].mean(axis=0))
    for _ in range(iters):
        n = (np.roll(g, 1, 0) + np.roll(g, -1, 0) + np.roll(g, 1, 1) + np.roll(g, -1, 1)) / 4
        g[hole] = n[hole]
    return g


def main():
    K, OT, OB = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(OT, exist_ok=True); os.makedirs(OB, exist_ok=True)
    sj = json.load(open(os.path.join(K, 'sun.json')))
    saz, sel = sj['sun_az_picture'], sj['sun_el']
    s = vec(saz, sel).astype(np.float64)
    a = np.load(os.path.join(K, 'a.npy')).astype(np.float32)
    C = np.load(os.path.join(K, 'C.npy')).astype(np.float32)
    Sq = np.load(os.path.join(K, 'Sq.npy')).astype(np.float32)
    prof = np.load(os.path.join(K, 'sun_profile.npy')).astype(np.float64)
    glare = np.load(os.path.join(K, 'glare.npy')).astype(np.float64)
    H, W = a.shape
    RS = 0.1

    def ring(tab, g):                            # a ring table (0.1 degree rings) read at angles g
        fk = np.clip(g / RS - 0.5, 0, len(tab) - 1.001)
        k0 = fk.astype(int); t = (fk - k0)[..., None]
        return tab[k0] * (1 - t) + tab[k0 + 1] * t

    # 1. the clouds against the sun: filled in from the ring just outside the glare
    pad = 3.2
    y0 = max(0, int((1 - (sel + pad) / 90) * H)); y1 = min(H, int((1 - (sel - pad) / 90) * H) + 1)
    dx = pad / math.cos(math.radians(sel + pad))
    x0 = int((saz - dx) / 360 * W); x1 = int((saz + dx) / 360 * W) + 1
    el = 90 - (np.arange(y0, y1) + 0.5) / H * 90; az = (np.arange(x0, x1) + 0.5) / W * 360
    E, A = np.meshgrid(el, az, indexing='ij')
    g = angle_to(vec(A, E), s)
    hole = g < R_FILL
    patch = np.dstack([a[y0:y1, x0:x1, None], C[y0:y1, x0:x1]])
    filled = fill_harmonic(patch, hole)
    wb = np.clip((R_BLEND - g) / (R_BLEND - R_FILL), 0, 1)[..., None]
    out = patch * (1 - wb) + filled * wb
    a[y0:y1, x0:x1] = np.clip(out[..., 0], 0, 1)
    C[y0:y1, x0:x1] = np.maximum(out[..., 1:], 0)
    print('filled within %.1f degrees of the sun: cover there now %.2f, cloud light %.2f (was %.0f)' % (
        R_FILL, out[..., 0][hole].mean(), (out[..., 1:] @ LUM)[hole].mean(), (patch[..., 1:] @ LUM)[hole].mean()))
    C = np.minimum(C, 60.0)

    # 1b. the clear sky behind the clouds, as a smooth model fitted to the clear pixels alone: its log a function of height plus a
    #     function of the angle from the sun (the form of the physical sky models, Perez's among them), each a run of straight pieces
    #     held smooth. The key's own guess under the large clouds ran up to a third too bright near the zenith and showed as a pale smear
    #     once they drifted off; the faint veil round some clouds goes with it (carried in their light it would drift as a soft halo).
    #     Within 12 degrees of the sun the key's ring profile stays
    hq, wq = Sq.shape[:2]
    fq = H // hq
    elq = 90 - (np.arange(hq) + 0.5) / hq * 90; azq = (np.arange(wq) + 0.5) / wq * 360
    Eq, Aq = np.meshgrid(elq, azq, indexing='ij')
    gq = angle_to(vec(Aq, Eq), s)
    amax = a.reshape(hq, fq, wq, fq).max(axis=(1, 3))
    use = (amax < 0.004) & (gq > 12.0)
    rng = np.random.default_rng(7)
    idx = np.flatnonzero(use)
    idx = rng.choice(idx, min(len(idx), 200000), replace=False)
    ke = np.array([0, 1, 2, 3.5, 5, 7, 10, 14, 19, 25, 32, 40, 50, 60, 70, 80, 90.0])
    kg = np.array([10, 14, 18, 23, 28, 34, 40, 47, 55, 64, 74, 85, 97, 110, 125, 140, 160, 180.0])
    ne, ng = len(ke), len(kg)

    def hat(x, knots):                                    # the two knots round each x and the share of the upper one (straight pieces)
        x = np.clip(x, knots[0], knots[-1] - 1e-6)
        i0 = np.clip(np.searchsorted(knots, x, side='right') - 1, 0, len(knots) - 2)
        t = (x - knots[i0]) / (knots[i0 + 1] - knots[i0])
        return i0, t
    ie, te_ = hat(Eq.ravel()[idx], ke); ig, tg_ = hat(gq.ravel()[idx], kg)
    n = len(idx)
    Mx = np.zeros((n, ne + ng))
    r_ = np.arange(n)
    Mx[r_, ie] += 1 - te_; Mx[r_, ie + 1] += te_
    Mx[r_, ne + ig] += 1 - tg_; Mx[r_, ne + ig + 1] += tg_
    lam = 25.0
    P2 = []
    for i in range(1, ne - 1):
        row = np.zeros(ne + ng); row[i - 1:i + 2] = (lam, -2 * lam, lam); P2.append(row)
    for i in range(1, ng - 1):
        row = np.zeros(ne + ng); row[ne + i - 1:ne + i + 2] = (lam, -2 * lam, lam); P2.append(row)
    row = np.zeros(ne + ng); row[ne + int(np.argmin(np.abs(kg - 85)))] = 1.0; P2.append(row)   # the shared constant: g(85) = 0
    P2 = np.array(P2)
    lS = np.log(np.maximum(Sq.reshape(-1, 3)[idx], 1e-6))
    coef = []
    for c in range(3):
        wts = np.ones(n)
        for it in range(6):                               # stray pixels (thin cloud the key took for sky) weigh less each round
            sw = np.sqrt(wts)[:, None]
            sol = np.linalg.lstsq(np.vstack([Mx * sw, P2]), np.concatenate([lS[:, c] * sw[:, 0], np.zeros(len(P2))]), rcond=None)[0]
            res = Mx @ sol - lS[:, c]
            wts = 1.0 / (1.0 + (res / 0.06) ** 2)
        coef.append(sol)
        print('clear-sky model, channel %d: rms %.3f in log, 99%% within %.3f' % (c, np.sqrt((res ** 2).mean()), np.percentile(np.abs(res), 99)))
    coef = np.array(coef)                                 # 3 x (ne + ng)

    def model(E_, G_):
        i0, t = hat(E_, ke); j0, u = hat(G_, kg)
        v = np.stack([coef[c][i0] * (1 - t) + coef[c][i0 + 1] * t + coef[c][ne + j0] * (1 - u) + coef[c][ne + j0 + 1] * u for c in range(3)], -1)
        return np.exp(v)
    wsun = np.clip((14.0 - gq) / 2.0, 0, 1)[..., None]
    Snew = (model(Eq, gq) * (1 - wsun) + Sq * wsun).astype(np.float32)
    print('clear sky: zenith %s, 30 degrees up opposite the sun %s' % (np.round(Snew[0].mean(axis=0), 3),
                                                                          np.round(Snew[int(hq * 60 / 90), int(((saz + 180) % 360) / 360 * wq)], 3)))
    Sq = Snew

    # 2. the clouds' brightness by their angle from the sun: the middle value of solid cloud in rings, for clouds the wind carries
    sub = 2
    els = 90 - (np.arange(0, H, sub) + 0.5 * sub) / H * 90; azs = (np.arange(0, W, sub) + 0.5 * sub) / W * 360
    Es, As = np.meshgrid(els, azs, indexing='ij')
    gs = angle_to(vec(As, Es), s).astype(np.float32)
    asub = a[::sub, ::sub]; Lsub = C[::sub, ::sub] @ LUM
    solid = asub > 0.5
    edges = [2, 3, 4, 5, 6, 8, 10, 13, 16, 20, 25, 30, 36, 43, 50, 58, 66, 75, 85, 95, 110, 125, 140, 160, 180]
    anc_g, anc_f = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = solid & (gs >= lo) & (gs < hi)
        if m.sum() < 400:
            continue
        anc_g.append(0.5 * (lo + hi)); anc_f.append(float(np.median(Lsub[m] / asub[m])))
    anc_g, anc_f = np.array(anc_g), np.log(np.array(anc_f))
    # a smooth falling curve through them: a weighted fit of log f to b0 + b1 exp(-g/7) + b2 exp(-g/45)
    M = np.stack([np.ones_like(anc_g), np.exp(-anc_g / 7.0), np.exp(-anc_g / 45.0)], -1)
    b = np.linalg.lstsq(M, anc_f, rcond=None)[0]
    gg = np.linspace(0, 180, 256)
    fcurve = np.exp(b[0] + b[1] * np.exp(-np.maximum(gg, 2.0) / 7.0) + b[2] * np.exp(-np.maximum(gg, 2.0) / 45.0))
    print('clouds by angle from the sun (measured):', [(round(x, 1), round(math.exp(y), 2)) for x, y in zip(anc_g, anc_f)])
    print('the curve at 3, 10, 30, 60, 90, 150 degrees:', [round(float(np.interp(x, gg, fcurve)), 2) for x in (3, 10, 30, 60, 90, 150)])

    # 3. the cloud pictures, as the dome seen from below (an even fisheye: the distance from the middle grows with the angle from the
    #    zenith, the horizon the rim, north up, east to the right): no pinch overhead as a strip of bearings would have, the same fineness
    #    all over. Just outside the rim the horizon's own values carry on a few pixels (so the smaller sizes never darken it), then nothing.
    #    The faint veils of haze that lie away from any solid cloud are let go: carried by the wind they read as soft blurs; the clouds
    #    keep their ragged edges, which lie near their cores
    def enc_c(x):
        return np.clip(np.power(x / (x + 1.0), 1 / 2.2) * 255.0 + 0.5, 0, 255).astype(np.uint8)

    def box(img, r):                                      # a box blur of radius r along both axes (cumulative sums)
        for ax in (0, 1):
            c = np.cumsum(np.pad(img, [(r + 1, r) if i == ax else (0, 0) for i in range(img.ndim)], mode='edge'), axis=ax)
            sl_hi = [slice(None)] * img.ndim; sl_lo = [slice(None)] * img.ndim
            sl_hi[ax] = slice(2 * r + 1, None); sl_lo[ax] = slice(0, -(2 * r + 1))
            img = (c[tuple(sl_hi)] - c[tuple(sl_lo)]) / (2 * r + 1)
        return img
    for tag, N in (('hi', 4096), ('lo', 2560)):
        Af = np.zeros((N, N), np.float32); Cf = np.zeros((N, N, 3), np.float32)
        xs = (np.arange(N) + 0.5) / N - 0.5
        for r0 in range(0, N, 512):
            ys = 0.5 - (np.arange(r0, min(N, r0 + 512)) + 0.5) / N     # rows go south: the top row is north
            X_, Y_ = np.meshgrid(xs, ys)
            rr = np.hypot(X_, Y_)
            elv = np.maximum(90.0 - rr / 0.5 * 90.0, 0.0)
            azv = np.degrees(np.arctan2(X_, Y_)) % 360.0
            inside = (rr < 0.5 + 8.0 / N)[..., None]
            Af[r0:r0 + len(ys)] = sample(a, elv, azv) * inside[..., 0]
            Cf[r0:r0 + len(ys)] = sample(C, elv, azv) * inside
        ppd = N / 180.0                                   # pixels to the degree
        core = (Af > 0.3).astype(np.float32)
        r = max(1, int(round(0.5 * ppd)))
        prox = box(box(box(core, r), r), r)               # near a solid cloud: within about 1.5 degrees
        keep = np.clip(prox / 0.12, 0, 1)
        dense = np.clip((Af - 0.08) / 0.17, 0, 1); dense = dense * dense * (3 - 2 * dense)
        k = np.maximum(keep, dense)
        A2 = Af * k
        lost = ((Af > 0.02) & (A2 < 0.02)).sum() / max(1, (Af > 0.02).sum())
        Cf *= k[..., None]
        pc = os.path.join(OT, 'cloud_c_%s.jpg' % tag); pa = os.path.join(OT, 'cloud_a_%s.jpg' % tag)
        Image.fromarray(enc_c(Cf), 'RGB').save(pc, quality=88, subsampling=0, optimize=True)
        Image.fromarray(np.clip(A2 * 255.0 + 0.5, 0, 255).astype(np.uint8), 'L').save(pa, quality=90, optimize=True)
        print('%s: %d KB, %s: %d KB (%d x %d); veils let go: %.0f%% of what had any cover' % (
            os.path.basename(pc), os.path.getsize(pc) // 1024, os.path.basename(pa), os.path.getsize(pa) // 1024, N, N, 100 * lost))
        if tag == 'hi':
            prev = Image.fromarray((np.sqrt(np.clip(A2, 0, 1)) * 255).astype(np.uint8)).resize((900, 900), Image.LANCZOS)
            prev.save(os.path.join(OB, 'cover_preview.png'))

    # 4. the two sky pictures for three.js, 1024 x 512, turned so the photograph's sun is the city's
    Wo, Ho = 1024, 512
    rot = SUN_AZ_DAY - saz
    u = (np.arange(Wo) + 0.5) / Wo; v = (np.arange(Ho) + 0.5) / Ho
    elo = (v - 0.5) * 180.0; azc = (u - 0.25) * 360.0
    EO, AO = np.meshgrid(elo, azc, indexing='ij')
    up = EO > 0
    EP, AP = np.maximum(EO, 0.05), (AO - rot) % 360.0            # where each pixel looks in the photograph
    gO = angle_to(vec(AP, EP), s)
    clear = sample(Sq, EP, AP)
    bump = np.maximum(ring(prof, gO) - ring(prof, np.full_like(gO, 6.0)), 0) * (gO < 6.0)[..., None]
    clear_live = np.maximum(clear - bump, 0)
    # the clouds at this size: the cover and light averaged over blocks, read where each pixel looks
    f8 = 8
    a8 = a.reshape(H // f8, f8, W // f8, f8).mean(axis=(1, 3)); C8 = C.reshape(H // f8, f8, W // f8, f8, 3).mean(axis=(1, 3))
    aO = sample(a8, EP, AP); CO = sample(C8, EP, AP)
    GO = ring(glare, gO) * (gO < 12.0)[..., None]
    withc = clear * (1 - aO[..., None]) + CO + aO[..., None] * GO
    # the ground below: the city's paving in the sun and the sky's light (as prep_sky.py), met by the horizon's own colour
    sun_lvl = np.array(sj['sun_rgb_on_level']); sky_lvl = np.array(sj['sky_rgb_on_level'])
    ground = PAVING * (sky_lvl + LIT * sun_lvl) / math.pi
    for img in (clear_live, withc):
        hz = img[Ho // 2:Ho // 2 + 4].mean(axis=0)
        for j in np.where(~up[:, 0])[0]:
            t = min(1.0, -elo[j] / 8.0); t = t * t * (3 - 2 * t)
            img[j] = hz * (1 - t) + ground * t
    open(os.path.join(OB, 'sky_clear.rgbe'), 'wb').write(rgbe(clear_live.astype(np.float32)).tobytes())
    open(os.path.join(OB, 'sky_day.rgbe'), 'wb').write(rgbe(withc.astype(np.float32)).tobytes())
    print('sky_clear / sky_day: zenith %s / %s, horizon %s, max %.1f' % (
        np.round(clear_live[-1].mean(axis=0), 3), np.round(withc[-1].mean(axis=0), 3), np.round(withc[Ho // 2:Ho // 2 + 3].mean(axis=(0, 1)), 3), withc.max()))

    # 5. the tables the live sky reads: the steep glow (within 6 degrees, what sky_clear leaves out), the glare (within 14), the clouds'
    #    brightness by angle (to 180); 256 steps each, linear in the angle
    g14 = np.linspace(0, 14.0, 256)
    glow = np.maximum(ring(prof, g14) - ring(prof, np.full_like(g14, 6.0)), 0) * (g14 < 6.0)[:, None]
    gl = ring(glare, g14) * (g14 < 12.0)[:, None]
    js = {
        'sun_az': saz, 'sun_el': sel, 'rot_day': SUN_AZ_DAY - saz, 'rot_night': SUN_AZ_NIGHT - saz,
        'sun_normal': sj['sun_rgb_normal'], 'sun_level': sj['sun_rgb_on_level'], 'sky_level': sj['sky_rgb_on_level'],
        'zenith': sj['zenith'], 'horizon': sj['horizon'],
        'glow': np.round(glow, 4).tolist(), 'glare': np.round(gl, 4).tolist(), 'bright': np.round(fcurve, 4).tolist(),
    }
    json.dump(js, open(os.path.join(OB, 'sky_photo.json'), 'w'), separators=(',', ':'))
    print('sky_photo.json %d bytes; turned %.2f degrees by Day, %.2f by Night' % (os.path.getsize(os.path.join(OB, 'sky_photo.json')),
                                                                                js['rot_day'], js['rot_night']))


if __name__ == '__main__':
    main()
