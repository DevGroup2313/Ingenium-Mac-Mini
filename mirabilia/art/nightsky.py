"""Mirabilia: the sky by night. The same clouds as the day's photograph, under the moon; deep blue air; the river of stars; and
a moon with its true seas. Everything is made here from the day's own sky, so that evening can fall without a cloud moving."""
import math
import numpy as np, cv2


def fbm(x, y, oct_=5, seed=0, g=.55):
    """Noise of value 0..1, made from a wrapped grid of numbers read smoothly."""
    r = np.random.default_rng(seed); N = 256; t = r.random((N, N), np.float32); out = np.zeros(np.broadcast(x, y).shape, np.float32); a = 1.0; tot = 0; f = 1.0
    for o in range(oct_):
        X = (x * f + 17.3 * o) % N; Y = (y * f + 9.1 * o) % N; i, j = X.astype(int), Y.astype(int); u, v = X - i, Y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); i1, j1 = (i + 1) % N, (j + 1) % N; i %= N; j %= N
        out += a * ((t[j, i] * (1 - u) + t[j, i1] * u) * (1 - v) + (t[j1, i] * (1 - u) + t[j1, i1] * u) * v); tot += a; a *= g; f *= 2.03
    return out / tot


step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
SEAS = ((-.24, .52, .30), (.27, .47, .19), (.42, .14, .23), (.34, .28, .16), (.76, .30, .11), (.70, -.10, .17), (.50, -.27, .11), (-.22, -.36, .22), (-.60, -.42, .13), (-.68, .18, .30), (-.50, .02, .24), (-.05, .06, .10), (-.42, .28, .20), (.02, .84, .12), (-.30, .82, .12))


def moon(n, lit=1.0):
    """A full moon n pixels across: grey seas, bright uplands, rays from the young craters. Returns light and cover."""
    v, u = np.mgrid[0:n, 0:n]; x = (u + .5) / n * 2.04 - 1.02; y = 1.02 - (v + .5) / n * 2.04; d = np.hypot(x, y); z = np.sqrt(np.clip(1 - d * d, 0, 1)); X, Y = x / (.55 + .45 * z), y / (.55 + .45 * z); w = fbm(X * 5 + 40, Y * 5 + 40, 5, 3) - .5; w2 = fbm(X * 5 + 90, Y * 5 + 10, 5, 4) - .5; m = np.zeros_like(x)
    for a, b, r in SEAS: m = np.maximum(m, 1 - step(.72, 1.12, np.hypot(x + w * .22 - a, y + w2 * .22 - b) / r))
    c = .92 - .36 * m * (.82 + .5 * fbm(X * 9 + 5, Y * 9 + 60, 4, 6)) + .16 * (fbm(X * 22 + 70, Y * 22 + 30, 5, 5) - .5)
    for a, b, r, k in ((-.14, -.68, .045, 1.2), (-.34, .17, .035, .7), (-.62, .14, .025, .6), (.10, -.2, .02, .3), (.55, -.62, .03, .4), (-.36, .60, .02, .3)):
        q = np.hypot(x - a, y - b); th = np.arctan2(y - b, x - a); ray = (.5 + .5 * np.sin(th * 9 + 5 * fbm(th * 3 + 50, q * 2 + 50, 3, 8))) ** 4; c += .28 * k * np.exp(-(q / r) ** 2) + .16 * k * ray * np.exp(-q / .34) * step(r * .8, r * 1.6, q)
    e = np.clip((1 - d) * n / 2.04 + .5, 0, 1); return np.clip(c * (.80 + .20 * z) * lit, 0, 1.3).astype(np.float32), e.astype(np.float32)


