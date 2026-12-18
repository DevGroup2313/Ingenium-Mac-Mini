"""Cut the clouds out of a photographed sky (CC0, Poly Haven), so that they can drift over a clear sky that keeps still.

python3 -I key_clouds.py UP.npy OUTDIR

UP.npy is the upper half of an equirectangular HDR sky in linear light, row 0 at the zenith and the last row at the horizon
(hdr_load.py). Written into OUTDIR:
  S.npy      the clear sky, the clouds taken away (1/8 of the size: it is smooth), linear
  a.npy      the clouds' cover, 0 clear to 1 solid, full size (float16)
  C.npy      the clouds' own light times their cover (premultiplied), linear, full size (float16)
  sun.json   the sun's place and light, and the sky's
The photograph over S again is exactly the photograph: P = S (1 - a) + C.

How: the clear sky's colour depends mostly on the height over the horizon and the angle from the sun, so its blue (log B - log R)
is measured in bins of those two, from the bluest part of each bin; pixels near that are clear sky. The clear sky is their mean
by bin, then corrected by what is left over, smoothed wide. A cloud is grey or white over a blue sky, so its cover is how far a
pixel's blue falls from the clear sky's toward grey (the blue screen keyer of film, with the sky as the screen), or how much
darker it is in any colour than the sky, or (near the sun, where the sky is white) how much brighter.
"""
import json, math, os, sys
import numpy as np

LW = np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)


def box(a, r, axis):
    """a box mean of half width r along one axis (edges held), by running sums"""
    if r < 1:
        return a
    a = np.moveaxis(a, axis, 0)
    n = a.shape[0]
    pad = np.concatenate([np.repeat(a[:1], r, axis=0), a, np.repeat(a[-1:], r, axis=0)], axis=0)
    c = np.cumsum(pad, axis=0, dtype=np.float64)
    c = np.concatenate([np.zeros_like(c[:1]), c], axis=0)
    out = (c[2 * r + 1:2 * r + 1 + n] - c[:n]) / (2 * r + 1)
    return np.moveaxis(out.astype(np.float32), 0, axis)


def box_wrap(a, r, axis=1):
    """a box mean round the circle (the columns wrap: 0 and 360 degrees meet)"""
    if r < 1:
        return a
    a = np.moveaxis(a, axis, 0)
    n = a.shape[0]
    pad = np.concatenate([a[-r:], a, a[:r]], axis=0)
    c = np.cumsum(pad, axis=0, dtype=np.float64)
    c = np.concatenate([np.zeros_like(c[:1]), c], axis=0)
    out = (c[2 * r + 1:2 * r + 1 + n] - c[:n]) / (2 * r + 1)
    return np.moveaxis(out.astype(np.float32), 0, axis)


def blur(a, ry, rx, n=3):
    """near Gaussian: three box passes, rows held at the ends, columns round the circle"""
    for _ in range(n):
        a = box(a, ry, 0)
        a = box_wrap(a, rx, 1)
    return a


def dirs(h, w):
    el = (90.0 * (1 - (np.arange(h) + 0.5) / h)).astype(np.float32)
    az = (360.0 * (np.arange(w) + 0.5) / w).astype(np.float32)
    E, A = np.meshgrid(np.radians(el), np.radians(az), indexing='ij')
    v = np.stack([np.cos(E) * np.sin(A), np.sin(E), -np.cos(E) * np.cos(A)], axis=-1).astype(np.float32)
    return el, az, v


