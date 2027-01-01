"""patch_metal_live.py SILVER_DAY.png SILVER_NIGHT.png MODULES_DIR : the instruments drawn live follow the metal chosen (Ingenium 9.18).

Her words (1 January 2027): "All of the instruments need to match and have the same gold colour and be changeable from gold to silver on
the 3D header card." The pictures follow the key on each head (metal.py); these are the instruments Ingenium draws live:

- Vocatio's compass (modules/r290.js) reads its metal from a rendered sphere (9.15: the gold one, in the pictures' own gold). Beside it,
  the silver sphere, rendered with the pictures' own silver recipe (ing_matcap.py without ING_METAL, the two PNG files given here, cut as
  patch_r290_matcap.py cuts the gold ones); each look loaded when it is first wanted; until then the silver of the compass's own light.
- Adamas's drum (modules/r292.js) and Fabrica's tree and its stand (modules/r294.js) keep their own silver, as they were, and in gold
  take the gold of the same brightness (gold_ramp.py: the same gold the pictures have at that brightness, by Day and by Night).

Each reads the metal from W.IngMetal (metal.py), or else the app's choices or this device, as the key keeps them, and is drawn again on
the event "ing-metal". Each piece is found once; a module already patched is left alone."""
import base64, io, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from gold_ramp import GRAMP

day_p, night_p, mods = sys.argv[1:4]
SIZE = 160
MARK = "9.18 (1 January 2027): the metal chosen"


def cut(p):   # (as patch_r290_matcap.py cuts the gold spheres)
    im = Image.open(p).convert("RGBA"); a = np.asarray(im)[..., 3]
    ys, xs = np.nonzero(a > 128)
    cx, cy = (xs.min() + xs.max()) / 2.0, (ys.min() + ys.max()) / 2.0
    r = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2.0 * 0.985
    box = (cx - r, cy - r, cx + r, cy + r)
    sq = im.crop(tuple(int(round(v)) for v in box)).resize((SIZE, SIZE), Image.LANCZOS).convert("RGB")
    b = io.BytesIO(); sq.save(b, "WEBP", quality=92, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


def patch(name, edits):
    p = os.path.join(mods, name); s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("patch_metal_live.py: %s already there" % name); return
    for a, b in edits:
        assert s.count(a) == 1, (name, s.count(a), a[:90]); s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s); print("patch_metal_live.py: %s, %d pieces" % (name, len(edits)))


READ = ('try{if(W.IngMetal&&IngMetal.get)return IngMetal.get()==="gold";}catch(e){}var m=null;'
        'try{m=(W.state&&W.state.ingMetal)||localStorage.getItem("ing-metal");}catch(e){}return m!=="silver";')

# ---------- Vocatio's compass ----------
SD, SN = cut(day_p), cut(night_p)
patch("r290.js", [
    ("},VCMP={};\nfunction vcMatcapReady(){",
     "},VCMP={};\n/* " + MARK + " on any head (instruments/metal.py): in gold, the sphere above; in silver, a sphere in the pictures' own silver,\n"
     "   rendered in the same studio and lights (ing_matcap.py without ING_METAL). Each loaded when it is first wanted. */\n"
     'var VCMCS={day:"%s",night:"%s"};\n' % (SD, SN) +
     "function vcGoldNow(){" + READ + "}\n"
     "function vcMatcapReady(){"),
    ('function vcMatcap(nt){var k=nt?"night":"day";if(VCMP[k]!==undefined)return VCMP[k];VCMP[k]=null;',
     'function vcMatcap(nt){var gd=vcGoldNow(),k=(nt?"night":"day")+(gd?"":"S");if(VCMP[k]!==undefined)return VCMP[k];VCMP[k]=null;'),
    ("VCMP[k]={w:c.width,h:c.height,d:g.getImageData(0,0,c.width,c.height).data};vcMatcapReady();}catch(e){}};im.src=VCMC[k];}",
     "VCMP[k]={w:c.width,h:c.height,d:g.getImageData(0,0,c.width,c.height).data};vcMatcapReady();}catch(e){}};im.src=(gd?VCMC:VCMCS)[nt?\"night\":\"day\"];}"),
    ('try{vcMatcap(false);vcMatcap(true);}catch(e){}\n',
     'try{vcMatcap(false);vcMatcap(true);}catch(e){}\n'
     'try{W.addEventListener("ing-metal",function(){try{vcMatcap(false);vcMatcap(true);}catch(e){}vcMatcapReady();});}catch(e){}\n'),
    ('function vcSilver(nx,ny,nz,nt,o){var l=Math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;var M=VCMP[nt?"night":"day"];\n'
     '  if(M){vcMatcapAt(M,.5+.5*nx,.5+.5*ny,o);return;}\n'
     '  var d=2*nz;vcEnv(d*nx,d*ny,d*nz-1,nt,o);\n',
     'function vcSilver(nx,ny,nz,nt,o){var l=Math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;var gd=vcGoldNow(),M=VCMP[(nt?"night":"day")+(gd?"":"S")];\n'
     '  if(M){vcMatcapAt(M,.5+.5*nx,.5+.5*ny,o);return;}if(M===undefined)vcMatcap(nt);\n'
     '  var d=2*nz;vcEnv(d*nx,d*ny,d*nz-1,nt,o);if(!gd){o[0]=vcTone(o[0]*.965);o[1]=vcTone(o[1]*.96);o[2]=vcTone(o[2]*.975);return;}\n'),
])

