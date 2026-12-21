"""Ingenium 8.65 (Phaistos 3.59): Ingenium and Phaistos, each in the other (the page's side is modules/r449.js).

Her words (21 December 2026): "I also want you to complete the requests of adding Ingenium into Phaistos' provider list and wiring
that entire system in and do the same for Ingenium and add Phaistos to it as a provider and everything else." Her earlier words of the
same request: "I also want you to build into Ingenium a path to bring in exported work and data from Phaistos to Ingenium's pages and
vice versa for Phaistos from Ingenium. I want a true pipeline built in for both apps and also for Phaistos to be offered as an option
inside of Ingenium next to the other providers such as Claude, ChatGPT, Ollama, and etc."

What the computer apps add:
  _sib_desk()          the other app's own desk on this computer (Phaistos's for Ingenium, Ingenium's for Phaistos), read and never
                       changed: its counts, whether it is sealed by that app's sign-in, and its text. Only that app's own desk is read,
                       never another person's profile kept in it. A sealed desk stays sealed here; the page opens it only with that
                       app's password or its ten words, and keeps neither.
  _sib_big_get(bid)    one long text that a conversation of that desk names (its attachments and pages), read and never changed.
  share_find()         each computer found on the Wi-Fi now says which app of the family answers there (its hello's name), so a
                       device can tell Phaistos from Ingenium on the same computer.

Phaistos's launcher is made from this one (phaistos/refresh_apps.py), which renames the app everywhere in it: the two names in
_SIB_OF are kept as written there (refresh_apps.py's KEEP), so each app still knows the other.
"""
import sys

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

# the bridge: both of the launcher's classes (the Mac's and Windows's) gain the two calls, beside the search for other computers
rep('''    def share_find(self):
        return _share_find()
''', '''    # 8.65 (app_sib_865.py): the other app of the family on this computer, its work read for Bring in your work (modules/r449.js)
    def sib_desk(self):
        return _sib_desk()

    def sib_big_get(self, bid):
        return _sib_big_get(bid)

    def share_find(self):
        return _share_find()
''', 2)

# the search on the Wi-Fi: which app answers at each address
rep('''                        hits.append({"address": "%s:%d" % (ip, port), "computer": h.get("computer") or "",''',
    '''                        hits.append({"address": "%s:%d" % (ip, port), "computer": h.get("computer") or "", "name": str(h.get("name") or "")[:40],''')

# the other app's desk and long texts, after the long texts' own functions
rep('''def _big_gc(live):
    """Let go of what the desk no longer names, ten minutes after it was''', '''# ---------------------------------------------------------------------------
# 8.65 (app_sib_865.py): Ingenium and Phaistos, each in the other. The other app's own folder sits beside this one's (Application
# Support on a Mac, APPDATA on Windows); its desk and long texts are read there, on her press, and never written.
# ---------------------------------------------------------------------------
_SIB_OF = {"Ingenium": "Phaistos", "Phaistos": "Ingenium"}  # ING-SIB: the family's two apps, kept as written in Phaistos's launcher


def _sib_name():
    return _SIB_OF.get(APP_NAME, "")


def _sib_dir():
    """the other app's own folder on this computer, or None"""
    n = _sib_name()
    if not n:
        return None
    try:
        home = pathlib.Path.home()
        if sys.platform == "darwin":
            d = home / "Library" / "Application Support" / n
        elif sys.platform.startswith("win"):
            d = pathlib.Path(os.environ.get("APPDATA", str(home))) / n
        else:
            d = home / ".local" / "share" / n.lower()
        return d if d.is_dir() else None
    except Exception:
        return None


def _sib_desk():
    """the other app's own desk: {ok, app, found, sealed, head, chats, messages, when, size, text}"""
    n = _sib_name()
    d = _sib_dir()
    if d is None:
        return {"ok": True, "app": n, "found": False}
    f = d / "desk.json"
    try:
        if not f.is_file():
            return {"ok": True, "app": n, "found": False}
        st = f.stat()
        if st.st_size > 64 * 1024 * 1024:
            return {"ok": False, "app": n, "found": True, "error": "TOOBIG", "size": st.st_size}
        txt = f.read_text(encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "app": n, "found": True, "error": str(e)[:200]}
    sh = _desk_sealed_head(txt) if "_desk_sealed_head" in globals() else None
    c, m = (sh["chats"], sh["messages"]) if sh else _desk_counts(txt)
    return {"ok": True, "app": n, "found": True, "sealed": bool(sh) or txt.startswith('{"ing":"locked"'), "head": sh or {},
            "chats": c, "messages": m, "when": int(st.st_mtime * 1000), "size": len(txt), "text": txt}


def _sib_big_get(bid):
    """one long text of the other app's desk, by the id its conversation names"""
    if not isinstance(bid, str) or not _BIG_ID.match(bid):
        return {"ok": False, "error": "not a long text's name"}
    d = _sib_dir()
    try:
        f = None if d is None else d / "big" / (bid + ".txt")
        if f is not None and f.is_file() and f.stat().st_size <= 64 * 1024 * 1024:
            return {"ok": True, "text": f.read_text(encoding="utf-8")}
    except Exception:
        log_problem("sib_big_get failed", sys.exc_info())
    return {"ok": False, "error": "not kept there"}


def _big_gc(live):
    """Let go of what the desk no longer names, ten minutes after it was''')

open(p, "w", encoding="utf-8").write(s)
print("patched", p)
