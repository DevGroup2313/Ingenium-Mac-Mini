"""Mirabilia: everything the people are made of goes into one parcel, folk.bin: bodies, faces, clothes, hair, movements.
    python make.py            writes ../src/folk.data.js"""
import sys, os, json, zlib, base64, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from body import *

HERE = os.path.dirname(os.path.abspath(__file__)); KEEP = os.environ.get('MIRABILIA_CACHE', '/tmp/mirabilia') + '/folk'; os.makedirs(KEEP, exist_ok=True)

# ---- the figures ----
FACE = dict(eye_scale_incr=.62, eye_height2_incr=.42, eye_corner2_up=.22, nose_scale_horiz_incr=-.42, nose_flaring_incr=-.45, nose_width3_incr=-.35, nose_scale_vert_incr=-.20, nose_point_up=.20, mouth_scale_horiz_incr=.10, mouth_upperlip_volume_incr=.22, mouth_lowerlip_volume_incr=.22, head_oval=.55, chin_width_incr=-.40, chin_jaw_drop_incr=-.30, chin_height_incr=-.12, cheek_bones_incr=.30, cheek_volume_incr=.18, neck_scale_horiz_incr=-.35, neck_scale_depth_incr=-.30, neck_scale_vert_incr=.12, mouth_angles_up=.25, eyebrows_trans_up=.15)
MAN = dict(eye_scale_incr=.42, eye_height2_incr=.20, nose_scale_horiz_incr=-.15, nose_flaring_incr=-.25, head_square=.20, chin_jaw_drop_incr=.05, cheek_bones_incr=.25, mouth_angles_up=.18, neck_scale_horiz_incr=-.10, chin_prominent_incr=.15)
RACE = dict(african=.62, caucasian=.19, asian=.19)
WHO = {
    'slim': dict(gender='female', race=RACE, muscle=.45, weight=.42, height=.55, ideal=.75, measure_waist_circ_incr=-.12, **FACE),
    'petite': dict(gender='female', race=RACE, muscle=.38, weight=.40, height=.30, ideal=.65, **{**FACE, 'eye_scale_incr': .85, 'cheek_volume_incr': .3}),
    'curvy': dict(gender='female', race=RACE, muscle=.48, weight=.62, height=.50, ideal=.70, measure_hips_circ_incr=.35, measure_bust_circ_incr=.18, measure_waist_circ_incr=-.25, **{**FACE, 'cheek_volume_incr': .3}),
    'full': dict(gender='female', race=RACE, muscle=.45, weight=.93, height=.50, ideal=.50, measure_hips_circ_incr=.20, **{**FACE, 'cheek_volume_incr': .45, 'neck_scale_horiz_incr': -.2}),
    'athletic': dict(gender='male', race=RACE, muscle=.68, weight=.46, height=.55, ideal=.75, **MAN),
    'broad': dict(gender='male', race=RACE, muscle=.88, weight=.66, height=.66, ideal=.65, **{**MAN, 'head_square': .4}),
    'child': dict(gender='female', race=RACE, age='child', muscle=.45, weight=.48, height=.62, ideal=.4, eye_scale_incr=.45, eye_height2_incr=.25, nose_flaring_incr=-.2, mouth_angles_up=.25),
}
HEADUP = dict(slim=1.045, petite=1.09, curvy=1.045, full=1.05, athletic=1.03, broad=1.02, child=1.0)


def bigger(B, V, k):
    """The head a little larger, growing out of the neck."""
    S = B.skeleton(V); c = S['head'][0] + np.array([0, -.01, 0]); w = B.W[:, B.bones.index('head')].copy()
    w[B.nb:] = np.clip((V[B.nb:, 1] - (c[1] - .02)) / .05, 0, 1); return V + (V - c) * ((k - 1) * w)[:, None]


