"""A hand at rest, made from the scan's own fingers (her words, 23 December: "The posture is also really bad").

The scans stand with their fingers straight and apart, and the recorded motions carry no fingers. Each hand is therefore bent once,
in the mesh itself, as a hand hangs at rest: the fingers curl a little toward the palm (the little finger most, the index least) and
come closer together. The skeleton's finger bones are not used: they do not lie inside the scan's fingers.

How each finger is found: the points of the hand are cut across the hand's length at falling heights; where the cut first leaves
the most separate pieces, those pieces are the free fingers (the webs between them lie just below). A finger's line is the long
axis of its piece; its knuckle is where that line passes nearest the skeleton's knuckle; its two other joints lie at the usual
shares of the finger's length (0.47 and 0.74 from the knuckle to the tip).
"""
import math
import numpy as np

# degrees at the knuckle, the middle joint and the end joint, finger by finger (2 index ... 5 little)
CURL = {2: (8.0, 18.0, 10.0), 3: (12.0, 24.0, 12.0), 4: (16.0, 28.0, 14.0), 5: (20.0, 30.0, 14.0)}
CLOSE = 0.5          # share of each finger's spread from the middle finger taken away at the knuckle
KNUCKLE = 'middle'   # every knuckle placed from the middle finger's length and the usual proportions (the skeleton's knuckles proved
                     # unequal from hand to hand, and below the first web the other fingers' pieces are cut short)
SHARE = {2: 0.90, 3: 1.0, 4: 0.95, 5: 0.78}       # each finger's length (knuckle to tip) as a share of the middle finger's
PIP, DIP = 0.47, 0.74


def _rot(P, c, ax, ang):
    """points P turned about the line through c along the unit axis ax by angles ang (radians, one per point)"""
    v = P - c; ca = np.cos(ang)[:, None]; sa = np.sin(ang)[:, None]
    cr = np.cross(ax[None, :], v); d = (v @ ax)[:, None] * ax[None, :]
    return c + v * ca + cr * sa + d * (1 - ca)


def _smooth(x):
    x = np.clip(x, 0.0, 1.0); return x * x * (3 - 2 * x)


def _parts(idx, adj, keep):
    seen = set(); out = []
    for i in idx:
        if i in seen or not keep[i]:
            continue
        st = [i]; seen.add(i); cur = []
        while st:
            j = st.pop(); cur.append(j)
            for k in adj[j]:
                if keep[k] and k not in seen:
                    seen.add(k); st.append(k)
        out.append(cur)
    return out


