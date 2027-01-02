"""make_r473.py GOLD_DIR SILVER_DIR OUT.js : Fabrica's loom, hand press and tower of floors, beside the tree of your versions
(Ingenium 9.18, 1 January 2027).

The owner's words (1 January 2027): "I approve of all the previews for Fabrica's 3D instruments, I want you to build the loom, the hand
press, and the tower of floors into the app in addition to the Fabrica tree." And: "I want all of the 3D instruments to be interactive and
clickable everywhere and animated and responsive to clicks and hovers." And of the metal: "All of the instruments need to match and have
the same gold colour and be changeable from gold to silver on the 3D header card."

GOLD_DIR and SILVER_DIR: the renders of previews/fabrica_layers.py (loom_<look>/, press_<look>/ and tower_<look>/, each with meta.json),
made with ING_METAL=gold and without it. The choice is kept with the app's choices (state.fabricaInst) and on the device (localStorage
"ing-fabrica-inst"); the tree stays the first choice, and while another is chosen the tree is hidden and stops drawing (patch_r294_choice.py).
The Gold and Silver choice is the app's one (window.IngMetal, the event "ing-metal"); the customising panel lists the four
(window.IngHeadOpts.fabrica, read by modules/r459.js)."""
import base64, io, json, os, sys
import numpy as np
from PIL import Image, ImageFilter
G, SV, OUT = sys.argv[1:4]
Q = int(os.environ.get('FQ', '86'))
NAMES, LOOKS, METALS = ('loom', 'press', 'tower'), ('day', 'night'), (('gold', G), ('silver', SV))

def uri(im, q=Q):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6, alpha_quality=92); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
def rgba(d, tag): return Image.open(os.path.join(d, tag + '.png')).convert('RGBA')
def trim(im, at, pad=2, thr=2):
    """the picture cut to what it holds; at: where its corner lies in the whole picture"""
    a = np.asarray(im)[..., 3]; ys, xs = np.nonzero(a > thr)
    if not len(xs): return None
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(im.size[0], xs.max() + pad + 1), min(im.size[1], ys.max() + pad + 1)
    return {'im': im.crop((int(x0), int(y0), int(x1), int(y1))), 'x': int(at[0] + x0), 'y': int(at[1] + y0), 'w': int(x1 - x0), 'h': int(y1 - y0)}
SCALE_TO = int(os.environ.get('FPX', '960'))   # the pictures' size: the instrument's square about this many pixels across
def lum(x): return 0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2]
def shadow(lit, dark, keep=None):
    """the shadow that one picture has and the other has not, as a dark veil (black, its strength in the alpha)"""
    L, K = np.asarray(lit).astype(np.float32) / 255.0, np.asarray(dark).astype(np.float32) / 255.0
    k = np.clip(1.0 - (lum(K) + 0.004) / (lum(L) + 0.004), 0.0, 1.0) * (L[..., 3] > 0.5) * (K[..., 3] > 0.5)
    if keep is not None: k = k * keep
    k[k < 0.025] = 0.0
    im = Image.fromarray((k * 255).astype(np.uint8), 'L').filter(ImageFilter.GaussianBlur(0.8))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.putalpha(im); return out
def colour(im):
    a = np.asarray(im).astype(np.float32) / 255.0; m = a[..., 3] > 0.6
    c = (a[..., :3][m].mean(axis=0) * 255).round().astype(int) if m.any() else np.array([160, 140, 200])
    return '#%02x%02x%02x' % tuple(int(v) for v in c)
def flat(v): return [y for x in v for y in flat(x)] if isinstance(v, (list, tuple)) else [v]
def box_of(t, dx=0.0, dy=0.0):
    return [t['x'] + min(0, dx), t['y'] + min(0, dy), t['x'] + t['w'] + max(0, dx), t['y'] + t['h'] + max(0, dy)]

