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
    ke = np.arange(0, 90.001, 2.0); kg = np.arange(10.0, 180.001, 3.0)
    ne, ng = len(ke), len(kg)

    def hat(x, knots):                                    # weights of the two knots round each x (straight pieces)
        f_ = np.clip((x - knots[0]) / (knots[1] - knots[0]), 0, len(knots) - 1.0001)
        i0 = f_.astype(int); t = f_ - i0
        return i0, t
    ie, te_ = hat(Eq.ravel()[idx], ke); ig, tg_ = hat(gq.ravel()[idx], kg)
    n = len(idx)
    Mx = np.zeros((n, ne + ng))
    r_ = np.arange(n)
    Mx[r_, ie] += 1 - te_; Mx[r_, ie + 1] += te_
    Mx[r_, ne + ig] += 1 - tg_; Mx[r_, ne + ig + 1] += tg_
    lam = 40.0
    P2 = []
    for i in range(1, ne - 1):
        row = np.zeros(ne + ng); row[i - 1:i + 2] = (lam, -2 * lam, lam); P2.append(row)
    for i in range(1, ng - 1):
        row = np.zeros(ne + ng); row[ne + i - 1:ne + i + 2] = (lam, -2 * lam, lam); P2.append(row)
    row = np.zeros(ne + ng); row[ne + int((90 - kg[0]) / 3)] = 1.0; P2.append(row)   # the shared constant: g(90) = 0
    P2 = np.array(P2)
    lS = np.log(np.maximum(Sq.reshape(-1, 3)[idx], 1e-6))
    coef = []
    for c in range(3):
        sol = np.linalg.lstsq(np.vstack([Mx, P2]), np.concatenate([lS[:, c], np.zeros(len(P2))]), rcond=None)[0]
        coef.append(sol)
        res = Mx @ sol - lS[:, c]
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

