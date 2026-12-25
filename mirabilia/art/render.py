"""Mirabilia: make a place's pictures.   python render.py SCENE [day|night|both] [--quick] [--sky] [--paint] [--out DIR]
--quick is a half-size look; --sky paints only the sky; --paint finishes again from the renders already made."""
import sys, os, time, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib, paint
from places import PLACES

def run(name, look, quick=False, only=None, out=None, repaint=False, pic=True):
    P = PLACES[name]; night = look == 'night'; w, h = (800, 450) if quick else (1600, 900); raw = os.path.join(lib.CACHE, 'raw'); os.makedirs(raw, exist_ok=True); os.makedirs(out, exist_ok=True)
    t = time.time(); tag = f'{name}_{look}'; done = []; f = dict(P.get('finish', {})); f.update(P.get(look, {})); sk = P.get('sky', {}).get(look)
    if sk and only in (None, 'sky'):
        k = dict(sk); paint.paint_sky(f'{out}/{tag}_sky.webp', w=w, h=h, **k)
    if only == 'sky': return print(tag, 'sky', round(time.time() - t, 1))
    layers = ['main', 'fore'] if P.get('fore', True) else ['main']
    for l in layers:
        exr = f'{raw}/{tag}_{l}{"_q" if quick else ""}.exr'
        if not (repaint and os.path.exists(exr)):
            lib.reset(zlib.crc32(name.encode()) % 9999, night); P['make'](night)
            if l == 'fore' and not lib.FORE: break
            s = 1 if l == 'main' else 2; lib.shoot(exr, w // s, h // s, (P.get('spp', 16) if not quick else 8), only=l)
        k = dict(f); k.pop('fore', None)
        if l == 'fore': k.update(brush=0, glow=0, ray=None, ink=0, mist=None); k.update(P.get('forefinish', {}))
        elif quick:
            if k.get('brush'): k['brush'] = max(2, k['brush'] / 2)
            k['glowsize'] = k.get('glowsize', 16) / 2
        paint.finish(exr, f'{out}/{tag}{"" if l == "main" else "_fore"}.webp', **k); done.append(l)
    if pic:
        sky = f'{out}/{tag}_sky.webp'
        if not os.path.exists(sky): paint.paint_sky(sky, [(0, '#888888'), (1, '#444444')], w=w, h=h)
        paint.over(sky, f'{out}/{tag}.webp', f'{out}/{tag}_look.png', f'{out}/{tag}_fore.webp')
    print('DONE', tag, done, round(time.time() - t, 1), 's', flush=True)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; fl = {x for x in sys.argv[1:] if x.startswith('--')}
    out = os.environ.get('MIRABILIA_OUT') or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pictures')
    for look in (['day', 'night'] if len(a) < 2 or a[1] == 'both' else [a[1]]):
        for n in a[0].split(','): run(n, look, '--quick' in fl, 'sky' if '--sky' in fl else None, out, '--paint' in fl, '--nolook' not in fl)
