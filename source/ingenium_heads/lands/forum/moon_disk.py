"""The full moon as the eye sees it from the Earth, made from NASA's photographic colour map of the Moon (the LROC colour mosaic of the
Lunar Reconnaissance Orbiter's camera, from NASA's Scientific Visualization Studio, CGI Moon Kit, svs.gsfc.nasa.gov/4720): its near side,
north up (turned a little, as the moon stands in the sky), its seas and bright craters in their places, the gentle darkening toward its
edge, a crisp edge. Her words (30 December 2026), of the moon of the first Night skies: "The moon is still wrong and looks smudged"
(that moon was the long exposure's own, blown out to a blur).
    moon(diameter_px, turn_deg=-18, warm=0.06) -> RGBA float array (straight alpha)"""
import math
import numpy as np
from PIL import Image

MAP = "/home/user/tools/assets/moon/lroc_color_2k.jpg"
_MAP = None


def _map():
    global _MAP
    if _MAP is None:
        _MAP = np.asarray(Image.open(MAP).convert("RGB")).astype(np.float32) / 255.0
    return _MAP


def moon(d, turn_deg=-18.0, warm=0.06, ss=4):
    """the disk, d pixels across, drawn at ss times and brought down (a clean edge, no stair-steps)"""
    M = _map(); H, W = M.shape[:2]
    n = int(d * ss); c = (n - 1) / 2.0
    ys, xs = np.mgrid[0:n, 0:n].astype(np.float32)
    u = (xs - c) / (n / 2.0); v = (c - ys) / (n / 2.0)
    t = math.radians(turn_deg); ur = u * math.cos(t) - v * math.sin(t); vr = u * math.sin(t) + v * math.cos(t)
    r2 = ur * ur + vr * vr; inside = r2 <= 1.0
    z = np.sqrt(np.clip(1.0 - r2, 0.0, 1.0))
    lat = np.degrees(np.arcsin(np.clip(vr, -1, 1))); lon = np.degrees(np.arctan2(ur, z))
    px = np.clip((lon / 360.0 + 0.5) * W, 0, W - 1.001); py = np.clip((0.5 - lat / 180.0) * H, 0, H - 1.001)
    x0 = np.floor(px).astype(int); y0 = np.floor(py).astype(int); fx = (px - x0)[..., None]; fy = (py - y0)[..., None]
    x1 = np.minimum(x0 + 1, W - 1); y1 = np.minimum(y0 + 1, H - 1)
    alb = M[y0, x0] * (1 - fx) * (1 - fy) + M[y0, x1] * fx * (1 - fy) + M[y1, x0] * (1 - fx) * fy + M[y1, x1] * fx * fy
    # the full moon is nearly as bright at its edge as at its middle (the opposition surge): a little darkening only
    lit = (0.78 + 0.22 * np.power(z, 0.5))[..., None]
    rgb = alb * lit
    lum = rgb.mean(axis=2, keepdims=True)
    rgb = lum + (rgb - lum) * 0.35                                   # the colours of the map softened toward the moon's pale grey
    rgb = rgb * np.array([1.0 + warm, 1.0 + warm * 0.55, 1.0 - warm * 0.4])
    hi = np.percentile(rgb[inside].mean(axis=1), 99.0)
    rgb = np.clip(rgb * (0.97 / max(hi, 1e-4)), 0, 1)
    a = inside.astype(np.float32)[..., None]
    rgba = np.concatenate([rgb * a, a], axis=2)                      # premultiplied while it is brought down
    im = Image.fromarray((rgba * 255 + 0.5).astype(np.uint8), "RGBA").resize((int(d), int(d)), Image.LANCZOS)
    out = np.asarray(im).astype(np.float32) / 255.0
    al = out[..., 3:4]; col = np.where(al > 1e-4, out[..., :3] / np.maximum(al, 1e-4), 0.0)
    return np.concatenate([np.clip(col, 0, 1), al], axis=2)


def fill_hole(img, mask, levels=7):
    """the photograph's blown-out moon taken away: the hole filled from the sky round it (a pull-push fill, smooth, no streaks)"""
    I = img.astype(np.float32); m = mask.astype(np.float32)[..., None]
    pyr = [(I * (1 - m), 1 - m)]
    for _ in range(levels):
        a, w = pyr[-1]
        h2, w2 = a.shape[0] // 2, a.shape[1] // 2
        if h2 < 2 or w2 < 2:
            break
        a2 = a[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2, -1).sum(axis=(1, 3)); w_2 = w[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2, -1).sum(axis=(1, 3))
        pyr.append((a2, w_2))
    a, w = pyr[-1]; est = a / np.maximum(w, 1e-6)
    for a, w in reversed(pyr[:-1]):
        up = np.asarray(Image.fromarray(np.clip(est * 255, 0, 255).astype(np.uint8)).resize((a.shape[1], a.shape[0]), Image.BILINEAR)).astype(np.float32) / 255.0
        here = a / np.maximum(w, 1e-6); wt = np.clip(w, 0, 1)
        est = here * wt + up * (1 - wt)
    return I * (1 - m) + est * m
