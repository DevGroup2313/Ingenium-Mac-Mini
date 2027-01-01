"""Adamas: the real ground of Jokulsarlon and Breidamerkurjokull, for adamas2.py (30 December 2026).

Reads the Copernicus DEM GLO-30 tile N64 W017 (public, free of charge; "produced using Copernicus WorldDEM-30 (c) DLR e.V. 2010-2014 and
(c) Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved"), crops the
lagoon, its glacier and the mountains round them, and writes a local grid in metres (x east, y north, z up) with:
  - water: the lagoon (and the sea), flat in the model, where the eye sees ice floating;
  - glacier: where the ground is smooth and rises gently, as the glacier's surface does (the moraine and the mountains are rough);
  - level: the lagoon's water level.
usage: PYTHONPATH=<tifffile> python3 dem_prep.py <N64W017.tif> <out.npz> [step]"""
import sys
import numpy as np
import tifffile

src, out = sys.argv[1], sys.argv[2]
STEP = int(sys.argv[3]) if len(sys.argv) > 3 else 2
a = tifffile.imread(src).astype(np.float32)
H, W = a.shape                                      # rows from 65 N down to 64 N; columns from 17 W to 16 W
LAT0, LAT1, LON0, LON1 = 63.985, 64.330, -16.760, -16.002
r0, r1 = int((65.0 - LAT1) * H), int((65.0 - LAT0) * H)
c0, c1 = int((LON0 + 17.0) * W), int((LON1 + 17.0) * W)
z = a[r0:r1, c0:c1]
ny, nx = z.shape
z = z[: ny - ny % STEP, : nx - nx % STEP].reshape(ny // STEP, STEP, nx // STEP, STEP).mean(axis=(1, 3))
ny, nx = z.shape
lats = LAT1 - (np.arange(ny) + 0.5) * (LAT1 - LAT0) / ny
lons = LON0 + (np.arange(nx) + 0.5) * (LON1 - LON0) / nx
LAT_C, LON_C = 64.050, -16.200                       # the local origin, by the lagoon
X = (lons[None, :] - LON_C) * 111320.0 * np.cos(np.radians(LAT_C)) * np.ones((ny, 1))
Y = (lats[:, None] - LAT_C) * 110574.0 * np.ones((1, nx))
water = z < 3.0
level = float(np.median(z[water])) if water.any() else 0.0
# roughness: how far each point stands from its neighbourhood's mean (the glacier is smooth, the moraine hummocky)
k = 3
pad = np.pad(z, k, mode="edge")
acc = np.zeros_like(z); acc2 = np.zeros_like(z); n = 0
for dy in range(-k, k + 1):
    for dx in range(-k, k + 1):
        s = pad[k + dy:k + dy + ny, k + dx:k + dx + nx]; acc += s; acc2 += s * s; n += 1
mean = acc / n; rough = np.sqrt(np.maximum(acc2 / n - mean * mean, 0.0))
gy, gx = np.gradient(z, 30.0 * STEP)
slope = np.hypot(gx, gy)
glacier = ((rough < 6.0) & (slope < 0.10) & (z > level + 6.0)).astype(np.float32)
# smooth the mask a little so its edge is not a staircase
pad = np.pad(glacier, 2, mode="edge"); g2 = np.zeros_like(glacier)
for dy in range(-2, 3):
    for dx in range(-2, 3): g2 += pad[2 + dy:2 + dy + ny, 2 + dx:2 + dx + nx]
glacier = g2 / 25.0
np.savez_compressed(out, X=X.astype(np.float32), Y=Y.astype(np.float32), Z=z.astype(np.float32), water=water, glacier=glacier.astype(np.float32),
                    level=np.float32(level), lat_c=np.float32(LAT_C), lon_c=np.float32(LON_C))
print("grid", z.shape, "x %.0f..%.0f m" % (X.min(), X.max()), "y %.0f..%.0f m" % (Y.min(), Y.max()), "z %.0f..%.0f m" % (z.min(), z.max()),
      "water level %.2f m" % level, "glacier share %.2f" % (glacier > 0.5).mean())
