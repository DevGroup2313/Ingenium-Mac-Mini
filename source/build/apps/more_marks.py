# 8.39 (8 December 2026): Phaistos's Phi and Nexus's knot in planes at depth, as Ingenium draws her other apps' seals.
# Usage:  python3 -I more_marks.py path/to/a/Nexus/repository [--out a/folder]
# Her words (7 December 2026): "The Nexus and Phaistos logos are not animated on the Lector page and are entirely missing the sway of the
# other 6 apps and the popped out animated 3D look and effect that the other apps inside of Ingenium have, please make the fix."
# Found: 8.36 carried each of the two as one flat picture (builtin/phaistos_mark.json and nexus_mark.json, one layer at depth 0). Its sway
# turned a flat card: nothing of it stood forward and no edge showed, where Carpe Diem, The Forge, Ingenium, Inkwell, Lakay and Clavis
# stand in four to sixteen planes. Now each stands in planes at depth, as they do (Lector, Fabrica and Ingenia draw every app's planes):
#   Phaistos: the Carved Phi as Phaistos itself builds it in depth (Ingenium's own copy of its layers, apps/phaistos_logo_layers.json, taken from Phaistos's logos3.json): the letter's edge in six planes behind
#     it, the bowl, the stem's sides in four planes and the stem standing proud of the bowl. The bowl and the stem are cut from the gold
#     Phi that Ingenium carries now (its seal), so it keeps the gold she knows; the edge and the stem's sides are that gold, darker, as a
#     metal's sides are. Its depths are half as deep again as Phaistos's own, so that the letter stands near the depth of Ingenium's own
#     seals (a quarter of the width, back to front) and still reads as a letter, not a block.
#   Nexus: the gold knot (art/logo/1024/knot-plain-<day|night>.png), its edge in four planes behind it (the knot darkened, at Lakay's
#     edge depths), and its sapphire (the knot with it, less the knot without it) standing forward of the knot, as Lakay's pearl stands
#     forward of its shell.
# The seals, the pictures laid flat for the papers, the Word files and Storage, are kept as they are.
import base64, io, json, os, re, sys

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
BI = os.path.join(HERE, "builtin")
SIZE = 256          # each plane, as Lakay's are carried
PHI_DEPTH = 1.5     # Phaistos's own depths, half as deep again (see above)
KNOT_EDGE = [-0.07, -0.0525, -0.035, -0.0175]   # Lakay's edge, in four planes behind its face
SAPPHIRE_Z = 0.14   # the sapphire forward of the knot

PHI_EDGE = "gold"    # the edge and the stem's sides in the Phi's own gold, darkened ("phaistos": Phaistos's two browns)

args = [a for a in sys.argv[1:]]
opts = {"--out": BI}
for flag in ("--out", "--phi-depth", "--sapphire-z", "--phi-edge"):  # the last three, for trying other depths and colours
    if flag in args:
        i = args.index(flag)
        opts[flag] = args[i + 1]
        del args[i:i + 2]
if len(args) != 1:
    sys.exit("usage: python3 -I more_marks.py path/to/a/Lares/repository (Nexus until 8.51) [--out a/folder]")
nexus_repo, out_dir = args[0], opts["--out"]
PHI_DEPTH = float(opts.get("--phi-depth", PHI_DEPTH))
SAPPHIRE_Z = float(opts.get("--sapphire-z", SAPPHIRE_Z))
PHI_EDGE = opts.get("--phi-edge", PHI_EDGE)


def webp(im, lossless=False):
    buf = io.BytesIO()
    if lossless:
        im.save(buf, "WEBP", lossless=True, method=6)
    else:
        im.save(buf, "WEBP", quality=92, method=6, alpha_quality=100)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def solid(alpha, hexcol):
    """a plane of one colour in the shape of alpha (an L image)"""
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    im = Image.new("RGBA", alpha.size, (r, g, b, 0))
    im.putalpha(alpha)
    return im


