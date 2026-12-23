"""The night sky over Babylon (8.75): the stars and the Milky Way where they stood, made into what the live city loads.

The owner's words (19 December 2026): "The night sky looks a bit fake, please fix it." The stars had been one in a grid cell now and
then, the same white points spread evenly, on a blue with no red in it. Now every star is a real one, from the Yale Bright Star
Catalogue (Hoffleit and Warren, 5th revised edition, 1991: 9,110 stars, near complete to magnitude 7), with its own brightness and its
own colour (from its B-V index), and the Milky Way is NASA's map of the glow of 1.7 billion fainter stars (Deep Star Maps 2020, the
Milky Way background, which leaves out the bright stars drawn here one by one). Both are carried back to the sky over Babylon in the
year the Ishtar Gate was finished, about 575 BC: each star moved by its own motion over those 2,574 years, the whole sky turned by the
precession of the equinoxes (IAU 2006 angles, Capitaine, Wallace and Chapront 2003), and set over the city's latitude (32.54 N) at a
moment when the moon stands where the city's moon stands (bearing 220, height 47.9 degrees), a little past its first quarter, the sun
far below the horizon.

python3 -I night_sky.py BSC5_DAT MILKYWAY_EXR MOON_JPG OUTDIR [--lst HOURS] [--scan]

BSC5_DAT     the catalogue's ASCII file (bsc5.dat, as the Harvard-Smithsonian Telescope Data Center gives it; V/50 at CDS)
MILKYWAY_EXR milkyway_2020_4k.exr (celestial coordinates, 4096 x 2048, linear), NASA/GSFC Scientific Visualization Studio
MOON_JPG     lroc_color_2k.jpg (CGI Moon Kit, NASA/GSFC SVS, from LRO's wide-angle camera, LROC/Arizona State University)
OUTDIR       writes stars.bin, milkyway.jpg, moon.jpg and night_sky.json (what the city reads, and the moment chosen)
--scan       prints, for each moment of the sidereal day, how near the ecliptic passes to the moon, where the sun is, and how much
             of the Milky Way the first view (north, up the Processional Way) holds, then stops
Needs numpy, scipy, Pillow and OpenEXR (the tool environment's python).
"""
import json, math, os, sys
import numpy as np
from PIL import Image

LAT = 32.5364                     # Babylon, the Ishtar Gate (degrees north)
EPOCH = -574.0                    # 575 BC, as astronomers count years (there is no year 0)
T_CY = (EPOCH - 2000.0) / 100.0   # Julian centuries from J2000
MOON_AZ, MOON_EL = 220.0, 47.9    # the city's moon (urbs.js LOOKS.night: dirFrom(140, 47.9)), bearing east of north
AS = math.pi / 180.0 / 3600.0


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, s, 0.0], [-s, c, 0.0], [0.0, 0.0, 1.0]])


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0.0, -s], [0.0, 1.0, 0.0], [s, 0.0, c]])


def rx(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1.0, 0.0, 0.0], [0.0, c, s], [0.0, -s, c]])


def precession(T):
    """the IAU 2006 precession matrix from J2000 to the mean equator and equinox of date (frame rotations, as SOFA writes them)"""
    zeta = (2.650545 + 2306.083227 * T + 0.2988499 * T ** 2 + 0.01801828 * T ** 3 - 0.000005971 * T ** 4 - 0.0000003173 * T ** 5) * AS
    z = (-2.650545 + 2306.077181 * T + 1.0927348 * T ** 2 + 0.01826837 * T ** 3 - 0.000028596 * T ** 4 - 0.0000002904 * T ** 5) * AS
    theta = (2004.191903 * T - 0.4294934 * T ** 2 - 0.04182264 * T ** 3 - 0.000007089 * T ** 4 - 0.0000001274 * T ** 5) * AS
    return rz(-z) @ ry(theta) @ rz(-zeta)


def obliquity(T):
    """the mean obliquity of the ecliptic of date (IAU 2006), radians"""
    return (84381.406 - 46.836769 * T - 0.0001831 * T ** 2 + 0.00200340 * T ** 3 - 0.000000576 * T ** 4 - 0.0000000434 * T ** 5) * AS