# ---- first pass: every layer cut to what it holds, at the render's full size ----
T, boxes, META = {}, {n: [] for n in NAMES}, {}
for metal, d0 in METALS:
    for look in LOOKS:
        for n in NAMES:
            d = os.path.join(d0, '%s_%s' % (n, look)); m = json.load(open(os.path.join(d, 'meta.json'))); P = m['pics']
            assert m['metal'] == metal and m['look'] == look and m['size'] == 1600, (d, m['metal'], m['look'], m['size'])
            at = lambda t: P[t][:2]
            one = T[(metal, look, n)] = {}
            dx, dy = m['to'][0] - m['at'][0], m['to'][1] - m['at'][1]
            one['base'] = trim(rgba(d, 'base'), at('base')); boxes[n].append(box_of(one['base']))
            if n in ('loom', 'tower'):
                part = 'shuttle' if n == 'loom' else 'newfloor'
                one['part'] = trim(rgba(d, part), at(part)); boxes[n].append(box_of(one['part'], dx, dy))
                sh, b = P['shade'], P['base']
                full = rgba(d, 'base').crop((sh[0] - b[0], sh[1] - b[1], sh[2] - b[0], sh[3] - b[1]))   # (transparent where the shade reaches past the base)
                one['shade'] = trim(shadow(full, rgba(d, 'shade')), sh[:2], pad=3, thr=3)
                lp = rgba(d, 'line'); one['lp'] = trim(lp, at('line')); one['line'] = colour(lp)
            else:
                one['screw'] = trim(rgba(d, 'screw'), at('screw')); boxes[n].append(box_of(one['screw'], dx, dy))
                head = rgba(d, 'head'); one['head'] = trim(head, at('head'))
                # the head's shadow on the screw, only where the screw shows below the head (above the hub), and never where the head stands
                s0, s1 = rgba(d, 'screw'), rgba(d, 'screw_hs'); sc, hc = P['screw'], P['head']
                keep = np.zeros((s0.size[1], s0.size[0]), np.float32); ty = int(m['hub_top'][1]) - sc[1]; keep[:max(0, ty), :] = 1.0
                ha = np.asarray(head)[..., 3].astype(np.float32) / 255.0; hx0, hy0 = hc[0] - sc[0], hc[1] - sc[1]
                for yy in range(ha.shape[0]):
                    y = yy + hy0
                    if 0 <= y < keep.shape[0]:
                        x_a, x_b = max(0, hx0), min(keep.shape[1], hx0 + ha.shape[1])
                        if x_b > x_a: keep[y, x_a:x_b] *= (ha[yy, x_a - hx0:x_b - hx0] < 0.02)
                one['hshade'] = trim(shadow(s0, s1, keep), sc[:2], pad=3, thr=3)
                one['bars'] = [trim(rgba(d, 'bar%d' % k), at('bar%d' % k)) for k in range(len(m['steps']))]
                for t in one['bars']: boxes[n].append(box_of(t))
            pts = {k: m[k] for k in ('at', 'to', 'tip', 'tip_to', 'fell', 'line_w', 'row', 'star', 'hook', 'end', 'end_to', 'lamps', 'steps', 'hub_top') if k in m}
            if n not in META: META[n] = pts
            else:   # the same camera and parts in every look and metal: the points agree
                for k, v in pts.items():
                    a1, a2 = np.array(flat(v), dtype=float), np.array(flat(META[n][k]), dtype=float)
                    assert a1.shape == a2.shape and np.abs(a1 - a2).max() < 0.05, (n, look, metal, k)
def view(bs):
    x0, y0, x1, y1 = min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs); side = max(x1 - x0, y1 - y0) * 1.06
    return [round((x0 + x1) / 2 - side / 2, 1), round(y1 + 0.03 * side - side, 1), round(side, 1)]
VIEW = {n: view(boxes[n]) for n in NAMES}
SC = {n: min(1.0, SCALE_TO / VIEW[n][2]) for n in NAMES}

# ---- second pass: each layer made smaller to the instrument's size and packed; its place stays in the render's units ----
def rec(t, s, q=Q):
    if t is None: return None
    im = t['im']; size = (max(1, round(t['w'] * s)), max(1, round(t['h'] * s)))
    if s < 0.999: im = im.convert('RGBa').resize(size, Image.LANCZOS).convert('RGBA')   # (premultiplied, so no dark fringes)
    return {'src': uri(im, q), 'x': t['x'], 'y': t['y'], 'w': t['w'], 'h': t['h']}
