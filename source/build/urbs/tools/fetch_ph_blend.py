"""Fetch Poly Haven models (CC0) as .blend at one resolution (their levels of detail are in it), each into its own new folder.
python3 -I fetch_ph_blend.py DEST RES NAME..."""
import json, os, subprocess, sys
dest, res, names = sys.argv[1], sys.argv[2], sys.argv[3:]
UA = 'asset-fetch/1.0'
for n in names:
    d = os.path.join(dest, n + '_blend'); os.makedirs(d, exist_ok=True)
    meta = json.loads(subprocess.run(['curl', '-sS', '-m', '60', '-A', UA, 'https://api.polyhaven.com/files/' + n], capture_output=True, check=True).stdout)
    b = meta['blend'][res]['blend']
    todo = [(b['url'], os.path.basename(b['url']))] + [(v['url'], k) for k, v in b.get('include', {}).items()]
    for url, rel in todo:
        p = os.path.normpath(os.path.join(d, rel))
        assert p.startswith(d + os.sep), rel
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p):
            subprocess.run(['curl', '-sS', '-m', '900', '--retry', '3', '-A', UA, '-o', p, url], check=True)
    print('fetched', n, sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs) // 1000000, 'MB', flush=True)
