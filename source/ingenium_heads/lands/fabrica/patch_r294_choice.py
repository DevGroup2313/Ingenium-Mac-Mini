"""patch_r294_choice.py [r294.js] : the tree of your versions rests while another of Fabrica's instruments is chosen (Ingenium 9.18).

The owner's words (1 January 2027): "I want you to build the loom, the hand press, and the tower of floors into the app in addition to
the Fabrica tree." The tree stays the first choice of Fabrica's customising panel (modules/r473.js). While the loom, the hand press or the
tower of floors is chosen, r473 hides the tree's stage and label and sets window.__ingFabOff; this patch makes the tree's loop stop
drawing then, and gives r473 a way to wake the tree when it is chosen again (window.IngFabTree.wake). Run once; a second run changes
nothing."""
import os, sys
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'build', 'modules', 'r294.js')
s = open(P, encoding='utf-8').read()
A = 'function loop(t){RAF=0;if(!page||!pageSeen()'
B = 'function loop(t){RAF=0;if(W.__ingFabOff)return;  /* 9.18: another of Fabrica\'s instruments is chosen (modules/r473.js) */\nif(!page||!pageSeen()'
C = 'try{window.__ingParts["p294"]="running";}catch(_){}'
E = 'W.IngFabTree={wake:function(){kick();}};  /* 9.18: woken by modules/r473.js when the tree is chosen again */\n' + C
if 'W.__ingFabOff' in s:
    assert s.count('W.IngFabTree={wake:') == 1, 'half patched'
    print('r294: already patched'); sys.exit(0)
assert s.count(A) == 1 and s.count(C) == 1, (s.count(A), s.count(C))
s = s.replace(A, B).replace(C, E)
open(P, 'w', encoding='utf-8').write(s); print('r294: patched', P)
