"""The real ground about the Citadelle Laferriere, from NASA's SRTM 1 arc-second heights (public domain; the tile N19W073 as served
by the AWS Terrain Tiles "skadi" set). Local metres: x east, y north, from the fortress's summit; heights in metres above the sea."""
import numpy as np, os
HERE = os.path.dirname(os.path.abspath(__file__))
TILE = os.environ.get("DEM_TILE", os.path.join(HERE, "..", "..", "dem", "N19W073.hgt"))
LAT0, LON0 = 19.5731, -72.2447                      # the Citadelle (19 34 23 N, 72 14 41 W)
_A = None


def grid():
    global _A
    if _A is None:
        _A = np.fromfile(TILE, dtype=">i2").reshape(3601, 3601).astype(np.float64)
    return _A


MY = 1852.0 * 60 / 3600 * 1.0002                     # metres per arc second of latitude (about 30.87)
MX = MY * np.cos(np.radians(LAT0))                  # of longitude, here


def height(x, y):
    """bicubic (Catmull-Rom) heights at local x, y (metres); arrays"""
    A = grid()
    x = np.asarray(x, dtype=np.float64); y = np.asarray(y, dtype=np.float64)
    lat = LAT0 + y / MY / 3600.0; lon = LON0 + x / MX / 3600.0
    r = (20.0 - lat) * 3600.0; c = (lon + 73.0) * 3600.0
    r0 = np.floor(r).astype(np.int64); c0 = np.floor(c).astype(np.int64); fr = r - r0; fc = c - c0

    def w(t):
        t2 = t * t; t3 = t2 * t
        return [(-t3 + 2 * t2 - t) * 0.5, (3 * t3 - 5 * t2 + 2) * 0.5, (-3 * t3 + 4 * t2 + t) * 0.5, (t3 - t2) * 0.5]
    wr, wc = w(fr), w(fc)
    out = np.zeros_like(x)
    for i in range(4):
        ri = np.clip(r0 - 1 + i, 0, 3600)
        row = np.zeros_like(x)
        for j in range(4):
            cj = np.clip(c0 - 1 + j, 0, 3600)
            row += wc[j] * A[ri, cj]
        out += wr[i] * row
    return out
