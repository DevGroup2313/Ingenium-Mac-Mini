"""Mirabilia: the people's bodies. The free base body of the MakeHuman community (CC0) is shaped here by our own recipes:
builds, heads, faces that blink, smile and speak. Everything is in metres; x to the figure's left, y up, z the way it looks."""
import numpy as np, gzip, json, os, glob
H = os.environ.get('MIRABILIA_HUMANS', '/tmp/mirabilia-humans'); MP = os.path.join(H, 'mpfb', 'data'); SYS = os.path.join(H, 'sys')


def readobj(p):
    """An OBJ file as arrays: places, picture places, faces of three or four corners (a fourth of -1 for a triangle) and their groups."""
    V, T, F, FT, G, g, gn = [], [], [], [], [], 0, []
    for l in open(p, errors='ignore'):
        q = l.split()
        if not q: continue
        if q[0] == 'v': V.append([float(a) for a in q[1:4]])
        elif q[0] == 'vt': T.append([float(a) for a in q[1:3]])
        elif q[0] == 'g': n = ' '.join(q[1:]) or 'none'; gn.append(n) if n not in gn else None; g = gn.index(n)
        elif q[0] == 'f':
            c = [a.split('/') for a in q[1:]]; v = [int(a[0]) - 1 for a in c]; t = [int(a[1]) - 1 if len(a) > 1 and a[1] else 0 for a in c]
            for k in ([v], ) if len(v) <= 4 else ([v[:4]], ): F.append((v + [-1])[:4]); FT.append((t + [-1])[:4]); G.append(g)
    return np.array(V, np.float64), np.array(T, np.float64) if T else np.zeros((1, 2)), np.array(F, np.int32), np.array(FT, np.int32), np.array(G, np.int32), gn


class Base:
    def __init__(s):
        s.V, s.T, s.F, s.FT, s.G, s.names = readobj(os.path.join(MP, '3dobjs', 'base.obj')); s.V = s.V / 10; s.n = len(s.V); s.files = {os.path.basename(p)[:-10]: p for p in glob.glob(os.path.join(MP, 'targets', '**', '*.target.gz'), recursive=True) if '/units/' not in p}
        s.units = {(p.split('/')[-2], os.path.basename(p)[:-10]): p for p in glob.glob(os.path.join(MP, 'targets', 'expression', 'units', '*', '*.target.gz'))}; s.cache = {}
        s.body = s.G == s.names.index('body'); s.nb = int(s.F[s.body].max()) + 1; w = json.load(open(os.path.join(MP, 'rigs', 'standard', 'weights.game_engine.json')))['weights']; r = json.load(open(os.path.join(MP, 'rigs', 'standard', 'rig.game_engine.json'))); s.rig = r.get('bones', r)
        s.bones = []                                              # parents before children
        while len(s.bones) < len(s.rig): [s.bones.append(k) for k, b in s.rig.items() if k not in s.bones and (not b['parent'] or b['parent'] in s.bones)]
        s.W = np.zeros((s.n, len(s.bones)), np.float32)
        for k, q in w.items():
            if q: a = np.array(q); s.W[a[:, 0].astype(int), s.bones.index(k)] = a[:, 1]
        t = s.W.sum(1); s.W[t > 0] /= t[t > 0, None]; s.cube = {n: np.unique(s.F[s.G == i]) for i, n in enumerate(s.names) if n.startswith('joint-')}

    def target(s, name):
        """How far each corner moves, as an array for the whole body."""
        if name in s.cache: return s.cache[name]
        p = s.files.get(name) or s.units.get(name); d = np.zeros((s.n, 3), np.float32)
        if p is None: raise KeyError(name)
        for l in gzip.open(p, 'rt'):
            q = l.split()
            if len(q) == 4 and q[0][0] != '#': d[int(q[0])] = [float(a) / 10 for a in q[1:]]
        s.cache[name] = d; return d

    def shape(s, gender='female', race=None, muscle=.5, weight=.5, height=.5, ideal=.6, age='young', bust=None, **more):
        """A body from its measures. more: detail targets by name with _ for -, both sides at once when the name starts with eye, cheek or ear."""
        race = race or dict(african=1.0); V = s.V.copy(); tri = lambda v, n: {n[0]: max(0, 1 - 2 * v), n[1]: 1 - abs(2 * v - 1), n[2]: max(0, 2 * v - 1)}
        for k, v in race.items(): V += v / sum(race.values()) * s.target(f'{k}-{gender}-{age}')
        for m, a in tri(muscle, ('minmuscle', 'averagemuscle', 'maxmuscle')).items():
            for w, b in tri(weight, ('minweight', 'averageweight', 'maxweight')).items():
                if a * b < 1e-4: continue
                V += a * b * s.target(f'universal-{gender}-{age}-{m}-{w}'); q = 'maxheight' if height > .5 else 'minheight'; n = f'{gender}-{age}-{m}-{w}-{q}'; V += a * b * abs(height * 2 - 1) * s.target(n) if n in s.files else 0; n = f'{gender}-{age}-{m}-{w}-idealproportions'; V += a * b * ideal * s.target(n) if n in s.files else 0
        for k, v in more.items():
            k = k.replace('_', '-')
            if v < 0:                                             # a negative amount is the opposite target
                for a, b in (('incr', 'decr'), ('up', 'down'), ('out', 'in'), ('forward', 'backward'), ('convex', 'concave'), ('uncompress', 'compress')):
                    if k.endswith('-' + a): k = k[:-len(a)] + b; v = -v; break
            for n in ([k] if k in s.files else ['l-' + k, 'r-' + k]): V += v * s.target(n)
        return V

    def joint(s, V, n): return V[s.cube[n]].mean(0)

    def skeleton(s, V):
        """Where every bone begins and ends in the body V."""
        o = {}
        for k in s.bones:
            b = s.rig[k]; g = []
            for e in ('head', 'tail'):
                q = b[e]; st = q.get('strategy')
                if st == 'CUBE': g.append(s.joint(V, q['cube_name']))
                elif st == 'VERTEX': g.append(V[q['vertex_index']])
                elif st == 'MEAN': g.append(V[q['vertex_indices']].mean(0))
                else: p = q['default_position']; g.append(np.array([p[0], p[2], -p[1]]))
            o[k] = np.array(g)
        return o


