"""valley_fix22.py NEW_LANDS NOW_LANDS OUT.html : a live preview of the elven valley fixed where it is (1 January 2027): the arches as they are,
refined, and the four side falls fixed in their places, against the valley as it is in the apps, by Day and by Night. Every fall plays its own
filmed frames as the Quiet Screen plays them. One file, under 1 MB."""
import base64, io, json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

NEW, NOW, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/', sys.argv[3]
VIEWS = [('The left fall at the rim', (130, 0, 330, 330)), ('The left fall by the domed pavilion', (541, 30, 741, 330)),
         ('The right fall from the rim', (2997, 30, 3197, 460)), ('The far right fall', (3290, 0, 3490, 420)),
         ('The left arcade, close up', (670, 438, 1222, 686)), ('The right arcade, close up', (2282, 490, 2652, 706))]
FQ, CQ, STEP = int(os.environ.get('FQ', '70')), int(os.environ.get('CQ', '78')), int(os.environ.get('STEP', '3'))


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
    out = {k: np.clip(Lk * cov + sky * (1 - cov), 0, 255).astype(np.uint8) for k, Lk, sky in (('night', night, np.array([22, 18, 44.0])), ('day', day, np.array([176, 196, 228.0])))}
    blue = np.clip(mk[..., 2] + (255 - mk[..., 0]), 0, 255).astype(np.uint8)
    return meta, out, blue


mn, new, blue_n = looks(NEW)
mo, now, blue_o = looks(NOW)
W, H = mn['size']
L = {}
# the whole valley: the apps' own, with what the fix changes laid over it in patches
diff = np.zeros((H, W), bool)
for k in ('night', 'day'):
    diff |= np.abs(new[k].astype(int) - now[k].astype(int)).max(2) > 4
diff |= np.abs(blue_n.astype(int) - blue_o.astype(int)) > 8
lab, nl = ndi.label(ndi.binary_dilation(diff, iterations=24))
boxes = []
for sl in ndi.find_objects(lab):
    y0, y1, x0, x1 = sl[0].start // 2 * 2, min(H, sl[0].stop + 2) // 2 * 2, sl[1].start // 2 * 2, min(W, sl[1].stop + 2) // 2 * 2
    if (y1 - y0) * (x1 - x0) > 64:
        boxes.append([x0, y0, x1, y1])
