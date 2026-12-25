"""Mirabilia: the models other makers have shared, by a short name. Each is credited in the app and in README.md.
python models.py NAME ... fetches them (Sketchfab's own API; it needs a token there) into the cache."""
import json, os, sys, urllib.request
CACHE = os.environ.get("MIRABILIA_CACHE", "/tmp/mirabilia-cache")
SK = {
    'temple': 'f3e9bae12d83436bba2f7b24f03ecf0f', 'painted': 'b3445beab77142eb888085033a4db42f', 'zeus': '216d3aff33b9439f87bd0e79c677f9eb', 'apollo': 'c757573759ed49f8a0627c77998afa80',
    'cypress': '249d8cb553a8469e9d645713f8e96ed1', 'cherry': 'f69be55d2e4f4f73b568ebb185bd8496', 'trireme': '5147bcbcd41d49b0bb1d5c235bc6a567', 'horse': 'c66791cb3fc047e7b8a6d521cd1de85c',
    'ishtar': 'cedaba88f4974431a27f3b30ad34f655', 'etemenanki': 'f4ca3d57822e4e73a4952a4fde7693f0', 'mayor': '4924addcca18467b904621b752e7c187', 'angkor': 'be70b89f9c264fc19d63dca2ae78b224',
    'egypta': '19337b2afcc94f689203b2c9bf6c9f85', 'egyptb': '9a780c7a62fb438fa6fdbdfcfc38a484', 'sphinx': '0047be934a22442fa9ed9cc0a119acd2', 'pharos': '57af2bec89b54d33bf7178cc07e342b8',
    'minoan': '59aca556df04462db9cda02784f9c93a', 'rome': '8521d86dcd9043eba0b518ccab430d0f', 'odeon': '50531350a6b84337b95c7c29952308e5', 'tholos': 'b4fbe06384ba439e93643fc8818e5da4',
    'gsphinx': '3f18c515412345769f2457ffdbb82e5f', 'poseidon': '5aa411fc7b2b4e69979d55ae6a7cb052', 'athena': '6e77248670c64c478ac556ba64f250aa', 'lion': '8581d34e85be4d7ba4353c93bdd4036d',
    'arch': '34cc79141552447f98ef8807875a36c2', 'colosseum': 'c1c2391478a34ba9a4c5f254c662fb30', 'olive': '6328df8a0f214143a880a72b86db2ab4', 'pine': 'b263487bab864018a92b609882ce7989',
    'palm': 'd05c8ffb6ec64a7184c4b673e21f7224', 'royalpalm': '3113aadb615e432f934ec5d3407d11ce', 'jungle': '2f093afb792742438f0f7ba7eaab90f0', 'liburna': '0d84c39a677e41e8964cc4f1ea51f504',
    'maple': '9f51e08e56cd4e44b35fd02a3ad8d3a6', 'oak': '750fac732a8c453e9dd748f1396275fa', 'mushrooms': '9d22e02ce2a548959b1c4c4c1d546842', 'lotus': '53d081e40cae4b5ebc66c6e06b5f19ef',
    'town': 'e433923a64d549fabb2d30635d643ab6', 'sunstone': 'c5546bcb4b0447e3acf0031df9338ff5', 'obelisk': 'd9d21d9bbf164d3a8500d9dca4e66011', 'helmet': 'e62e1115e4e841bf9ce689df64cb5ff8',
    # the finer things: scanned peaks and cliffs, temples and houses with all their mouldings, trees leaf by leaf
    'peak': '77809d638bc74232b10c564b178a0570', 'maisan': 'da63d2803ae744a78fb097e61122a253', 'weisse': 'cddef5cc80bc4aab8be65b38c29987fa', 'stranska': '4118802ad14243d59f34c2be3fa77cd4', 'alaska9': '39e29fec9cf040dd925b804f5040ca04', 'alaska14': 'aed4905fb58d4bc1ba00bd0ec2178bcb', 'alaska2': '4016186bdfe943279dc091e69df0e70e',
    'doric': 'ebebc093bfe0483b8e8604d41a988c6f', 'domus': 'd9db21c737b240aeb070c7628695b3fb', 'baths': 'dfbf6432e66d44a5819e6e111c09ac82', 'corinth': 'b0616d71f2d34f9a85c51ba82f457d65', 'doriccols': 'e27b5b5c101c480dbf1a9781ae289155',
    'cipres': '50efbd3872d844169783e746ebf42dac', 'datepalm': '7b16be71b86d45f29bddf8be5913161f', 'canary': '622ffb9dc2904166a1b6f58de6cee854', 'wisteria': 'b1d89a4c913c4ca192533bbca8a4d448', 'bougain': '02fd760652ab48b085c5d46cf9d89676', 'jacaranda': 'e40bd12a6a1a4eb7a71bf2e8c2e671af',
}

