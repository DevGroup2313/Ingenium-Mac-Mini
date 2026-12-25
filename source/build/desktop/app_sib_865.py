"""Ingenium 8.65 (Phaistos 3.59): Ingenium and Phaistos, each in the other (the page's side is modules/r449.js).

Her words (21 December 2026): "I also want you to complete the requests of adding Ingenium into Phaistos' provider list and wiring
that entire system in and do the same for Ingenium and add Phaistos to it as a provider and everything else."

On a computer with both apps, each finds the other's own folder beside its own (Application Support on a Mac, APPDATA on Windows) and
reads the other's desk and long texts there, on her press, for Bring in your work. Nothing there is ever written. The hello the lending
computers answer with names the app (its "name"), so the search tells Phaistos from Ingenium.

  sib_desk()          {ok, app, found, sealed, head, chats, messages, when, size, text}: the other app's desk, as it is kept
  sib_big_get(bid)    {ok, text}: one of its long texts, by the name its conversation gives it
  share_find()        each computer found now says which app answers there ("name")

Restored on 21 December 2026 from the 8.65 launcher packed in the Phaistos 3.59 page's kit store: the session that wrote this patch
paused before it pushed it. Applied to 8.64's launcher it gives that launcher, byte for byte (with the release's own stamp).
"""
import sys

SIB_865 = '# ---------------------------------------------------------------------------\n# 8.65 (app_sib_865.py): Ingenium and Phaistos, each in the other. The other app\'s own folder sits beside this one\'s (Application\n# Support on a Mac, APPDATA on Windows); its desk and long texts are read there, on her press, and never written.\n# ---------------------------------------------------------------------------\n_SIB_OF = {"Ingenium": "Phaistos", "Phaistos": "Ingenium"}  # ING-SIB: the family\'s two apps, kept as written in Phaistos\'s launcher\n\n\ndef _sib_name():\n    return _SIB_OF.get(APP_NAME, "")\n\n\ndef _sib_dir():\n    """the other app\'s own folder on this computer, or None"""\n    n = _sib_name()\n    if not n:\n        return None\n    try:\n        home = pathlib.Path.home()\n        if sys.platform == "darwin":\n            d = home / "Library" / "Application Support" / n\n        elif sys.platform.startswith("win"):\n            d = pathlib.Path(os.environ.get("APPDATA", str(home))) / n\n        else:\n            d = home / ".local" / "share" / n.lower()\n        return d if d.is_dir() else None\n    except Exception:\n        return None\n\n\ndef _sib_desk():\n    """the other app\'s own desk: {ok, app, found, sealed, head, chats, messages, when, size, text}"""\n    n = _sib_name()\n    d = _sib_dir()\n    if d is None:\n        return {"ok": True, "app": n, "found": False}\n    f = d / "desk.json"\n    try:\n        if not f.is_file():\n            return {"ok": True, "app": n, "found": False}\n        st = f.stat()\n        if st.st_size > 64 * 1024 * 1024:\n            return {"ok": False, "app": n, "found": True, "error": "TOOBIG", "size": st.st_size}\n        txt = f.read_text(encoding="utf-8")\n    except Exception as e:  # noqa: BLE001\n        return {"ok": False, "app": n, "found": True, "error": str(e)[:200]}\n    sh = _desk_sealed_head(txt) if "_desk_sealed_head" in globals() else None\n    c, m = (sh["chats"], sh["messages"]) if sh else _desk_counts(txt)\n    return {"ok": True, "app": n, "found": True, "sealed": bool(sh) or txt.startswith(\'{"ing":"locked"\'), "head": sh or {},\n            "chats": c, "messages": m, "when": int(st.st_mtime * 1000), "size": len(txt), "text": txt}\n\n\ndef _sib_big_get(bid):\n    """one long text of the other app\'s desk, by the id its conversation names"""\n    if not isinstance(bid, str) or not _BIG_ID.match(bid):\n        return {"ok": False, "error": "not a long text\'s name"}\n    d = _sib_dir()\n    try:\n        f = None if d is None else d / "big" / (bid + ".txt")\n        if f is not None and f.is_file() and f.stat().st_size <= 64 * 1024 * 1024:\n            return {"ok": True, "text": f.read_text(encoding="utf-8")}\n    except Exception:\n        log_problem("sib_big_get failed", sys.exc_info())\n    return {"ok": False, "error": "not kept there"}'

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_sib_desk" in s:
    print("already patched", p)
    sys.exit(0)

KEEP = '''    def desk_keep_text(self, raw, reason="before-adopt"):
        return _desk_keep(reason or "kept", raw if isinstance(raw, str) else str(raw or ""))

'''
rep(KEEP, KEEP + '''    # 8.65 (app_sib_865.py): the other app of the family on this computer, its work read for Bring in your work (modules/r449.js)
    def sib_desk(self):
        return _sib_desk()

    def sib_big_get(self, bid):
        return _sib_big_get(bid)

''', 2)
rep('''hits.append({"address": "%s:%d" % (ip, port), "computer": h.get("computer") or "",
''', '''hits.append({"address": "%s:%d" % (ip, port), "computer": h.get("computer") or "", "name": str(h.get("name") or "")[:40],
''')
rep('''        return False


def _big_gc(live):''', '''        return False


SIB_BLOCK


def _big_gc(live):'''.replace("SIB_BLOCK", SIB_865))
open(p, "w", encoding="utf-8").write(s)
print("patched", p)
