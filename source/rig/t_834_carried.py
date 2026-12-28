"""8.34: the page in two forms (build/carried.py). python3 -I rig/t_834_carried.py <a whole master page, such as 8.33's ingenium.html>

The repositories keep the master page with her apps and the Offline Project's demonstrations in files beside it; the apps carry the
page whole. Checked here on a real page: the split leaves the page small and each block empty, naming its files, length and fingerprint;
the whole page comes back byte for byte (inline blocks, blocks carried at the end of the page in their order, texts kept in parts); a
file changed or cut short is refused and nothing is made; an app the page names and does not hold (Phaistos's way in) is made from its
compressed page and carried at the end of the apps' form; the command line gives the same page and fingerprint."""
import base64
import gzip
import hashlib
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "..", "build")
spec = importlib.util.spec_from_file_location("carried", os.path.join(BUILD, "carried.py"))
carried = importlib.util.module_from_spec(spec)
spec.loader.exec_module(carried)

ok_n = bad_n = 0


def ok(cond, what, info=""):
    global ok_n, bad_n
    if cond:
        ok_n += 1
    else:
        bad_n += 1
    print(("PASS " if cond else "FAIL ") + what + ("" if cond else "  " + str(info)[:300]))


def refused(fn, word):
    try:
        fn()
    except SystemExit as e:
        return word in str(e)
    return False


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


page = open(sys.argv[1], encoding="utf-8", newline="").read()
size = len(page.encode("utf-8"))
print("the page: %d bytes" % size)

# ---- the repositories' form ----
small, files = carried.split(page)
fd = dict(files)
ids = [nm[len("carried-"):-len(".txt")] for nm, _ in files]
print("carried:", ", ".join("%s %.1f MB" % (nm, len(t) / 1e6) for nm, t in files))
ok(len(small.encode("utf-8")) < 60 * 1024 * 1024 and len(small.encode("utf-8")) < size - 40e6,
   "the page is small enough to grow (under 60 MiB, 40 MB lighter)", len(small.encode("utf-8")))
ok(all(k in ids for k in ("ing-builtin-cd", "ing-builtin-forge", "ing-builtin-inkwell", "ing-builtin-lakay", "ing-builtin-clavis",
                          "ing-demo-cd", "ing-demo-forge")), "every app of hers and both demonstrations are kept beside the page", ids)
blocks_ok = True
for nm, t in files:
    ident = nm[len("carried-"):-len(".txt")]
    m = re.search(r'<script\b([^>]*\sid="%s"[^>]*)>([^<]*)</script>' % re.escape(ident), small)
    a = m.group(1) if m else ""
    o = re.search(r'<script\b([^>]*\sid="%s"[^>]*)>([^<]*)</script>' % re.escape(ident), page)
    if o and carried._attr(o.group(1), "data-defer") == "#" + carried.TAIL + ident:
        # 8.55: kept at the end of the whole page (an app made from its compressed page, such as Phaistos, Lares and the street of
        # Babylon, or a block tail.py carried there): its place there is empty, and its text is in the block of that name at the end
        o = re.search(r'<script id="%s"([^>]*)>([^<]*)</script>\n' % re.escape(carried.TAIL + ident), page)
    if not (m and m.group(2) == "" and carried._attr(a, "data-defer") == nm and carried._attr(a, "data-side") == nm
            and carried._attr(a, "data-defer-bytes") == str(len(t)) and carried._attr(a, "data-side-sha256") == hashlib.sha256(t.encode()).hexdigest()
            and o and o.group(2) == t):
        blocks_ok = False
        print("   not as it should be:", ident)
ok(blocks_ok, "each block is empty in its place, naming its file, its length and its fingerprint, and the file holds its text exactly")
ok(carried.names(small) == [nm for nm, _ in files], "the page names its files in order")
ok(carried.split(small)[0] == small and carried.split(small)[1] == [], "a page already split is left as it is")

