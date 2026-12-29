"""The sites probe, second round (29 December 2026): the browser's tabs on a Mac and on Windows, under the conditions the first round left out.

The first round (sites.py, GitHub's Intel Mac, macOS 15.8.3) opened 25 front pages one at a time: every one opened, by Day and by Night,
in the tab host and in the app's own page, about as fast as a plain WKWebView. So this round looks where the trouble may be instead:

    python sites2.py host <out>    the 25 front pages, one at a time (on Windows: the first look at WebView2's tabs)
    python sites2.py many <out>    twelve sites asked for at once, in the background, as "Reopen them" does; then each shown in turn
    python sites2.py edge <out>    awkward addresses: a site with no https, broken certificates, a PDF, a name in another script, a
                                   long redirect, a slow server, sign-in pages and web apps that test the browser they are in

For each it writes, in words only: when the page started, committed and finished, or how it failed (the engine's own error), the page's
title and the first words it shows (so a page that says the browser is not supported is seen), and how late the app's window thread ran.
Nothing is photographed or kept but the report. Nothing is signed in to."""
import functools
import http.server
import json
import os
import statistics
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "source", "build", "desktop"))

import webview  # noqa: E402
import ing_tabs  # noqa: E402

MAC = sys.platform == "darwin"
try:   # Windows's console speaks cp1252: a page's title in another script must not stop the probe (it did, on 例え.jp)
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
MODE = sys.argv[1] if len(sys.argv) > 1 else "host"
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "out")
os.makedirs(OUT, exist_ok=True)
REPORT = open(os.path.join(OUT, "sites2_%s_%s.txt" % ("mac" if MAC else "win", MODE)), "w", encoding="utf-8")
T0 = time.time()
WAIT = float(os.environ.get("SITES_WAIT", "40"))

FRONT = [
    "https://www.google.com/", "https://www.youtube.com/", "https://en.wikipedia.org/wiki/Babylon", "https://www.bbc.co.uk/news",
    "https://www.theguardian.com/international", "https://www.nytimes.com/", "https://www.amazon.co.uk/", "https://www.reddit.com/",
    "https://github.com/", "https://www.apple.com/", "https://www.microsoft.com/", "https://edition.cnn.com/", "https://www.linkedin.com/",
    "https://www.instagram.com/", "https://www.facebook.com/", "https://x.com/", "https://www.netflix.com/", "https://duckduckgo.com/",
    "https://www.booking.com/", "https://www.ebay.co.uk/", "https://open.spotify.com/", "https://www.cam.ac.uk/",
    "https://www.lemonde.fr/", "https://www.britannica.com/", "https://stackoverflow.com/questions",
]
EDGE = [
    "http://neverssl.com/", "https://neverssl.com/", "https://expired.badssl.com/", "https://self-signed.badssl.com/",
    "https://wrong.host.badssl.com/", "https://untrusted-root.badssl.com/",
    "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf", "https://ja.wikipedia.org/wiki/バビロン",
    "https://httpbin.org/redirect/6", "https://httpbin.org/delay/8",
    "https://accounts.google.com/", "https://login.microsoftonline.com/", "https://appleid.apple.com/", "https://www.paypal.com/signin",
    "https://mail.google.com/", "https://www.icloud.com/", "https://web.whatsapp.com/", "https://teams.microsoft.com/",
    "https://www.office.com/", "https://www.google.com/maps", "https://www.notion.so/", "https://discord.com/app",
    "https://outlook.live.com/mail/", "https://www.dropbox.com/login",
]
SITES = {"host": FRONT, "many": FRONT[:12], "edge": EDGE}[MODE]


def say(s):
    line = "[%7.1f] %s" % (time.time() - T0, s)
    REPORT.write(line + "\n")
    REPORT.flush()
    print(line, flush=True)


SITE_DIR = os.path.join(OUT, "site")
os.makedirs(SITE_DIR, exist_ok=True)
with open(os.path.join(SITE_DIR, "page.html"), "w", encoding="utf-8") as f:
    f.write("<!doctype html><meta charset=utf-8><title>probe</title><body style='margin:0;background:#fbfaf5;font:14px sans-serif'>"
            "<div style='height:96px;display:flex;align-items:center;padding:0 16px'>The sites probe, second round</div></body>")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=SITE_DIR))
PORT = SERVER.server_address[1]
threading.Thread(target=SERVER.serve_forever, daemon=True).start()

OPENED, EVENTS, LOCK = {}, {}, threading.Lock()
HOST = {"h": None}


def note(tid, kind, words=""):
    t = time.time()
    with LOCK:
        EVENTS.setdefault(tid, []).append((t - OPENED.get(tid, t), kind, words))


def err_words(err):
    try:
        info = err.userInfo() or {}
        failing = info.get("NSErrorFailingURLStringKey") or ""
        return "%s %d: %s%s" % (str(err.domain()), int(err.code()), str(err.localizedDescription() or "")[:160],
                                (" (at %s)" % str(failing)[:120]) if failing else "")
    except Exception as e:  # noqa: BLE001
        return "unreadable (%r)" % e


