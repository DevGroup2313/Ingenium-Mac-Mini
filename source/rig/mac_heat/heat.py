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
# HEAT_MOTION=normal: the page is served and run as on a Mac whose Reduce motion is off (GitHub's Mac has it on, so the third probe found
# Home nearly still: the seals' parts, the orbs and the stars are stilled under reduced motion). The page's own words for reduced motion
# are turned into a size no window has, in its styles and in its scripts, so it moves as it moves for her.
MOTION = os.environ.get("HEAT_MOTION", "system")
# HEAT_PLAN=v3: Home's parts stilled one at a time, the graphics chip's motions too (modules/r306.js), in place of the seal's kinds
PLAN = os.environ.get("HEAT_PLAN", "seal")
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

    def do_GET(self):
        if MOTION == "normal" and self.path.split("?")[0].lstrip("/") == NAME:
            data = neutral_page()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        return super().do_GET()


_NEUTRAL = {}
RM = [(rb"\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)", b"(min-width: 99999px)"),
      (rb"\(\s*prefers-reduced-motion\s*:\s*no-preference\s*\)", b"(min-width: 0px)"),
      (rb"\(\s*prefers-reduced-motion\s*\)", b"(min-width: 99999px)")]


def neutral_page():
    """the page with its words for reduced motion turned into a size no window has (styles and scripts alike)"""
    if "b" not in _NEUTRAL:
        import re as _re
        data = open(os.path.join(SITE, NAME), "rb").read()
        n = 0
        for pat, rep in RM:
            data, k = _re.subn(pat, rep, data)
            n += k
        _NEUTRAL["b"] = data
        _NEUTRAL["n"] = n
    return _NEUTRAL["b"]


# The Mac app's own address (17953). The candidate is served at another (HEAT_PORT=17954): a page's storage is kept by its address, so
# the candidate starts from an empty store, as the released page did, and the two first openings can be set side by side.
SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", int(os.environ.get("HEAT_PORT", "17953"))), functools.partial(Quiet, directory=SITE))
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

MOTION_JS = r"""(function(){try{var mm=window.matchMedia;if(!mm||window.__heatMM)return;window.__heatMM=1;
window.__heatRealReduce=mm.call(window,'(prefers-reduced-motion: reduce)').matches;
window.matchMedia=function(q){q=String(q);if(/prefers-reduced-motion/.test(q)){q=q.replace(/\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)/g,'(min-width: 99999px)')
.replace(/\(\s*prefers-reduced-motion\s*:\s*no-preference\s*\)/g,'(min-width: 0px)').replace(/\(\s*prefers-reduced-motion\s*\)/g,'(min-width: 99999px)');}
return mm.call(window,q);};}catch(e){}})();"""
REAL_JS = r"""(function(){try{if(window.__heatRealReduce===undefined)window.__heatRealReduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){}})();"""

# the page's timers and frames, counted by where they were set (a script the web view runs before any of the page's own)
COUNT = r"""(function(){if(window.__heatT)return;var H=window.__heatT={on:false,t:{},r:{}};
function site(){var s=(new Error().stack||'').split('\n');return s.slice(2,4).map(function(x){return x.replace(/^.*?@/,function(m){return m;}).replace(/https?:\/\/[^\/]+\/[^:]*?([^\/:]+):(\d+):(\d+)/,'$1:$2:$3').slice(0,90);}).join(' < ');}
function add(o,k){o[k]=(o[k]||0)+1;}
var st=window.setTimeout,si=window.setInterval,ra=window.requestAnimationFrame;
window.setTimeout=function(f,d){if(H.on)add(H.t,'T'+(d|0)+' '+site());return st.apply(window,arguments);};
window.setInterval=function(f,d){var k='I'+(d|0)+' '+site(),g=f,a=[].slice.call(arguments);a[0]=function(){if(H.on)add(H.t,k);return typeof g==='function'?g.apply(this,arguments):undefined;};return si.apply(window,a);};
window.requestAnimationFrame=function(cb){if(H.on)add(H.r,'R '+((cb&&cb.name)||'')+' '+site());return ra.call(window,cb);};})();"""


