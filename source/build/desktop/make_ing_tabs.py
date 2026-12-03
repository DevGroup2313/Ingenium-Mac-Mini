"""Ingenium 8.21 and Phaistos 3.10 · their own web browsers: the tabs (30 November 2026).

Her words: "You also need to stop wasting my time and making me wait for the web browsers for Ingenium and Phaistos. I HAVE BEEN WAITING
SINCE LAST NIGHT FOR THEM! I want them now!", and before: "Clavis parity". Clavis's browser is the family's: each site opens in a web view
of its own inside the app's window, under the page's own tab strip and address bar (Clavis builds 147 to 164, tested on GitHub's Macs and
Windows machines). This writes ing_tabs.py, Clavis's tab host carried whole (its Mac and Windows halves, the sites' logos, night on the
pages, find, print, zoom, clearing the sites' data, the side keys over a page), for any app of the family: setup() gives it the app's name,
its address, its log, its data folder and its way of opening a link in the computer's browser.

    python3 -I make_ing_tabs.py <Clavis's "Mac project/clavis_app.py"> <out ing_tabs.py>
"""
import ast, re, sys

CORE = ["_tab_note", "tab_file_ok", "tab_url_ok", "dark_js", "_public_ip", "_sniff_image", "_icon_safe", "_png_of", "_dib_png", "_ico_png", "_icon_bytes",
        "_svg_held", "fetch_icon", "_tab_pusher", "tab_push", "TabHost", "_mac_classes", "_mac_host_of_page", "_mac_clear_page", "_mac_store",
        "_mac_who", "_mac_alert", "_mac_host_of", "_mac_key_cmd", "_MacTabs", "_tab_error_page", "_WinTabs", "_ssl_contexts", "_cert_refused",
        "_mac_rules", "_tracker_rules", "_private_store"]
CONST = ["DARK_JS", "FIND_JS", "ICON_CACHE", "ICON_JS", "ICON_MAX", "LOOKSIG_JS", "LOOK_JS", "NOBAR_JS", "_LINKS_JS", "TAB_KEYS_FROM_PAGE",
         "TAB_KEYS_JS", "TAB_MAX_URL", "_MAC", "_TAB_PUSH", "_TAB_STATE", "_SSL_CONTEXTS",
         "TRACKER_DOMAINS", "TRACKER_HOSTS", "TRACKERS_V",
         # Clavis 173: tab_url_ok asks tab_file_ok about a file: address (a page saved on the computer, handed to Clavis as the default
         # browser); no file is ever handed to these apps, so _TAB_FILES stays empty and every file: address is refused, as before
         "_TAB_FILES", "TAB_FILE_EXT"]
# the names inside the code, made neutral (each app's binary names no other app)
RENAME = [("ClavisTabFrame", "TabsFrame"), ("ClavisTabDelegate", "TabsDelegate"), ("ClavisDownload", "TabsDownload"),
          ("__clavisNobar", "__appNobar"), ("__clavisKeys", "__appKeys"), ("__clavis_nobar", "__app_nobar"), ("__clavis_dark", "__app_dark"),
          ("data-clavis-keep", "data-app-keep"), ('"clavis-key:"', '"apptab-key:"'), ("clavis-key:", "apptab-key:"),
          ('name="clavis-tabs"', 'name="app-tabs"'), ('name="clavis-icon"', 'name="app-icon"'), ('name="clavis-look"', 'name="app-look"'),
          ('name="clavis-look-ask"', 'name="app-look-ask"'), ('name="clavis-icon-ask"', 'name="app-icon-ask"'),
          ('opts.ProfileName = "ClavisWeb"', 'opts.ProfileName = APP_NAME + "Web"'),
          ('"Mozilla/5.0 (Clavis)"', '"Mozilla/5.0 (" + APP_NAME + ")"'),
          ('"<!doctype html><meta charset=utf-8><title>Clavis</title>', '"<!doctype html><meta charset=utf-8><title>" + APP_NAME + "</title>'),
          ('"ClavisPrivate"', 'APP_NAME + "Private"'),
          ('"window.LV&&LV.tabs&&LV.tabs.native(%s);void 0"', '"window.AppTabs&&AppTabs.native(%s);void 0"'),
          ("            if _mac_clear_page(page.__class__):", "            if CLEAR_PAGE and _mac_clear_page(page.__class__):")]
