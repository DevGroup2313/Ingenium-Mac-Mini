"""The browser's Home on a Mac (Ingenium 8.39, 6 December 2026): does the app's page still answer the pointer once the tab host is set up?

Her words (6 December 2026): "when I first open the web browser on its Home page everything is just stiff and have no animation upon hover
... nothing is animated or responsive to my mouse or even seem clickable until I open another tab and then go back to the home and then
movement and animation is suddenly restored". The tab host (ing_tabs.py) is set up the first time the browser opens: it lifts the page's
web view out of the window and lays it in a frame of its own (_MacTabs._setup). This opens a page in pywebview 6.2.1, as the apps open
theirs, moves the computer's pointer over it (Quartz events) before that set-up, after it, and after the ways she found that bring the page
back, and writes what the page heard and what the window holds at each step. Text only: nothing is photographed.

    python probe.py minimal <out folder>                 a small page of its own
    python probe.py minclick <out folder>                the same, the tab host set up by a real press on a key of the page
    python probe.py real <out folder> <ingenium.html>    the app's page, its browser opened as she opens it
PROBE_FIX names a remedy to try right after the set-up (see FIXES below); without it, none is tried.

What the second form found (7 December 2026, GitHub's Mac, macOS 15.8.2): with the app's own page, once its browser is open, the page hears
no move of the pointer at all (no pointermove, no mouseover, and its hover stays where it was), while a press still reaches it; with the
small page, every move is heard. Nothing tried brought the moves back: Home's own call (tabs_show 0), the window's first responder given
again, the page hidden and shown, the window made key again, the page's tracking areas asked to update, a New tab and Home again. The
window's side looked the same in both (the same tracking areas, the page the first responder of the key window).
The third form (7 December 2026) listens at two more depths, so the place where the moves stop is known: the app itself (every move the
window server hands it, and for which window: MON), and which window the computer finds under the pointer. It tries six more remedies, each
at a different depth (accepts, readd, nudge, newview, track, site), and whether a press that sets the host up is what matters (minclick).
What the third form found (8 December 2026): the window the computer finds under the pointer once the browser is open is the same in
every run (23), while the app's own window changes number from run to run, so it is a window the computer keeps, not one of the app's.
The fourth form (8 December 2026) names that window (its owner, its name, its layer, its bounds), says how the app's window is made at
each step (opaque or not, its background's alpha, the page's own background), and tries four remedies about what the window shows where
the page is clear: the page's own background drawn again (opaque), the window made opaque (winopaque), the tab host's frame given a
solid ground of its own (frame), and the page's own ground made solid by the page (ground).
What the fourth form found (8 December 2026): window 23 is not the app's, nor made by the browser's opening. It belongs to the Mac's
UserNotificationCenter (a system dialog, 260 by 248 points, layer 8) and stood on the runner's screen from the first run of the day, over
the middle of the screen: the browser Home's seal, where the phases moved the pointer, lay under it, while the side bar's Chat key of
phase A did not. So the third form's finding was the runner's own dialog, not the app. The fifth form (8 December 2026) names any other
app's window over the page at the start (and reads its words and keys where the Mac lets it), and moves the pointer only over a key of
the page that no other window covers.
What the fifth form found (8 December 2026): over a key that no other window covers, the app's page hears every move of the pointer on the
browser's first opening (B), as it does before the browser is opened (A) and after a New tab and Home again (C), and the key under the
pointer is in its hover state each time. So the pointer reaches the page; what she sees, a Home that does not move, may lie in what is
drawn. The sixth form (8 December 2026) measures what is drawn, in numbers only: how many of the window's own pixels change when the
pointer comes onto the key and while it rests there (the window's image as the Mac composes it, compared and then thrown away, never kept),
how many frames the page draws in a second, whether its animations move on, and the key's shadow and lift at rest and under the pointer.
"""
import functools
import http.server
import json
import os
import shutil
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "source", "build", "desktop"))

import webview  # noqa: E402
import ing_tabs  # noqa: E402

MODE = sys.argv[1] if len(sys.argv) > 1 else "minimal"
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "out")
PAGE = sys.argv[3] if len(sys.argv) > 3 else None
FIX = os.environ.get("PROBE_FIX", "")
os.makedirs(OUT, exist_ok=True)
REPORT = open(os.path.join(OUT, "report_%s%s.txt" % (MODE, ("_" + FIX) if FIX else "")), "w", encoding="utf-8")
T0 = time.time()


def say(s):
    line = "[%6.1f] %s" % (time.time() - T0, s)
    REPORT.write(line + "\n")
    REPORT.flush()
    print(line, flush=True)


# ---- the page, served at the computer's own address as the apps serve theirs
SITE = os.path.join(OUT, "site")
os.makedirs(SITE, exist_ok=True)
if MODE == "real":
    shutil.copyfile(PAGE, os.path.join(SITE, "page.html"))
else:
    shutil.copyfile(os.path.join(HERE, "page.html"), os.path.join(SITE, "page.html"))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=SITE))
PORT = SERVER.server_address[1]
threading.Thread(target=SERVER.serve_forever, daemon=True).start()

# ---- the app's own calls for its tabs, as ingenium_app.py makes them, each one noted
HOST = {"h": None}
CALLS = []


