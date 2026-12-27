"""The Offline Project's master demonstration: one site whose opening is the master seal (its layered depth swaying, each
quarter moving as its own app's seal moves), and whose four seals open the four apps' live demonstrations.

The owner's words (18 October 2026): "I want the master shield seal to open up the site with its layered depth swaying 3D
animation and as well as the apps own animations inside of their quadrants [...] I want to be able to click on each app's
seal inside of the master seal quadrant and have that open up the page that shows that app's live demonstration demo."
And: "I want a live interactive preview of the master Offline Project demo so I can [see] everything before you ship."

What it writes, into OUT_DIR:
  index.html                      the site (site.html beside this file): the hall with the crest, the four rooms, the devices
  assets/seals/<app>[N].png       the four seals by day and night, taken from the approved preview of the master seal
  assets/icons/                   the master shield as the site's icon (favicon.ico, 32 and 192 pixel PNGs, the phone's home-screen icon)
  assets/devices/<device>_<day|night>.jpg   the crest on each device, from the owner's images
  apps/<slug>.html                each app's live demonstration, as it is, with two things added at the top of its page:
                                  its character set, and a shim that keeps its storage in a corner of its own (op:<app>:),
                                  because the four now share one web address, and Carpe Diem and the Forge use the same names.
                                  The shim also stops a service worker from being installed: one app's worker would answer
                                  for the others.
  A page larger than --max-file (the private preview's limit is 16 MB a file) is written as a small page that loads
  its parts (apps/<slug>.partN.js) and writes them into itself, so the app runs exactly as it is.

The owner's words, on the approved preview: "I only want the committee tour features for Carpe Diem and I want an alternate
version of the Offline project that does not have Inkwell." So --cd-sample is optional (the site gives Carpe Diem's room the
Committee demo alone), and so is --inkwell: without it the site has three rooms, the words say three, and the devices,
whose pictures show all four seals, stay out. The owner's words (19 October 2026): "For the master shield seal alternative
with no Inkwell. I want you to entirely remove the fourth quadrant and only have it turn into one in the bottom and two at
the top". So its crest has three fields: Carpe Diem and The Forge above, Ingenium alone across the foot, and the gilt cross
is a T. Its icons are drawn from that crest (--shield).

--mode preview  writes index.html without its document skeleton (the Artifact host adds one); each app travels as script
                parts (apps/<slug>.partN.js), which any viewer that runs the page can load, read as files where it can
--mode site     writes a whole document, for a web host such as GitHub Pages, and splits a page only when it is larger than
                the host takes (over 95 MB: GitHub refuses a file over 100 MB), as the preview does (27 December 2026); with
                its manifest and offline keeper (sw.js) it installs as a web app and opens offline once visited
--mode app      writes "OUT_DIR/The Offline Project.html": one self-contained file, every app (and Inkwell's word lists, styles
                and PDF reader) compressed inside it, that opens on any device with no connection and nothing beside it

The owner's words (25 October 2026), and what each asks of the build:
  "The app title when installed must be written like the other apps": the one-file app is "The Offline Project.html" (no
     underscores), and the installed web app, the phone's home screen and the browser all name it The Offline Project.
  "I want the current shield master seal with the gold book to be the app's icon and not the one with the white book emoji
     since that is a much earlier design": the icons are drawn from the master seal (../../build/master_seal.json, by day),
     its shield without the ribbon; the preview's older shield (its REF picture) is no longer used.
  "There is also no way back to the main page when I click the 'Open on its own'": each app's page carries a small key,
     shown only when the page is opened on its own (never inside the hall's frame), back to the hall.
  "Add a loading page telling the user the page is still being painted": the site.html side, with the shield drawn here.

The owner's words (26 and 27 December 2026), on the new page (site_src/, joined into site.html by site_src/assemble.py):
  "I approve of the preview, please build it into the apps": the hall for doctoral committees, the seals still until the pointer
     comes to them and popped out under it (her signature lift), one slim bar for Author, the language and the light, Clavis in
     the crest's orbit with a room of its own (--clavis), and Phaistos's Phi beside Ingenium;
  "Absent; only my own copies carry it" (the Author Studio, her answer H2): every build leaves the studio out (its script and its
     styles, between their markers) unless --author is given, for a copy of her own; BUILD.author says which;
  the loading page wears the shield by Day and by Night (the night shield in place of LOADSEALN); every seal's picture comes from
     seals/ beside this script: the four struck seals by Day and by Night (as the approved preview of the master seal gave them, so
     --seal is no longer needed; given, its seals are used instead) and the objects' seals (Clavis's astrolabe by Day and by Night,
     Phaistos's Phi).

usage: build_master_demo.py --images DIR [--seal SEAL_PREVIEW.html] [--cd-sample F] [--cd-committee F] --forge-demo F
                            --ingenium F [--inkwell F [--inkwell-vendor DIR]] [--clavis F] [--author] --out DIR
                            [--mode preview|site|app] [--max-file BYTES]"""
import argparse, base64, gzip, hashlib, io, json, os, re, shutil

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
for a in ("images", "forge-demo", "ingenium", "out"):
    ap.add_argument("--" + a, required=True)
ap.add_argument("--seal", help="the approved preview of the master seal (its seals kept beside the page; the page draws them itself)")
ap.add_argument("--clavis", help="Clavis's page (left out: Clavis's seal leads to its card, with no room)")
ap.add_argument("--author", action="store_true", help="a copy of the owner's own: the Author Studio stays in (left out: it is taken out)")
ap.add_argument("--cd-committee", help="Carpe Diem's Committee demo (since 1 November 2026 the site shows its Public sample, --cd-sample)")
ap.add_argument("--cd-sample", help="Carpe Diem's Public sample, offered beside the Committee demo (left out: the Committee demo alone)")
ap.add_argument("--inkwell", help="Inkwell's page (left out: the site of three apps)")
ap.add_argument("--inkwell-vendor", help="Inkwell's vendor folder (its word lists, citation styles and PDF reader), copied to apps/vendor")
ap.add_argument("--mode", choices=("preview", "site", "app"), default="preview")
ap.add_argument("--shield-night", help="the same shield as the site shows it by night (shield_shot.js ... night), for the icon a dark "
                "page or device shows; left out: the master seal by night (build/master_seal.json)")
ap.add_argument("--shield", help="a picture of the shield for the site's icons, in place of the preview's (the site without Inkwell gives its own,"
                " three fields, drawn by shield_shot.js from its crest)")
ap.add_argument("--max-file", type=int, default=None)
A = ap.parse_args()
if not (A.cd_sample or A.cd_committee):
    raise SystemExit("give Carpe Diem's Public sample (--cd-sample), its Committee demo (--cd-committee), or both")