def _get(q, t=60): return urllib.request.urlopen(urllib.request.Request(q, headers={'User-Agent': 'Mozilla/5.0'}), timeout=t).read()


def path(name):
    """The model as its maker made it, with its textures at full size, if it has been fetched (see full); else the small copy."""
    z = os.path.join(CACHE, 'skz', name, 'scene.gltf')
    if os.path.exists(z): return z
    u = SK[name]; p = os.path.join(CACHE, 'sk', u + '.glb'); j = os.path.join(CACHE, 'sk', u + '.json')
    if not os.path.exists(p): os.makedirs(os.path.dirname(p), exist_ok=True); about(name); d = json.loads(_get(f'https://api.sketchfab.com/v3/models/{u}/download')); b = _get(d['glb']['url'], 300); open(p + '.part', 'wb').write(b); os.replace(p + '.part', p)
    return p


def about(name):
    u = SK[name]; j = os.path.join(CACHE, 'sk', u + '.json'); os.makedirs(os.path.dirname(j), exist_ok=True)
    if not os.path.exists(j): open(j, 'wb').write(_get('https://api.sketchfab.com/v3/models/' + u))
    return json.load(open(j))


def full(name):
    """Fetch the full-size archive and unpack it in a folder of its own."""
    import zipfile, io, shutil
    r = os.path.join(CACHE, 'skz', name); q = os.path.join(r, 'scene.gltf')
    if os.path.exists(q): return q
    about(name); d = json.loads(_get(f'https://api.sketchfab.com/v3/models/{SK[name]}/download')); z = zipfile.ZipFile(io.BytesIO(_get(d['gltf']['url'], 900))); t = r + '.part'; shutil.rmtree(t, ignore_errors=True); os.makedirs(t)
    for i in z.infolist():
        p = os.path.normpath(os.path.join(t, i.filename))
        if not p.startswith(t + os.sep): raise ValueError('path outside its folder: ' + i.filename)
        if i.is_dir(): os.makedirs(p, exist_ok=True); continue
        os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(z.read(i))
    shutil.rmtree(r, ignore_errors=True); os.replace(t, r); return q


def credit(name):
    d = about(name); return dict(name=d['name'], by=d['user']['displayName'], licence=d['license']['label'], url=d['viewerUrl'])


if __name__ == '__main__':
    import time
    if sys.argv[1:2] == ['--full']:                                     # one at a time, and gently: the shop does not like to be hurried
        for n in sys.argv[2:]:
            for k in range(6):
                try: t = time.time(); had = os.path.exists(os.path.join(CACHE, 'skz', n, 'scene.gltf')); p = full(n); print(n, 'ok', round(sum(os.path.getsize(os.path.join(a, f)) for a, _, F in os.walk(os.path.dirname(p)) for f in F) / 1e6, 1), 'MB', flush=True); break
                except Exception as e: print(n, repr(e)[:140], flush=True); time.sleep(150 if '429' in repr(e) else 20)
            if not had: time.sleep(45)
    else:
        for n in sys.argv[1:]: print(n, round(os.path.getsize(path(n)) / 1e6, 1))
