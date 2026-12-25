"""Mirabilia: the painted finish. Takes a render (EXR: picture, alpha, mist) and gives it brush strokes, glow, rays of
light, ink and its colours, by Day or by Night. The strokes are an anisotropic Kuwahara filter (Kyprianidis and others,
2009 to 2011), written here for numba. Also paints the skies."""
import math, os
import numpy as np, cv2
from numba import njit, prange
from PIL import Image


def srgb(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def load(p):
    import OpenEXR
    f = OpenEXR.File(p); ch = {}
    for part in f.parts: ch.update(part.channels)
    pick = lambda *e: next(np.asarray(ch[k].pixels) for k in ch if any(k.lower().endswith(x.lower()) for x in e))
    def rgba():
        for k in ch:
            if k.endswith('Combined') or k.endswith('Combined.RGBA'): return np.asarray(ch[k].pixels).astype(np.float32)
        return np.stack([pick('Combined.' + c) for c in 'RGBA'], -1).astype(np.float32)
    c = rgba(); m = pick('Mist.Z', 'Mist.X', 'Mist', 'Mist.V').astype(np.float32)
    return c[..., :3], np.clip(c[..., 3], 0, 1), np.clip(m.reshape(m.shape[:2]), 0, 1)


def depth(p):
    """How far off each point is, along the view, in metres."""
    import OpenEXR
    f = OpenEXR.File(p); ch = {}
    for part in f.parts: ch.update(part.channels)
    a = next(np.asarray(ch[k].pixels) for k in ch if any(k.endswith(e) for e in ('Depth.Z', 'Depth.V', 'Depth.X', 'Depth'))); return a.reshape(a.shape[:2]).astype(np.float32)


@njit(parallel=True, fastmath=True, cache=True)
def _kuwahara(im, ang, an, rad, q, hard, alpha):
    h, w, c = im.shape; out = np.empty_like(im); zeta = 2.0 / rad; eta = (zeta + math.cos(.58)) / (math.sin(.58) ** 2)
    for y in prange(h):
        m = np.zeros((8, c)); s = np.zeros((8, 3)); W = np.zeros(8); wk = np.zeros(8)
        for x in range(w):
            A = an[y, x]; a = rad * min(2.0, max(.1, (alpha + A) / alpha)); b = rad * min(2.0, max(.1, alpha / (alpha + A)))
            cs = math.cos(ang[y, x]); sn = math.sin(ang[y, x]); mx = int(math.sqrt(a * a * cs * cs + b * b * sn * sn)); my = int(math.sqrt(a * a * sn * sn + b * b * cs * cs))
            m[:] = 0; s[:] = 0; W[:] = 0
            for j in range(-my, my + 1):
                yy = min(h - 1, max(0, y + j))
                for i in range(-mx, mx + 1):
                    vx = (cs * i + sn * j) / a; vy = (-sn * i + cs * j) / b; d = vx * vx + vy * vy
                    if d > 1.0: continue
                    xx = min(w - 1, max(0, x + i)); tot = 0.0
                    ux = vx; uy = vy
                    for t in range(2):
                        p = zeta - eta * ux * ux; r = zeta - eta * uy * uy
                        z = max(0.0, uy + p); wk[t] = z * z; z = max(0.0, -ux + r); wk[2 + t] = z * z
                        z = max(0.0, -uy + p); wk[4 + t] = z * z; z = max(0.0, ux + r); wk[6 + t] = z * z
                        ux, uy = .70710678 * (vx - vy), .70710678 * (vx + vy)
                    for k in range(8): tot += wk[k]
                    g = math.exp(-3.125 * d) / (tot + 1e-9)
                    for k in range(8):
                        z = wk[k] * g
                        if z == 0: continue
                        W[k] += z
                        for e in range(c): m[k, e] += im[yy, xx, e] * z
                        for e in range(3): s[k, e] += im[yy, xx, e] ** 2 * z
            T = 0.0
            for e in range(c): out[y, x, e] = 0
            for k in range(8):
                if W[k] <= 0: continue
                v = 0.0
                for e in range(3): v += abs(s[k, e] / W[k] - (m[k, e] / W[k]) ** 2)
                z = 1.0 / (1.0 + (hard * 1000.0 * v) ** (.5 * q)); T += z
                for e in range(c): out[y, x, e] += m[k, e] / W[k] * z
            for e in range(c): out[y, x, e] /= T
    return out


def strokes(rgba, rad=4, q=8, hard=8, alpha=1.0, smooth=2.2):
    g = cv2.cvtColor(rgba[..., :3].astype(np.float32), cv2.COLOR_RGB2GRAY)
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1); B = lambda a: cv2.GaussianBlur(a, (0, 0), smooth)
    E, F, G = B(gx * gx), B(gx * gy), B(gy * gy); D = np.sqrt((E - G) ** 2 + 4 * F * F); l1, l2 = .5 * (E + G + D), .5 * (E + G - D)
    ang = np.arctan2(-F, l1 - E)                      # along the edge, so a stroke follows the form
    return _kuwahara(rgba.astype(np.float32), ang.astype(np.float32), ((l1 - l2) / (l1 + l2 + 1e-7)).astype(np.float32), float(rad), float(q), float(hard), float(alpha))