class Api:
    def _tabs(self):
        if HOST["h"] is None:
            ing_tabs.setup("Ingenium", PORT, log=lambda tag, exc=None: say("tab host's note: %s" % tag),
                           data_dir=os.path.join(OUT, "data"), open_url=lambda u: say("open outside: %s" % u))
            HOST["h"] = ing_tabs.TabHost(webview.windows[0], 1)
        return HOST["h"]

    def _note(self, name, *a):
        CALLS.append("%s%s" % (name, json.dumps(a)[:120]))

    def tabs_hello(self):
        self._note("tabs_hello")
        t = time.time()
        r = self._tabs().hello()
        say("tabs_hello answered in %.2f s: ok=%s active=%s features=%s" % (time.time() - t, r.get("ok"), r.get("active"), json.dumps(r.get("features"))))
        return r

    def tabs_open(self, url, active=True, private=False):
        self._note("tabs_open", url, active)
        return self._tabs().open(str(url or ""), bool(active), True if private else None)

    def tabs_close(self, tid, next_active=0):
        self._note("tabs_close", tid, next_active)
        return self._tabs().close(int(tid or 0), int(next_active or 0))

    def tabs_show(self, tid):
        self._note("tabs_show", tid)
        return self._tabs().show(int(tid or 0))

    def tabs_go(self, tid, what):
        self._note("tabs_go", tid, what)
        return self._tabs().go(int(tid or 0), str(what or ""))

    def tabs_load(self, tid, url):
        self._note("tabs_load", tid)
        return self._tabs().load(int(tid or 0), str(url or ""))

    def tabs_layout(self, rect):
        self._note("tabs_layout", rect)
        return self._tabs().layout(rect if isinstance(rect, dict) else {})

    def tabs_lower(self, on):
        self._note("tabs_lower", on)
        return self._tabs().lower(bool(on))

    def tabs_theme(self, o):
        self._note("tabs_theme", o)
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
        self._note("tabs_solid", o)
        return self._tabs().set_solid(o if isinstance(o, dict) else {})


# ---- the window's own side, read and touched on its own thread
MON = {"n": 0, "ours": 0, "other": 0, "none": 0, "monitor": None}   # every move of the pointer the app is handed, and for which window
TRK = {"n": 0, "in": 0, "out": 0}                                    # the probe's own tracking area (remedy 'track')
KEEP = {}


def native():
    from webview.platforms.cocoa import BrowserView
    inst = BrowserView.instances.get(webview.windows[0].uid)
    return inst.window, inst.webview


def on_main(fn, wait=8.0):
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
        say("on the window's thread: %s" % out["e"])
    return out.get("v")


def native_state():
    def f():
        import AppKit
        win, page = native()
        areas = []
        for t in (page.trackingAreas() or []):
            o = t.owner()
            r = t.rect()
            areas.append("%s opts=0x%x rect=%dx%d" % (o.__class__.__name__ if o is not None else "None", int(t.options()), int(r.size.width), int(r.size.height)))
        fr = win.firstResponder()
        sup = page.superview()
        return {"key": bool(win.isKeyWindow()), "main": bool(win.isMainWindow()), "appActive": bool(AppKit.NSApp.isActive()),
                "firstResponder": fr.__class__.__name__ if fr is not None else None, "firstResponderIsPage": bool(fr is page),
                "pageInWindow": bool(page.window() is win), "pageSuper": sup.__class__.__name__ if sup is not None else None,
                "content": win.contentView().__class__.__name__, "pageHidden": bool(page.isHidden()),
                "siblings": [v.__class__.__name__ + (":hidden" if v.isHidden() else "") for v in (sup.subviews() if sup is not None else [])],
                "mouseMovedEvents": bool(win.acceptsMouseMovedEvents()), "tracking": areas,
                "host": {"active": HOST["h"].active, "rect": HOST["h"].rect, "floating": bool(getattr(HOST["h"].native, "floating", False)) if HOST["h"] and HOST["h"].native else None} if HOST["h"] else None}
    return on_main(f)


def monitor_on():
    """every move of the pointer the window server hands the app, counted before any view sees it (an NSEvent local monitor)"""
    def f():
        import AppKit
        win, page = native()
        ours = int(win.windowNumber())
        mask = getattr(AppKit, "NSEventMaskMouseMoved", None) or AppKit.NSMouseMovedMask

        def heard(ev):
            try:
                MON["n"] += 1
                w = ev.window()
                if w is None:
                    MON["none"] += 1
                elif int(w.windowNumber()) == ours:
                    MON["ours"] += 1
                else:
                    MON["other"] += 1
            except Exception:  # noqa: BLE001
                pass
            return ev
        MON["monitor"] = AppKit.NSEvent.addLocalMonitorForEventsMatchingMask_handler_(mask, heard)
        return True
    return on_main(f)


def heard_reset():
    MON.update(n=0, ours=0, other=0, none=0)
    TRK.update(n=0, out=0)
    TRK["in"] = 0


