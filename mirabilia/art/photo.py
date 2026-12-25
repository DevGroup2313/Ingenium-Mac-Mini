"""Mirabilia: the finish. A render comes in as linear light and goes out as a photograph would: the AgX film curve, a white
point, a little shaping of shadow and light, and a light sharpening. No brush, no blur, no glow, no fog."""
import glob, math, os
import numpy as np, cv2
from PIL import Image

_p = {}


def film(im, look='AgX - Medium High Contrast', view='AgX', display='sRGB'):
    """Linear light to the screen, through Blender's own film profile. im is (h, w, 3) float32."""
    import PyOpenColorIO as O
    k = (look, view, display)
    if k not in _p:
        import importlib.util
        d = os.path.dirname(importlib.util.find_spec('bpy').origin); d = d if os.path.isdir(d + '/5.3') else os.path.dirname(d)
        f = (glob.glob(d + '/**/config.ocio', recursive=True) or glob.glob(os.path.dirname(d) + '/bpy/**/config.ocio', recursive=True))[0]; c = O.Config.CreateFromFile(f)
        t = O.DisplayViewTransform(src='Linear Rec.709', display=display, view=view, looksBypass=False); v = O.LegacyViewingPipeline(); v.setDisplayViewTransform(t)
        if look: v.setLooksOverrideEnabled(True); v.setLooksOverride(look)
        _p[k] = v.getProcessor(c, c.getCurrentContext()).getDefaultCPUProcessor()
    a = np.ascontiguousarray(im[..., :3].astype(np.float32)).copy(); _p[k].applyRGB(a); return np.clip(a, 0, 1)


def srgb(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def readhdr(p):
    return cv2.cvtColor(cv2.imread(p, cv2.IMREAD_ANYDEPTH | cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB).astype(np.float32)


# ---------------------------------------------------------------- photographed skies behind the picture
def band(path, top=62, low=-8):
    """The part of a very large sky photograph that a picture can show, kept as half floats on the disc and read a piece at a time."""
    q = path[:-4] + f'_band{top}_{low}.npy'
    if not os.path.exists(q): a = readhdr(path); h = a.shape[0]; b = a[int(h * (90 - top) / 180):int(h * (90 - low) / 180)].astype(np.float16); np.save(q, b); del a
    return np.load(q, mmap_mode='r'), top, low


def backdrop(path, W, H, cam, turn=0.0, tilt=0.0, zoom=1.0, flip=False):
    """The sky behind a picture. cam=(eye, forward, right, up, tan x, tan y). turn puts another part of the horizon behind it,
    tilt lifts or lowers the clouds (degrees), zoom > 1 shows more of the sky than the lens would."""
    _, fw, rt, up, tx, ty = cam; b, top, low = band(path); h, w = b.shape[:2]; u, v = np.meshgrid(((np.arange(W) + .5) / W * 2 - 1) * tx * zoom, (1 - (np.arange(H) + .5) / H * 2) * ty * zoom); u = -u if flip else u; el0 = math.asin(max(-1, min(1, fw[2]))); f = np.array([0, math.cos(el0), math.sin(el0)]); U = np.array([0, -math.sin(el0), math.cos(el0)]); d = f[None, None] + u[..., None] * np.array([1.0, 0, 0]) + v[..., None] * U; n = np.linalg.norm(d, axis=-1); az = np.arctan2(d[..., 0], d[..., 1]); el = np.degrees(np.arcsin(d[..., 2] / n)) - tilt; X = ((az / math.tau + turn / 360) % 1.0) * w; Y = np.clip((top - el) / (top - low), 0, 1) * (h - 1)
    y0, y1 = int(max(0, Y.min() - 3)), int(min(h, Y.max() + 4)); x0 = X[H // 2, 0] if False else (X.min() if X.max() - X.min() < w * .6 else None)
    if x0 is None: X = np.where(X < w / 2, X + w, X); x0 = X.min()
    x0 = int(x0) - 3; x1 = int(X.max()) + 4; ix = np.arange(x0, x1) % w; c = np.asarray(b[y0:y1])[:, ix].astype(np.float32); return cv2.remap(c, (X - x0).astype(np.float32), (Y - y0).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def lens(eye, to, mm, W, H):
    """A camera without Blender: (eye, forward, right, up, tan x, tan y)."""
    e, t = np.asarray(eye, float), np.asarray(to, float); f = (t - e) / np.linalg.norm(t - e); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); u = np.cross(r, f); return e, f, r, u, 18 / mm, 18 / mm * H / W
