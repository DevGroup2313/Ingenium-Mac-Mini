"""valley_arches21.py OUT.html NAME=LANDS ... : a live preview of the elven valley's two great arcades in several versions, each rendered in the
valley's own scene (1 January 2027), beside the arches as they are in the apps now (the last NAME=LANDS given).

The whole valley with the middle pair of falls playing as the Quiet Screen plays them (the pair as she approved it), and each arcade close up,
by Day and by Night; a switch between the windows and the arches as they are now. The four side falls are not drawn: this preview is about the
arches only. One file, under 1 MB, opened in any browser."""
import base64, io, json, os, sys
import numpy as np
from PIL import Image
OUT = sys.argv[1]
VARS = [(a.split('=', 1)[0], a.split('=', 1)[1].rstrip('/') + '/') for a in sys.argv[2:]]
NOW = VARS[-1][1]
CLOSE = {'left': (670, 438, 1222, 686), 'right': (2282, 490, 2652, 706)}        # each arcade close up (band points)
PATCH = {'left': (672, 428, 1220, 684), 'right': (2280, 488, 2652, 696)}        # where the two variants differ, for the whole view


def b64(img, fmt, **kw):
    bio = io.BytesIO(); img.save(bio, fmt, **kw); return 'data:image/%s;base64,' % fmt.lower() + base64.b64encode(bio.getvalue()).decode()


def looks(D):
    meta = json.load(open(D + 'vale.json')); W, H = meta['size']
    night = np.asarray(Image.open(D + 'vale_land.jpg').convert('RGB')).astype(np.float32)
    li = np.asarray(Image.open(D + 'vale_lights.jpg').convert('RGB')).astype(np.float32)
    gl = np.asarray(Image.open(D + 'vale_glow.jpg').convert('RGB').resize((W, H), Image.BILINEAR)).astype(np.float32)
    night = np.clip(night + li + 0.55 * gl, 0, 255)
    day = np.asarray(Image.open(D + 'vale_day_land.jpg').convert('RGB')).astype(np.float32)
    mk = np.asarray(Image.open(D + 'vale_mask.png').convert('RGB')).astype(np.float32)
    cov = mk[..., 0:1] / 255.0
    out = {}
    for k, Lk, sky in (('night', night, np.array([22, 18, 44.0])), ('day', day, np.array([176, 196, 228.0]))):
        out[k] = np.clip(Lk * cov + sky * (1 - cov), 0, 255).astype(np.uint8)
    return meta, mk, out


