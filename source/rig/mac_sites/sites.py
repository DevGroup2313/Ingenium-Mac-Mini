"""The browser's sites on a Mac (29 December 2026): how long each site takes to open in the browser's tabs, and why some do not open.

Her list (29 December 2026): "Browsers in Ingenium and Phaistos: find why they are slow and sometimes fail to open sites, and fix it".
Ingenium and Phaistos open each site in a web view of its own (source/build/desktop/ing_tabs.py, the same file in both apps). This
opens a list of well-known sites, one after another, the way the browser opens them, and writes for each one, in words only:

- when WebKit started it, committed it and finished it (seconds after the tab was asked for), or how it failed (WebKit's own error:
  its domain, its code and its words, and the address that failed);
- how late the app's main thread answered while the site loaded (every 0.1 s a small job is put on it; its lateness is measured);
- how smoothly the page then scrolls (frames drawn in 2.5 seconds of scrolling, and the longest wait between two frames);
- in the app's own page (real), how much time the page spent hearing what the tabs did (AppTabs.native) and how late its own clock ran.

    python sites.py bare <out>                     a plain WKWebView, as Safari's engine opens a site (the comparison)
    python sites.py host <out>                     the browser's own tab host, by Day (pages as the app's care leaves them)
    python sites.py night <out>                    the same by Night: light pages darkened by the app's care (DARK_JS)
    python sites.py nightsite <out>                by Night, each site as it offers itself (Display: "As each site offers")
    python sites.py real <out> <ingenium.html>     the app's own page, each site opened as she opens one (IngBrowser.open)

Nothing is photographed or kept but the words of the report. The sites are public front pages; nothing is signed in to."""
import functools
import http.server
import json
import os
import shutil
import statistics
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "source", "build", "desktop"))

import webview  # noqa: E402
import ing_tabs  # noqa: E402

MODE = sys.argv[1] if len(sys.argv) > 1 else "host"
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "out")
PAGE = sys.argv[3] if len(sys.argv) > 3 else None
os.makedirs(OUT, exist_ok=True)
REPORT = open(os.path.join(OUT, "sites_%s.txt" % MODE), "w", encoding="utf-8")
T0 = time.time()

SITES = [
    "https://www.google.com/", "https://www.youtube.com/", "https://en.wikipedia.org/wiki/Babylon", "https://www.bbc.co.uk/news",
    "https://www.theguardian.com/international", "https://www.nytimes.com/", "https://www.amazon.co.uk/", "https://www.reddit.com/",
    "https://github.com/", "https://www.apple.com/", "https://www.microsoft.com/", "https://edition.cnn.com/", "https://www.linkedin.com/",
    "https://www.instagram.com/", "https://www.facebook.com/", "https://x.com/", "https://www.netflix.com/", "https://duckduckgo.com/",
    "https://www.booking.com/", "https://www.ebay.co.uk/", "https://open.spotify.com/", "https://www.cam.ac.uk/",
    "https://www.lemonde.fr/", "https://www.britannica.com/", "https://stackoverflow.com/questions",
]
if os.environ.get("SITES_FEW"):
    SITES = SITES[: int(os.environ["SITES_FEW"])]
WAIT = float(os.environ.get("SITES_WAIT", "40"))


def say(s):
    line = "[%7.1f] %s" % (time.time() - T0, s)
    REPORT.write(line + "\n")
    REPORT.flush()
    print(line, flush=True)


# ---- the page the window holds: the app's own (real), or a small one of the probe's
SITE_DIR = os.path.join(OUT, "site")
os.makedirs(SITE_DIR, exist_ok=True)
if MODE == "real":
    shutil.copyfile(PAGE, os.path.join(SITE_DIR, "page.html"))
else:
    with open(os.path.join(SITE_DIR, "page.html"), "w", encoding="utf-8") as f:
        f.write("<!doctype html><meta charset=utf-8><title>probe</title><body style='margin:0;background:#fbfaf5;font:14px -apple-system'>"
                "<div style='height:96px;display:flex;align-items:center;padding:0 16px'>The sites probe</div></body>")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=SITE_DIR))
PORT = SERVER.server_address[1]
threading.Thread(target=SERVER.serve_forever, daemon=True).start()

# ---- what WebKit says of each tab, with the time it says it
OPENED = {}      # tab id (or "bare-N") -> time it was asked for
EVENTS = {}      # tab id -> [(seconds after the ask, kind, words)]
LOCK = threading.Lock()