def inject():
    """the counting script, given to the web view before the page is opened (pywebview's own web view, through PyObjC)"""
    try:
        import WebKit
        from webview.platforms.cocoa import BrowserView
        done = []
        for bv in list(BrowserView.instances.values()):
            ucc = bv.webview.configuration().userContentController()
            src = (MOTION_JS if MOTION == "normal" else REAL_JS) + COUNT
            ucc.addUserScript_(WebKit.WKUserScript.alloc().initWithSource_injectionTime_forMainFrameOnly_(src, 0, True))
            done.append(1)
        say("the counting script is in place (%d web view)" % len(done))
    except Exception as e:  # noqa: BLE001
        say("the counting script could not be put in place: %r" % e)


def counted(label, secs, keep_awake=True):
    """the page's timers and frames for secs, by where they were set, the most frequent first"""
    js("if(window.__heatT){__heatT.t={};__heatT.r={};__heatT.on=true;};1")
    a = procs()
    t = time.time()
    while time.time() - t < secs:
        if keep_awake:
            awake()
        time.sleep(1.5)
    dt = time.time() - t
    b = procs()
    r = json.loads(js("(function(){if(!window.__heatT)return 'null';__heatT.on=false;return JSON.stringify({t:__heatT.t,r:__heatT.r});})()") or "null") or {}
    say("%s: %s" % (label, json.dumps(share(a, b, dt))))
    for kind in ("t", "r"):
        items = sorted((r.get(kind) or {}).items(), key=lambda x: -x[1])[:18]
        for k, n in items:
            say("     %5.1f/s  %s" % (n / dt, k[:170]))


CENSUS = r"""(function(){var an=document.getAnimations?document.getAnimations().filter(function(a){return a.playState==='running';}):[];
function vis(e){try{var r=e.getBoundingClientRect();if(r.width<1||r.height<1||r.bottom<0||r.top>innerHeight)return false;var c=getComputedStyle(e);return c.visibility!=='hidden'&&c.display!=='none';}catch(x){return false;}}
function where(e){var p=e.closest&&e.closest('[id^="page-"]');var x=e;while(x&&x.parentElement&&x.parentElement!==document.body)x=x.parentElement;
  return (p?p.id:'-')+' / '+(x?(x.tagName.toLowerCase()+(x.id?'#'+x.id:'')+(typeof x.className==='string'&&x.className?'.'+x.className.trim().split(/\s+/)[0]:'')):'?');}
var g={};an.forEach(function(a){var e=a.effect&&a.effect.target;if(!e)return;var pr='';try{var f=a.effect.getKeyframes();var s={};f.forEach(function(k){for(var p in k)if(['offset','computedOffset','easing','composite'].indexOf(p)<0)s[p]=1;});pr=Object.keys(s).join(',');}catch(x){}
  var k=(a.animationName||a.transitionProperty||'anim')+(a.effect.pseudoElement||'')+' ['+pr+'] '+e.tagName.toLowerCase()+(e.ownerSVGElement?' (in svg)':'')+' '+(vis(e)?'seen':'unseen')+' @ '+where(e);g[k]=(g[k]||0)+1;});
return JSON.stringify({running:an.length,groups:Object.keys(g).sort(function(a,b){return g[b]-g[a];}).map(function(k){return g[k]+'x '+k;})});})()"""