# ---------- Adamas's drum: its silver as it was; in gold, the gold of the same brightness ----------
def glsl_ramp(rows):
    pts = [rows[i] for i in range(0, 33, 4)]
    return "".join("if(i<%.1f)return vec3(%.1f,%.1f,%.1f);" % (k + 0.5, *p) for k, p in enumerate(pts[:-1])) + "return vec3(%.1f,%.1f,%.1f);" % tuple(pts[-1])


patch("r292.js", [
    ('"uniform float uT,uN,uV,', '"uniform float uT,uN,uV,uMt,'),
    ('["uT","uN","uV",', '["uT","uN","uV","uMt",'),
    ('  "vec3 silverC(vec3 rd,vec3 nn,float sh){if(uN>0.5)return vTone(hEnv(hW(reflect(rd,nn)))*vec3(0.965,0.96,0.985))*sh;",\n'
     '  "  return vTone(vEnv(cmpR(nn))*vec3(0.965,0.96,0.975))*sh;}",\n',
     '  /* ' + MARK + ' on any head (instruments/metal.py): the silver as it was; in gold, the gold the pictures have at the same\n'
     '     brightness, by Day and by Night (instruments/gold_ramp.py, nine of its steps) */\n'
     '  "vec3 gRd(float i){' + glsl_ramp(GRAMP["d"]) + '}",\n'
     '  "vec3 gRn(float i){' + glsl_ramp(GRAMP["n"]) + '}",\n'
     '  "vec3 gildC(vec3 c){float x=clamp(dot(c,vec3(0.2126,0.7152,0.0722)),0.0,1.0)*8.0;float i=min(floor(x),7.0);return (uN>0.5?mix(gRn(i),gRn(i+1.0),x-i):mix(gRd(i),gRd(i+1.0),x-i))/255.0;}",\n'
     '  "vec3 silverC0(vec3 rd,vec3 nn,float sh){if(uN>0.5)return vTone(hEnv(hW(reflect(rd,nn)))*vec3(0.965,0.96,0.985))*sh;",\n'
     '  "  return vTone(vEnv(cmpR(nn))*vec3(0.965,0.96,0.975))*sh;}",\n'
     '  "vec3 silverC(vec3 rd,vec3 nn,float sh){vec3 c=silverC0(rd,nn,sh);return uMt>0.5?gildC(c):c;}",\n'),
    ("  function frame(ts){raf=0;", "  function dGold(){" + READ + "}\n  function frame(ts){raf=0;"),
    ("gl.uniform1f(U.uN,nt?1:0);gl.uniform1f(U.uV,", "gl.uniform1f(U.uN,nt?1:0);gl.uniform1f(U.uMt,dGold()?1:0);gl.uniform1f(U.uV,"),
    ("  function kick(){if(raf===-1){clearTimeout(TMO);TMO=0;raf=0;}if(!raf)raf=requestAnimationFrame(frame);}\n",
     "  function kick(){if(raf===-1){clearTimeout(TMO);TMO=0;raf=0;}if(!raf)raf=requestAnimationFrame(frame);}\n"
     "  try{W.addEventListener(\"ing-metal\",function(){try{kick();}catch(e){}});}catch(e){}\n"),
])

