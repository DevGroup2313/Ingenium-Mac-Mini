"""compose.py LANDS_IN SPEC.json PLATES_DIR LANDS_OUT : the valley's two great arcades with the galleries rendered behind their own columns
(gallery_plate.py), set into the valley's pictures only inside the arches' openings; everything else is left exactly as it was.
- By Day: each plate toned as the valley's pictures are (hable(x * 2.6) / hable(11.2), then to the power 1 / 2.2), its gain per colour fitted so
  its sunlit front stone matches the picture's own sunlit stone above the arches.
- By Night: the moonlit plate the same way against the picture's moonlit stone; the lamps' own plate added to the lights (the lanterns, the lit
  lancets and their warm light on the dressed stone), scaled to the city's own lamps; the old lamps at the columns' feet, which lit bare
  rock, taken away with the rest of the light inside the arcades' lower storey.
- The lake's small pictures follow."""
import json, os, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
IN, SPEC, PL, OUT = sys.argv[1:5]
SS = int(os.environ.get('SS', '3'))
spec = json.load(open(SPEC))
W, H = spec['size']
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(IN):
    shutil.copyfile(os.path.join(IN, f), os.path.join(OUT, f))
load = lambda n: np.asarray(Image.open(os.path.join(IN, n)).convert('RGB')).astype(np.float32) / 255.0


def save(n, a, q=92):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, n), quality=q, subsampling=0)


def hable(x):
    A, B, C, D, E, F = 0.15, 0.50, 0.10, 0.20, 0.02, 0.30
    return ((x * (A * x + C * B) + D * E) / (x * (A * x + B) + D * F)) - E / F


def tone(lin, g):
    return np.clip(hable(np.maximum(lin * g, 0) * 2.6) / hable(11.2), 0, 1) ** (1 / 2.2)


def untone(v):
    """the linear value whose tone is v (by bisection, per element)"""
    lo, hi = np.zeros_like(v), np.full_like(v, 60.0)
    for _ in range(40):
        mid = (lo + hi) / 2
        t = tone(mid, 1.0)
        lo = np.where(t < v, mid, lo)
        hi = np.where(t < v, hi, mid)
    return (lo + hi) / 2


def down(a):
    h, w = a.shape[0] // SS, a.shape[1] // SS
    return a[:h * SS, :w * SS].reshape(h, SS, w, SS, -1).mean((1, 3))


