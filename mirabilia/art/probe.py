"""Mirabilia: the light of a place, measured for the people who walk in it. The scene is built again; small round pictures are
taken from where a person would stand (what light comes from every side), the lamps are listed, and the sun's own view of the
ground is kept, so that a figure walks through the true shadows of the columns.

python probe.py ID [mod=MOD] [looks=day,night] [out=DIR]"""
import sys, os, json, math, time, base64
import numpy as np, bpy
import lib, true, paint, place as me
from lib import *
from things import MARKS


def rgbl(h): h = h.lstrip('#'); c = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)


def basis(d):
    x, y, z = d[..., 0], d[..., 1], d[..., 2]; return np.stack([np.full_like(x, .282095), .488603 * y, .488603 * z, .488603 * x, 1.092548 * x * y, 1.092548 * y * z, .315392 * (3 * z * z - 1), 1.092548 * x * z, .546274 * (x * x - y * y)], -1)


def pano(p, w=64, spp=96):
    """What light reaches p from every side, as nine numbers a colour; already gathered for a matt surface (its glow for white)."""
    c = bpy.data.cameras.new('probe'); c.type = 'PANO'; o = bpy.data.objects.new('probe', c); bpy.context.scene.collection.objects.link(o)
    try: c.panorama_type = 'EQUIRECTANGULAR'
    except Exception: c.cycles.panorama_type = 'EQUIRECTANGULAR'
    o.location = p; o.rotation_euler = (math.pi / 2, 0, 0); sc = bpy.context.scene; sc.camera = o; q = lib.CACHE + '/raw/probe.exr'; h = w // 2; lib.shoot(q, w, h, spp, bounces=4); a, al, _ = paint.load(q); a = np.minimum(np.nan_to_num(a), 60)
    j, i = np.mgrid[0:h, 0:w]; th = (.5 - (j + .5) / h) * math.pi; ph = ((i + .5) / w - .5) * TAU; d = np.stack([np.sin(ph) * np.cos(th), np.cos(ph) * np.cos(th), np.sin(th)], -1); om = np.cos(th) * (math.pi / h) * (TAU / w); Y = basis(d); s = np.einsum('ijk,ijc,ij->kc', Y, a, om); bpy.data.objects.remove(o); A = np.array([1, 2 / 3, 2 / 3, 2 / 3, .25, .25, .25, .25, .25]); return s * A[:, None], a


def spots(nav, n=10):
    """Places to stand, spread over the ground."""
    q = np.frombuffer(base64.b64decode(nav['z']), '<i2').reshape(nav['h'], nav['w']); j, i = np.where(q > -32768); P = np.stack([nav['x0'] + (i + .5) * nav['c'], nav['y0'] + (j + .5) * nav['c'], q[j, i] / 100], 1); r = np.random.default_rng(2); C = [P[np.argmin(np.hypot(P[:, 0], P[:, 1] - 17))]]
    while len(C) < min(n, len(P)): d = np.min([np.linalg.norm(P[:, :2] - c[:2], axis=1) for c in C], 0); C.append(P[d.argmax()])
    C = np.array(C)
    for _ in range(12): a = np.argmin(np.linalg.norm(P[:, None, :2] - C[None, :, :2], axis=2), 1); C = np.array([P[a == k][np.argmin(np.linalg.norm(P[a == k][:, :2] - P[a == k][:, :2].mean(0), axis=1))] if (a == k).any() else C[k] for k in range(len(C))])
    return C, P


def sunview(P, az, el, px=.06, big=1100, far=400):
    """The ground as the sun sees it: how far down each of its rays gets."""
    a, e = math.radians(az), math.radians(el); L = np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)]); X = np.cross([0, 0, 1], L); X /= np.linalg.norm(X); Y = np.cross(L, X); Q = np.concatenate([P, P + [0, 0, 2.6]]); s, t, d = Q @ X, Q @ Y, Q @ L; m = .8; s0, s1, t0, t1 = s.min() - m, s.max() + m, t.min() - m, t.max() + m; w, h = s1 - s0, t1 - t0; px = max(px, w / big, h / big); W, H = int(round(w / px)), int(round(h / px)); top = d.max() + 60; C = X * (s0 + s1) / 2 + Y * (t0 + t1) / 2 + L * top
    from mathutils import Matrix
    c = bpy.data.cameras.new('sun'); c.type = 'ORTHO'; c.ortho_scale = max(w, h); c.clip_end = far; o = bpy.data.objects.new('sun', c); bpy.context.scene.collection.objects.link(o); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = X, Y, L, C; o.matrix_world = Matrix(M.tolist()); bpy.context.scene.camera = o; q = lib.CACHE + '/raw/sun.exr'; lib.shoot(q, W, H, 1, bounces=0); z = paint.depth(q); bpy.data.objects.remove(o)
    lo = d.min() - 1.5; r = top - z; r = np.where(z > far * .98, lo, r); hi = d.max() + 1.0; v = np.clip((r - lo) / (hi - lo), 0, 1); return v, dict(X=X.round(6).tolist(), Y=Y.round(6).tolist(), L=L.round(6).tolist(), s0=round(float(s0), 3), t0=round(float(t0), 3), w=round(float(w), 3), h=round(float(h), 3), lo=round(float(lo), 3), hi=round(float(hi), 3))


