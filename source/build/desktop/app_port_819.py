"""Ingenium 8.19: the app's address is known by the name of the app that answers there (patch for ingenium_app.py, Mac and Windows;
applied after app_links_819.py).

Found while Phaistos would not open (29 November 2026). Ingenium keeps her work at 127.0.0.1:17953 and, when that address is taken,
asked whatever answered there for the word "Ingenium": a copy of Ingenium answering meant this copy ends rather than open on an empty
store (6.55, app_port_655.py). Phaistos, made from Ingenium's Gift edition, was served at the same address by its old launcher, and its
page still holds the word in its code; so with Phaistos open, Ingenium took it for itself and ended, and with Ingenium open, Phaistos
had to take another address and could open without its saved work, or not at all. Phaistos now has an address of its own (17973), and
here the answer is read for the page's own name (<meta name="application-name">):

  - this app's own name answering there: as before, it says so and ends;
  - another app of the family answering there (another name): it says which app holds the address and how to quit it, and ends,
    rather than open on an empty store;
  - nothing answering, or something that is not one of the family: it opens on the next address, as before.

    python3 build/desktop/app_port_819.py <repo>/ingenium_app.py"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_port_819" in s:
    print("already patched", p)
    sys.exit(0)

rep('''def _ingenium_holds_port(port):
    """True when an Ingenium answers at 127.0.0.1:port (its page, or its guard's refusal, both name it). Anything else, or no
    answer within a second and a half, is False."""
    try:
        import http.client
        c = http.client.HTTPConnection("127.0.0.1", port, timeout=1.5)
        c.request("GET", "/", headers={"Host": "127.0.0.1:%d" % port})
        r = c.getresponse()
        body = r.read(200000)
        c.close()
        return b"Ingenium" in body or b"INGENIUM" in body
    except Exception:
        return False
''', '''def _port_819_holder(port):
    """8.19 (app_port_819.py): the name of the app whose page answers at 127.0.0.1:port, read from its own
    <meta name="application-name">, or "" when nothing of the family answers there within a second and a half. The page is asked for
    by its own file name first (each of the family serves its page by its name), then the address's root."""
    import http.client
    page = "ingenium.html"
    try:
        page = os.path.basename(find_app_html() or "") or page
    except Exception:
        pass
    for path in ("/" + page, "/"):
        try:
            c = http.client.HTTPConnection("127.0.0.1", port, timeout=1.5)
            c.request("GET", path, headers={"Host": "127.0.0.1:%d" % port})
            r = c.getresponse()
            body = r.read(400000)
            c.close()
        except Exception:
            return ""
        m = re.search(rb'<meta name="application-name" content="([^"<>]{1,60})">', body)
        if m:
            try:
                return m.group(1).decode("utf-8", "replace").strip()
            except Exception:
                return ""
    return ""


def _ingenium_holds_port(port):
    """True when this very app (its own name, from app.json) answers at 127.0.0.1:port. 8.19: read from the page's own name, never
    from a word inside it (Phaistos's page, made from Ingenium's, holds the word "Ingenium" in its code)."""
    return _port_819_holder(port) == APP_NAME
''')
rep('''    if port != 17953 or not _ingenium_holds_port(port):
        return
''', '''    if port != 17953:
        return
    who = _port_819_holder(port)
    if who and who != APP_NAME:
        # 8.19 (app_port_819.py): another app of the family holds this app's address
        log_problem("start: %s holds 127.0.0.1:17953 (her work's address); this copy ends rather than open empty" % who)
        tell_user(
            "%s is open and is using %s's address on this computer.\\n\\n"
            "Your models, conversations and settings stay with %s at that address, so %s would open without them. "
            "Quit %s (in its menu bar, %s, then Quit %s; or right-click its icon in the Dock and choose Quit), then open %s again."
            % (who, APP_NAME, APP_NAME, APP_NAME, who, who, who, APP_NAME))
        os._exit(0)
    if who != APP_NAME:
        return
''')
open(p, "w", encoding="utf-8").write(s)
print("patched", p)