def read_bsc5(path):
    """HR, unit vector (J2000), V, B-V, proper motion (arcsec a year, in RA already times cos dec) for every star with a place"""
    out = []
    for line in open(path, encoding='latin-1'):
        if len(line) < 115 or not line[75:77].strip() or not line[102:107].strip():
            continue
        hr = int(line[0:4])
        ra = (int(line[75:77]) + int(line[77:79]) / 60.0 + float(line[79:83]) / 3600.0) * 15.0
        de = int(line[84:86]) + int(line[86:88]) / 60.0 + int(line[88:90]) / 3600.0
        if line[83] == '-':
            de = -de
        v = float(line[102:107])
        bv = float(line[109:114]) if line[109:114].strip() else 0.6
        pa = float(line[148:154]) if line[148:154].strip() else 0.0
        pd = float(line[154:160]) if line[154:160].strip() else 0.0
        out.append((hr, ra, de, v, bv, pa, pd))
    return out


def unit(ra_deg, de_deg):
    a, d = np.radians(ra_deg), np.radians(de_deg)
    return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)


def stars_at_epoch(cat):
    """each star's direction in the mean equator of 575 BC: its own motion over the years, then the precession"""
    yrs = EPOCH - 2000.0
    ra = np.array([c[1] for c in cat]); de = np.array([c[2] for c in cat])
    pa = np.array([c[5] for c in cat]); pd = np.array([c[6] for c in cat])
    de2 = de + pd * yrs / 3600.0
    ra2 = ra + pa * yrs / 3600.0 / np.maximum(np.cos(np.radians(de)), 1e-6)
    over = np.abs(de2) > 90                     # (none among these stars, but kept honest)
    de2 = np.where(over, np.sign(de2) * 180 - de2, de2); ra2 = np.where(over, ra2 + 180, ra2)
    return unit(ra2, de2) @ precession(T_CY).T


def to_horizon(v_eq, lst_deg):
    """mean equatorial of date to the city's horizon in three's axes: x east, y up, z south"""
    lst, phi = math.radians(lst_deg), math.radians(LAT)
    x, y, z = v_eq[..., 0], v_eq[..., 1], v_eq[..., 2]
    ha_c = np.cos(lst) * x + np.sin(lst) * y          # cos(dec) cos(H), H = LST - RA
    ha_s = np.sin(lst) * x - np.cos(lst) * y          # cos(dec) sin(H)
    east = -ha_s
    up = z * math.sin(phi) + ha_c * math.cos(phi)
    north = z * math.cos(phi) - ha_c * math.sin(phi)
    return np.stack([east, up, -north], -1)


def from_horizon(h, lst_deg):
    """the reverse: directions over the city (three's axes) to the mean equator of date"""
    lst, phi = math.radians(lst_deg), math.radians(LAT)
    east, up, north = h[..., 0], h[..., 1], -h[..., 2]
    z = up * math.sin(phi) + north * math.cos(phi)
    ha_c = up * math.cos(phi) - north * math.sin(phi)
    ha_s = -east
    x = np.cos(lst) * ha_c + np.sin(lst) * ha_s
    y = np.sin(lst) * ha_c - np.cos(lst) * ha_s
    return np.stack([x, y, z], -1)


def hz_dir(az, el):
    az, el = math.radians(az), math.radians(el)
    return np.array([math.sin(az) * math.cos(el), math.sin(el), -math.cos(az) * math.cos(el)])


def ecliptic_point(lam_deg, eps):
    """a point of the ecliptic of date at longitude lam, in the mean equator of date"""
    l = math.radians(lam_deg)
    return np.array([math.cos(l), math.sin(l) * math.cos(eps), math.sin(l) * math.sin(eps)])