def rays(rgb, a, src, col, amount=.5, length=1.0, spread=.35):
    """Light falling from src=(x, y in 0..1) past whatever stands in its way."""
    h, w = a.shape; X, Y = np.meshgrid(np.arange(w) / w, np.arange(h) / h * h / w); sx, sy = src[0], src[1] * h / w
    g = np.exp(-((X - sx) ** 2 + (Y - sy) ** 2) / (2 * spread ** 2)).astype(np.float32); L = (1 - a) * g + a * g * np.clip(rgb.max(-1) * 2 - 1.4, 0, 1)
    rng = np.random.default_rng(3); L = L * (.7 + .6 * cv2.resize(rng.random((9, 16)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC))
    for i in range(7):
        s = 1 + .012 * length * 2 ** i * .55; M = np.float32([[s, 0, src[0] * w * (1 - s)], [0, s, src[1] * h * (1 - s)]]); L = .5 * (L + cv2.warpAffine(L, M, (w, h), borderMode=cv2.BORDER_REPLICATE))
    return L[..., None] * srgb(col) * amount


def finish(exr, out, expo=1.0, sat=1.15, contrast=1.06, gamma=2.2, lift=None, shade=None, light=None, split=.18, mist=None, mistamt=.6, mistpow=1.0,
           brush=2.5, hard=14, keep=.35, sharp=.55, clear=.14, glow=0, glowsize=5, glowat=.85, ray=None, ink=0, cel=0, tint=None, quality=82, warm=0, size=None):
    rgb, a, mz = load(exr); A = a[..., None]
    if mist is not None:
        k = (np.clip(mz, 0, 1) ** mistpow)[..., None] * mistamt; rgb = rgb * (1 - k) + (srgb(mist) ** 2.2) * A * k * 1.0
    un = np.clip(rgb / np.maximum(A, 1e-3), 0, None) * expo * 1.35; pk = un.max(-1, keepdims=True) + 1e-6
    un = .45 * (1 - np.exp(-un)) + .55 * un / pk * (1 - np.exp(-pk)); un = un + (1 - un) * np.clip((pk - 2.2) / 9, 0, .8)
    d = np.clip(un, 0, 1) ** (1 / gamma)
    if warm: d = d * np.array([1 + warm, 1, 1 - warm], np.float32)
    l = (d @ np.array([.3, .59, .11], np.float32))[..., None]
    if cel:
        n = cel; q = (np.floor(l * n) + np.clip((l * n - np.floor(l * n) - .5) * 5 + .5, 0, 1)) / n; d = d * (q * .6 + l * .4) / np.maximum(l, 1e-3)
    ch = (d.max(-1, keepdims=True) - d.min(-1, keepdims=True)); d = l + (d - l) * (1 + (sat - 1) * (1.15 - ch)); d = (d - .5) * contrast + .5
    if shade is not None: d = d + (srgb(shade) - .5) * split * (1 - l) ** 1.6 * 1.4
    if light is not None: d = d + (srgb(light) - .5) * split * l ** 1.6 * 1.2
    if tint is not None: d = d * srgb(tint) * 1.35
    if lift is not None: d = np.maximum(d, 0) * (1 - np.array(srgb(lift)) * .5) + srgb(lift) * .5
    d = np.clip(d, 0, 1); im = np.concatenate([d * A, A], -1).astype(np.float32)
    al0 = im[..., 3:4]; u = im[..., :3] / np.maximum(al0, 1e-3); fill = np.zeros_like(u); got = np.zeros_like(al0)      # carry the colours past the outline, so no filter sees an edge there
    for s in (2, 6, 18, 60, 160):
        g = cv2.GaussianBlur(im, (0, 0), s); w8 = g[..., 3:4]; t = (1 - got) * np.clip(w8 * 12, 0, 1); fill += g[..., :3] / np.maximum(w8, 1e-3) * t; got += t
    k = np.clip(al0 * 1.6 - .5, 0, 1); u = u * k + (fill / np.maximum(got, 1e-3)) * (1 - k); u = np.clip(u, 0, 1).astype(np.float32)
    if clear: u = np.clip(u + clear * (u - cv2.GaussianBlur(u, (0, 0), 28)), 0, 1)
    if brush: u = u * keep + strokes(np.concatenate([u, np.ones_like(al0)], -1), brush, 8, hard, smooth=1.4)[..., :3] * (1 - keep)          # a fine brush over a sharp picture
    if sharp: u = np.clip(u + sharp * (u - cv2.GaussianBlur(u, (0, 0), 1.0)), 0, 1)
    im = np.concatenate([u * al0, al0], -1).astype(np.float32)
    if ink:
        g = cv2.cvtColor(im[..., :3], cv2.COLOR_RGB2GRAY) + (1 - im[..., 3]) * .9; e = cv2.GaussianBlur(g, (0, 0), 1.0) - .98 * cv2.GaussianBlur(g, (0, 0), 1.9)
        k = np.where(e > .0, 1, 1 + np.tanh((e - .0) * 22))[..., None]; im[..., :3] *= 1 - ink * (1 - np.clip(k, 0, 1)) * (1 - np.array([.10, .06, .14], np.float32))
    c, al = im[..., :3], im[..., 3:4]; add = np.zeros_like(c)
    if glow:
        b = np.clip(c - glowat * al, 0, 1) / (1 - glowat + 1e-3); b = b * c; G = sum(cv2.GaussianBlur(b, (0, 0), glowsize * s) * wt for s, wt in ((.35, .5), (1, .6), (2.6, .55))); add += G * glow * 1.8
    if ray: add += rays(c, al[..., 0], **ray)
    c = 1 - (1 - np.clip(c, 0, 1)) * (1 - np.clip(add, 0, 1)); al = np.clip(np.maximum(al, al + (1 - al) * np.clip(add.max(-1, keepdims=True), 0, 1)), 0, 1)
    u = np.clip(c / np.maximum(al, 1e-3), 0, 1); r = (np.random.default_rng(1).random(u.shape[:2])[..., None] - .5) / 255
    o = Image.fromarray((np.clip(np.concatenate([u + r, al], -1), 0, 1) * 255 + .5).astype('uint8'), 'RGBA')
    if size: o = o.resize(size, Image.LANCZOS)
    if al.min() > .995: o = o.convert('RGB')
    if out.endswith('.png'): o.save(out)
    else: o.save(out, 'WEBP', quality=quality, method=5, alpha_quality=88)
    return o


# ---------------------------------------------------------------- skies
def _noise(w, h, fx, fy, o, seed, wrap=True):
    r = np.random.default_rng(seed); t = np.zeros((h, w), np.float32); amp = 1; tot = 0
    for i in range(o):
        nx, ny = max(2, int(fx * 2 ** i)), max(2, int(fy * 2 ** i)); g = r.random((ny + 3, nx)).astype(np.float32); g = np.concatenate([g, g[:, :3]], 1)
        X, Y = np.meshgrid(np.arange(w, dtype=np.float32) / w * nx + 1, np.arange(h, dtype=np.float32) / h * ny + 1); t += amp * cv2.remap(g, X, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); tot += amp; amp *= .5
    return t / tot


def paint_sky(out, stops, w=1600, h=900, clouds=None, cloudcol='#ffffff', cloudlow=None, cover=.5, soft=.18, cy=(.1, .75), stars=0, disc=None, milky=0, brush=5, seed=1, swirl=0, band=0, bokeh=None, aurora=0, curls=None, quality=80):
    """stops: [(height 0 top..1 foot, colour), ...]; disc=(x, y, radius, colour, glow colour, glow size); swirl bends the
    clouds round themselves, as on a Greek pot."""
    Y = np.linspace(0, 1, h, dtype=np.float32); im = np.stack([np.interp(Y, [s[0] for s in stops], [srgb(s[1])[c] for s in stops]) for c in range(3)], -1)[:, None].repeat(w, 1).astype(np.float32)
    X, YY = np.meshgrid(np.arange(w, dtype=np.float32) / w, Y); asp = w / h
    if band: im += (_noise(w, h, 2, 9, 4, seed + 9)[..., None] - .5) * band
    if disc:
        x, y, r, c, gc, gs = disc; d = np.sqrt(((X - x) * asp) ** 2 + (YY - y) ** 2); im = 1 - (1 - np.clip(im, 0, 1)) * (1 - np.clip(np.exp(-(d / gs) ** 1.1)[..., None] * srgb(gc) * .85, 0, 1)); m = np.clip((r - d) * h / 2 + .5, 0, 1)[..., None]; im = im * (1 - m) + srgb(c) * m
    if milky:
        n = _noise(w, h, 5, 5, 6, seed + 5); t = (YY - .1 - X * .62 + .12 * (n - .5)); g = np.exp(-(t / .16) ** 2) * (n ** 1.6); im += g[..., None] * np.array([.62, .58, .95], np.float32) * milky
    if aurora:
        for i, c in enumerate(('#3df0b0', '#58b8ff', '#b06bff')):
            n = _noise(w, 4, 5, 1, 4, seed + 31 + i)[1]; y0 = .16 + .12 * i + (n - .5)[None] * .5; t = (YY - y0); f = _noise(w, h, 46, 1.2, 3, seed + 41 + i); g = np.where(t > 0, np.exp(-(t / .035) ** 2), np.exp(-(np.abs(t) / .26) ** 1.2)) * (.45 + 1.1 * f) * (.35 + .9 * _noise(w, h, 3, 1, 2, seed + 51 + i)); im = 1 - (1 - np.clip(im, 0, 1)) * (1 - np.clip(g[..., None] * srgb(c) * aurora, 0, 1))
    if clouds:
        fx, fy = clouds; U, V = X.copy(), YY.copy()
        if swirl:
            r = np.random.default_rng(seed + 2)
            for i in range(9):
                cx, c2, rr, tw = r.uniform(0, 1), r.uniform(*cy), r.uniform(.07, .17), r.uniform(2.5, 5.5) * r.choice([-1, 1]) * swirl; dx, dy = (U - cx) * asp, V - c2; q = np.sqrt(dx * dx + dy * dy); a = tw * np.exp(-(q / rr) ** 2); U, V = cx + (dx * np.cos(a) - dy * np.sin(a)) / asp, c2 + dx * np.sin(a) + dy * np.cos(a)
        n0 = _noise(w, h, fx, fy, 6, seed); n = cv2.remap(n0, np.clip(U * w, 0, w - 1).astype(np.float32), np.clip(V * h, 0, h - 1).astype(np.float32), cv2.INTER_CUBIC); e = np.clip((YY - cy[0]) / .12, 0, 1) * np.clip((cy[1] - YY) / .14, 0, 1)
        k = np.clip((n - (1 - cover) * .72 - .12) / soft, 0, 1) * e; up = cv2.GaussianBlur(np.roll(n, 14, 0), (0, 0), 5); lit = np.clip((n - up) * 7 + .55, 0, 1)[..., None]; col = srgb(cloudlow or cloudcol) * (1 - lit) + srgb(cloudcol) * lit; im = im * (1 - k[..., None]) + col * k[..., None]
    im = np.clip(im, 0, 1)
    if curls: im = curled(im, seed=seed, **curls)
    if brush: im = strokes(np.concatenate([im, im[..., :1] * 0 + 1], -1).astype(np.float32), brush, 8, 10)[..., :3]
    if bokeh:
        r = np.random.default_rng(seed + 3); B = np.zeros((h, w, 3), np.float32)
        for i in range(bokeh[0]):
            q = r.uniform(.4, 1) ** 1.5 * bokeh[1] * h; L = np.zeros((h, w, 3), np.float32); cv2.circle(L, (int(r.integers(w)), int(r.beta(1.6, 2.2) * h)), int(q), srgb(bokeh[2][i % len(bokeh[2])]).tolist(), -1, cv2.LINE_AA); B += cv2.GaussianBlur(L, (0, 0), max(1.2, q * .12)) * r.uniform(.12, .42)
        im = 1 - (1 - im) * (1 - np.clip(B, 0, 1))
    if stars:
        r = np.random.default_rng(seed + 7); s = np.zeros((h, w), np.float32)
        for i in range(stars): s[int(r.beta(1, 1.7) * (h - 1)), r.integers(w)] = r.random() ** 3 * .9 + .1
        s = s + cv2.GaussianBlur(s, (0, 0), .8) * 1.6 + cv2.GaussianBlur(s, (0, 0), 3) * 5; im = 1 - (1 - im) * (1 - np.clip(s, 0, 1)[..., None] * np.array([1, .97, .9], np.float32))
    Image.fromarray((np.clip(im + (np.random.default_rng(2).random((h, w, 1)) - .5) / 255, 0, 1) * 255 + .5).astype('uint8')).save(out, 'WEBP', quality=quality, method=5) if not out.endswith('.png') else Image.fromarray((np.clip(im, 0, 1) * 255).astype('uint8')).save(out)
    return im


def curled(im, n=7, cols=('#fff6ea', '#f6b9b4', '#c98fc0'), line='#b46a9a', y=(.12, .62), size=(.05, .12), seed=1, soft=.6, lw=.0032, behind=0):
    """Clouds that end in curls, as on a Greek pot or in a cartoon Olympus: banks of rounds, each with its spiral."""
    h, w = im.shape[:2]; r = np.random.default_rng(seed + 77); S = 2; H, W = h * S, w * S; big = cv2.resize(im, (W, H), interpolation=cv2.INTER_LINEAR); a, b, c = (srgb(k) for k in cols); ln = srgb(line)
    for q in sorted([(r.uniform(*y), r.uniform(-.05, 1.05)) for _ in range(n)]):
        cy, cx = q; s = r.uniform(*size) * (.7 + .8 * (cy - y[0]) / max(.01, y[1] - y[0])); k = int(r.integers(5, 9)); d = r.choice([-1, 1]); C = []
        for i in range(k): t = i / (k - 1); C.append((cx + d * (t - .5) * s * 4.4 * h / w, cy - math.sin(math.pi * t) * s * .55 + r.uniform(-.1, .1) * s, s * (.32 + .6 * math.sin(math.pi * (.18 + .74 * t))) * r.uniform(.85, 1.1), i))
        base = cy + s * .35; m = np.zeros((H, W), np.uint8)
        for (x, yy, rr, i) in C: cv2.circle(m, (int(x * W), int(yy * H)), int(rr * H), 255, -1, cv2.LINE_AA)
        x0, x1 = min(u[0] - u[2] * h / w for u in C), max(u[0] + u[2] * h / w for u in C); cv2.ellipse(m, (int((x0 + x1) / 2 * W), int(base * H)), (int((x1 - x0) * .62 * W), int(s * .2 * H)), 0, 0, 360, 255, -1, cv2.LINE_AA); m[int((base + s * .2) * H):] = 0
        A = (m.astype(np.float32) / 255)[..., None]; g = np.clip((np.arange(H, dtype=np.float32) / H - (cy - s)) / (s * 2.1), 0, 1)[:, None, None]; col = np.where(g < .5, a + (b - a) * g * 2, b + (c - b) * (g * 2 - 1)); fade = np.clip((base + s * .2 - np.arange(H, dtype=np.float32) / H) / (s * soft), 0, 1)[:, None, None]; L = np.broadcast_to(col, big.shape).copy()
        for (x, yy, rr, i) in C:
            if rr < s * .42: continue
            sh = np.zeros((H, W), np.uint8); cv2.circle(sh, (int((x + .012 * d) * W), int((yy + rr * .16) * H)), int(rr * .8 * H), 255, -1, cv2.LINE_AA); q2 = (sh.astype(np.float32) / 255)[..., None] * .22; L = L * (1 - q2) + a * q2; turns = 1.7; P = []
            for u in range(60): t = u / 59; an = (-2.5 if d > 0 else -.64) + d * t * turns * math.tau; ra = rr * (.92 - .8 * t); P.append((x * W + math.cos(an) * ra * H, yy * H + math.sin(an) * ra * H))
            for u in range(59): cv2.line(L, tuple(int(v * 8) for v in P[u]), tuple(int(v * 8) for v in P[u + 1]), ln.tolist(), max(1, int(lw * H * (1.25 - u / 59))), cv2.LINE_AA, 3)
        big = big * (1 - A * fade) + L * A * fade
    return cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA)


def over(sky, main, out, fore=None):
    """Lay the layers over one another, to look at a scene whole."""
    s = Image.open(sky).convert('RGBA'); m = Image.open(main).convert('RGBA'); s = s.resize(m.size, Image.LANCZOS); s.alpha_composite(m)
    if fore and os.path.exists(fore): s.alpha_composite(Image.open(fore).convert('RGBA').resize(m.size, Image.LANCZOS))
    s.convert('RGB').save(out)