def windows_at(px, py):
    """the app's windows, and the window the computer finds under the pointer at this point of the page"""
    def f():
        import AppKit
        win, page = native()
        out = []
        for w in AppKit.NSApp.windows():
            fr = w.frame()
            out.append("%s%s level %d, %dx%d%s%s" % (w.__class__.__name__, "" if w.isVisible() else " (hidden)", int(w.level()),
                                                   int(fr.size.width), int(fr.size.height), ", lets the pointer through" if w.ignoresMouseEvents() else "",
                                                   ", alpha %.2f" % w.alphaValue() if w.alphaValue() < 1 else ""))
        yy = py if page.isFlipped() else page.bounds().size.height - py
        p = page.convertPoint_toView_(AppKit.NSMakePoint(px, yy), None)
        sp = win.convertRectToScreen_(AppKit.NSMakeRect(p.x, p.y, 0, 0)).origin
        n = int(AppKit.NSWindow.windowNumberAtPoint_belowWindowWithWindowNumber_(sp, 0))
        res = {"underPointerIsOurs": bool(n == int(win.windowNumber())), "underPointer": n, "ours": int(win.windowNumber()), "windows": out}
        # 8 December 2026: whose window that is, and every window the computer has at that point, front to back
        try:
            import Quartz
            sh = AppKit.NSScreen.screens()[0].frame().size.height
            gx, gy = float(sp.x), float(sh - sp.y)
            info = Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly, Quartz.kCGNullWindowID) or []
            at = []
            for w in info:
                b = w.get("kCGWindowBounds") or {}
                x0, y0, ww, hh = float(b.get("X", 0)), float(b.get("Y", 0)), float(b.get("Width", 0)), float(b.get("Height", 0))
                num = int(w.get("kCGWindowNumber", -1))
                line = "#%d %s (pid %s) name %r layer %s alpha %s %dx%d at %d,%d" % (
                    num, w.get("kCGWindowOwnerName"), w.get("kCGWindowOwnerPID"), w.get("kCGWindowName"), w.get("kCGWindowLayer"),
                    w.get("kCGWindowAlpha"), ww, hh, x0, y0)
                if num == n:
                    res["underOwner"] = line
                if x0 <= gx < x0 + ww and y0 <= gy < y0 + hh:
                    at.append(line)
            res["atThePoint"] = at[:8]
        except Exception as e:  # noqa: BLE001
            res["underOwner"] = "unknown (%r)" % (e,)
        try:
            bg = win.backgroundColor()
            box = win.contentView()
            dv = page.valueForKey_("drawsBackground")
            res["ourWindow"] = {"opaque": bool(win.isOpaque()), "bgAlpha": round(float(bg.alphaComponent()), 3) if bg is not None else None,
                                "content": box.__class__.__name__, "contentLayer": bool(box.wantsLayer()), "pageLayer": bool(page.wantsLayer()),
                                "pageDrawsBackground": None if dv is None else bool(dv), "ignoresMouse": bool(win.ignoresMouseEvents())}
        except Exception as e:  # noqa: BLE001
            res["ourWindow"] = "unknown (%r)" % (e,)
        return res
    return on_main(f)


def page_to_screen(x, y):
    def f():
        import AppKit
        win, page = native()
        yy = y if page.isFlipped() else page.bounds().size.height - y
        p = page.convertPoint_toView_(AppKit.NSMakePoint(x, yy), None)
        r = win.convertRectToScreen_(AppKit.NSMakeRect(p.x, p.y, 0, 0))
        sh = AppKit.NSScreen.screens()[0].frame().size.height
        return (float(r.origin.x), float(sh - r.origin.y))
    return on_main(f)


def move_to(x, y):
    import Quartz
    ev = Quartz.CGEventCreateMouseEvent(None, Quartz.kCGEventMouseMoved, (x, y), Quartz.kCGMouseButtonLeft)
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, ev)


def click_at(x, y):
    import Quartz
    for t in (Quartz.kCGEventLeftMouseDown, Quartz.kCGEventLeftMouseUp):
        ev = Quartz.CGEventCreateMouseEvent(None, t, (x, y), Quartz.kCGMouseButtonLeft)
        Quartz.CGEventPost(Quartz.kCGHIDEventTap, ev)
        time.sleep(0.06)


def click_el(sel):
    r = target_rect(sel)
    if not r or r[2] < 2 or r[3] < 2:
        say("nothing to click at %s" % sel)
        return False
    s = page_to_screen(r[0] + r[2] / 2, r[1] + r[3] / 2)
    if not s:
        return False
    move_to(*s)
    time.sleep(0.15)
    click_at(*s)
    return True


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


COUNTERS = r"""(function(){if(window.__probeState)return true;var S={pm:0,mm:0,mo:0,po:0,last:""};
addEventListener('pointermove',function(e){S.pm++;var t=e.target;S.last=t&&t.nodeType===1?(t.tagName.toLowerCase()+(t.id?'#'+t.id:'')+(typeof t.className==='string'&&t.className?'.'+t.className.split(' ').slice(0,2).join('.'):'')):'';},true);
addEventListener('mousemove',function(){S.mm++;},true);addEventListener('pointerdown',function(){S.pd=(S.pd||0)+1;},true);addEventListener('mouseover',function(){S.mo++;},true);addEventListener('pointerover',function(){S.po++;},true);
window.__probeReset=function(){S.pm=S.mm=S.mo=S.po=0;S.pd=0;S.last="";};
window.__probeState=function(sel){var e=document.querySelector('[data-probe-on]')||(sel?document.querySelector(sel):null);var h=document.querySelectorAll(':hover');var deep=h.length?h[h.length-1]:null;
 return JSON.stringify({pointermove:S.pm,mousemove:S.mm,mouseover:S.mo,pointerover:S.po,pointerdown:S.pd||0,lastTarget:S.last,targetHovered:e?e.matches(':hover'):null,
  deepestHovered:deep?(deep.tagName.toLowerCase()+(deep.id?'#'+deep.id:'')):null,hasFocus:document.hasFocus(),visibility:document.visibilityState});};return true;})()"""


def free_at(px, py):
    """8 December 2026: whether the computer finds the app's own window at this point of the page (no other app's window over it)"""
    def f():
        import AppKit
        win, page = native()
        yy = py if page.isFlipped() else page.bounds().size.height - py
        p = page.convertPoint_toView_(AppKit.NSMakePoint(px, yy), None)
        sp = win.convertRectToScreen_(AppKit.NSMakeRect(p.x, p.y, 0, 0)).origin
        return int(AppKit.NSWindow.windowNumberAtPoint_belowWindowWithWindowNumber_(sp, 0)) == int(win.windowNumber())
    return bool(on_main(f))


