"""variants_compose.py VARIANT NIGHT_DIR DAY_DIR NOW_LANDS SPEC OUT_LANDS : one version of the two great arcades (arch_variants.py), rendered in the
valley's own scene, exported as the released valley was (land_export.py, its own settings from vale.json's "made"), and set into the valley as it
is in the apps now, only where the version differs: inside the tall arches' openings (the land by Night and by Day), and the lamps' light in the
lower storeys and on the rock below them. The export is matched to the picture in the apps on what both show alike round the openings (the
columns, the arches, the galleries over them), colour by colour, so the valley's later finishing (its houses made old and quiet) carries over.

  VARIANT rock: the land by Night and by Day is kept exactly as in the apps (the same scene); only the lamps' light under the arches changes."""
import json, os, shutil, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

VAR, ND, DD, NOW, SPEC, OUT = sys.argv[1:7]
BL = '/home/user/Carpe-Diem-Gift/source/quiet_screen_v3/blender'
spec = json.load(open(SPEC))
W, H = spec['size']
meta_now = json.load(open(os.path.join(NOW, 'vale.json')))
TMP = OUT.rstrip('/') + '_export'
os.makedirs(TMP, exist_ok=True)
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(NOW):
    shutil.copyfile(os.path.join(NOW, f), os.path.join(OUT, f))


def full_channels(d, out_dir):
    """the windows laid into an empty whole band (4096 x 1024), for the exporter"""
    import glob
    wins = sorted(glob.glob(os.path.join(d, '*', 'at.json')))
    first = np.load(os.path.join(os.path.dirname(wins[0]), 'channels.npz'))
    ch = {k: np.zeros((1024, 4096), np.float32) for k in first.files}
    for f in wins:
        at = json.load(open(f))
        w = np.load(os.path.join(os.path.dirname(f), 'channels.npz'))
        c0, r0 = at['cols'][0], at['rows'][0]
        h, n = w['A'].shape
        for k in w.files:
            ch[k][r0:r0 + h, c0:c0 + n] = w[k].astype(np.float32)
    os.makedirs(out_dir, exist_ok=True)
    np.savez(os.path.join(out_dir, 'channels.npz'), **ch)
    if os.path.exists(os.path.join(d, 'info.json')):
        shutil.copyfile(os.path.join(d, 'info.json'), os.path.join(out_dir, 'info.json'))
    return os.path.join(out_dir, 'channels.npz')


def export(d, day):
    src = full_channels(d, os.path.join(TMP, 'day' if day else 'night'))
    made = json.load(open(os.path.join(NOW, 'vale_day.json' if day else 'vale.json')))['made']
    opts = ['%s=%s' % (k, v) for k, v in made.items()]
    dest = os.path.join(TMP, 'day' if day else 'night', 'vale')
    r = subprocess.run([sys.executable, os.path.join(BL, 'land_export.py'), src, dest] + opts, capture_output=True, text=True, cwd=BL)
    if r.returncode:
        sys.exit('land_export.py failed: ' + r.stderr[-800:])
    return dest


load = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(np.float32) / 255.0


def save(n, a, q=92):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, n), quality=q, subsampling=0)


# the openings and the lower storeys (as compose.py measures them)
opening = np.zeros((H, W), np.float32)
lower = np.zeros((H, W), np.float32)
region = np.zeros((H, W), bool)
for A in spec['arcades']:
    x0, x1 = A['x']; top, yb, ys0, yap0 = A['top'], A['base'], A['ys'], A['yap']
    for xl, xr, off in A['bays']:
        a_ = (xr - xl) / 2.0; h_ = max(ys0 - yap0, 2.0); Rr = (h_ * h_ + a_ * a_) / (2 * a_)
        for x in range(xl, xr):
            u = abs(x + 0.5 - (xl + xr) / 2.0)
            cy = ys0 - np.sqrt(max(Rr * Rr - (u + Rr - a_) ** 2, 0.0)) + off
            opening[int(np.ceil(cy + 0.5)):yb, x] = 1.0
    lower[int(ys0 - 6):min(H, yb + 72), x0 - 6:x1 + 6] = 1.0
    region[max(0, top - 40):min(H, yb + 80), x0 - 30:x1 + 30] = True