def relax_hands(fig, rig, log, curl=CURL, close=CLOSE):
    me = fig.data; n = len(me.vertices)
    Xl = np.empty(n * 3); me.vertices.foreach_get('co', Xl); Xl = Xl.reshape(n, 3)
    Mf = np.array(fig.matrix_world); X = Xl @ Mf[:3, :3].T + Mf[:3, 3]
    E = np.empty(len(me.edges) * 2, np.int64); me.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
    MW = rig.matrix_world
    J = lambda b, tail=False: np.array(MW @ (rig.data.bones[b].tail_local if tail else rig.data.bones[b].head_local))
    gidx = {g.index: g.name for g in fig.vertex_groups}
    wrist = {'L': np.zeros(n), 'R': np.zeros(n)}
    for v in me.vertices:
        for e in v.groups:
            nm = gidx[e.group]
            if nm in ('wrist.L', 'wrist.R'):
                wrist[nm[-1]][v.index] = e.weight
    Xn = X.copy(); report = {}
    for s in 'LR':
        hand = np.nonzero(wrist[s] > 0.5)[0]
        if len(hand) < 100:
            log('   hands:', s, 'only', len(hand), 'points on the hand; left as it is'); continue
        inh = np.zeros(n, bool); inh[hand] = True
        adj = {int(i): [] for i in hand}
        for a, b in E:
            if inh[a] and inh[b]:
                adj[int(a)].append(int(b)); adj[int(b)].append(int(a))
        w0 = J('wrist.' + s); kn = {k: J('finger%d-1.%s' % (k, s)) for k in range(1, 6)}
        P = X[hand]; ah = P.mean(0) - w0; ah /= np.linalg.norm(ah)
        sh = (X - w0) @ ah
        # cut lower and lower: pieces appear (the finger tips), then the first two pieces join (a web): the cut just above that
        prev = None
        for c in np.arange(sh[hand].max() - 0.006, sh[hand].min(), -0.002):
            parts = [p for p in _parts(hand, adj, inh & (sh > c)) if len(p) >= 6]
            if prev is not None:
                lab = {i: j for j, p in enumerate(prev[1]) for i in p}
                if any(len({lab[i] for i in p if i in lab}) >= 2 for p in parts):
                    break
            prev = (c, parts)
        c_web, parts = prev
        if len(parts) < 4:
            log('   hands:', s, 'the fingers could not be told apart (', len(parts), 'pieces ); left as it is'); continue
        nrm = np.cross(kn[2] - w0, kn[5] - w0); nrm /= np.linalg.norm(nrm)
        if np.dot(kn[1] - w0, nrm) < 0:
            nrm = -nrm                                            # the palm's side: the thumb's root lies there
        tips = [float(sh[p].max()) for p in parts]
        npieces = len(parts)
        if len(parts) >= 5:                                       # the thumb: the piece whose tip is lowest on the hand
            it = int(np.argmin(tips)); parts = [p for i, p in enumerate(parts) if i != it]
        if len(parts) > 4:                                        # keep the four largest
            o_ = np.argsort([-len(p) for p in parts])[:4]; parts = [parts[i] for i in o_]
        cen = [X[p].mean(0) for p in parts]
        across = kn[2] - kn[5]; across -= ah * np.dot(across, ah); across /= np.linalg.norm(across)
        order = np.argsort([-np.dot(c_ - w0, across) for c_ in cen])     # index first
        fingers = {}
        for k, i in zip((2, 3, 4, 5), order):
            Pk = X[parts[i]]; ck = Pk.mean(0); u, sv, vt = np.linalg.svd(Pk - ck, full_matrices=False); ak = vt[0]
            if np.dot(ak, ah) < 0:
                ak = -ak
            tip = float(((Pk - ck) @ ak).max())
            m_ = ck + ak * float(np.dot(kn[k] - ck, ak))           # the knuckle: on the finger's line, beside the skeleton's knuckle
            L = tip - float(np.dot(m_ - ck, ak))
            web = float(((Pk - ck) @ ak).min())
            L_sk = L; L_fr = (tip - web) / 0.72                     # from the skeleton's knuckle; from the free length below the cut
            if KNUCKLE == 'free' or not 0.05 < L < 0.13:
                L = L_fr; m_ = ck + ak * (tip - L)
            fingers_tip = tip
            fingers[k] = dict(pts=set(parts[i]), c=ck, a=ak, m=m_, L=L, L_sk=round(L_sk, 3), L_fr=round(L_fr, 3), free=round(tip - web, 3), tip=tip)
        if KNUCKLE == 'middle':
            L3 = fingers[3]['L_fr']
            for k, f in fingers.items():
                f['L'] = SHARE[k] * L3; f['m'] = f['c'] + f['a'] * (f['tip'] - f['L'])
        a3 = fingers[3]['a']
        # each finger's bend, as a function of the points it moves
        def bend(k, Q):
            f = fingers[k]; m_, a_, L = f['m'], f['a'], f['L']; fx = np.cross(a_, nrm); fx /= np.linalg.norm(fx)
            t_ = (Q - m_) @ a_; jp = m_ + a_ * PIP * L; jd = m_ + a_ * DIP * L
            w_m = _smooth((t_ + 0.010) / 0.020); w_p = _smooth((t_ - PIP * L + 0.004) / 0.008); w_d = _smooth((t_ - DIP * L + 0.003) / 0.006)
            th = [math.radians(x) for x in curl[k]]
            sp = math.atan2(float(np.dot(np.cross(a3, a_), nrm)), float(np.dot(a3, a_))) if k != 3 else 0.0
            f['spread'] = round(math.degrees(sp), 1)
            Q = _rot(Q, jd, fx, th[2] * w_d); Q = _rot(Q, jp, fx, th[1] * w_p); Q = _rot(Q, m_, fx, th[0] * w_m)
            return _rot(Q, m_, nrm, -close * sp * w_m)
        # a finger's own points take its bend; the other points of the hand (knuckles, webs, the palm's edge) a mean of the bends of
        # the fingers whose lines pass near, weighted by nearness, and none behind the knuckles' blend
        own = np.full(n, -1)
        for k, f in fingers.items():
            own[list(f['pts'])] = k
        rest_ = np.array([i for i in hand if own[i] < 0], np.int64)
        moved = 0
        for k in fingers:
            ids = np.nonzero(own == k)[0]
            Xn[ids] = bend(k, X[ids]); moved += len(ids)
        if len(rest_):
            Q = X[rest_]; acc = np.zeros_like(Q); wsum = np.zeros(len(Q))
            for k, f in fingers.items():
                t_ = (Q - f['m']) @ f['a']; d_ = np.linalg.norm((Q - f['m']) - np.outer(t_, f['a']), axis=1)
                w_ = np.exp(-(d_ / 0.008) ** 2) * (t_ > -0.012)
                acc += w_[:, None] * (bend(k, Q) - Q); wsum += w_
            go = wsum > 1e-3
            Xn[rest_[go]] = Q[go] + acc[go] / wsum[go][:, None]; moved += int(go.sum())
        report[s] = dict(cut=round(float(c_web - sh[hand].min()), 3), pieces=npieces, moved=moved,
                         L={k: round(f['L'], 3) for k, f in fingers.items()}, L_skeleton={k: f['L_sk'] for k, f in fingers.items()},
                         free={k: f['free'] for k, f in fingers.items()}, spread={k: f.get('spread') for k, f in fingers.items()},
                         sizes={k: len(f['pts']) for k, f in fingers.items()})
        log('   hands:', s, report[s])
    # the stretch it makes, on the hand's edges
    l0 = np.linalg.norm(X[E[:, 0]] - X[E[:, 1]], axis=1); l1 = np.linalg.norm(Xn[E[:, 0]] - Xn[E[:, 1]], axis=1)
    ch = np.linalg.norm(Xn - X, axis=1) > 1e-7; he = ch[E[:, 0]] | ch[E[:, 1]]
    if he.any():
        r = l1[he] / np.maximum(l0[he], 1e-7)
        log('   hands: edges changed', int(he.sum()), '; length kept within (1%, 99%)', round(float(np.percentile(r, 1)), 3),
            round(float(np.percentile(r, 99)), 3), '; most', round(float(r.max()), 3), '; points moved up to',
            round(float(np.linalg.norm(Xn - X, axis=1).max()) * 100, 1), 'cm')
    Xl2 = (Xn - Mf[:3, 3]) @ np.linalg.inv(Mf[:3, :3]).T
    me.vertices.foreach_set('co', Xl2.astype(np.float32).ravel())
    if me.shape_keys:
        me.shape_keys.reference_key.data.foreach_set('co', Xl2.astype(np.float32).ravel())
    me.update()
    return report