def target_rect(sel):
    # 7 December 2026: the first element that can be seen (the first in the page's order may be a hidden one, which is why the real
    # page's phases found "nothing on the page" in the first run), marked so that every later phase moves over the same one.
    # 8 December 2026: and one that no other app's window covers (the pointer moves 12.5 points either side of its middle, and 7.5
    # above and below), since a window of the Mac's own over the page takes every move made under it
    r = js("(function(sel){function seen(x){var r=x.getBoundingClientRect();"
           "return r.width>=8&&r.height>=8&&r.bottom>0&&r.right>0&&r.top<innerHeight&&r.left<innerWidth&&getComputedStyle(x).visibility!=='hidden';}"
           "var all=[].slice.call(document.querySelectorAll(sel)).filter(seen).slice(0,40);var on=document.querySelector('[data-probe-on]');"
           "return JSON.stringify(all.map(function(x){var r=x.getBoundingClientRect();return [r.left,r.top,r.width,r.height,x===on?1:0];}));})(%s)" % json.dumps(sel))
    rects = json.loads(r) if r else []
    if not rects:
        return None
    def clear(q):
        cx, cy = q[0] + q[2] / 2, q[1] + q[3] / 2
        return all(free_at(cx + dx, cy + dy) for dx, dy in ((0, 0), (-12.5, -7.5), (12.5, -7.5), (-12.5, 7.5), (12.5, 7.5)))
    order = sorted(range(len(rects)), key=lambda i: -rects[i][4])      # the one already marked first, then in the page's order
    pick = next((i for i in order if clear(rects[i])), None)
    if pick is None:
        say("    every %s on the page lies under another app's window; the first is used" % sel)
        pick = order[0]
    js("(function(sel,i){[].forEach.call(document.querySelectorAll('[data-probe-on]'),function(x){x.removeAttribute('data-probe-on');});"
       "function seen(x){var r=x.getBoundingClientRect();return r.width>=8&&r.height>=8&&r.bottom>0&&r.right>0&&r.top<innerHeight&&r.left<innerWidth&&getComputedStyle(x).visibility!=='hidden';}"
       "var e=[].slice.call(document.querySelectorAll(sel)).filter(seen)[i];if(e)e.setAttribute('data-probe-on','1');return true;})(%s,%d)" % (json.dumps(sel), pick))
    return rects[pick][:4]


def others_over():
    """8 December 2026: every window of another app that stands over the app's own window (its owner, layer and bounds), and, where the Mac
    lets the probe read it, its words and its keys"""
    def f():
        import AppKit
        import Quartz
        win, page = native()
        ours = int(win.windowNumber())
        info = Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenAboveWindow, ours) or []
        out = []
        for w in info:
            b = w.get("kCGWindowBounds") or {}
            if int(w.get("kCGWindowLayer", 0)) >= 20 and float(b.get("Width", 0)) >= 1000:
                continue          # the Dock's and the menu bar's own layers, across the whole screen
            out.append({"n": int(w.get("kCGWindowNumber", -1)), "owner": w.get("kCGWindowOwnerName"), "pid": int(w.get("kCGWindowOwnerPID", 0)),
                        "layer": int(w.get("kCGWindowLayer", 0)), "at": [int(b.get("X", 0)), int(b.get("Y", 0)), int(b.get("Width", 0)), int(b.get("Height", 0))]})
        return out
    ws = on_main(f) or []
    for w in ws:
        w["words"] = ax_words(w["pid"])
    return ws


def ax_words(pid):
    """the words and keys of another app's windows, read through the Mac's accessibility interface (none if the Mac does not allow it)"""
    try:
        import ApplicationServices as AS
    except Exception as e:  # noqa: BLE001
        return "unread (%s)" % e.__class__.__name__
    words = []

    def walk(el, depth):
        if depth > 6 or len(words) > 30:
            return
        for attr in ("AXTitle", "AXValue", "AXDescription"):
            err, v = AS.AXUIElementCopyAttributeValue(el, attr, None)
            if err == 0 and v and isinstance(v, str) and v.strip():
                words.append(v.strip()[:120])
        err, kids = AS.AXUIElementCopyAttributeValue(el, "AXChildren", None)
        if err == 0 and kids:
            for k in kids:
                walk(k, depth + 1)
    try:
        app = AS.AXUIElementCreateApplication(pid)
        err, wins = AS.AXUIElementCopyAttributeValue(app, "AXWindows", None)
        if err != 0:
            return "unread (accessibility error %s)" % err
        for w in wins or []:
            walk(w, 0)
    except Exception as e:  # noqa: BLE001
        return "unread (%r)" % e
    return words


PROMPT = """(function(){var s=document.getElementById('secAsk');if(!s||s.hidden||!s.getClientRects().length)return 'none';
var k=document.getElementById('secAskNo')||[].slice.call(s.querySelectorAll('button')).find(function(b){return /not now|later|skip/i.test(b.textContent);});
if(k){k.click();return 'answered: '+k.textContent.trim().slice(0,30);}s.hidden=true;return 'put aside';})()"""


def settle_prompt(secs):
    """7 December 2026: the first start's protection prompt (#secAsk) rises a while after Home shows; the first run asked for it too
    early and it stayed over the whole page, under every pointer move. It is answered "Not now", as she would, whenever it is up."""
    t = time.time()
    while True:
        r = js(PROMPT)
        if r and r != "none":
            say("the first start's protection prompt: %s" % r)
            time.sleep(1.2)
            return True
        if time.time() - t >= secs:
            return False
        time.sleep(1.0)