# The kinds of motion the page uses, each alone (see the stage "kind: ...")
KCSS = r"""
@keyframes hkRot{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}
@keyframes hkVar{from{transform:rotate(0deg) translateZ(calc(var(--hk) * 0))}to{transform:rotate(360deg) translateZ(calc(var(--hk) * 0))}}
@keyframes hkOp{0%,100%{opacity:.2}50%{opacity:1}}
@keyframes hk3d{0%,100%{transform:rotateY(-18deg) rotateX(5deg)}50%{transform:rotateY(18deg) rotateX(-5deg)}}
@keyframes hkRing{0%{transform:scale(1);opacity:1}70%{transform:scale(2.2);opacity:0}100%{transform:scale(2.2);opacity:0}}
#heatk,#heatk *,#heatk *::before,#heatk *::after{animation-play-state:running!important}
#heatk .hk-after{position:relative;display:block;width:12px;height:12px;border-radius:50%;background:#c9a54a}
#heatk .hk-after::after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid #c9a54a;animation:hkRing 2.4s ease-out infinite}
#heatk i{position:absolute;width:2px;height:2px;border-radius:50%;background:#c9a54a;animation:hkOp 5s ease-in-out infinite}
"""
_SQ = '<span style="display:block;width:20px;height:20px;background:#c9a54a;animation:%s"></span>'
_SVG = '<svg width="40" height="40" viewBox="0 0 40 40"%s><g%s><rect x="10" y="10" width="20" height="20" fill="#c9a54a"/></g></svg>'
KINDS = [
    ("a plain turn (a key's glyph, transform)", _SQ % "hkRot 4s linear infinite"),
    ("a turn with a CSS variable in its keyframes", _SQ.replace("display:block", "--hk:10px;display:block") % "hkVar 4s linear infinite"),
    ("a turn in steps (steps(60))", _SQ % "hkRot 4s steps(60) infinite"),
    ("a turn inside an SVG drawing (its g)", _SVG % ("", ' style="transform-origin:20px 20px;animation:hkRot 4s linear infinite"')),
    ("a breath inside an SVG drawing (a circle's opacity)",
     '<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="10" fill="#c9a54a" style="animation:hkOp 4s ease-in-out infinite"/></svg>'),
    ("the whole SVG drawing turned (the svg element itself)", _SVG % (' style="animation:hkRot 4s linear infinite"', "")),
    ("an SVG drawing turned by the key round it (span)",
     '<span style="display:block;width:40px;height:40px;animation:hkRot 4s linear infinite">' + _SVG % ("", "") + "</span>"),
    ("a 3D sway (preserve-3d)",
     '<span style="display:block;width:40px;height:40px;perspective:200px"><span style="display:block;width:100%;height:100%;'
     'transform-style:preserve-3d;animation:hk3d 7s ease-in-out infinite"><span style="display:block;width:20px;height:20px;'
     'background:#c9a54a;transform:translateZ(5px)"></span></span></span>'),
    ("a ring on ::after (the status dot's kind)", '<span class="hk-after"></span>'),
    ("70 twinkling dots (opacity, Home's stars' kind)",
     "".join('<i style="left:%dpx;top:%dpx;animation-delay:-%.1fs"></i>' % ((k * 37) % 118, (k * 23) % 58, (k * 0.71) % 5) for k in range(70))),
]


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


WATCH = """(function(){var H=window.__heat||(window.__heat={lag:[],gaps:0,frames:0});if(H.iv)return 1;
var last=performance.now();H.iv=setInterval(function(){var n=performance.now(),d=n-last-100;if(d>60)H.lag.push(Math.round(d));last=n;},100);
var pf=0;H.live=true;function f(t){if(!H.live)return;if(pf){var g=t-pf;H.frames++;if(g>50)H.gaps++;}pf=t;requestAnimationFrame(f);}requestAnimationFrame(f);
H.stop=function(){H.live=false;clearInterval(H.iv);H.iv=0;};return 1;})()"""
# the probe's own counter draws a frame each time the screen does: it is stopped while Home and the rest are counted, so only the
# page's own work is counted there
UNWATCH = "(function(){var H=window.__heat;if(H&&H.stop)H.stop();return 1;})()"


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



