"""sides_fix.py LANDS_IN SIDES_DIR LANDS_OUT : the elven valley's four side falls fixed where they are (1 January 2027).

The owner's words: of the side falls, "Only the middle waterfalls look proper, the other ones look bare, plain and scarce but also really fake";
when they were left out of a preview, "why did you remove all of the waterfalls? I wanted them FIXED, not removed"; and "fix and refine the way
it is currently in the apps". Each side fall stays where it is, and is made as the middle pair is:
  - the same filmed water as the middle pair (Yosemite's Upper Fall; the middle pair's own frames, its flow, its colours by Day and by Night),
    a little broader than before, so it is full, not a thin ribbon;
  - it starts at the cliff's rim (the one that began half way down bare rock now begins at the rim over it);
  - it runs down until the roofs, towers and trees before the rock hide its foot (found from the valley's own scene: what stands nearer than
    the rock, in a render of these four places, SIDES_DIR, by arch_variants.py rock with LAND_WINDOWS), and goes on behind them; none fades out
    in mid air any more;
  - the rock it runs over is darker, as wet rock is, by Day and by Night.
The middle pair and everything else are left as they are."""
import glob, json, os, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

IN, SD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(IN):
    shutil.copyfile(os.path.join(IN, f), os.path.join(OUT, f))
meta = json.load(open(os.path.join(IN, 'vale.json')))
W, H = meta['size']
az0, pxd = meta['az'][0], W / (meta['az'][1] - meta['az'][0])
el0, pyd = meta['el'][0], H / (meta['el'][0] - meta['el'][1])
load = lambda n: np.asarray(Image.open(os.path.join(IN, n)).convert('RGB')).astype(np.float32) / 255.0


def save(n, a, q=92):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, n), quality=q, subsampling=0)


mk = np.asarray(Image.open(os.path.join(IN, 'vale_mask.png')).convert('RGB')).astype(np.float32) / 255.0
night, day = load('vale_land.jpg'), load('vale_day_land.jpg')
land_r = mk[..., 0]
# the scene's distances round the four falls (km), laid where they stand in the band (the render's band: az -45..45, el -0.75..21.75)
DIST = np.full((H, W), np.nan, np.float32)
for f in sorted(glob.glob(os.path.join(SD, '*', 'at.json'))):
    at = json.load(open(f))
    ch = np.load(os.path.join(os.path.dirname(f), 'channels.npz'))
    d = ch['D'].astype(np.float32)
    d = np.where(d >= 50.0, np.nan, d)                 # (the sky: no distance)
    c0, r0 = at['cols'][0], at['rows'][0]
    rpx = 4096 / 90.0
    # render point (c, r) -> band point: x = c - (45 + az0) * rpx, y = r - (21.75 - el0) * rpx (both bands 45.5 points a degree)
    bx0, by0 = int(round(c0 - (45.0 + az0) * rpx)), int(round(r0 - (21.75 - el0) * rpx))
    h, w = d.shape
    ys, xs = slice(max(0, by0), min(H, by0 + h)), slice(max(0, bx0), min(W, bx0 + w))
    DIST[ys, xs] = d[ys.start - by0:ys.stop - by0, xs.start - bx0:xs.stop - bx0]
