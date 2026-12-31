"""patch_r291.py FILE [FILE...] : Vesta's pool (modules/r291.js) draws a picture behind its stones (Ingenium 9.14, 31 December 2026).

Her words (31 December 2026), of a first preview with a far shore laid on the pool: "I hate everything about the Vesta preview, it is just
plain ugly and crappy. I HAVE TOLD YOU THAT I HATE THE HALF FADED 3D CARD LOOK! I HATE IT!", and "I truly hate the half shading of the 3D
header cards, I want you to stop applying them to the 3D header cards when you are redesigning them."

So when a picture is given (W.__ingVestaPic, set by modules/r471.js: Vesta's scene by Day and by Night, made in Blender by vesta.py and
composed by vesta_compose.py, and the lake's outline), the pool draws that picture as its whole scene, clear across the card:
  - the picture is read by direction (it was rendered from the pool's own eye, wider than any card), so it stands in its place however the
    card is framed (the view comes closer and turns as the card widens: measure);
  - where the picture shows its lake, the pool's own water is drawn, and what it mirrors is the picture's own reflection of the temple, the
    trees and the sky, rippled by the water's own waves, as before; the stones and their reflections are the pool's own, as before;
  - no fog over the far water, no darkening under the words by Night, the drifting mist lighter: nothing fades or shades any part of
    the card; the picture's colours are kept as they are (the pool's tone curve is undone for them).
With no picture given the pool draws exactly as before. Each change is an exact replacement; the file is left alone if any one of them
is not found once (or if the change is already there).
    python3 patch_r291.py source/build/modules/r291.js"""
import sys