def note(tid, kind, wv=None, err=None):
    t = time.time()
    words = ""
    try:
        if err is not None:
            info = err.userInfo() or {}
            failing = info.get("NSErrorFailingURLStringKey") or info.get("NSErrorFailingURLKey") or ""
            words = "%s %d: %s%s" % (str(err.domain()), int(err.code()), str(err.localizedDescription() or "")[:160],
                                      (" (at %s)" % str(failing)[:120]) if failing else "")
        elif wv is not None:
            u = wv.URL()
            words = str(u.absoluteString())[:140] if u is not None else ""
    except Exception as e:  # noqa: BLE001
        words = "unreadable (%r)" % e
    with LOCK:
        EVENTS.setdefault(tid, []).append((t - OPENED.get(tid, t), kind, words))


def install_tab_delegate():
    """the tab host's own delegate, with every navigation it is told of noted first (a subclass: the host's behaviour is unchanged)"""
    import objc
    C = ing_tabs._mac_classes()
    Base = C["Delegate"]

    class ProbeTabsDelegate(Base):
        def webView_didStartProvisionalNavigation_(self, wv, nav):
            note(self.tid, "start", wv)
            objc.super(ProbeTabsDelegate, self).webView_didStartProvisionalNavigation_(wv, nav)

        def webView_didReceiveServerRedirectForProvisionalNavigation_(self, wv, nav):
            note(self.tid, "redirect", wv)

        def webView_didCommitNavigation_(self, wv, nav):
            note(self.tid, "commit", wv)
            objc.super(ProbeTabsDelegate, self).webView_didCommitNavigation_(wv, nav)

        def webView_didFinishNavigation_(self, wv, nav):
            note(self.tid, "finish", wv)
            objc.super(ProbeTabsDelegate, self).webView_didFinishNavigation_(wv, nav)

        def webView_didFailNavigation_withError_(self, wv, nav, error):
            note(self.tid, "fail", wv, error)
            objc.super(ProbeTabsDelegate, self).webView_didFailNavigation_withError_(wv, nav, error)

        def webView_didFailProvisionalNavigation_withError_(self, wv, nav, error):
            note(self.tid, "failprov", wv, error)
            objc.super(ProbeTabsDelegate, self).webView_didFailProvisionalNavigation_withError_(wv, nav, error)

        def webViewWebContentProcessDidTerminate_(self, wv):
            note(self.tid, "crash", wv)
            objc.super(ProbeTabsDelegate, self).webViewWebContentProcessDidTerminate_(wv)

    C["Delegate"] = ProbeTabsDelegate


# ---- the app's calls for its tabs, as ingenium_app.py makes them (real mode: the page asks; the other modes ask them directly)
HOST = {"h": None}
PUSHES = {"n": 0}


class Api:
    def _tabs(self):
        if HOST["h"] is None:
            ing_tabs.setup("Ingenium", PORT, log=lambda tag, exc=None: say("tab host's note: %s" % tag),
                           data_dir=os.path.join(OUT, "data"), open_url=lambda u: say("open outside: %s" % u))
            HOST["h"] = ing_tabs.TabHost(webview.windows[0], 1)
        return HOST["h"]

    def tabs_hello(self):
        t = time.time()
        r = self._tabs().hello()
        say("tabs_hello answered in %.2f s: ok=%s features=%s" % (time.time() - t, r.get("ok"), json.dumps(r.get("features"))))
        return r

    def tabs_open(self, url, active=True, private=False):
        t = time.time()
        tid = self._tabs().open(str(url or ""), bool(active), True if private else None)
        if tid:
            OPENED.setdefault(tid, t)
        return tid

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

    def tabs_icon(self, *a, **k):
        return None


def count_pushes():
    real = ing_tabs.tab_push

    def counted(window, ev):
        PUSHES["n"] += 1
        return real(window, ev)
    ing_tabs.tab_push = counted


# ---- the main thread's lateness: every 0.1 s a small job is put on it, and how late it runs is noted
LAG = []   # (time, seconds late)


def lag_watch():
    from PyObjCTools import AppHelper
    while True:
        asked = time.time()
        done = threading.Event()

        def ran(asked=asked, done=done):
            LAG.append((asked, time.time() - asked))
            done.set()
        AppHelper.callAfter(ran)
        done.wait(10)
        time.sleep(0.1)