def hit_at(px, py):
    """which of the window's views a press at this point of the page would reach (the window's own hit test), and whether a mouse
    button is held, as AppKit sees them"""
    def f():
        import AppKit
        win, page = native()
        yy = py if page.isFlipped() else page.bounds().size.height - py
        pw = page.convertPoint_toView_(AppKit.NSMakePoint(px, yy), None)
        top = win.contentView().superview() or win.contentView()
        v = top.hitTest_(pw)
        chain, x = [], v
        while x is not None and len(chain) < 5:
            chain.append(x.__class__.__name__)
            x = x.superview()
        return {"reaches": " < ".join(chain) if chain else None, "isPage": bool(v is page),
                "buttonsHeld": int(AppKit.NSEvent.pressedMouseButtons())}
    return on_main(f)


def shot():
    """8 December 2026 (sixth form): the app's own window as the Mac composes it on the screen, as numbers to compare (never kept as a
    picture, never written anywhere): its width and height in pixels, the length of a row, the bytes of a pixel, and the bytes"""
    def f():
        import Quartz
        win, page = native()
        fr = win.frame()
        img = None
        how = "CGWindowListCreateImage"
        try:
            img = Quartz.CGWindowListCreateImage(Quartz.CGRectNull, Quartz.kCGWindowListOptionIncludingWindow, int(win.windowNumber()),
                                                 Quartz.kCGWindowImageBoundsIgnoreFraming | Quartz.kCGWindowImageNominalResolution)
        except Exception as e:  # noqa: BLE001
            how = "CGWindowListCreateImage failed (%r)" % (e,)
        if img is None:
            return {"how": how, "wid": int(win.windowNumber()), "fw": float(fr.size.width), "fh": float(fr.size.height)}
        data = Quartz.CGDataProviderCopyData(Quartz.CGImageGetDataProvider(img))
        return {"how": how, "w": int(Quartz.CGImageGetWidth(img)), "h": int(Quartz.CGImageGetHeight(img)), "row": int(Quartz.CGImageGetBytesPerRow(img)),
                "bpp": max(1, int(Quartz.CGImageGetBitsPerPixel(img)) // 8), "data": bytes(data), "fw": float(fr.size.width), "fh": float(fr.size.height)}
    r = on_main(f, 20.0)
    if r and "data" not in r and "wid" in r:
        # the Mac's own screen capture of that one window, read back at once and deleted (the same numbers, nothing kept)
        import subprocess
        import tempfile
        tmp = os.path.join(tempfile.gettempdir(), "probe_shot_%d.png" % os.getpid())
        try:
            subprocess.run(["screencapture", "-x", "-o", "-l%d" % r["wid"], tmp], check=True, timeout=20, capture_output=True)
            import Quartz
            src = Quartz.CGImageSourceCreateWithURL(Quartz.CFURLCreateWithFileSystemPath(None, tmp, Quartz.kCFURLPOSIXPathStyle, False), None)
            img = Quartz.CGImageSourceCreateImageAtIndex(src, 0, None) if src else None
            if img is not None:
                data = Quartz.CGDataProviderCopyData(Quartz.CGImageGetDataProvider(img))
                r.update({"how": r["how"] + "; screencapture", "w": int(Quartz.CGImageGetWidth(img)), "h": int(Quartz.CGImageGetHeight(img)),
                          "row": int(Quartz.CGImageGetBytesPerRow(img)), "bpp": max(1, int(Quartz.CGImageGetBitsPerPixel(img)) // 8), "data": bytes(data)})
        except Exception as e:  # noqa: BLE001
            r["how"] += "; screencapture failed (%r)" % (e,)
        finally:
            try:
                os.remove(tmp)
            except OSError:
                pass
    return r


def changed(a, b, box=None):
    """how many pixels of the window differ between two of its images, in the whole window or in a box given in the window's points
    (top left origin, title bar included)"""
    if not a or not b or "data" not in a or "data" not in b:
        return "not measured (%s)" % ((a or {}).get("how") if not (a and "data" in a) else (b or {}).get("how"))
    if (a["w"], a["h"], a["row"]) != (b["w"], b["h"], b["row"]):
        return "not comparable (the window's size changed)"
    sx = a["w"] / a["fw"] if a["fw"] else 1.0
    sy = a["h"] / a["fh"] if a["fh"] else 1.0
    x0, y0, x1, y1 = 0, 0, a["w"], a["h"]
    if box:
        x0, y0 = max(0, int(box[0] * sx)), max(0, int(box[1] * sy))
        x1, y1 = min(a["w"], int((box[0] + box[2]) * sx) + 1), min(a["h"], int((box[1] + box[3]) * sy) + 1)
    n, k, row, da, db = 0, a["bpp"], a["row"], a["data"], b["data"]
    for y in range(y0, y1):
        s0, s1 = y * row + x0 * k, y * row + x1 * k
        ra, rb = da[s0:s1], db[s0:s1]
        if ra != rb:
            n += sum(1 for i in range(0, s1 - s0, k) if ra[i:i + k] != rb[i:i + k])
    return n


def box_in_window(r):
    """a box of the page (its left, top, width and height) in the window's own points, top left origin, title bar included"""
    def f():
        import AppKit
        win, page = native()
        H = float(win.frame().size.height)

        def pt(x, y):
            yy = y if page.isFlipped() else page.bounds().size.height - y
            q = page.convertPoint_toView_(AppKit.NSMakePoint(x, yy), None)
            return float(q.x), H - float(q.y)
        ax, ay = pt(r[0], r[1])
        bx, by = pt(r[0] + r[2], r[1] + r[3])
        return [min(ax, bx), min(ay, by), abs(bx - ax), abs(by - ay)]
    return on_main(f)


# the page's own drawing: frames drawn in one second, its running animations (do they move on?), and the key's look
DRAWN_START = r"""(function(){var n=0,t0=performance.now();window.__probeRafN=null;function f(){n++;if(performance.now()-t0<1000)requestAnimationFrame(f);else window.__probeRafN=n;}
requestAnimationFrame(f);var an=document.getAnimations?document.getAnimations().filter(function(a){return a.playState==='running';}):[];
window.__probeAn=an.map(function(a){return [a,a.currentTime];});return true;})()"""
DRAWN_READ = r"""(function(){var was=window.__probeAn||[],moved=0,still=0;was.forEach(function(p){if(p[0].playState!=='running')return;if(p[0].currentTime!==p[1])moved++;else still++;});
var now=document.getAnimations?document.getAnimations().filter(function(a){return a.playState==='running';}).length:-1;
return JSON.stringify({framesInASecond:window.__probeRafN,animationsRunning:now,movedOn:moved,stood:still});})()"""
LOOK = r"""(function(){var e=document.querySelector('[data-probe-on]');if(!e)return null;var c=getComputedStyle(e);
return JSON.stringify({transform:c.transform,shadow:c.boxShadow.slice(0,80),hovered:e.matches(':hover'),cursor:c.cursor});})()"""


def native_drawing():
    """what the Mac says of the window's drawing: whether it counts the window as seen (occlusion), and the page's layer"""
    def f():
        import AppKit
        win, page = native()
        lay = page.layer()
        return {"windowSeen": bool(int(win.occlusionState()) & int(AppKit.NSWindowOcclusionStateVisible)), "pageHasLayer": lay is not None,
                "pageLayerHidden": bool(lay.isHidden()) if lay is not None else None,
                "pageLayerOpacity": round(float(lay.opacity()), 3) if lay is not None else None,
                "pageLayerSublayers": len(lay.sublayers() or []) if lay is not None else None,
                "pageVisibleRect": [int(page.visibleRect().size.width), int(page.visibleRect().size.height)]}
    return on_main(f)


def phase(name, sel):
    settle_prompt(0)
    rect = target_rect(sel)
    if not rect or rect[2] < 4 or rect[3] < 4:
        say("%s: the target %s is not on the page (%s)" % (name, sel, rect))
        return
    cx, cy = rect[0] + rect[2] / 2, rect[1] + rect[3] / 2
    under = js("(function(){var e=document.elementFromPoint(%f,%f);return e?(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ').slice(0,2).join('.'):'')):null;})()" % (cx, cy))
    move_to(4, 4)          # away first, so the pointer comes in
    time.sleep(0.8)
    js("window.__probeReset&&window.__probeReset()")
    heard_reset()
    # 8 December 2026 (sixth form): the window as drawn with the pointer away, the key's look at rest, and the page's drawing over a second
    kbox = box_in_window(rect)
    rest_look = js(LOOK)
    away = shot()
    js(DRAWN_START)
    for k in range(24):
        px = cx + ((k % 6) - 2.5) * 5
        py = cy + ((k // 6) - 1.5) * 5
        s = page_to_screen(px, py)
        if s:
            move_to(*s)
        time.sleep(0.05)
    time.sleep(0.6)
    drawn = js(DRAWN_READ)
    on_key = shot()
    hover_look = js(LOOK)
    time.sleep(1.0)
    on_key2 = shot()
    say("%s: what is drawn\n    the window's pixels changed when the pointer came onto the key: %s in all, %s in the key's own box (%s by %s points)\n"
        "    changed while the pointer rested on the key for a second: %s in all\n    the page's drawing: %s\n    the key at rest: %s\n"
        "    the key under the pointer: %s\n    the Mac's side: %s\n    the window's image taken by: %s"
        % (name.split(".")[0], changed(away, on_key), changed(away, on_key, kbox), int(kbox[2]) if kbox else "?", int(kbox[3]) if kbox else "?",
           changed(on_key, on_key2), drawn, rest_look, hover_look, json.dumps(native_drawing()), (away or {}).get("how")))
    away = on_key = on_key2 = None
    st = js("window.__probeState(%s)" % json.dumps(sel))
    app = dict(MON)
    app.pop("monitor", None)
    say("%s\n    the page heard: %s\n    the app was handed (moves of the pointer): %s%s\n    under the pointer by the page's own reckoning: %s\n"
        "    a press there would reach: %s\n    the window: %s\n    the windows: %s"
        % (name, st, json.dumps(app), ("\n    the probe's own tracking area heard: %s" % json.dumps(TRK)) if "area" in KEEP else "", under,
           json.dumps(hit_at(cx, cy)), json.dumps(native_state()), json.dumps(windows_at(cx, cy))))


# ---- remedies to try right after the set-up (PROBE_FIX)
def fix_tracking():
    win, page = native()
    page.updateTrackingAreas()
    win.invalidateCursorRectsForView_(page)


def fix_key():
    import AppKit
    win, page = native()
    win.makeKeyAndOrderFront_(None)
    win.makeFirstResponder_(None)
    win.makeFirstResponder_(page)
    AppKit.NSApp.activateIgnoringOtherApps_(True)


def fix_hide():
    win, page = native()
    page.setHidden_(True)
    page.setHidden_(False)
    win.makeFirstResponder_(page)


def fix_first():
    win, page = native()
    win.makeFirstResponder_(None)
    win.makeFirstResponder_(page)


def fix_accepts():
    """the window asks the window server for every move of the pointer, and hands each to its first responder (the page)"""
    win, page = native()
    win.setAcceptsMouseMovedEvents_(True)


def fix_readd():
    """the page lifted out of its frame and laid back in it"""
    win, page = native()
    box = page.superview()
    page.removeFromSuperview()
    box.addSubview_(page)
    win.makeFirstResponder_(page)


def fix_nudge():
    """the page's frame made a point narrower and given back (its tracking areas follow its visible part)"""
    import AppKit
    win, page = native()
    f = page.frame()
    page.setFrame_(AppKit.NSMakeRect(f.origin.x, f.origin.y, f.size.width - 1, f.size.height))
    page.setFrame_(f)


def fix_newview():
    """what a site's tab does to the window, without the site: a web view of its own laid under the page, hidden, and left there"""
    import AppKit
    import WebKit
    win, page = native()
    box = page.superview()
    wv = WebKit.WKWebView.alloc().initWithFrame_configuration_(AppKit.NSMakeRect(0, 96, 400, 300), WebKit.WKWebViewConfiguration.alloc().init())
    wv.setHidden_(True)
    box.addSubview_positioned_relativeTo_(wv, AppKit.NSWindowBelow, page)
    KEEP["wv"] = wv


def fix_track():
    """a tracking area of the probe's own on the page's frame: it counts the moves the window gives it (TRK), and it makes the window
    tell the window server again that it wants the pointer's moves"""
    import AppKit
    win, page = native()
    box = page.superview()

    class ProbeTracker(AppKit.NSObject):
        def mouseMoved_(self, ev):
            TRK["n"] += 1

        def mouseEntered_(self, ev):
            TRK["in"] += 1

        def mouseExited_(self, ev):
            TRK["out"] += 1
    t = ProbeTracker.alloc().init()
    opts = AppKit.NSTrackingMouseMoved | AppKit.NSTrackingMouseEnteredAndExited | AppKit.NSTrackingActiveAlways | AppKit.NSTrackingInVisibleRect
    area = AppKit.NSTrackingArea.alloc().initWithRect_options_owner_userInfo_(AppKit.NSMakeRect(0, 0, 0, 0), opts, t, None)
    box.addTrackingArea_(area)
    KEEP["tracker"], KEEP["area"] = t, area


def fix_opaque():
    """8 December 2026: the page draws its own background again, so it is solid where it was clear over the tabs"""
    win, page = native()
    for key, val in (("drawsBackground", True), ("drawsTransparentBackground", False)):
        try:
            page.setValue_forKey_(val, key)
            break
        except Exception:  # noqa: BLE001
            continue


def fix_winopaque():
    """8 December 2026: the window itself made opaque, its background solid"""
    import AppKit
    win, page = native()
    win.setOpaque_(True)
    win.setBackgroundColor_(AppKit.NSColor.windowBackgroundColor())
    win.invalidateShadow()
    win.display()


def fix_frame():
    """8 December 2026: the tab host's frame (the window's content since the set-up) given a solid ground of its own, under the page"""
    import AppKit
    import Quartz
    win, page = native()
    box = page.superview()
    box.setWantsLayer_(True)
    box.layer().setBackgroundColor_(Quartz.CGColorCreateGenericRGB(0.97, 0.97, 0.99, 1.0))
    box.layer().setOpaque_(True)
    win.display()


FIXES = {"tracking": fix_tracking, "key": fix_key, "hide": fix_hide, "first": fix_first,
         "accepts": fix_accepts, "readd": fix_readd, "nudge": fix_nudge, "newview": fix_newview, "track": fix_track,
         "opaque": fix_opaque, "winopaque": fix_winopaque, "frame": fix_frame}
# the page's own remedy (7 December 2026): what Home asks of the tab host when it is shown again (tabs_show(0)), asked by the page itself;
# 8 December 2026: the page's own ground made solid (ground)
PAGE_FIXES = {"show0": "window.pywebview.api.tabs_show(0)",
              "ground": "(function(){var h=document.documentElement;h.classList.remove('wb-clear');h.style.background='#f7f8fb';document.body.style.background='#f7f8fb';return true;})()"}


def fix_site():
    """her own way back (7 December 2026): a site opened in another tab, then Home again, by a real press on the Home key"""
    js("(function(){try{IngBrowser.open('https://example.com/');}catch(e){}return true;})()")
    time.sleep(6)
    say("a site opened in a tab: %s" % js("(function(){try{return JSON.stringify({view:IngBrowser.view(),active:IngBrowser.active()});}catch(e){return String(e);}})()"))
    click_el("#page-browser .wb-home")
    time.sleep(3)


def remedy(name, sel):
    if FIX in FIXES:
        on_main(FIXES[FIX])
    elif FIX in PAGE_FIXES:
        js(PAGE_FIXES[FIX])
    elif FIX == "site" and MODE == "real":
        fix_site()
    else:
        return
    time.sleep(1.5)
    phase("%s, after the remedy '%s'" % (name, FIX), sel)


def run():
    try:
        main()
    except Exception as e:  # noqa: BLE001
        import traceback
        say("the probe stopped: %r\n%s" % (e, traceback.format_exc()))
    finally:
        say("calls the page made to the tab host: " + " | ".join(CALLS))
        REPORT.close()
        try:
            webview.windows[0].destroy()
        except Exception:
            pass


def main():
    import platform
    say("macOS %s, pywebview %s, mode %s, remedy %s" % (platform.mac_ver()[0], getattr(webview, "__version__", "?"), MODE, FIX or "none"))
    try:
        import Quartz
        say("may post pointer events: %s" % (Quartz.CGPreflightPostEventAccess() if hasattr(Quartz, "CGPreflightPostEventAccess") else "unknown"))
    except Exception as e:  # noqa: BLE001
        say("Quartz: %r" % e)
    if not until("document.readyState==='complete'", 600):
        say("the page did not load")
        return

    def front():
        import AppKit
        win, page = native()
        AppKit.NSApp.activateIgnoringOtherApps_(True)
        win.makeKeyAndOrderFront_(None)
        return True
    on_main(front)
    time.sleep(1.5)
    say("other apps' windows over the app's own window: %s" % json.dumps(others_over()))
    monitor_on()
    if MODE == "real":
        if not until("window.__ingReady===true", 900, 1.0):
            say("the app's page did not get ready")
            return
        time.sleep(2)
        js(COUNTERS)
        # the first start's own questions answered as she would: the terms agreed, the protection put off, the door passed
        js("""(function(){var cb=[].slice.call(document.querySelectorAll('input[type=checkbox]')).find(function(c){return c.offsetParent&&/agree/i.test((c.closest('label')||c.parentNode).innerText||'');});if(cb&&!cb.checked)cb.click();return true;})()""")
        time.sleep(0.4)
        js("""(function(){var k=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.offsetParent&&/^\\s*I agree\\s*$/i.test(x.innerText);});if(k)k.click();return true;})()""")
        time.sleep(3)
        for _ in range(3):
            left = js("""(function(){var s=document.getElementById('secAsk');if(!s||s.hidden||!s.getClientRects().length)return 'none';var ks=[].slice.call(s.querySelectorAll('button'));
              var k=ks.find(function(b){return /not now|later|skip|without|no thanks|continue/i.test(b.textContent);});if(k){var t=k.textContent.trim();k.click();return 'answered: '+t.slice(0,40);}s.hidden=true;return 'hidden: '+ks.map(function(b){return b.textContent.trim().slice(0,24);}).join(' | ');})()""")
            say("the first start's protection prompt: %s" % left)
            time.sleep(1.5)
            if left == "none":
                break
        js("""(function(){var o=document.querySelector('.sio-orb[data-p="owner"]');if(o){o.click();return true;}var k=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.textContent.trim()==='Enter'&&x.offsetParent;});if(k)k.click();return true;})()""")
        time.sleep(4)
        js("(function(){try{tourEnd();}catch(e){}try{go('home');}catch(e){}return true;})()")
        time.sleep(3)
        if not settle_prompt(25):
            say("the first start's protection prompt did not rise within 25 s")
        say("over the middle of the window: %s" % js("(function(){var e=document.elementFromPoint(innerWidth/2,innerHeight/2);return e?(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ').slice(0,2).join('.'):'')):null;})()"))
        phase("A. the app's Home, before the browser was ever opened (the Chat key of the side bar)", '.dock .nav-btn[data-page="chat"]')
        click_el('.dock .nav-btn[data-page="browser"]')     # the browser opened as she opens it: a real click on its key
        if not until("!!(window.IngBrowser&&IngBrowser.view()==='home'&&document.querySelector('#page-browser .wb-start'))", 30):
            say("the browser's Home did not show")
        if js("!!(document.getElementById('page-browser')&&document.getElementById('page-browser').classList.contains('active'))") is not True:
            say("the click on the browser's key did not open it; opened by the page's own go('browser')")
            js("(function(){try{go('browser');}catch(e){}return true;})()")
        time.sleep(4)
        sel = "#page-browser .wb-start .nh-door, #page-browser .wb-start .nt-tile, #page-browser .wb-start button, #page-browser .wb-start a"
        phase("B. the browser's Home, opened for the first time", sel)
        time.sleep(5)
        phase("B1. the same, five seconds later, nothing done", sel)
        # a real press on the browser Home's own ground (its top left corner, where nothing is a key): does a press reach the page?
        g = js("(function(){var e=document.querySelector('#page-browser .wb-start');if(!e)return null;var r=e.getBoundingClientRect();"
               "return JSON.stringify([r.left+8,r.top+8]);})()")
        if g:
            gx, gy = json.loads(g)
            js("window.__probeReset&&window.__probeReset()")
            sp = page_to_screen(gx, gy)
            if sp:
                move_to(*sp)
                time.sleep(0.15)
                click_at(*sp)
                time.sleep(0.8)
            say("B1c. a real press on the browser Home's ground\n    the page heard: %s\n    a press there would reach: %s"
                % (js("window.__probeState()"), json.dumps(hit_at(gx, gy))))
        remedy("B2. the same", sel)
        click_el("#page-browser .wb-new")
        time.sleep(2)
        click_el("#page-browser .wb-home")
        time.sleep(3)
        phase("C. the browser's Home again, after a New tab and back to Home (real clicks)", sel)
        return
    js(COUNTERS)
    phase("A. the page, before the tab host", "#t")
    if MODE == "minclick":
        click_el("#hello")     # the host set up by a real press on a key of the page, as the browser's key does it in the app
    else:
        js("window.pywebview.api.tabs_hello().then(function(r){window.__hello=r;})")
    if not until("!!window.__hello", 30):
        say("the tab host did not answer")
    time.sleep(1.5)
    phase("B. the page, after the tab host was set up (the browser's first opening)", "#t")
    time.sleep(5)
    phase("B1. the same, five seconds later, nothing done", "#t")
    remedy("B2. the same", "#t")
    js("window.pywebview.api.tabs_show(0)")
    time.sleep(1.5)
    phase("C. after tabs_show(0) (what a New tab, or Home, asks)", "#t")
    js("window.pywebview.api.tabs_open('https://example.com/', true).then(function(i){window.__tid=i;})")
    time.sleep(4)
    js("window.pywebview.api.tabs_show(0)")
    time.sleep(1.5)
    phase("D. after a site opened in a tab and Home shown again", "#t")


if __name__ == "__main__":
    url = "http://127.0.0.1:%d/page.html" % PORT
    webview.create_window("Ingenium pointer probe", url, js_api=Api(), width=1280, height=820)
    webview.start(run)