def measure(id, looks=('day', 'night'), out=None):
    from PIL import Image
    out = out or os.path.join(me.PICS, id); f = os.path.join(out, 'place.json'); data = json.load(open(f)); P = me.PLACES[id]; V = P.get('view') or me.View(); R = data.get('light', {}); C, G = spots(data['nav'])
    for look in looks:
        t0 = time.time(); night = look == 'night'; lib.reset(P.get('seed', 1), night); MARKS.clear(); L = {**me.SKY[look], **P.get('sky', {}), **P.get(look, {})}
        if L.get('sky'): true.light(L['sky'], az=L['az'], el=L['el'], sun_=L['sun'], col=L['col'], s=L['s'], cap=L.get('cap', 6), tint=L.get('light'))
        P['fn'](V, night); print('built', round(time.time() - t0, 1), flush=True); lamps = []
        for o in list(bpy.data.objects):
            if o.type == 'LIGHT' and o.data.type != 'SUN':
                if o.hide_render: continue
                p = o.matrix_world.translation; c = np.array(o.data.color[:]); near = np.min(np.linalg.norm(G - np.array([p.x, p.y, p.z]), axis=1)); E = o.data.energy / (4 * math.pi ** 2)
                if near < 9 and E * c.max() / max(near, 1.) ** 2 > .004: lamps.append([round(p.x, 2), round(p.y, 2), round(p.z, 2)] + [round(float(q), 4) for q in c * E]); o.hide_render = True
        bpy.context.scene.view_layers[0].use_pass_object_index = False; S = []; bpy.context.scene.render.film_transparent = False
        for p in C: s, a = pano((p[0], p[1], p[2] + 1.25)); S.append([round(float(q), 4) for q in s.reshape(-1)])
        a, e = math.radians(L['az']), math.radians(L['el']); R[look] = dict(at=C.round(2).tolist(), sh=S, sun=[round(float(q), 4) for q in rgbl(L['col']) * L['sun'] / math.pi], dir=[round(math.sin(a) * math.cos(e), 5), round(math.cos(a) * math.cos(e), 5), round(math.sin(e), 5)], expo=L['expo'], lamps=lamps); print(look, 'lamps', len(lamps), 'up', np.round((basis(np.array([0, 0, 1.])) @ np.array(S[0]).reshape(9, 3)), 3), round(time.time() - t0, 1), flush=True)
        if not night and L['sun']: v, m = sunview(G, L['az'], L['el']); q = np.round(v * 4095).astype(np.uint16); Image.fromarray(np.stack([q >> 4, (q & 15) * 17, np.zeros_like(q)], -1).astype(np.uint8)).save(os.path.join(out, 'sun.webp'), lossless=True, method=6); Image.fromarray((v * 255).astype(np.uint8)).save(lib.CACHE + f'/raw/{id}_sun.png'); R[look]['map'] = m; print('sun', v.shape, os.path.getsize(os.path.join(out, 'sun.webp')) // 1024, 'KB', round(time.time() - t0, 1), flush=True)
        data['light'] = R; json.dump(data, open(f, 'w'), separators=(',', ':'), ensure_ascii=False)


if __name__ == '__main__':
    import importlib
    A = [a for a in sys.argv[1:] if '=' not in a]; K = dict(a.split('=') for a in sys.argv[1:] if '=' in a)
    for m in K.get('mod', 'olympus').split(','): importlib.import_module(m)
    measure(A[0], tuple(K.get('looks', 'day,night').split(',')), K.get('out'))
