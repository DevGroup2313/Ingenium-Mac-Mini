"""Ingenium 8.47: the computer app's side of Opes (desktop/app_tools_847.py), its functions run on their own: what is offered for this
computer, the makers' list read again, a download that carries on where it stopped, a fingerprint that does not match, an address the
download is sent on to, archives that name places outside their folder, removing, and a render read line by line from a stand-in Blender.
With --real (Linux, about 450 MB): Blender and MPFB got for real from their makers, checked and kept, a scene rendered, both removed.
    python3 -I rig/t_847_tools.py <ingenium_app.py patched by app_tools_847.py> [--real]"""
import hashlib, http.server, io, json, os, pathlib, re, shutil, ssl, subprocess, sys, tarfile, tempfile, threading, time, zipfile
import urllib.error, urllib.parse, urllib.request

src = open(sys.argv[1], encoding="utf-8").read()
REAL = "--real" in sys.argv
code = src[src.index("# ---------------------------------------------------------------- 8.47: Opes"):src.index("def _load_state():")]
home = tempfile.mkdtemp(prefix="opes-home-")
os.environ["HOME"] = home
probs = []


class _InstallStopped(Exception):
    pass


g = {"os": os, "sys": sys, "re": re, "json": json, "time": time, "hashlib": hashlib, "pathlib": pathlib, "shutil": shutil, "ssl": ssl,
     "subprocess": subprocess, "threading": threading, "urllib": urllib, "APP_NAME": "Ingenium", "APP_FOLDER": "Ingenium",
     "_CERT_FILE": None, "log_problem": lambda *a: probs.append(a[0]), "_InstallStopped": _InstallStopped,
     "_is_cert_error": lambda e: "certificate" in str(e).lower(), "_curl_fetch": lambda *a: False}
exec(code, g)
ok = [0, 0]


def check(c, m, d=None):
    print(("PASS " if c else "FAIL ") + m + ("" if c or d is None else "  " + repr(d)[:400]))
    ok[0 if c else 1] += 1


def wait(fn, arg, secs):
    t0 = time.time()
    while time.time() - t0 < secs:
        r = fn(arg)
        if r.get("done"):
            return r
        time.sleep(0.5)
    return fn(arg)


tools = pathlib.Path(home) / ".local" / "share" / "ingenium" / "tools"
st = g["_tools_state_847"]()
check(st.get("ok") and st["platform"] == "linux-x64" and not st["tools"]["blender"]["kept"] and st["tools"]["blender"]["offered"] == "5.3.1"
      and st["tools"]["blender"]["size"] == "406 MB" and st["tools"]["mpfb"]["needs"] == "blender", "what is offered for this computer, by its size", st)
check(not g["_tools_get_847"]("../../etc").get("ok") and not g["_tools_get_847"]("ffmpeg").get("ok"), "a tool not written here is refused")
r = g["_tools_get_847"]("mpfb")
check(not r.get("ok") and "Blender" in r.get("why", ""), "MPFB asks for Blender first", r)
env = g["_tools_blender_env_847"]()
check(env["BLENDER_USER_RESOURCES"] == str(tools / "blender" / "user") and "PYTHONPATH" not in env,
      "every Blender started keeps its settings in the app's own folder", env.get("BLENDER_USER_RESOURCES"))

# the makers' list, read again
b = g["_TOOLS_847"]["blender"]["builds"]["linux-x64"]
g["_tools_small_get_847"] = lambda url, limit=0: ("%s  blender-5.3.1-linux-x64.tar.xz\n" % b[3]).encode()
check(g["_tools_listed_847"]("blender", b) == "list", "the makers' list gives the same fingerprint: checked twice")
g["_tools_small_get_847"] = lambda url, limit=0: ("%s  blender-5.3.1-linux-x64.tar.xz\n" % ("0" * 64)).encode()
try:
    g["_tools_listed_847"]("blender", b)
    check(False, "a list with another fingerprint stops everything")
except ValueError as e:
    check("another fingerprint" in str(e), "a list with another fingerprint stops everything")


def gone(url, limit=0):
    raise OSError("no answer")


g["_tools_small_get_847"] = gone
check(g["_tools_listed_847"]("blender", b) == "written", "a list that cannot be read leaves the fingerprint written here to decide")

