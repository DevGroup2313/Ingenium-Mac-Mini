"""Ingenium 8.50 (Phaistos 3.44): a sealed desk among the earlier desks on this computer is told as one (the page's side is in
build_page.py, R850, and modules/r197.js).

Her words (14 December 2026): "a sign-in/sign-out that entirely locks me out of my own is absolutely UNACCEPTABLE."

Until 8.49 a sealed desk (the lock on) was listed among "Earlier desks on this computer" as "0 conversations, 0 messages" with no
titles, since its body is sealed: a desk kept from an earlier sign-in could not be recognised there. Its clear header holds its counts
and the sign-in it is sealed with (that sign-in's record opens nothing without its password, its ten words or its key file), so the
list now reads them and marks the desk as sealed; the page says which sign-in opens it.

  _desk_sealed_head(txt)   {chats, messages, lockMade, lockUser} from a sealed desk's header, or None for a plain desk
  _desk_sealed_mark(e, sh) the list's entry, marked sealed (with the header's counts) when sh is given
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


if "_desk_sealed_head" in s:
    print("already patched", p)
    sys.exit(0)

rep('''def _desk_list():
    """Earlier desks on this computer: the kept copies and the web view's earlier stores, newest first."""''',
    '''def _desk_sealed_head(txt):
    """8.50 (app_desk_850.py): a sealed desk's clear header (its counts, and the sign-in it is sealed with), read without its sealed
    body. Until 8.49 a sealed desk was listed as "0 conversations, 0 messages" with no titles, so a desk sealed under an earlier
    sign-in could not be recognised among the earlier desks. The record in the header opens nothing without its password, its ten
    words or its key file."""
    try:
        if not txt.startswith('{"ing":"locked"'):
            return None
        i = txt.find(',"body":"')
        if i < 0 or i > 262144:
            return None
        h = json.loads(txt[:i] + "}")
        n = h.get("n") if isinstance(h.get("n"), dict) else {}
        lk = h.get("lock") if isinstance(h.get("lock"), dict) else {}
        return {"chats": int(n.get("chats") or 0), "messages": int(n.get("messages") or 0),
                "lockMade": int(lk.get("made") or 0), "lockUser": str(lk.get("user") or "")[:60]}
    except Exception:
        return None


def _desk_sealed_mark(e, sh):
    if sh:
        e.update({"chats": sh["chats"], "messages": sh["messages"], "sealed": True, "lockMade": sh["lockMade"], "lockUser": sh["lockUser"]})
    return e


def _desk_list():
    """Earlier desks on this computer: the kept copies and the web view's earlier stores, newest first."""''')
rep('''                txt = f.read_text(encoding="utf-8")
                c, m = _desk_counts(txt)
                out.append({"id": "b:" + f.name, "kind": "kept", "reason": f.name.split("-", 3)[-1][:-5],
                            "when": _desk_when(txt, int(f.stat().st_mtime * 1000)), "size": len(txt),
                            "chats": c, "messages": m, "titles": _desk_titles(txt)})''',
    '''                txt = f.read_text(encoding="utf-8")
                c, m = _desk_counts(txt)
                sh = _desk_sealed_head(txt)
                out.append(_desk_sealed_mark({"id": "b:" + f.name, "kind": "kept", "reason": f.name.split("-", 3)[-1][:-5],
                                              "when": _desk_when(txt, int(f.stat().st_mtime * 1000)), "size": len(txt),
                                              "chats": c, "messages": m, "titles": [] if sh else _desk_titles(txt)}, sh))''')
rep('''        out.append({"id": "w:" + path, "kind": "web view", "reason": "an earlier address", "when": _desk_when(txt, mt),
                    "size": len(txt), "chats": c, "messages": m, "titles": _desk_titles(txt)})''',
    '''        sh = _desk_sealed_head(txt)
        out.append(_desk_sealed_mark({"id": "w:" + path, "kind": "web view", "reason": "an earlier address", "when": _desk_when(txt, mt),
                                      "size": len(txt), "chats": c, "messages": m, "titles": [] if sh else _desk_titles(txt)}, sh))''')
open(p, "w", encoding="utf-8").write(s)
print("patched", p)