def seal_stages():
    """the second and third probes' stages: Home's parts stilled one at a time, the seal taken apart, and the kinds of motion"""
    stage("   as it is", 25)
    # The first probe stilled one part at a time and nothing changed until all was stilled. So here everything is stilled but one
    # part: if a single small motion (the bell alone) costs as much as all of them, the cost is the page's own work for each frame,
    # not any one drawing.
    P = "{animation-play-state:paused!important}"

    def only(sel, also=""):
        n = ":not(%s):not(%s *)" % (sel, sel)
        return "*%s,*%s::before,*%s::after%s %s" % (n, n, n, P, (also + P) if also else "")

    style("*,*::before,*::after" + P)
    stage("   nothing moving", 25)
    style(only("#fabBell"))
    stage("   only the bell moving (one small motion)", 25)
    style(only(".topbar"))
    stage("   only the top bar moving (its logo, the status dot)", 25)
    style(only(".rail-btn"))
    stage("   only the side keys moving (bell, look, timer, note)", 25)
    style(only("#page-home i"))
    stage("   only Home's stars moving", 25)
    style(only("#page-home svg *"))
    stage("   only the motion inside Home's drawings (in svg)", 25)
    style(only("#page-home", "#page-home i,#page-home svg *"))
    stage("   only Home's other motion (not its stars or drawings)", 25)
    # The second probe found the cost in the top bar (WebContent about 23 per cent, WindowServer about 10, as much as the whole
    # page). The top bar holds the seal (layered in depth, modules/r104.js) and the status lights. Here the seal is taken apart:
    # each of its motions alone, and two cheaper forms of it, so the fix is chosen by what the Mac counts.
    def running(sels, extra=""):
        return "*,*::before,*::after" + P + " " + ",".join(sels) + "{animation-play-state:running!important} " + extra
    SEAL = "#brandSealBtn"
    NOTSEAL = ",".join("*:not(%s):not(%s *)%s" % (SEAL, SEAL, x) for x in ("", "::before", "::after")) + P
    LIFT = "@keyframes heatLift{0%,50%,100%{transform:translateZ(0)}25%,75%{transform:translateZ(2.38px)}}"
    TURNS = ("@keyframes heatCounter{0%{rotate:0deg}100%{rotate:-360deg}}"
             "@keyframes heatEngine{0%{rotate:0deg}22%{rotate:90deg}44%{rotate:180deg}66%{rotate:270deg}88%{rotate:360deg}100%{rotate:360deg}}"
             "@keyframes heatBeat{0%,100%{scale:1}14%{scale:1.18}28%{scale:1.04}42%{scale:1.12}56%{scale:1}}"
             "@S .seal-counter,@S .seal-spin,@S .seal-heart,@S .s4-breath{animation:none!important}"
             "@S .isl-ring>svg{animation:heatLift 7s ease-in-out infinite,heatCounter 12.8s linear infinite!important}"
             "@S .isl-star>svg{animation:heatEngine 13s cubic-bezier(.45,.05,.55,.95) infinite!important}"
             "@S .isl-heart>svg{animation:heatBeat 5s ease-in-out infinite!important}").replace("@S", SEAL)
    for label, css in [
        ("only the seal moving (all its motions)", running([SEAL, SEAL + " *", SEAL + " *::before", SEAL + " *::after"])),
        ("only the status lights moving", running(["#topTools *", "#topTools *::before", "#topTools *::after"])),
        ("the seal: its sway alone (no part moving inside)", running([SEAL + " .isl-idle"])),
        ("the seal: the ring's lift alone (keyframes with var())", running([SEAL + " .isl-ring>svg"])),
        ("the seal: the ring's lift alone, fixed keyframes", running([SEAL + " .isl-ring>svg"], LIFT + SEAL + " .isl-ring>svg{animation-name:heatLift!important}")),
        ("the seal: its drawings' own parts alone (in svg)", running([SEAL + " svg *"])),
        ("the seal: its drawings' parts alone, no shadows", running([SEAL + " svg *"], SEAL + " svg," + SEAL + " svg *{filter:none!important}")),
        ("the seal: its drawings' parts alone, flat", running([SEAL + " svg *"], SEAL + " *{transform-style:flat!important}" + SEAL + " .isl{perspective:none!important}")),
        ("the seal whole, lift with fixed keyframes", SEAL + " .isl-ring>svg{animation-name:heatLift!important}" + LIFT + NOTSEAL),
        ("the seal whole, its parts turned as layers", LIFT + TURNS + NOTSEAL),
    ]:
        style(css)
        stage("   " + label, 25)
    # Each kind of motion alone, in a small corner of this page, everything else stilled: which kinds a Mac moves by itself (its
    # drawing layers) and which the page must work out again for each frame. Gold squares, 20 to 40 pixels, invented for the probe.
    if os.environ.get("HEAT_KINDS", "1") == "1":
        style("*,*::before,*::after" + P + KCSS)
        for label, html in KINDS:
            js("(function(h){var d=document.getElementById('heatk');if(!d){d=document.createElement('div');d.id='heatk';"
               "d.style.cssText='position:fixed;left:8px;bottom:8px;z-index:2147483646;pointer-events:none;width:120px;height:60px';"
               "document.body.appendChild(d);}d.innerHTML=h;return 1;})(%s)" % json.dumps(html))
            stage("   kind: " + label, 20)
        js("(function(){var d=document.getElementById('heatk');if(d)d.remove();return 1;})()")


