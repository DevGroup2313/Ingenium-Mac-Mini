"""patch_r290_warm.py FILE [FILE...] : Vocatio's compass without its grey parts (Ingenium 9.16, 1 January 2027).

The owner's words (1 January 2027): "There are still some gray elements on the compass from the Vocatio page and it is making it look bad
because it cools down the compass in an unflattering way. I want it to be fixed." Four parts read grey, and each is warmed, nothing else:
- the medallions of the stages still ahead: a pale enamel that the light turned grey, now a warm cream (the done ones stay violet);
- the dial's fine lines and the chapter ring's engraved ticks: violet at low strength over ivory, which reads grey; now bronze by Day and
  a soft gold by Night, as engraving filled with gilt reads;
- the soft shadows under the raised work and round each medallion: a violet grey by Day, now a warm brown;
- the pearl: the dial's cool lilac white and the chapter ring's ivory made a richer ivory by Day; by Night the pearl of the raised work
  is a warm ivory, the dial keeps its deep violet;
- the rose's fine rings in bronze (soft gold by Night), and the planets' faint trails a clear violet by Day (soft gold by Night).
Ingenium's seal at the heart is the app's own (Home's engine button) and is left as it is.
The gold and the violet are as she approved them. Each change is an exact replacement, found once (or as many times as stated)."""
import sys

EDITS = [
    # the medallions ahead, painted (vcMedalUrl) and drawn (vcMedal): a warm cream enamel
    ('E=done?(nt?[.47,.27,.68]:[.52,.30,.72]):(nt?[.84,.79,.70]:[.98,.95,.87])', 'E=done?(nt?[.47,.27,.68]:[.52,.30,.72]):(nt?[.92,.77,.53]:[1.0,.91,.72])', 2),
    # the shadow round each medallion
    ('fill:nt?"rgba(4,1,12,.6)":"rgba(26,12,56,.32)"', 'fill:nt?"rgba(4,1,12,.6)":"rgba(74,44,14,.3)"', 1),
    # the dial's engraving: its cut lines, their lit lip, the raised work's shadow and light, its pearl and fine lines
    ('groove=nt?"rgba(208,192,248,.5)":"rgba(66,36,140,.6)",lipc=nt?"rgba(4,1,14,.55)":"rgba(255,255,255,.96)"',
     'groove=nt?"rgba(232,190,112,.58)":"rgba(122,80,24,.68)",lipc=nt?"rgba(4,1,14,.55)":"rgba(255,249,236,.96)"', 1),
    ('sh.setAttribute("fill",nt?"rgba(0,0,0,.66)":"rgba(40,16,92,.34)");hi.setAttribute("fill",nt?"rgba(255,255,255,.26)":"#ffffff");',
     'sh.setAttribute("fill",nt?"rgba(0,0,0,.66)":"rgba(92,58,22,.3)");hi.setAttribute("fill",nt?"rgba(255,246,228,.26)":"#fffaf0");', 1),
    ('pearl=nt?"#e9e1fb":"#fbf9ff",pline=nt?"rgba(60,36,120,.4)":"rgba(80,50,150,.35)"',
     'pearl=nt?"#f1e6d2":"#fdf5e6",pline=nt?"rgba(60,36,120,.4)":"rgba(132,90,34,.42)"', 1),
    # the ivory of the dial and of the chapter ring, by Day a richer ivory
    ('var PE=nt?[.14,.095,.26]:[.975,.955,.915],kx=Math.atan2(VCL[1],VCL[0]);', 'var PE=nt?[.14,.095,.26]:[.99,.945,.86],kx=Math.atan2(VCL[1],VCL[0]);', 1),
    ('if(VCFIN.chap==="ivory"){var PE=nt?[.14,.095,.26]:[.975,.955,.915]', 'if(VCFIN.chap==="ivory"){var PE=nt?[.14,.095,.26]:[.99,.945,.86]', 1),
    # the rose's fine rings, and the faint trails behind the planets: bronze and soft gold, and the trails a clear violet by Day
    ('var ink=nt?"rgba(232,224,250,.32)":"rgba(52,30,100,.42)"', 'var ink=nt?"rgba(236,206,150,.32)":"rgba(104,66,24,.42)"', 1),
    ('fill:nt?"rgba(190,170,245,.38)":"rgba(106,63,181,.28)"', 'fill:nt?"rgba(236,200,130,.4)":"rgba(106,63,181,.44)"', 1),
]
MARK = 'rgba(104,66,24,.42)'
for path in sys.argv[1:]:
    s = open(path, encoding='utf-8').read()
    if MARK in s:
        print("patch_r290_warm.py: %s already warm" % path); continue
    for a, b, n in EDITS:
        if s.count(a) != n:
            sys.exit("patch_r290_warm.py: %s: found %d times, not %d: %s" % (path, s.count(a), n, a[:70]))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)
    print("patch_r290_warm.py: %s, its grey parts warmed" % path)