def modest(B, V, _k={}):
    """The body as a dressmaker's form: plain and smooth wherever clothes always lie."""
    n = B.nb; F = B.F[B.body]
    if not _k:
        E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = np.unique(np.sort(E, 1), axis=0); E = np.concatenate([E, E[:, ::-1]]); d = np.bincount(E[:, 0], minlength=n); W = B.W[:n]; w = lambda *q: sum(W[:, B.bones.index(i)] for i in q); y = V[:n, 1] - V[:n, 1].min(); H = y.max()
        x, z = V[:n, 0], V[:n, 2]; t = w('spine_01', 'spine_02', 'spine_03', 'clavicle_l', 'clavicle_r', 'pelvis') > .5; m = np.zeros(n)
        for s in (1, -1): q = t & (x * s > .03) & (y / H > .64) & (y / H < .80); i = np.where(q)[0][z[q].argmax()]; m = np.maximum(m, np.clip(1.6 - np.linalg.norm(V[:n] - V[i], axis=1) / .034, 0, 1))
        c = np.array([0, B.skeleton(V)['thigh_l'][0][1] - .055, B.skeleton(V)['thigh_l'][0][2]]); g = np.linalg.norm((V[:n] - c) * [1.0, 1, .8], axis=1); m = np.maximum(m, np.clip(1.5 - g / .085, 0, 1) * (w('pelvis', 'thigh_l', 'thigh_r') > .5)); nv = np.linalg.norm((V[:n] - [0, .60 * H + V[:n, 1].min(), .1]) * [1, 1, .4], axis=1); m = np.maximum(m, np.clip(1.4 - nv / .03, 0, 1) * t * (z > 0)); _k.update(E=E, d=d, m=m)
    E, d, m = _k['E'], _k['d'], _k['m']; P = V[:n].copy()
    for i in range(60): a = np.zeros_like(P); np.add.at(a, E[:, 0], P[E[:, 1]]); P += (a / np.maximum(d, 1)[:, None] - P) * (m * .6)[:, None]
    V = V.copy(); V[:n] = P; return V


def smooth(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


class Store:
    """Rows of numbers, packed small."""
    def __init__(s): s.h = {}; s.b = []; s.n = 0
    def put(s, k, a, step=None, delta=True, **more):
        """step: numbers are kept as whole multiples of it in two bytes; without it, whole numbers as they are."""
        a = np.asarray(a); sh = list(a.shape); q = np.rint(a / step).astype(np.int64) if step else a.astype(np.int64); d = q.reshape(sh[0], -1)
        if delta: d = np.diff(d, axis=0, prepend=0)
        lo, hi = d.min(), d.max(); w = 1 if lo >= -128 and hi <= 127 else 2 if lo >= -32768 and hi <= 32767 else 4; d = d.astype({1: '<i1', 2: '<i2', 4: '<i4'}[w]).T.reshape(-1)   # column after column, so like stands by like
        r = np.frombuffer(d.tobytes(), np.uint8).reshape(-1, w).T.reshape(-1).tobytes(); s.h[k] = dict(at=s.n, w=w, sh=sh, **({'q': step} if step else {}), **({'d': 1} if delta else {}), **more); s.b.append(r); s.n += len(r)
    def bytes(s): return b''.join(s.b)


def tree(V, T):
    import bpy; from mathutils.bvhtree import BVHTree
    return BVHTree.FromPolygons(V.tolist(), T.tolist())


def rays(n):
    i = np.arange(n) + .5; p = np.arccos(1 - 2 * i / n); t = np.pi * (1 + 5 ** .5) * i; return np.stack([np.cos(t) * np.sin(p), np.cos(p), np.sin(t) * np.sin(p)], 1)


def shade(V, N, trees, far=.35, n=96, up=.35, off=.002):
    """How much of the sky each corner sees past the figure itself: 1 all of it."""
    from mathutils import Vector
    R = rays(n); o = np.zeros(len(V))
    for i in range(len(V)):
        c = R @ N[i]; q = np.where(c > .08)[0]; w = c[q] * (1 + up * R[q, 1]); h = 0.; p = Vector(V[i] + N[i] * off)
        for k, a in zip(q, w):
            d = Vector(R[k]); m = 9.
            for t in trees:
                r = t.ray_cast(p, d, far)
                if r[0] is not None: m = min(m, r[3])
            h += a * (1 - min(1, m / far) ** .7 if m < 9 else 0)
        o[i] = 1 - h / max(w.sum(), 1e-9)
    return o


def four(W):
    """The four strongest bones of each corner, shares in 255ths."""
    i = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, i, 1); w = w / np.maximum(w.sum(1, keepdims=True), 1e-9); q = np.rint(w * 255).astype(int); q[:, 0] += 255 - q.sum(1); i = np.where(q > 0, i, 0); return i, q


