"""Mirabilia: how the people move. Real walking, running, waving and dancing from the 100STYLE recordings (Ian Mason, Sebastian
Starke and Taku Komura, CC BY 4.0), fitted to our figure and cut into rounds that join without a jump."""
import numpy as np, os
D = os.path.join(os.environ.get('MIRABILIA_HUMANS', '/tmp/mirabilia-humans'), '..', 'mocap', 'bvh')
MAP = dict(pelvis='Hips', spine_01='Chest', spine_02='Chest2', spine_03='Chest4', neck_01='Neck', head='Head', clavicle_l='LeftCollar', upperarm_l='LeftShoulder', lowerarm_l='LeftElbow', hand_l='LeftWrist', clavicle_r='RightCollar', upperarm_r='RightShoulder', lowerarm_r='RightElbow', hand_r='RightWrist', thigh_l='LeftHip', calf_l='LeftKnee', foot_l='LeftAnkle', ball_l='LeftToe', thigh_r='RightHip', calf_r='RightKnee', foot_r='RightAnkle', ball_r='RightToe')
BONES = list(MAP)


def rx(a, ax):
    c, s = np.cos(a), np.sin(a); o, z = np.ones_like(a), np.zeros_like(a); m = {'X': [o, z, z, z, c, -s, z, s, c], 'Y': [c, z, s, z, o, z, -s, z, c], 'Z': [c, -s, z, s, c, z, z, z, o]}[ax]; return np.stack(m, -1).reshape(a.shape + (3, 3))


def bvh(name):
    """All the frames of a recording: the turn of every joint against the world, and the path of the hips in metres."""
    k = os.path.join(D, name); c = k + '.npz'
    if os.path.exists(c): z = np.load(c); return {n: z[n] for n in z.files if n != 'P'}, z['P']
    L = open(k + '.bvh').read().split('MOTION'); par, ch, st, cur = {}, [], [], None
    for l in L[0].splitlines():
        q = l.split()
        if not q: continue
        if q[0] in ('ROOT', 'JOINT'): par[q[1]] = st[-1] if st else None; cur = q[1]
        elif q[0] == 'End': cur = 'End'
        elif q[0] == '{': st.append(cur)
        elif q[0] == '}': st.pop()
        elif q[0] == 'CHANNELS': ch += [(cur, c) for c in q[2:]]
    a = np.array(L[1].split('Frame Time:')[1].split()[1:], np.float32).reshape(-1, len(ch)); G = {}; P = np.zeros((len(a), 3))
    for j, p in par.items():
        R = np.eye(3)[None]
        for i, (n, c) in enumerate(ch):
            if n != j: continue
            if c.endswith('rotation'): R = R @ rx(np.radians(a[:, i].astype(np.float64)), c[0])
            elif j == 'Hips': P[:, 'XYZ'.index(c[0])] = a[:, i] / 100
        G[j] = R if p is None else G[p] @ R
    np.savez(c, P=P.astype(np.float32), **{k: v.astype(np.float32) for k, v in G.items()}); return G, P


def least(a, b):
    """The smallest turn that carries direction a to direction b."""
    a = a / np.linalg.norm(a); b = b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b; K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)


def vec(R):
    """Turns as vectors: along the axis, as long as the angle."""
    t = np.arccos(np.clip((np.trace(R, axis1=-2, axis2=-1) - 1) / 2, -1, 1)); w = np.stack([R[..., 2, 1] - R[..., 1, 2], R[..., 0, 2] - R[..., 2, 0], R[..., 1, 0] - R[..., 0, 1]], -1); s = 2 * np.sin(t); return w * np.where(np.abs(s) > 1e-6, t / np.maximum(np.abs(s), 1e-9) * np.sign(s), .5)[..., None]


def mat(w):
    t = np.linalg.norm(w, axis=-1, keepdims=True); k = w / np.maximum(t, 1e-9); K = np.zeros(w.shape[:-1] + (3, 3)); K[..., 0, 1], K[..., 0, 2], K[..., 1, 2] = -k[..., 2], k[..., 1], -k[..., 0]; K[..., 1, 0], K[..., 2, 0], K[..., 2, 1] = k[..., 2], -k[..., 1], k[..., 0]; t = t[..., None]; return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * (K @ K)


