"""patch_r294_rich.py [r294.js or a built page] : the tree of your versions in the same polished, deeper silver as Fabrica's loom, hand
press and tower of floors (Ingenium 9.18).

The owner's words (1 January 2027): "I approve the gold previews of the Fabrica page's 3D instruments but the silver ones look too pale
and faded, please fix that and then build them into the app and commit and push them everywhere." The loom, the hand press and the tower
take the recipe she approved for Vesta's hourglass for the same words ("it looks too pale and faded in silver"): the silver a shade
deeper and sharper, and a room with dark walls mirrored in it, so that each part shows a dark band beside its bright edge
(previews/fabrica_layers.py, FAB_SILVER=rich). The tree is drawn live, so here the same is done to its metal: the rods, the plinth, the
foot, the collars, the caps and the bead settings. Only while silver is chosen: the gold is made from the silver as it was (fbGild), so
it stays exactly as approved, and the glass beads keep the room they mirrored. Run once; a second run changes nothing."""
import os, sys
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'build', 'modules', 'r294.js')
s = open(P, encoding='utf-8').read()
if 'function vcSilverM(' in s:
    assert s.count('function fbRichHex(') == 1, 'half patched'
    print('r294: the rich silver is already there'); sys.exit(0)
A = 'function vcMetal(nx,ny,nz,nt,o){vcSilver(nx,ny,nz,nt,o);fbGild(o,nt);}'
B = '''/* 9.18 (1 January 2027): the tree's silver polished and deeper, as Fabrica's loom, hand press and tower of floors, at her word: "the
   silver ones look too pale and faded" (the recipe she approved for Vesta's hourglass for the same words: a shade deeper and sharper, and a
   room with dark walls mirrored in it, so that each rod, collar and setting shows a dark band beside its bright edge). Only while silver
   is chosen: the gold is made from the silver as it was (fbGild), and the glass beads keep the room they mirrored (vcSilver). */
function vcSilverM(nx,ny,nz,nt,o){if(fbGold()){vcSilver(nx,ny,nz,nt,o);return;}
  var l=Math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;var d=2*nz,x=d*nx,y=d*ny,z=d*nz-1,ax=Math.abs(x);vcEnv(x,y,z,nt,o);
  var k=Math.max(vcS(.42,.7,ax)*(1-vcS(.45,.75,Math.abs(y)))*(1-vcS(.35,.75,z))*.94,vcS(.8,.93,-y)*(1-vcS(.3,.55,ax))*.55);
  o[0]=vcTone((o[0]+(.012-o[0])*k)*.965*.8);o[1]=vcTone((o[1]+(.011-o[1])*k)*.96*.8);o[2]=vcTone((o[2]+(.016-o[2])*k)*.975*.808);}
var FBRH={};function fbRichHex(h){if(FBRH[h])return FBRH[h];var f=function(i){var v=parseInt(h.slice(i,i+2),16)/255;return v*(.78+.08*v);};return FBRH[h]=hex([f(1),f(3),f(5)]);}
function vcMetal(nx,ny,nz,nt,o){vcSilverM(nx,ny,nz,nt,o);fbGild(o,nt);}'''
C = 'function gh(h,nt){if(!fbGold())return h;'
E = 'function gh(h,nt){if(!fbGold())return fbRichHex(h);'
F = 'var th=(i/8*2-1)*1.36;vcSilver(Math.sin(th)*nx,Math.sin(th)*ny,Math.cos(th),nt,o);'
G = 'var th=(i/8*2-1)*1.36;vcSilverM(Math.sin(th)*nx,Math.sin(th)*ny,Math.cos(th),nt,o);'
assert s.count(A) == 1 and s.count(C) == 1 and s.count(F) == 1, (s.count(A), s.count(C), s.count(F))
s = s.replace(A, B).replace(C, E).replace(F, G)
open(P, 'w', encoding='utf-8').write(s); print('r294: the rich silver patched in', P)