HEAD = '''"""ING_TABS · the browser's tabs, for any app of the family (written by make_ing_tabs.py from the family's own tab host; do not edit by hand).
Each site opens in a web view of its own inside the app's window, under the page's tab strip and address bar. setup() first."""
import json as _json
import os
import queue as _queue
import re
import sys
import threading as _threading
import time

APP_PORT = 0
WINDOW_TITLE = "App"
APP_NAME = "App"
_HOOKS = {"log": None, "data": None, "open": None}
# 8.23: on a Mac the sites' views lie over the app's page, as on Windows, and the page rests them under a still picture beneath its sheets.
# The app's page clear over them (Clavis's floating page) left them unseen under the apps' own grounds at first.
# Then clear again. Her words (2 December 2026): "I want the side buttons to actually float on top of the webpages", and
# of the notes: "they still everything going on on the website and disrupts the website from running ... fix the issue at the root". With
# the sites over the page, every note and side key set the site aside under its still picture (the site stopped) or kept a column of its
# own. The page's grounds are now made clear over the site (r428.js: ground(), and rig/t_829_live.js proves no pixel of the page is drawn
# there), so the page floats over the live site as Clavis's does; Windows cuts the app's parts out of the site's window (_WinTabs.cut).
CLEAR_PAGE = True


def setup(name, port, log=None, data_dir=None, open_url=None):
    """the app's name (as the tabs' pages and messages say it), its own address (never opened in a tab), its log, its data folder and
    its way of opening a link in the computer's browser"""
    global APP_PORT, WINDOW_TITLE, APP_NAME
    APP_NAME = WINDOW_TITLE = str(name or "App")
    APP_PORT = int(port or 0)
    _HOOKS.update({"log": log, "data": data_dir, "open": open_url})


def log_problem(tag, exc_info=None):
    f = _HOOKS.get("log")
    if f:
        try:
            f(tag, exc_info)
            return
        except Exception:
            pass
    try:
        sys.stderr.write("tabs: %s\\n" % tag)
    except Exception:
        pass


def storage_dir():
    f = _HOOKS.get("data")
    d = None
    try:
        d = f() if callable(f) else f
    except Exception:
        d = None
    if not d:
        d = os.path.join(os.path.expanduser("~"), "." + APP_NAME.lower())
    try:
        os.makedirs(d, exist_ok=True)
    except Exception:
        pass
    return d


def open_url(url):
    f = _HOOKS.get("open")
    if f:
        try:
            return f(url)
        except Exception:
            log_problem("tabs: a link could not be handed to the computer's browser", sys.exc_info())
    try:
        import webbrowser
        return webbrowser.open(url)
    except Exception:
        return False

'''


def main():
    src_path, out = sys.argv[1], sys.argv[2]
    src = open(src_path, encoding="utf-8").read()
    tree = ast.parse(src)
    lines = src.splitlines(True)
    nodes = []
    for n in tree.body:
        names = []
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            names = [n.name]
        elif isinstance(n, ast.Assign):
            names = [t.id for t in n.targets if isinstance(t, ast.Name)]
        if any(x in CORE or x in CONST for x in names):
            start = n.lineno - 1
            # keep the comments that stand right above a definition
            while start > 0 and lines[start - 1].lstrip().startswith("#"):
                start -= 1
            nodes.append("".join(lines[start:n.end_lineno]))
    body = "\n\n".join(nodes)
    for a, b in RENAME:
        body = body.replace(a, b)
    # what remains of the name: in comments and docstrings "the app"; in a plain string the app's own name, joined in
    import io, tokenize
    _unused, last = [], (1, 0)
    toks = list(tokenize.generate_tokens(io.StringIO(body).readline))
    rows = body.splitlines(True)
    def pos(r, c):
        return sum(len(x) for x in rows[:r - 1]) + c
    pieces, cur = [], 0
    for t in toks:
        if "Clavis" not in t.string or t.type not in (tokenize.COMMENT, tokenize.STRING):
            continue
        a, b = pos(*t.start), pos(*t.end)
        txt = t.string
        if t.type == tokenize.COMMENT or txt.lstrip("rRbBuU")[:3] in ('"""', "'''"):
            new_t = re.sub(r"Clavis(['’]s)?", lambda m: "the app's" if m.group(1) else "the app", txt)
        else:
            q = txt.lstrip("rRuU")[0]
            new_t = txt.replace("Clavis", q + " + APP_NAME + " + q)
        pieces.append((a, b, new_t))
    for a, b, t in reversed(pieces):
        body = body[:a] + t + body[b:]
    text = HEAD + "\n" + body + "\n"
    compile(text, out, "exec")
    open(out, "w", encoding="utf-8").write(text)
    print("ing_tabs.py: %d definitions, %d lines" % (len(nodes), text.count("\n")))


if __name__ == "__main__":
    main()