meta, mk, now = looks(NOW)
W, H = meta['size']
L = {}
VN = [n for n, _ in VARS]
for vi, (vn, vd) in enumerate(VARS):
    _, _, lk = looks(vd)
    for k in ('night', 'day'):
        half = Image.fromarray(lk[k]).resize((W // 2, H // 2), Image.LANCZOS)
        if vi == len(VARS) - 1:
            L[k + '_whole'] = b64(half, 'WEBP', quality=80, method=6)
        else:
            for a_, (x0, y0, x1, y1) in PATCH.items():
                L['%s_patch_%s_%d' % (k, a_, vi)] = b64(half.crop((x0 // 2, y0 // 2, x1 // 2, y1 // 2)), 'WEBP', quality=84, method=6)
        for a_, (x0, y0, x1, y1) in CLOSE.items():
            L['%s_close_%s_%d' % (k, a_, vi)] = b64(Image.fromarray(lk[k][y0:y1, x0:x1]), 'WEBP', quality=int(os.environ.get('CQ', '83')), method=6)
blue = Image.fromarray(np.clip(mk[..., 2] + (255 - mk[..., 0]), 0, 255).astype(np.uint8))
B = b64(blue.resize((W // 2, H // 2), Image.BILINEAR), 'PNG', optimize=True)
sheet = Image.open(NOW + 'vale_falls.webp').convert('L')
films, fkey, cuts = [], {}, []
for c in meta['cuts'][:2]:                         # the middle pair only
    key = tuple(c['t'])
    if key not in fkey:
        x0, y0, tw, th, per = c['t']; n = c['n']
        keep = list(range(0, n, 2))
        per2 = max(1, 4000 // tw); rows = (len(keep) + per2 - 1) // per2
        S2 = Image.new('L', (per2 * tw, rows * th))
        for j, k in enumerate(keep):
            S2.paste(sheet.crop((x0 + (k % per) * tw, y0 + (k // per) * th, x0 + (k % per) * tw + tw, y0 + (k // per) * th + th)), ((j % per2) * tw, (j // per2) * th))
        fkey[key] = len(films)
        films.append({'src': b64(S2, 'WEBP', quality=int(os.environ.get('FQ', '74')), method=6), 'tw': tw, 'th': th, 'per': per2, 'n': len(keep), 'sx': 1.0, 'sy': 1.0})
    cuts.append({'r': c['r'], 'f': fkey[key], 'fps': c['fps'] / 2.0, 'v': c['v'], 'day': c['day'], 'night': c['night'], 'm': c.get('m', 0), 'fade': c.get('fade', 0)})
G = dict(nv=len(VARS), names=VN, az0=meta['az'][0], el0=meta['el'][0], px=W / (meta['az'][1] - meta['az'][0]), py=H / (meta['el'][0] - meta['el'][1]), W=W, H=H,
         patch={a: [v // 2 for v in p] for a, p in PATCH.items()}, close={a: list(p) for a, p in CLOSE.items()})
html = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The elven valley: the tall arches, three versions (preview 21)</title>
<style>
html,body{margin:0}body{background:#efeaf6;color:#2a2140;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif}
body.night{background:#100b1c;color:#ebe5f7}
.wrap{max-width:1280px;margin:22px auto 40px;padding:0 20px}
h1{margin:0 0 4px;font:600 27px/1.2 "Cormorant Garamond",Cormorant,Garamond,Georgia,serif}
p.lead{margin:0 0 14px;font-size:13.5px;line-height:1.55;opacity:.88;max-width:1060px}
figure{margin:0 0 18px}figcaption{font:700 10.5px/1 Inter,system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.75;margin:0 0 8px}
canvas{width:100%;height:auto;border-radius:22px;display:block;box-shadow:0 12px 30px rgba(60,40,110,.18);background:#000}
.pair{display:grid;grid-template-columns:1.46fr 1fr;gap:16px}
@media (max-width:900px){.pair{grid-template-columns:1fr}}
.keys{display:flex;gap:8px;margin:6px 0 14px;flex-wrap:wrap}
.keys button{appearance:none;-webkit-appearance:none;border:1px solid rgba(110,80,180,.28);background:#fff;color:#2a2140;border-radius:999px;padding:8px 15px;
  font:600 13px/1 Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 1px 0 #fff inset,0 2px 5px rgba(60,40,110,.12);transition:transform .15s ease}
.keys button:hover{transform:translateY(-2px)}.keys button.on{background:linear-gradient(180deg,#7a52d0,#5f39b4);color:#fff;border-color:transparent}
body.night .keys button{background:#231b33;color:#ebe5f7;border-color:rgba(200,180,255,.22)}body.night .keys button.on{background:linear-gradient(180deg,#8a62e0,#6a44c4);color:#fff}
#vars{display:contents}.sep{width:1px;background:rgba(110,80,180,.25);margin:0 4px}
</style></head><body>
<div class="wrap">
<h1>The two great arcades: three versions of the tall arches</h1>
<p class="lead">A live preview, not the app. In the valley's design the tall arches hold up the gallery's floor; they stand on the rock, which is why rock showed through them. Each version was rendered in the valley's own 3D scene, with its own stone, sun, moon and lamps, and set into the valley as it is in your apps; nothing else changes. In every version the lamps that lit bare rock under the arches are gone. <b>Rock, no lamps</b>: the arches as designed, open to the rock; by Day it looks as now, and by Night the rock is lit only by the moon. <b>Shade, like the small arches</b>: a roofed room behind the arches, raised over the rock on a solid base of the gallery's own stone, with a stone wall, tall windows (a few lit by Night) and porch lamps like the small arches above. <b>Walled in with stone</b>: each arch closed with the gallery's own stone, in line with its columns. In the last two, the loose rocks that stood in front of the arches are left out. The four side falls are not drawn here.</p>
<div class="keys"><button data-look="night" class="on">By Night</button><button data-look="day">By Day</button><span class="sep"></span>
<span id="vars"></span><span class="sep"></span><button id="pause">Pause</button></div>
<figure><figcaption>The whole valley</figcaption><canvas id="whole"></canvas></figure>
<div class="pair"><figure><figcaption>The left arcade, close up</figcaption><canvas id="cl"></canvas></figure>
<figure><figcaption>The right arcade, close up</figcaption><canvas id="cr"></canvas></figure></div>
</div>
<script>
var G=__G__,CUTS=__CUTS__,FILMS=__FILMS__,LAND=__LAND__,BLUE=__BLUE__;
function img(src){return new Promise(function(r){var i=new Image();i.onload=function(){r(i)};i.src=src;});}
function px(i){var c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;var g=c.getContext('2d');g.drawImage(i,0,0);return g.getImageData(0,0,c.width,c.height).data;}
var look='night',vari=0,paused=false,t0=performance.now(),tp=0,IM={},base={},ready=false;
var keys=Object.keys(LAND);
Promise.all([].concat(FILMS.map(function(f){return img(f.src)}),keys.map(function(k){return img(LAND[k])}),[img(BLUE)])).then(function(I){
  FILMS.forEach(function(f,i){f.px=px(I[i]);f.W=I[i].naturalWidth;});var k=FILMS.length;
  keys.forEach(function(key,j){IM[key]=I[k+j];});G.blue=px(I[k+keys.length]);
  var cw=document.getElementById('whole');cw.width=G.W/2;cw.height=G.H/2;
  ['l','r'].forEach(function(s){var a=s==='l'?'left':'right',c=G.close[a],cv=document.getElementById('c'+s);cv.width=(c[2]-c[0])*2;cv.height=(c[3]-c[1])*2;});
  ready=true;rebuild();requestAnimationFrame(tick);});
function rebuild(){
  var cv=document.createElement('canvas');cv.width=G.W/2;cv.height=G.H/2;var g=cv.getContext('2d');g.drawImage(IM[look+'_whole'],0,0);
  if(vari<G.nv-1){['left','right'].forEach(function(a){var p=G.patch[a];g.drawImage(IM[look+'_patch_'+a+'_'+vari],p[0],p[1]);});}
  base.whole=g.getImageData(0,0,cv.width,cv.height).data;
  ['l','r'].forEach(function(s){var a=s==='l'?'left':'right',c=document.getElementById('c'+s),gg=c.getContext('2d');gg.imageSmoothingEnabled=true;gg.imageSmoothingQuality='high';
    gg.drawImage(IM[look+'_close_'+a+'_'+vari],0,0,c.width,c.height);});}
function cell(f,k,qx,qy){var x=Math.max(0,Math.min(f.tw-1.001,qx*(f.tw-1))),y=Math.max(0,Math.min(f.th-1.001,qy*(f.th-1)));var ox=(k%f.per)*f.tw,oy=Math.floor(k/f.per)*f.th;
  var i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,p=((oy+j)*f.W+ox+i)*4,W4=f.W*4,d=f.px;return ((d[p]*(1-fx)+d[p+4]*fx)*(1-fy)+(d[p+W4]*(1-fx)+d[p+W4+4]*fx)*fy)/255;}
function draw(T){var cv=document.getElementById('whole'),g=cv.getContext('2d'),w=cv.width,h=cv.height,out=g.createImageData(w,h),o=out.data;o.set(base.whole);var sc=0.5;
  for(var ci=0;ci<CUTS.length;ci++){var c=CUTS[ci],f=FILMS[c.f],r=c.r;
    var x0=((r[0]-G.az0)*G.px)*sc,x1=((r[0]+r[2]-G.az0)*G.px)*sc,y0=((G.el0-r[1])*G.py)*sc,y1=((G.el0-r[1]+r[3])*G.py)*sc;
    var mom=((T*c.fps/f.n+ci*0.37)%1)*f.n,kk=Math.floor(mom),fr=mom-kk,k2=(kk+1)%f.n;
    var lip=c[look][0],foot=c[look][1],vx0=c.v[0]/f.tw,vy0=c.v[1]/f.th,vx1=c.v[2]/f.tw,vy1=c.v[3]/f.th;
    for(var y=Math.max(0,Math.floor(y0));y<Math.min(h,Math.ceil(y1));y++){var qy=(y+.5-y0)/(y1-y0);if(qy<0||qy>1)continue;var vx=vx0+(vx1-vx0)*qy,vy=vy0+(vy1-vy0)*qy;
      var fd=1;if(c.fade>0){var s=Math.max(0,Math.min(1,(qy-(1-c.fade))/c.fade));fd=1-s*s*(3-2*s);}
      var cr=lip[0]+(foot[0]-lip[0])*qy,cg=lip[1]+(foot[1]-lip[1])*qy,cb=lip[2]+(foot[2]-lip[2])*qy;
      for(var x=Math.max(0,Math.floor(x0));x<Math.min(w,Math.ceil(x1));x++){var qx=(x+.5-x0)/(x1-x0);if(qx<0||qx>1)continue;if(c.m)qx=1-qx;
        var a=cell(f,kk,qx-vx*fr,qy-vy*fr),b=cell(f,k2,qx+vx*(1-fr),qy+vy*(1-fr)),wv=a+(b-a)*fr;wv*=wv;var p=(y*w+x)*4;wv*=fd*(1-G.blue[p]/255);if(wv<0.004)continue;
        var s2=Math.max(0,Math.min(1,(wv-0.30)/0.70));s2=s2*s2*(3-2*s2);var lum=cr*.3+cg*.5+cb*.2;
        var lr=cr*.80+((cr*.55+.45*lum)*1.16-cr*.80)*s2,lg=cg*.87+((cg*.55+.45*lum)*1.16-cg*.87)*s2,lb=cb*.96+((cb*.55+.45*lum)*1.16-cb*.96)*s2;
        lr=Math.min(1,lr);lg=Math.min(1,lg);lb=Math.min(1,lb);var R=o[p]/255,Gc=o[p+1]/255,Bc=o[p+2]/255;
        o[p]=Math.sqrt(R*R*(1-wv)+lr*lr*wv)*255;o[p+1]=Math.sqrt(Gc*Gc*(1-wv)+lg*lg*wv)*255;o[p+2]=Math.sqrt(Bc*Bc*(1-wv)+lb*lb*wv)*255;}}}
  g.putImageData(out,0,0);}
var last=0;function tick(ts){requestAnimationFrame(tick);if(ts-last<33)return;last=ts;var T=paused?tp:(performance.now()-t0)/1000;tp=T;draw(T);}
document.querySelectorAll('[data-look]').forEach(function(b){b.onclick=function(){look=b.dataset.look;document.body.classList.toggle('night',look==='night');
  document.querySelectorAll('[data-look]').forEach(function(x){x.classList.toggle('on',x===b)});if(ready)rebuild();};});
G.names.forEach(function(n,i){var b=document.createElement('button');b.dataset.var=i;b.textContent=n;if(i===0)b.className='on';document.getElementById('vars').appendChild(b);});
document.querySelectorAll('[data-var]').forEach(function(b){b.onclick=function(){vari=+b.dataset.var;
  document.querySelectorAll('[data-var]').forEach(function(x){x.classList.toggle('on',x===b)});if(ready)rebuild();};});
document.getElementById('pause').onclick=function(){paused=!paused;if(!paused)t0=performance.now()-tp*1000;this.textContent=paused?'Play':'Pause';};
document.body.classList.add('night');
</script></body></html>"""
html = html.replace('__G__', json.dumps(G)).replace('__CUTS__', json.dumps(cuts)).replace('__FILMS__', json.dumps(films)).replace('__LAND__', json.dumps(L)).replace('__BLUE__', json.dumps(B))
open(OUT, 'w', encoding='utf-8').write(html)
print(OUT, len(html.encode('utf-8')), 'bytes')