STATE = r"""JSON.stringify({realReduce:window.__heatRealReduce,pageReduce:matchMedia('(prefers-reduced-motion: reduce)').matches,
motion:document.body.getAttribute('data-motion'),vendor:navigator.vendor,gc:!!window.IngSealGC,
seal:window.IngSealGC?IngSealGC.state():null,drifts:window.IngSealGC?IngSealGC.drifts():null})"""
# each running motion by name, what it moves, its easing, and whether the page's own style (css) or a script (js) moves it
CENSUS3 = r"""(function(){var an=document.getAnimations?document.getAnimations().filter(function(a){return a.playState==='running';}):[];
function vis(e){try{var r=e.getBoundingClientRect();if(r.width<1||r.height<1||r.bottom<0||r.top>innerHeight)return false;var c=getComputedStyle(e);return c.visibility!=='hidden'&&c.display!=='none';}catch(x){return false;}}
function where(e){var p=e.closest&&e.closest('[id^="page-"]');var x=e;while(x&&x.parentElement&&x.parentElement!==document.body)x=x.parentElement;
  return (p?p.id:'-')+' / '+(x?(x.tagName.toLowerCase()+(x.id?'#'+x.id:'')+(typeof x.className==='string'&&x.className?'.'+x.className.trim().split(/\s+/)[0]:'')):'?');}
var g={};an.forEach(function(a){var e=a.effect&&a.effect.target;if(!e)return;var pr='',ez='';try{var f=a.effect.getKeyframes();var s={},z={};f.forEach(function(k){for(var p in k)if(['offset','computedOffset','easing','composite'].indexOf(p)<0)s[p]=1;if(k.easing)z[k.easing]=1;});
  pr=Object.keys(s).join(',');z[a.effect.getTiming().easing]=1;ez=Object.keys(z).filter(function(x){return x!=='linear';}).join('/')||'linear';}catch(x){}
  var css=a.animationName!==undefined||a.transitionProperty!==undefined;
  var k=(css?'css ':'js ')+(a.animationName||a.transitionProperty||'')+(a.effect.pseudoElement||'')+' ['+pr+'] '+ez+' '+e.tagName.toLowerCase()+(e.ownerSVGElement?' (in svg)':'')+' '+(vis(e)?'seen':'unseen')+' @ '+where(e);g[k]=(g[k]||0)+1;});
return JSON.stringify({running:an.length,groups:Object.keys(g).sort(function(a,b){return g[b]-g[a];}).map(function(k){return g[k]+'x '+k;})});})()"""
# the motions scripts move (the graphics chip's, modules/r306.js) held: those outside sel (inside=false) or inside it (inside=true)
HOLD = r"""(function(sel,inside){var n=0;document.getAnimations().forEach(function(a){if(a.animationName!==undefined||a.transitionProperty!==undefined)return;
  var t=a.effect&&a.effect.target,m=!!(sel&&t&&t.closest&&t.closest(sel)),hold=inside?m:!m;
  if(!hold){if(a.__heatHeld){a.__heatHeld=0;try{a.play();}catch(e){}}return;}
  if(a.playState==='running'){a.pause();a.__heatHeld=1;}if(a.__heatHeld)n++;});return n;})(%s,%s)"""
FREE = r"""(function(){var n=0;document.getAnimations().forEach(function(a){if(a.__heatHeld){a.__heatHeld=0;try{a.play();}catch(e){}n++;}});return n;})()"""