def stars(W, H, seed=3, n=2300, band=None):
    """Many faint, few bright, each a point with a little colour; more of them along the river of stars."""
    r = np.random.default_rng(seed); s = W / 3840; a = np.zeros((H, W, 3), np.float32)
    if band is not None:
        p = band.reshape(-1).astype(np.float64); p = np.maximum(p, 0); p /= p.sum(); h, w = band.shape; k = r.choice(h * w, 15000, p=p); X = ((k % w) + r.random(15000)) / w * W; Y = ((k // w) + r.random(15000)) / h * H; m = (r.pareto(2.4, 15000) * .035 + .012) * min(1, s * 1.6); i, j = np.clip(X.astype(int), 0, W - 1), np.clip(Y.astype(int), 0, H - 1); np.add.at(a, (j, i), (m[:, None] * np.array([.95, .95, 1.1])).astype(np.float32))
    x, y = r.uniform(0, W - 1, n), r.uniform(0, H, n); m = np.minimum(r.pareto(1.5, n) * .06 + .035, 2.6); t = r.uniform(0, 1, n); c = np.stack([.78 + .4 * t, .86 + .08 * t, 1.2 - .4 * t], 1)
    for i in range(n):
        q = max(.42, .66 * s) * (1 + .30 * min(2, m[i])); g = min(1, s * 1.5); R = int(3 * q) + 1; x0, y0 = int(x[i]), int(y[i])
        for j in range(max(0, y0 - R), min(H, y0 + R + 1)):
            for k in range(max(0, x0 - R), min(W, x0 + R + 1)): a[j, k] += c[i] * m[i] * g * math.exp(-((k - x[i]) ** 2 + (j - y[i]) ** 2) / (2 * q * q))
    return a


def night(day, W, H, seed=3, river=(-32, .04, .20), moon_=None, zen=(.0050, .0125, .046), hor=(.020, .052, .125), hz=.62, cloud=(.085, .125, .235), glow=1.0, starry=1.0):
    """The day's sky turned to night. river=(slope in degrees, how far from the middle, width) of the Milky Way; moon_=(across,
    down, size against the height); hz=how far down the horizon lies."""
    v, u = np.mgrid[0:H, 0:W].astype(np.float32); X = (u + .5) / H; Y = (v + .5) / H; t = np.clip(Y / hz, 0, 1)[..., None] ** 1.7; c = np.array(zen, np.float32) * (1 - t) + np.array(hor, np.float32) * t
    a = math.radians(river[0]); cx = W / H * .5; q = (X - cx) * math.sin(a) + (Y - .34) * math.cos(a) - river[1]; l = (X - cx) * math.cos(a) - (Y - .34) * math.sin(a); wv = (fbm(l * 2.2 + 30, q * 2.2 + 30, 4, seed) - .5) * .16; q = q + wv; w = river[2]
    cl = fbm(l * 6 + 11, q * 9 + 80, 6, seed + 1, .6); core = np.exp(-(q / w) ** 2) * (.30 + 1.25 * step(.32, .72, cl)); dust = step(.50, .66, fbm(l * 5 + 60, q * 13 + 20, 6, seed + 2, .62)) * np.exp(-(q / (w * .55)) ** 2); core = core * (1 - .80 * dust); fade = 1 - step(.55, 1.0, Y / hz); core = core * fade
    warm = np.exp(-(q / (w * .5)) ** 2)[..., None]; c = c + core[..., None] * (np.array([.030, .046, .092], np.float32) * (1 - warm) + np.array([.072, .068, .092], np.float32) * warm) * glow; lo = cv2.resize(core + .012 * fade, (max(64, W // 6), max(24, H // 6)), interpolation=cv2.INTER_AREA); c = c + stars(W, H, seed, band=lo) * starry * (1 - step(.80, 1.02, Y / hz))[..., None]
    if moon_:
        mu, mv, mr = moon_; n = max(8, int(2 * mr * H)); f, e = moon(n); x0, y0 = int(mu * W - n / 2), int(mv * H - n / 2); d = np.hypot(X - mu * W / H, Y - mv) / mr; h = np.exp(-np.maximum(d - 1, 0) * 1.5) * .045 + np.exp(-np.maximum(d - 1, 0) * .28) * .020; c = c + h[..., None] * np.array([.55, .74, 1.0], np.float32); ya, yb, xa, xb = max(0, y0), min(H, y0 + n), max(0, x0), min(W, x0 + n); F, E = f[ya - y0:yb - y0, xa - x0:xb - x0, None], e[ya - y0:yb - y0, xa - x0:xb - x0, None]; c[ya:yb, xa:xb] = c[ya:yb, xa:xb] * (1 - E) + E * F ** 1.5 * np.array([1.75, 1.68, 1.46], np.float32)
    if day is not None and day.shape[:2] == (H, W):
        r, b = day[..., 0], np.maximum(day[..., 2], 1e-4); m = step(.40, .13, 1 - r / b) if False else 1 - step(.16, .44, 1 - r / b); L = day @ np.array([.3, .5, .2], np.float32); L = L / max(1e-4, float(np.percentile(L[m > .5], 92)) if (m > .5).sum() > 500 else 1.0); L = np.clip(L, 0, 1.25) ** 1.7; m = m * (1 - step(.93, 1.0, Y / hz) * .5); cc = (L[..., None] * np.array(cloud, np.float32) + np.array([.006, .011, .026], np.float32)); c = c * (1 - m[..., None] * .94) + cc * m[..., None]
    return c.astype(np.float32)
