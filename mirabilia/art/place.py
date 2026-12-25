"""Mirabilia: a place one can walk in. A scene is built, lit and photographed, wider than any screen; with it go the depth of
every point (so that a traveller can walk behind a column), what moves (leaves, cloth, water, flames), where the ground is and
how high (found by feeling for it with rays), and where things and people stand.

python place.py ID day|night [W] [SPP] [crop=x0,x1,y0,y1]"""
import sys, os, json, math, time, base64
import numpy as np
import bpy
import lib, true, photo, paint, vapour, things
from lib import *
from things import mark, MARKS
from ground import co, put_

HERE = os.path.dirname(os.path.abspath(__file__)); PICS = os.path.normpath(os.path.join(HERE, '..', 'pictures')); PLACES = {}
NEAR, FAR = 3.0, 90.0                                             # the depth that is kept, in metres


def place(id, **k):
    def w(f): PLACES[id] = dict(fn=f, id=id, **k); return f
    return w


SKY = dict(day=dict(sky='cumulus', az=118, el=34, sun=8.5, col='#ffefd6', s=1.05, turn=40, tilt=-9, zoom=1.0, gain=1.2, expo=.95), night=dict(sky='moon', az=-60, el=42, sun=.42, col='#a9c2f0', s=.55, stars=1.0, gain=1.0, expo=1.0))


class View:
    """The eye: level, so that uprights stay upright; the horizon is moved by sliding the film."""
    def __init__(s, eye=(0, 0, 2.7), ty=.22, aspect=3.0, shift=0.0, yaw=0.0): s.eye = np.array(eye, float); s.ty, s.aspect, s.shift, s.yaw = ty, aspect, shift, math.radians(yaw); s.tx = ty * aspect; s.f = np.array([math.sin(s.yaw), math.cos(s.yaw), 0]); s.r = np.array([math.cos(s.yaw), -math.sin(s.yaw), 0]); s.u = np.array([0, 0, 1.0])
    def cam(s): return lib.cam(tuple(s.eye), tuple(s.eye + s.f), 18 / s.tx, shift=(0, s.shift * s.ty / (2 * s.tx)))
    def see(s, p): d = np.asarray(p, float) - s.eye; z = d @ s.f; return (d @ s.r) / z / s.tx * .5 + .5, .5 - ((d @ s.u) / z / s.ty - s.shift) * .5, z
    def tup(s, eye=None): return s.eye if eye is None else eye, s.f + s.u * s.ty * s.shift, s.r, s.u, s.tx, s.ty


SWAY = ('tree', 'bush', 'ivy', 'grass', 'flower', 'leaf'); CLOTH = ('cloth', 'flag', 'sail'); STILL = ('pool', 'sea', 'river'); FALL = ('waterfall',); SOFT = ('tree.leaf', 'grass', 'soft')


def classes():
    for o in bpy.data.objects:
        n = o.name.lower(); o.pass_index = 5 if n.startswith(FALL) else 4 if n.startswith(STILL) else 3 if n.startswith(CLOTH) else 1 if n.startswith(SWAY) else 0


def index(p):
    import OpenEXR
    f = OpenEXR.File(p); ch = {}
    for part in f.parts: ch.update(part.channels)
    k = next((k for k in ch if 'IndexOB' in k or 'Object Index' in k), None); a = np.asarray(ch[k].pixels); return a.reshape(a.shape[:2]).astype(np.uint8)


def starfield(W, H, seed=3, n=2600, up=1.0):
    """Stars as they are: many faint, few bright, each a point; a little colour."""
    r = np.random.default_rng(seed); a = np.zeros((H, W, 3), np.float32); x, y = r.uniform(0, W - 1, n), r.uniform(0, H * up, n); m = r.pareto(1.6, n) * .05 + .03; m = np.minimum(m, 3.2); t = r.uniform(0, 1, n); c = np.stack([.80 + .35 * t, .86 + .08 * t, 1.15 - .3 * t], 1); s = W / 3840
    for i in range(n):
        q = .62 * max(1, s * 1.0) * (1 + .35 * min(2, m[i])); R = int(3 * q) + 1; x0, y0 = int(x[i]), int(y[i])
        for j in range(max(0, y0 - R), min(H, y0 + R + 1)):
            for k in range(max(0, x0 - R), min(W, x0 + R + 1)): a[j, k] += c[i] * m[i] * math.exp(-((k - x[i]) ** 2 + (j - y[i]) ** 2) / (2 * q * q))
    return a