def bv_to_rgb(bv):
    """a star's colour from its B-V index: its temperature (Ballesteros 2012), then a black body's light seen through the sRGB primaries,
       the brightest channel set to 1; softened toward white, as the eye sees star colours at night (faint and only a little tinted)"""
    bv = np.clip(bv, -0.4, 2.0)
    T = 4600.0 * (1.0 / (0.92 * bv + 1.7) + 1.0 / (0.92 * bv + 0.62))
    lam = np.arange(380, 781, 5) * 1e-9
    # the CIE 1931 colour matching functions, the analytic fit of Wyman, Sloan and Shirley (2013)
    def g(x, mu, s1, s2):
        return np.exp(-0.5 * ((x - mu) / np.where(x < mu, s1, s2)) ** 2)
    nm = lam * 1e9
    xb = 1.056 * g(nm, 599.8, 37.9, 31.0) + 0.362 * g(nm, 442.0, 16.0, 26.7) - 0.065 * g(nm, 501.1, 20.4, 26.2)
    yb = 0.821 * g(nm, 568.8, 46.9, 40.5) + 0.286 * g(nm, 530.9, 16.3, 31.1)
    zb = 1.217 * g(nm, 437.0, 11.8, 36.0) + 0.681 * g(nm, 459.0, 26.0, 13.8)
    h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
    B = (2 * h * c * c / lam ** 5)[None, :] / (np.exp(h * c / (lam[None, :] * k * T[:, None])) - 1.0)
    X = (B * xb).sum(1); Y = (B * yb).sum(1); Z = (B * zb).sum(1)
    M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
    rgb = np.stack([X, Y, Z], -1) @ M.T
    rgb = np.maximum(rgb, 0.0)
    rgb /= rgb.max(1, keepdims=True)
    return 0.55 * rgb + 0.45                    # linear, a little tinted


def read_exr(path):
    import OpenEXR
    ch = OpenEXR.File(path).channels()
    a = ch['RGB'].pixels if 'RGB' in ch else np.dstack([ch[c].pixels for c in 'RGB'])
    return np.asarray(a, np.float32)


def sample_equirect(img, v_eq):
    """the NASA map (plate carree, RA 0h in the middle and growing to the left, +90 at the top) at directions in the J2000 frame"""
    H, W = img.shape[:2]
    ra = np.degrees(np.arctan2(v_eq[..., 1], v_eq[..., 0])) % 360.0
    de = np.degrees(np.arcsin(np.clip(v_eq[..., 2], -1, 1)))
    u = ((180.0 - ra) % 360.0) / 360.0 * W - 0.5
    w = (90.0 - de) / 180.0 * H - 0.5
    x0 = np.floor(u).astype(int); y0 = np.clip(np.floor(w).astype(int), 0, H - 2)
    fx = (u - x0)[..., None]; fy = np.clip(w - y0, 0, 1)[..., None]
    x0 %= W; x1 = (x0 + 1) % W
    return ((img[y0, x0] * (1 - fx) + img[y0, x1] * fx) * (1 - fy) + (img[y0 + 1, x0] * (1 - fx) + img[y0 + 1, x1] * fx) * fy)