def install_hooks():
    if MAC:
        import objc
        C = ing_tabs._mac_classes()
        Base = C["Delegate"]

        class ProbeTabsDelegate(Base):
            def webView_didStartProvisionalNavigation_(self, wv, nav):
                note(self.tid, "start")
                objc.super(ProbeTabsDelegate, self).webView_didStartProvisionalNavigation_(wv, nav)

            def webView_didReceiveServerRedirectForProvisionalNavigation_(self, wv, nav):
                u = wv.URL()
                note(self.tid, "redirect", str(u.absoluteString())[:120] if u is not None else "")

            def webView_didCommitNavigation_(self, wv, nav):
                note(self.tid, "commit")
                objc.super(ProbeTabsDelegate, self).webView_didCommitNavigation_(wv, nav)

            def webView_didFinishNavigation_(self, wv, nav):
                note(self.tid, "finish")
                objc.super(ProbeTabsDelegate, self).webView_didFinishNavigation_(wv, nav)

            def webView_didFailNavigation_withError_(self, wv, nav, error):
                note(self.tid, "fail", err_words(error))
                objc.super(ProbeTabsDelegate, self).webView_didFailNavigation_withError_(wv, nav, error)

            def webView_didFailProvisionalNavigation_withError_(self, wv, nav, error):
                note(self.tid, "failprov", err_words(error))
                objc.super(ProbeTabsDelegate, self).webView_didFailProvisionalNavigation_withError_(wv, nav, error)

            def webViewWebContentProcessDidTerminate_(self, wv):
                note(self.tid, "crash")
                objc.super(ProbeTabsDelegate, self).webViewWebContentProcessDidTerminate_(wv)

        C["Delegate"] = ProbeTabsDelegate
    else:
        W = ing_tabs._WinTabs
        real_start, real_done = W._starting, W._done

        def starting(self, tid, a):
            try:
                note(tid, "start", str(a.Uri or "")[:120])
            except Exception:
                note(tid, "start")
            return real_start(self, tid, a)

        def done(self, tid, wv, a):
            try:
                if a.IsSuccess:
                    note(tid, "finish")
                else:
                    note(tid, "fail", "WebView2 %s (HTTP %s)" % (str(a.WebErrorStatus), str(getattr(a, "HttpStatusCode", "?"))))
            except Exception as e:  # noqa: BLE001
                note(tid, "fail", "unreadable (%r)" % e)
            return real_done(self, tid, wv, a)
        W._starting, W._done = starting, done


class Api:
    def _tabs(self):
        if HOST["h"] is None:
            ing_tabs.setup("Ingenium", PORT, log=lambda tag, exc=None: say("tab host's note: %s" % tag),
                           data_dir=os.path.join(OUT, "data"), open_url=lambda u: say("open outside: %s" % u))
            HOST["h"] = ing_tabs.TabHost(webview.windows[0], 1)
        return HOST["h"]

    def tabs_hello(self):
        return self._tabs().hello()


LAG = []


def ui(fn):
    """put a small job on the window's thread (the tab host's own way), without waiting for it"""
    h = HOST["h"]
    if h is not None and h.native is not None:
        h.native.on_ui(fn)
    elif MAC:
        from PyObjCTools import AppHelper
        AppHelper.callAfter(fn)


def lag_watch():
    while True:
        asked = time.time()
        done = threading.Event()

        def ran(asked=asked, done=done):
            LAG.append((asked, time.time() - asked))
            done.set()
        try:
            ui(ran)
        except Exception:
            pass
        done.wait(10)
        time.sleep(0.1)


def lag_between(a, b):
    xs = sorted(d for t, d in LAG if a <= t <= b)
    if not xs:
        return "no samples"
    return "late by %.0f ms at most, %.0f ms on average (%d samples)" % (1000 * xs[-1], 1000 * statistics.mean(xs), len(xs))


PEEK_JS = ("(function(){try{var b=document.body;var t=(b&&b.innerText||'').replace(/\\s+/g,' ').trim();"
           "return JSON.stringify({title:document.title.slice(0,80),words:t.slice(0,160),href:location.href.slice(0,120)});}catch(e){return JSON.stringify({error:String(e)});}})()")


def peek(tid, wait=5.0):
    h = HOST["h"]
    v = h.views.get(tid) if h else None
    if not v:
        return "no view"
    if MAC:
        box, ev = {}, threading.Event()

        def done(value, error):
            box["v"] = value
            ev.set()

        def run():
            v[0].evaluateJavaScript_completionHandler_(PEEK_JS, done)
        ui(run)
        ev.wait(wait)
        raw = box.get("v")
    else:
        raw = h.native._script(tid, PEEK_JS, wait)
        try:
            raw = json.loads(raw) if raw else None    # WebView2 gives the answer as JSON (a string inside)
        except Exception:
            pass
    try:
        o = json.loads(str(raw))
        if "error" in o:
            return "the page could not be read: %s" % o["error"][:80]
        w = (o.get("words") or "").lower()
        turned = [k for k in ("browser or app may not be secure", "browser is not supported", "unsupported browser", "update your browser",
                              "switch to a supported browser", "this browser isn't supported", "browser isn’t supported",
                              "doesn't support this browser", "not supported in this browser") if k in w]
        return "title %r; it shows: %r%s" % (o.get("title"), o.get("words"), ("\n      TURNED AWAY: " + turned[0]) if turned else "")
    except Exception:
        return "the page gave no answer (%r)" % (raw,)