def anchors(B, ref, P, k=4):
    """Each corner of a garment follows the nearest corners of the body when the body changes its build."""
    from scipy.spatial import cKDTree
    d, i = cKDTree(ref[:B.nb]).query(P, k=k); w = 1 / (d + .004) ** 2; w /= w.sum(1, keepdims=True); q = np.rint(w * 255).astype(int); q[:, 0] += 255 - q.sum(1); return i, q


def standing(B, S):
    """The bones' turns when she stands to be dressed: legs straight under her, arms a little away from the sides."""
    from moves import least, mat
    D = {}; d = lambda b: S[b][1] - S[b][0]
    for q, x in (('l', 1), ('r', -1)):
        D['thigh_' + q] = least(d('thigh_' + q), np.array([.035 * x, -1, .0])); D['calf_' + q] = least(d('calf_' + q), np.array([.02 * x, -1, -.03])); D['upperarm_' + q] = least(d('upperarm_' + q), np.array([.46 * x, -.88, -.02])); D['lowerarm_' + q] = least(d('lowerarm_' + q), np.array([.40 * x, -.90, .14]))
    G, P = {}, {}
    for b in B.bones:
        p = B.rig[b]['parent']; G[b] = D.get(b, G[p] if p and not b.startswith(('foot', 'ball')) else np.eye(3)); P[b] = S[b][0] if not p else P[p] + G[p] @ (S[b][0] - S[p][0])
    M = np.zeros((len(B.bones), 3, 4))
    for i, b in enumerate(B.bones): M[i, :, :3] = G[b]; M[i, :, 3] = P[b] - G[b] @ S[b][0]
    return M


def skin(M, W, V): T = np.einsum('nb,bij->nij', W, M); return np.einsum('nij,nj->ni', T[:, :, :3], V) + T[:, :, 3]
def unskin(M, W, V): T = np.einsum('nb,bij->nij', W, M); return np.einsum('nij,nj->ni', np.linalg.inv(T[:, :, :3]), V - T[:, :, 3])


