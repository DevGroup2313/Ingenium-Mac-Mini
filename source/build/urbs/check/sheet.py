import sys
from PIL import Image
out = sys.argv[1]; cols = int(sys.argv[2]); s = float(sys.argv[3]); names = sys.argv[4:]
ims = [Image.open(n).convert('RGB') for n in names]
w, h = int(ims[0].size[0] * s), int(ims[0].size[1] * s)
rows = (len(ims) + cols - 1) // cols
o = Image.new('RGB', (cols * w + (cols - 1) * 6, rows * h + (rows - 1) * 6), 'white')
for i, im in enumerate(ims):
    o.paste(im.resize((w, h), Image.LANCZOS), ((i % cols) * (w + 6), (i // cols) * (h + 6)))
o.save(out)
