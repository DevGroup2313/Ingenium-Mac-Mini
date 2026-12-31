"""patch_r290_matcap.py DAY.png NIGHT.png FILE [FILE...] : Vocatio's compass in the instruments' own gold (Ingenium 9.15, 31 December 2026).

Her words (31 December 2026), after three golds painted for the compass: "The gold is too harsh and intense again, it looks very fake. I want
the compass to looks refined, realistic and lifelike and match the other 3D instruments of the app." The other instruments are rendered in
Blender in the gold she approved for Lector (ing_common.py); ing_matcap.py renders a sphere in that very gold, in their own studio and lights,
by Day and by Night. Here each sphere is cut to its circle and laid in modules/r290.js, and every polished part of the compass (vcSilver: the
case, its rope, the bezel, the chapter ring and its well, the bow, the rose's metal points, the medallions' rims and numerals) reads its
colour from the sphere at the point that faces as it faces: the compass's gold is the instruments' gold. While the spheres load (they are
small and load at once), the compass draws in the honey gold of 9.14; once they have loaded it is drawn again.
Applies to r290.js and to a page that carries it (each piece found once, or more than once in a page); left alone if already there."""
import base64, io, sys
import numpy as np
from PIL import Image

day_p, night_p = sys.argv[1:3]
SIZE = 160


def cut(p):
    im = Image.open(p).convert("RGBA"); a = np.asarray(im)[..., 3]
    ys, xs = np.nonzero(a > 128)
    cx, cy = (xs.min() + xs.max()) / 2.0, (ys.min() + ys.max()) / 2.0
    r = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2.0 * 0.985      # just inside the sphere's own edge
    box = (cx - r, cy - r, cx + r, cy + r)
    sq = im.crop(tuple(int(round(v)) for v in box)).resize((SIZE, SIZE), Image.LANCZOS).convert("RGB")
    b = io.BytesIO(); sq.save(b, "WEBP", quality=92, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


DAY, NIGHT = cut(day_p), cut(night_p)
MARK = "var VCMC={day:"
OLD = '''function vcSilver(nx,ny,nz,nt,o){var l=Math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;var d=2*nz;vcEnv(d*nx,d*ny,d*nz-1,nt,o);
  var e=(o[0]*.3+o[1]*.59+o[2]*.11)*(nt?1.75:1.0);vcGold(.55+(e-.55)*.75,o);}'''
NEW = '''/* 9.15: the compass in the instruments' own gold. Her words (31 December 2026): "The gold is too harsh and intense again, it looks very
   fake. I want the compass to looks refined, realistic and lifelike and match the other 3D instruments of the app." The other instruments
   are rendered in Blender in the gold she approved for Lector; a sphere in that very gold, in their studio and lights (previews/
   ing_matcap.py), by Day and by Night, is read here at the point that faces as each polished point faces: the compass's gold is theirs.
   Until the spheres have loaded (at once: they are small), the honey gold above; then the compass is drawn again. */
var VCMC={day:"%s",night:"%s"},VCMP={};
function vcMatcapReady(){VC.urls={};try{CP.key=null;var H=careerHero();if(H&&H.dial)H.dial.__pk=null;paintCompass();}catch(e){}}
function vcMatcap(nt){var k=nt?"night":"day";if(VCMP[k]!==undefined)return VCMP[k];VCMP[k]=null;
  try{var im=new Image();im.onload=function(){try{var c=D.createElement("canvas");c.width=im.naturalWidth;c.height=im.naturalHeight;var g=c.getContext("2d");g.drawImage(im,0,0);
    VCMP[k]={w:c.width,h:c.height,d:g.getImageData(0,0,c.width,c.height).data};vcMatcapReady();}catch(e){}};im.src=VCMC[k];}catch(e){}return null;}
function vcMatcapAt(M,u,v,o){var x=Math.max(0,Math.min(M.w-1.001,u*(M.w-1))),y=Math.max(0,Math.min(M.h-1.001,v*(M.h-1))),i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,w=M.w,d=M.d;
  for(var c=0;c<3;c++){var p=(j*w+i)*4+c;o[c]=((d[p]*(1-fx)+d[p+4]*fx)*(1-fy)+(d[p+w*4]*(1-fx)+d[p+w*4+4]*fx)*fy)/255;}}
try{vcMatcap(false);vcMatcap(true);}catch(e){}
function vcSilver(nx,ny,nz,nt,o){var l=Math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;var M=VCMP[nt?"night":"day"];
  if(M){vcMatcapAt(M,.5+.5*nx,.5+.5*ny,o);return;}
  var d=2*nz;vcEnv(d*nx,d*ny,d*nz-1,nt,o);
  var e=(o[0]*.3+o[1]*.59+o[2]*.11)*(nt?1.75:1.0);vcGold(.55+(e-.55)*.75,o);}''' % (DAY, NIGHT)
for path in sys.argv[3:]:
    s = open(path, encoding="utf-8").read()
    if MARK in s:
        print("patch_r290_matcap.py: %s already there" % path); continue
    if OLD not in s:
        sys.exit("patch_r290_matcap.py: %s: the compass's gold not found" % path)
    s = s.replace(OLD, NEW)
    open(path, "w", encoding="utf-8").write(s)
    print("patch_r290_matcap.py: %s, the instruments' gold (spheres of %d and %d bytes)" % (path, len(DAY), len(NIGHT)))