def lag_between(a, b):
    xs = [d for t, d in LAG if a <= t <= b]
    if not xs:
        return "no samples"
    xs.sort()
    p95 = xs[min(len(xs) - 1, int(len(xs) * 0.95))]
    return "late by %.0f ms at most, %.0f ms at the 95th part, %.0f ms on average (%d samples)" % (
        1000 * xs[-1], 1000 * p95, 1000 * statistics.mean(xs), len(xs))


def on_main(fn, wait=10.0):
    from PyObjCTools import AppHelper
    done, out = threading.Event(), {}

    def run():
        try:
            out["v"] = fn()
        except Exception as e:  # noqa: BLE001
            out["e"] = repr(e)
        finally:
            done.set()
    AppHelper.callAfter(run)
    done.wait(wait)
    if "e" in out:
        say("on the main thread: %s" % out["e"])
    return out.get("v")


def js(code, default=None):
    try:
        return webview.windows[0].evaluate_js(code)
    except Exception as e:  # noqa: BLE001
        say("script failed: %r" % e)
        return default


def until(code, secs, step=0.5):
    t = time.time()
    while time.time() - t < secs:
        if js(code) is True:
            return True
        time.sleep(step)
    return False


SCROLL_JS = r"""(function(){try{window.__scr=null;var n=0,max=0,last=performance.now(),t0=last,y=0,se=document.scrollingElement||document.documentElement;
function f(t){n++;var g=t-last;if(n>1&&g>max)max=g;last=t;y+=24;se.scrollTop=y;if(t-t0<2500)requestAnimationFrame(f);
else window.__scr=JSON.stringify({frames:n,longest:Math.round(max),height:se.scrollHeight,nodes:document.getElementsByTagName('*').length,
dark:!!document.getElementById('__app_dark')&&document.getElementById('__app_dark').getAttribute('data-on')});}
requestAnimationFrame(f);return "started";}catch(e){return "error "+e;}})()"""


def eval_in(wv, code, wait=5.0):
    """a script in a tab's page, its answer waited for (on the main thread, as WebKit asks)"""
    box = {}
    ev = threading.Event()

    def done(value, error):
        box["v"] = value
        box["e"] = error
        ev.set()

    def run():
        wv.evaluateJavaScript_completionHandler_(code, done)
    on_main(run)
    ev.wait(wait)
    if box.get("e") is not None:
        try:
            return "error: %s" % str(box["e"].localizedDescription())[:120]
        except Exception:
            return "error"
    return box.get("v")


def scroll_test(wv):
    r = eval_in(wv, SCROLL_JS)
    if r != "started":
        return "the scroll test did not start (%s)" % r
    time.sleep(3.2)
    v = eval_in(wv, "window.__scr")
    try:
        o = json.loads(str(v))
        return "%d frames in 2.5 s scrolling, the longest wait %d ms; page %d px tall, %d elements; darkened by the app: %s" % (
            o["frames"], o["longest"], o["height"], o["nodes"], o["dark"] or "no")
    except Exception:
        return "the scroll test gave no answer (%r)" % (v,)


def summary(tid, url, t_ask):
    evs = EVENTS.get(tid, [])
    first = {}
    for dt, kind, words in evs:
        first.setdefault(kind, (dt, words))
    parts = []
    for k in ("start", "redirect", "commit", "finish"):
        if k in first:
            parts.append("%s %.2f s" % (k, first[k][0]))
    fails = [(dt, k, w) for dt, k, w in evs if k in ("fail", "failprov", "crash")]
    end = first.get("finish", (None,))[0]
    out = "%s: %s" % (url, ", ".join(parts) or "no navigation at all")
    if fails:
        out += "\n      failures: " + " | ".join("%s at %.2f s: %s" % (k, dt, w) for dt, k, w in fails[:4])
    if end is None and not fails:
        out += "\n      not finished after %d s" % WAIT
    redirects = [w for dt, k, w in evs if k == "redirect"]
    if redirects:
        out += "\n      redirected to: " + " > ".join(r[:80] for r in redirects[:4])
    return out, end


def wait_end(tid):
    t = time.time()
    while time.time() - t < WAIT:
        kinds = {k for dt, k, w in EVENTS.get(tid, [])}
        if "finish" in kinds or "failprov" in kinds or "fail" in kinds:
            return True
        time.sleep(0.2)
    return False


# ---- a plain WKWebView of the probe's own (bare): Safari's engine with nothing of the app's laid on it
BARE = {"wv": None, "d": None}


