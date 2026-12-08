"""8.42 (8 December 2026): every fix Tabula has had in Ingenium, in order, in one list, for every app that carries Tabula.

The owner's words (8 December 2026): "I want the Tabula fixes to be applied to all of my apps and editions that carry Tabula across
the board, not just limited to Ingenium's Tabula."

Ingenium's page (build_page.py, R118 onward) carries Tabula after these steps; Clavis's Desk carried Tabula's own file without
them (its vendor/apps/tabula.html was this folder's tabula.html, unpatched). Both now take Tabula from here, so a fix made once
reaches every Tabula at the next build of each app:

  R124   tabula_patch.py         every part of a document kept when it saves itself or moves between windows
  R127   tabula_big_patch.py     a thesis of 100,000 words (pages laid out by need, the larger store)
  R128   tabula_flow_patch.py    paragraphs run on across pages; a note no longer lays out the whole thesis again
  R129   tabula_look_patch.py    the raised pages and the 3D notes key, even when Tabula stands alone
  R130   tabula_notes_patch.py   footnotes as Word sets them, at each page's foot
  R132   tabula_room_patch.py    room to grow: autosave up to 256 MB in the larger store
  6.8.1  tabula_hf_patch.py      no "Header" and "Footer" labels in its PDF and Word files
  6.8.1  tabula_ribbon_patch.py  colours, sizes, Grow and Shrink land at the first press
  8.42   tabula_841_patch.py     the Comments and the Header and Footer by night; comment cards raised; no empty Header or Footer
                                 on a file opened from the device; the row of Write, Documents, Daily and Conversations folds
                                 away; the grey strip at the top is gone

What each app adds around Tabula afterwards stays its own (Ingenium's house_patch.py, storage_shim.py and safe_import_patch.py;
Carpe Diem's dress, which Ingenium and Clavis lay in when the frame opens).

  patch_all(html) -> html          (html: this folder's tabula.html)
  python3 -I tabula_chain.py OUT   writes the patched Tabula to OUT
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHAIN = ["tabula_patch", "tabula_big_patch", "tabula_flow_patch", "tabula_look_patch", "tabula_notes_patch", "tabula_room_patch",
         "tabula_hf_patch", "tabula_ribbon_patch", "tabula_841_patch"]


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def patch_all(html):
    for name in CHAIN:
        html = _load(name).patch(html)
    return html


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 -I tabula_chain.py OUT.html")
    src = open(os.path.join(HERE, "tabula.html"), encoding="utf-8").read()
    out = patch_all(src)
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        f.write(out)
    print("Tabula with every fix: %d characters (from %d), %d steps" % (len(out), len(src), len(CHAIN)))
