"""The heat probe (Ingenium 8.39, 7 December 2026): what Ingenium's page costs a Mac, measured in a Mac web view on GitHub's Mac.

Her words (7 December 2026): "As soon as I opened Ingenium, it started lagging and freezing inside of the app even when I am typing and
my macbook's fan is just on full blast because the app is overheating my device and I am only on the Homep page ... I want you to
investigate the cause of this issue all over the app and fix it at the root".

The page's own checks run in Chromium, which draws in software here and does not animate as a Mac does (WebKit and Core Animation).
This opens the page as the Mac app opens it (pywebview 6.2.1, a WKWebView that keeps its storage, the page served at the computer's
own address, the app's way of keeping big texts on disk behind window.pywebview.api) and counts, for each stage, the processor time of
the web view's processes (the page's own, its drawing and its storage) and of Python (the app's side):
  1. the first opening of a version: from the start until the apps it carries are kept (window.__ingBuiltin), with the page's stalls;
  2. Home while she is there (kept awake, nothing pressed), then with one part stilled at a time (the parts that run in the page's own
     process, the stars, the glass card's blur, everything), so each part's share is seen;
  3. typing in Home's box: how many frames the page missed while each key was drawn;
  4. Home at rest; 5. the second opening (nothing should be kept again).
Words only: nothing is photographed or published. Invented data; nothing is downloaded.

    python heat.py <out folder> <page folder> [page name]
"""
import functools
import http.server
import json
import os
import subprocess
import sys
import threading
import time

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out")
SITE = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else ".")
NAME = sys.argv[3] if len(sys.argv) > 3 else "ingenium.html"
LABEL = os.environ.get("HEAT_LABEL", "")
os.makedirs(OUT, exist_ok=True)
REPORT = open(os.path.join(OUT, "report%s.txt" % (("_" + LABEL) if LABEL else "")), "w", encoding="utf-8")
T0 = time.time()


def say(s):
    line = "[%6.1f] %s" % (time.time() - T0, s)
    REPORT.write(line + "\n")
    REPORT.flush()
    print(line, flush=True)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", 17953), functools.partial(Quiet, directory=SITE))
PORT = SERVER.server_address[1]
threading.Thread(target=SERVER.serve_forever, daemon=True).start()

BIG = os.path.join(OUT, "big")
os.makedirs(BIG, exist_ok=True)
BRIDGE = {"put": 0, "put_chars": 0, "get": 0, "get_chars": 0}


class Api:
    """The app's way of keeping big texts on disk (ingenium_app.py, _big_put and its kin), counted."""

    def big_put(self, bid, text):
        BRIDGE["put"] += 1
        BRIDGE["put_chars"] += len(text or "")
        with open(os.path.join(BIG, str(bid) + ".txt"), "w", encoding="utf-8") as fh:
            fh.write(text or "")
        return {"ok": True}

    def big_get(self, bid):
        BRIDGE["get"] += 1
        f = os.path.join(BIG, str(bid) + ".txt")
        if os.path.isfile(f):
            t = open(f, encoding="utf-8").read()
            BRIDGE["get_chars"] += len(t)
            return {"ok": True, "text": t}
        return {"ok": False}

    def big_del(self, bid):
        try:
            os.remove(os.path.join(BIG, str(bid) + ".txt"))
        except OSError:
            pass
        return True

    def big_gc(self, live):
        return True


