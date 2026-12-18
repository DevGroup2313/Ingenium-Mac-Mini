"""A place's three renders, made into the Quiet Screen's files (13 December 2026).

    python3 export_band.py <render_dir> <tag> <out_dir> <id> [haze_km] [sun_bearing,sun_elevation]

Reads what land_common.render_all() saved (<tag>_night.npy, <tag>_lamps.npy, <tag>_day.npy: linear RGBA with the colour
multiplied by the coverage; <tag>_dist.npy: metres from the eye) and writes, as every place of the screen has them:
  <id>_land.jpg      the land under the moon, its colour multiplied by its coverage
  <id>_lights.jpg    the lamps' own light, added over the land
  <id>_mask.png      red: the land's coverage; green: its haze (1 - exp(-distance / haze_km)); blue: 0
  <id>_sway.png      (when the render dir holds <tag>_sway.npy) grey, half size: how much each point bends in the wind
  <id>_glow.jpg      the lamps' glow in the air, 1024 x 256 over the band's bearings, from its foot to its top (at least 13.9937)
  <id>.json          az, el, size, glow, skyline (512 tops, degrees), glints (the brightest lamps near the water: bearing,
                     elevation, strength, colour), haze_km, made, curve, lay
  <id>_day_land.jpg and <id>_day.json (sun, size, el), the land in the sun, the same size and place as the night's
Each picture passes through the same curve: hable(x * 2.6 * expo) / hable(11.2), then ** (1 / 2.2), its exposure set so that
the brightest land (its 99th percentile, the strongest channel) is 0.200 by night and 0.86 by day.

No picture holds a pixel that Phaistos's purple guard (phaistos/no_purple.py) would see as purple: colours inside purple's
hues are moved to its edges before encoding, and each JPEG is decoded and checked with the guard's own test; where JPEG's
rounding carried a pixel back inside, that block is greyed a little and the picture encoded again. A JPEG the guard finds
clean is kept as a JPEG by Phaistos (otherwise it would store it again as a much larger PNG)."""
import io, json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
for cand in (os.path.join(HERE, "..", "..", "..", "phaistos"), "/home/user/Ingenium-Mac-Mini/source/build/phaistos"):
    if os.path.exists(os.path.join(cand, "no_purple.py")):
        sys.path.insert(0, os.path.abspath(cand)); break
import no_purple

PXD, AZ, FOOT = 45.5, 40.0, -0.75
LO, HI = 222.0, 342.0          # wider than the guard's 230 to 332, so that JPEG's small shifts stay outside


def hable(x):
    A, B, C, D, E, F = 0.15, 0.50, 0.10, 0.20, 0.02, 0.30
    return (x * (A * x + C * B) + D * E) / (x * (A * x + B) + D * F) - E / F


def curve(x, expo):
    return np.clip(hable(np.maximum(x, 0) * 2.6 * expo) / hable(11.2), 0, None) ** (1 / 2.2)


def straight(rgba):
    a = rgba[..., 3:4]
    return np.where(a > 1e-4, rgba[..., :3] / np.maximum(a, 1e-4), 0.0), rgba[..., 3]