# ---- the apps' form ----
back = carried.whole(small, fd)
ok(back == page, "the whole page comes back byte for byte", (len(back), len(page)))
ok(sha(back) == sha(page), "with the release's own fingerprint", sha(back)[:16])
one = files[0][0]
bad = dict(fd)
bad[one] = bad[one][:1000] + ("A" if bad[one][1000] != "A" else "B") + bad[one][1001:]
ok(refused(lambda: carried.whole(small, bad), "fingerprint"), "a file changed by one letter is refused (its fingerprint), and nothing is made")
cut = dict(fd)
cut[one] = cut[one][:-10]
ok(refused(lambda: carried.whole(small, cut), "length"), "a file cut short is refused (its length)")
gone = dict(fd)
del gone[one]
ok(refused(lambda: carried.whole(small, gone), "not among"), "a file missing is refused")

# ---- texts kept in parts ----
keep = carried.LIMIT
carried.LIMIT = 5 * 1000 * 1000
try:
    small2, files2 = carried.split(page)
finally:
    carried.LIMIT = keep
parts = [nm for nm, _ in files2 if re.search(r"\.\d+\.txt$", nm)]
ok(len(parts) >= 5 and "carried-ing-builtin-cd.5.txt" in parts, "a long text is kept in parts, named one after another", parts[:6])
ok(all(len(t) <= 5 * 1000 * 1000 for _, t in files2), "no part is longer than the limit")
ok(carried.whole(small2, dict(files2)) == page, "and the whole page comes back from the parts, byte for byte")


# ---- the blocks carried at the end of the page (tail.py's form) ----
def tailed(p, ids):
    """tail.py's tail(), without its early return (which the text of modules/r268.js trips): the blocks named moved to the end"""
    moved = []
    for ident in ids:
        m = re.search(r'(<script\b[^>]*\bid="%s"[^>]*>)([^<]*)</script>' % re.escape(ident), p)
        if not m or len(m.group(2)) < 1024 or "data-defer" in m.group(1):
            continue
        rest = re.sub(r'\s+id="%s"' % re.escape(ident), "", m.group(1)[len("<script"):-1])
        p = p[:m.start()] + '<script id="%s"%s data-defer="#ing-tail:%s" data-defer-bytes="%d"></script>' % (ident, rest, ident, len(m.group(2))) + p[m.end():]
        moved.append('<script id="ing-tail:%s"%s>%s</script>\n' % (ident, rest, m.group(2)))
    i = p.rfind("</body>")
    return p[:i] + "".join(moved) + p[i:]


sys.path.insert(0, BUILD)
import tail  # noqa: E402
tp = tailed(page, tail.IDS)
ends = re.findall(r'<script id="ing-tail:([^"]+)"', tp)
print("end blocks in the tailed page:", ends)
small3, files3 = carried.split(tp)
left = re.findall(r'<script id="ing-tail:([^"]+)"', small3)
ok(len(ends) >= 8 and "ing-builtin-cd" not in left and "ingenium-kit-bundle" in left,
   "from the end of the page, her apps and the demonstrations go beside it; the page's own blocks stay there", left)
ok(re.search(r'id="ing-builtin-cd"[^>]*data-side-tail="%d"' % ends.index("ing-builtin-cd"), small3) is not None,
   "a block from the end of the page remembers its place among the others")
ok(carried.whole(small3, dict(files3)) == tp, "the tailed page comes back byte for byte, every block at the end in its order")

