"""Lay finished looks side by side, to judge them together.   python sheet.py OUT.png COLUMNS WIDTH a.png b.png ..."""
import sys
from PIL import Image
o, n, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); L = [Image.open(p).convert('RGB') for p in sys.argv[4:]]; h = round(w * 9 / 16)
S = Image.new('RGB', (n * w, -(-len(L) // n) * h))
for i, m in enumerate(L): S.paste(m.resize((w, h), Image.LANCZOS), (i % n * w, i // n * h))
S.save(o)
