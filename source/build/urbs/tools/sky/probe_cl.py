import json, math, sys, numpy as np
K = sys.argv[1]
sj = json.load(open(K + '/sun.json'))
a = np.load(K + '/a.npy', mmap_mode='r')[::4, ::4].astype(np.float32); C = np.load(K + '/C.npy', mmap_mode='r')[::4, ::4].astype(np.float32)
H, W = a.shape
el = 90 - (np.arange(H) + 0.5) / H * 90; az = (np.arange(W) + 0.5) / W * 360
E, A = np.meshgrid(np.radians(el), np.radians(az), indexing='ij')
v = np.stack([np.sin(A) * np.cos(E), np.sin(E), -np.cos(A) * np.cos(E)], -1)
az0, el0 = map(math.radians, (sj['sun_az_picture'], sj['sun_el']))
s = np.array([math.sin(az0) * math.cos(el0), math.sin(el0), -math.cos(az0) * math.cos(el0)])
g = np.degrees(np.arccos(np.clip(v @ s, -1, 1)))
L = C @ np.array([0.2126, 0.7152, 0.0722])
for lo, hi in [(2, 5), (5, 10), (10, 20), (20, 40), (40, 70), (70, 100), (100, 180)]:
    m = (g >= lo) & (g < hi) & (a > 0.6)
    if m.sum() < 10: print(lo, hi, 'few'); continue
    q = np.percentile(L[m] / a[m], [10, 50, 90, 99])
    print('%3d-%3d deg, solid cloud (a>0.6) n=%6d: C/a lum p10 %.2f p50 %.2f p90 %.2f p99 %.2f' % (lo, hi, m.sum(), *q))