def exposure(col, on, target):
    """the exposure at which the 99th percentile of the strongest channel on land comes to target"""
    v = col.max(-1)[on]
    lo, hi = 1e-3, 1e7
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if np.percentile(curve(v, mid), 99) < target:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def exposure_median(col, on, target):
    """the exposure at which the median of the strongest channel on land comes to target (the tropical moonlit night: the forest,
    not the brightest beach or wall, sets how bright the land is)"""
    v = col.max(-1)[on]
    lo, hi = 1e-3, 1e7
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if np.percentile(curve(v, mid), 50) < target:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def hue_clamp(rgb):
    """pixels inside purple's hues (widened) moved to the nearer edge, their strongest and weakest channels kept"""
    mx, mn = rgb.max(-1), rgb.min(-1); c = mx - mn
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    safe = np.where(c > 1e-9, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    bad = (c > 1e-6) & (h > LO) & (h < HI)
    out = rgb.copy()
    lo = bad & (h < (LO + HI) / 2); hi = bad & ~lo
    t = (240 - LO) / 60.0                                   # hue LO: blue strongest, red weakest, green between
    out[lo] = np.stack([mn[lo], mn[lo] + c[lo] * t, mx[lo]], -1)
    t2 = (360 - HI) / 60.0                                  # hue HI: red strongest, green weakest, blue between
    out[hi] = np.stack([mx[hi], mn[hi], mn[hi] + c[hi] * t2], -1)
    return out, int(bad.sum())


def guarded_jpeg(rgb01, path, quality):
    """rgb 0..1 as a JPEG that the purple guard finds clean (checked by decoding it); returns its size and the passes taken"""
    work = np.clip(rgb01, 0, 1).copy()
    for n in range(12):
        im = Image.fromarray(np.round(work * 255).astype(np.uint8), "RGB")
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=quality, optimize=True, progressive=True, subsampling=0)
        raw = buf.getvalue()
        hits, _ = no_purple.purple_pixels(raw)
        if hits == 0:
            open(path, "wb").write(raw)
            return len(raw), n + 1
        dec = np.asarray(Image.open(io.BytesIO(raw)).convert("RGB")).astype(np.float64) / 255
        mx, mn = dec.max(-1), dec.min(-1); c = mx - mn
        safe = np.where(c > 1e-9, c, 1)
        r, g, b = dec[..., 0], dec[..., 1], dec[..., 2]
        h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
        hit = (c * 255 >= no_purple.SEEN) & (h >= no_purple.LO) & (h <= no_purple.HI)
        # grey the 8 x 8 blocks around each hit a little more each pass (their hue kept, their tint weakened)
        blk = np.zeros((math.ceil(hit.shape[0] / 8), math.ceil(hit.shape[1] / 8)), bool)
        ys, xs = np.nonzero(hit); blk[ys // 8, xs // 8] = True
        big = np.kron(blk, np.ones((8, 8), bool))[:hit.shape[0], :hit.shape[1]]
        grey = work.mean(-1, keepdims=True)
        work = np.where(big[..., None], grey + (work - grey) * (0.55 - 0.04 * n), work)
    raise SystemExit("export_band: %s still holds purple after 12 passes" % path)


def main():
    rd, tag, out, pid = sys.argv[1:5]
    haze_km = float(sys.argv[5]) if len(sys.argv) > 5 else 12.0
    sun = [float(v) for v in sys.argv[6].split(",")] if len(sys.argv) > 6 else [126.0, 50.0]
    os.makedirs(out, exist_ok=True)
    N = np.load(os.path.join(rd, tag + "_night.npy")).astype(np.float64)
    Hh, Ww = N.shape[:2]
    if Ww != int(round(2 * AZ * PXD)):
        raise SystemExit("export_band: the band is %d wide, not %d" % (Ww, int(round(2 * AZ * PXD))))
    el_top = round(FOOT + Hh / PXD, 4)
    col, alpha = straight(N)
    on = alpha > 0.5
    expo_n = exposure(col, on, 0.200)
    report = {}
    # the tropical moonlit night (13 December 2026; her words on the first one: "This is really dark and hard to see"): the land
    # brought up until its middle tone (the forest) is near a sixth of white, with less colour and a little cooler, as moonlight
    # is seen; the lamps keep the exposure every other place has, so that they are not blown out
    NIGHT = os.environ.get("NIGHT", "classic")
    if NIGHT == "moonlit":
        med = float(os.environ.get("NIGHT_MEDIAN", "0.17")); sat = float(os.environ.get("NIGHT_SAT", "0.62"))
        tint = np.array([float(v) for v in os.environ.get("NIGHT_TINT", "0.94,0.98,1.06").split(",")])
        expo_m = exposure_median(col, on, med)
        img = curve(col, expo_m)
        lum = img @ np.array([0.2126, 0.7152, 0.0722])
        img = np.clip((lum[..., None] + (img - lum[..., None]) * sat) * tint, 0, 1)
        land = img * alpha[..., None]
        p = np.percentile(img.max(-1)[on], [50, 90, 99])
        report.update(night="moonlit", expo_land=round(expo_m, 4), land_p50=round(float(p[0]), 3), land_p90=round(float(p[1]), 3),
                      land_p99=round(float(p[2]), 3), sat=sat, tint=[float(v) for v in tint])
    else:
        land = curve(col, expo_n) * alpha[..., None]
    land, moved = hue_clamp(land)
    report.update(expo_night=round(expo_n, 4), purple_moved_night=moved)

    # the haze: from the distance of each point of the land
    dist = np.load(os.path.join(rd, tag + "_dist.npy")).astype(np.float64)
    dist = np.clip(np.where(dist > 1e8, 30000.0, dist), 0, 30000.0)
    hz = np.where(alpha > 0.002, 1 - np.exp(-dist / 1000.0 / haze_km), 0.0)
    mask = np.stack([alpha, hz * (alpha > 0.002), np.zeros_like(alpha)], -1)
    Image.fromarray(np.round(np.clip(mask, 0, 1) * 255).astype(np.uint8), "RGB").save(os.path.join(out, pid + "_mask.png"), optimize=True)
    sizes = {}

    # the sway (Quiet Screen 4.4): how much each point bends in the wind: how far up its plant it is (the sway render), less
    # the farther it is (at 300 metres all of it, at 3 km a tenth, as a tree's swing looks smaller far off), spread five points
    # around each plant and softened, so that the crowns' edges move out over what is behind them without tearing, at half the
    # band's size; grey, so that Phaistos's guard sees no colour in it (a sway kept in the mask's blue would have read as
    # purple there)
    sp = os.path.join(rd, tag + "_sway.npy")
    if os.path.exists(sp):
        Sw = np.load(sp).astype(np.float64)
        if Sw.shape[:2] != (Hh, Ww):
            raise SystemExit("export_band: the sway render is not the size of the night's")
        sa = Sw[..., 3]
        sv = np.where(sa > 0.02, Sw[..., :3].mean(-1) / np.maximum(sa, 1e-3), 0.0)
        sv = np.clip(sv, 0, 1) * np.clip(300.0 / np.maximum(dist, 1.0), 0, 1)
        a = np.asarray(Image.fromarray(np.round(np.clip(sv, 0, 1) * 255).astype(np.uint8), "L").filter(ImageFilter.MaxFilter(9)))
        h2, w2 = Hh // 2, Ww // 2
        a = np.ascontiguousarray(a[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2).max(axis=(1, 3)))
        a = np.asarray(Image.fromarray(a, "L").filter(ImageFilter.GaussianBlur(1.2)))
        Image.fromarray(a, "L").save(os.path.join(out, pid + "_sway.png"), optimize=True)
        sizes["sway"] = os.path.getsize(os.path.join(out, pid + "_sway.png"))
        report["sway_share"] = round(float((a > 2).mean()), 3)

    # the lamps
    L = np.load(os.path.join(rd, tag + "_lamps.npy")).astype(np.float64)
    lights = np.clip(curve(L[..., :3], expo_n), 0, 1)
    lights, moved_l = hue_clamp(lights)
    report["purple_moved_lights"] = moved_l

    sizes["land"], report["passes_land"] = guarded_jpeg(land, os.path.join(out, pid + "_land.jpg"), 84)
    sizes["lights"], report["passes_lights"] = guarded_jpeg(lights, os.path.join(out, pid + "_lights.jpg"), 82)

    # the glow in the air: the lamps' light spread wide, over the band's bearings and from its foot to the top of the glow box
    gtop = max(13.9937, el_top)
    lum = lights.max(-1)
    pad = int(round((gtop - el_top) * PXD))
    big = np.concatenate([np.zeros((pad, Ww)), lum], 0) if pad > 0 else lum
    gim = Image.fromarray(np.round(np.clip(big, 0, 1) * 255).astype(np.uint8), "L")
    g1 = np.asarray(gim.filter(ImageFilter.GaussianBlur(28))).astype(np.float64)
    g2 = np.asarray(gim.filter(ImageFilter.GaussianBlur(90))).astype(np.float64)
    g = 0.55 * g1 + 0.45 * g2
    g = np.asarray(Image.fromarray(np.clip(g, 0, 255).astype(np.float32), "F").resize((1024, 256), Image.BILINEAR)).astype(np.float64)
    g = g / max(1e-6, g.max())
    warm = np.array([1.0, 0.86, 0.66])
    glow = np.clip(g[..., None] * warm, 0, 1)
    sizes["glow"], report["passes_glow"] = guarded_jpeg(glow, os.path.join(out, pid + "_glow.jpg"), 86)

    # the skyline: the top of the land in 512 columns
    top_row = np.where(on.any(0), on.argmax(0), Hh - 1)
    edges = np.linspace(0, Ww, 513).astype(int)
    skyline = []
    for i in range(512):
        rr = top_row[edges[i]:edges[i + 1]].min()
        skyline.append(round(el_top - (rr + 0.5) / PXD, 3))

    # glints: the brightest lamps low over the water, for the screen's reflections
    lf = Image.fromarray(np.round(lum * 255).astype(np.uint8), "L")
    mxf = np.asarray(lf.filter(ImageFilter.MaxFilter(9)))
    lu8 = np.asarray(lf)
    peaks = np.argwhere((lu8 == mxf) & (lu8 > 90))
    rows = []
    for y, x in peaks:
        el = el_top - (y + 0.5) / PXD
        if el > 3.5:
            continue
        az = -AZ + (x + 0.5) / PXD
        c = lights[y, x]; c = c / max(1e-6, c.max())
        rows.append((float(lum[y, x]), round(az, 3), round(el, 3), [round(float(v), 2) for v in c]))
    rows.sort(key=lambda r: -r[0])
    picked = []
    for s, az, el, c in rows:
        if all(abs(az - p[1]) > 0.18 for p in picked):
            picked.append((s, az, el, c))
        if len(picked) >= 90:
            break
    smax = max([p[0] for p in picked] or [1.0])
    glints = [[az, el, round(s / smax, 3)] + c for s, az, el, c in picked]

    meta = dict(az=[-AZ, AZ], el=[el_top, FOOT], size=[Ww, Hh], glow=dict(el=[round(gtop, 4), FOOT], size=[1024, 256]),
                skyline=skyline, glints=glints, haze_km=haze_km, made={},
                curve="hable(x * 2.6 * expo) / hable(11.2), then ** (1 / 2.2)",
                lay="sky * (1 - mask.r) + mix(land, haze_colour * mask.r, mask.g) + lights")
    json.dump(meta, open(os.path.join(out, pid + ".json"), "w"), separators=(",", ":"))

    # by day
    D = np.load(os.path.join(rd, tag + "_day.npy")).astype(np.float64)
    dcol, dal = straight(D)
    expo_d = exposure(dcol, dal > 0.5, 0.86)
    day = curve(dcol, expo_d) * alpha[..., None]           # the night's coverage serves (the same land, the same place)
    day, moved_d = hue_clamp(day)
    report.update(expo_day=round(expo_d, 4), purple_moved_day=moved_d)
    sizes["day"], report["passes_day"] = guarded_jpeg(day, os.path.join(out, pid + "_day_land.jpg"), 84)
    json.dump(dict(sun=sun, size=[Ww, Hh], el=[el_top, FOOT]), open(os.path.join(out, pid + "_day.json"), "w"), separators=(",", ":"))
    sizes["mask"] = os.path.getsize(os.path.join(out, pid + "_mask.png"))
    report["sizes_kb"] = {k: round(v / 1024) for k, v in sizes.items()}
    report["total_kb"] = round(sum(sizes.values()) / 1024)
    report["glints"] = len(glints); report["el_top"] = el_top
    print(json.dumps(report))


if __name__ == "__main__":
    main()