def main():
    a = sys.argv[1:]
    scan = '--scan' in a
    lst = None
    if '--lst' in a:
        lst = float(a[a.index('--lst') + 1]) * 15.0
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] != '--lst')]
    bsc, mwp, moonp, out = pos[:4]
    cat = read_bsc5(bsc)
    eps = obliquity(T_CY)
    P = precession(T_CY)
    pole_j2000 = P.T @ np.array([0.0, 0.0, 1.0])
    vs = unit(np.array([c[1] for c in cat]), np.array([c[2] for c in cat]))
    near = np.degrees(np.arccos(np.clip(vs @ pole_j2000, -1, 1)))
    hrs = [c[0] for c in cat]
    print('stars read: %d; the pole of 575 BC lies %.1f deg from Polaris (HR 424), %.1f from Kochab (HR 5563); obliquity %.3f deg'
          % (len(cat), near[hrs.index(424)], near[hrs.index(5563)], math.degrees(eps)))
    moon_h = hz_dir(MOON_AZ, MOON_EL)
    if scan:
        mw = read_exr(mwp)
        small = np.asarray(Image.fromarray(np.clip(mw.mean(2) * 255 / 0.6, 0, 255).astype(np.uint8)).resize((512, 256), Image.BILINEAR), np.float32) / 255.0
        small = small[..., None].repeat(3, 2)
        # the first view: north up the way, 62 degrees tall on a wide screen (about 96 across), from the horizon up
        az = np.radians(np.linspace(-48, 48, 49)); el = np.radians(np.linspace(2, 60, 30))
        AZ, EL = np.meshgrid(az, el)
        view_h = np.stack([np.sin(AZ) * np.cos(EL), np.sin(EL), -np.cos(AZ) * np.cos(EL)], -1)
        for m in range(0, 24 * 60, 20):
            L = m / 60.0 * 15.0
            moon_eq = from_horizon(moon_h, L)
            best = None
            for lam in np.arange(0, 360, 0.25):
                e = ecliptic_point(lam, eps)
                d = math.degrees(math.acos(max(-1, min(1, float(e @ moon_eq)))))
                if best is None or d < best[0]:
                    best = (d, lam)
            d, lam_m = best
            if d > 5.0:
                continue
            rows = []
            for el_ in (90, 105, 120):
                sun_eq = ecliptic_point(lam_m - el_, eps)
                sun_h = to_horizon(sun_eq, L)
                rows.append('E%d sun %+5.1f' % (el_, math.degrees(math.asin(sun_h[1]))))
            v_j = from_horizon(view_h, L) @ P               # back to J2000 for the map
            mwv = sample_equirect(small, v_j)[..., 0].mean()
            print('LST %5.2fh  ecliptic %.1f deg from the moon (moon at longitude %5.1f)  %s  Milky Way in the first view %.3f'
                  % (m / 60.0, d, lam_m, '  '.join(rows), mwv))
        return
    if lst is None:
        raise SystemExit('give --lst HOURS (see --scan)')
    os.makedirs(out, exist_ok=True)
    # where the moon stands on the ecliptic at this moment, and the sun from its phase
    moon_eq = from_horizon(moon_h, lst)
    best = min(((math.degrees(math.acos(max(-1, min(1, float(ecliptic_point(l, eps) @ moon_eq))))), l) for l in np.arange(0, 360, 0.05)))
    lam_m = best[1]
    ELONG = 96.0                                    # degrees from the sun: a waxing moon a little past its first quarter (55% lit)
    sun_h = to_horizon(ecliptic_point(lam_m - ELONG, eps), lst)
    # the ecliptic's north pole in the mean equator of date is (0, -sin eps, cos eps)
    ecl_pole_h = to_horizon(np.array([0.0, -math.sin(eps), math.cos(eps)]), lst)
    print('moon on the ecliptic at longitude %.2f (%.2f deg off it); sun %.1f deg below the horizon, bearing %.0f'
          % (lam_m, best[0], -math.degrees(math.asin(sun_h[1])), math.degrees(math.atan2(sun_h[0], -sun_h[2])) % 360))
    # the stars: those above the horizon (and a little under it, the refraction lifts them), brightest first
    v = stars_at_epoch(cat)
    h = to_horizon(v, lst)
    V = np.array([c[3] for c in cat]); BV = np.array([c[4] for c in cat])
    keep = (h[:, 1] > -0.01) & (V <= 6.5)
    order = np.argsort(V[keep])
    h, V, BV = h[keep][order], V[keep][order], BV[keep][order]
    rgb = bv_to_rgb(BV)
    n = len(V)
    rec = np.zeros(n, dtype=[('x', '<i2'), ('y', '<i2'), ('z', '<i2'), ('m', 'u1'), ('r', 'u1'), ('g', 'u1'), ('b', 'u1'), ('p', '<u2')])
    hn = h / np.linalg.norm(h, axis=1, keepdims=True)
    rec['x'] = np.round(hn[:, 0] * 32767); rec['y'] = np.round(hn[:, 1] * 32767); rec['z'] = np.round(hn[:, 2] * 32767)
    rec['m'] = np.clip(np.round((V + 2.0) * 25.0), 0, 255)          # magnitude: m = byte / 25 - 2
    rec['r'] = np.round(rgb[:, 0] * 255); rec['g'] = np.round(rgb[:, 1] * 255); rec['b'] = np.round(rgb[:, 2] * 255)
    rec.tofile(os.path.join(out, 'stars.bin'))
    print('stars above the horizon to magnitude 6.5: %d (brightest %.2f), %d bytes' % (n, V.min(), rec.nbytes))
    # the Milky Way over the city: the upper half of the sky, bearing across (0 at the left edge is north, growing east) and height
    # up (the horizon at the bottom row, the zenith at the top), as the city reads it; the light kept as sqrt (a smooth glow)
    mw = read_exr(mwp)
    Wm, Hm = 2048, 512
    az = (np.arange(Wm) + 0.5) / Wm * 2 * np.pi
    el = (np.arange(Hm)[::-1] + 0.5) / Hm * (np.pi / 2)
    AZ, EL = np.meshgrid(az, el)
    dir_h = np.stack([np.sin(AZ) * np.cos(EL), np.sin(EL), -np.cos(AZ) * np.cos(EL)], -1)
    v_j = from_horizon(dir_h, lst) @ P                  # mean equator of date back to J2000 (P is a rotation: its inverse is P.T)
    # a little blur first: the map's grain is its faintest stars, a glow at this size
    from scipy.ndimage import gaussian_filter
    blur = np.dstack([gaussian_filter(mw[..., c], 2.2, mode=('nearest', 'wrap')) for c in range(3)])
    img = sample_equirect(blur, v_j)
    floor = np.percentile(img.mean(2), 8)                # the glow of the faintest stars everywhere: kept, but low
    img = np.clip(img - floor * 0.6, 0, None)
    peak = np.percentile(img.mean(2), 99.7)
    enc = np.clip(np.sqrt(img / peak), 0, 1)
    Image.fromarray((enc * 255 + 0.5).astype(np.uint8)).save(os.path.join(out, 'milkyway.jpg'), quality=88, subsampling=0, optimize=True)
    # the moon's near side, as it faces the earth, on a square the moon's disc fills (north up); the city turns it and lights it
    mo = np.asarray(Image.open(moonp).convert('RGB'), np.float32) / 255.0
    N = 256
    yy, xx = np.mgrid[0:N, 0:N]
    px = (xx + 0.5) / N * 2 - 1; py = 1 - (yy + 0.5) / N * 2
    r2 = px * px + py * py
    inside = r2 < 1.0
    pz = np.sqrt(np.clip(1 - r2, 0, 1))
    lat = np.arcsin(np.clip(py, -1, 1)); lon = np.arctan2(px, pz)
    Hm2, Wm2 = mo.shape[:2]
    u = (lon / (2 * np.pi) + 0.5) * Wm2 - 0.5; w = (0.5 - lat / np.pi) * Hm2 - 0.5
    ui = np.clip(np.round(u).astype(int), 0, Wm2 - 1); wi = np.clip(np.round(w).astype(int), 0, Hm2 - 1)
    disc = mo[wi, ui] * inside[..., None]
    Image.fromarray((np.clip(disc, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(out, 'moon.jpg'), quality=90, optimize=True)
    # the moon's own north and the sun's side, on the sky round the moon: what the city needs to turn and light the disc
    def on_sky(dirv):
        t = dirv - moon_h * float(dirv @ moon_h)
        return (t / np.linalg.norm(t)).tolist()
    j = {
        'epoch': '575 BC (astronomical year %d)' % EPOCH, 'lat': LAT, 'lst_hours': lst / 15.0,
        'moon': moon_h.tolist(), 'moon_north': on_sky(ecl_pole_h), 'sun': sun_h.tolist(), 'elongation': ELONG,
        'stars': n, 'star_record': 'int16 x,y,z (/32767), uint8 magnitude (/25 - 2), uint8 r,g,b (linear), uint16 pad',
        'milkyway': {'w': Wm, 'h': Hm, 'peak': float(peak), 'enc': 'sqrt(light/peak)', 'layout': 'bearing 0 (north) at the left, east growing; height 0 at the bottom'},
        'sources': {
            'stars': 'The Bright Star Catalogue, 5th revised edition (Hoffleit and Warren 1991), via the Harvard-Smithsonian Center for Astrophysics, Telescope Data Center (bsc5.dat); V/50 at CDS, Strasbourg',
            'milkyway': 'Deep Star Maps 2020 (milkyway_2020_4k.exr), NASA/Goddard Space Flight Center Scientific Visualization Studio, Ernie Wright (USRA); Hipparcos-2, Tycho-2, Gaia DR2 (Gaia team/ESA), UCAC3',
            'moon': 'CGI Moon Kit (lroc_color_2k.jpg), NASA/Goddard Space Flight Center Scientific Visualization Studio, Ernie Wright; from the Lunar Reconnaissance Orbiter Camera (LROC, Arizona State University)'},
    }
    json.dump(j, open(os.path.join(out, 'night_sky.json'), 'w'), indent=1)
    print('written:', ', '.join(sorted(os.listdir(out))))


if __name__ == '__main__':
    main()