def bare_view():
    import AppKit
    import WebKit
    import objc
    from webview.platforms.cocoa import BrowserView

    class BareDelegate(AppKit.NSObject):
        def webView_didStartProvisionalNavigation_(self, wv, nav):
            note(BARE["tid"], "start", wv)

        def webView_didReceiveServerRedirectForProvisionalNavigation_(self, wv, nav):
            note(BARE["tid"], "redirect", wv)

        def webView_didCommitNavigation_(self, wv, nav):
            note(BARE["tid"], "commit", wv)

        def webView_didFinishNavigation_(self, wv, nav):
            note(BARE["tid"], "finish", wv)

        def webView_didFailNavigation_withError_(self, wv, nav, error):
            note(BARE["tid"], "fail", wv, error)

        def webView_didFailProvisionalNavigation_withError_(self, wv, nav, error):
            note(BARE["tid"], "failprov", wv, error)

        def webViewWebContentProcessDidTerminate_(self, wv):
            note(BARE["tid"], "crash", wv)

    def make():
        inst = BrowserView.instances.get(webview.windows[0].uid)
        content = inst.window.contentView()
        b = content.bounds()
        cfg = WebKit.WKWebViewConfiguration.alloc().init()
        wv = WebKit.WKWebView.alloc().initWithFrame_configuration_(AppKit.NSMakeRect(0, 0, b.size.width, b.size.height - 96), cfg)
        d = BareDelegate.alloc().init()
        wv.setNavigationDelegate_(d)
        content.addSubview_(wv)
        BARE["wv"], BARE["d"] = wv, d
        return True
    BARE["tid"] = "bare-0"
    return on_main(make)


def run_bare():
    import Foundation
    bare_view()
    wv = BARE["wv"]
    if wv is None:
        say("the plain web view could not be made")
        return
    for i, url in enumerate(SITES):
        tid = "bare-%d" % i
        BARE["tid"] = tid
        t = time.time()
        OPENED[tid] = t
        on_main(lambda u=url: wv.loadRequest_(Foundation.NSURLRequest.requestWithURL_(Foundation.NSURL.URLWithString_(u))))
        wait_end(tid)
        line, end = summary(tid, url, t)
        time.sleep(2.0)
        say(line + "\n      main thread while it loaded: " + lag_between(t, time.time()) + "\n      " + scroll_test(wv))


def tab_view(tid):
    h = HOST["h"]
    v = h.views.get(tid) if h is not None else None
    return v[0] if v else None


def run_host():
    api = Api()
    install_tab_delegate()
    count_pushes()
    if not api.tabs_hello().get("ok"):
        say("the tab host did not start")
        return
    api.tabs_layout({"x": 0, "y": 96, "w": 1280, "h": 724, "dpr": 2})
    if MODE == "night":
        api.tabs_theme({"night": True, "pages": "auto"})
    elif MODE == "nightsite":
        api.tabs_theme({"night": True, "pages": "site"})
    else:
        api.tabs_theme({"night": False, "pages": "auto"})
    say("theme: %s" % json.dumps(HOST["h"].theme))
    for url in SITES:
        p0 = PUSHES["n"]
        t = time.time()
        tid = api.tabs_open(url, True)
        if not tid:
            say("%s: the tab host refused to open it" % url)
            continue
        wait_end(tid)
        line, end = summary(tid, url, t)
        time.sleep(2.0)
        wv = tab_view(tid)
        say(line + "\n      main thread while it loaded: " + lag_between(t, time.time()) +
            "\n      what the app's page was told: %d events" % (PUSHES["n"] - p0) +
            "\n      " + (scroll_test(wv) if wv is not None else "no view to scroll"))
        api.tabs_close(tid, 0)
        time.sleep(0.6)


NATIVE_WATCH = r"""(function(){if(window.__natW)return true;var S=window.__nat={n:0,ms:0,max:0},o=window.AppTabs&&AppTabs.native;if(!o)return false;
AppTabs.native=function(e){var t=performance.now();try{return o.apply(this,arguments);}finally{var d=performance.now()-t;S.n++;S.ms+=d;if(d>S.max)S.max=d;}};
var L=window.__lag={max:0,sum:0,n:0},last=performance.now();setInterval(function(){var now=performance.now(),late=now-last-100;last=now;if(late<0)late=0;L.n++;L.sum+=late;if(late>L.max)L.max=late;},100);
window.__natReset=function(){S.n=0;S.ms=0;S.max=0;L.max=0;L.sum=0;L.n=0;};window.__natW=1;return true;})()"""