class Rig:
    def __init__(s, bones, parents, S):
        """bones and their parents, S[bone] = (head, tail) of the reference figure at rest."""
        s.bones, s.par, s.S = bones, parents, S; s.C = {}; d = lambda b: S[b][1] - S[b][0]
        T = dict(pelvis=(0, 1, 0), spine_01=(0, 1, 0), spine_02=(0, 1, 0), spine_03=(0, 1, 0), neck_01=(0, 1, 0), head=(0, 1, 0))
        for b in BONES:
            q = b[-1]; x = 1 if q == 'l' else -1
            if b in T: s.C[b] = np.eye(3); continue                    # the back stands as it stands
            t = (x, 0, 0) if b.startswith(('clav', 'upper', 'lower', 'hand')) else (0, -1, 0) if b.startswith(('thigh', 'calf')) else None
            s.C[b] = np.eye(3) if t is None or b.startswith('clav') else least(d(b), np.array(t, float))
        for q, x in (('l', 1), ('r', -1)):                              # the palm looks down when the arms are held out
            h = S['hand_' + q][0]; a, p, m = S['index_01_' + q][0] - h, S['pinky_01_' + q][0] - h, S['middle_01_' + q][0] - h; n = np.cross(a, p) * x; n = n if n[1] < 0 or True else -n; f = m / np.linalg.norm(m); n = n - f * (n @ f); n /= np.linalg.norm(n)
            A = np.stack([f, n, np.cross(f, n)], 1); s.palm = getattr(s, 'palm', {}); s.palm[q] = n; tf = np.array([x, 0, 0.]); tn = np.array([0, 1., 0]); Bm = np.stack([tf, tn, np.cross(tf, tn)], 1); s.C['hand_' + q] = Bm @ A.T
            tw = s.C['hand_' + q] @ s.C['lowerarm_' + q].T; w = vec(tw); s.C['lowerarm_' + q] = mat(np.array([w[0] * .55, 0, 0])) @ s.C['lowerarm_' + q]

    def fit(s, G):
        """Our bones' own turns against their parents, frame by frame."""
        n = len(G['Hips']); D = {b: G[MAP[b]] @ s.C[b] for b in BONES}; o = {}
        for b in BONES: p = s.par[b]; o[b] = D[b] if p not in D else np.swapaxes(D[p], -1, -2) @ D[b]
        return o


