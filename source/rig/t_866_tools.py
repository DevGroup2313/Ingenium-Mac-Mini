"""Ingenium 8.66: Blender 4.5 LTS on Opes (desktop/app_tools_866.py), its functions run on their own: what is offered for this computer
and for an Intel Mac (where the Blender above is already 4.5 LTS), its makers' list read again, its own folder and its own settings,
opened and rendered with as itself, and removed without touching Blender 5.3. With --real (Linux, about 380 MB): Blender 4.5 LTS got
for real from its makers, checked, kept and started, a scene rendered with it, and removed.
    python3 -I rig/t_866_tools.py <ingenium_app.py patched by app_tools_847.py and app_tools_866.py> [--real]"""
import hashlib, io, json, os, pathlib, re, shutil, ssl, subprocess, sys, tarfile, tempfile, threading, time
import urllib.error, urllib.parse, urllib.request

src = open(sys.argv[1], encoding="utf-8").read()
REAL = "--real" in sys.argv
code = src[src.index("# ---------------------------------------------------------------- 8.47: Opes"):src.index("def _load_state():")]
home = tempfile.mkdtemp(prefix="opes866-home-")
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
T = g["_TOOLS_847"]
check("blender45" in T and T["blender45"]["name"] == "Blender 4.5 LTS" and T["blender45"]["hosts"] == ("download.blender.org",)
      and sorted(T["blender45"]["builds"]) == ["linux-x64", "mac-arm64", "mac-x64", "win-arm64", "win-x64"]
      and all(b[0] == "4.5.18" and "/release/Blender4.5/blender-4.5.18-" in b[1] and len(b[3]) == 64 for b in T["blender45"]["builds"].values()),
      "Blender 4.5 LTS is written for all five computers, each from its makers' 4.5 folder with its size and fingerprint")
check(T["blender"]["builds"]["mac-arm64"][0] == "5.3.1" and T["blender"]["builds"]["win-x64"][0] == "5.3.1" and T["mpfb"]["needs"] == "blender",
      "Blender 5.3 and MPFB stay as they were")
check(T["blender"]["builds"]["mac-x64"] == T["blender45"]["builds"]["mac-x64"]
      and T["blender45"]["builds"]["mac-x64"][3] == "3a63826aa6611f00cfbd1dd6d5861af3c59559a45a7c233c53777b10924dee35",
      "on an Intel Mac, Blender is the same 4.5.18 build as Blender 4.5 LTS (its makers' fingerprint)", T["blender"]["builds"]["mac-x64"])
st = g["_tools_state_847"]()
e = st["tools"]["blender45"]
check(st["ok"] and e["offered"] == "4.5.18" and e["size"] == "378 MB" and not e["kept"] and "same" not in e,
      "on this computer (Linux) Blender 4.5 LTS is offered as its own copy, by its size", e)
env45, env = g["_tools_blender_env_847"]("blender45"), g["_tools_blender_env_847"]()
check(env45["BLENDER_USER_RESOURCES"] == str(tools / "blender45" / "user") and env["BLENDER_USER_RESOURCES"] == str(tools / "blender" / "user"),
      "Blender 4.5 LTS keeps its settings in a folder of its own, apart from Blender 5.3's", (env45["BLENDER_USER_RESOURCES"], env["BLENDER_USER_RESOURCES"]))

# its makers' list, read again
b45 = T["blender45"]["builds"]["linux-x64"]
g["_tools_small_get_847"] = lambda url, limit=0: ("%s  blender-4.5.18-linux-x64.tar.xz\n%s  blender-4.5.18-macos-x64.dmg\n"
                                                  % (b45[3], T["blender45"]["builds"]["mac-x64"][3])).encode() \
    if url.endswith("/Blender4.5/blender-4.5.18.sha256") else b""
check(g["_tools_listed_847"]("blender45", b45) == "list", "its makers' 4.5.18 list gives the same fingerprint: checked twice")
g["_tools_small_get_847"] = lambda url, limit=0: ("%s  blender-4.5.18-linux-x64.tar.xz\n" % ("1" * 64)).encode()
try:
    g["_tools_listed_847"]("blender45", b45)
    check(False, "a 4.5 list with another fingerprint stops everything")
except ValueError as ex:
    check("another fingerprint" in str(ex), "a 4.5 list with another fingerprint stops everything")