# ---- an app the page names and does not hold (Phaistos's way in) ----
tmp = tempfile.mkdtemp(prefix="t834-")
try:
    noise, h = [], b"an invented app"
    for _ in range(4000):   # 128,000 bytes that do not compress, so its text is long enough to be carried every time
        h = hashlib.sha256(h).digest()
        noise.append(h)
    raw = b"<!doctype html><title>An invented app</title><p>" + base64.b64encode(b"".join(noise)) + b"</p>"
    open(os.path.join(tmp, "zz.html.gz"), "wb").write(gzip.compress(raw, mtime=0))
    i = tp.rfind('<script id="ing-tail:')
    first_end = tp.find('<script id="ing-tail:')
    named = tp[:first_end] + '<script type="text/plain" id="ing-builtin-zz" data-carried-from="zz.html.gz"></script>\n' + tp[first_end:]
    ok(refused(lambda: carried.split(named), "no folder"), "an app named and not held needs its folder, or nothing is split")
    small4, files4 = carried.split(named, tmp)
    f4 = dict(files4)
    ok(base64.b64decode(f4.get("carried-ing-builtin-zz.txt", "")) == open(os.path.join(tmp, "zz.html.gz"), "rb").read(),
       "it is made from its compressed page, exactly")
    w4 = carried.whole(small4, f4)
    e4 = re.findall(r'<script id="ing-tail:([^"]+)"', w4)
    ok(e4[-1] == "ing-builtin-zz" and e4[:-1] == ends, "in the apps' form it is carried at the end, after the others", e4)
    ok(re.search(r'<script id="ing-builtin-zz" type="text/plain" data-defer="#ing-tail:ing-builtin-zz" data-defer-bytes="\d+"></script>', w4) is not None,
       "its place names the end of the page, as tail.py writes one")
    s5, f5 = carried.split(w4)
    ok("carried-ing-builtin-zz.txt" in dict(f5) and carried.whole(s5, dict(f5)) == w4,
       "the apps' form split again comes back the same (it is its own fixed point)")
    # a block at the end of the page too small to be carried stays there untouched (8.34's first try took it away)
    open(os.path.join(tmp, "yy.html.gz"), "wb").write(gzip.compress(b"<!doctype html>" + b"y" * 300000, mtime=0))
    named6 = tp[:first_end] + '<script type="text/plain" id="ing-builtin-yy" data-carried-from="yy.html.gz"></script>\n' + tp[first_end:]
    s6, f6 = carried.split(named6, tmp)
    w6 = carried.whole(s6, dict(f6))
    s7, f7 = carried.split(w6)
    ok("carried-ing-builtin-yy.txt" not in dict(f7) and '<script id="ing-tail:ing-builtin-yy"' in s7 and carried.whole(s7, dict(f7)) == w6,
       "a block at the end of the page too small to be carried stays there, untouched")

    # ---- written into a folder, and the command line ----
    d = os.path.join(tmp, "repo")
    os.makedirs(d)
    open(os.path.join(d, "carried-ing-builtin-old.txt"), "w").write("an app no longer carried")
    open(os.path.join(d, "ingenium.html"), "w", encoding="utf-8", newline="").write(small)
    carried.write(d, files)
    ok(not os.path.exists(os.path.join(d, "carried-ing-builtin-old.txt")), "a carried file no longer named is taken away")
    t0 = os.path.getmtime(os.path.join(d, files[0][0]))
    carried.write(d, files)
    ok(os.path.getmtime(os.path.join(d, files[0][0])) == t0, "a file already as it should be is left untouched")
    ok(carried.whole(small, d) == page, "the whole page from the folder, byte for byte")
    tool = os.path.join(BUILD, "carried.py")
    r = subprocess.run([sys.executable, "-I", tool, "sha", os.path.join(d, "ingenium.html")], capture_output=True, text=True)
    ok(r.returncode == 0 and r.stdout.strip() == sha(page), "carried.py sha gives the whole page's fingerprint", r.stdout + r.stderr)
    r = subprocess.run([sys.executable, "-I", tool, "whole", os.path.join(d, "ingenium.html"), os.path.join(tmp, "w.html")], capture_output=True, text=True)
    ok(r.returncode == 0 and open(os.path.join(tmp, "w.html"), encoding="utf-8", newline="").read() == page, "carried.py whole writes it", r.stderr)
    r = subprocess.run([sys.executable, "-I", tool, "check", os.path.join(d, "ingenium.html")], capture_output=True, text=True)
    ok(r.returncode == 0, "carried.py check finds every file there and whole", r.stderr)
    with open(os.path.join(d, files[1][0]), "a") as f:
        f.write("A")
    r = subprocess.run([sys.executable, "-I", tool, "check", os.path.join(d, "ingenium.html")], capture_output=True, text=True)
    ok(r.returncode != 0 and "length" in (r.stdout + r.stderr), "and refuses a file changed since", r.stdout + r.stderr)
    plain = os.path.join(tmp, "plain.html")
    open(plain, "w").write("<html><body>no carried blocks</body></html>")
    r = subprocess.run([sys.executable, "-I", tool, "whole", plain, os.path.join(tmp, "p2.html")], capture_output=True, text=True)
    ok(r.returncode == 0 and open(os.path.join(tmp, "p2.html")).read() == open(plain).read(), "a page that names no carried file is copied as it is")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print("%d passed, %d failed" % (ok_n, bad_n))
sys.exit(1 if bad_n else 0)