# ---------- Fabrica's tree and its stand: its silver as it was; in gold, the gold of the same brightness ----------
T = open(os.path.join(mods, "r294.js"), encoding="utf-8").read()
PL = T[T.index("  var PL={};function plinthImg(nt){"):T.index("  var FT={};function footImg(nt){")]
FT = T[T.index("  var FT={};function footImg(nt){"):]; FT = FT[:FT.index("\n  /*", 10)]
patch("r294.js", [
    ("function vcTone(v){return v<.8?(v<0?0:v):.8+.2*(1-Math.exp(-(v-.8)*5));}\n",
     "function vcTone(v){return v<.8?(v<0?0:v):.8+.2*(1-Math.exp(-(v-.8)*5));}\n"
     "/* " + MARK + " on any head (instruments/metal.py): the tree's silver as it was; in gold, the gold the pictures have at the\n"
     "   same brightness, by Day and by Night (IngMetal.goldOf) */\n"
     "function fbGold(){if(!W.IngMetal||!IngMetal.goldOf)return false;" + READ + "}\n"
     "function fbGild(o,nt){if(!fbGold())return;var c=IngMetal.goldOf(o[0]*255,o[1]*255,o[2]*255,nt);o[0]=c[0]/255;o[1]=c[1]/255;o[2]=c[2]/255;}\n"
     "var FBGH={};function gh(h,nt){if(!fbGold())return h;var k=(nt?\"n\":\"d\")+h;if(FBGH[k])return FBGH[k];var o=[parseInt(h.slice(1,3),16)/255,parseInt(h.slice(3,5),16)/255,parseInt(h.slice(5,7),16)/255];fbGild(o,nt);return FBGH[k]=hex(o);}\n"
     "function fbMk(){return fbGold()?\"g\":\"s\";}\n"),
    ("function vcSilver(nx,ny,nz,nt,o){var l=Math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;var d=2*nz;vcEnv(d*nx,d*ny,d*nz-1,nt,o);\n"
     "  o[0]=vcTone(o[0]*.965);o[1]=vcTone(o[1]*.96);o[2]=vcTone(o[2]*.975);}\n",
     "function vcSilver(nx,ny,nz,nt,o){var l=Math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;var d=2*nz;vcEnv(d*nx,d*ny,d*nz-1,nt,o);\n"
     "  o[0]=vcTone(o[0]*.965);o[1]=vcTone(o[1]*.96);o[2]=vcTone(o[2]*.975);}\n"
     "function vcMetal(nx,ny,nz,nt,o){vcSilver(nx,ny,nz,nt,o);fbGild(o,nt);}\n"),
    ('key=(nt?"n":"d")+b;if(RAMP[key])return RAMP[key];', 'key=(nt?"n":"d")+fbMk()+b;if(RAMP[key])return RAMP[key];'),
    ("out.push(hex([o[0]*e+lf,o[1]*e+lf,o[2]*e+lf*1.3]));}return RAMP[key]=out;}",
     "var q=[o[0]*e+lf,o[1]*e+lf,o[2]*e+lf*1.3];fbGild(q,nt);out.push(hex(q));}return RAMP[key]=out;}"),
    (PL, PL.replace('var key=nt?"n":"d";', 'var key=(nt?"n":"d")+fbMk();', 1).replace("vcSilver(", "vcMetal(")),
    (FT, FT.replace('var key=nt?"n":"d";', 'var key=(nt?"n":"d")+fbMk();', 1).replace("vcSilver(", "vcMetal(")),
    ('[w,nt?"#4e4766":"#9a93b3",0.6],[w*0.62,nt?"#9d96b5":"#e6e2ef",-0.5],[Math.max(0.8,w*0.22),nt?"#f2eefb":"#ffffff",-w*0.28]]',
     '[w,gh(nt?"#4e4766":"#9a93b3",nt),0.6],[w*0.62,gh(nt?"#9d96b5":"#e6e2ef",nt),-0.5],[Math.max(0.8,w*0.22),gh(nt?"#f2eefb":"#ffffff",nt),-w*0.28]]'),
    ('gr.addColorStop(0,nt?"#f2eefb":"#ffffff");gr.addColorStop(0.5,nt?"#8c86a6":"#c9c4d8");gr.addColorStop(1,nt?"#3c3652":"#7d7695");',
     'gr.addColorStop(0,gh(nt?"#f2eefb":"#ffffff",nt));gr.addColorStop(0.5,gh(nt?"#8c86a6":"#c9c4d8",nt));gr.addColorStop(1,gh(nt?"#3c3652":"#7d7695",nt));'),
    ('cap.addColorStop(0,nt?"#e8e2f6":"#ffffff");cap.addColorStop(1,nt?"#5a5470":"#a8a2bd");',
     'cap.addColorStop(0,gh(nt?"#e8e2f6":"#ffffff",nt));cap.addColorStop(1,gh(nt?"#5a5470":"#a8a2bd",nt));'),
    ('try{new MutationObserver(function(){SIG="";refresh();draw();kick();}).observe(D.body,',
     'try{W.addEventListener("ing-metal",function(){SIG="";refresh();draw();kick();});}catch(e){}\n'
     'try{new MutationObserver(function(){SIG="";refresh();draw();kick();}).observe(D.body,'),
])


