import bpy, numpy as np
fig = bpy.data.objects['still_figure']; X = np.array([fig.matrix_world @ v.co for v in fig.data.vertices]); low = X[X[:, 2] < 0.16]; out = []
for side, sgn in (('L', 1), ('R', -1)):
    s_ = low[(low[:, 0] * sgn) > 0]
    heel = s_[s_[:, 1] > np.percentile(s_[:, 1], 80)]; toe = s_[s_[:, 1] < np.percentile(s_[:, 1], 20)]
    out.append('%s low %3.0f heel %3.0f toe %3.0f' % (side, 1000 * s_[:, 2].min(), 1000 * heel[:, 2].min(), 1000 * toe[:, 2].min()))
print('FEETSTILL ' + ' | '.join(out))