def stage3(label, css, hold, secs=25):
    """one stage of v3: the page's styles stilled but sel (css), the scripts' motions held as asked (hold: None, or (sel, inside))"""
    style(css)
    js(FREE)
    code = (HOLD % (json.dumps(hold[0]), "true" if hold[1] else "false")) if hold else None
    held = js(code) if code else 0
    a = procs()
    t = time.time()
    while time.time() - t < secs:
        awake()
        if code:
            js(code)
        time.sleep(1.5)
    dt = time.time() - t
    b = procs()
    say("%-56s %s%s" % (label, json.dumps(share(a, b, dt)), ("  (%s held)" % held) if code else ""))


def v3_home():
    """Home under motion as she has it: everything, nothing, then one part at a time, the graphics chip's motions held with the rest"""
    say("   the page's state: %s" % js(STATE))
    cz = json.loads(js(CENSUS3) or "{}")
    say("   every motion running (%s): css or js, its name, what it moves, its easing, where:" % cz.get("running"))
    for line in (cz.get("groups") or [])[:60]:
        say("     " + line[:220])
    P = "{animation-play-state:paused!important}"

    def only(sel):
        n = ":not(%s):not(%s *)" % (sel, sel)
        return "*%s,*%s::before,*%s::after%s" % (n, n, n, P)

    def but(sel):
        return "%s,%s *,%s *::before,%s *::after%s" % (sel, sel, sel, sel, P)

    ALL = "*,*::before,*::after" + P
    for label, css, hold in [
        ("   as it is", "", None),
        ("   nothing moving", ALL, ("", False)),
        ("   only the top bar moving (its seal, the status dots)", only(".topbar"), (".topbar", False)),
        ("   only the seals' parts (on the graphics chip)", ALL, (".isl", False)),
        ("   only Home's orbs moving (their sway, lift and drift)", only("#page-home .oxo"), ("#page-home .oxo", False)),
        ("   only Home's stars moving", only("#page-home .ox-stars"), ("#page-home .ox-stars", False)),
        ("   only the side keys moving (bell, look, timer, note)", only(".rail-btn"), (".rail-btn", False)),
        ("   everything but Home's orbs", but("#page-home .oxo"), ("#page-home .oxo", True)),
        ("   as it is, again", "", None),
    ]:
        stage3(label, css, hold)
    style("")
    js(FREE)


def run():
    time.sleep(1)
    from PyObjCTools import AppHelper
    AppHelper.callAfter(inject)
    time.sleep(1.5)
    W["w"].load_url("http://127.0.0.1:%d/%s" % (PORT, NAME))
    time.sleep(2)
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
    js(UNWATCH)
    time.sleep(4)
    page = js("(function(){var p=[].slice.call(document.querySelectorAll('[id^=\"page-\"]')).filter(function(e){return e.offsetParent});return p.map(function(e){return e.id}).join(',')})()")
    say("2. Home while she is there (kept awake, nothing pressed); page shown: %s" % page)
    cz = json.loads(js(CENSUS) or "{}")
    say("   the animations running (%s), by name, what they move, where:" % cz.get("running"))
    for line in (cz.get("groups") or [])[:40]:
        say("     " + line[:200])
    if PLAN == "v3":
        v3_home()
    else:
        seal_stages()
    style("")
    counted("   as it is, the timers and frames (awake)", 25)
    # 3. typing in Home's box, as she types
    box = js("(function(){var c=[].slice.call(document.querySelectorAll('#page-home textarea,#page-home input[type=text],textarea')).filter(function(e){return e.offsetParent});if(!c.length)return '';c[0].focus();return c[0].id||c[0].className||'a box'})()")
    if box:
        js("window.__heat=window.__heat||{};window.__heat.gaps=0;window.__heat.frames=0;window.__heat.lag=[];1")
        js(WATCH)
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
        js(UNWATCH)
    else:
        say("3. no box to type in was found on Home")
    js("try{IngStill.now()}catch(e){};1")
    time.sleep(3)
    counted("4. Home at rest, the timers and frames", 30, keep_awake=False)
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
    W["w"] = webview.create_window("Ingenium", html="<!doctype html><title>Ingenium</title>", width=1440, height=900, js_api=Api())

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