class Folk:
    """The reference figure and what is measured on her."""
    def __init__(s, B):
        s.B = B; s.st = Store(); s.ref, s.S, s.L = s.build('slim'); s.F = B.F[B.body]; s.T = tris(s.F); s.n = B.nb; s.V = s.ref[:s.n]; s.N = normals(s.V, s.T); s.tree = tree(s.V, s.T)

    def build(s, k):
        B = s.B; V = modest(B, bigger(B, B.shape(**WHO[k]), HEADUP[k])); L = V[:B.nb, 1].min(); V = V - [0, L, 0]; return V, B.skeleton(V), L

    def body(s, quick=False):
        """The body: its shape, its bones and the paint of its skin."""
        from PIL import Image
        B, st, V, n = s.B, s.st, s.V, s.n; g = lambda p: np.asarray(Image.open(os.path.join(SYS, 'skins', p)).convert('RGB')).astype(np.float32) / 255; im, dk = g('young_caucasian_female/young_lightskinned_female_diffuse.png'), g('young_african_female/young_darkskinned_female_diffuse.png')
        uv = np.zeros((B.n, 2)); uv[s.F.reshape(-1)] = B.T[B.FT[B.body].reshape(-1)]; X = np.clip((uv[:n, 0] * 2047).astype(int), 0, 2047); Y = np.clip(((1 - uv[:n, 1]) * 2047).astype(int), 0, 2047); c, k = im[Y, X], dk[Y, X]; x, y, z = V.T; J = lambda q: B.joint(s.ref, q); hw = B.W[:n, B.bones.index('head')]; hd = J('joint-head'); el = J('joint-l-eye'); mo = np.array([0, 1.531, .15])
        red = c[:, 0] - .5 * (c[:, 1] + c[:, 2]); lips = smooth(red, .30, .42) * (np.abs(x) < .034) * (np.abs(y - 1.529) < .022) * (z > .125) * (hw > .6)
        lv = np.linalg.norm(B.target(('african', 'eye-left-closure'))[:n] + B.target(('african', 'eye-right-closure'))[:n], axis=1); lids = smooth(lv, .0008, .004) * (y > el[1] - .001)   # the skin that comes down when the eye shuts
        chk = sum(np.exp(-(((x - q * .040) / .017) ** 2 + ((y - (el[1] - .034)) / .013) ** 2)) for q in (1, -1)) * (z > .06) * (hw > .5); nose = np.exp(-((x / .013) ** 2 + ((y - 1.565) / .012) ** 2)) * (z > .13); ear = (np.abs(x) > .066) * (hw > .9) * (np.abs(z - .035) < .035) * smooth(y, 1.52, 1.54) * (1 - smooth(y, 1.615, 1.63))
        scalp = smooth(.30 - k.mean(1), 0, .14) * (hw > .7) * smooth(y, 1.50, 1.56); scalp *= 1 - smooth(z, .10, .13) * (y < el[1] + .045)
        hand = sum(B.W[:n, i] for i, b in enumerate(B.bones) if b.startswith(('hand', 'index', 'middle', 'ring', 'pinky', 'thumb'))); foot = sum(B.W[:n, i] for i, b in enumerate(B.bones) if b.startswith(('foot', 'ball'))); lt = k.mean(1); palm = np.maximum(hand * smooth(lt, .42, .62), foot * smooth(-s.N[:, 1], .5, .85) * (y < .035))
        tips = [np.array(s.S[b][1]) for b in B.bones if b.startswith(('index_03', 'middle_03', 'ring_03', 'pinky_03', 'thumb_03'))]; back = hand * (1 - palm); nail = np.zeros(n); d = np.min([np.linalg.norm(V - t, axis=1) for t in tips], axis=0); nail = back * (d < .0165) * smooth(s.N[:, 1], .05, .45)
        w = lambda *q: sum(B.W[:n, B.bones.index(i)] for i in q); warm = np.clip(chk * .5 + nose * .55 + ear * .8 + .35 * hand * (1 - palm) + .3 * foot, 0, 1); beard = hw * smooth(-(y - 1.548), 0, .012) * smooth(z, .035, .07) * (1 - np.clip(lips * 1.6, 0, 1)); beard = np.maximum(beard, hw * smooth(z, .02, .045) * (1 - smooth(z, .06, .085)) * (np.abs(x) > .055) * smooth(-(y - 1.60), 0, .02))
        und = smooth(w('spine_01', 'spine_02', 'spine_03', 'pelvis', 'thigh_l', 'thigh_r') + .6 * w('clavicle_l', 'clavicle_r'), .4, .6) * (1 - smooth(y, 1.296, 1.304)) * smooth(y, .690, .700)
        P = np.stack([lips, lids, chk, warm, scalp, palm, nail, np.clip(beard, 0, 1)], 1); s.eye_y = float(el[1]); a = np.ones(n) if quick else shade(V, s.N, [s.tree], far=.30, n=80); lipsin = (np.abs(x) < .03) & (np.abs(y - 1.529) < .02) & (z < .135) & (hw > .5); a[lipsin & (s.N[:, 2] < .1)] *= .5
        i, q = four(B.W[:n]); st.put('V', V, .0001); st.put('F', s.F); st.put('Wi', i); st.put('Ww', q); st.put('P', np.rint(P * 255)); st.put('ao', np.rint(a * 255)); st.put('und', np.rint(und * 255)); s.ao = a; s.P = P
        st.h['bones'] = [[b, B.bones.index(B.rig[b]['parent']) if B.rig[b]['parent'] else -1] for b in B.bones]
        J0 = lambda V, S: np.concatenate([np.array([S[b][0] for b in B.bones]), np.array([S[b][1] for b in B.bones]), [B.joint(V, 'joint-l-eye'), B.joint(V, 'joint-r-eye')]])
        st.put('J', J0(s.ref, s.S), .0001, False); lo = lambda V: [V[B.F[B.G == B.names.index(q)]].reshape(-1, 3) for q in ('helper-l-eye',)][0]; e = lo(s.ref); st.h['eye'] = float(np.linalg.norm(e - e.mean(0), axis=1).mean()); print('eye radius', st.h['eye'], e.mean(0), el)
        s.builds = {'slim': s.ref}
        for b in WHO:
            if b == 'slim': continue
            U, Q, _ = s.build(b); s.builds[b] = U; st.put('b_' + b, U[:n] - V, .00025); st.put('j_' + b, J0(U, Q) - J0(s.ref, s.S), .0001, False); e = lo(U); st.h.setdefault('eyes', {})[b] = float(np.linalg.norm(e - e.mean(0), axis=1).mean())

    def units(s):
        """What the face can do: shut its eyes, smile, open its mouth, lift its brows."""
        t = lambda *q: sum(a * s.B.target(('african', k)) for k, a in q); U = dict(blink=t(('eye-left-closure', 1.), ('eye-right-closure', 1.)), smile=t(('mouth-corner-puller', .9), ('mouth-elevation', .12), ('eye-left-slit', .22), ('eye-right-slit', .22)), open=t(('mouth-open', .62), ('mouth-part-later', .25)), brow=t(('eyebrows-left-up', 1.), ('eyebrows-right-up', 1.), ('eye-left-opened-up', .35), ('eye-right-opened-up', .35)))
        s.U = {k: v * HEADUP['slim'] for k, v in U.items()}
        for k, v in s.U.items(): m = np.abs(v[:s.n]).max(); q = np.where(np.linalg.norm(v[:s.n], axis=1) > 2e-4)[0]; s.st.put('ui_' + k, q[:, None]); s.st.put('u_' + k, v[q], .0001)

    def put(s, name, V, F, uv, i=None, q=None, W=None, ao=None, edge=None, reg=None, hide=None, units=None, paint=None, **more):
        """Something worn: its shape, how it follows the bones, the build and the face."""
        st = s.st; k = 'g_' + name + '_'; st.put(k + 'V', V, .0001); st.put(k + 'F', np.where(F < 0, F[:, :1] if F.shape[1] == 3 else F[:, 2:3], F)); st.put(k + 'uv', uv, .0005)
        if W is not None: i, q = four(W)
        st.put(k + 'Wi', i); st.put(k + 'Ww', q); a, w = anchors(s.B, s.ref, V); st.put(k + 'Ai', a); st.put(k + 'Aw', w)
        if ao is not None: st.put(k + 'ao', np.rint(np.clip(ao, 0, 1) * 255))
        if edge is not None: st.put(k + 'e', np.clip(edge, 0, .5), .001)
        if reg is not None: st.put(k + 'r', reg)
        if paint is not None: st.put(k + 'p', np.rint(np.clip(paint, 0, 1) * 255))
        if hide is not None: st.put(k + 'h', np.packbits(hide.astype(np.uint8))[:, None], delta=False)
        for u, d in (units or {}).items(): st.put(k + 'u_' + u, d, .0001)
        st.h.setdefault('wear', {})[name] = more

    def faces(s):
        """Features that make one face unlike another; mixed by the app."""
        B = s.B; T = dict(noseBroad=[('nose/nose-scale-horiz-incr', .9), ('nose/nose-nostrils-width-incr', .8), ('nose/nose-flaring-incr', .5)], noseLong=[('nose/nose-scale-vert-incr', .7), ('nose/nose-hump-incr', .55), ('nose/nose-point-down', .4)], noseSmall=[('nose/nose-scale-horiz-decr', .5), ('nose/nose-scale-depth-decr', .5), ('nose/nose-point-up', .5)], eyeUp=[('eyes/l-eye-corner2-up', .9), ('eyes/r-eye-corner2-up', .9)], eyeDown=[('eyes/l-eye-corner2-down', .9), ('eyes/r-eye-corner2-down', .9)], eyeRound=[('eyes/l-eye-height2-incr', .8), ('eyes/r-eye-height2-incr', .8)], eyeMono=[('eyes/l-eye-epicanthus-in', .9), ('eyes/r-eye-epicanthus-in', .9), ('eyes/l-eye-height2-decr', .4), ('eyes/r-eye-height2-decr', .4)], lipsFull=[('mouth/mouth-lowerlip-volume-incr', .7), ('mouth/mouth-upperlip-volume-incr', .7), ('mouth/mouth-lowerlip-height-incr', .4), ('mouth/mouth-upperlip-height-incr', .4)], jaw=[('chin/chin-width-incr', .7), ('chin/chin-jaw-drop-incr', .5), ('chin/chin-prominent-incr', .4)], cheeks=[('cheek/l-cheek-volume-incr', .8), ('cheek/r-cheek-volume-incr', .8)], old=[('head/head-age-incr', .85)])
        for k, q in T.items():
            d = np.zeros((B.n, 3)); miss = []
            for n, a in q:
                z = next((z for z in (n, n.split('/')[-1]) if z in B.files), None)
                if z: d += B.target(z) * a
                else: miss.append(n)
            d *= HEADUP['slim']; i = np.where(np.linalg.norm(d[:s.n], axis=1) > 1.5e-4)[0]; s.st.put('fi_' + k, i[:, None]); s.st.put('f_' + k, d[i], .0001); print(k, len(i), 'max', round(float(np.abs(d).max()) * 1000, 1), 'mm', 'MISSING' if miss else '', miss)

    def moves(s):
        """The recorded movements (see moves.py), and the film that every picture of the app is printed on."""
        z = np.load(KEEP + '/moves.npz'); M = {}
        for k in sorted({q.split('|')[0] for q in z.files}):
            w, hip = z[k + '|w'], z[k + '|hip']; s.st.put('m_' + k, w.reshape(len(w), -1), .001); s.st.put('mh_' + k, hip, .0005); M[k] = dict(sec=round(float(z[k + '|sec']), 3), far=round(float(z[k + '|far']), 3), turn=round(float(z[k + '|turn']), 3), mid=round(float(hip[:, 1].mean()), 4))
        s.st.h['moves'] = M; sys.path.insert(0, os.path.join(HERE, '..', 'art')); import photo
        a = np.arange(32) / 31; b, g, r = np.meshgrid(a, a, a, indexing='ij'); c = .18 * 2 ** (np.stack([r, g, b], -1) * 16.5 - 10); f = photo.film(c.reshape(32 * 32, 32, 3).astype(np.float32)); s.st.put('film', np.rint(f.reshape(-1, 3) * 255))

    def strokes(s):
        """Brows and lashes: painted strokes on small sheets that lie on the skin."""
        from PIL import Image
        D = os.path.join(SYS); T = Image.new('L', (512, 512), 0); shelf = [0, 0, 0]; W = {}
        for name, p in [('lash', 'eyelashes/eyelashes02'), ('lashlong', 'eyelashes/eyelashes04'), ('lashfine', 'eyelashes/eyelashes01'), ('brow', 'eyebrows/eyebrow001'), ('browarch', 'eyebrows/eyebrow002'), ('browfull', 'eyebrows/eyebrow008'), ('browthick', 'eyebrows/eyebrow009'), ('browsoft', 'eyebrows/eyebrow012')]:
            b = os.path.basename(p); c = mhclo(os.path.join(D, p, b + '.mhclo')); v, t, f, ft, g, gn = readobj(c['obj']); im = Image.open(os.path.join(D, p, b + '.png')).convert('RGBA').split()[3]; w, h = im.size; u = t[np.unique(ft[ft >= 0])]; x0, x1 = max(0, int(u[:, 0].min() * w) - 2), min(w, int(np.ceil(u[:, 0].max() * w)) + 2); y0, y1 = max(0, int((1 - u[:, 1].max()) * h) - 2), min(h, int(np.ceil((1 - u[:, 1].min()) * h)) + 2)
            k = 164 / (x1 - x0) if name.startswith('lash') else 178 / (x1 - x0); q = im.crop((x0, y0, x1, y1)); q = q.resize((round(q.width * k), round(q.height * k)), Image.LANCZOS)
            if shelf[0] + q.width > 512: shelf = [0, shelf[1] + shelf[2] + 4, 0]
            T.paste(q, (shelf[0], shelf[1])); at = (shelf[0], shelf[1]); shelf[0] += q.width + 4; shelf[2] = max(shelf[2], q.height); V = worn(c, s.ref); key = {}; F2 = [[-1 if a < 0 else key.setdefault((a, b_), len(key)) for a, b_ in zip(r, r2)] for r, r2 in zip(f, ft)]; K = np.array(list(key)); tt = t[K[:, 1]]; uv = np.stack([((tt[:, 0] * w - x0) * k + at[0]) / 512, (((1 - tt[:, 1]) * h - y0) * k + at[1]) / 512], 1); un = {n: (worn(c, s.ref + d) - V)[K[:, 0]] for n, d in s.U.items() if n in ('blink', 'brow', 'smile')}; H = np.zeros((len(K), len(s.B.bones))); H[:, s.B.bones.index('head')] = 1; s.put(name, V[K[:, 0]], np.array(F2), uv, W=H, units=un); print(name, len(K), q.size, at)
        T.save(KEEP + '/strokes.png'); T.save(KEEP + '/strokes.webp', quality=82, method=6); import hair; a = np.asarray(T).astype(np.float32) / 255; print('strokes', hair.keep_sheet(s.st, 'strokes', np.ones_like(a), a, 60), 'KB')

    def write(s, out):
        b = zlib.compress(s.st.bytes(), 9); j = json.dumps(s.st.h, separators=(',', ':')); open(out, 'w').write('window.FOLK_DATA={h:' + j + ',z:"' + base64.b64encode(b).decode() + '"};\n'); print('parcel', len(b) // 1024, 'KB', os.path.getsize(out) // 1024, 'KB as text')


if __name__ == '__main__':
    import time
    t = time.time(); f = Folk(Base()); f.body(); f.units(); f.strokes(); f.faces(); f.moves(); import garments; garments.wardrobe(f); import hair; hair.hairs(f); import smith; smith.things(f, lambda: garments.Dummy(f)); f.write(os.path.join(HERE, '..', 'src', 'folk.data.js')); print({k: round(sum(v['w'] * int(np.prod(v['sh'])) for q, v in f.st.h.items() if isinstance(v, dict) and 'sh' in v and q.startswith(k)) / 1024) for k in ('V', 'F', 'W', 'P', 'b_', 'u', 'g_')}, round(time.time() - t), 's')