for k in ('night', 'day'):
    L[k + '_whole'] = b64(Image.fromarray(now[k]).resize((W // 2, H // 2), Image.LANCZOS), 'WEBP', quality=74, method=6)
    half = Image.fromarray(new[k]).resize((W // 2, H // 2), Image.LANCZOS)
    for i, (x0, y0, x1, y1) in enumerate(boxes):
        L['%s_patch_%d' % (k, i)] = b64(half.crop((x0 // 2, y0 // 2, x1 // 2, y1 // 2)), 'WEBP', quality=76, method=6)
    for vi, (_, (x0, y0, x1, y1)) in enumerate(VIEWS):
        q_ = CQ if vi < 4 else CQ - 8
        L['%s_view_%d_new' % (k, vi)] = b64(Image.fromarray(new[k][y0:y1, x0:x1]), 'WEBP', quality=q_, method=6)
        L['%s_view_%d_now' % (k, vi)] = b64(Image.fromarray(now[k][y0:y1, x0:x1]), 'WEBP', quality=q_, method=6)
BL = {'whole_new': b64(Image.fromarray(blue_n).resize((W // 2, H // 2), Image.BILINEAR), 'WEBP', quality=90, method=6),
      'whole_now': b64(Image.fromarray(blue_o).resize((W // 2, H // 2), Image.BILINEAR), 'WEBP', quality=90, method=6)}
for vi, (_, (x0, y0, x1, y1)) in enumerate(VIEWS):
    BL['view_%d_new' % vi] = b64(Image.fromarray(blue_n[y0:y1, x0:x1]), 'WEBP', quality=92, method=6)
    BL['view_%d_now' % vi] = b64(Image.fromarray(blue_o[y0:y1, x0:x1]), 'WEBP', quality=92, method=6)
sheet = Image.open(NEW + 'vale_falls.webp').convert('L')
films, fkey = [], {}


def film(c):
    key = tuple(c['t'])
    if key not in fkey:
        x0, y0, tw, th, per = c['t']; n = c['n']
        keep = list(range(0, n, STEP))
        per2 = max(1, 4000 // tw); rows = (len(keep) + per2 - 1) // per2
        S2 = Image.new('L', (per2 * tw, rows * th))
        for j, k in enumerate(keep):
            S2.paste(sheet.crop((x0 + (k % per) * tw, y0 + (k // per) * th, x0 + (k % per) * tw + tw, y0 + (k // per) * th + th)), ((j % per2) * tw, (j // per2) * th))
        fkey[key] = len(films)
        films.append({'src': b64(S2, 'WEBP', quality=FQ, method=6), 'tw': tw, 'th': th, 'per': per2, 'n': len(keep)})
    return fkey[key]


def cutlist(meta):
    return [{'r': c['r'], 'f': film(c), 'fps': c['fps'] / float(STEP), 'v': c['v'], 'day': c['day'], 'night': c['night'], 'm': c.get('m', 0), 'fade': c.get('fade', 0)} for c in meta['cuts']]


CUTS = {'new': cutlist(mn), 'now': cutlist(mo)}
G = dict(az0=mn['az'][0], el0=mn['el'][0], px=W / (mn['az'][1] - mn['az'][0]), py=H / (mn['el'][0] - mn['el'][1]), W=W, H=H, boxes=boxes,
         views=[[n, list(r)] for n, r in VIEWS])
html = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The elven valley, fixed where it is (preview 22)</title>
<style>
html,body{margin:0}body{background:#efeaf6;color:#2a2140;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif}
body.night{background:#100b1c;color:#ebe5f7}
.wrap{max-width:1320px;margin:22px auto 40px;padding:0 20px}
h1{margin:0 0 4px;font:600 27px/1.2 "Cormorant Garamond",Cormorant,Garamond,Georgia,serif}
p.lead{margin:0 0 14px;font-size:13.5px;line-height:1.55;opacity:.88;max-width:1100px}
figure{margin:0 0 18px}figcaption{font:700 10.5px/1 Inter,system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.75;margin:0 0 8px}
canvas{width:100%;height:auto;border-radius:22px;display:block;box-shadow:0 12px 30px rgba(60,40,110,.18);background:#000}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}@media (max-width:900px){.grid,.grid4{grid-template-columns:1fr 1fr}}
.keys{display:flex;gap:8px;margin:6px 0 14px;flex-wrap:wrap}
.keys button{appearance:none;-webkit-appearance:none;border:1px solid rgba(110,80,180,.28);background:#fff;color:#2a2140;border-radius:999px;padding:8px 15px;
  font:600 13px/1 Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 1px 0 #fff inset,0 2px 5px rgba(60,40,110,.12);transition:transform .15s ease}
.keys button:hover{transform:translateY(-2px)}.keys button.on{background:linear-gradient(180deg,#7a52d0,#5f39b4);color:#fff;border-color:transparent}
body.night .keys button{background:#231b33;color:#ebe5f7;border-color:rgba(200,180,255,.22)}body.night .keys button.on{background:linear-gradient(180deg,#8a62e0,#6a44c4);color:#fff}
.sep{width:1px;background:rgba(110,80,180,.25);margin:0 4px}
</style></head><body>
<div class="wrap">
<h1>The elven valley, fixed where it is</h1>
<p class="lead">A live preview, not the app: every fall plays its own filmed water, as the Quiet Screen plays it. Nothing was removed. <b>The four
side falls</b> stay in their places and are fixed: each is now the same filmed water as the middle pair you approved, fuller than before; each
starts at the cliff's rim (the one that began half way down bare rock now begins at the rim); each runs down until the roofs, towers and trees
before the rock hide its foot, instead of fading out in mid air; and the rock it runs over is darker, as wet rock is. <b>The tall arches</b> stay
open to the rock as they are, refined: the lamps that lit the bare rock under them are gone, and where the bare face of the ledge showed
above low rocks, flat as a wall, there is now natural rock up to the gallery's floor. Both were made in the valley's own scene. Everything else
is as it is in your apps.</p>
<div class="keys"><button data-look="night" class="on">By Night</button><button data-look="day">By Day</button><span class="sep"></span>
<button data-var="new" class="on">Fixed</button><button data-var="now">As in the apps now</button><span class="sep"></span><button id="pause">Pause</button></div>
<figure><figcaption>The whole valley</figcaption><canvas id="c_whole"></canvas></figure>
<div class="grid4" id="views4"></div><div class="grid" id="views"></div>
</div>
<script>
var G=__G__,CUTS=__CUTS__,FILMS=__FILMS__,LAND=__LAND__,BLUE=__BLUE__;
function img(src){return new Promise(function(r){var i=new Image();i.onload=function(){r(i)};i.src=src;});}
function px(i){var c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;var g=c.getContext('2d');g.drawImage(i,0,0);return g.getImageData(0,0,c.width,c.height).data;}
var look='night',vari='new',paused=false,t0=performance.now(),tp=0,IM={},V={},ready=false;
var lk=Object.keys(LAND),bk=Object.keys(BLUE);
G.views.forEach(function(v,i){var f=document.createElement('figure');f.innerHTML='<figcaption>'+v[0]+'</figcaption><canvas id="c_v'+i+'"></canvas>';document.getElementById(i<4?'views4':'views').appendChild(f);});
Promise.all([].concat(FILMS.map(function(f){return img(f.src)}),lk.map(function(k){return img(LAND[k])}),bk.map(function(k){return img(BLUE[k])}))).then(function(I){
  FILMS.forEach(function(f,i){f.px=px(I[i]);f.W=I[i].naturalWidth;});var k=FILMS.length;
  lk.forEach(function(key,j){IM[key]=I[k+j];});k+=lk.length;var B={};bk.forEach(function(key,j){B[key]=px(I[k+j]);});
  V.whole={id:'c_whole',sc:0.5,ox:0,oy:0,w:G.W/2,h:G.H/2,blue:{new:B.whole_new,now:B.whole_now}};
  G.views.forEach(function(v,i){var r=v[1];V['v'+i]={id:'c_v'+i,sc:1,ox:r[0],oy:r[1],w:r[2]-r[0],h:r[3]-r[1],blue:{new:B['view_'+i+'_new'],now:B['view_'+i+'_now']},vi:i};});
  Object.keys(V).forEach(function(n){var c=document.getElementById(V[n].id);c.width=V[n].w;c.height=V[n].h;});
  ready=true;rebuild();requestAnimationFrame(tick);});
function rebuild(){Object.keys(V).forEach(function(n){var v=V[n],cv=document.createElement('canvas');cv.width=v.w;cv.height=v.h;var g=cv.getContext('2d');
  if(n==='whole'){g.drawImage(IM[look+'_whole'],0,0);if(vari==='new'){G.boxes.forEach(function(b,i){g.drawImage(IM[look+'_patch_'+i],b[0]/2,b[1]/2);});}}
  else g.drawImage(IM[look+'_view_'+v.vi+'_'+vari],0,0);
  v.base=g.getImageData(0,0,v.w,v.h).data;});}
function cell(f,k,qx,qy){var x=Math.max(0,Math.min(f.tw-1.001,qx*(f.tw-1))),y=Math.max(0,Math.min(f.th-1.001,qy*(f.th-1)));var ox=(k%f.per)*f.tw,oy=Math.floor(k/f.per)*f.th;
  var i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,p=((oy+j)*f.W+ox+i)*4,W4=f.W*4,d=f.px;return ((d[p]*(1-fx)+d[p+4]*fx)*(1-fy)+(d[p+W4]*(1-fx)+d[p+W4+4]*fx)*fy)/255;}
function draw(v,T){var cv=document.getElementById(v.id),g=cv.getContext('2d'),w=v.w,h=v.h,out=g.createImageData(w,h),o=out.data;o.set(v.base);var bl=v.blue[vari],cuts=CUTS[vari];
  for(var ci=0;ci<cuts.length;ci++){var c=cuts[ci],f=FILMS[c.f],r=c.r;
    var x0=((r[0]-G.az0)*G.px-v.ox)*v.sc,x1=((r[0]+r[2]-G.az0)*G.px-v.ox)*v.sc,y0=((G.el0-r[1])*G.py-v.oy)*v.sc,y1=((G.el0-r[1]+r[3])*G.py-v.oy)*v.sc;
    if(x1<0||y1<0||x0>w||y0>h)continue;var mom=((T*c.fps/f.n+ci*0.37)%1)*f.n,kk=Math.floor(mom),fr=mom-kk,k2=(kk+1)%f.n;
    var lip=c[look][0],foot=c[look][1],vx0=c.v[0]/f.tw,vy0=c.v[1]/f.th,vx1=c.v[2]/f.tw,vy1=c.v[3]/f.th;
    for(var y=Math.max(0,Math.floor(y0));y<Math.min(h,Math.ceil(y1));y++){var qy=(y+.5-y0)/(y1-y0);if(qy<0||qy>1)continue;var vx=vx0+(vx1-vx0)*qy,vy=vy0+(vy1-vy0)*qy;
      var fd=1;if(c.fade>0){var s=Math.max(0,Math.min(1,(qy-(1-c.fade))/c.fade));fd=1-s*s*(3-2*s);}
      var cr=lip[0]+(foot[0]-lip[0])*qy,cg=lip[1]+(foot[1]-lip[1])*qy,cb=lip[2]+(foot[2]-lip[2])*qy;
      for(var x=Math.max(0,Math.floor(x0));x<Math.min(w,Math.ceil(x1));x++){var qx=(x+.5-x0)/(x1-x0);if(qx<0||qx>1)continue;if(c.m)qx=1-qx;
        var a=cell(f,kk,qx-vx*fr,qy-vy*fr),b=cell(f,k2,qx+vx*(1-fr),qy+vy*(1-fr)),wv=a+(b-a)*fr;wv*=wv;var p=(y*w+x)*4;wv*=fd*(1-bl[p]/255);if(wv<0.004)continue;
        var s2=Math.max(0,Math.min(1,(wv-0.30)/0.70));s2=s2*s2*(3-2*s2);var lum=cr*.3+cg*.5+cb*.2;
        var lr=cr*.80+((cr*.55+.45*lum)*1.16-cr*.80)*s2,lg=cg*.87+((cg*.55+.45*lum)*1.16-cg*.87)*s2,lb=cb*.96+((cb*.55+.45*lum)*1.16-cb*.96)*s2;
        lr=Math.min(1,lr);lg=Math.min(1,lg);lb=Math.min(1,lb);var R=o[p]/255,Gc=o[p+1]/255,Bc=o[p+2]/255;
        o[p]=Math.sqrt(R*R*(1-wv)+lr*lr*wv)*255;o[p+1]=Math.sqrt(Gc*Gc*(1-wv)+lg*lg*wv)*255;o[p+2]=Math.sqrt(Bc*Bc*(1-wv)+lb*lb*wv)*255;}}}
  g.putImageData(out,0,0);}
var last=0;function tick(ts){requestAnimationFrame(tick);if(ts-last<40)return;last=ts;var T=paused?tp:(performance.now()-t0)/1000;tp=T;Object.keys(V).forEach(function(n){draw(V[n],T);});}
document.querySelectorAll('[data-look]').forEach(function(b){b.onclick=function(){look=b.dataset.look;document.body.classList.toggle('night',look==='night');
  document.querySelectorAll('[data-look]').forEach(function(x){x.classList.toggle('on',x===b)});if(ready)rebuild();};});
document.querySelectorAll('[data-var]').forEach(function(b){b.onclick=function(){vari=b.dataset.var;
  document.querySelectorAll('[data-var]').forEach(function(x){x.classList.toggle('on',x===b)});if(ready)rebuild();};});
document.getElementById('pause').onclick=function(){paused=!paused;if(!paused)t0=performance.now()-tp*1000;this.textContent=paused?'Play':'Pause';};
document.body.classList.add('night');
</script></body></html>"""
html = html.replace('__G__', json.dumps(G)).replace('__CUTS__', json.dumps(CUTS)).replace('__FILMS__', json.dumps(films)).replace('__LAND__', json.dumps(L)).replace('__BLUE__', json.dumps(BL))
open(OUT, 'w', encoding='utf-8').write(html)
print(OUT, len(html.encode('utf-8')), 'bytes;', len(boxes), 'patches')
sz = {}
for k, v in L.items():
    g = 'whole' if k.endswith('_whole') else ('patch' if '_patch_' in k else 'view' + k.split('_view_')[1][0])
    sz[g] = sz.get(g, 0) + len(v)
print('  sizes (KB): films %s; land %s; blue %d' % ([len(f['src']) // 1024 for f in films], {k: v // 1024 for k, v in sz.items()}, sum(len(v) for v in BL.values()) // 1024))
