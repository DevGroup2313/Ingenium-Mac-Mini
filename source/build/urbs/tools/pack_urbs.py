"""Assemble the walkable Babylon's page (Urbs).

python3 -I pack_urbs.py --mode files|app --out DIR [--stills DIR] [--grade nopurple] [--people DIR]

files : DIR/index.html with the code in it and DIR/data/ beside it (the city's buffers gzipped as .dat, its textures, its stills),
        for a preview whose files are published with it; the page keeps only what a frame gives (no doctype, html, head or body)
app   : one whole document, DIR/babylon_urbs_app.html, everything inside it (buffers as base64 of their gzip, pictures as data:
        URIs), for an app to carry and open in a frame of its own, as it opens the street of Babylon today (window.STREET_EMBED,
        and {street: 'close'} / {street: 'look'} between the two)
--grade nopurple (with --np DIR, the folder of the app's own purple check, no_purple.py): the copy for an app that shows no purple.
        The page asks for its grade (window.STREET_GRADE), so the city's last step turns purple's hues to blue or grey wherever they
        would be seen: in each surface after the curve, after the haze, and once more over the finished picture (the glows laid over
        it and the softened edges included). Its textures are only ever seen through that grade. Its stills, shown as they are, are
        the ones drawn with the grade (DIR/still_day.png and still_night.png, from ?grade=nopurple), graded again here and kept
        without loss (WebP), since saving a JPEG stirs a dark navy across purple's edge; the app's own check must find none in them.

--people DIR: the townspeople, each a GLB (its figure, skeleton and loops, packed with meshopt) with its note beside it (NAME.glb and
        NAME.json, as tools in the people's own build write them); carried in the page as window.URBS_PEOPLE (the GLBs in base64,
        each walk's pace from its note). A name the city's cast (CAST in urbs.js) has no GLB for is left out of the street.

The bundle (web/dist/urbs.js) must be built first (esbuild). The city's buffers come from tools/export_city.py, prep_city.py,
palm_plantcatalog.py (8.75: the palms, in place of lod_palms.py's), tools/sky/export_sky.py and tools/sky/night_sky.py (out/), its
textures from tools/prep_tex.py, prep_ground.py and palm_plantcatalog.py (assets/web/), its clouds from tools/sky/export_sky.py and
its Milky Way and moon from tools/sky/night_sky.py (assets/web/sky/).
"""
import argparse, base64, gzip, hashlib, io, json, os, re, shutil, sys

NPC = None                                              # the app's own purple check (no_purple.py), loaded with --np