def main():
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    P = np.load(src).astype(np.float32)
    H, W, _ = P.shape
    Y = P @ LW

    # ---- the sun: the middle of its brightest pixels
    j0, i0 = np.unravel_index(np.argmax(Y), Y.shape)
    win = Y[max(0, j0 - 40):j0 + 41, max(0, i0 - 40):i0 + 41]
    m = win > 0.25 * win.max()
    jj, ii = np.nonzero(m)
    wts = win[m]
    js = (jj * wts).sum() / wts.sum() + max(0, j0 - 40)
    is_ = (ii * wts).sum() / wts.sum() + max(0, i0 - 40)
    sel = 90.0 * (1 - (js + 0.5) / H)
    saz = 360.0 * (is_ + 0.5) / W
    s = np.array([math.cos(math.radians(sel)) * math.sin(math.radians(saz)), math.sin(math.radians(sel)),
                  -math.cos(math.radians(sel)) * math.cos(math.radians(saz))], dtype=np.float32)
    print('sun: azimuth %.2f (picture), elevation %.2f; %d pixels over a quarter of its peak' % (saz, sel, m.sum()))

    # ---- a smaller copy for the clear sky (the sun's own pixels held down so they do not spread)
    f = 8
    h, w = H // f, W // f
    cap = np.percentile(Y, 99.0) * 3.0
    Pc = P * np.minimum(1.0, cap / np.maximum(Y, 1e-6))[..., None]
    p = Pc[:h * f, :w * f].reshape(h, f, w, f, 3).mean(axis=(1, 3))
    el, az, v = dirs(h, w)
    gam = np.degrees(np.arccos(np.clip(v @ s, -1, 1)))
    lbr = np.log(p[..., 2] + 1e-6) - np.log(p[..., 0] + 1e-6)
    ly = np.log(p @ LW + 1e-6)

    # bins of height (2 degrees) and angle from the sun (2 degrees)
    EB, GB = 45, 90
    eb = np.clip((np.repeat(el[:, None], w, 1) / 2).astype(int), 0, EB - 1)
    gb = np.clip((gam / 2).astype(int), 0, GB - 1)
    bi = (eb * GB + gb).ravel()

    def pct(vals, q):
        vals = vals.ravel()
        cnt = np.bincount(bi, minlength=EB * GB)
        order = np.lexsort((vals, bi))
        sv = vals[order]
        start = np.cumsum(cnt) - cnt
        k = start + np.floor(q * np.maximum(cnt - 1, 0)).astype(int)
        r = np.where(cnt > 0, sv[np.minimum(k, len(sv) - 1)], np.nan)
        return r.reshape(EB, GB), cnt.reshape(EB, GB)

    def fill(t, cnt, minc=12):
        """bins with too few pixels take their neighbours' values (spread outward, then smoothed a little)"""
        t = np.where(cnt >= minc, t, np.nan)
        for _ in range(200):
            if not np.isnan(t).any():
                break
            pad = np.pad(t, 1, mode='edge')
            nb = np.stack([pad[:-2, 1:-1], pad[2:, 1:-1], pad[1:-1, :-2], pad[1:-1, 2:]], 0)
            mean = np.nanmean(np.where(np.isnan(nb), np.nan, nb), axis=0)
            t = np.where(np.isnan(t), mean, t)
        return t

    import warnings
    warnings.simplefilter('ignore', RuntimeWarning)
    clear_b, cnt = pct(lbr, 0.90)
    clear_b = fill(clear_b, cnt)
    cb = clear_b[eb, gb]
    mask = lbr >= cb - 0.07
    # the clear sky's brightness in each bin, from those pixels; then those far from it are not clear sky
    # (the others sort last, at 99: the median is taken over the masked ones by their own count)
    tmp = np.where(mask.ravel(), bi, EB * GB)
    cntm = np.bincount(tmp, minlength=EB * GB + 1)[:EB * GB]
    order = np.lexsort((np.where(mask, ly, 99.0).ravel(), bi))
    sv = np.where(mask, ly, 99.0).ravel()[order]
    start = np.cumsum(np.bincount(bi, minlength=EB * GB)) - np.bincount(bi, minlength=EB * GB)
    k = start + np.floor(0.5 * np.maximum(cntm - 1, 0)).astype(int)
    ymed = np.where(cntm > 0, sv[np.minimum(k, len(sv) - 1)], np.nan).reshape(EB, GB)
    ymed = fill(ymed, cntm.reshape(EB, GB))
    mask &= np.abs(ly - ymed[eb, gb]) < 0.22
    print('clear sky: %.1f%% of the small copy' % (100 * mask.mean()))

    # the clear sky by bin: the log mean of its clear pixels, smoothed over the bins
    lp = np.log(np.maximum(p, 1e-6))
    T = np.zeros((EB * GB, 3), np.float64)
    cm = np.bincount(bi, weights=mask.ravel().astype(float), minlength=EB * GB)
    for c in range(3):
        T[:, c] = np.bincount(bi, weights=(lp[..., c] * mask).ravel(), minlength=EB * GB) / np.maximum(cm, 1e-9)
    T = T.reshape(EB, GB, 3)
    for c in range(3):
        T[..., c] = fill(np.where(cm.reshape(EB, GB) >= 6, T[..., c], np.nan), np.where(cm.reshape(EB, GB) >= 6, 99, 0))
    Ts = T.copy()
    for _ in range(3):                                   # a light smoothing across the bins (edges held)
        Ts = (np.pad(Ts, ((1, 1), (0, 0), (0, 0)), mode='edge')[:-2] + Ts * 2 + np.pad(Ts, ((1, 1), (0, 0), (0, 0)), mode='edge')[2:]) / 4
        Ts = (np.pad(Ts, ((0, 0), (1, 1), (0, 0)), mode='edge')[:, :-2] + Ts * 2 + np.pad(Ts, ((0, 0), (1, 1), (0, 0)), mode='edge')[:, 2:]) / 4
    # read the table between bins (bilinear)
    fe = np.clip(np.repeat(el[:, None], w, 1) / 2 - 0.5, 0, EB - 1.001)
    fg = np.clip(gam / 2 - 0.5, 0, GB - 1.001)
    e0, g0 = fe.astype(int), fg.astype(int)
    te, tg = (fe - e0)[..., None], (fg - g0)[..., None]
    lS = (Ts[e0, g0] * (1 - te) * (1 - tg) + Ts[e0 + 1, g0] * te * (1 - tg) + Ts[e0, g0 + 1] * (1 - te) * tg + Ts[e0 + 1, g0 + 1] * te * tg)
    # what the bins miss (the sky is not the same all round), from the clear pixels, smoothed wide (about 6 degrees)
    # (the clear pixels right beside a cloud carry its glow: two pixels of this copy, some 0.7 degree, are left out round each)
    notc = (~mask).astype(np.float32)[..., None]
    near_c = blur(notc, 2, 2, n=1)[..., 0] > 0.02
    mask_r = mask & ~near_c
    print('clear sky away from clouds: %.1f%%' % (100 * mask_r.mean()))
    R = (lp - lS) * mask_r[..., None]
    mask = mask_r
    mw = blur(mask.astype(np.float32)[..., None], 6, 17)
    Rs = blur(R.astype(np.float32), 6, 17) / np.maximum(mw, 1e-3)
    Rs *= np.clip(mw / 0.05, 0, 1)                     # where no clear pixel is near, no correction
    S = np.exp(lS + Rs).astype(np.float32)
    np.save(os.path.join(out, 'S.npy'), S)

    # ---- the clear sky at full size, and the cover
    jy = (np.arange(H) + 0.5) / f - 0.5
    ix = (np.arange(W) + 0.5) / f - 0.5
    j0f = np.clip(np.floor(jy).astype(int), 0, h - 1); j1f = np.clip(j0f + 1, 0, h - 1); ty = np.clip(jy - np.floor(jy), 0, 1)[:, None, None]
    i0f = np.floor(ix).astype(int) % w; i1f = (i0f + 1) % w; tx = (ix - np.floor(ix))[None, :, None]
    Sf = ((S[j0f][:, i0f] * (1 - tx) + S[j0f][:, i1f] * tx) * (1 - ty) + (S[j1f][:, i0f] * (1 - tx) + S[j1f][:, i1f] * tx) * ty).astype(np.float32)

    elF, azF, vF = dirs(H, W)
    gF = np.degrees(np.arccos(np.clip(vF @ s, -1, 1)))
    del vF
    # near the sun the clear sky's glow falls steeply within a few degrees, finer than the bins, and a cloud lies against the sun in
    # most photographs: the glow is measured ring by ring (0.1 degree) and sector by sector (36 round the sun), and in each ring
    # taken from the bluest half of the sectors (a cloud there is greyer than the sky); within 0.6 degree (the sun's own disc, which
    # the live sky draws itself) it is held at its value there. It replaces the far sky within 6 degrees, blended out by 12.
    RN, RS, NSEC = 14.0, 0.1, 36
    rows = np.nonzero(gF.min(axis=1) < RN)[0]
    r0, r1 = rows.min(), rows.max() + 1
    sub = gF[r0:r1]
    Pn = P[r0:r1]
    vS = dirs(H, W)[2][r0:r1]
    # the angle round the sun: against a fixed axis at right angles to it
    ax1 = np.cross(s, np.array([0, 1, 0], np.float32)); ax1 /= np.linalg.norm(ax1); ax2 = np.cross(s, ax1)
    ang = np.arctan2(vS @ ax2, vS @ ax1)
    sec = ((ang + math.pi) / (2 * math.pi) * NSEC).astype(int) % NSEC
    del vS
    nk = int(RN / RS)
    rb = np.clip((sub / RS).astype(int), 0, nk - 1)
    inn = sub < RN
    key = (rb * NSEC + sec)[inn]
    vals = Pn[inn]
    cnt = np.bincount(key, minlength=nk * NSEC)
    secm = np.zeros((nk * NSEC, 3), np.float64)
    for c in range(3):
        secm[:, c] = np.bincount(key, weights=vals[:, c], minlength=nk * NSEC) / np.maximum(cnt, 1)
    secm = secm.reshape(nk, NSEC, 3); cnt = cnt.reshape(nk, NSEC)
    blue = np.log(secm[..., 2] + 1e-6) - np.log(secm[..., 0] + 1e-6)
    prof = np.zeros((nk, 3), np.float64)
    for k in range(nk):
        ok = cnt[k] > 0
        if not ok.any():
            prof[k] = prof[k - 1]
            continue
        bl = np.where(ok, blue[k], -9)
        order = np.argsort(-bl)[:max(1, ok.sum() // 2)]
        prof[k] = np.median(secm[k, order], axis=0)
    lprof = np.log(np.maximum(prof, 1e-6))
    k6 = int(0.6 / RS)
    lprof[:k6] = lprof[k6]
    sm = lprof.copy()
    for _ in range(6):
        sm[1:-1] = (sm[:-2] + 2 * sm[1:-1] + sm[2:]) / 4
    sm[:k6] = sm[k6]
    fk = np.clip(sub / RS - 0.5, 0, nk - 1.001)
    k0 = fk.astype(int); tk = (fk - k0)[..., None]
    Snear = np.exp(sm[k0] * (1 - tk) + sm[k0 + 1] * tk).astype(np.float32)
    wn = np.clip((12.0 - sub) / 6.0, 0, 1)[..., None]
    Sf[r0:r1] = Sf[r0:r1] * (1 - wn) + Snear * wn
    print('near the sun: the clear glow at 0.6, 1, 3, 6 and 10 degrees: %s' % [np.round(np.exp(sm[int(x / RS)]), 2).tolist() for x in (0.6, 1, 3, 6, 10)])
    np.save(os.path.join(out, 'sun_profile.npy'), np.exp(sm).astype(np.float32))
    # the glare: what the glow round the sun has over its value at 12 degrees. It lies over everything near the sun, clouds as well
    # (the air between and the lens), so it is kept out of the clouds' own light and the live sky adds it over them again
    gl = np.maximum(np.exp(sm) - np.exp(sm[int(12.0 / RS)]), 0).astype(np.float32)
    np.save(os.path.join(out, 'glare.npy'), gl)
    Gf = np.zeros_like(Sf[..., :1]).repeat(3, -1)
    Gf[r0:r1] = np.maximum(Snear - np.exp(sm[int(12.0 / RS)]).astype(np.float32), 0) * (sub < 12.0)[..., None]
    # the sun's own light: what its disc gives over that glow
    dA = (np.cos(np.radians(elF)) * (math.pi / 2 / H) * (2 * math.pi / W)).astype(np.float32)[:, None]
    cosz = np.sin(np.radians(elF)).astype(np.float32)[:, None]
    disc = gF < 0.6
    Ldisc = ((P - Sf) * disc[..., None] * dA[..., None]).sum(axis=(0, 1))
    Esun = Ldisc * math.sin(math.radians(sel))
    Esky = ((np.where(disc[..., None], Sf, P)) * (dA * cosz)[..., None]).sum(axis=(0, 1))

    # the clear sky as the live sky shows it (a quarter of the size; the sun's disc left out, it is drawn live)
    q = 4
    Sq = Sf.reshape(H // q, q, W // q, q, 3).mean(axis=(1, 3)).astype(np.float32)
    np.save(os.path.join(out, 'Sq.npy'), Sq)

    # the cover is read from the photograph a little softened (its grain makes the edges ragged otherwise); the clouds' light from
    # the photograph as it is
    Pb = blur(P, 1, 1, n=2)
    Yb = Pb @ LW
    ds = Sf[..., 2] - Sf[..., 0]
    YS = Sf @ LW
    chroma_ok = np.clip((ds / np.maximum(YS, 1e-6) - 0.05) / 0.15, 0, 1)        # where the sky is blue enough to key against
    a_c0 = np.clip(1 - (Pb[..., 2] - Pb[..., 0]) / np.maximum(ds, 1e-6), 0, 1)
    a_c = a_c0 * chroma_ok
    a_d = np.clip(1 - (Pb / np.maximum(Sf, 1e-6)).min(axis=-1), 0, 1)
    gq = np.clip((a_c0 - 0.15) / 0.25, 0, 1)
    a_d = a_d * np.maximum(gq * gq * (3 - 2 * gq), 1 - chroma_ok)           # a darker patch of plain blue sky is not a cloud
    a_l = np.clip((Yb / np.maximum(YS, 1e-6) - 1.08) / 0.6, 0, 1) * (1 - chroma_ok)
    del Pb, Yb
    a = np.maximum(np.maximum(a_c, a_d), a_l)
    print('cover before cleaning: mean %.3f; share over 0.5: %.3f' % (a.mean(), (a > 0.5).mean()))
    # thin cloud: where the cover is low it is read wider (the photograph's grain is as strong as a thin veil); a soft floor on that
    # wider reading takes the grain of the open blue away without tearing edges. A cumulus is solid within: its shaded parts are
    # lit by the blue sky and so read half clear by colour alone; within some 5 pixels of its edge the body is set solid
    aw = blur(a[..., None], 2, 2, n=2)[..., 0]
    k = np.clip((aw - 0.12) / 0.2, 0, 1)
    a = aw * (1 - k) + a * k
    # (no solid body is forced: a thin part of a big cloud lets the sky through and must stay so; the night look thickens the
    # cover itself.) The floor is decided on a wider reading still, so that it fades whole faint patches and never tears an edge
    aw2 = blur(a[..., None], 4, 4, n=3)[..., 0]
    lo, hi = 0.03, 0.08
    t = np.clip((aw2 - lo) / (hi - lo), 0, 1)
    a = a * t * t * (3 - 2 * t)
    C = P - (1 - a)[..., None] * Sf - a[..., None] * Gf
    C = np.maximum(C, 0) * (a > 0.002)[..., None]
    # the lens's own spots near the sun (small coloured or dark dots): within 15 degrees of it, a pixel of the clouds' light that is
    # far from the median of the 9 by 9 round it takes that median
    rr = np.nonzero(gF.min(axis=1) < 15.0)[0]
    q0, q1 = rr.min(), rr.max() + 1
    cc = np.nonzero(gF[q0:q1].min(axis=0) < 15.0)[0]
    if len(cc) < W:
        c0, c1 = cc.min(), cc.max() + 1
        blk = C[q0:q1, c0:c1]
        pad = np.pad(blk, ((4, 4), (4, 4), (0, 0)), mode='edge')
        from numpy.lib.stride_tricks import sliding_window_view
        win = sliding_window_view(pad, (9, 9), axis=(0, 1))          # (h, w, 3, 9, 9)
        med = np.median(win.reshape(win.shape[:3] + (81,)), axis=-1)
        yb, ym = blk @ LW, med @ LW
        chb = blk / np.maximum(yb[..., None], 1e-6) - med / np.maximum(ym[..., None], 1e-6)
        odd = (np.abs(np.log((yb + 1e-3) / (ym + 1e-3))) > 0.35) | (np.abs(chb).max(axis=-1) > 0.12)
        odd &= (gF[q0:q1, c0:c1] < 15.0)
        blk[odd] = med[odd]
        # and the larger ones: the cloud's light there made grey (it is white or grey near the sun, never yellow) and held within
        # 0.6 to 1.8 of its surroundings' brightness for its cover
        nr = gF[q0:q1, c0:c1] < 15.0
        yb = blk @ LW
        ab = a[q0:q1, c0:c1]
        my = blur(yb[..., None], 14, 14, n=2)[..., 0]
        ma = blur(ab[..., None], 14, 14, n=2)[..., 0]
        ref = my / np.maximum(ma, 1e-3) * ab
        yc = np.clip(yb, 0.6 * ref, 1.8 * ref)
        grey = np.repeat(yc[..., None], 3, -1) * np.array([1.0, 1.0, 1.02], np.float32)
        mix = np.where(nr, np.clip((15.0 - gF[q0:q1, c0:c1]) / 4.0, 0, 1), 0)[..., None]
        blk = blk * (1 - mix) + grey * mix
        C[q0:q1, c0:c1] = blk
        print('lens spots mended near the sun: %d pixels' % odd.sum())
    a = a * (a > 0.002)
    print('cover after: mean %.3f; share over 0.02: %.3f' % (a.mean(), (a > 0.02).mean()))
    np.save(os.path.join(out, 'a.npy'), a.astype(np.float16))
    np.save(os.path.join(out, 'C.npy'), np.minimum(C, 60000).astype(np.float16))

    info = {'sun_az_picture': saz, 'sun_el': sel, 'sun_rgb_on_level': Esun.tolist(), 'sky_rgb_on_level': Esky.tolist(),
            'sun_rgb_normal': Ldisc.tolist(), 'zenith': S[0].mean(axis=0).tolist(), 'horizon': S[-1].mean(axis=0).tolist(),
            'size': [H, W], 'Sq': [H // 4, W // 4]}
    json.dump(info, open(os.path.join(out, 'sun.json'), 'w'), indent=1)
    print(json.dumps(info))


if __name__ == '__main__':
    main()