def heading(G):
    f = G['Hips'][:, :, 2]; h = np.unwrap(np.arctan2(f[:, 0], f[:, 2])); k = 31; w = np.hanning(k + 2)[1:-1]; w /= w.sum(); return np.convolve(np.pad(h, k // 2, mode='edge'), w, 'valid')


def straight(G, P):
    """The same recording walked straight ahead."""
    h = heading(G); R = rx(-h, 'Y'); G = {k: R @ v for k, v in G.items()}; v = np.diff(P, axis=0, prepend=P[:1]); v = np.einsum('nij,nj->ni', R, v); return G, v, h


def feature(o, keys=('thigh_l', 'thigh_r', 'calf_l', 'calf_r', 'upperarm_l', 'upperarm_r', 'lowerarm_l', 'lowerarm_r', 'spine_01', 'neck_01', 'foot_l', 'foot_r')): return np.concatenate([o[k][:, :, 1] for k in keys] + [o[k][:, :, 0] for k in keys], 1)


def round_(rig, name, lo, hi, n, gait=False, at=None, seed=0, blend=10):
    """A stretch between lo and hi seconds long whose end meets its beginning; n pictures of it. Gait: also straight and steady."""
    G, P = bvh(name); G, v, h = straight(G, P); o = rig.fit(G); F = feature(o); F = np.concatenate([F, np.gradient(F, axis=0) * 6], 1); N = len(F); best = (1e9,); a0, a1 = (int(at[0] * 60), int(at[1] * 60)) if at else (60, N - 60)
    sp = np.convolve(v[:, 2] * 60, np.ones(30) / 30, 'same'); spin = 'Spin' in name; med = np.median(sp[sp > .3]) if (sp > .3).any() else 0
    for L in range(int(lo * 60), int(hi * 60) + 1, 1 if gait else 6):
        i = np.arange(a0, min(a1, N - 60) - L, 2 if gait else 5)
        if not len(i): continue
        e = ((F[i] - F[i + L]) ** 2).sum(1)
        if gait: e = e + 8 * np.abs(h[i + L] - h[i]) + 3 * np.abs(sp[i] - sp[i + L]) + 40 * np.maximum(0, .8 * med - sp[i]) + 2 * np.array([np.abs(h[q:q + L] - h[q]).max() for q in i])
        elif spin: e = e + 3 * np.abs(np.abs(h[i + L] - h[i]) - 2 * np.pi)
        else: e = e + .4 * np.array([F[q:q + L:6].std(0).sum() for q in i]) * (-.02) + 4 * np.abs(h[i + L] - h[i])
        q = e.argmin()
        if e[q] < best[0]: best = (e[q], i[q], L)
    e, i, L = best; t = np.linspace(0, 1, n, endpoint=False) * L; w = {}
    for b in BONES:
        R = o[b]; q = vec(R[i:i + L + 1]) if b != 'pelvis' else vec(R[i:i + L + 1]); q = np.stack([keep(q[:, None])[:, 0]])[0]; gap = q[-1] - q[0]; q = q - (np.arange(L + 1) / L - .5)[:, None] * gap; w[b] = np.stack([np.interp(t, np.arange(L + 1), q[:, c]) for c in range(3)], 1)
    y = P[i:i + L + 1, 1].astype(float); x = np.cumsum(v[i:i + L + 1, 0]); z = np.cumsum(v[i:i + L + 1, 2]); far = z[-1] - z[0]; hip = np.stack([x, y, z], 1); hip = hip - np.arange(L + 1)[:, None] / L * (hip[-1] - hip[0]); hip[:, 0] -= hip[:, 0].mean(); hip[:, 2] -= hip[:, 2].mean(); r = np.stack([np.interp(t, np.arange(L + 1), hip[:, c]) for c in range(3)], 1); print(f'{name}: from {i / 60:.1f} s, {L / 60:.2f} s, gap {e:.3f}, {far:.2f} m, hips {y.mean():.3f}')
    return dict(w=np.stack([w[b] for b in BONES], 1), hip=r, sec=L / 60, far=float(far) if gait else 0., turn=float(np.sign(h[i + L] - h[i]) * 2 * np.pi) if spin else 0., stand=float(P[:, 1].max() if not gait else np.percentile(P[:, 1], 90)))


def keep(q):
    """No sudden flips from one side of the half turn to the other."""
    q = q.copy()
    for i in range(1, len(q)):
        a = np.linalg.norm(q[i], axis=-1, keepdims=True); alt = q[i] - q[i] / np.maximum(a, 1e-9) * 2 * np.pi; q[i] = np.where(np.linalg.norm(alt - q[i - 1], axis=-1, keepdims=True) < np.linalg.norm(q[i] - q[i - 1], axis=-1, keepdims=True), alt, q[i])
    return q


CLIPS = {
    'idle': ('Neutral_ID', 5, 8, 48, False), 'idle_grace': ('GracefulArms_ID', 4, 8, 48, False), 'idle_proud': ('Proud_ID', 4, 8, 40, False), 'idle_folded': ('ArmsFolded_ID', 4, 8, 36, False), 'idle_akimbo': ('Akimbo_ID', 4, 8, 36, False), 'idle_pockets': ('HandsInPockets_ID', 4, 8, 36, False), 'idle_behind': ('ArmsBehindBack_ID', 4, 8, 36, False), 'idle_stick': ('WalkingStickRight_ID', 4, 8, 36, False), 'idle_old': ('Old_ID', 4, 8, 36, False), 'idle_monk': ('Monk_ID', 4, 8, 32, False), 'idle_up': ('LookUp_ID', 4, 8, 32, False), 'idle_phone': ('OnPhoneRight_ID', 4, 8, 32, False),
    'walk': ('Neutral_FW', .85, 1.35, 30, True), 'walk_strut': ('Strutting_FW', .85, 1.5, 30, True), 'walk_grace': ('GracefulArms_FW', .85, 1.6, 30, True), 'walk_fairy': ('FairySteps_FW', .5, 1.4, 30, True), 'walk_proud': ('Proud_FW', .85, 1.5, 30, True), 'walk_old': ('Old_FW', .9, 1.9, 30, True), 'walk_heavy': ('Heavyset_FW', .85, 1.6, 30, True), 'walk_stick': ('WalkingStickRight_FW', .9, 2.0, 30, True), 'walk_happy': ('Elated_FW', .7, 1.4, 30, True), 'walk_skip': ('Skip_FW', .6, 1.5, 30, True), 'walk_swing': ('SwingShoulders_FW', .85, 1.5, 30, True),
    'run': ('Neutral_FR', .5, .95, 24, True), 'run_grace': ('GracefulArms_FR', .5, 1.0, 24, True), 'fly': ('Superman_FR', .6, 1.4, 24, True),
    'wave': ('Waving_ID', 1.6, 4, 36, False), 'spin': ('SpinClock_ID', 1.5, 6, 48, False), 'dance_morris': ('Morris_ID', 2, 7, 72, False), 'dance_hips': ('WiggleHips_ID', 1.5, 5, 48, False), 'dance_swing': ('SwingShoulders_ID', 1.5, 5, 48, False), 'cheer': ('Elated_ID', 2, 6, 48, False), 'dance_whirl': ('WhirlArms_ID', 1.5, 5, 48, False)}

if __name__ == '__main__':
    import sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from make import *
    t = time.time(); f = Folk(Base()); R = Rig(f.B.bones, {b: f.B.rig[b]['parent'] for b in f.B.bones}, f.S); print({q: v.round(2).tolist() for q, v in R.palm.items()}); import concurrent.futures as cf
    with cf.ProcessPoolExecutor(4) as ex: J = {k: ex.submit(round_, R, *v) for k, v in CLIPS.items()}; O = {k: j.result() for k, j in J.items()}
    np.savez(KEEP + '/moves.npz', **{f'{k}|{q}': v for k, o in O.items() for q, v in o.items()}); print(round(time.time() - t), 's')