def np_shown(a, extra=0.0):
    """pixels (H x W x 3, 0..255) as the city's last step shows them in the copy without purple: the indigo side turned to a clear
    blue with the same strongest and weakest channels, the mauve side to its own grey, with the margin the city's grade uses (extra
    widens it, in degrees, and turns the blue that much further from purple)"""
    import numpy as np
    s = a.astype(np.float64) / 255
    mx, mn = s.max(-1), s.min(-1)
    c = mx - mn
    r, g, b = s[..., 0], s[..., 1], s[..., 2]
    safe = np.where(c > 1e-9, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    m = 62.0 / np.maximum(c * 255, 1)                       # rounding each channel by half a step turns a hue by up to 60/c degrees
    lo, hi = 229.0 - m - extra, 333.0 + m + extra
    ss = lambda e0, e1, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - e0) / (e1 - e0), 0, 1))
    act = (c * 255 >= 2) & (h >= lo - 5) & (h <= hi + 5)
    ind = act & (h < 290)
    mau = act & (h >= 290)
    blue = np.stack([mn, mn + (26.0 + extra) / 60.0 * c, mx], -1)
    w = ss(lo - 5, lo, h)[..., None]
    out = s.copy()
    out[ind] = (s * (1 - w) + blue * w)[ind]
    l = (s @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
    w2 = (1 - ss(hi, hi + 5, h))[..., None]
    out[mau] = (s * (1 - w2) + l * w2)[mau]
    return np.clip(np.round(out * 255), 0, 255).astype(np.uint8)


HERE = os.path.dirname(os.path.abspath(__file__))
U = os.path.dirname(HERE)
WEB = os.path.join(U, 'web')
OUTD = os.path.join(U, 'out')
TEX = os.path.join(U, 'assets', 'web')
TREES = os.path.join(TEX, 'trees')                     # tools/prep_trees.py: the trees' bark and leaf sheets
MIME = {'.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png'}
BUFS = (('json', 'city_web.json', 'city_web.json.dat'), ('city', 'city_web.bin', 'city_web.dat'),
        ('palms', 'palms.bin', 'palms.dat'), ('sky', 'sky_day.rgbe', 'sky_day.dat'),
        ('treesJson', 'trees.json', 'trees.json.dat'), ('trees', 'trees.bin', 'trees.dat'),
        ('skyClear', 'sky_clear.rgbe', 'sky_clear.dat'), ('skyJson', 'sky_photo.json', 'sky_photo.json.dat'),   # tools/sky/export_sky.py
        ('stars', 'stars.bin', 'stars.dat'), ('nightJson', 'night_sky.json', 'night_sky.json.dat'))            # tools/sky/night_sky.py
SKYD = os.path.join(TEX, 'sky')                        # tools/sky/export_sky.py: the photographed clouds, their light and their cover
SKYS = (('c_hi', 'cloud_c_hi.jpg'), ('a_hi', 'cloud_a_hi.jpg'), ('c_lo', 'cloud_c_lo.jpg'), ('a_lo', 'cloud_a_lo.jpg'),
        ('mw', 'milkyway.jpg'), ('moon', 'moon.jpg'))   # tools/sky/night_sky.py: the Milky Way (NASA SVS 4851) and the moon (SVS 4720)
TEXS = (('pla', 'plaster.jpg', 'image/jpeg'), ('plaN', 'plaster_n.jpg', 'image/jpeg'), ('lim', 'lime.jpg', 'image/jpeg'),
        ('limN', 'lime_n.jpg', 'image/jpeg'), ('trunk', 'trunk.jpg', 'image/jpeg'),
        ('trunkN', 'trunk_n.jpg', 'image/jpeg'),
        # 8.75: the date palm's crown (tools/palm_plantcatalog.py): its boots and their relief, its stalks, its three leaflets side by side
        ('pCrown', 'palm_crown.jpg', 'image/jpeg'), ('pCrownN', 'palm_crown_n.jpg', 'image/jpeg'),
        ('pStalk', 'palm_stalk.jpg', 'image/jpeg'), ('pLeaf', 'palm_leaf.jpg', 'image/jpeg'),
        ('wood', 'wood.jpg', 'image/jpeg'),
        ('woodN', 'wood_n.jpg', 'image/jpeg'), ('bri', 'brick.jpg', 'image/jpeg'),
        ('briN', 'brick_n.jpg', 'image/jpeg'), ('gla', 'ishtar.png', 'image/png'), ('glaN', 'ishtar_n.png', 'image/png'),
        ('pav', 'pave.jpg', 'image/jpeg'), ('pavN', 'pave_n.jpg', 'image/jpeg'), ('ear', 'earth.jpg', 'image/jpeg'),
        ('earN', 'earth_n.jpg', 'image/jpeg'), ('soi', 'soil.jpg', 'image/jpeg'), ('soiN', 'soil_n.jpg', 'image/jpeg'),
        ('gra', 'grass.jpg', 'image/jpeg'))                  # tools/prep_ground.py: the floors
SEARCH = ('A live 3D city of ancient Babylon to walk through by day or by night: the blue Ishtar Gate with its lions and dragons, the '
          'Processional Way, the river quay with its boats, terraced gardens, palms and the great stepped tower. Drag to look, walk '
          'with the keys or a touch pad, tap the ground to go there, or jump to a place. An open-world historical city explorer.')


def gz(b):
    return gzip.compress(b, 9, mtime=0)


def people_block(d):
    """the townspeople as the page carries them: <script>window.URBS_PEOPLE={glb:{name:"base64"},pace:{name:metres a second}}</script>"""
    glb, pace = [], []
    for f in sorted(os.listdir(d)):
        n, e = os.path.splitext(f)
        if e != '.glb' or not re.fullmatch(r'[a-z][a-z0-9_]*', n):
            continue
        note = os.path.join(d, n + '.json')
        if not os.path.exists(note):
            sys.exit('pack_urbs.py: %s has no note beside it (%s)' % (f, note))
        b = open(os.path.join(d, f), 'rb').read()
        if b[:4] != b'glTF':
            sys.exit('pack_urbs.py: %s is not a GLB' % f)
        clips = json.load(open(note)).get('clips', {})
        glb.append('%s:"%s"' % (n, base64.b64encode(b).decode('ascii')))
        pace.append('%s:%s' % (n, json.dumps(float((clips.get('walk') or {}).get('pace') or 0))))
        print('  the townsperson %s: %d KB, loops %s' % (n, len(b) // 1024, ', '.join(sorted(clips))))
    if not glb:
        sys.exit('pack_urbs.py: no townspeople in %s' % d)
    return '<script>window.URBS_PEOPLE={glb:{%s},pace:{%s}};</script>' % (','.join(glb), ','.join(pace))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=('files', 'app'), required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--stills', help='folder with still_day.jpg and still_night.jpg')
    ap.add_argument('--grade', choices=('nopurple',), help='app mode: the copy for an app that shows no purple')
    ap.add_argument('--np', help='with --grade nopurple: the folder holding the app\'s own purple check (no_purple.py)')
    ap.add_argument('--people', help='folder of the townspeople: NAME.glb with NAME.json beside each')
    a = ap.parse_args()
    if a.grade:
        if a.mode != 'app' or not a.np or not os.path.exists(os.path.join(a.np, 'no_purple.py')):
            sys.exit('pack_urbs.py: --grade nopurple is for app mode, with --np naming the folder of no_purple.py')
        global NPC
        sys.path.insert(0, os.path.abspath(a.np))
        import no_purple as NPC_
        NPC = NPC_
    html = open(os.path.join(WEB, 'index.html'), encoding='utf-8').read()
    js = open(os.path.join(WEB, 'dist', 'urbs.js'), encoding='utf-8').read()
    assert '</script' not in js.lower(), 'the bundle would close its own script tag'
    tag = '<script type="module" src="src/urbs.js"></script>'
    assert html.count(tag) == 1 and html.count('<!--DATA-->') == 1
    # the city's words in eight languages (Ingenium 8.91): a plain script before the data, so the veil reads in the app's language at once
    wtag = '<script src="src/words.js"></script>'
    words = open(os.path.join(WEB, 'src', 'words.js'), encoding='utf-8').read()
    assert '</script' not in words.lower() and '<!--' not in words, 'the words would close their own script tag'
    assert html.count(wtag) == 1 and html.index(wtag) < html.index('<!--DATA-->')
    html = html.replace(wtag, '<script>\n' + words + '\n</script>')
    os.makedirs(a.out, exist_ok=True)
    folk = people_block(a.people) if a.people else ''
    stills = {}
    if a.stills:
        for l in ('day', 'night'):
            p = os.path.join(a.stills, 'still_%s.jpg' % l)
            if os.path.exists(p):
                stills[l] = p
    if a.mode == 'files':
        dd = os.path.join(a.out, 'data')
        os.makedirs(dd, exist_ok=True)
        for _, src, dst in BUFS:
            open(os.path.join(dd, dst), 'wb').write(gz(open(os.path.join(OUTD, src), 'rb').read()))
        for _, f, _ in TEXS:
            shutil.copy(os.path.join(TEX, f), dd)
        sd = os.path.join(dd, 'sky'); os.makedirs(sd, exist_ok=True)
        for _, f in SKYS:
            shutil.copy(os.path.join(SKYD, f), sd)
        td = os.path.join(dd, 'trees'); os.makedirs(td, exist_ok=True)
        for f in sorted(os.listdir(TREES)):
            shutil.copy(os.path.join(TREES, f), td)
        for l, p in stills.items():
            shutil.copy(p, os.path.join(dd, 'still_%s.jpg' % l))
        page = html.replace('<!--DATA-->', folk).replace('<!--HEAD-->', '<meta name="claude:search" content="%s">' % SEARCH)
        page = page.replace(tag, '<script>\n' + js + '\n</script>')
        # a preview's frame gives the document round it: keep the title, the style, the markup and the script
        page = re.sub(r'<!doctype html>\s*', '', page, flags=re.I)
        page = re.sub(r'</?html[^>]*>\s*|</?head>\s*|</?body>\s*|<meta charset="utf-8">\s*|<meta name="viewport"[^>]*>\s*', '', page)
        out = os.path.join(a.out, 'index.html')
        open(out, 'w', encoding='utf-8').write(page)
        files = [os.path.join(r, n) for r, _, fs in os.walk(dd) for n in fs]
        tot = sum(os.path.getsize(f) for f in files) + os.path.getsize(out)
        print('page %.0f KB; with its files %.2f MB (%d files in data/)' % (os.path.getsize(out) / 1024, tot / 1048576, len(files)))
        return
    # app: one document. Each block has a name of its own (a picture set named as a buffer would hide it: the city then cannot start)
    names = [n for n, _, _ in BUFS] + ['tex', 'treePics', 'clouds', 'stills']
    assert len(names) == len(set(names)), 'two blocks of URBS_DATA share a name: %s' % names
    parts = []
    for name, src, _ in BUFS:
        parts.append('%s:"%s"' % (name, base64.b64encode(gz(open(os.path.join(OUTD, src), 'rb').read())).decode('ascii')))

    def uri(key, path, mime):
        return '%s:"data:%s;base64,%s"' % (key, mime, base64.b64encode(open(path, 'rb').read()).decode('ascii'))

    def still_np(l):
        """a still for the copy that shows no purple: drawn with the grade, graded once more, kept without loss"""
        from PIL import Image
        import numpy as np
        p = os.path.join(a.stills, 'still_%s.png' % l)
        if not os.path.exists(p):
            sys.exit('pack_urbs.py: --grade nopurple needs %s (the still drawn with ?grade=nopurple)' % p)
        im = Image.fromarray(np_shown(np.asarray(Image.open(p).convert('RGB'))), 'RGB')
        buf = io.BytesIO(); im.save(buf, 'WEBP', lossless=True, quality=100, method=6); b = buf.getvalue()
        n, seen = NPC.purple_pixels(b)
        if n:
            sys.exit('pack_urbs.py: the %s still keeps %d purple pixels' % (l, n))
        print('  the %s still: no purple in its %d pixels (WebP without loss, %d KB)' % (l, seen, len(b) // 1024))
        return '%s:"data:image/webp;base64,%s"' % (l, base64.b64encode(b).decode('ascii'))
    tex = [uri(k, os.path.join(TEX, f), mt) for k, f, mt in TEXS]
    st = [still_np(l) for l in ('day', 'night')] if a.grade == 'nopurple' else [uri(l, p, 'image/jpeg') for l, p in stills.items()]
    tj = json.load(open(os.path.join(OUTD, 'trees.json')))
    tr = [uri(k, os.path.join(TREES, f), MIME[os.path.splitext(f)[1]]) for k, f in sorted(tj['tex'].items())]
    sk = [uri(k, os.path.join(SKYD, f), 'image/jpeg') for k, f in SKYS]
    data = '<script>window.URBS_DATA={%s,tex:{%s},treePics:{%s},clouds:{%s},stills:{%s}};</script>' % (
        ','.join(parts), ','.join(tex), ','.join(tr), ','.join(sk), ','.join(st)) + folk
    head = '<meta name="description" content="%s">' % SEARCH
    if a.grade == 'nopurple':
        head += '\n<script>window.STREET_GRADE="nopurple";</script>'
    page = html.replace('<!--DATA-->', data).replace('<!--HEAD-->', head).replace(tag, '<script>\n' + js + '\n</script>')
    name = 'babylon_urbs_app%s.html' % ('_nopurple' if a.grade else '')
    out = os.path.join(a.out, name)
    raw = page.encode('utf-8')
    open(out, 'wb').write(raw)
    print('%s: %d bytes (%.2f MB), sha256 %s' % (name, len(raw), len(raw) / 1048576, hashlib.sha256(raw).hexdigest()))


if __name__ == '__main__':
    main()