def procs():
    """processor seconds so far of the web view's processes and of this Python, by kind"""
    out = subprocess.run(["ps", "-axo", "pid=,time=,rss=,command="], capture_output=True, text=True).stdout
    kinds = {}
    for line in out.splitlines():
        parts = line.split(None, 3)
        if len(parts) < 4:
            continue
        pid, tm, rss, cmd = parts
        if int(pid) == os.getpid():
            k = "python (the app's side)"
        elif "com.apple.WebKit.WebContent" in cmd:
            k = "WebContent (the page)"
        elif "com.apple.WebKit.GPU" in cmd:
            k = "GPU (drawing)"
        elif "com.apple.WebKit.Networking" in cmd:
            k = "Networking (storage)"
        elif cmd.rstrip().endswith("WindowServer") or "/WindowServer " in cmd:
            k = "WindowServer"
        else:
            continue
        sec = 0.0
        for piece in [tm]:
            d = 0
            if "-" in piece:
                d, piece = piece.split("-", 1)
            bits = [float(x) for x in piece.split(":")]
            while len(bits) < 3:
                bits.insert(0, 0.0)
            sec = int(d) * 86400 + bits[0] * 3600 + bits[1] * 60 + bits[2]
        a = kinds.setdefault(k, [0.0, 0])
        a[0] += sec
        a[1] = max(a[1], int(rss) // 1024)
    return kinds


def share(a, b, secs):
    """each kind's share of one core between two readings, and its memory"""
    res = {}
    for k in sorted(set(a) | set(b)):
        x = b.get(k, [0, 0])[0] - a.get(k, [0, 0])[0]
        res[k] = "%d%% (%d MB)" % (round(x / secs * 100), b.get(k, [0, 0])[1])
    return res


W = {"w": None}


def js(code, default=None):
    try:
        return W["w"].evaluate_js(code)
    except Exception as e:  # noqa: BLE001
        say("the page did not answer: %s" % str(e)[:160])
        return default


def wait(cond, secs, step=0.5):
    t = time.time()
    while time.time() - t < secs:
        if js(cond):
            return True
        time.sleep(step)
    return False


WATCH = """(function(){if(window.__heatOn)return 1;window.__heatOn=1;window.__heat={lag:[],gaps:0,frames:0};
var last=performance.now();setInterval(function(){var n=performance.now(),d=n-last-100;if(d>60)__heat.lag.push(Math.round(d));last=n;},100);
var pf=0;function f(t){if(pf){var g=t-pf;__heat.frames++;if(g>50)__heat.gaps++;}pf=t;requestAnimationFrame(f);}requestAnimationFrame(f);return 1;})()"""


def awake():
    js("try{IngStill.touched()}catch(e){};1")


def stage(label, secs, keep_awake=True):
    a = procs()
    t = time.time()
    while time.time() - t < secs:
        if keep_awake:
            awake()
        time.sleep(1.5)
    dt = time.time() - t
    b = procs()
    say("%-48s %s" % (label, json.dumps(share(a, b, dt))))


def style(css):
    js("(function(){var s=document.getElementById('heat-x');if(!s){s=document.createElement('style');s.id='heat-x';document.head.appendChild(s);}s.textContent=%s;return 1;})()" % json.dumps(css))
    time.sleep(1.5)


def run():
    time.sleep(1)
    say("macOS %s, pywebview %s" % (subprocess.run(["sw_vers", "-productVersion"], capture_output=True, text=True).stdout.strip(),
                                    getattr(__import__("webview"), "__version__", "?")))
    a = procs()
    t = time.time()
    if not wait("window.__ingReady===true", 300):
        say("the page never said it was ready")
        return
    say("ready after %.1f s" % (time.time() - t))
    js(WATCH)
    js("(function(){var x=[].slice.call(document.querySelectorAll('button')).find(function(e){return e.textContent.trim()==='Enter'&&e.offsetParent});if(x)x.click();try{tourEnd()}catch(e){}return 1})()")
    ok = wait("!!window.__ingBuiltin", 420, 1.0)
    dt = time.time() - t
    b = procs()
    st = js("JSON.stringify(window.__ingBuiltin||null)")
    lag = js("JSON.stringify((window.__heat||{}).lag||[])") or "[]"
    L = json.loads(lag)
    say("1. the first opening: the apps it carries kept after %.1f s (%s)" % (dt, "done" if ok else "not done"))
    say("   kept: %s" % st)
    say("   the page stalled %d times over 60 ms, %.1f s in all, the longest %d ms" % (len(L), sum(L) / 1000.0, max(L) if L else 0))
    say("   through the app's side: %s" % json.dumps(BRIDGE))
    say("   %s" % json.dumps(share(a, b, dt)))
    time.sleep(4)
    page = js("(function(){var p=[].slice.call(document.querySelectorAll('[id^=\"page-\"]')).filter(function(e){return e.offsetParent});return p.map(function(e){return e.id}).join(',')})()")
    say("2. Home while she is there (kept awake, nothing pressed); page shown: %s" % page)
    stage("   as it is", 30)
    style("svg *{animation-play-state:paused!important}")
    stage("   the drawings' inner motion stilled (seals, orbs)", 30)
    style("#page-home i{animation-play-state:paused!important}")
    stage("   the stars stilled", 30)
    style("#page-home .hx-next{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}")
    stage("   no blur behind the next-step card", 30)
    style("#page-home,#page-home *{animation-play-state:paused!important}")
    stage("   all of Home stilled", 30)
    style("*,*::before,*::after{animation-play-state:paused!important}")
    stage("   everything stilled", 30)
    style("")
    stage("   as it is (again)", 30)
    # 3. typing in Home's box, as she types
    box = js("(function(){var c=[].slice.call(document.querySelectorAll('#page-home textarea,#page-home input[type=text],textarea')).filter(function(e){return e.offsetParent});if(!c.length)return '';c[0].focus();return c[0].id||c[0].className||'a box'})()")
    if box:
        js("window.__heat.gaps=0;window.__heat.frames=0;window.__heat.lag=[];1")
        a = procs()
        t = time.time()
        word = "the quick brown fox jumps over the lazy dog "
        for i in range(120):
            ch = word[i % len(word)]
            js("(function(c){var e=document.activeElement;if(!e)return 0;e.dispatchEvent(new KeyboardEvent('keydown',{key:c,bubbles:true}));"
               "if('value' in e){e.value+=c;e.dispatchEvent(new InputEvent('input',{data:c,inputType:'insertText',bubbles:true}));}"
               "e.dispatchEvent(new KeyboardEvent('keyup',{key:c,bubbles:true}));return 1})(%s)" % json.dumps(ch))
            time.sleep(0.12)
        dt = time.time() - t
        b = procs()
        g = json.loads(js("JSON.stringify(window.__heat)") or "{}")
        say("3. typing 120 letters in %s: %d frames drawn, %d of them late (over 50 ms); the page stalled %d times over 60 ms; %s"
            % (box, g.get("frames", 0), g.get("gaps", 0), len(g.get("lag", [])), json.dumps(share(a, b, dt))))
        js("(function(){var e=document.activeElement;if(e&&'value' in e)e.value='';if(e)e.blur();return 1})()")
    else:
        say("3. no box to type in was found on Home")
    js("try{IngStill.now()}catch(e){};1")
    time.sleep(3)
    stage("4. Home at rest", 30, keep_awake=False)
    # 5. the second opening
    BRIDGE.update(put=0, put_chars=0, get=0, get_chars=0)
    a = procs()
    t = time.time()
    W["w"].load_url("http://127.0.0.1:%d/%s?again=1" % (PORT, NAME))
    time.sleep(3)
    wait("window.__ingReady===true", 300)
    js(WATCH)
    js("(function(){var x=[].slice.call(document.querySelectorAll('button')).find(function(e){return e.textContent.trim()==='Enter'&&e.offsetParent});if(x)x.click();try{tourEnd()}catch(e){}return 1})()")
    ok = wait("!!window.__ingBuiltin", 300, 1.0)
    dt = time.time() - t
    b = procs()
    L = json.loads(js("JSON.stringify((window.__heat||{}).lag||[])") or "[]")
    say("5. the second opening: %.1f s; kept: %s" % (dt, js("JSON.stringify(window.__ingBuiltin&&window.__ingBuiltin.states||null)")))
    say("   the page stalled %d times over 60 ms, %.1f s in all; through the app's side: %s; %s"
        % (len(L), sum(L) / 1000.0, json.dumps(BRIDGE), json.dumps(share(a, b, dt))))
    say("done")


def main():
    import webview
    store = os.path.join(OUT, "store")
    os.makedirs(store, exist_ok=True)
    W["w"] = webview.create_window("Ingenium", url="http://127.0.0.1:%d/%s" % (PORT, NAME), width=1440, height=900, js_api=Api())

    def go():
        try:
            run()
        except Exception as e:  # noqa: BLE001
            say("the probe stopped: %r" % e)
        finally:
            REPORT.close()
            try:
                W["w"].destroy()
            except Exception:
                pass
            os._exit(0)

    webview.start(go, private_mode=False, storage_path=store)


if __name__ == "__main__":
    main()
