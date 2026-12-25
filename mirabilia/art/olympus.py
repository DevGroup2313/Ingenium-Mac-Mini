"""Olympus: a real mountain (a scan by its maker, credited), with the city of the gods built upon it."""
from ground import *
import vapour, photo

EYE = (0, -585, 122)


def mount(night, stage=9, trees=1, lens=27.27):
    """The mountain by itself, in its own metres; the terrace one walks on is added by the place."""
    r = random.Random(4); g = math.radians; m = stuff('marble'); s = Site(); raw, _ = real.sk('peak'); flags = greens('peak', raw); sm = lighter('peak', raw); [sm.materials.append(q) for q in raw.materials]; few = greens('peak_less', sm); me = raw.copy(); true.crag(me)
    # the crags, each a turned copy of the one scan; two lower ones before them, pressed flatter, carry the town
    s.rock(me, 26, 0, -20, 0, 260); s.rock(me, -128, 44, -28, .80, 205); s.rock(me, 172, 72, -30, -.75, 215); s.rock(me, -262, 170, -30, .3, 190); s.rock(me, 318, 210, -40, .9, 240)
    s.rock(me, -104, -34, 14, 5.5, 178, (1.10, .95, .56)); s.rock(me, 126, -30, 10, .55, 190, (1.08, .95, .58)); s.rock(me, 250, 20, 0, 2.4, 200, (1.1, 1, .55)); s.rock(me, -236, 20, 0, 1.2, 200, (1.1, 1, .5))
    n0 = len(s.rocks); out = lambda x, y, top, k, rz, sq=(1.1, .8, 1.0): s.rock(sm, x, y, top - k * sq[2], rz, k, sq)
    out(-44, -30, 150, 96, 0); out(-8, -38, 141, 92, 5.6); out(46, -38, 151, 100, .7); out(84, -34, 153, 96, 5.3); out(14, -52, 122, 78, .2, (1.0, .7, 1)); out(-166, 58, 160, 112, .3, (1.0, .9, 1)); out(178, 26, 158, 116, 5.8, (1.0, .9, 1)); out(-52, -20, 154, 100, .9)
    if stage < 1: return s
    Hs = houses(16, 0, 11); clear = []; X0 = {z: s.front(-70, 110, z) for z in range(110, 184, 8)}; F = lambda x, z: float(np.interp(x, *X0[min(X0, key=lambda q: abs(q - z))]))
    # the summit: cut level, walled, and the great temple on its podium
    terrace(s, 24, 22, 184, 92, 122, 0, 46, 'arch', 'palace'); b = Build(1); steps_(b, 64, 92, 0, 6, .7, 1.0, m); put_(b.done()[0], 24, 28, 184, -.30)
    put_(temple((8, 13), 2.6, 'doric', 3, shields=True, link=None).done('great')[0], 24, 28, 188.2, -.30); rt, _ = rotunda(6.5, 11, 12, 'corinth', 'dome', seed=1); put_(rt, -12, -28, 184); io, _ = temple((4, 7), 1.15, 'ionic', 5, link=None).done('ionic'); put_(io, 59, -26, 184, -.42)
    # the garden terrace that goes round the front, with its long hall
    up = ledge(s, -44, 40, 150, 8, 15, 1, smooth=8, arch=.7, wall='palace', cut=17); st, _ = stoa(11, .8, 'ionic', 6.5, back='red').done('stoa'); x, y, a = up.at(up.L * .30); put_(st, x - math.sin(a) * 8.0, y + math.cos(a) * 8.0, 150, a); up2 = ledge(s, 44, 84, 156, 8, 16, 2, smooth=8, arch=.5, wall='palace', cut=15); x, y, a = up2.at(up2.L * .6); rt2, _ = rotunda(4.4, 7.6, 10, 'ionic', 'cone', seed=2); put_(rt2, x - math.sin(a) * 6.6, y + math.cos(a) * 6.6, 156)
    # shorter ledges, each at its own height, and the town upon them
    low = [ledge(s, *q, 7, 15, k + 3, smooth=5, wall=w, cut=14) for k, (q, w) in enumerate((((-60, -26, 137), 'ashlar'), ((-24, 2, 129), 'rough'), ((28, 62, 138), 'blocks'), ((66, 104, 141), 'ashlar'), ((30, 58, 126), 'ashlar'), ((60, 100, 128), 'rough')))]; [along(f, Hs, seed=k + 20) for k, f in enumerate(low)]
    for f in low + [up, up2]: clear += [(*f.at(q)[:2], f.z + 3, 13) for q in np.arange(3, f.L, 7)]
    # the left crag: a temple on its top and the aqueduct across the gap; the right crag: a round temple among trees
    terrace(s, -166, 84, 150, 56, 44, .1, 52, 'arch', 'palace'); put_(io, -168, 84, 150, .2, 1.3); terrace(s, -50, -6, 146, 40, 48, .10, 50, 'arch', 'palace'); put_(rt2, -58, -14, 146, 0, 1.25); aqueduct((-140, 62, 149), (-68, 8, 149), 46, 4.4, 9.5); terrace(s, 176, 50, 148, 58, 50, -.12, 56, 'arch', 'palace'); put_(rt, 170, 44, 148, 0, .95); put_(io, 194, 52, 148, -.5, 1.05)
    clear += [(24, 22, 192, 62), (-166, 84, 156, 34), (-50, -6, 152, 30), (176, 50, 154, 36)]
    clear += town(s, -190, -44, 84, 122, Hs, 5, 7.2, .86, edge=.35); clear += town(s, 52, 236, 84, 124, Hs, 9, 7.2, .86, edge=.30)
    # the round basin where the water gathers, and the falls
    BX, BY, BZ = 14, F(14, 118) + 4, 116; s.carve(lambda x, y: (np.hypot(x - BX, y - BY) < 17.6) & (y < BY + 9), BZ); ring(BX, BY, 4, 17, BZ, 14, g(182), g(358), seed=2, wall='palace'); b = Build(5); b.lathe([(16.0, 0), (.01, 0)], pool_water('#38b3bb', '#157a92'), 0, 0, 0, 72, smooth=False); put_(b.done('pool')[0], BX, BY, BZ + .4, name='pool'); clear += [(BX, BY, BZ, 20)]
    waterfall((14, F(14, 182) - 2, 183), (14, BY - 1, BZ), 9, seed=1); waterfall((14, BY - 17, BZ + .6), (14, BY - 25, 50), 14, seed=2, spread=1.25, v0=3); waterfall((73, F(73, 174) - 1, 181), (75, F(75, 142) - 3, 141), 5, seed=3); waterfall((-112, 26, 122), (-114, 10, 60), 6, seed=4)
    if night:                                                     # the gods keep their lamps lit
        L = lambda x, y, z, e, c='#ffab5e', q=.5: lib.point((x, y, z), e, c, q); a = -.30
        for u, v in [(k * 6.4 - 16, -30) for k in range(6)] + [(-15, k * 9 - 20) for k in range(6)] + [(15, k * 9 - 20) for k in range(6)]: L(24 + u * math.cos(a) - v * math.sin(a), 28 + u * math.sin(a) + v * math.cos(a), 191.5, 3600)
        for x, y, z, e in ((-12, -28, 188.5, 2600), (59, -26, 188, 1500), (-168, 84, 154.5, 1900), (-58, -14, 150.6, 1500), (170, 44, 153, 2300), (194, 52, 152, 1300), (-2, -44, 186.5, 1500), (40, -44, 186.5, 1500)): L(x, y, z, e)
        for f in low + [up, up2]:
            for q in np.arange(3, f.L - 1, 8.5 if f in (up, up2) else 11): x, y, a = f.at(q); L(x - math.sin(a) * 2.6, y + math.cos(a) * 2.6, f.z + 2.7, 330, '#ffa04e', .3); L(x + math.sin(a) * 1.6, y - math.cos(a) * 1.6, f.z - 5.5, 420, '#ff9a48', .3)
        for k, (x, y, z, w_) in enumerate(clear):
            if w_ == 8.0 and (k % 3 == 0 or x < -40): L(x + 5.2, y - 4.4, z + .4, 150, '#ff9c46', .2)
        L(BX, BY - 4, BZ + 3.2, 2600, '#5fd6e6', 3); L(BX, BY - 26, BZ - 22, 5200, '#8fd0f0', 3); L(14, F(14, 160) - 9, 150, 3600, '#9fd6f2', 3)
    if trees:
        cy, _ = real.sk('cipres'); [hanging(f, int(f.L / 6), k, bloom=('#c23a6a', '#e0648c') if k % 3 == 1 else None) for k, f in enumerate(low + [up, up2])]
        for (x, y, z, w, d, n) in ((24, 22, 184, 86, 116, 34), (-50, -6, 146, 36, 44, 16), (-166, 84, 150, 50, 40, 18), (176, 50, 148, 52, 46, 18)):
            for i in range(n): u, v = r.uniform(-.47, .47), -.46 if i % 3 == 0 else r.uniform(-.44, .45); (put_(cy, x + u * w, y + v * d, z, i, r.uniform(7, 13), name='tree') if abs(u) > .34 or (v < -.42 and abs(u) > .12) else None)
        plant(up, [(cy, 1)], 14, 1, (1.5, 12), (7, 12), s0=up.L * .62); [plant(f, [(cy, 1)], int(f.L / 6), k + 5, (1.4, 3.2), (5, 10)) for k, f in enumerate(low)]
        big, s.rocks = s.rocks, s.rocks[:n0]; K = [(phu('searsia_burchellii'), .62), (phu('searsia_lucida'), .62), (phu('tree_small_02'), 1.0), (cy, 1.25)]; forest(s, flags, K, 1300, 3, (4.5, 9.5), (66, 260), clear, EYE); s.rocks = big[n0:]; forest(s, few, K, 420, 5, (3.5, 7.5), (66, 260), clear, EYE); s.rocks = big
    return s


