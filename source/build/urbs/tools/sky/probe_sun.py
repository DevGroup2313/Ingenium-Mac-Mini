import json, math, sys, numpy as np
K = sys.argv[1]
sj = json.load(open(K + '/sun.json'))
a = np.load(K + '/a.npy', mmap_mode='r'); C = np.load(K + '/C.npy', mmap_mode='r')
H, W = a.shape
az0, el0 = sj['sun_az_picture'], sj['sun_el']
# window round the sun
y0 = int((1 - (el0 + 6) / 90) * H); y1 = int((1 - (el0 - 6) / 90) * H)
x0 = int((az0 - 9) / 360 * W); x1 = int((az0 + 9) / 360 * W)
aw = np.asarray(a[y0:y1, x0:x1], np.float32); Cw = np.asarray(C[y0:y1, x0:x1], np.float32)
el = 90 - (np.arange(y0, y1) + 0.5) / H * 90; az = (np.arange(x0, x1) + 0.5) / W * 360
E, A = np.meshgrid(np.radians(el), np.radians(az), indexing='ij')
v = np.stack([np.sin(A) * np.cos(E), np.sin(E), -np.cos(A) * np.cos(E)], -1)
s = np.array([math.sin(math.radians(az0)) * math.cos(math.radians(el0)), math.sin(math.radians(el0)), -math.cos(math.radians(az0)) * math.cos(math.radians(el0))])
g = np.degrees(np.arccos(np.clip(v @ s, -1, 1)))
L = Cw @ np.array([0.2126, 0.7152, 0.0722])
for r0, r1 in [(0, .3), (.3, .6), (.6, 1), (1, 1.5), (1.5, 2), (2, 3), (3, 4), (4, 6)]:
    m = (g >= r0) & (g < r1)
    print('%.1f-%.1f deg: a mean %.3f min %.3f max %.3f | C lum mean %.2f max %.2f | n %d' % (r0, r1, aw[m].mean(), aw[m].min(), aw[m].max(), L[m].mean(), L[m].max(), m.sum()))
# sectors at 1-3 deg: where is the cloud
ax1 = np.cross(s, [0, 1, 0]); ax1 /= np.linalg.norm(ax1); ax2 = np.cross(s, ax1)
ang = np.degrees(np.arctan2(v @ ax2, v @ ax1))
m = (g > 1.0) & (g < 3.0)
for k in range(12):
    mm = m & (ang >= -180 + k * 30) & (ang < -150 + k * 30)
    print('sector %4d: a %.2f, C %.2f' % (-180 + k * 30, aw[mm].mean(), L[mm].mean()))
pr = np.load(K + '/sun_profile.npy'); gl = np.load(K + '/glare.npy')
print(pr.shape, gl.shape, 'profile at 0,0.6,1,2,4,6,8,12,13.9:', [np.round(pr[int(x / 0.1)], 2).tolist() for x in (0, .6, 1, 2, 4, 6, 8, 12, 13.9)])
