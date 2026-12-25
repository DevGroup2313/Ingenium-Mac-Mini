"""Mirabilia: puts everything together.

python pack.py             writes dist/web/ (index.html and one pack for each place, fetched when one goes there)
python pack.py whole       also writes mirabilia.html, everything in one file, for use without a network

The pictures travel inside scripts as text, so that the app works the same from a disk, from a server and in a frame."""
import base64, json, os, re, sys, glob, shutil

HERE = os.path.dirname(os.path.abspath(__file__)); SRC, PIC, FON = (os.path.join(HERE, d) for d in ('src', 'pictures', 'fonts')); OUT = os.path.join(HERE, 'dist', 'web')
CODE = ['people', 'wardrobe', 'core', 'world', 'game', 'play', 'ui', 'kleos', 'shores', 'thistle', 'bijou', 'begin']
FONTS = [('Marcellus', 400, 'marcellus-400'), ('Philosopher', 400, 'philosopher-400'), ('Philosopher', 700, 'philosopher-700'), ('Almendra', 400, 'almendra-400'), ('Almendra', 700, 'almendra-700'), ('Fredoka', 600, 'fredoka-600'), ('Nunito', '400 500', 'nunito-400'), ('Nunito', '600 800', 'nunito-700')]
uri = lambda p, kind: f'data:{kind};base64,' + base64.b64encode(open(p, 'rb').read()).decode()


def places():
    """A place is ready when it has both of its looks."""
    return [d for d in sorted(os.listdir(PIC)) if all(os.path.exists(os.path.join(PIC, d, f)) for f in ('day.webp', 'night.webp', 'depth.webp', 'move.webp', 'place.json'))]


def pack(id):
    d = os.path.join(PIC, id); o = {k: uri(os.path.join(d, k + '.webp'), 'image/webp') for k in ('day', 'night', 'depth', 'move')}; o['place'] = json.load(open(os.path.join(d, 'place.json'), encoding='utf8')); return json.dumps(o, separators=(',', ':'), ensure_ascii=False)


def thumbs(ids):
    from PIL import Image
    import io
    o = {}
    for i in ids:
        o[i] = {}
        for k in ('day', 'night'):
            im = Image.open(os.path.join(PIC, i, k + '.webp')).convert('RGB'); W, H = im.size; u = json.load(open(os.path.join(PIC, i, 'place.json'), encoding='utf8')).get('thumb', .5); s = int(H * .84); x = int(min(max(u * W - s / 2, 0), W - s)); b = io.BytesIO(); im.crop((x, int(H * .02), x + s, int(H * .02) + s)).resize((300, 300), Image.LANCZOS).save(b, 'WEBP', quality=80, method=6); o[i][k] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
    return o


def shorten(s):
    """Comments and line breaks that nobody needs; strings are left alone."""
    out = []; i = 0; n = len(s); q = None
    s = re.sub(r"^'use strict';\n", '', s, flags=re.M); return re.sub(r'\n\s+', '\n', re.sub(r'[ \t]{2,}//[^\n]*(?=\n)', '', s))


def build(whole=False):
    ids = places(); css = open(os.path.join(SRC, 'style.css'), encoding='utf8').read(); fonts = '\n'.join(f"@font-face{{font-family:'{f}';font-weight:{w};font-display:swap;src:url({uri(os.path.join(FON, n + '.woff2'), 'font/woff2')}) format('woff2')}}" for f, w, n in FONTS if os.path.exists(os.path.join(FON, n + '.woff2')))
    css = css.replace('/*FONTS*/', fonts); js = "'use strict';\n" + '\n'.join(shorten(open(os.path.join(SRC, c + '.js'), encoding='utf8').read()) for c in CODE if os.path.exists(os.path.join(SRC, c + '.js')))
    cred = os.path.join(HERE, 'credits.html'); head = f"window.READY={json.dumps(ids)};window.THUMBS={json.dumps(thumbs(ids), separators=(',', ':'))};window.CREDITS={json.dumps(open(cred, encoding='utf8').read() if os.path.exists(cred) else '', ensure_ascii=False)};"; safe = lambda t: t.replace('</script', '<\\/script'); page = open(os.path.join(SRC, 'index.html'), encoding='utf8').read().replace('/*STYLE*/', css)
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(os.path.join(OUT, 'packs'))
    P = {i: pack(i) for i in ids}
    for i, t in P.items(): open(os.path.join(OUT, 'packs', i + '.js'), 'w', encoding='utf8').write(f"MIRA.pack({json.dumps(i)},{t});")
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(page.replace('<!--SCRIPTS-->', f'<script>{safe(head)}</script>\n<script>{safe(js)}</script>')); print(len(ids), 'places:', ' '.join(ids)); print('web', round(os.path.getsize(os.path.join(OUT, 'index.html')) / 1e6, 2), 'MB and packs of', [round(len(t) / 1e6, 2) for t in P.values()], 'MB')
    if whole:
        t = page.replace('<!--SCRIPTS-->', '\n'.join(f'<script type="application/json" id="pack-{i}">{safe(t)}</script>' for i, t in P.items()) + f'\n<script>{safe(head)}</script>\n<script>{safe(js)}</script>'); f = os.path.join(HERE, 'mirabilia.html'); open(f, 'w', encoding='utf8').write(t); print('whole', round(os.path.getsize(f) / 1e6, 1), 'MB')


if __name__ == '__main__': build('whole' in sys.argv)
