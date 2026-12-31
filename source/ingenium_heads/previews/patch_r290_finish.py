"""patch_r290_finish.py FILE [FILE...] : where the gold is on Vocatio's compass (Ingenium 9.15, 31 December 2026).

Her words (31 December 2026), of the compass in the instruments' own gold (patch_r290_matcap.py): "I prefer this shade of gold, please build
this one into the app but please further refine the compass and maybe reduce or alternate where the gold is featured so that it does not look
so intense and concentrated and can be more complimentary to the rest of the compass and other colours."
The compass was gold from its chapter ring to its rim: the twisted rope, the broad domed bezel and the broad turned chapter ring made one band
of gold about fifty points wide. Here the two broad rings may take other finishes, and the gold stays on the fine parts (the rope, the
grooves and beads, the chamfer, the bow, the collar, the rose's points, the medallions' rims):
    ivory   the chapter ring in the dial's own pearl enamel (by Night the dial's deep violet), its ticks and medallions on it as before:
            the gold stays on the case and the fine parts, about half of it (the default: the recommendation, after the four were compared)
    violet  the domed bezel in a deep violet enamel, so gold and violet alternate from the rim inwards
    both    the two together
    gold    gold everywhere, as before
The page may set window.ING_VC_FINISH to one of these before the module runs (the preview's switches do); the app leaves it unset.
Applies to r290.js and to a page that carries it, after patch_r290_matcap.py; left alone if already there."""
import sys

MARK = "var VCFIN="
FIN = '''/* 9.15: where the gold is (previews/patch_r290_finish.py). Her words (31 December 2026): "I prefer this shade of gold, please build this one
   into the app but please further refine the compass and maybe reduce or alternate where the gold is featured so that it does not look so
   intense and concentrated and can be more complimentary to the rest of the compass and other colours." The broad turned chapter ring takes
   the dial's own pearl enamel (by Night the dial's deep violet); the gold stays on the case and the fine parts. window.ING_VC_FINISH may
   choose another: "violet" (the domed bezel in a deep violet enamel), "both", or "gold" (gold everywhere, as in 9.14). */
var VCFIN=(function(){var f=String(W.ING_VC_FINISH||"ivory");return {dome:/^(violet|both)$/.test(f)?"violet":"gold",chap:/^(ivory|both)$/.test(f)?"ivory":"gold"};})();
var VCDOME=function(nt){return nt?[.14,.09,.29]:[.2,.125,.385];};
function vcCaseUrl(nt,part){'''
PIECES = [
    # the case: its key carries the finish; the dome in enamel when asked
    ('function vcCaseUrl(nt,part){var k="case"+nt+(part||"");', FIN + 'var k="case"+nt+(part||"")+VCFIN.dome;'),
    ('''    else if(r>=159.6){t=(171.8-r)/12.2;u=1-2*t;a=.8*(u<0?-Math.pow(-u,1.4):Math.pow(u,1.4));}
    else{t=(159.6-r)/3.1;a=-.8-.15*t;ao=1-.22*t;}
    vcN(a,b,ph,n);vcSilver(n[0],n[1],n[2],nt,o);o[0]*=ao;o[1]*=ao;o[2]*=ao;return 1;},3);return VC.urls[k];}''',
     '''    else if(r>=159.6){t=(171.8-r)/12.2;u=1-2*t;a=.8*(u<0?-Math.pow(-u,1.4):Math.pow(u,1.4));
      if(VCFIN.dome==="violet"){vcN(a*.85,0,ph,n);vcEnamel(n[0],n[1],n[2],VCDOME(nt),nt,o);var sd=1-.2*vcS(161.2,159.6,r)-.16*vcS(170.2,171.8,r);o[0]*=sd;o[1]*=sd;o[2]*=sd;return 1;}}
    else{t=(159.6-r)/3.1;a=-.8-.15*t;ao=1-.22*t;}
    vcN(a,b,ph,n);vcSilver(n[0],n[1],n[2],nt,o);o[0]*=ao;o[1]*=ao;o[2]*=ao;return 1;},3);return VC.urls[k];}'''),
    # the chapter ring: its key carries the finish; the turned band in the dial's pearl when asked
    ('function vcBaseUrl(nt,part){var k="base"+nt+part;', 'function vcBaseUrl(nt,part){var k="base"+nt+part+(part==="chap"?VCFIN.chap:"");'),
    ('      if(r>=134){turned(ph,r,o,1-.1*vcS(147,150,r)-.1*vcS(136,134,r));return 1;}',
     '''      if(r>=134){if(VCFIN.chap==="ivory"){var PE=nt?[.14,.095,.26]:[.975,.955,.915],gr=.955+.06*vcGrain(r*1.3),sh=(1-.09*vcS(147,150,r)-.09*vcS(136,134,r))*(1+(nt?.05:.02)*(-(x+y)/300));
          o[0]=PE[0]*gr*sh;o[1]=PE[1]*gr*sh;o[2]=PE[2]*gr*sh;return 1;}
        turned(ph,r,o,1-.1*vcS(147,150,r)-.1*vcS(136,134,r));return 1;}'''),
]
for path in sys.argv[1:]:
    s = open(path, encoding="utf-8").read()
    if MARK in s:
        print("patch_r290_finish.py: %s already there" % path); continue
    for a, b in PIECES:
        n = s.count(a)
        if n < 1:
            sys.exit("patch_r290_finish.py: %s: a piece not found: %s" % (path, a[:70]))
        s = s.replace(a, b)
    open(path, "w", encoding="utf-8").write(s)
    print("patch_r290_finish.py: %s, the chapter ring in the dial's pearl by default, the gold on the case and the fine parts" % path)