# an Intel Mac: the Blender above is 4.5 LTS already; one copy serves both
real_plat = g["_tools_plat_847"]
g["_tools_plat_847"] = lambda: "mac-x64"
st = g["_tools_state_847"]()
e = st["tools"]["blender45"]
check(e.get("same") == "blender" and st["tools"]["blender"]["offered"] == "4.5.18", "on an Intel Mac the 4.5 LTS row points to the Blender above", e)
r = g["_tools_get_847"]("blender45")
check(not r.get("ok") and "already 4.5 LTS" in r.get("why", ""), "and is not got twice there", r)
g["_tools_write_847"]("kept.json", {"blender": {"version": "4.5.18", "exe": "/x/Blender", "check": home, "path": home}})
check(g["_tools_rec_866"]("blender45") == ("blender", {"version": "4.5.18", "exe": "/x/Blender", "check": home, "path": home}),
      "there, opening or rendering with 4.5 LTS uses that one copy")
# a 4.5 copy kept there by 8.47 to 8.65 (4.5.9) is still Blender 4.5 LTS: it serves both rows, and nothing is got again
g["_tools_write_847"]("kept.json", {"blender": {"version": "4.5.9", "exe": "/x/Blender", "check": home, "path": home}})
check(g["_tools_rec_866"]("blender45") == ("blender", {"version": "4.5.9", "exe": "/x/Blender", "check": home, "path": home}),
      "an earlier 4.5 copy kept there (4.5.9) serves both rows too")
st = g["_tools_state_847"]()
check(st["tools"]["blender45"].get("same") == "blender" and not g["_tools_get_847"]("blender45").get("ok"),
      "and its 4.5 LTS row still points to it, with nothing got twice", st["tools"]["blender45"])
g["_tools_write_847"]("kept.json", {})
g["_tools_plat_847"] = real_plat
check(g["_tools_rec_866"]("blender45") == ("blender45", None), "elsewhere 4.5 LTS is only ever its own copy")

# unpacked into its own folder, and started with its own settings
d = tempfile.mkdtemp(prefix="opes866-")
tp = os.path.join(d, "b45.tar.xz")
with tarfile.open(tp, "w:xz") as t:
    data = ("#!%s\nimport os, sys\nprint('Blender 4.5.18 LTS', os.environ.get('BLENDER_USER_RESOURCES', ''))\n" % sys.executable).encode()
    i = tarfile.TarInfo("blender-4.5.18-linux-x64/blender")
    i.size, i.mode = len(data), 0o755
    t.addfile(i, io.BytesIO(data))
rec = g["_tools_unpack_847"]("blender45", "4.5.18", "linux-x64", pathlib.Path(tp), tools, lambda **k: None)
check(rec["path"] == str(tools / "blender45" / "4.5.18") and rec["says"].startswith("Blender 4.5.18")
      and rec["says"].endswith(str(tools / "blender45" / "user")) and not (tools / "blender" / "4.5.18").exists(),
      "unpacked into blender45/4.5.18 and started once with its own settings", rec)

# stand-ins for both Blenders: opened, rendered with, removed
def stand_in(folder, says):
    f = tools / folder / "blender"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("""#!%s
import os, sys, time
a = sys.argv[1:]
if '--version' in a:
    print(%r); sys.exit(0)
out = a[a.index('-o') + 1].replace('####', '0001') + '.png'
open(out + '.env', 'w').write(os.environ.get('BLENDER_USER_RESOURCES', ''))
for n in range(1, 5):
    print('Fra:1 Mem:93.67M | Time:00:01.32 | Remaining:00:03.41 | Scene, ViewLayer | Sample %%d/4' %% n, flush=True)
open(out, 'wb').write(%r)
print("Saved: '%%s'" %% out)
""" % (sys.executable, says, says.encode()))
    f.chmod(0o755)
    return f


f53, f45 = stand_in("blender/5.3.1", "Blender 5.3.1"), stand_in("blender45/4.5.18", "Blender 4.5.18")
g["_tools_write_847"]("kept.json", {"blender": {"version": "5.3.1", "exe": str(f53), "check": str(f53), "path": str(f53.parent)},
                                    "blender45": {"version": "4.5.18", "exe": str(f45), "check": str(f45), "path": str(f45.parent)}})
st = g["_tools_state_847"]()
check(st["tools"]["blender"]["kept"] and st["tools"]["blender45"]["kept"] and st["tools"]["blender45"]["version"] == "4.5.18",
      "both Blenders kept side by side, each said with its version", {k: st["tools"][k] for k in ("blender", "blender45")})
opened = []
real_popen = g["subprocess"].Popen


class FakeSub:
    def __getattr__(self, k):
        return getattr(subprocess, k)

    @staticmethod
    def Popen(args, **kw):
        opened.append((args, kw.get("env", {}).get("BLENDER_USER_RESOURCES")))
        return None