def run_real():
    if not until("window.__ingReady===true", 900, 1.0):
        say("the app's page did not get ready")
        return
    time.sleep(2)
    js("""(function(){var cb=[].slice.call(document.querySelectorAll('input[type=checkbox]')).find(function(c){return c.offsetParent&&/agree/i.test((c.closest('label')||c.parentNode).innerText||'');});if(cb&&!cb.checked)cb.click();return true;})()""")
    time.sleep(0.4)
    js("""(function(){var k=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.offsetParent&&/^\\s*I agree\\s*$/i.test(x.innerText);});if(k)k.click();return true;})()""")
    time.sleep(3)
    for _ in range(4):
        left = js("""(function(){var s=document.getElementById('secAsk');if(!s||s.hidden||!s.getClientRects().length)return 'none';var ks=[].slice.call(s.querySelectorAll('button'));
          var k=ks.find(function(b){return /not now|later|skip|without|no thanks|continue/i.test(b.textContent);});if(k){k.click();return 'answered';}s.hidden=true;return 'hidden';})()""")
        time.sleep(1.5)
        if left == "none":
            break
    js("""(function(){var o=document.querySelector('.sio-orb[data-p="owner"]');if(o){o.click();return true;}var k=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.textContent.trim()==='Enter'&&x.offsetParent;});if(k)k.click();return true;})()""")
    time.sleep(4)
    js("(function(){try{tourEnd();}catch(e){}try{go('browser');}catch(e){}return true;})()")
    if not until("!!(window.IngBrowser&&window.AppTabs&&IngBrowser.native&&IngBrowser.native())", 60):
        say("the browser's tab host did not answer the page (IngBrowser.native() stays false)")
    time.sleep(3)
    say("the page's browser: native %s, features %s" % (js("!!IngBrowser.native()"), js("JSON.stringify(IngBrowser.features())")))
    if js(NATIVE_WATCH) is not True:
        say("AppTabs.native could not be watched")
    install_tab_delegate()   # the views made from here on are noted (the host made its classes when it started)
    count_pushes()
    for url in SITES:
        js("window.__natReset&&__natReset()")
        p0 = PUSHES["n"]
        before = set(HOST["h"].info) if HOST["h"] else set()
        t = time.time()
        js("IngBrowser.open(%s)" % json.dumps(url))
        tid = 0
        for _ in range(50):
            now = set(HOST["h"].info) - before if HOST["h"] else set()
            if now:
                tid = max(now)
                break
            time.sleep(0.1)
        if not tid:
            say("%s: no tab was made for it (the page did not ask, or the host refused)" % url)
            continue
        OPENED[tid] = t
        wait_end(tid)
        line, end = summary(tid, url, t)
        time.sleep(2.0)
        wv = tab_view(tid)
        say(line + "\n      main thread while it loaded: " + lag_between(t, time.time()) +
            "\n      what the app's page was told: %d events; it spent %s" % (PUSHES["n"] - p0, js(
                "(function(){var S=window.__nat||{},L=window.__lag||{};return Math.round(S.ms||0)+' ms hearing them (the longest '+Math.round(S.max||0)+' ms); its own clock late by '+Math.round(L.max||0)+' ms at most';})()")) +
            "\n      " + (scroll_test(wv) if wv is not None else "no view to scroll"))
        js("(function(){try{IngBrowser.close(%d);}catch(e){}return true;})()" % tid)
        time.sleep(0.8)


def run():
    try:
        import platform
        say("macOS %s, pywebview %s, mode %s, %d sites, %d s each at most" % (
            platform.mac_ver()[0], getattr(webview, "__version__", "?"), MODE, len(SITES), WAIT))
        threading.Thread(target=lag_watch, daemon=True).start()
        if not until("document.readyState==='complete'", 600):
            say("the page did not load")
            return
        time.sleep(1.0)
        if MODE == "bare":
            run_bare()
        elif MODE == "real":
            run_real()
        else:
            run_host()
    except Exception as e:  # noqa: BLE001
        import traceback
        say("the probe stopped: %r\n%s" % (e, traceback.format_exc()))
    finally:
        notes = sorted(ing_tabs._TAB_STATE.get("warned") or [])
        say("the tab host's own notes: %s" % (" | ".join(notes) or "none"))
        REPORT.close()
        try:
            webview.windows[0].destroy()
        except Exception:
            pass


if __name__ == "__main__":
    webview.create_window("Ingenium sites probe", "http://127.0.0.1:%d/page.html" % PORT, js_api=Api(), width=1280, height=820)
    webview.start(run)
