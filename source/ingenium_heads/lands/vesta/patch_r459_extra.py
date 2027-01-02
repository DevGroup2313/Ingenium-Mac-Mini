"""patch_r459_extra.py R459.js : a page's own row in the head's customising panel (Ingenium 9.18, 1 January 2027).

Her words (1 January 2027), of Vesta's hourglass: "make the sand inside of the hourglass purple, and make it the default look but keep the
natural sand colour look as an alternate option for me to choose from". So a page's choices (window.IngHeadOpts[page]) may add a row of
their own under the list: extra(repaint) returns an element (or nothing), and extraKey() says when the panel must be drawn again. Vesta's
instruments (modules/r472.js) use it for the hourglass's sand: Purple (the first choice) or Natural. Nothing else in the panel changes."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def once(a, b):
    global s
    if s.count(a) != 1: sys.exit("patch_r459_extra.py: %d places for %r" % (s.count(a), a[:70]))
    s = s.replace(a, b)
once('function paintCustom(C) { var O = (W.IngHeadOpts || {})[C.pg], k = lang() + "|" + metal() + "|" + (O && O.chosen ? O.chosen() : "");',
     'function paintCustom(C) { var O = (W.IngHeadOpts || {})[C.pg], k = lang() + "|" + metal() + "|" + (O && O.chosen ? O.chosen() : "") + "|" + (O && O.extraKey ? O.extraKey() : "");')
once('b.addEventListener("click", function (e) { e.stopPropagation(); if (it.id !== O.chosen()) { O.choose(it.id); snd(); } C.panel.__k = ""; paintCustom(C); }); list.appendChild(b); }); } }',
     'b.addEventListener("click", function (e) { e.stopPropagation(); if (it.id !== O.chosen()) { O.choose(it.id); snd(); } C.panel.__k = ""; paintCustom(C); }); list.appendChild(b); }); }\n'
     '    /* 9.18: a page\'s own row under its choices (Vesta\'s hourglass: its sand, purple or natural) */\n'
     '    if (O && O.extra) { try { var ex = O.extra(function () { snd(); C.panel.__k = ""; paintCustom(C); }); if (ex) C.panel.appendChild(ex); } catch (e) {} } }')
open(p, "w", encoding="utf-8").write(s); print("patch_r459_extra.py: done", len(s))
