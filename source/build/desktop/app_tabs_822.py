"""Ingenium 8.22 and Phaistos 3.12 · their own web browsers: the app's half (patch for ingenium_app.py, Mac and Windows).

Her words (30 November 2026): "You also need to stop wasting my time and making me wait for the web browsers for Ingenium and Phaistos.
I HAVE BEEN WAITING SINCE LAST NIGHT FOR THEM! I want them now!", and of what they must be: "Clavis parity", a private window, no
trackers, encryption. Each site opens in a web view of its own inside the app's window, under the page's own tab strip and address bar,
as Clavis's sites do: the family's tab host (ing_tabs.py, written by make_ing_tabs.py from Clavis's own, tested there on GitHub's Macs and
Windows machines), shipped beside the app. The page asks through the tabs_* calls below; the host answers it through
window.AppTabs.native. A private tab keeps nothing (the Mac's store in memory only, Windows's InPrivate); the trackers' list is laid on
every tab; every site is reached over its own certificate, checked.

The host is made the first time the page asks (never at the start, so nothing of it can keep the app from opening), for the app's main
window; it is the same for each of the app's API objects (the main window's and the windows of its own apps).

    python3 build/desktop/app_tabs_822.py <repo>/ingenium_app.py       (also lays ing_tabs.py beside it)"""
import os
import shutil
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
HERE = os.path.dirname(os.path.abspath(__file__))


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


# the tab host beside the app, at every run (a later release may carry a newer one)
shutil.copy2(os.path.join(HERE, "ing_tabs.py"), os.path.join(os.path.dirname(os.path.abspath(p)), "ing_tabs.py"))

if "_tabs_822" in s:
    print("already patched", p, "(ing_tabs.py laid again)")
    sys.exit(0)

rep('''    _LITE_APPS = {"tabula": "Tabula", "abacus": "Abacus", "slides": "Imago", "scriba": "Scriba", "fontes": "Fontes"}
''', '''    _LITE_APPS = {"tabula": "Tabula", "abacus": "Abacus", "slides": "Imago", "scriba": "Scriba", "fontes": "Fontes"}

    # ---- 8.22 (app_tabs_822.py): the browser's tabs, each site in a web view of its own inside the main window (ing_tabs.py)
    _tabs_822 = None

    def _tabs(self):
        if _LiteWindows._tabs_822 is None:
            import ing_tabs
            import webview
            ing_tabs.setup(APP_NAME, int(_PAGE.get("port") or 0), log=log_problem, data_dir=storage_dir(), open_url=_open_url)
            _LiteWindows._tabs_822 = ing_tabs.TabHost(webview.windows[0], 1)
        return _LiteWindows._tabs_822

    def tabs_hello(self):
        try:
            return self._tabs().hello()
        except Exception:
            log_problem("tabs: the browser could not start; links open in the computer's browser", sys.exc_info())
            return {"ok": False}

    def tabs_open(self, url, active=True, private=False):
        return self._tabs().open(str(url or ""), bool(active), True if private else None)

    def tabs_close(self, tid, next_active=0):
        return self._tabs().close(int(tid or 0), int(next_active or 0))

    def tabs_show(self, tid):
        return self._tabs().show(int(tid or 0))

    def tabs_go(self, tid, what):
        return self._tabs().go(int(tid or 0), str(what or ""))

    def tabs_load(self, tid, url):
        return self._tabs().load(int(tid or 0), str(url or ""))

    def tabs_layout(self, rect):
        return self._tabs().layout(rect if isinstance(rect, dict) else {})

    def tabs_lower(self, on):
        return self._tabs().lower(bool(on))

    def tabs_theme(self, o):
        return self._tabs().set_theme(o if isinstance(o, dict) else {})

    def tabs_clear(self, o):
        return self._tabs().clear(o if isinstance(o, dict) else {})

    def tabs_find(self, tid, text="", back=False):
        return self._tabs().find(tid, text, back)

    def tabs_print(self, tid):
        return self._tabs().print_page(tid)

    def tabs_zoom(self, tid, how):
        return self._tabs().zoom_page(tid, str(how or ""))

    def tabs_solid(self, o):
        return self._tabs().set_solid(o if isinstance(o, dict) else {})
''')
open(p, "w", encoding="utf-8").write(s)
print("patched", p)