def heavens(L, V, W, H, look):
    """The sky behind the scene, photographed; by night with its stars, and a moon if there is one."""
    c = photo.backdrop(true.hdri(L['sky'], L.get('res', '16k')), W, H, V.tup(), L.get('turn', 0), L.get('tilt', 0), L.get('zoom', 1), L.get('flip', False)) * L.get('gain', 1.0)
    if L.get('tint') is not None: c = c * np.array(L['tint'], np.float32)
    if L.get('stars'):
        lum = c @ np.array([.21, .72, .07], np.float32); k = np.clip(1.25 - lum / max(1e-4, float(np.percentile(lum, 75))) * .55, 0, 1); hz = .5 + V.shift * .5; c = c + starfield(W, H, up=min(1, hz + .02)) * (k[..., None] * L['stars'])
    if L.get('moon'):
        u, v, rad = L['moon']; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((xx - u * W), (yy - v * H)) / (rad * H); import noise as nz
        disc = np.clip((1 - d) * rad * H, 0, 1); q = nz.fbm(xx / (rad * H), yy / (rad * H), 5, 1.4, 5); face = (.92 + .30 * q) * np.sqrt(np.clip(1.15 - d * d * .25, 0, 1)); halo = np.exp(-np.maximum(d - 1, 0) * 1.6) * .10 + np.exp(-np.maximum(d - 1, 0) * .35) * .035; c = c * (1 - disc[..., None]) + (disc * face)[..., None] * np.array([2.3, 2.25, 2.05], np.float32) + halo[..., None] * np.array([.55, .7, 1.0], np.float32) * (1 - disc[..., None])
    return c.astype(np.float32)


# ---------------------------------------------------------------- where the ground is
def feel(V, start, far=46, cell=.4, tall=1.75, wide=.26, up=.62, box=None, hide=()):
    """Flood out from a starting place over everything that can be stood on: rays down for the ground, rays up for the headroom,
    rays between for what is in the way. Returns the grid for the game."""
    off = [o.name for o in list(bpy.data.objects) if o.type == 'MESH' and (o.name.lower().startswith(SOFT + tuple(hide)) or np.linalg.norm(np.array(o.matrix_world.translation)[:2] - V.eye[:2]) > 260)]
    for n in off: bpy.data.objects[n].hide_viewport = True
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); sc = bpy.context.scene; ray = lambda p, d, L: sc.ray_cast(dg, Vector(p), Vector(d), distance=L)
    hw = far * V.tx * 1.02; x0, x1, y0, y1 = box or (-hw, hw, 5, far); nx, ny = int((x1 - x0) / cell), int((y1 - y0) / cell); Z = np.full((ny, nx), np.nan, np.float32); S = np.zeros((ny, nx), bool)

    def ground(x, y, z):
        h = ray((x, y, z + up + .06), (0, 0, -1), up * 2 + .5)
        if not h[0] or h[2].z < .45: return None
        zz = h[1].z
        if abs(zz - z) > up: return None
        if ray((x, y, zz + .12), (0, 0, 1), tall - .12)[0]: return None
        for a in range(6): d = (math.cos(a * TAU / 6), math.sin(a * TAU / 6), 0); q = ray((x, y, zz + .75), d, wide); (None if not q[0] else None)
        if any(ray((x, y, zz + hh), (math.cos(a * TAU / 6), math.sin(a * TAU / 6), 0), wide)[0] for a in range(6) for hh in (.55, 1.25)): return None
        return zz
    i0, j0 = int((start[0] - x0) / cell), int((start[1] - y0) / cell); z = ground(start[0], start[1], start[2] if len(start) > 2 else 0.0); Q = []
    if z is None: print('NO FOOTING at the start', start)
    else: Z[j0, i0] = z; Q = [(i0, j0)]
    S[j0, i0] = True
    while Q:
        i, j = Q.pop(); z = Z[j, i]; x, y = x0 + (i + .5) * cell, y0 + (j + .5) * cell
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if not (0 <= a < nx and 0 <= b < ny) or S[b, a]: continue
            X, Y = x0 + (a + .5) * cell, y0 + (b + .5) * cell; u, v, d = V.see((X, Y, z))
            if not (.012 < u < .988 and v < 1.0 and d > 3): S[b, a] = True; continue
            q = ground(X, Y, float(z))
            if q is None: S[b, a] = True if ray((X, Y, z + 1.0), (0, 0, -1), 1.6)[0] else S[b, a]; continue
            if ray((x, y, max(z, q) + .5), (di, dj, 0), cell)[0]: continue
            S[b, a] = True; Z[b, a] = q; Q.append((a, b))
    # places where one would be lost to sight for long are closed; behind a column is well enough
    vis = np.zeros_like(S); eye = Vector(V.eye)
    for j, i in np.argwhere(~np.isnan(Z)):
        p = Vector((x0 + (i + .5) * cell, y0 + (j + .5) * cell, float(Z[j, i]) + 1.15)); d = p - eye; vis[j, i] = not ray(eye, d.normalized(), d.length - .3)[0]
    from scipy.ndimage import distance_transform_edt as edt, label
    dist = edt(~vis) * cell; Z[dist > 2.6] = np.nan; lab, n = label(~np.isnan(Z)); keep = lab[j0, i0] if n else 0; Z[lab != keep] = np.nan if keep else Z[lab != keep]
    for n in off: bpy.data.objects[n].hide_viewport = False
    jj = np.where(~np.isnan(Z).all(1))[0]; ii = np.where(~np.isnan(Z).all(0))[0]
    if len(jj): Z = Z[jj[0]:jj[-1] + 1, ii[0]:ii[-1] + 1]; x0 += ii[0] * cell; y0 += jj[0] * cell
    q = np.where(np.isnan(Z), -32768, np.round(np.nan_to_num(Z) * 100)).astype('<i2'); print('ground', q.shape, 'cells', int((q > -32768).sum())); return dict(x0=round(x0, 2), y0=round(y0, 2), c=cell, w=q.shape[1], h=q.shape[0], z=base64.b64encode(q.tobytes()).decode())