g["subprocess"] = FakeSub()
r1, r2 = g["_tools_open_847"]("blender45"), g["_tools_open_847"]("blender")
g["subprocess"] = subprocess
check(r1.get("ok") and r2.get("ok") and opened[0] == ([str(f45)], str(tools / "blender45" / "user"))
      and opened[1] == ([str(f53)], str(tools / "blender" / "user")), "Open on each row opens that Blender, with its own settings", opened)
scene = os.path.join(d, "Citadel test.blend")
open(scene, "wb").write(b"BLENDER")
g["_tools_ask_blend_847"] = lambda win: scene
r = g["_tools_render_847"](None, {"tool": "blender45", "quality": "look"})
j = wait(g["_tools_job_847"], r.get("job"), 30)
out = j.get("out", "")
check(r.get("ok") and j["ok"] and open(out, "rb").read() == b"Blender 4.5.18" and open(out + ".env").read() == str(tools / "blender45" / "user"),
      "a render asked of Blender 4.5 LTS is made by it, with its own settings", (r, j))
log = g["_tools_read_847"]("opes_log.json", [])
check(log and log[0]["title"] == "Rendered Citadel test with Blender 4.5.18", "the log names the Blender that rendered", log[:1])
r = g["_tools_render_847"](None, {"quality": "final"})
j = wait(g["_tools_job_847"], r.get("job"), 30)
check(r.get("ok") and j["ok"] and open(j["out"], "rb").read() == b"Blender 5.3.1", "a render asked of no Blender in particular is Blender 5.3's, as before", j)
r = g["_tools_remove_847"]("blender45")
kept = g["_tools_read_847"]("kept.json", {})
check(r.get("ok") and not (tools / "blender45").exists() and f53.exists() and list(kept) == ["blender"],
      "removing Blender 4.5 LTS takes only its own folder; Blender 5.3 stays", (r, kept))
r = g["_tools_open_847"]("blender45")
check(not r.get("ok") and r.get("why") == "Blender 4.5 LTS is not kept on this computer yet", "and once removed, it says so", r)

if REAL:
    print("-- for real: Blender 4.5 LTS from its makers (about 380 MB)")
    del g["_tools_small_get_847"]
    exec(code[code.index("def _tools_small_get_847"):code.index("def _tools_listed_847")], g)
    t0 = time.time()
    r = g["_tools_get_847"]("blender45")
    p = wait(g["_tools_progress_847"], "blender45", 3600)
    k = g["_tools_kept_847"]().get("blender45", {})
    check(r.get("ok") and p["ok"] and k.get("says", "").startswith("Blender 4.5.18") and k.get("listed") == "list"
          and k.get("path") == str(tools / "blender45" / "4.5.18"),
          "Blender 4.5.18 LTS got, its fingerprint checked against its makers' list, kept in its own folder and started (%ds)"
          % (time.time() - t0), (p, k))
    print("   ", k.get("says"), k.get("exe"))
    real_scene = os.path.join(d, "Real scene.blend")
    mk = subprocess.run([k["exe"], "-b", "--factory-startup", "--python-expr",
                         "import bpy; s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 16; s.cycles.device = 'CPU'; "
                         "s.render.resolution_x = 320; s.render.resolution_y = 200; bpy.ops.wm.save_as_mainfile(filepath=%r)" % real_scene],
                        capture_output=True, text=True, timeout=300, env=g["_tools_blender_env_847"]("blender45"))
    check(os.path.isfile(real_scene), "a small scene made with Blender 4.5 LTS", mk.stderr[-300:])
    g["_tools_ask_blend_847"] = lambda win: real_scene
    r = g["_tools_render_847"](None, {"tool": "blender45", "quality": "look"})
    j = wait(g["_tools_job_847"], r.get("job"), 900)
    check(j["ok"] and j["N"] == 16 and os.path.isfile(j["out"]), "rendered by Blender 4.5 LTS's Cycles in the background, its picture kept", j)
    check((tools / "blender45" / "user").is_dir() and not (tools / "blender" / "user" / "config").exists(),
          "its settings were written in its own folder only")
    r = g["_tools_remove_847"]("blender45")
    check(r.get("ok") and not (tools / "blender45").exists() and "blender" in g["_tools_kept_847"](),
          "Blender 4.5 LTS removed, its folder with it; the stand-in Blender 5.3 stays")

shutil.rmtree(home, ignore_errors=True)
shutil.rmtree(d, ignore_errors=True)
print("problems logged:", len(probs))
print("%d passed, %d failed" % tuple(ok))
sys.exit(1 if ok[1] else 0)