# ---------- Opes's astrolabe (three.js): in Ingenium its gold was a paler gold of its own; now the pictures' gold, or their silver ----------
# Measured (1 January 2027) against Lector's pictures in the gold she approved, in the middle of their brightness: by Day green to red
# 0.77 and blue to red 0.47 (the astrolabe in its old gold: 0.82 and 0.65); by Night 0.72 and 0.42, which its old gold already gave
# (0.70 and 0.41) under its own night light. Its silver: the pictures' silver, a little cool, as theirs is.
patch("r443.js", [
    ("  var METAL = { royal: [0.72, 0.625, 0.43], champagne: [0.735, 0.665, 0.52], antique: [0.655, 0.525, 0.315], silver: [0.70, 0.69, 0.665] };\n",
     "  var METAL = { royal: [0.72, 0.625, 0.43], champagne: [0.735, 0.665, 0.52], antique: [0.655, 0.525, 0.315], silver: [0.70, 0.69, 0.665] };\n"
     "  /* " + MARK + " on any head (instruments/metal.py): in Ingenium the astrolabe takes the pictures' gold, by Day and by\n"
     "     Night, or their silver (measured against Lector's instruments in the gold she approved) */\n"
     "  var ING_METAL = { gold: { day: [0.74, 0.60, 0.30], night: [0.71, 0.63, 0.43] }, silver: { day: [0.675, 0.68, 0.71], night: [0.66, 0.665, 0.705] } };\n"),
    ('G = METAL[look.app === "ing" ? "royal" : (look.metal || "royal")] || METAL.royal, gc',
     'G = look.app === "ing" ? ING_METAL[look.ingMetal === "silver" ? "silver" : "gold"][look.night ? "night" : "day"] : (METAL[look.metal || "royal"] || METAL.royal), gc'),
    ('function metal() { var m = D.documentElement.getAttribute("data-phx-metal");',
     'function ingMetal() { var m = D.documentElement.getAttribute("data-ing-metal"); if (!m) { try { m = W.IngMetal && IngMetal.get ? IngMetal.get() : null; } catch (e) { m = null; } } return m === "silver" ? "silver" : "gold"; }\n'
     'function metal() { var m = D.documentElement.getAttribute("data-phx-metal");'),
    ('function lookNow() { return { app: isPhx ? "phx" : "ing", pal: pal(), night: night(), metal: metal() }; }',
     'function lookNow() { return { app: isPhx ? "phx" : "ing", pal: pal(), night: night(), metal: metal(), ingMetal: ingMetal() }; }'),
    ('attributeFilter: ["data-phx-pal", "data-phx-metal"] }); } catch (e) {}',
     'attributeFilter: ["data-phx-pal", "data-phx-metal", "data-ing-metal"] }); } catch (e) {}'),
])