def times(a, b):
    """two L masks multiplied"""
    import numpy as np
    return Image.fromarray(((np.asarray(a, dtype="uint16") * np.asarray(b, dtype="uint16")) // 255).astype("uint8")).copy()


def polygons(d):
    """the polygons of an SVG path made only of M, H, V, L and Z (absolute), as Phaistos writes the Phi's stem"""
    if re.search(r"[^MHVLZ0-9.\s,-]", d):
        sys.exit("more_marks.py: the stem's path has commands other than M, H, V, L and Z: %r" % d[:80])
    out, cur, x, y = [], [], 0.0, 0.0
    for cmd, nums in re.findall(r"([MHVLZ])([^MHVLZ]*)", d):
        n = [float(v) for v in re.findall(r"-?[0-9.]+", nums)]
        if cmd == "M":
            if cur:
                out.append(cur)
            x, y = n[0], n[1]
            cur = [(x, y)]
        elif cmd == "H":
            x = n[0]
            cur.append((x, y))
        elif cmd == "V":
            y = n[0]
            cur.append((x, y))
        elif cmd == "L":
            x, y = n[0], n[1]
            cur.append((x, y))
        elif cmd == "Z":
            if cur:
                out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def mask_of(polys, view=120.0, ss=8):
    """the polygons filled, antialiased, at SIZE pixels from a square view of the given width"""
    big = Image.new("L", (SIZE * ss, SIZE * ss), 0)
    dr = ImageDraw.Draw(big)
    k = SIZE * ss / view
    for p in polys:
        dr.polygon([(px * k, py * k) for px, py in p], fill=255)
    return big.resize((SIZE, SIZE), Image.LANCZOS)


def b64png(b64):
    return Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGBA")


# ---------------- Phaistos: the Carved Phi ----------------
P = json.load(open(os.path.join(BI, "phaistos_mark.json"), encoding="utf-8"))
logos = json.load(open(os.path.join(HERE, "phaistos_logo_layers.json"), encoding="utf-8"))   # 27 December 2026: Ingenium's own copy of the Phi's layers
phi = logos["phi"]["layers"]
edges = [l for l in phi if l.get("flat") and float(l["z"]) < 0]
sides = [l for l in phi if l.get("flat") and float(l["z"]) > 0]
faces = [l for l in phi if not l.get("flat")]
if len(edges) < 2 or len(sides) < 2 or len(faces) != 2:
    sys.exit("more_marks.py: the Phi's planes are not as Phaistos wrote them (edge, bowl, stem's sides, stem)")
bowl_z = float(min(faces, key=lambda l: float(l["z"]))["z"])
stem_z = float(max(faces, key=lambda l: float(l["z"]))["z"])
fill = lambda l: re.search(r'fill="(#[0-9a-fA-F]{6})"', l["svg"]).group(1)
edge_col, side_col = fill(edges[0]), fill(sides[0])
stem = mask_of(polygons(re.search(r' d="([^"]+)"', sides[0]["svg"]).group(1)))


def phi_planes(face):
    if face.size != (SIZE, SIZE):
        face = face.resize((SIZE, SIZE), Image.LANCZOS)
    a = face.split()[3]
    st = times(a, stem)                                   # the stem, where the letter is
    ec, sc = edge_col, side_col
    if PHI_EDGE == "gold":                                # the Phi's own gold, as a metal's side is: darker than its face
        import numpy as np
        px = np.asarray(face, dtype="float32")
        on = px[:, :, 3] > 200
        mean = px[on][:, :3].mean(axis=0)
        ec = "#%02x%02x%02x" % tuple(int(v * 0.52) for v in mean)
        sc = "#%02x%02x%02x" % tuple(int(v * 0.66) for v in mean)
    planes = []
    edge = webp(solid(a, ec), lossless=True)
    for l in sorted(edges, key=lambda l: float(l["z"])):  # back to front
        planes.append({"src": edge, "z": round(float(l["z"]) * PHI_DEPTH, 4)})
    bowl = face.copy()                                    # the bowl; under the stem, the stem's side, never a second stem
    bowl.alpha_composite(solid(st, sc))
    planes.append({"src": webp(bowl), "z": round(bowl_z * PHI_DEPTH, 4)})
    side = webp(solid(st, sc), lossless=True)
    for l in sorted(sides, key=lambda l: float(l["z"])):
        planes.append({"src": side, "z": round(float(l["z"]) * PHI_DEPTH, 4)})
    top = face.copy()
    top.putalpha(st)
    planes.append({"src": webp(top), "z": round(stem_z * PHI_DEPTH, 4)})
    return planes


P["layers"] = {"phaistos": phi_planes(b64png(P["seal"]["day"]["b64"])), "phaistosN": phi_planes(b64png(P["seal"]["night"]["b64"]))}

# ---------------- Nexus: the gold knot round its sapphire ----------------
N = json.load(open(os.path.join(BI, "nexus_mark.json"), encoding="utf-8"))
logo = os.path.join(nexus_repo, "art", "logo", "1024")


def knot_planes(dress):
    import numpy as np
    whole = Image.open(os.path.join(logo, "knot-%s.png" % dress)).convert("RGBA")
    plain = Image.open(os.path.join(logo, "knot-plain-%s.png" % dress)).convert("RGBA")
    if whole.size != plain.size:
        sys.exit("more_marks.py: knot-%s.png and knot-plain-%s.png are not the same size" % (dress, dress))
    A, B = np.asarray(whole, dtype="int32"), np.asarray(plain, dtype="int32")
    diff = (np.abs(A - B).sum(axis=2) > 24).astype("uint8") * 255
    ys, xs = np.nonzero(diff)
    if not len(xs):
        sys.exit("more_marks.py: knot-%s.png has no sapphire that knot-plain-%s.png lacks" % (dress, dress))
    # the sapphire alone: the one piece of the difference at its middle (a glint that differs elsewhere on the gold is left out)
    m = Image.fromarray(diff).copy()
    cx, cy = int(np.median(xs)), int(np.median(ys))
    if not m.getpixel((cx, cy)):
        sys.exit("more_marks.py: the middle of the sapphire in knot-%s.png was not found" % dress)
    ImageDraw.floodfill(m, (cx, cy), 128)
    gem = (np.asarray(m) == 128)
    # its antialiased rim, where it meets the open middle of the knot, never the gold
    grown = np.asarray(Image.fromarray(gem.astype("uint8") * 255).filter(ImageFilter.MaxFilter(7))) > 0
    gem = gem | (grown & (B[:, :, 3] < 128))
    ga = Image.fromarray((gem * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8))
    sap = whole.copy()
    sap.putalpha(times(whole.split()[3], ga))
    face = plain.resize((SIZE, SIZE), Image.LANCZOS)
    sap = sap.resize((SIZE, SIZE), Image.LANCZOS)
    dark = np.asarray(face, dtype="float32").copy()
    dark[:, :, :3] *= 0.42                                # the knot's own shading, darkened, for its edge
    edge = webp(Image.fromarray(dark.astype("uint8")))
    planes = [{"src": edge, "z": z} for z in KNOT_EDGE]
    planes.append({"src": webp(face), "z": 0.0})
    planes.append({"src": webp(sap), "z": SAPPHIRE_Z})
    return planes


N["layers"] = {"nexus": knot_planes("day"), "nexusN": knot_planes("night")}

os.makedirs(out_dir, exist_ok=True)
for name, mark in (("phaistos_mark.json", P), ("nexus_mark.json", N)):
    path = os.path.join(out_dir, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(mark, f)
    lay = mark["layers"]
    print("%s: %s (%d bytes)" % (name, ", ".join("%s in %d planes" % (k, len(v)) for k, v in lay.items()), os.path.getsize(path)))