if A.inkwell_vendor and not A.inkwell:
    raise SystemExit("--inkwell-vendor is for a site that carries Inkwell")
MAX = A.max_file if A.max_file is not None else (15000000 if A.mode == "preview" else 0)
if A.mode != "preview":
    MAX = 0
# 27 December 2026: a web host takes no file over 100 MB (GitHub refuses one in a push), and The Forge 673's demonstration carrying
# Ingenium 8.94's demo edition is 122 MB. In site mode a page over HOST_MAX travels in parts, as in the preview: its loader stands at
# apps/<slug>.html, so a room's frame and "Open on its own" open it as they open any page, and the keeper keeps each part as it comes.
HOST_MAX = 95000000 if A.mode == "site" else 0
INSIDE = []  # the one-file app: each app's page, compressed, in a block of the page
OUT = A.out
for d in ("assets/seals", "assets/devices", "apps"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
OUTSIDE = re.compile(r"<script[^>]+src=[\"']https?://[^\"']*(claude\.ai|claudeusercontent\.com)", re.I)

# 1. THE SEALS, from the approved preview of the master seal (its FLAT table of the four seals, day and night)
FLAT = {}
if A.seal:
    seal_src = open(A.seal, encoding="utf-8").read()
    m = re.search(r"var FLAT = (\{.*?\});", seal_src, re.S)
    if not m:
        raise SystemExit("the preview of the master seal does not hold its table of seals (var FLAT)")
    FLAT = json.loads(m.group(1))
IMG = {"seals": {}, "devices": {}}
# the objects' seals (Clavis's astrolabe by Day and by Night, Phaistos's Phi): pictures beside this script, kept beside the page and
# inside it (the one-file app has nothing beside it)
# and the four struck seals by Day and by Night, which the crest wears in its quarters, from the same folder when no preview is given
ROUND = ("cd", "cdN", "forge", "forgeN", "ingenium", "ingeniumN", "inkwell", "inkwellN")
for k in ("clavis", "clavisN", "phaistos") + (() if FLAT else ROUND):
    im = Image.open(os.path.join(HERE, "seals", k + ".png")).convert("RGBA")
    if max(im.size) > 640:
        im.thumbnail((640, 640), Image.LANCZOS)
    im.save(os.path.join(OUT, "assets/seals/%s.png" % k), optimize=True)
    buf = io.BytesIO(); im2 = im.copy(); im2.thumbnail((512, 512), Image.LANCZOS); im2.save(buf, "WEBP", quality=92, method=6)
    IMG["seals"][k] = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
for k in (("cd", "cdN", "forge", "forgeN", "ingenium", "ingeniumN", "inkwell", "inkwellN") if FLAT else ()):
    v = FLAT.get(k, "")
    if not v.startswith("data:image/png;base64,"):
        raise SystemExit("the seal %s is missing from the preview" % k)
    im = Image.open(io.BytesIO(base64.b64decode(v.split(",", 1)[1]))).convert("RGBA")
    if im.size[0] > 640:
        im = im.resize((640, 640), Image.LANCZOS)
    im.save(os.path.join(OUT, "assets/seals/%s.png" % k), optimize=True)
    # the same seal inside the page itself (a viewer that cannot reach the files beside the page still shows it)
    buf = io.BytesIO(); im.resize((512, 512), Image.LANCZOS).save(buf, "WEBP", quality=92, method=6)
    IMG["seals"][k] = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")

# 1b. THE SITE'S ICON, the master shield (the owner's words, 18 October 2026: "I want for the master shield to be the website
#     url icon"; 25 October 2026: "the current shield master seal with the gold book"): the master seal by day, as Ingenium
#     keeps it (build/master_seal.json), its shield without the ribbon, which stays legible at the size of a browser tab, for
#     the tab, the address bar, bookmarks, a phone's home screen and the loading page


def master_shield(when="day"):
    d = json.load(open(os.path.join(HERE, "..", "..", "build", "master_seal.json"), encoding="utf-8"))
    im = Image.open(io.BytesIO(base64.b64decode(d[when]["b64"]))).convert("RGBA")
    W, H = im.size
    px = im.load()
    # the shield narrows to its tip; the ribbon below it is wider at once: the first row much wider than the one above it
    span = []
    for y in range(H):
        xs = [x for x in range(W) if px[x, y][3] > 40]
        span.append((min(xs), max(xs)) if xs else None)
    cut, tip = None, None
    for y in range(H // 2, H):
        a, b = span[y - 1], span[y]
        if a and b and (b[1] - b[0]) > 2 * (a[1] - a[0]) + 20:
            cut, tip = y, a
            break
    if cut is None:
        raise SystemExit("master_seal.json: the foot of the shield was not found")
    # below that row only the tip of the shield stays: it narrows by about two pixels a row on each side
    for y in range(cut, H):
        k = y - cut + 1
        lo, hi = tip[0] + 2 * k, tip[1] - 2 * k
        for x in range(W):
            if not (lo <= x <= hi and y < cut + 8):
                px[x, y] = (0, 0, 0, 0)
    return im.crop(im.getbbox())


def picture(path):
    """a photographed shield (shield_shot.js), cut to what can be seen: its faint shadow, and any speck below its tip that a
    glow of the crest leaves there (the night crest of four fields has one), left out"""
    im = Image.open(path).convert("RGBA")
    seen = im.getchannel("A").point(lambda a: 255 if a > 40 else 0)
    W, H = seen.size
    for y in range(H // 2, H):  # the first empty row below the middle is the foot of the shield
        if seen.crop((0, y, W, y + 1)).getbbox() is None:
            im, seen = im.crop((0, 0, W, y)), seen.crop((0, 0, W, y))
            break
    return im.crop(seen.getbbox())


SHIELD = picture(A.shield) if A.shield else master_shield("day")
SHIELD_NIGHT = picture(A.shield_night) if A.shield_night else master_shield("night")
os.makedirs(os.path.join(OUT, "assets/icons"), exist_ok=True)


def shield_square(n, pad=0.0, bg=None, night=False):
    sh = SHIELD_NIGHT if night else SHIELD
    c = Image.new("RGBA", (n, n), bg or (0, 0, 0, 0))
    inner = n * (1 - 2 * pad)
    k = min(inner / sh.size[0], inner / sh.size[1])
    im = sh.resize((max(1, round(sh.size[0] * k)), max(1, round(sh.size[1] * k))), Image.LANCZOS)
    c.alpha_composite(im, ((n - im.size[0]) // 2, (n - im.size[1]) // 2))
    return c


# The owner's words (1 November 2026): "I want the shield design of the app's icon to be preserved everywhere on the Mac mini,
# macbook pro and the Ipad/Iphones, where not possible, you may add the white square", and "I want the little icon on the
# websites browsers ... to have its dark mode dressing when the app is set to Dark mode or on AUTO and the device and website
# is set to dark mode". So the shield stands alone, on nothing, wherever a transparent picture is kept as it is (the tab, the
# address bar, bookmarks, an installed web app that keeps its icon's shape), with a night picture the page puts in when it
# is dark; and on a white square only where the device asks for a square it fills itself (the iPhone's and the iPad's home
# screen fill a transparent corner with black; Android cuts an icon to its own shape, so it is given one with room to cut).
WHITE = (255, 255, 255, 255)
for night, tag in ((False, ""), (True, "-dark")):
    shield_square(256, night=night).save(os.path.join(OUT, "assets/icons/favicon%s.ico" % tag), sizes=[(16, 16), (32, 32), (48, 48)])
    shield_square(32, night=night).save(os.path.join(OUT, "assets/icons/shield%s-32.png" % tag), optimize=True)
    shield_square(192, 0.03, night=night).save(os.path.join(OUT, "assets/icons/shield%s-192.png" % tag), optimize=True)
shield_square(512, 0.03).save(os.path.join(OUT, "assets/icons/shield-512.png"), optimize=True)
shield_square(180, 0.1, WHITE).convert("RGB").save(os.path.join(OUT, "assets/icons/apple-touch-icon.png"), optimize=True)
# Android's mask keeps a circle 80 per cent wide: the shield's corners stay inside it
shield_square(512, 0.19, WHITE).convert("RGB").save(os.path.join(OUT, "assets/icons/shield-maskable-512.png"), optimize=True)
ICONS = {"day": {"ico": "assets/icons/favicon.ico", "32": "assets/icons/shield-32.png", "192": "assets/icons/shield-192.png"},
         "night": {"ico": "assets/icons/favicon-dark.ico", "32": "assets/icons/shield-dark-32.png", "192": "assets/icons/shield-dark-192.png"}}
ICON_LINKS = ('\n<link rel="icon" href="assets/icons/favicon.ico" sizes="16x16 32x32 48x48" data-op-icon="ico">'
              '\n<link rel="icon" type="image/png" sizes="32x32" href="assets/icons/shield-32.png" data-op-icon="32">'
              '\n<link rel="icon" type="image/png" sizes="192x192" href="assets/icons/shield-192.png" data-op-icon="192">'
              '\n<link rel="apple-touch-icon" href="assets/icons/apple-touch-icon.png">')

# 2. THE DEVICES, from the owner's images (only the pictures named for a device; the banner stays out)
DEVICES = ("iphone", "ipad", "macbook_pro", "mac_mini_4k", "windows", "fire_hd10_upright", "fire_hd10_sideways")
for dv in DEVICES:
    for t in ("day", "night"):
        p = os.path.join(A.images, "the_offline_project_%s_%s.jpg" % (dv, t))
        src = Image.open(p)
        dp = os.path.join(OUT, "assets/devices/%s_%s.jpg" % (dv, t))
        if src.format == "JPEG" and src.size[1] <= 720:
            shutil.copyfile(p, dp)  # already the size the site shows: kept as it is, not made again
        else:
            im = src.convert("RGB")
            if im.size[1] > 720:
                im = im.resize((round(im.size[0] * 720 / im.size[1]), 720), Image.LANCZOS)
            im.save(dp, quality=84, optimize=True, progressive=True)
        IMG["devices"]["%s_%s" % (dv, t)] = "data:image/jpeg;base64," + base64.b64encode(open(dp, "rb").read()).decode("ascii")

# 3. THE APPS, each with its character set and its own corner of the storage
SHIM = r"""<script id="op-shim">/* THE OFFLINE PROJECT'S MASTER DEMONSTRATION: the apps share one web address here, so each keeps its storage and its
   signals between windows in a corner of its own (keys, databases and channels named op:<app>:), and none installs a service worker that would
   answer for the others.
   The frames an app makes inside itself (from text, or blank and filled from outside) are given the same corner, as they share
   the app's own storage at home. */
(function S(P){var H=Object.prototype.hasOwnProperty;
function wrap(real){if(!real)return real;function own(){var o=[];for(var j=0;j<real.length;j++){var k=real.key(j);if(k&&k.indexOf(P)===0)o.push(k.slice(P.length));}return o;}
var api={getItem:function(k){return real.getItem(P+k);},setItem:function(k,v){real.setItem(P+k,String(v));},removeItem:function(k){real.removeItem(P+k);},clear:function(){own().forEach(function(k){real.removeItem(P+k);});},key:function(i){var o=own();return i>=0&&i<o.length?o[i]:null;}};
return new Proxy(api,{get:function(t,p){if(p==="length")return own().length;if(typeof p!=="string")return undefined;if(H.call(api,p))return api[p];var v=real.getItem(P+p);return v===null?undefined:v;},
set:function(t,p,v){if(typeof p==="string"&&!H.call(api,p))real.setItem(P+p,String(v));return true;},deleteProperty:function(t,p){if(typeof p==="string")real.removeItem(P+p);return true;},
has:function(t,p){return typeof p==="string"&&(H.call(api,p)||p==="length"||real.getItem(P+p)!==null);},ownKeys:function(){return own();},
getOwnPropertyDescriptor:function(t,p){if(typeof p==="string"&&!H.call(api,p)){var v=real.getItem(P+p);if(v!==null)return{value:v,writable:true,enumerable:true,configurable:true};}return undefined;}});}
function install(W){
try{if(!W||W.__opShimP===P)return;Object.defineProperty(W,"__opShimP",{value:P,configurable:true});}catch(e){return;}
try{var L=wrap(W.localStorage);Object.defineProperty(W,"localStorage",{get:function(){return L;},configurable:true});}catch(e){}
try{var SS=wrap(W.sessionStorage);Object.defineProperty(W,"sessionStorage",{get:function(){return SS;},configurable:true});}catch(e){}
try{var I=W.indexedDB;if(I){var o=I.open.bind(I),d=I.deleteDatabase.bind(I);I.open=function(n,v){return v===undefined?o(P+n):o(P+n,v);};I.deleteDatabase=function(n){return d(P+n);};
if(I.databases){var ds=I.databases.bind(I);I.databases=function(){return ds().then(function(a){return a.filter(function(x){return x&&x.name&&x.name.indexOf(P)===0;}).map(function(x){return{name:x.name.slice(P.length),version:x.version};});});};}}}catch(e){}
try{var C=W.caches;if(C){var co=C.open.bind(C),cx=C["delete"].bind(C),ch=C.has.bind(C),ck=C.keys.bind(C);C.open=function(n){return co(P+n);};C["delete"]=function(n){return cx(P+n);};C.has=function(n){return ch(P+n);};
C.keys=function(){return ck().then(function(a){return a.filter(function(x){return x.indexOf(P)===0;}).map(function(x){return x.slice(P.length);});});};}}catch(e){}
try{if(W.navigator.serviceWorker)W.navigator.serviceWorker.register=function(){return new Promise(function(){});};}catch(e){}
/* 27 December 2026: each app's signals between its own windows (BroadcastChannel) in its own corner too, as its storage is: on this one
   address The Forge (and the Carpe Diem it carries) and Carpe Diem's own room spoke on the same channel names, so Night could cross from one
   room to another (her rule of 27 December 2026: each app stands on its own). Within one app, its windows still hear each other. */
try{var BC=W.BroadcastChannel;if(BC&&!BC.__opP){var NB=function(n){return new BC(P+String(n));};NB.prototype=BC.prototype;NB.__opP=P;W.BroadcastChannel=NB;}}catch(e){}
try{var IP=W.HTMLIFrameElement&&W.HTMLIFrameElement.prototype;if(IP&&!H.call(IP,"__opP")){Object.defineProperty(IP,"__opP",{value:P});
var F=Object.getOwnPropertyDescriptor(IP,"srcdoc"),CW=Object.getOwnPropertyDescriptor(IP,"contentWindow"),CD=Object.getOwnPropertyDescriptor(IP,"contentDocument");
if(F&&F.set){var TAG="<scr"+"ipt>("+S.toString()+")("+JSON.stringify(P)+");</scr"+"ipt>";Object.defineProperty(IP,"srcdoc",{configurable:true,enumerable:F.enumerable,get:F.get,set:function(v){v=String(v);if(v.indexOf("function S(P)")<0){var m=/^\s*<!doctype[^>]*>/i.exec(v);v=m?v.slice(0,m[0].length)+TAG+v.slice(m[0].length):TAG+v;}F.set.call(this,v);}});}
if(CW&&CW.get)Object.defineProperty(IP,"contentWindow",{configurable:true,enumerable:CW.enumerable,get:function(){var w=CW.get.call(this);if(w)install(w);return w;}});
if(CD&&CD.get)Object.defineProperty(IP,"contentDocument",{configurable:true,enumerable:CD.enumerable,get:function(){var d=CD.get.call(this);try{if(d&&d.defaultView)install(d.defaultView);}catch(e){}return d;}});}}catch(e){}}
install(window);
})("op:__APP__:");</script>"""

# 3a. THE WAY BACK (the owner's words, 25 October 2026: "There is also no way back to the main page when I click the 'Open on its
#     own'. Please add a path back to the Main Offline project page."): an app opened on its own, and only then, shows a small
#     key at the top of its window. It brings the hall back: the window that opened it, if there is one (the one-file app opens
#     each app in a window of its own), or else the hall's page beside the apps (the site and the installed web app).
HOME_TAG = r"""<script id="op-home">/* THE OFFLINE PROJECT: opened on its own, outside the hall's frame, this app carries a key back to the hall */
(function(){try{if(window.top!==window)return;}catch(e){return;}var HOME=__HOME__;
function fr(){try{var d=document.documentElement,b=document.body;return /^fr/.test(d.lang||"")&&!(b&&b.getAttribute("data-lang")==="en")||!!(b&&(b.getAttribute("data-lang")==="fr"||b.classList.contains("lang-fr")));}catch(e){return false;}}
/* the window that opened this one (the one-file app opens each app in a window of its own, at an address of its own) is
   asked to show the hall, by a message where it cannot be called, and this window closes; else the hall's page opens here */
function back(){var o=null;try{o=window.opener;}catch(e){}
if(o&&!o.closed){try{o.__opGo("");}catch(e){try{o.postMessage({opHome:1},"*");}catch(x){}}try{o.focus();}catch(e){}try{window.close();}catch(e){}
setTimeout(function(){if(!window.closed){if(HOME)location.href=HOME;else try{history.back();}catch(e){}}},400);return;}
if(HOME){location.href=HOME;return;}try{history.back();}catch(e){}}
var CSS="#op-home-key{position:fixed;z-index:2147483647;top:calc(env(safe-area-inset-top,0px) + 8px);left:50%;transform:translateX(-50%);margin:0;"+
"font:600 12px/1 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;letter-spacing:.02em;white-space:nowrap;padding:7px 13px;border-radius:999px;cursor:pointer;"+
"color:#3b2f17;background:rgba(251,245,230,.94);border:1px solid rgba(143,107,43,.55);box-shadow:0 2px 0 rgba(40,22,68,.18),0 4px 10px rgba(40,22,68,.14);"+
"-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);transition:transform .1s cubic-bezier(.34,1.35,.64,1),box-shadow .12s;-webkit-tap-highlight-color:transparent}"+
"#op-home-key:hover{transform:translateX(-50%) translateY(-1px);box-shadow:0 3px 0 rgba(40,22,68,.18),0 6px 14px rgba(40,22,68,.16)}"+
"#op-home-key:active{transform:translateX(-50%) translateY(1px);box-shadow:inset 0 2px 4px rgba(40,22,68,.22)}"+
"#op-home-key:focus-visible{outline:2px solid #8f6b2b;outline-offset:3px}"+
"@media (prefers-color-scheme:dark){#op-home-key{color:#f3e9cf;background:rgba(31,25,41,.94);border-color:rgba(217,184,102,.5);box-shadow:0 2px 0 rgba(0,0,0,.6),0 4px 10px rgba(0,0,0,.4)}}"+
"@media print{#op-home-key{display:none}}";
/* the key sits outside the app's body, after it: an app's door or dialog marks the body's other parts inert and covers them,
   and the key must stay pressable over any of them */
function put(){try{var b=document.documentElement;if(!b||!document.body)return;var k=document.getElementById("op-home-key"),f=fr(),w="\u2190 The Offline Project",a=f?"Revenir \u00e0 The Offline Project":"Back to The Offline Project";
if(!document.getElementById("op-home-style")){var st=document.createElement("style");st.id="op-home-style";st.textContent=CSS;(document.head||b).appendChild(st);}
if(!k){k=document.createElement("button");k.type="button";k.id="op-home-key";k.addEventListener("click",back);}
if(k.parentNode!==b||b.lastElementChild!==k)b.appendChild(k);if(k.hasAttribute("inert"))k.removeAttribute("inert");
if(k.textContent!==w){k.textContent=w;k.title=a;k.setAttribute("aria-label",a);}}catch(e){}}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",put);else put();
window.addEventListener("load",put);setInterval(put,1500);})();</script>"""

# 3b'. NO SCROLL BARS IN THE APPS EITHER (the owner's words, 25 October and 1 November 2026: "I asked for the scroll bars to be
#      hidden from view all over the app and the website so that I can scroll but not see the ugly scroll bars"): every app's
#      page, in the hall's frame or opened on its own, scrolls with its bars out of sight
NOBARS_CSS = ('*{scrollbar-width:none!important;-ms-overflow-style:none!important}'
              '*::-webkit-scrollbar{display:none!important;width:0!important;height:0!important}')
#      and in the frames an app opens inside itself (the Forge's preview of the app it carries, an app's own readers): each
#      frame the page can reach is given the same rule as it loads, and watched in turn for frames of its own
NOBARS = ('<style id="op-no-bars">' + NOBARS_CSS + '</style><script id="op-no-bars-frames">(function(){var CSS='
          + json.dumps(NOBARS_CSS) + ';function dress(d){try{if(!d||!d.documentElement||d.getElementById("op-no-bars"))return;'
          'var s=d.createElement("style");s.id="op-no-bars";s.textContent=CSS;(d.head||d.documentElement).appendChild(s);}catch(e){}}'
          'function hook(f){if(f.__opNb)return;f.__opNb=1;var go=function(){try{if(f.contentWindow)watch(f.contentWindow);}catch(e){}};'
          'f.addEventListener("load",go);go();}'
          'function watch(w){try{var d=w.document;if(!d||!d.documentElement)return;dress(d);if(d.__opNbW)return;d.__opNbW=1;'
          'var all=d.getElementsByTagName("iframe"),each=function(){for(var i=0;i<all.length;i++)hook(all[i]);};each();'
          'new w.MutationObserver(each).observe(d.documentElement,{childList:true,subtree:true});}catch(e){}}'
          'if(document.documentElement)watch(window);else document.addEventListener("DOMContentLoaded",function(){watch(window);});'
          '})();</script>')

LOADER = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>html,body{height:100%;margin:0}body{display:-webkit-box;display:flex;-webkit-box-align:center;align-items:center;-webkit-box-pack:center;justify-content:center;font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:#f8f5ef;color:#1d1828}
.w{text-align:center;padding:16px}.t{font-size:17px}.p{margin-top:6px;color:#423b52}.e{max-width:36ch;margin:10px auto 0;color:#8f2a2a}
html.dk body{background:#12101a;color:#f3eefb}html.dk .p{color:#d6cce6}html.dk .e{color:#f1a3a3}</style></head>
<body><div class="w"><div class="t">__TITLE__</div><div class="p" id="p"></div><div class="e" id="e" hidden></div></div>
<script>
/* This demonstration is larger than one file of the host allows, so it travels in parts. Each part is a small script
   that hands its share of the page to this one (a page may always load its own scripts); where a script cannot come,
   the part is read as a file instead. The parts are joined and written into this page, and the app runs as it is.
   It wears the hall's light (Day, Night, or Auto with the device) and language, as the hall's own loading page does, and,
   as there, nothing moves by itself: the words say how much has come. (27 December 2026: its line breaks are written "\\\\n" in
   this builder, so the script reads them; before, a real line break stood inside a string, the script stopped at once, and only
   the hall's own way of joining the parts, which the preview uses, could open a page in parts.) */
(function(){var d=document.documentElement,th="",fr=false;try{th=localStorage.getItem("op:theme")||"";}catch(e){}
if(th==="dark"||(th!=="light"&&!!(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)))d.className="dk";
try{var l=localStorage.getItem("op:lang");fr=l?l==="fr":(navigator.language||"").slice(0,2)==="fr";}catch(e){fr=(navigator.language||"").slice(0,2)==="fr";}
if(fr)d.setAttribute("lang","fr");
var W=fr?{p:"Ouverture de la d\\u00e9monstration\\u2026 {n}\\u202f%",e:"Cette d\\u00e9monstration n\\u2019a pas pu s\\u2019ouvrir ici ({w})."}:{p:"Opening the demonstration\\u2026 {n}%",e:"This demonstration could not be opened here ({w})."};
window.__opLoader=true;var parts=__PARTS__,sizes=__SIZES__,total=__TOTAL__,got=0,txt=[],slug=__SLUG__;
function show(){document.getElementById("p").textContent=W.p.replace("{n}",Math.round(100*got/total));}show();
function done(){window.__opLoader=false;var h=txt.join("");txt=null;document.open();document.write(h);document.close();}
function fail(e){var x=document.getElementById("e");x.hidden=false;x.textContent=W.e.replace("{w}",(e&&e.message)||e);}
function have(i,s){txt[i]=s;got+=sizes[i];show();step(i+1);}
function byFile(i){fetch(parts[i]).then(function(r){if(!r.ok)throw new Error("part "+(i+1)+": "+r.status);return r.text();}).then(function(s){var a=s.indexOf("\\n"),b=s.lastIndexOf("\\n)");have(i,JSON.parse(s.slice(a+1,b)));}).catch(fail);}
window.__opPart=function(sl,i,s){if(sl===slug&&typeof s==="string"&&txt[i]===undefined)have(i,s);};
function step(i){if(i>=parts.length){done();return;}var sc=document.createElement("script"),t=setTimeout(function(){sc.onerror();},120000);sc.src=parts[i];
sc.onload=function(){clearTimeout(t);if(txt[i]===undefined)byFile(i);};sc.onerror=function(){clearTimeout(t);sc.onerror=sc.onload=null;if(txt[i]===undefined)byFile(i);};document.head.appendChild(sc);}
step(0);})();
</script></body></html>
"""

APPS = [
    ("carpe-diem", "cd", A.cd_sample, "Carpe Diem · Public sample", {"en": "Public sample", "fr": "Échantillon public"}),
    ("carpe-diem-committee", "cd", A.cd_committee, "Carpe Diem · Committee demo", {"en": "Committee demo", "fr": "Démo du comité"}),
    ("the-forge", "forge", A.forge_demo, "The Forge · Demo", None),
    ("ingenium", "ingenium", A.ingenium, "Ingenium", None),
    ("inkwell", "inkwell", A.inkwell, "Inkwell", None),
    ("clavis", "clavis", A.clavis, "Clavis", None),
]
CHECK = {"carpe-diem": 'edition:"Public sample"', "carpe-diem-committee": 'edition:"Committee demo"', "the-forge": 'edition:"Demo"',
         "ingenium": "ING_VERSION=\"", "inkwell": "<!-- BUILD='", "clavis": '<meta name="version" content="'}
APPS = [x for x in APPS if x[2]]
build = {"preview": A.mode == "preview", "apps": {}}
if not A.inkwell:
    build["without"] = ["inkwell"]
versions = {}
for slug, key, path, title, label in APPS:
    if slug.startswith("carpe-diem") and not (A.cd_sample and A.cd_committee):
        label = None  # one of Carpe Diem's demonstrations alone: no choice to offer
    s = open(path, encoding="utf-8").read()
    sealed = None
    if slug == "carpe-diem-committee" and CHECK[slug] not in s and 'id="cd-lock-data"' in s and "<h1>Carpe Diem</h1>" in s:
        # Carpe Diem's Committee demo, sealed (1073 on): it opens only with the access code its author gives to each
        # committee, so its build line is inside the seal; its build is read from the BUILD_INFO.txt published beside it
        info = os.path.join(os.path.dirname(os.path.abspath(path)), "BUILD_INFO.txt")
        bi = open(info, encoding="utf-8").read() if os.path.exists(info) else ""
        mp = re.search(r"^Pass: (\d+)$", bi, re.M)
        if not mp or "Edition: Committee demo" not in bi:
            raise SystemExit("carpe-diem-committee: a sealed copy, and no BUILD_INFO.txt beside it that names its pass")
        sealed = mp.group(1)
    elif CHECK[slug] not in s:
        raise SystemExit("%s: not the page expected (%s)" % (slug, CHECK[slug]))
    if OUTSIDE.search(s):
        raise SystemExit("%s: carries a script from outside that does not belong" % slug)
    if 'id="op-shim"' in s:
        raise SystemExit("%s: already carries the shim" % slug)
    d = re.match(r"\s*<!doctype html>", s, re.I)
    at = d.end() if d else 0
    s = (s[:at] + '\n<meta charset="utf-8">' + SHIM.replace("__APP__", key if slug != "carpe-diem-committee" else "cdc")
         + HOME_TAG.replace("__HOME__", json.dumps(None if A.mode == "app" else "../index.html")) + NOBARS + s[at:])
    if slug.startswith("carpe-diem"):
        versions["cd"] = sealed or re.search(r'window\.CD_BUILD=\{date:"[^"]*",pass:"(\d+)"', s).group(1)
    if slug == "the-forge":
        versions["forge"] = re.search(r'window\.CD_BUILD=\{date:"[^"]*",pass:"(\d+)"', s).group(1)
    if slug == "ingenium":
        versions["ingenium"] = re.search(r'ING_VERSION="([0-9.]+)"', s).group(1)
    if slug == "inkwell":
        # its code says its build (const BUILD='7.55 · ...'); the comment at its top can lag a pass behind (7.55 still said 7.53)
        versions["inkwell"] = (re.search(r"const BUILD='([\d.]+)", s) or re.search(r"<!-- BUILD='([\d.]+)'", s)).group(1)
    if slug == "clavis":
        versions["clavis"] = re.search(r'<meta name="version" content="(\d+)"', s).group(1)
    b = s.encode("utf-8")
    page = os.path.join(OUT, "apps", slug + ".html")
    for old in os.listdir(os.path.join(OUT, "apps")):
        if old.startswith(slug + ".part"):
            os.remove(os.path.join(OUT, "apps", old))
    if A.mode == "app":
        z = gzip.compress(b, 9, mtime=0)
        INSIDE.append('<script type="op/gz64" id="op-app-%s">%s</script>' % (slug, base64.b64encode(z).decode("ascii")))
        how = "inside the page (%d bytes compressed)" % len(z)
        parts = None
    elif MAX or (HOST_MAX and len(b) > HOST_MAX):
        # each part is a script that hands its share of the page to the page that asks (__opPart), so a viewer that
        # refuses to read files beside the page still loads them; written as a string, a part grows, so they are smaller
        n = max(1, -(-len(b) // min(MAX or 7000000, 7000000)))
        step = -(-len(s) // n)
        names, sizes = [], []
        for i in range(n):
            chunk = s[i * step:(i + 1) * step]
            nm = "%s.part%d.js" % (slug, i + 1)
            # plain ASCII, so it reads the same whatever character set the host sends it with
            js = "__opPart(%s,%d,\n%s\n);\n" % (json.dumps(slug), i, json.dumps(chunk, ensure_ascii=True))
            open(os.path.join(OUT, "apps", nm), "w", encoding="utf-8").write(js)
            names.append(nm)
            sizes.append(len(chunk.encode("utf-8")))
            if len(js.encode("utf-8")) > 15500000:
                raise SystemExit("%s: a part is still too large" % slug)
        open(page, "w", encoding="utf-8").write(LOADER.replace("__TITLE__", title).replace("__PARTS__", json.dumps(names))
                                                 .replace("__SIZES__", json.dumps(sizes)).replace("__TOTAL__", str(sum(sizes)))
                                                 .replace("__SLUG__", json.dumps(slug)))
        how = "%d parts" % n
        parts = ["apps/" + x for x in names]
    else:
        open(page, "wb").write(b)
        how = "one page"
        parts = None
    entry = {"file": "apps/%s.html" % slug, "mb": round(len(b) / 1e6, 1)}
    if A.mode == "app":
        entry["inside"] = "op-app-" + slug
    if slug == "inkwell" and A.inkwell_vendor and A.mode != "site":
        entry["vendor"] = True
    if parts:
        entry["parts"] = parts
        entry["slug"] = slug
    if label:
        entry["label"] = label
    group = "carpe-diem" if slug.startswith("carpe-diem") else slug
    build["apps"].setdefault(group, []).append(entry)
    print("  %-22s %10d bytes, %s" % (slug, len(b), how))
build["versions"] = versions
build["cdEdition"] = "Public sample" if A.cd_sample else "Committee demo"
build["line"] = ("Carpe Diem %s · The Forge %s · Ingenium %s" % (versions["cd"], versions["forge"], versions["ingenium"]) + (" · Inkwell %s" % versions["inkwell"] if A.inkwell else "")
                 + (" · Clavis %s" % versions["clavis"] if A.clavis else ""))

# 3b. INKWELL'S VENDOR FILES: its page asks for vendor/<file> beside itself (the dictionary for spelling, the word lists
#     for verb forms and meanings, the citation styles, the PDF reader). The neural grammar engine (ort-wasm, 21 MB, and
#     transformers.min.js, which needs it) is left out: no file of the private preview may pass 16 MB, and Inkwell
#     works without it, as it does in a browser that cannot run it.
if A.inkwell_vendor:
    VD = os.path.join(OUT, "apps", "vendor")
    if os.path.isdir(VD):
        shutil.rmtree(VD)
    keep = ("scowl-words.txt", "verb-form-vocab.txt", "wordnet-lex.txt", "citeproc.js", "pdf.min.js", "pdf.worker.min.js",
            "SCOWL-LICENCE.txt", "WORDNET-LICENCE.txt", "PDFJS-LICENCE.txt", "GECTOR-LICENCE.txt")
    os.makedirs(VD)
    for f in keep:
        shutil.copyfile(os.path.join(A.inkwell_vendor, f), os.path.join(VD, f))
    shutil.copytree(os.path.join(A.inkwell_vendor, "csl"), os.path.join(VD, "csl"))
    names = [f for f in keep] + ["csl/" + f for f in sorted(os.listdir(os.path.join(VD, "csl")))]
    if A.mode == "preview":
        # what Inkwell reads as a file also comes as a script, for a viewer that will not let a page read files beside it
        for nm in names:
            if nm.endswith(".js"):
                continue
            txt = open(os.path.join(VD, nm), encoding="utf-8").read()
            open(os.path.join(VD, nm + ".js"), "w", encoding="utf-8").write("__opVendor(%s,\n%s\n);\n" % (json.dumps(nm), json.dumps(txt, ensure_ascii=True)))
    if A.mode == "app":
        allv = {nm: open(os.path.join(VD, nm), encoding="utf-8").read() for nm in names}
        z = gzip.compress(json.dumps(allv, ensure_ascii=False).encode("utf-8"), 9, mtime=0)
        INSIDE.append('<script type="op/gz64" id="op-vendor">%s</script>' % base64.b64encode(z).decode("ascii"))
        shutil.rmtree(VD)
    print("  inkwell vendor          %10d bytes" % sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(VD) for f in fs))


# 3c. INKWELL'S FILES, HANDED TO IT BY THE PAGE AROUND IT: written into a frame, Inkwell still asks for vendor/<file> beside
#     itself. In the one-file app there is nothing beside it, and a viewer may refuse a page that reads files: so its asks
#     (a file read, a script, a worker) are answered by the page around it, from inside itself or from the script copies.
VENDOR_TAG = """<script id="op-vendor-shim">(function(){var P;try{P=window.parent;if(!P||P===window||!P.__opVendorGet)return;}catch(e){return;}
function nm(u){try{u=String(u&&u.url||u);var m=/(?:^|\\/)vendor\\/([^?#]+)/.exec(u);return m?decodeURIComponent(m[1]):null;}catch(e){return null;}}
function ty(n){return /\\.m?js$/.test(n)?"text/javascript":/\\.(csl|xml)$/.test(n)?"application/xml":"text/plain";}
function blob(n){var s=P.__opVendorNow(n);return s==null?null:URL.createObjectURL(new Blob([s],{type:ty(n)}));}
var real=window.fetch&&window.fetch.bind(window);
if(real)window.fetch=function(u,o){var n=nm(u);if(!n)return real(u,o);return P.__opVendorGet(n).then(function(s){return new Response(s,{status:200,headers:{"Content-Type":ty(n)}});},function(){return real(u,o);});};
try{var d=Object.getOwnPropertyDescriptor(HTMLScriptElement.prototype,"src");if(d&&d.set)Object.defineProperty(HTMLScriptElement.prototype,"src",{configurable:true,enumerable:d.enumerable,get:d.get,set:function(v){var n=nm(v),b=n&&blob(n);d.set.call(this,b||v);}});}catch(e){}
try{var W=window.Worker;if(W){var NW=function(u,o){var n=nm(u),b=n&&blob(n);return new W(b||u,o);};NW.prototype=W.prototype;window.Worker=NW;}}catch(e){}
})();</script>"""

# 4. THE SITE
site = open(os.path.join(HERE, "site.html"), encoding="utf-8").read()
if site.count("/*@@BUILD@@*/{}") != 1:
    raise SystemExit("site.html: the place for the build was not found")
# the Author Studio (her answer H2: "Absent; only my own copies carry it"): its script and its styles stand between markers, and
# every copy but her own leaves them out
for m0, m1 in (("/*@@AUTHOR-START@@*/", "/*@@AUTHOR-END@@*/"), ("/*@@AUTHOR-CSS-START@@*/", "/*@@AUTHOR-CSS-END@@*/")):
    if site.count(m0) != 1 or site.count(m1) != 1:
        raise SystemExit("site.html: the Author Studio's markers (%s) are not there exactly once" % m0)
    if not A.author:
        i0 = site.index(m0); i1 = site.index(m1, i0) + len(m1)
        site = site[:i0] + site[i1:]
build["author"] = bool(A.author)
build["img"] = IMG
if A.inkwell_vendor and A.mode != "site":
    build["vendorTag"] = VENDOR_TAG
if A.mode == "app":
    build["app"] = True


def data_url(rel):
    return "data:%s;base64,%s" % ("image/x-icon" if rel.endswith(".ico") else "image/png", base64.b64encode(open(os.path.join(OUT, rel), "rb").read()).decode("ascii"))


build["icons"] = {w: {k: (data_url(v) if A.mode == "app" else v) for k, v in d.items()} for w, d in ICONS.items()}
if A.mode == "site":
    build["site"] = True
site = site.replace("/*@@BUILD@@*/{}", json.dumps(build, ensure_ascii=False).replace("</", "<\\/"))
# the loading page's shield (site.html: "the page is still being painted")
buf = io.BytesIO(); shield_square(240).save(buf, "WEBP", quality=90, method=6)
if site.count('/*@@LOADSEAL@@*/""') != 1:
    raise SystemExit("site.html: the place for the loading page's shield was not found")
site = site.replace('/*@@LOADSEAL@@*/""', json.dumps("data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")))
# and by Night (the page chooses it before anything is painted, when the visitor's light is Night)
buf = io.BytesIO(); shield_square(240, night=True).save(buf, "WEBP", quality=90, method=6)
if site.count('/*@@LOADSEALN@@*/""') != 1:
    raise SystemExit("site.html: the place for the loading page's night shield was not found")
site = site.replace('/*@@LOADSEALN@@*/""', json.dumps("data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")))
if site.count("<title>The Offline Project</title>") != 1:
    raise SystemExit("site.html: the title was not found")
site = site.replace("<title>The Offline Project</title>", "<title>The Offline Project</title>" + ICON_LINKS, 1)
if not A.inkwell:
    d0 = 'content="Carpe Diem, The Forge, Ingenium and Inkwell: four apps that live on your own device, each with its live demonstration."'
    if site.count(d0) == 1:  # the page of October said "four apps"; the new page names no number, and keeps its words
        site = site.replace(d0, 'content="Carpe Diem, The Forge and Ingenium: three apps that live on your own device, each with its live demonstration."')
if A.mode in ("site", "app"):
    head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            '<meta name="theme-color" content="#f8f5ef" media="(prefers-color-scheme: light)">\n<meta name="theme-color" content="#12101a" media="(prefers-color-scheme: dark)">\n'
            '<meta name="application-name" content="The Offline Project">\n')
    if A.mode == "site":
        head += '<link rel="manifest" href="manifest.webmanifest">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="The Offline Project">\n'
    site = head + site.replace("<div id=\"app\">", "</head>\n<body>\n<div id=\"app\">", 1) + "\n" + "\n".join(INSIDE) + "\n</body>\n</html>\n"
if A.mode == "app":
    # nothing beside it: its icons travel inside it too
    for rel in ("assets/icons/favicon.ico", "assets/icons/shield-32.png", "assets/icons/shield-192.png", "assets/icons/apple-touch-icon.png"):
        mime = "image/x-icon" if rel.endswith(".ico") else "image/png"
        site = site.replace('href="%s"' % rel, 'href="data:%s;base64,%s"' % (mime, base64.b64encode(open(os.path.join(OUT, rel), "rb").read()).decode("ascii")))
    name = "The Offline Project.html" if A.inkwell else "The Offline Project (without Inkwell).html"
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(site)
    print("app", name, len(site.encode("utf-8")), "bytes;", build["line"])
else:
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(site)
    print("site", A.mode, len(site.encode("utf-8")), "bytes;", build["line"])
if A.mode == "site":
    # 5. THE WEB APP: it installs from the browser, and once visited it opens with no connection (each app is kept the first
    #    time it is opened)
    man = {"name": "The Offline Project", "short_name": "The Offline Project", "start_url": "./", "scope": "./", "display": "standalone",
           "background_color": "#f8f5ef", "theme_color": "#f8f5ef",
           "description": "A study of reading, attention and artificial intelligence, and the apps built as its instruments, each with its live demonstration.",
           "icons": [{"src": "assets/icons/shield-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
                     {"src": "assets/icons/shield-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                     {"src": "assets/icons/shield-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
                     {"src": "assets/icons/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}]}
    open(os.path.join(OUT, "manifest.webmanifest"), "w", encoding="utf-8").write(json.dumps(man, indent=1))
    ver = "-".join([versions["cd"], versions["forge"], versions["ingenium"]] + ([versions["inkwell"]] if A.inkwell else []) + ([versions["clavis"]] if A.clavis else []))
    # the keep's name also carries a short fingerprint of the site's files: a rebuild of the same versions (a fix to the
    # hall or to an app's dressing) is then a new build too, and nobody keeps the earlier one
    fp = hashlib.sha256()
    for root, _dirs, files in sorted(os.walk(OUT)):
        for f in sorted(files):
            if f == "sw.js" and root == OUT:
                continue
            fp.update(os.path.relpath(os.path.join(root, f), OUT).encode())
            fp.update(open(os.path.join(root, f), "rb").read())
    ver += "-" + fp.hexdigest()[:8]
    # Inkwell reads its word lists and citation styles only when a feature first needs them, so they are kept as soon as
    # Inkwell itself is first opened: its spelling and citations then work with no connection too
    WITH = {"apps/inkwell.html": ["apps/vendor/" + n for n in names if "LICENCE" not in n]} if (A.inkwell and A.inkwell_vendor) else {}
    SW = """/* The Offline Project's keeper: the hall, its pictures and icons are kept when it is installed, and each app the
   first time it is opened (with the files it reads later), so the whole site opens again with no connection. A new build
   brings a new name, and the old keep is let go. The site of four apps and the site of three can live at one address (the
   second in a folder of the first): each keeps under a name of its own (4 or 3) and lets go only its own older keeps, and
   those of the builds before the names had a number of apps in them. */
const CACHE = "offline-project-%s-%s", MINE = "offline-project-%s-";
const WITH = %s;
const SHELL = ["./", "index.html", "manifest.webmanifest", "assets/icons/favicon.ico", "assets/icons/shield-32.png", "assets/icons/shield-192.png", "assets/icons/shield-512.png", "assets/icons/apple-touch-icon.png",
  "assets/icons/favicon-dark.ico", "assets/icons/shield-dark-32.png", "assets/icons/shield-dark-192.png", "assets/icons/shield-maskable-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
/* a new build takes over at once; and a page still showing an older build (kept by an older keeper) is opened again, so
   nobody stays on an old hall whose apps the host no longer has */
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => { const old = ks.filter(k => (k.startsWith(MINE) || /^offline-project-\\d{3,}-/.test(k)) && k !== CACHE);
  return Promise.all(old.map(k => caches.delete(k))).then(() => self.clients.claim()).then(() => { if (old.length) reopen(); }); })); });
/* the pages are opened again only once this keeper is active (a page's request waits for that, so the activation must
   not wait for the page) */
function reopen() { setTimeout(() => self.clients.matchAll({ type: "window" }).then(cs => cs.forEach(c => { if (c.frameType !== "nested") c.navigate(c.url).catch(() => {}); })), 50); }
self.addEventListener("fetch", e => {
  const r = e.request; if (r.method !== "GET") return;
  const u = new URL(r.url), home = new URL("./", self.registration.scope).pathname; if (u.origin !== location.origin || !u.pathname.startsWith(home)) return;
  // the hall itself (and its manifest) comes from the host first whenever there is a connection, and from the keep without one
  if (u.pathname === home || u.pathname === home + "index.html" || u.pathname === home + "manifest.webmanifest") {
    e.respondWith(fetch(r, { cache: "no-cache" }).then(res => { if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(r, copy)); } return res; })
      .catch(() => caches.open(CACHE).then(c => c.match(r, { ignoreSearch: true }).then(h => h || c.match("index.html")))));
    return;
  }
  const also = WITH[u.pathname.slice(home.length)];
  if (also) e.waitUntil(caches.open(CACHE).then(c => Promise.all(also.map(f => c.match(f).then(h => h || c.add(f).catch(() => {}))))));
  e.respondWith(caches.open(CACHE).then(c => c.match(r, { ignoreSearch: true }).then(hit => hit || fetch(r).then(res => { if (res.ok) c.put(r, res.clone()); return res; }).catch(() => c.match("index.html")))));
});
""" % ("4" if A.inkwell else "3", ver, "4" if A.inkwell else "3", json.dumps(WITH))
    open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8").write(SW)
    print("web app: manifest.webmanifest and sw.js (%s)" % ver)