def drawnav(im, V, nav, marks):
    """The ground and the marks drawn over a picture, for checking."""
    from PIL import ImageDraw
    d = ImageDraw.Draw(im, 'RGBA'); W, H = im.size; q = np.frombuffer(base64.b64decode(nav['z']), '<i2').reshape(nav['h'], nav['w'])
    for j, i in np.argwhere(q > -32768):
        if (i + j) % 2: continue
        u, v, z = V.see((nav['x0'] + (i + .5) * nav['c'], nav['y0'] + (j + .5) * nav['c'], q[j, i] / 100)); r = max(1, 40 / z * W / 3840); d.ellipse([u * W - r, v * H - r * .5, u * W + r, v * H + r * .5], fill=(0, 255, 120, 150))
    for m in marks: u, v, z = V.see((m['x'], m['y'], m['z'])); d.ellipse([u * W - 5, v * H - 5, u * W + 5, v * H + 5], fill=(255, 40, 160, 255)); d.text((u * W + 6, v * H - 6), m['k'] + ' ' + str(m.get('id', '')), fill=(255, 255, 0))
    return im


# ---------------------------------------------------------------- making it
def make(id, look='day', W=3840, spp=48, crop=None, out=None, nav=True, show=False):
    t0 = time.time(); P = PLACES[id]; night = look == 'night'; lib.reset(P.get('seed', 1), night); MARKS.clear(); V = P.get('view') or View(); H = round(W / V.aspect); L = {**SKY[look], **P.get('sky', {}), **P.get(look, {})}; out = out or os.path.join(PICS, id); os.makedirs(out, exist_ok=True)
    if L.get('sky'): true.light(L['sky'], az=L['az'], el=L['el'], sun_=L['sun'], col=L['col'], s=L['s'], cap=L.get('cap', 6), tint=L.get('light'))
    V.cam(); r = P['fn'](V, night) or {}; t1 = time.time(); print('built', round(t1 - t0, 1), flush=True)
    data = dict(id=id, eye=[round(float(q), 3) for q in V.eye], ty=V.ty, aspect=V.aspect, shift=V.shift, yaw=round(V.yaw, 4), sun=[L['az'], L['el']], marks=list(MARKS))
    if nav and not night and not crop: data['nav'] = feel(V, r.get('start', (0, 16)), **r.get('feel', {})); print('felt', round(time.time() - t1, 1), flush=True)
    classes(); bpy.context.scene.view_layers[0].use_pass_object_index = True; exr = os.path.join(lib.CACHE, 'raw', f'{id}_{look}.exr'); os.makedirs(os.path.dirname(exr), exist_ok=True); lib.shoot(exr, W, H, spp, bounces=P.get('bounces', 5), crop=crop); print('shot', round(time.time() - t0, 1), flush=True)
    c, a, _ = paint.load(exr); z = paint.depth(exr); ix = index(exr); bg = heavens(L, V, W, H, look) if L.get('sky') and P.get('open', True) else np.zeros((H, W, 3), np.float32)
    if crop: x, y = round(crop[0] * W), round(crop[2] * H); bg = bg[y:y + a.shape[0], x:x + a.shape[1]]
    sky_ = 1 - a
    if P.get('sea') and not crop: S = dict(P['sea']); S.update(P.get('sea_' + look, {})); at = np.array(S.pop('at', (0, 0, 0)), float); C = vapour.Clouds(**S); c = C.over(c, a, z, V.tup(V.eye - at), bg, S.pop('spp', 3) if False else (4 if spp >= 32 else 2)); sky_ = sky_ * (1 - C.full[..., 3]); print('clouds', round(time.time() - t0, 1), flush=True)
    else: c = c + (1 - a[..., None]) * bg
    im = true.develop(c, None, L['expo'], sharp=.35); from PIL import Image
    pic = Image.fromarray((im * 255 + .5).astype(np.uint8))
    if crop: pic.save(os.path.join(out, f'{look}_crop.png')); return pic
    pic.save(os.path.join(out, f'{look}.png')); import cv2
    if not night:
        w, h = W // 2, H // 2; d = np.where(a > .5, z, 1e9)[H // h // 2::2, ::2][:h, :w]; d = np.clip(np.log(np.maximum(d, NEAR) / NEAR) / math.log(FAR / NEAR), 0, 1); q = np.round(d * 255).astype(np.uint8); sk = cv2.resize(sky_.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA); np.savez_compressed(os.path.join(lib.CACHE, 'raw', id + '_map.npz'), d=q, sky=(sk * 255).astype(np.uint8), ix=ix[::2, ::2][:h, :w]); q3 = np.stack([q, (np.round(sk * 15) * 17).astype(np.uint8), np.zeros_like(q)], -1); Image.fromarray(q3).save(os.path.join(out, 'depth.webp'), lossless=True, method=6)
        m = [cv2.resize(cv2.GaussianBlur((v).astype(np.float32), (0, 0), 1.6), (w // 2, h // 2), interpolation=cv2.INTER_AREA) for v in ((ix == 1) * .55 + (ix == 3) * 1.0, ix == 4, ix == 5)]; Image.fromarray((np.clip(np.stack(m, -1), 0, 1) * 255).astype(np.uint8)).save(os.path.join(out, 'move.webp'), quality=72, method=6); json.dump(data, open(os.path.join(out, 'place.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
    if show and 'nav' in data: drawnav(pic.copy(), V, data['nav'], data['marks']).save(os.path.join(out, 'check.png'))
    print('done', id, look, round(time.time() - t0, 1), flush=True); return pic


if __name__ == '__main__':
    import importlib
    A = [a for a in sys.argv[1:] if '=' not in a]; K = dict(a.split('=') for a in sys.argv[1:] if '=' in a); mods = K.get('mod', 'olympus').split(',')
    import place as me                                              # (one module, whether it is run or imported)
    for m in mods: importlib.import_module(m)
    me.make(A[0], A[1] if len(A) > 1 else 'day', int(A[2]) if len(A) > 2 else 3840, int(A[3]) if len(A) > 3 else 48, tuple(float(q) for q in K['crop'].split(',')) if 'crop' in K else None, K.get('out'), K.get('nav', '1') == '1', 'show' in K)