day, night, lights = load('vale_day_land.jpg'), load('vale_land.jpg'), load('vale_lights.jpg')
opening = np.zeros((H, W), np.float32)
lower = np.zeros((H, W), np.float32)
report = []
addl = np.zeros((H, W, 3), np.float32)
for k, A in enumerate(spec['arcades']):
    x0, x1 = A['x']; top, yb, ys0, yap0 = A['top'], A['base'], A['ys'], A['yap']
    R0, R1 = top - 10, yb + 10
    # the openings, as spec.py measured them (drawn half a point inside the stone, so the picture's own edges stay)
    for xl, xr, off in A['bays']:
        a_ = (xr - xl) / 2.0; h_ = max(ys0 - yap0, 2.0); Rr = (h_ * h_ + a_ * a_) / (2 * a_)
        for x in range(xl, xr):
            u = abs(x + 0.5 - (xl + xr) / 2.0)
            cy = ys0 - np.sqrt(max(Rr * Rr - (u + Rr - a_) ** 2, 0.0)) + off
            opening[int(np.ceil(cy + 0.5)):yb, x] = 1.0
    lower[int(ys0 - 6):yb + 72, x0 - 6:x1 + 6] = 1.0       # the lower storey and the rock below it, where the old lamps' light fell
    plates = {}
    for mode in ('day_sun', 'day_sky', 'moon_sun', 'moon_sky', 'lamps'):
        p = os.path.join(PL, 'a%d_%s.npy' % (k, mode))
        plates[mode] = down(np.load(p)) if os.path.exists(p) else None
    hh, ww = R1 - R0, x1 - x0
    # the picture's sunlit (moonlit) stone just above the arches, and the plate's front there: the gains
    ref = slice(top + 2, int(yap0) - 3)
    for mode, pic in (('day', day), ('moon', night)):
        Ps, Pk = plates[mode + '_sun'], plates[mode + '_sky']
        if Ps is None or Pk is None:
            continue
        Ps, Pk = Ps[:hh, :ww], Pk[:hh, :ww]
        band = pic[ref, x0:x1].reshape(-1, 3)
        bl = band.mean(1); keep = bl > np.percentile(bl, 40)       # its lit stone, not the shadows of the balusters
        target = untone(np.clip(np.median(band[keep], 0), 0.02, 0.98))
        ms, mk_ = Ps[ref.start - R0:ref.stop - R0].reshape(-1, 3), Pk[ref.start - R0:ref.stop - R0].reshape(-1, 3)
        tl = (ms + mk_).mean(1); sel = tl > np.percentile(tl, 40)
        S_, K_ = np.median(ms[sel], 0), np.median(mk_[sel], 0)
        # the sun's gain per colour, the sky's one gain for all three (its own colour kept): sun * g + sky * s = the picture's stone
        s_ = float(np.mean(target / np.maximum(S_ + K_, 1e-5)))
        for _ in range(6):
            g = np.maximum(target - K_ * s_, 1e-5) / np.maximum(S_, 1e-5)
            s_ = float(np.mean(g))
        T = tone(Ps * g + Pk * s_, 1.0)
        o = opening[R0:R1, x0:x1][..., None]
        pic[R0:R1, x0:x1] = pic[R0:R1, x0:x1] * (1 - o) + T * o
        report.append('arcade %d %s: the sun\'s gains %s, the sky\'s %.3f' % (k, mode, np.round(g, 3), s_))
    L_ = plates['lamps']
    if L_ is not None:
        L_ = L_[:hh, :ww]
        # the old lamps in the lower storey (they lit bare rock) taken away; the lit windows added in the colour of the city's own lit
        # windows (the lights' picture: their median (0.42, 0.31, 0.19), their brightest (0.57, 0.43, 0.26)), each pane its own strength
        Lm = L_ @ np.array([0.3, 0.59, 0.11], np.float32)
        litpx = Lm[opening[R0:R1, x0:x1] > 0.5]
        ref = max(np.percentile(litpx[litpx > litpx.max() * 0.05], 75), 1e-5) if (litpx > 0).any() else 1.0
        C = np.array([0.50, 0.37, 0.22], np.float32)
        new = C * np.clip(Lm / ref, 0, 1.25)[..., None] ** 0.7
        addl[R0:R1, x0:x1] += new * opening[R0:R1, x0:x1][..., None]
        report.append('arcade %d lamps: the lit windows in the city\'s own window colour' % k)
# the old lamps' light taken away from the lower storeys and the rock below them, its edges soft (the rock beside keeps its own), the lit
# windows added
lowf = np.clip(ndi.gaussian_filter(lower, 5.0) * 1.6, 0, 1)
lowf = np.maximum(lowf, ndi.binary_erosion(lower > 0.5, iterations=8).astype(np.float32))
lights = lights * (1 - lowf[..., None]) + addl
save('vale_day_land.jpg', day); save('vale_land.jpg', night); save('vale_lights.jpg', lights)
for name, pic in (('vale_still.jpg', night), ('vale_day_still.jpg', day)):
    s = np.asarray(Image.open(os.path.join(IN, name)).convert('RGB')).astype(np.float32) / 255.0
    if s.shape[:2] != (H, W):
        small = np.asarray(Image.fromarray((np.clip(pic, 0, 1) * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.LANCZOS)).astype(np.float32) / 255.0
        oo = np.asarray(Image.fromarray((np.clip(ndi.maximum_filter(opening, 3), 0, 1) * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.BILINEAR)).astype(np.float32)[..., None] / 255.0
        s = s * (1 - oo) + small * oo
    else:
        s = pic
    save(name, s, 90)
meta = json.load(open(os.path.join(IN, 'vale.json')))
meta['galleries'] = '1 January 2027: the two great arcades open on galleries built and lit in 3D behind their own columns (gallery_plate.py, compose.py)'
json.dump(meta, open(os.path.join(OUT, 'vale.json'), 'w'), separators=(',', ':'))
print('\n'.join(report)); print('compose.py: %d points of the openings filled' % int((opening > 0.5).sum()))