cuts = meta['cuts']
mid = cuts[1]                                          # the middle pair's brighter fall: its film, flow and colours
T = mid['t']
sheet = Image.open(os.path.join(IN, 'vale_falls.webp')).convert('L')
x0t, y0t, tw, th, per = T
acc = np.zeros((th, tw), np.float32)
for k in range(0, mid['n'], 6):
    acc += (np.asarray(sheet.crop((x0t + (k % per) * tw, y0t + (k // per) * th, x0t + (k % per) * tw + tw, y0t + (k // per) * th + th))).astype(np.float32) / 255.0) ** 2
acc /= len(range(0, mid['n'], 6))
prof = acc.mean(0)                                     # how much water across the tile, on the whole (for the wet rock)
# each side fall: (cut index, how much broader, start at the rim?)
# (keep: it already ends where a roof or trees stand before it, so its foot stays where it is; the others faded out in mid air and now run on
# down until something standing well before the rock, 20 m nearer at least, a roof, a tower or trees, hides them)
PLAN = {2: dict(wide=1.15, rim=True, keep=True), 3: dict(wide=1.40, rim=False, keep=True), 4: dict(wide=1.15, rim=False, keep=False), 5: dict(wide=1.40, rim=False, keep=False)}
inf = np.zeros((H, W), np.float32)                     # what stands before the rock (the falls go behind it)
wet = np.zeros((H, W), np.float32)
report = []
for ci, pl in PLAN.items():
    c = cuts[ci]
    az, el, w, h = c['r']
    xc = (az + w / 2.0 - az0) * pxd
    wn = w * pl['wide']
    x0, x1 = int(round(xc - wn / 2.0 * pxd)), int(round(xc + wn / 2.0 * pxd))
    y0 = int(round((el0 - el) * pyd))
    if pl['rim']:
        col = land_r[:, max(0, int(xc) - 3):int(xc) + 4].mean(1)
        y0 = int(next(y for y in range(H) if col[y] > 0.5)) - 4
    # the rock's distance along the fall (its farthest surface across a strip three times its width, row by row), and what stands nearer
    xs0, xs1 = max(0, x0 - (x1 - x0)), min(W, x1 + (x1 - x0))
    rock = np.nanpercentile(DIST[:, xs0:xs1], 85, axis=1)
    near = (DIST[:, x0:x1] < (rock[:, None] - np.maximum(0.020, rock[:, None] * 0.06))) & (land_r[:, x0:x1] > 0.5)
    cover = near.mean(1)
    y_old = int(round((el0 - el + h) * pyd))
    if pl['keep']:
        y_hide, y1, fade = y_old - 30, y_old, float(c.get('fade', 0.0))
    else:
        y_hide = next((y for y in range(y_old - 30, H - 3) if cover[y] > 0.55 and cover[y + 1] > 0.55 and cover[y + 2] > 0.55), None)
        y1 = min(H - 1, (y_hide + 30) if y_hide is not None else y_old + 60)
        fade = 0.0 if y_hide is not None else 0.30
    rows_in = np.zeros((H, 1), np.float32); rows_in[max(0, (y_hide if y_hide is not None else y1) - 6):y1 + 40] = 1.0     # (only where its foot goes behind)
    inf[:, x0 - 2:x1 + 2] = np.maximum(inf[:, x0 - 2:x1 + 2], rows_in * ((DIST[:, x0 - 2:x1 + 2] < (rock[:, None] - np.maximum(0.020, rock[:, None] * 0.06))) & (land_r[:, x0 - 2:x1 + 2] > 0.5)).astype(np.float32))
    # the rock it runs over, wet: as broad as its water, softened; not over what stands before it
    wcol = np.interp(np.linspace(0, tw - 1, x1 - x0), np.arange(tw), prof)
    wcol = np.clip(wcol / max(wcol.max(), 1e-4), 0, 1) ** 0.7
    rows = np.zeros(H, np.float32); rows[y0:y1] = 1.0
    rows = ndi.gaussian_filter1d(rows, 6.0)
    wet[:, x0:x1] = np.maximum(wet[:, x0:x1], rows[:, None] * wcol[None, :])
    new = dict(c)
    new.update(r=[round(az0 + x0 / pxd, 3), round(el0 - y0 / pyd, 3), round((x1 - x0) / pxd, 3), round((y1 - y0) / pyd, 3)], t=list(T), n=mid['n'],
               fps=int(mid['fps'] + (ci % 3) * 2), v=list(mid['v']), day=mid['day'], night=mid['night'])
    if fade:
        new['fade'] = fade
    else:
        new.pop('fade', None)
    cuts[ci] = new
    report.append('fall %d: x %d..%d, y %d..%d (was %d..%d; %s)' % (ci, x0, x1, y0, y1, int(round((el0 - el) * pyd)), y_old, 'keeps its foot' if pl['keep'] else ('hidden from row %d' % y_hide if y_hide is not None else 'fades at its foot')))
inf = ndi.gaussian_filter(inf, 0.6)
mk[..., 2] = np.maximum(mk[..., 2], np.clip(inf * 1.2, 0, 1))
wet = ndi.gaussian_filter(wet, 1.2) * (1.0 - np.clip(inf, 0, 1)) * (land_r > 0.5)
day = day * (1.0 - 0.24 * wet[..., None])
night = night * (1.0 - 0.15 * wet[..., None])
save('vale_day_land.jpg', day); save('vale_land.jpg', night)
Image.fromarray((np.clip(mk, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, 'vale_mask.png'))
for name, pic in (('vale_still.jpg', night), ('vale_day_still.jpg', day)):
    s = np.asarray(Image.open(os.path.join(IN, name)).convert('RGB')).astype(np.float32) / 255.0
    small = np.asarray(Image.fromarray((np.clip(pic, 0, 1) * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.LANCZOS)).astype(np.float32) / 255.0
    ww = np.asarray(Image.fromarray((np.clip(ndi.maximum_filter(wet, 5), 0, 1) * 255).astype(np.uint8)).resize((s.shape[1], s.shape[0]), Image.BILINEAR)).astype(np.float32)[..., None] / 255.0
    save(name, s * (1 - ww) + small * ww, 90)
meta['cuts'] = cuts
meta['side_falls'] = '1 January 2027: the four side falls fixed where they are: the middle pair\'s water, broader, from the rim, down behind what stands before them, the rock they run over wet (sides_fix.py)'
json.dump(meta, open(os.path.join(OUT, 'vale.json'), 'w'), separators=(',', ':'))
print('sides_fix.py: ' + '; '.join(report))
