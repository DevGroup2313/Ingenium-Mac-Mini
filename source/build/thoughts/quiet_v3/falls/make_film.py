"""The filmed water of the Quiet Screen's waterfalls (4.4): from a film of a real waterfall to one grey picture of its frames.
    python3 -I make_film.py FILM.webm [OUT_DIR]      (with film_spec.json beside this file; writes falls.webp and falls.json)
1. The film is read at 30 frames a second, grey (ffmpeg).
2. It is steadied: a grid of patches of the rock round the fall (the fall itself left out) is followed in every frame
   (phase correlation, to a fraction of a point), a shift, turn and scale is fitted to them, and each frame is moved back onto
   the first.
3. The water's column is found row by row, from where the picture keeps changing (the water moves; the rock does not), and
   its edges are smoothed.
4. The water is lifted off the rock: in each row, the rock behind the water is taken as what lies just outside its two edges
   (between them, from one to the other); full water as the brightest the water is there (a high share of it); how much water
   covers each point is how far its brightness lies from the rock's towards full water. Beyond the edges it fades within
   about twenty points (the spray blown off its sides), so that no rock comes with it.
5. The column is set upright (its middle line straight), at the film's own proportions, in a cell 96 points across and
   256 down; the very first and last rows fade (the screen frays the foot itself, where the fall meets the land).
6. A loop: frames at 30 a second; the first twelve are each joined with the frame sixty-four on, a little more of it the
   earlier they are, so that the last leads into the first without a step.
7. The sixty-four cells are laid out in eight columns and eight rows, and kept as one grey WebP picture (grey, so that Phaistos's
   guard against purple has nothing to change), with falls.json: the cells' measures, the loop's length, how wide the film
   is for its height, how wide its foot is, and how far its water falls in one frame."""
import sys, os, json, subprocess, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SP = json.load(open(os.path.join(HERE, "film_spec.json")))
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else HERE
W, H = SP["size"]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", "fps=%d" % SP["fps"], "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                     capture_output=True, check=True).stdout
G = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
# 2. steadied
def pc(p, q):
    p = p - p.mean(); q = q - q.mean(); wy = np.hanning(p.shape[0])[:, None]; wx = np.hanning(p.shape[1])[None]
    A = np.fft.fft2(p * wy * wx); B = np.fft.fft2(q * wy * wx); R = A * np.conj(B); R /= np.abs(R) + 1e-9
    r = np.fft.ifft2(R).real; y, x = np.unravel_index(np.argmax(r), r.shape)
    def sub(c, i, n):
        l, m, h = c[(i - 1) % n], c[i], c[(i + 1) % n]; return (l - h) / (2 * (l - 2 * m + h) + 1e-12)
    dy = sub(r[:, x], y, r.shape[0]); dx = sub(r[y, :], x, r.shape[1])
    if y > p.shape[0] // 2: y -= p.shape[0]
    if x > p.shape[1] // 2: x -= p.shape[1]
    return -(x + dx), -(y + dy), r.max()
st = SP["steady"]; ex = st["leave_out"]; P = 128; boxes = []
for y0 in range(st["rows"][0], st["rows"][1] - P, 64):
    for x0 in range(10, W - P - 10, 64):
        if x0 + P > ex[0] and x0 < ex[2] and y0 + P > ex[1] and y0 < ex[3]: continue
        boxes.append((x0, y0))
ref = G[st["first"]].astype(np.float32); F = []; worst = 0.0
for k in range(st["first"], st["last"] + 1):
    cur = G[k].astype(np.float32); s_, d_ = [], []
    for (x0, y0) in boxes:
        dx, dy, pk = pc(ref[y0:y0 + P, x0:x0 + P], cur[y0:y0 + P, x0:x0 + P])
        if abs(dx) > 50 or abs(dy) > 50: continue
        c = (x0 + P / 2, y0 + P / 2); s_.append(c); d_.append((c[0] + dx, c[1] + dy))
    s_ = np.array(s_); d_ = np.array(d_); keep = np.ones(len(s_), bool)
    for it in range(3):
        A = []; r = []
        for (x, y), (u, v), kp in zip(s_, d_, keep):
            if kp: A += [[x, -y, 1, 0], [y, x, 0, 1]]; r += [u, v]
        aa, bb, tx, ty = np.linalg.lstsq(np.array(A), np.array(r), rcond=None)[0]
        e = np.linalg.norm(np.stack([aa * s_[:, 0] - bb * s_[:, 1] + tx, bb * s_[:, 0] + aa * s_[:, 1] + ty], 1) - d_, axis=1)
        keep = e <= max(np.percentile(e, 75), 0.6)
    worst = max(worst, float(np.median(e)))
    F.append(np.asarray(Image.fromarray(G[k]).transform((W, H), Image.AFFINE, data=(aa, -bb, tx, bb, aa, ty), resample=Image.BICUBIC), np.float32) / 255.0)
F = np.stack(F); print("steadied %d frames on %d patches; the fit's median miss at most %.2f points" % (len(F), len(boxes), worst))
# 3. the column
lp = SP["loop"]; idx = [lp["first"] + lp["step"] * k for k in range(lp["frames"] + lp["join"])]
win = F[lp["first"]:idx[-1] + 1]; M = win.mean(0); SD = win.std(0)
def box(a, ky, kx):
    a = np.apply_along_axis(lambda r: np.convolve(r, np.ones(ky) / ky, "same"), 0, a)
    return np.apply_along_axis(lambda r: np.convolve(r, np.ones(kx) / kx, "same"), 1, a)
