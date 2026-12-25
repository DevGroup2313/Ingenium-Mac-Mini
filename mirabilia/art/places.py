"""Every painted place, by its id."""
PLACES = {}
def place(id, **k):
    def d(f): PLACES[id] = dict(make=f, **k); return f
    return d
import importlib, os
for _m in (os.environ.get("MIRABILIA_ONLY") or "kleos,thistledown,bijou,shores").split(","): importlib.import_module(_m)