def summary(tid, url):
    evs = EVENTS.get(tid, [])
    first = {}
    for dt, kind, words in evs:
        first.setdefault(kind, (dt, words))
    parts = ["%s %.2f s" % (k, first[k][0]) for k in ("start", "commit", "finish") if k in first]
    fails = [(dt, k, w) for dt, k, w in evs if k in ("fail", "failprov", "crash")]
    out = "%s: %s" % (url, ", ".join(parts) or "no navigation at all")
    if fails:
        out += "\n      failures: " + " | ".join("%s at %.2f s: %s" % (k, dt, w) for dt, k, w in fails[:4])
    if "finish" not in first and not fails:
        out += "\n      not finished after %d s" % WAIT
    reds = [w for dt, k, w in evs if k == "redirect"]
    if reds:
        out += "\n      redirected: " + " > ".join(r[:70] for r in reds[:6])
    return out


def ended(tid):
    kinds = {k for dt, k, w in EVENTS.get(tid, [])}
    return "finish" in kinds or "fail" in kinds or "failprov" in kinds


def wait_end(tid, secs=None):
    t = time.time()
    while time.time() - t < (secs or WAIT):
        if ended(tid):
            return True
        time.sleep(0.2)
    return False


def memory_words():
    if not MAC:
        return ""
    try:
        import subprocess
        out = subprocess.run(["ps", "-A", "-o", "rss=,comm="], capture_output=True, text=True, timeout=10).stdout
        rows = [l.split(None, 1) for l in out.splitlines() if "WebContent" in l]
        mb = sum(int(r[0]) for r in rows) / 1024.0
        return "%d WebKit page processes, %.0f MB together" % (len(rows), mb)
    except Exception as e:  # noqa: BLE001
        return "memory unreadable (%r)" % e


def run_one_by_one():
    h = HOST["h"]
    for url in SITES:
        t = time.time()
        tid = h.open(url, True)
        if not tid:
            say("%s: the tab host refused it" % url)
            continue
        OPENED[tid] = t
        wait_end(tid)
        time.sleep(1.5)
        say(summary(tid, url) + "\n      " + peek(tid) + "\n      window thread while it loaded: " + lag_between(t, time.time()))
        h.close(tid, 0)
        time.sleep(0.6)


def run_many():
    h = HOST["h"]
    t = time.time()
    tids = []
    for url in SITES:
        tid = h.open(url, False)
        if tid:
            OPENED[tid] = t
            tids.append((tid, url))
    say("asked for %d sites at once, in the background" % len(tids))
    end = time.time() + 90
    while time.time() < end and not all(ended(tid) for tid, u in tids):
        time.sleep(0.5)
    say("all ended after %.1f s; %s" % (time.time() - t, memory_words()))
    for tid, url in tids:
        say(summary(tid, url))
    say("window thread while they loaded: " + lag_between(t, time.time()))
    for tid, url in tids:
        t1 = time.time()
        h.show(tid)
        time.sleep(1.2)
        say("shown %s: %s; window thread %s" % (url, peek(tid), lag_between(t1, time.time())))
    say("with %d tabs open: %s" % (len(tids), memory_words()))


def run():
    try:
        import platform
        say("%s %s, pywebview %s, mode %s, %d sites" % ("macOS" if MAC else "Windows", platform.mac_ver()[0] if MAC else platform.version(),
                                                       getattr(webview, "__version__", "?"), MODE, len(SITES)))
        t = time.time()
        while time.time() - t < 120:
            try:
                if webview.windows[0].evaluate_js("document.readyState") == "complete":
                    break
            except Exception:
                pass
            time.sleep(0.5)
        install_hooks()
        api = Api()
        r = api.tabs_hello()
        say("the tab host: %s" % json.dumps({k: r.get(k) for k in ("ok", "platform", "features")}))
        if not r.get("ok"):
            return
        api._tabs().layout({"x": 0, "y": 96, "w": 1280, "h": 724, "dpr": 1})
        api._tabs().set_theme({"night": False, "pages": "auto"})
        threading.Thread(target=lag_watch, daemon=True).start()
        if MODE == "many":
            run_many()
        else:
            run_one_by_one()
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
    webview.create_window("Ingenium sites probe 2", "http://127.0.0.1:%d/page.html" % PORT, js_api=Api(), width=1280, height=820)
    webview.start(run)