SEA = dict(sea=(56, 20, 560), lump=(22, 230), heaps=[(-330, 250, 84, 130, 90, 50, 2), (-260, -70, 74, 80, 50, 26, 2), (310, 10, 76, 110, 60, 32, 2), (430, 420, 100, 170, 120, 66, 2), (60, 700, 70, 240, 120, 50, 2)], sun=(118, 32), scol=(1, .95, .86), power=1.12)


def far(night, **k):
    true.light('cumulus', az=118, el=32, sun_=8.5, col='#ffefd6', s=1.05); cam(EYE, (0, 0, 122), 27.27); return mount(night, **k)


# ---------------------------------------------------------------- the terrace one stands on
import place
from things import *
from place import View, mark

LOW = 119.3                                                        # how far the terrace lies above the mountain's own nought


@place.place('olympus', view=View((0, 0, 2.7), .22, 3.0), night=dict(moon=(.392, .150, .062), river=(27, -.10, .21), sun=.62), sea={**SEA, 'at': (0, 585, -LOW)}, sea_night=dict(scol=(.10, .15, .27), sky=(.010, .017, .038), low=(.006, .008, .016), farcol=(.02, .035, .08), sun=(-60, 42), power=1.0))
def olympus(V, night):
    mount(night)
    for o in list(bpy.data.objects):
        if o.type in ('MESH',): o.matrix_world = Matrix.Translation((0, 585, -LOW)) @ o.matrix_world
        elif o.type == 'LIGHT' and o.data.type != 'SUN': o.location += Vector((0, 585, -LOW))
    m = stuff('marble'); g = stuff('gold'); r = random.Random(8); Y = 33.0
    paving(-27, 27, 6, Y, 0, 1.3, seed=3, m2=mat('marble_01', 3, '#9fb0b8', .3, .9, .3, .4), keep=lambda x, y: math.hypot(x, y - 19.5) > 4.35); mosaic(0, 19.5, 4.4, 'sun')
    b = Build(1); [b.box(s * 17.2, Y - .1, -9, 19.6, 1.6, 9.0, stuff('ashlar')) for s in (-1, 1)]; b.box(0, Y + .7, -9, 60, .4, 8.4, stuff('ashlar')); put_(b.done('wall')[0])
    # the rail, open in the middle where a stair goes down to the landing of the winds
    for s in (-1, 1):
        b = Build(2)
        with b.at(s * 16.9, Y - .05, 0): balusters(b, 19.0, 0, m, 1.0, .40, 0)
        put_(b.done('rail')[0])
    b = Build(4); [b.box(0, Y + .5 + i * .42, -.17 * (i + 1) - 3, 14.2, .44, 3.0, m, bev=.02) for i in range(10)]; b.box(0, Y + 9, -4.8, 15, 9.5, 3.0, m, bev=.03); put_(b.done('steps')[0]); b = Build(5); [b.box(s * 7.3, Y + .5 + i * 1.0, -1.8 - i * .42 * 1, .5, 1.04, 2.7, m, bev=.03) for s in (-1, 1) for i in range(5)]; put_(b.done('cheeks')[0])
    [statue('lion', s * 8.3, Y - 1.2, 0, 1.55, 0 if s < 0 else 0, 1.15, 1.25) for s in (-1, 1)]; [brazier(s * 6.0, Y - 1.6, 0, 1.05, 1.15, 'pillar', 90) for s in (-1, 1)]
    # Hestia's hearth in its round house, to the left; the lion fountain to the right
    rt, _ = rotunda(2.7, 4.2, 8, 'ionic', 'dome', 2, seed=1); put_(rt, -16.4, 27.4, 0); fire(-16.4, 27.4, 1.95, 1.2, 120); mark('person', -12.6, 23.4, 0, id='hestia'); grow_('tree_small_02', 13.0, 8.6, -.2, 7.5); grow_('tree_small_02', 19.5, 13.0, -.2, 8.5); grow_('olive', -11.5, 6.5, -.2, 6.5); fountain(15.4, 26.0, 0, 2.3, col='#38a8b0')
    # banners, trees and flowers; seats to look out from
    [flagpole(s * 11.6, Y - 1.3, 0, 5.4, 1.2, 3.7, kind=k) for s, k in ((-1, 0), (1, 1))]; [flagpole(s * 21.6, Y - 1.3, 0, 5.4, 1.2, 3.7, kind=k) for s, k in ((-1, 2), (1, 0))]
    grow_('olive', 20.2, 21.4, -.1, 5.4, 1.0); b = Build(7); b.lathe([(1.5, 0), (1.5, .42), (1.25, .42), (1.25, .30), (.01, .34)], m, seg=48, smooth=False); put_(b.done('ring')[0], 20.2, 21.4, 0); grow_('cipres', -21.6, 21.8, .2, 7.5); b = Build(8); b.box(0, 0, 0, 1.6, 1.6, .6, m, bev=.03); put_(b.done('box')[0], -21.6, 21.8, 0); [grow_('cipres', x, Y - .9, .55, h) or put_(b.done('box')[0], x, Y - .9, 0, 0, .8) for x, h in ((-25.2, 6.2), (25.0, 6.6), (14.6, 4.6), (-14.4, 4.4))]
    [potted(x, y, 0, 'bougain', s, h, k) for x, y, s, h, k in ((-10.2, 13.6, .95, 1.5, 0), (10.6, 14.2, .95, 1.5, 0), (-10.0, Y - 1.2, .8, 1.3, 0), (10.0, Y - 1.2, .8, 1.3, 0))]; [bench(s * 17.6, Y - 1.5, 0, 2.6, 0) for s in (-1, 1)]; [lampstand(x, y, 0, 1.9, 1.2) for x, y in ((-8.0, 24.5), (8.4, 24.0))]
    statue('athena', -23.4, 29.6, 0, 3.0, -.15, 1.3, 1.1); statue('zeus', 23.6, 29.4, 0, 3.0, .15, 1.3, 1.1)
    mark('spawn', 0, 14.5, 0, id='start'); mark('exit', 0, Y + 9, -1.8, id='winds'); mark('exit', -24, 14, 0, id='west'); mark('exit', 24, 14, 0, id='east'); return dict(start=(0, 14.6, 0))