MARK = "uniform sampler2D tP,tM;"
EDITS = [
    # the base camera, kept before the card's framing moves it
    ('  var CF=nrm(sub(TG,CP)),CR=nrm(crs(CF,[0,1,0])),CU=crs(CR,CF),TAN=Math.tan(FOV/2);\n',
     '  var CF=nrm(sub(TG,CP)),CR=nrm(crs(CF,[0,1,0])),CU=crs(CR,CF),TAN=Math.tan(FOV/2);\n'
     '  /* 9.14: the picture behind the stones (modules/r471.js) is read by direction against the eye as it stands before the card moves it */\n'
     '  var CF0=CF.slice(),CR0=CR.slice(),CU0=CU.slice(),PIC=null;\n'),
    # the picture, its lake's outline, and how they are read
    ('"float h1(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}",',
     '"uniform sampler2D tP,tM;uniform float uPic;uniform vec3 uPA,uPB,uPC,uSkyC;uniform vec4 uPR;",\n'
     '  "vec2 pUV(vec3 d){float z=max(dot(d,uPC),1e-4);return clamp(vec2((dot(d,uPA)/z-uPR.x)*uPR.z,(dot(d,uPB)/z-uPR.y)*uPR.w),vec2(0.0005),vec2(0.9995));}",\n'
     '  "vec3 untm(vec3 c){c=clamp(c,0.0,0.994);return -log(1.0-c)/mix(1.75,1.38,uN);}",\n'
     '  "float h1(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}",'),
    ('"vec3 shadeStone(vec3 p,vec3 n,vec3 pl,float id,vec3 rd,float refl){",',
     '"vec3 envR(vec3 r){if(uPic<0.5)return sky(r);vec3 q=normalize(vec3(r.x,max(r.y,0.02),r.z));return mix(uSkyC,untm(texture2D(tP,pUV(q)).rgb),smoothstep(0.12,0.45,dot(q,uPC)));}",\n'
     '  "vec3 shadeStone(vec3 p,vec3 n,vec3 pl,float id,vec3 rd,float refl){",'),
    ('"  c+=sky(r)*fz*gl*1.3+', '"  c+=envR(r)*fz*gl*1.3+'),
    # the main drawing
    ('"  vec3 n,pl;float id;float ts=hitStones(ro,rd,n,pl,id);float tw=rd.y<0.0?-ro.y/rd.y:1e9;vec3 col;float a=1.0;",',
     '"  vec3 n,pl;float id;float ts=hitStones(ro,rd,n,pl,id);float tw=rd.y<0.0?-ro.y/rd.y:1e9;vec3 col;float a=1.0;",\n'
     '  "  vec2 pq=pUV(rd);vec3 PC=uPic>0.5?untm(texture2D(tP,pq).rgb):vec3(0.0);float PL=uPic>0.5?texture2D(tM,pq).r:0.0;",'),
    ('col=mix(col,fogC(),1.0-exp(-max(0.0,dist-5.0)*0.10));}",',
     'col=mix(col,fogC(),(1.0-uPic)*(1.0-exp(-max(0.0,dist-5.0)*0.10)));}",'),
    ('"  else if(tw<1e8){vec3 p=ro+rd*tw;float e=0.012;',
     '"  else if(tw<1e8&&PL<0.995){vec3 p=ro+rd*tw;float e=0.012;'),
    (':sky(r);float uw=uN*(1.0-smoothstep(0.30,0.50,v.x))*(1.0-smoothstep(0.50,0.72,v.y));rc*=1.0-0.5*uw;",',
     ':(uPic>0.5?untm(texture2D(tP,pUV(reflect(reflect(rd,normalize(mix(vec3(0.0,1.0,0.0),wn,0.32))),vec3(0.0,1.0,0.0)))).rgb):sky(r));float uw=(1.0-uPic)*uN*(1.0-smoothstep(0.30,0.50,v.x))*(1.0-smoothstep(0.50,0.72,v.y));rc*=1.0-0.5*uw;",'),
    ('"    col=mix(deep*ao,rc,clamp(F*2.4+mix(0.42,0.12,uN),0.0,1.0))*mix(1.0,ao,0.5);",',
     '"    col=mix(deep*ao,rc,clamp(F*2.4+mix(mix(0.42,0.12,uN),mix(0.70,0.58,uN),uPic),0.0,1.0))*mix(1.0,ao,0.5);",'),
    ('"    float dist=tw;col=mix(col,mistC(),mist(p)*mix(0.03,0.16,smoothstep(1.0,5.0,dist)));float fog=1.0-exp(-max(0.0,dist-3.0)*0.085);col=mix(col,fogC(),fog);",',
     '"    float dist=tw;col=mix(col,mistC(),mist(p)*mix(0.03,0.16,smoothstep(1.0,5.0,dist))*(1.0-0.6*uPic));float fog=(1.0-uPic)*(1.0-exp(-max(0.0,dist-3.0)*0.085));col=mix(col,fogC(),fog);col=mix(col,PC,PL);",'),
    ('"  else{col=sky(rd);a=1.0;}",', '"  else{col=uPic>0.5?PC:sky(rd);a=1.0;}",'),
    # the uniforms found, the picture loaded once it is given, bound in each frame by the theme
    ('["uT","uN","uAsp","uTan","uOx","uCP","uCM","uCur","uOver","uSw","uGl"].forEach(function(n){U[n]=gl.getUniformLocation(pr,n);});',
     '["uT","uN","uAsp","uTan","uOx","uCP","uCM","uCur","uOver","uSw","uGl","uPic","uPA","uPB","uPC","uSkyC","uPR","tP","tM"].forEach(function(n){U[n]=gl.getUniformLocation(pr,n);});'
     'gl.uniform1f(U.uPic,0);gl.uniform1i(U.tP,0);gl.uniform1i(U.tM,1);gl.uniform3fv(U.uPA,new Float32Array(CR0));gl.uniform3fv(U.uPB,new Float32Array(CU0));gl.uniform3fv(U.uPC,new Float32Array(CF0));'),
    ('  function frame(ts){raf=0;if(!vis||!shown||!ok)return;',
     '  /* 9.14: the picture (modules/r471.js): its two looks and its land (white) beside its lake, each made a texture once it has loaded; the sky\'s own\n'
     '     colour (its top rows) for what the stones reflect from behind the eye */\n'
     '  function picTex(im,flipY){var t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);\n'
     '    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]].forEach(function(q){gl.texParameteri(gl.TEXTURE_2D,q[0],q[1]);});return t;}\n'
     '  function loadPic(){var P=W.__ingVestaPic;if(!P||!gl||PIC)return;PIC={};var R=P.rect;gl.uniform4f(U.uPR,R[0],R[2],1/(R[1]-R[0]),1/(R[3]-R[2]));\n'
     '    [["day","d",1.75],["night","n",1.38],["land","m",0]].forEach(function(k){var im=new Image();im.onload=function(){try{PIC[k[1]]=picTex(im);if(k[2]){var c=D.createElement("canvas");c.width=48;c.height=16;var g=c.getContext("2d");g.drawImage(im,0,0,48,16);\n'
     '      var d=g.getImageData(0,0,48,3).data,s=[0,0,0];for(var i=0;i<d.length;i+=4){s[0]+=d[i];s[1]+=d[i+1];s[2]+=d[i+2];}var nn=d.length/4;PIC["s"+k[1]]=s.map(function(x){x=Math.min(.994,x/nn/255);return -Math.log(1-x)/k[2];});}}catch(e){W.__stonesPicErr=String(e);}kick();};im.src=P[k[0]];});}\n'
     '  function bindPic(nt){if(!PIC){loadPic();if(!PIC){gl.uniform1f(U.uPic,0);return;}}var t=nt?PIC.n:PIC.d;if(!t||!PIC.m){gl.uniform1f(U.uPic,0);return;}\n'
     '    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,PIC.m);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform1f(U.uPic,1);gl.uniform3fv(U.uSkyC,new Float32Array(nt?PIC.sn||[0.1,0.1,0.2]:PIC.sd||[0.8,0.8,0.9]));}\n'
     '  function frame(ts){raf=0;if(!vis||!shown||!ok)return;'),
    ('gl.uniform1f(U.uN,night()?1:0);', 'gl.uniform1f(U.uN,night()?1:0);bindPic(night());'),
]


def patch(text):
    if MARK in text:
        return text, "already there"
    for a, b in EDITS:
        n = text.count(a)
        if n != 1:
            return None, "found %d times: %s" % (n, a[:90])
    for a, b in EDITS:
        text = text.replace(a, b)
    return text, "patched"


if __name__ == "__main__":
    for path in sys.argv[1:]:
        t = open(path, encoding="utf-8").read()
        out, how = patch(t)
        if out is None:
            sys.exit("patch_r291.py: %s: %s" % (path, how))
        if how == "patched":
            open(path, "w", encoding="utf-8").write(out)
        print("patch_r291.py: %s %s" % (path, how))