def mhclo(p):
    """How a garment hangs on the body: for each of its corners three corners of the body, their shares and an offset."""
    I, W, D, sc, on, o = [], [], [], {}, False, dict(name='', obj=None, mat=None, hide=[])
    for l in open(p, errors='ignore'):
        q = l.split()
        if not q or q[0][0] == '#': continue
        if q[0] in ('x_scale', 'y_scale', 'z_scale'): sc[q[0][0]] = (int(q[1]), int(q[2]), float(q[3]))
        elif q[0] == 'verts': on = True
        elif q[0] == 'delete_verts': on = 'del'
        elif q[0] in ('name', 'obj_file', 'material'): o[dict(name='name', obj_file='obj', material='mat')[q[0]]] = q[1]
        elif q[0][0].isalpha(): continue
        elif on is True:
            if len(q) == 1: I.append([int(q[0])] * 3); W.append([1, 0, 0]); D.append([0, 0, 0])
            elif len(q) >= 9: I.append([int(a) for a in q[:3]]); W.append([float(a) for a in q[3:6]]); D.append([float(a) for a in q[6:9]])
        elif on == 'del':
            k = 0
            while k < len(q):
                if k + 2 < len(q) and q[k + 1] == '-': o['hide'] += list(range(int(q[k]), int(q[k + 2]) + 1)); k += 3
                else: o['hide'].append(int(q[k])); k += 1
    o.update(I=np.array(I, np.int32), W=np.array(W, np.float64), D=np.array(D, np.float64), scale=sc, dir=os.path.dirname(p)); o['obj'] = os.path.join(o['dir'], o['obj']); return o


def worn(c, V):
    """The garment's corners on the body V (in metres)."""
    k = np.ones(3)
    for i, a in enumerate('xyz'):
        if a in c['scale']: p, q, d = c['scale'][a]; k[i] = abs(V[p][i] - V[q][i]) * 10 / d
    return (V[c['I']] * c['W'][..., None]).sum(1) + c['D'] * k / 10


def tris(F, FT=None):
    """Four-cornered faces cut in two."""
    q = F[:, 3] >= 0; a = np.concatenate([F[:, :3], F[q][:, [0, 2, 3]]])
    return a if FT is None else (a, np.concatenate([FT[:, :3], FT[q][:, [0, 2, 3]]]))


def normals(V, T):
    n = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); N = np.zeros_like(V); [np.add.at(N, T[:, i], n) for i in range(3)]; return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