S2 = box(SD, 15, 7); M2 = box(M, 15, 7); cs = SP["column"]; ytop, ybot = cs["top"], cs["foot"]; E = []
for y in range(ytop, ybot + 1):
    c0 = cs["centre_top"] + (cs["centre_foot"] - cs["centre_top"]) * (y - ytop) / (ybot - ytop); a0 = int(c0 - 95)
    p = S2[y, a0:int(c0 + 95)] * np.clip((M2[y, a0:int(c0 + 95)] - 0.18) / 0.2, 0, 1); i = int(np.argmax(p)); thr = 0.42 * p[i]; l = r = i
    while l > 0 and p[l - 1] > thr: l -= 1
    while r < len(p) - 1 and p[r + 1] > thr: r += 1
    E.append((y, a0 + l, a0 + r))
E = np.array(E, float)
def sm(v, n): return np.convolve(np.pad(v, n // 2, mode="edge"), np.ones(n) / n, "valid")[:len(v)]
ys, Ls, Rs = E[:, 0], sm(E[:, 1], 41), sm(E[:, 2], 41)
# 4, 5. lifted and set upright
fr = F[idx]; Mn = fr.mean(0); ce = SP["cell"]; CW, CH, HALF = ce["across"], ce["down"], ce["half_width"]
bl = sm(np.array([Mn[int(y), max(0, int(l) - 16):int(l) - 5].mean() for y, l in zip(ys, Ls)]), 31)
br = sm(np.array([Mn[int(y), int(r) + 5:min(W, int(r) + 16)].mean() for y, r in zip(ys, Rs)]), 31)
wt = sm(np.array([np.percentile(fr[:, int(y), int(l):int(r) + 1], 97) for y, l, r in zip(ys, Ls, Rs)]), 31)
v = (np.arange(CH) + 0.5) / CH; yv = ytop + v * (ybot - ytop)
cen = np.interp(yv, ys, (Ls + Rs) / 2); lft = np.interp(yv, ys, Ls); rgt = np.interp(yv, ys, Rs)
blv, brv, wtv = np.interp(yv, ys, bl), np.interp(yv, ys, br), np.interp(yv, ys, wt)
X = cen[:, None] + ((np.arange(CW) + 0.5) / CW * 2 - 1)[None] * HALF; Y = np.repeat(yv[:, None], CW, 1)
x0 = np.clip(np.floor(X).astype(int), 0, W - 2); y0 = np.clip(np.floor(Y).astype(int), 0, H - 2); ax = X - x0; ay = Y - y0
def samp(a): return a[y0, x0] * (1 - ax) * (1 - ay) + a[y0, x0 + 1] * ax * (1 - ay) + a[y0 + 1, x0] * (1 - ax) * ay + a[y0 + 1, x0 + 1] * ax * ay
tl = np.clip((X - lft[:, None]) / np.maximum(rgt - lft, 1)[:, None], 0, 1); Bk = blv[:, None] * (1 - tl) + brv[:, None] * tl
env = np.clip(1 - (np.maximum(lft[:, None] - X, X - rgt[:, None]) + 2.0) / 26.0, 0, 1) ** 1.4
edge = np.clip((1 - v) / 0.015, 0, 1) * np.clip(v / 0.012, 0, 1)
al = np.stack([np.clip((np.clip((samp(f) - Bk) / np.maximum(wtv[:, None] - Bk, 0.10), 0, 1) - 0.05) / 0.95, 0, 1) * env * edge[:, None] for f in fr])
# 6. the loop
N, C = lp["frames"], lp["join"]
loop = np.stack([al[k] * ((k + 0.5) / C) + al[k + N] * (1 - (k + 0.5) / C) if k < C else al[k] for k in range(N)])
# 7. the picture and its measures
AC = SP["atlas_columns"]; AR = (N + AC - 1) // AC; atlas = np.zeros((AR * CH, AC * CW), np.float32)
for k in range(N):
    r, c = divmod(k, AC); atlas[r * CH:(r + 1) * CH, c * CW:(c + 1) * CW] = loop[k]
Image.fromarray((np.clip(atlas, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(out, "falls.webp"), "WEBP", quality=SP["webp_quality"], method=6)
foot = (Rs - Ls)[int(0.9 * len(Rs)):].mean() / 2 / HALF
meta = {"n": N, "ac": AC, "ar": AR, "cw": CW, "ch": CH, "loop": round(N * lp["step"] / SP["fps"], 4),
        "hc": round(HALF / (ybot - ytop), 5), "fw": round(float(foot), 4), "dv": SP["fall_per_frame"],
        "film": {"title": SP["title"], "author": SP["author"], "licence": SP["licence"], "page": SP["page"]}}
json.dump(meta, open(os.path.join(out, "falls.json"), "w"), indent=1)
print("falls.webp %d KB; %s" % (os.path.getsize(os.path.join(out, "falls.webp")) // 1024, json.dumps({k: meta[k] for k in meta if k != "film"})))
