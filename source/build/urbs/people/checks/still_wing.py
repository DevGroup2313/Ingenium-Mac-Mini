# still_wing.py: does the cloak stand out from the shoulders like wings? From the front: how far it reaches beyond the arms at each
# height below the shoulder, and how level its cloth lies out at the sides (the share of its side points whose surface faces up)
import bpy, numpy as np
c = bpy.data.objects['still_cloak']; fig = bpy.data.objects['still_figure']
X = np.array([c.matrix_world @ v.co for v in c.data.vertices]); Fb = np.array([fig.matrix_world @ v.co for v in fig.data.vertices])
T = np.array([p.vertices[:3] for p in c.data.polygons])
fn = np.cross(X[T[:, 1]] - X[T[:, 0]], X[T[:, 2]] - X[T[:, 0]]); N = np.zeros_like(X)
for k in range(3):
    np.add.at(N, T[:, k], fn)
N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
import sys
cx = float(np.median(Fb[Fb[:, 2] > 1.2][:, 0])); zt = float(X[:, 2].max())
row = []; mb = (Fb[:, 2] > 1.00) & (Fb[:, 2] < 1.45); out_b = float(np.abs(Fb[mb, 0] - cx).max())
a_ = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
print('WINGREF cx %.4f out_b %.4f' % (cx, out_b))
if len(a_) >= 2:        # the figure in the still has the skin under the clothes taken away: measure from a fixed middle and width
    cx, out_b = float(a_[0]), float(a_[1])
for lo in (0.05, 0.12, 0.20, 0.28, 0.36):
    zc = zt - lo; m = np.abs(X[:, 2] - zc) < 0.03
    if m.sum() < 5:
        continue
    out_c = float(np.abs(X[m, 0] - cx).max())
    row.append('%.2f m below its top: %+.1f cm' % (lo, (out_c - out_b) * 100))
row.insert(0, 'beyond the widest of the shoulders and arms (%.2f m from the middle)' % out_b)
side = np.abs(X[:, 0] - cx) > 0.17
lev = float((np.abs(N[side, 2]) > 0.7).mean() * 100) if side.any() else 0.0
print('WING', '; '.join(row), '| its side points lying level (surface within 45 deg of flat): %.0f %%' % lev)
