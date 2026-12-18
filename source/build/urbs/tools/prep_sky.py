"""The header's Day sky for the live city: the picture baked by calib/sky_bake.py (Blender's single-scattering sky, babylon7's strength
0.30, dust 2.2, the sun at 116 / 31, no disc) written as one RGBE picture laid out as three.js reads an equirectangular one (row 0 at
the bottom), sky_day.rgbe, 1024 x 512: over the horizon the sky the eye sees; under it the city's sunlit ground, as Cycles bounces it,
which gives the light from all round its warmth from below (the eye never sees it: the river's sheet and the land cover that half)

python3 -I prep_sky.py SKY.npy OUTDIR
"""
import math, sys
import numpy as np

import os
SUN_AZ = 116.0                                                             # the sun's height and colour as the live city lights it (SUNEL)
SUN_EL, SUN_E = float(os.environ.get('SUNEL', '31.0')), float(os.environ.get('SUNE', '4.2'))
SUN_COL = np.array([float(x) for x in os.environ.get('SUNCOL', '1.0,0.93,0.82').split(',')])
PAVING = np.array([0.58, 0.53, 0.45]) * np.array([0.97, 0.96, 0.955])     # babylon7's paving, as prep_city.py gives it, a little worn
LIT = 0.5                                                                  # of the city's ground in the sun at this hour (in the streets' shade the rest)


def rgbe(a):
    m = a.max(axis=2)
    e = np.where(m > 1e-12, np.ceil(np.log2(np.maximum(m, 1e-12)) + 1e-7), -128)
    sc = np.where(m > 1e-12, 256.0 / np.exp2(e), 0.0)
    q = np.clip(np.floor(a * sc[..., None] + 0.5), 0, 255).astype(np.uint8)
    return np.dstack([q, np.clip(e + 128, 0, 255).astype(np.uint8)])


def lat_of_rows(h):
    return (np.arange(h) + 0.5) / h * math.pi - math.pi / 2


def main():
    src, out = sys.argv[1], sys.argv[2]
    a = np.load(src).astype(np.float64)
    H, W, _ = a.shape
    lat = lat_of_rows(H)
    up = lat > 0
    # the sky's light on a white floor (its radiance), and the sun's: the city's ground in that light
    dA = np.cos(lat)[:, None] * (math.pi / H) * (2 * math.pi / W)
    cosz = np.sin(lat)[:, None]
    e_sky = (a[up] * (dA * cosz)[up][..., None]).sum(axis=(0, 1)) / math.pi
    e_sun = SUN_E * math.sin(math.radians(SUN_EL)) / math.pi * SUN_COL
    ground = PAVING * (e_sky + LIT * e_sun)
    print('white floor: sky %s, sun %s; the ground under the sky %s' % (np.round(e_sky, 3), np.round(e_sun, 3), np.round(ground, 3)))

    hz = a[up][0:4].mean(axis=0)                                       # the lowest rows over the horizon, column by column
    sky = a.copy()
    for j in np.where(~up)[0]:
        t = min(1.0, -lat[j] / math.radians(8.0))
        t = t * t * (3 - 2 * t)
        sky[j] = hz * (1 - t) + ground * t
    open('%s/sky_day.rgbe' % out, 'wb').write(rgbe(sky.astype(np.float32)).tobytes())
    print('sky %dx%d; horizon %s, zenith %s' % (W, H, np.round(hz.mean(axis=0), 3), np.round(a[-1].mean(axis=0), 3)))


if __name__ == '__main__':
    main()
