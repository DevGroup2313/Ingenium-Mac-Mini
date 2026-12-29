"""The foliage pictures the Forum's trees are built from (each tree is thousands of small cards cut out of these, never a smooth mass):
  cypress_spray.png  an Italian cypress's flattened sprays of tiny scale leaves, branching, dark green, lit at their tips
  pine_tuft.png      a stone pine's needles in tufts, radiating, grey green, a few lighter tips
RGBA, 1024 by 1024, the leaves opaque and the gaps clear.      python3 foliage_tex.py <out folder>"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
N = 1024


def cypress():
    R = random.Random(3); im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    greens = [(26, 44, 22), (32, 52, 26), (38, 60, 30), (44, 68, 34), (30, 48, 28), (52, 76, 38)]

    def spray(x, y, ang, length, width, depth):
        steps = int(length / 5)
        for k in range(steps):
            t = k / max(1, steps - 1)
            px = x + math.cos(ang) * length * t; py = y - math.sin(ang) * length * t
            w = width * (1.0 - 0.7 * t)
            for _ in range(2):      # scale leaves along the stem, overlapping
                ox, oy = R.uniform(-w, w) * 0.5, R.uniform(-w, w) * 0.5; r = R.uniform(2.6, 5.2) * (1.0 - 0.45 * t)
                c = R.choice(greens); hi = 1.0 + 0.35 * t * R.random()
                d.ellipse((px + ox - r, py + oy - r * 0.8, px + ox + r, py + oy + r * 0.8), fill=(int(c[0] * hi), int(c[1] * hi), int(c[2] * hi), 255))
            if depth > 0 and k % 4 == 2 and t < 0.85:
                for s in (-1, 1):
                    spray(px, py, ang + s * R.uniform(0.45, 0.8), length * R.uniform(0.32, 0.5), width * 0.7, depth - 1)
    for i in range(5):       # a few sprays from the card's foot, fanned, kept well inside its edges (a cut edge would show)
        spray(N * (0.5 + R.uniform(-0.08, 0.08)), N * 0.9, math.pi / 2 + (i - 2) * 0.32 + R.uniform(-0.08, 0.08), N * R.uniform(0.36, 0.46), 18, 2)
    a = im.split()[3]; m = Image.new("L", (N, N), 0); md = ImageDraw.Draw(m); md.ellipse((N * 0.04, N * 0.02, N * 0.96, N * 0.98), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(N * 0.02)); from PIL import ImageChops; im.putalpha(ImageChops.multiply(a, m))
    im = im.filter(ImageFilter.SMOOTH)
    im.save(os.path.join(OUT, "cypress_spray.png")); print("cypress_spray.png")


def pine():
    R = random.Random(5); im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(70):        # tufts: needles from a point, radiating, a little up-turned
        cx, cy = R.uniform(0.12, 0.88) * N, R.uniform(0.15, 0.85) * N
        n = R.randrange(40, 70); base = R.uniform(0, 2 * math.pi)
        for k in range(n):
            a = base + R.gauss(0, 1.1); L = R.uniform(55, 120)
            x1, y1 = cx + math.cos(a) * L, cy - abs(math.sin(a)) * L * 0.9 - R.uniform(0, 12)
            g = R.uniform(0.75, 1.15); c = (int(46 * g), int(70 * g), int(52 * g), 255)
            d.line((cx, cy, x1, y1), fill=c, width=R.choice((2, 2, 3)))
            if R.random() < 0.25:
                d.line(((cx + x1 * 2) / 3, (cy + y1 * 2) / 3, x1, y1), fill=(int(92 * g), int(112 * g), int(84 * g), 255), width=2)
        d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(52, 40, 30, 255))
    im.save(os.path.join(OUT, "pine_tuft.png")); print("pine_tuft.png")


cypress(); pine()
