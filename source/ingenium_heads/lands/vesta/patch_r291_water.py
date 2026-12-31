"""patch_r291_water.py FILE [FILE...] : Vesta's pool looks like a real lake, its stones sitting in it (Ingenium 9.15, 31 December 2026).

Her words (31 December 2026): "The freaking water is not even visible and does NOT LOOK REAL OR LIKE A REAL FREAKING LAKE OR RIVER! Every
freaking thing looks fake and the stones don't even look like they are on the water." Since 9.14 the pool, given a picture, mirrored it at
seven tenths or more everywhere over a light lavender body: it read as sky, not water, and each stone stood over a crisp mirror image of
itself, as if it hovered. With a picture now (and only then: with none the pool is as it was):
- the water's own body is a real lake's, dark and deep (a little green-blue by Day, near black by Night);
- it mirrors by the true angle (Fresnel's), so it is dark and clear where the eye looks down into it, a mirror toward the far shore;
- where the eye looks down into it near a stone, the stone's submerged base is seen through the water, darker with depth, so each stone
  sits in the water;
- behind the words, where the water lies calm, and under the step's tag in the corner, it mirrors a little more of the sky, so the dark
  words by Day stay easy to read.
Applies to r291.js and to a page that carries it, after patch_r291_vesta.py; left alone if already there."""
import sys
OLD = '''    col=mix(deep*ao,rc,clamp(F*2.4+mix(mix(0.42,0.12,uN),mix(0.70,0.58,uN),uPic),0.0,1.0))*mix(1.0,ao,0.5);",'''
NEW = '''    col=mix(deep*ao,rc,clamp(F*2.4+mix(mix(0.42,0.12,uN),mix(0.70,0.58,uN),uPic),0.0,1.0))*mix(1.0,ao,0.5);",
  "    if(uPic>0.5){vec3 dp=mix(vec3(0.030,0.056,0.068),vec3(0.008,0.010,0.022),uN);vec3 tr=refract(rd,wn,0.75);float t3=1e9,id3=-1.0;vec3 n3=vec3(0.0,1.0,0.0),pl3=vec3(0.0);",
  "      for(int i=0;i<5;i++){vec3 nn,pp;float t=hitS(p,tr,uS[i],uS2[i],nn,pp);if(t<t3){t3=t;n3=nn;pl3=pp;id3=float(i);}}",
  "      vec3 bd=t3<1e8?mix(shadeStone(p+tr*t3,n3,pl3,id3,tr,0.4)*vec3(0.50,0.66,0.70),dp,1.0-exp(-t3*10.0)):dp;   /* 9.15: a real lake, its stones sitting in it */",
  "      float cn=smoothstep(0.80,0.88,v.x)*(1.0-smoothstep(0.12,0.22,v.y));float wr=clamp(F*1.35+0.04+(1.0-cz)*0.26+0.24*cn,0.0,1.0);col=mix(bd*mix(1.0,ao,0.6),rc,wr);}",'''
MARK = "a real lake, its stones sitting in it"
for path in sys.argv[1:]:
    s = open(path, encoding="utf-8").read()
    if MARK in s:
        print("patch_r291_water.py: %s already there" % path); continue
    if s.count(OLD) != 1:
        sys.exit("patch_r291_water.py: %s: the water's mixing not found once" % path)
    open(path, "w", encoding="utf-8").write(s.replace(OLD, NEW))
    print("patch_r291_water.py: %s, a real lake, its stones sitting in it" % path)