# a download from a stand-in server: cut part way, carried on, a wrong fingerprint, an address it is sent on to
BLOB = os.urandom(3 * 1024 * 1024 + 123)
SHA = hashlib.sha256(BLOB).hexdigest()
hits = []


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        hits.append((self.path, self.headers.get("Range")))
        if self.path == "/away":
            self.send_response(302)
            self.send_header("Location", "http://localhost:%d/file" % PORT)
            self.end_headers()
            return
        start = 0
        m = re.match(r"bytes=(\d+)-", self.headers.get("Range") or "")
        if m:
            start = int(m.group(1))
            self.send_response(206)
            self.send_header("Content-Range", "bytes %d-%d/%d" % (start, len(BLOB) - 1, len(BLOB)))
        else:
            self.send_response(200)
        body = BLOB[start:]
        cut = self.path == "/cut" and not m
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body[:len(body) // 2] if cut else body)
        if cut:
            self.close_connection = True


class Quiet(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address):   # a client that stops reading part way is part of the test
        pass


srv = Quiet(("127.0.0.1", 0), H)
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
said = []
gg = {"stop": threading.Event()}
part = pathlib.Path(tempfile.mkdtemp()) / "x.part"
try:
    g["_tools_fetch_847"]("http://127.0.0.1:%d/cut" % PORT, part, len(BLOB), SHA, ("127.0.0.1",), gg, lambda **k: said.append(k))
    check(part.read_bytes() == BLOB and any(h[1] for h in hits), "a download cut part way carries on from where it stopped, byte for byte",
          hits)
except Exception as e:
    check(False, "a download cut part way carries on from where it stopped", e)
check(said and said[-1]["stage"] == "Checking its fingerprint" and all(0 <= k.get("pct", 0) <= 100 for k in said), "its stages are told")
part.unlink()
try:
    g["_tools_fetch_847"]("http://127.0.0.1:%d/file" % PORT, part, len(BLOB), "1" * 64, ("127.0.0.1",), gg, lambda **k: None)
    check(False, "a fingerprint that does not match keeps nothing")
except RuntimeError as e:
    check("fingerprint" in str(e) and not part.exists(), "a fingerprint that does not match keeps nothing, not even the download", e)
try:
    g["_tools_fetch_847"]("http://127.0.0.1:%d/away" % PORT, part, len(BLOB), SHA, ("127.0.0.1",), gg, lambda **k: None)
    check(False, "a download sent on to another address is refused")
except PermissionError as e:
    check("localhost" in str(e), "a download sent on to another address is refused", e)
gg["stop"].set()
try:
    g["_tools_fetch_847"]("http://127.0.0.1:%d/file" % PORT, part, len(BLOB), SHA, ("127.0.0.1",), gg, lambda **k: None)
    check(False, "a stopped getting stops")
except _InstallStopped:
    check(True, "a stopped getting stops")
srv.shutdown()

# archives
d = tempfile.mkdtemp()
zp = os.path.join(d, "a.zip")
with zipfile.ZipFile(zp, "w") as z:
    z.writestr("blender-9-windows-x64/blender.exe", b"MZ")
    z.writestr("../../outside.txt", b"no")
dest = pathlib.Path(d) / "out"
dest.mkdir()
try:
    g["_tools_unzip_847"](zp, dest, lambda **k: None)
    check(False, "a zip that names a place outside its folder is refused")
except RuntimeError as e:
    check("outside" in str(e) and not os.path.exists(os.path.join(d, "..", "outside.txt")), "a zip that names a place outside its folder is refused")
with zipfile.ZipFile(zp, "w") as z:
    z.writestr("blender-9-windows-x64/blender.exe", b"MZ")
    z.writestr("blender-9-windows-x64/9.0/scripts/x.py", b"")
shutil.rmtree(str(dest))
dest.mkdir()
exe = g["_tools_unzip_847"](zp, dest, lambda **k: None)
check(exe.endswith(os.path.join("blender-9-windows-x64", "blender.exe")), "Windows: Blender is the blender.exe at the zip's top", exe)
tp = os.path.join(d, "a.tar.xz")
with tarfile.open(tp, "w:xz") as t:
    i = tarfile.TarInfo("blender-9-linux-x64/lib/evil")
    i.type, i.linkname = tarfile.SYMTYPE, "/etc/passwd"
    t.addfile(i)
shutil.rmtree(str(dest))
dest.mkdir()
try:
    g["_tools_untar_847"](tp, dest, lambda **k: None)
    check(False, "a link that points outside its folder is refused")
except RuntimeError:
    check(not os.path.lexists(str(dest / "blender-9-linux-x64" / "lib" / "evil")), "a link that points outside its folder is refused")
with tarfile.open(tp, "w:xz") as t:
    data = b"#!/bin/sh\necho Blender 9.0\n"
    i = tarfile.TarInfo("blender-9-linux-x64/blender")
    i.size, i.mode = len(data), 0o755
    t.addfile(i, io.BytesIO(data))
    i = tarfile.TarInfo("blender-9-linux-x64/lib/libx.so")
    i.type, i.linkname = tarfile.SYMTYPE, "libx.so.1"
    t.addfile(i)
shutil.rmtree(str(dest))
dest.mkdir()
exe = g["_tools_untar_847"](tp, dest, lambda **k: None)
check(exe.endswith("blender-9-linux-x64/blender") and os.access(exe, os.X_OK), "Linux: Blender is the blender at the archive's top", exe)

# a stand-in Blender: kept, rendered with, removed
fake = tools / "blender" / "9.0" / "blender"
fake.parent.mkdir(parents=True)
fake.write_text("""#!%s
import os, sys, time
a = sys.argv[1:]
if '--version' in a:
    print('Blender 9.0'); sys.exit(0)
out = a[a.index('-o') + 1].replace('####', '0001') + '.png'
blend = [x for x in a if x.endswith('.blend')][0]
if 'broken' in blend:
    print('Error: Cannot read file "%%s": not a blend file' %% blend); sys.exit(1)
assert '-Y' in a and a.index('-Y') < a.index(blend), a
print('Fra:1 Mem:85.88M | Time:00:00.20 | Scene, ViewLayer | Synchronizing object | Cube', flush=True)
for n in range(1, 9):
    print('Fra:1 Mem:93.67M | Time:00:01.32 | Remaining:00:03.41 | Scene, ViewLayer | Sample %%d/8' %% n, flush=True)
    time.sleep(0.05)
open(out, 'wb').write(b'png')
print("Saved: '%%s'" %% out)
""" % sys.executable)
fake.chmod(0o755)
g["_tools_write_847"]("kept.json", {"blender": {"version": "9.0", "exe": str(fake), "check": str(fake), "path": str(fake.parent)},
                                    "mpfb": {"version": "1", "check": str(tools / "blender" / "user" / "extensions" / "user_default" / "mpfb")}})
(tools / "blender" / "user" / "extensions" / "user_default" / "mpfb").mkdir(parents=True)
st = g["_tools_state_847"]()
check(st["tools"]["blender"]["kept"] and st["tools"]["mpfb"]["kept"] and st["tools"]["blender"]["path"].startswith("~"),
      "kept tools are said, their folder shown from the home folder", st["tools"])
scene = os.path.join(d, "My scene.blend")
open(scene, "wb").write(b"BLENDER")
g["_tools_ask_blend_847"] = lambda win: scene
r = g["_tools_render_847"](None, {"quality": "look"})
j = wait(g["_tools_job_847"], r.get("job"), 30)
check(r.get("ok") and j["ok"] and j["n"] == 8 and j["N"] == 8 and j["out"].endswith("My scene renders/My scene_look_0001.png")
      and os.path.isfile(j["out"]), "a render: its samples read line by line, the picture kept beside the scene", (r, j))
check(not g["_tools_show_847"]("/etc/passwd").get("ok"), "only a picture Opes made can be shown")
log = g["_tools_read_847"]("opes_log.json", [])
# 8.66: with two Blenders kept (Blender 4.5 LTS beside Blender 5.3) the log also names the Blender that rendered
check(log and re.fullmatch(r"Rendered My scene( with Blender [0-9.]+)?", log[0]["title"]), "the render is written in Opes's log", log[:1])
g["_tools_ask_blend_847"] = lambda win: os.path.join(d, "notes.txt")
check(g["_tools_render_847"](None, {}).get("why", "").startswith("that is not a Blender scene"), "only a .blend is rendered")
g["_tools_ask_blend_847"] = lambda win: None
check(g["_tools_render_847"](None, {}).get("why") == "cancelled", "a cancelled dialog says so")
broken = os.path.join(d, "broken.blend")
open(broken, "wb").write(b"x")
g["_tools_ask_blend_847"] = lambda win: broken
r = g["_tools_render_847"](None, {"quality": "final"})
j = wait(g["_tools_job_847"], r.get("job"), 30)
check(j["done"] and not j["ok"] and "not a blend file" in j["why"], "a render that fails says Blender's own reason", j)
r = g["_tools_remove_847"]("blender")
check(r.get("ok") and not (tools / "blender").exists() and g["_tools_read_847"]("kept.json", {}) == {},
      "removing Blender takes its folder, and MPFB with it", r)

if REAL:
    print("-- for real: Blender and MPFB from their makers (about 450 MB)")
    del g["_tools_small_get_847"]
    exec(code[code.index("def _tools_small_get_847"):code.index("def _tools_listed_847")], g)
    t0 = time.time()
    r = g["_tools_get_847"]("blender")
    p = wait(g["_tools_progress_847"], "blender", 3600)
    k = g["_tools_kept_847"]().get("blender", {})
    check(r.get("ok") and p["ok"] and k.get("says", "").startswith("Blender 5.3.1") and k.get("listed") == "list",
          "Blender 5.3.1 got, its fingerprint checked against its makers' list, kept and started (%ds)" % (time.time() - t0), (p, k))
    print("   ", k.get("says"), k.get("exe"))
    hb = subprocess.run([k["exe"], "--help"], capture_output=True, text=True, timeout=120, env=g["_tools_blender_env_847"]()).stdout
    check("BLENDER_USER_RESOURCES" in hb and "--command" in hb, "Blender 5.3.1 reads BLENDER_USER_RESOURCES and has --command")
    r = g["_tools_get_847"]("mpfb")
    p = wait(g["_tools_progress_847"], "mpfb", 1800)
    k2 = g["_tools_kept_847"]().get("mpfb", {})
    check(r.get("ok") and p["ok"] and os.path.isdir(k2.get("check", "")) and k2.get("listed") == "list",
          "MPFB 2.0.18 got, checked against the platform's list, and added to the Blender kept here", (p, k2))
    on = subprocess.run([k["exe"], "-b", "--python-expr", "import addon_utils, bpy; print('MPFB-ON', any(m.startswith('bl_ext.') and 'mpfb' in m "
                         "for m in bpy.context.preferences.addons.keys()))"], capture_output=True, text=True, timeout=300,
                        env=g["_tools_blender_env_847"]()).stdout
    check("MPFB-ON True" in on, "MPFB is on in that Blender's own settings", on[-300:])
    real_scene = os.path.join(d, "Real scene.blend")
    mk = subprocess.run([k["exe"], "-b", "--factory-startup", "--python-expr",
                         "import bpy; s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 16; s.cycles.device = 'CPU'; "
                         "s.render.resolution_x = 320; s.render.resolution_y = 200; bpy.ops.wm.save_as_mainfile(filepath=%r)" % real_scene],
                        capture_output=True, text=True, timeout=300, env=g["_tools_blender_env_847"]())
    check(os.path.isfile(real_scene), "a small scene made with that Blender", mk.stderr[-300:])
    g["_tools_ask_blend_847"] = lambda win: real_scene
    r = g["_tools_render_847"](None, {"quality": "look"})
    j = wait(g["_tools_job_847"], r.get("job"), 900)
    check(j["ok"] and j["N"] == 16 and os.path.isfile(j["out"]), "rendered by Cycles in the background: its samples read, its picture kept", j)
    r = g["_tools_remove_847"]("mpfb")
    check(r.get("ok") and "mpfb" not in g["_tools_kept_847"]() and "blender" in g["_tools_kept_847"](), "MPFB removed on its own; Blender stays")
    r = g["_tools_remove_847"]("blender")
    check(r.get("ok") and not (tools / "blender").exists(), "Blender removed, its folder with it")
    left = sorted(os.listdir(str(tools)))
    check(left in (["downloads", "kept.json", "opes_log.json"], ["kept.json", "opes_log.json"]) and not os.listdir(str(tools / "downloads")),
          "nothing left behind but Opes's own records", left)

shutil.rmtree(home, ignore_errors=True)
print("problems logged:", len(probs))
print("%d passed, %d failed" % tuple(ok))
sys.exit(1 if ok[1] else 0)