def lut_fit(src, dst, keep):
    """per colour, the curve that takes the export to the picture in the apps, from what both show alike (median of the picture's values for each
    level of the export's, smoothed, never falling)"""
    out = np.empty_like(src)
    for c in range(3):
        s, d = (src[..., c][keep] * 255).astype(int), dst[..., c][keep]
        lut = np.full(256, np.nan)
        for v in range(256):
            sel = d[s == v]
            if sel.size >= 6:
                lut[v] = np.median(sel)
        ok = ~np.isnan(lut)
        lut = np.interp(np.arange(256), np.arange(256)[ok], lut[ok]) if ok.sum() > 8 else np.arange(256) / 255.0
        lut = ndi.uniform_filter1d(lut, 9, mode='nearest')
        lut = np.maximum.accumulate(lut)
        out[..., c] = lut[np.clip((src[..., c] * 255).astype(int), 0, 255)]
    return out


report = []
nd = export(ND, False)
night_now, day_now, lights_now = load(os.path.join(NOW, 'vale_land.jpg')), load(os.path.join(NOW, 'vale_day_land.jpg')), load(os.path.join(NOW, 'vale_lights.jpg'))
night_new, lights_new = load(nd + '_land.jpg'), load(nd + '_lights.jpg')
# what both show alike: round the openings, in the arcades' regions, away from the lower storeys' lamps, where the new render has land
alike = region & (opening < 0.01) & (ndi.maximum_filter(lower, 9) < 0.5) & (night_new.max(2) > 0.01)
night = night_now.copy()
if VAR != 'rock':
    fit_n = lut_fit(night_new, night_now, alike)
    o = opening[..., None]
    night = night_now * (1 - o) + fit_n * o
    report.append('night: matched on %d points; its difference there after matching %.3f' % (int(alike.sum()), float(np.abs(fit_n - night_now)[alike].mean())))
# the lights: the new render's in the lower storeys and on the rock below (no lamp under the arches; the new room's lamps and lit lancets), its
# strength matched to the picture's own on the lights both show alike (the galleries' upper rooms)
ln_alike = region & (lower < 0.5) & (lights_now.max(2) > 0.08) & (lights_new.max(2) > 0.02)
g = float(np.median(lights_now.max(2)[ln_alike] / np.maximum(lights_new.max(2)[ln_alike], 1e-4))) if ln_alike.sum() > 50 else 1.0
g = float(np.clip(g, 0.3, 3.0))
lowf = np.clip(ndi.gaussian_filter(lower, 5.0) * 1.6, 0, 1)
lowf = np.maximum(lowf, ndi.binary_erosion(lower > 0.5, iterations=8).astype(np.float32))[..., None]
lights = lights_now * (1 - lowf) + np.clip(lights_new * g, 0, 1) * lowf
report.append('lights: the new render\'s under the arches, at %.2f of its strength (matched on %d points)' % (g, int(ln_alike.sum())))
day = day_now.copy()
if VAR != 'rock' and os.path.isdir(DD):
    dd = export(DD, True)
    day_new = load(dd + '_day_land.jpg')
    alike_d = region & (opening < 0.01) & (day_new.max(2) > 0.01)
    fit_d = lut_fit(day_new, day_now, alike_d)
    o = opening[..., None]
    day = day_now * (1 - o) + fit_d * o
    report.append('day: matched on %d points; its difference there after matching %.3f' % (int(alike_d.sum()), float(np.abs(fit_d - day_now)[alike_d].mean())))
save('vale_land.jpg', night); save('vale_lights.jpg', lights); save('vale_day_land.jpg', day)
for name, pic in (('vale_still.jpg', night), ('vale_day_still.jpg', day)):
    s = load(os.path.join(NOW, name))
    small = np.asarray(Image.fromarray((np.clip(pic, 0, 1) * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.LANCZOS)).astype(np.float32) / 255.0
    oo = np.asarray(Image.fromarray((np.clip(ndi.maximum_filter(opening, 3), 0, 1) * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.BILINEAR)).astype(np.float32)[..., None] / 255.0
    save(name, s * (1 - oo) + small * oo, 90)
meta_now['arches'] = '1 January 2027: the two great arcades, version %s, rendered in the valley\'s own scene (arch_variants.py, variants_compose.py)' % VAR
json.dump(meta_now, open(os.path.join(OUT, 'vale.json'), 'w'), separators=(',', ':'))
print('variants_compose.py %s: %s' % (VAR, '; '.join(report)))
