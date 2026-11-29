"""Ingenium 8.19: every link leaves the app again (patch for ingenium_app.py, Mac and Windows; applied after app_quit_models_797.py).

Her words (29 November 2026): "I have tried to open HuggingFace, Ollama and every other provider listed on the "Find models" page on
Ingenium's Mentes page and nothing happened ... Nothing also happens when I click on the "Sign in" buttons or any links inside of
Ingenium."

Why: on a Mac, pywebview 6.2.1 opens a new window only for a link pressed by hand (WKNavigationTypeLinkActivated) and drops, without
a word, a new window asked for by a script. The page's link guard (safe_html.js, 6.7) took every press of a link to another site and
opened it by script, so no link went anywhere. The page now hands the address to the app (open_url) itself (safe_html.js, 8.19); here:

  - open_url takes an http address as well as an https one (a link on a page of the app's own may be either); nothing else is ever
    opened (no file, no javascript:, no address with a space or a quote in it);
  - on a Mac, a new window that the app's own page still asks for by script is opened as a link pressed by hand is, in the computer's
    browser, through open_url: only from the main frame of the app's own address (never from a frame inside it, the same rule as
    6.7's guard of the bridge), only an http(s) address, and never more than one in half a second. On Windows, WebView2 already hands
    such a window to pywebview, which opens it in the browser, so nothing changes there.

    python3 build/desktop/app_links_819.py <repo>/ingenium_app.py"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_links_819" in s:
    print("already patched", p)
    sys.exit(0)

rep('''def _open_url(url):
    """6.9.1: an https address, opened in the computer's own browser (GitHub's sign-in page, a build on GitHub)."""
    import webbrowser
    u = str(url or "").strip()
    bad = any(ch in u for ch in " \\t\\r\\n<>\\"'")
    if bad or not u.lower().startswith("https://") or len(u) < 9:
        return {"ok": False, "error": "only an https address can be opened"}
    try:
        return {"ok": bool(webbrowser.open(u))}
    except Exception as e:
        return {"ok": False, "error": str(e)}
''', '''_links_819 = {"last": 0.0}


def _open_url(url):
    """6.9.1: an https address, opened in the computer's own browser (GitHub's sign-in page, a build on GitHub).
    8.19 (app_links_819.py): every link of the page to another site comes here, so an http address is taken too; nothing else is
    ever opened (no file, no javascript:, no address with a space, a quote or a bracket in it)."""
    import webbrowser
    u = str(url or "").strip()
    bad = any(ch in u for ch in " \\t\\r\\n<>\\"'\\\\") or len(u) > 8192
    low = u.lower()
    if bad or not (low.startswith("https://") or low.startswith("http://")) or len(u) < 10:
        return {"ok": False, "error": "only an http or https address can be opened"}
    try:
        if webbrowser.open(u):
            return {"ok": True}
    except Exception as e:
        log_problem("open_url: the browser", sys.exc_info())
        if sys.platform != "darwin":
            return {"ok": False, "error": str(e)}
    if sys.platform == "darwin":
        # 8.19: the Mac's own way of opening an address, should the browser module find no browser in a frozen app
        try:
            from AppKit import NSWorkspace
            from Foundation import NSURL
            nu = NSURL.URLWithString_(u)
            if nu is not None and NSWorkspace.sharedWorkspace().openURL_(nu):
                return {"ok": True}
        except Exception:
            log_problem("open_url: the Mac's own way", sys.exc_info())
    return {"ok": False, "error": "no browser opened it"}


def _guard_new_windows_819():
    """8.19 (app_links_819.py): on a Mac, a new window the app's own page asks for by script (another site's address) opens in the
    computer's browser, as a link pressed by hand does; pywebview 6.2.1 drops it without a word. Only from the main frame of the app's
    own address, only an http(s) address, never more than one in half a second."""
    if sys.platform != "darwin":
        return
    try:
        import objc
        import WebKit
        from webview.platforms import cocoa as _pc
        base = _pc.BrowserView.BrowserDelegate
        if getattr(base, "_ing_links_819", False):
            return
        pressed = getattr(WebKit, "WKNavigationTypeLinkActivated", 0)

        class IngeniumLinksBrowserDelegate(base):
            def webView_createWebViewWithConfiguration_forNavigationAction_windowFeatures_(self, webview, config, action, features):
                try:
                    if action.navigationType() != pressed:
                        u = str(action.request().URL().absoluteString() or "")
                        frame = action.sourceFrame()
                        main = frame is not None and bool(frame.isMainFrame())
                        host = ""
                        try:
                            org = frame.securityOrigin() if frame is not None else None
                            host = str(org.host() or "") if org is not None else ""
                        except Exception:
                            host = ""
                        now = time.time()
                        if (main and host in ("127.0.0.1", "localhost") and u.lower().startswith(("http://", "https://"))
                                and now - _links_819["last"] > 0.5):
                            _links_819["last"] = now
                            _open_url(u)
                        return None
                except Exception:
                    log_problem("a new window asked for by the page", sys.exc_info())
                    return None
                return objc.super(IngeniumLinksBrowserDelegate, self).webView_createWebViewWithConfiguration_forNavigationAction_windowFeatures_(
                    webview, config, action, features)

        IngeniumLinksBrowserDelegate._ing_links_819 = True
        _pc.BrowserView.BrowserDelegate = IngeniumLinksBrowserDelegate
    except Exception:
        log_problem("the page's new windows could not be given to the browser", sys.exc_info())
''')
rep('''            _guard_bridge_frames()  # 6.7 (app_frames_67.py)
''', '''            _guard_bridge_frames()  # 6.7 (app_frames_67.py)
            _guard_new_windows_819()  # 8.19 (app_links_819.py)
''')
if "\nimport time" not in s and "\n    import time" not in s and "import time\n" not in s:
    sys.exit("%s: the time module is not imported" % p)
open(p, "w", encoding="utf-8").write(s)
print("patched", p)
