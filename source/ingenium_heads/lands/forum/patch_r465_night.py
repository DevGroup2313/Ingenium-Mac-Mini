"""patch_r465_night.py NIGHT.png R465.js : Concordia's night with crisp clouds (Ingenium 9.18, 1 January 2027).

Her words (1 January 2027): "The clouds are just a smeared haze on the Concordia page night sky and I was very clear about hating that and
also wanting that fixed!" The Forum rendered again from the head's own place (forum2.py, its mist by a second quick render in Blender 5)
and set under a night made as Vocatio's approved night was made (compose_dfn.py): a day's clouds, photographed in a fraction of a second
and so crisp (Poly Haven, kloofendal_48d_partly_cloudy_puresky, CC0), brought to a moonlit night in Concordia's own violet grey, the stars
of a real clear night few and faint (lakeside_night, CC0), the real moon where it was. Her choice, of live preview 33: A, the moon in open
sky ("I approve of all of the previews"). Made with:
  SKYTOP=0.245,0.252,0.366 SKYHOR=0.262,0.266,0.372 CLOUDTINT=0.72,0.72,0.88 CLOUDK=0.42 CLOUDBG=0.62 HAZEK=0.42 SKYK=1.7 MOONX=0.584
  MOONY=0.228 MOONDISK=54 STARK=0.5 python3 compose_dfn.py h_night.png h_night_mist0001.png <kloofendal> <lakeside_night> out 250 54 20
The Day picture is as it was."""
import base64, io, re, sys
from PIL import Image
night_p, mod = sys.argv[1:3]
im = Image.open(night_p).convert("RGB"); assert im.size == (2254, 940), im.size
b = io.BytesIO(); im.save(b, "WEBP", quality=82, method=6); data = base64.b64encode(b.getvalue()).decode()
s = open(mod, encoding="utf-8").read()
pat = r'(html body\[data-theme="night"\] #page-blend#page-blend \.bx-head\.ihx-has-i3\{background:url\(data:image/webp;base64,)([A-Za-z0-9+/=]+)(\))'
assert len(re.findall(pat, s)) == 1, "the night picture's rule not found once"
s = re.sub(pat, lambda m: m.group(1) + data + m.group(3), s)
NOTE = ("   9.18: her words (1 January 2027), \"The clouds are just a smeared haze on the Concordia page night sky\": a photograph of a night sky is\n"
        "   a long exposure, its clouds smeared as they drift. The night is now made as Vocatio's approved night is (lands/forum/compose_dfn.py):\n"
        "   a day's clouds, photographed in a fraction of a second and crisp, brought to a moonlit night in Concordia's own violet grey, the moon\n"
        "   in open sky where it was (her choice A of live preview 33). The Forum rendered again from the same place. */\n")
k = s.index("*/", s.index("R465 ·")); assert "9.18: her words" not in s
s = s[:k] + NOTE.rstrip("*/\n") + "*/" + s[k + 2:] if False else s[:k] + "\n" + NOTE[:-4] + s[k:]
open(mod, "w", encoding="utf-8").write(s)
print("r465: the night with crisp clouds,", len(b.getvalue()), "bytes")