D = {'img': {}, 'meta': META, 'view': VIEW}
for metal, _ in METALS:
    D['img'][metal] = {}
    for look in LOOKS:
        o = D['img'][metal][look] = {}
        for n in NAMES:
            t, s = T[(metal, look, n)], SC[n]; one = o[n] = {}
            for k, v in t.items():
                if k == 'bars': one[k] = [rec(b, s) for b in v]
                elif k == 'line': one[k] = v
                else: one[k] = rec(v, s, 80 if k in ('shade', 'hshade') else Q)
        print(metal, look, 'packed', flush=True)
W8 = ('en', 'fr', 'ht', 'es', 'pt', 'it', 'nl', 'de')
D['words'] = {
  'title': {'en': "Fabrica's instrument", 'fr': "L\u2019instrument de Fabrica", 'ht': "Enstriman Fabrica", 'es': "El instrumento de Fabrica",
            'pt': "O instrumento de Fabrica", 'it': "Lo strumento di Fabrica", 'nl': "Het instrument van Fabrica", 'de': "Fabricas Instrument"},
  'hint': {'en': "Press one to set it on this card. It is kept for next time.", 'fr': "Appuyez sur l\u2019un pour le placer sur cette carte. Il est gard\u00e9 pour la prochaine fois.",
           'ht': "Peze youn pou mete l sou kat sa a. Li rete pou pwochen fwa.", 'es': "Pulsa uno para ponerlo en esta tarjeta. Se guarda para la pr\u00f3xima vez.",
           'pt': "Toque em um para coloc\u00e1-lo neste cart\u00e3o. Fica guardado para a pr\u00f3xima vez.", 'it': "Premine uno per metterlo su questa scheda. Resta per la prossima volta.",
           'nl': "Druk op een om het op deze kaart te zetten. Het blijft bewaard voor de volgende keer.", 'de': "Dr\u00fcck eines, um es auf diese Karte zu setzen. Es bleibt f\u00fcr das n\u00e4chste Mal."},
  'tree': {'en': ["The tree of your versions", "The open app's versions on a turning tree: press a version to see what it changed."],
           'fr': ["L\u2019arbre de vos versions", "Les versions de l\u2019app ouverte sur un arbre qui tourne\u00a0: appuyez sur une version pour voir ce qu\u2019elle a chang\u00e9."],
           'ht': ["Pyebwa v\u00e8syon ou yo", "V\u00e8syon app ki louvri a sou yon pyebwa k ap vire: peze yon v\u00e8syon pou w\u00e8 sa li chanje."],
           'es': ["El \u00e1rbol de tus versiones", "Las versiones de la app abierta en un \u00e1rbol que gira: pulsa una versi\u00f3n para ver lo que cambi\u00f3."],
           'pt': ["A \u00e1rvore das suas vers\u00f5es", "As vers\u00f5es do app aberto numa \u00e1rvore que gira: toque numa vers\u00e3o para ver o que ela mudou."],
           'it': ["L\u2019albero delle tue versioni", "Le versioni dell\u2019app aperta su un albero che gira: premi una versione per vedere cosa ha cambiato."],
           'nl': ["De boom van je versies", "De versies van de open app aan een draaiende boom: druk op een versie om te zien wat die veranderde."],
           'de': ["Der Baum deiner Versionen", "Die Versionen der offenen App an einem sich drehenden Baum: dr\u00fcck eine Version, um zu sehen, was sie ge\u00e4ndert hat."]},
  'loom': {'en': ["The loom", "A band woven row after row, a version a row; press it and the shuttle runs across the warp."],
           'fr': ["Le m\u00e9tier \u00e0 tisser", "Une bande tiss\u00e9e rang apr\u00e8s rang, une version par rang\u00a0; appuyez et la navette traverse la cha\u00eene."],
           'ht': ["Met\u00e8 pou tise", "Yon bann tise ran apre ran, yon v\u00e8syon pou chak ran; peze l epi nav\u00e8t la trav\u00e8se fil ch\u00e8n yo."],
           'es': ["El telar", "Una banda tejida hilera tras hilera, una versi\u00f3n por hilera; p\u00falsalo y la lanzadera cruza la urdimbre."],
           'pt': ["O tear", "Uma faixa tecida fileira ap\u00f3s fileira, uma vers\u00e3o por fileira; toque e a lan\u00e7adeira atravessa a urdidura."],
           'it': ["Il telaio", "Una fascia tessuta fila dopo fila, una versione per fila; premilo e la navetta attraversa l\u2019ordito."],
           'nl': ["Het weefgetouw", "Een band die rij na rij geweven wordt, een versie per rij; druk erop en de schietspoel gaat door de schering."],
           'de': ["Der Webstuhl", "Ein Band, Reihe um Reihe gewebt, eine Version je Reihe; dr\u00fcck ihn, und das Schiffchen l\u00e4uft durch die Kette."]},
  'press': {'en': ["The hand press", "Its great screw and bar over a sheet printed with Ingenium's star; press it and the bar is pulled."],
            'fr': ["La presse \u00e0 bras", "Sa grande vis et son barreau au-dessus d\u2019une feuille imprim\u00e9e de l\u2019\u00e9toile d\u2019Ingenium\u00a0; appuyez et le barreau est tir\u00e9."],
            'ht': ["Pr\u00e8s a men", "Gwo vis li ak ba li sou yon f\u00e8y ki enprime ak zetwal Ingenium; peze l epi yo rale ba a."],
            'es': ["La prensa de mano", "Su gran tornillo y su barra sobre una hoja impresa con la estrella de Ingenium; p\u00falsala y se tira de la barra."],
            'pt': ["A prensa manual", "O grande parafuso e a barra sobre uma folha impressa com a estrela do Ingenium; toque e a barra \u00e9 puxada."],
            'it': ["Il torchio a mano", "La grande vite e la barra sopra un foglio stampato con la stella di Ingenium; premilo e la barra viene tirata."],
            'nl': ["De handpers", "De grote schroef en de stang boven een vel bedrukt met de ster van Ingenium; druk erop en de stang wordt getrokken."],
            'de': ["Die Handpresse", "Ihre gro\u00dfe Spindel und ihr Bengel \u00fcber einem Bogen mit Ingeniums Stern; dr\u00fcck sie, und der Bengel wird gezogen."]},
  'tower': {'en': ["The tower of floors", "A floor for each version, with a crane at its top; press it and the crane lets the newest floor down."],
            'fr': ["La tour des \u00e9tages", "Un \u00e9tage pour chaque version, avec une grue \u00e0 son sommet\u00a0; appuyez et la grue descend le nouvel \u00e9tage."],
            'ht': ["Tou etaj yo", "Yon etaj pou chak v\u00e8syon, ak yon grye anl\u00e8 l; peze l epi grye a desann d\u00e8nye etaj la."],
            'es': ["La torre de pisos", "Un piso por cada versi\u00f3n, con una gr\u00faa en lo alto; p\u00falsala y la gr\u00faa baja el piso m\u00e1s nuevo."],
            'pt': ["A torre de andares", "Um andar para cada vers\u00e3o, com um guindaste no alto; toque e o guindaste baixa o andar mais novo."],
            'it': ["La torre dei piani", "Un piano per ogni versione, con una gru in cima; premila e la gru cala il piano pi\u00f9 nuovo."],
            'nl': ["De toren van verdiepingen", "Een verdieping voor elke versie, met een kraan bovenop; druk erop en de kraan laat de nieuwste verdieping zakken."],
            'de': ["Der Turm der Stockwerke", "Ein Stockwerk f\u00fcr jede Version, mit einem Kran an der Spitze; dr\u00fcck ihn, und der Kran l\u00e4sst das neueste Stockwerk herab."]},
}
for k, v in D['words'].items():
    assert set(v) == set(W8), k
    for l, s in v.items():
        for t in (s if isinstance(s, list) else [s]):
            assert '\u2014' not in t and '\u2013' not in t and ' - ' not in t, (k, l)   # (no dashes in her apps' words)
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r473_template.html'), encoding='utf-8').read()
assert JS.count('__DATA__') == 1
out = JS.replace('__DATA__', json.dumps(D, separators=(',', ':')))
open(OUT, 'w', encoding='utf-8').write(out); print('r473:', len(out.encode('utf-8')), 'bytes; views', D['view'])
