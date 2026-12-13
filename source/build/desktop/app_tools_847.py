"""Ingenium 8.47 (Phaistos 3.41): Opes, the computer app's own side (the page is modules/r433.js, Opes; its 3D astrolabe is r443.js).

Her words (2 December 2026): "build into Ingenium and Phaistos the ability to download tools and resources from the web ... Blender
rendering built into Ingenium"; then (13 December 2026): "Please also add and build all of the tools that you are using to create the
real 3D word and real people and everything else into both Ingenium and Phaistos's Opes page and wire it everywhere."

Opes has shown its shelf since 8.28 with the computer's side missing: its Get it key said "comes to this computer app in a coming build".
This is that side. The page names a tool; only the tools written here can be got, each from its makers' own address, with the size and
the SHA-256 its makers publish (read on 13 December 2026), so the page can never make the app fetch anything else:

  Blender     download.blender.org: 5.3.1 for a Mac with Apple silicon, for Windows (x64 and Arm) and for Linux; 4.5.9 for an Intel Mac
              (Blender publishes no Intel Mac build after 4.5: the lists of 5.0 to 5.3 hold Apple silicon builds only). Checked against
              the fingerprint written here and, when it can be read, against its makers' list again (blender-<version>.sha256); on a
              Mac the disk image is opened read-only, Blender.app copied out with ditto, and its makers' signature checked (codesign
              --verify --deep --strict); on Windows the zip is unpacked with every name kept inside its folder. Then it must start
              (blender --version) or nothing is kept.
  MPFB        extensions.blender.org (2.0.18, GPL 3.0 or later): MakeHuman's people in Blender, added to the Blender kept here
              (blender --command extension install-file), so a person can be made, dressed and posed in Blender. Checked against the
              fingerprint written here and the platform's own list (api/v1/extensions/) when it names the same version.

Everything is kept in the app's own folder, apart from the rest of the computer (<Application Support or AppData>/Ingenium/tools): each
Blender in blender/<version>, and Blender's own settings and add-ons in blender/user (BLENDER_USER_RESOURCES, set for every Blender the
app starts), so a Blender she installed herself is never touched. Removing a tool takes its folder with it. A download stopped part way
carries on from where it stopped, as the models' do; Python's certificate check failing on a Mac hands the download to the Mac's own curl.

  tools_state()            {ok, platform, computer, tools: {id: {kept, version, sha, size, offered, needs, path, getting}}, jobs: [...]}
  tools_get(id)            starts getting it in the background: {ok} or {ok: false, why}
  tools_progress(id)       {stage, pct, done, ok, why}
  tools_cancel(id)         stops a getting (what came already is kept for the next try)
  tools_open(id)           opens Blender (MPFB lives in Blender's side panel, press N)
  tools_remove(id)         removes it and its folder (Blender takes MPFB with it)
  tools_render({quality})  the computer's own file dialog for a scene (.blend), then Blender renders its current frame in the background,
                           its scripts kept off (-Y): "look" at half size and at most 32 samples, "final" as the scene says; the picture
                           is kept beside the scene, in "<scene> renders". {ok, job} or {ok: false, why}
  tools_job(job)           {n, N, line, done, ok, out, why}
  tools_job_stop(job)      stops a render
  tools_show(path)         shows a finished picture in the Finder or the Explorer (only a picture a render here made)

What Opes gets, keeps, removes and renders is written in tools/opes_log.json (the page's Lately), on this computer only.

    python3 build/desktop/app_tools_847.py <repo>/ingenium_app.py
Test: python3 -I rig/t_847_tools.py <ingenium_app.py patched by this> [--real]   (--real: Blender and MPFB got for real, on Linux)"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_tools_847" in s:
    print("already patched", p)
    sys.exit(0)

rep('''    def load_state(self):
        return _load_state()
''', '''    def load_state(self):
        return _load_state()

    # 8.47: Opes, the tools kept on this computer (app_tools_847.py; the page is modules/r433.js)
    def tools_state(self):
        return _tools_state_847()

    def tools_get(self, tid):
        return _tools_get_847(tid)

    def tools_progress(self, tid):
        return _tools_progress_847(tid)

    def tools_cancel(self, tid):
        return _tools_cancel_847(tid)

    def tools_open(self, tid):
        return _tools_open_847(tid)

    def tools_remove(self, tid):
        return _tools_remove_847(tid)

    def tools_render(self, opts=None):
        return _tools_render_847(getattr(self, "_main_window", None), opts)

    def tools_job(self, jid):
        return _tools_job_847(jid)

    def tools_job_stop(self, jid):
        return _tools_job_stop_847(jid)

    def tools_show(self, path):
        return _tools_show_847(path)
''', 2)

CODE = r'''# ---------------------------------------------------------------- 8.47: Opes, the tools kept on this computer (app_tools_847.py)
# Only these can be got, each from its makers' own address, with the size and the SHA-256 they publish (read on 13 December 2026 from
# download.blender.org/release/Blender5.3/blender-5.3.1.sha256, Blender4.5/blender-4.5.9.sha256, and the list of
# extensions.blender.org/api/v1/extensions/ for MPFB). The page names a tool, never an address.
_TOOLS_847 = {
    "blender": {"name": "Blender", "hosts": ("download.blender.org",), "builds": {
        "mac-arm64": ("5.3.1", "https://download.blender.org/release/Blender5.3/blender-5.3.1-macos-arm64.dmg", 359925342,
                      "06033f8b57a87dc29cd93ad0046cb9b8aabfdcc7f03414bf31d652670da7288f"),
        # Blender publishes no Intel Mac build after 4.5 (the lists of 5.0 to 5.3 hold Apple silicon builds only)
        "mac-x64": ("4.5.9", "https://download.blender.org/release/Blender4.5/blender-4.5.9-macos-x64.dmg", 335828094,
                    "00c8a433504291374bfa045c0c2d708a779f8abc8400b4718fdd11c117486fa4"),
        "win-x64": ("5.3.1", "https://download.blender.org/release/Blender5.3/blender-5.3.1-windows-x64.zip", 425321584,
                    "7545c1e6e505297e8ba63d2cd6939daeba6c90c91946a8f6b7ef741e334b8005"),
        "win-arm64": ("5.3.1", "https://download.blender.org/release/Blender5.3/blender-5.3.1-windows-arm64.zip", 302497994,
                      "0519b2b280885396e6a509defa1262b43216243bc89a10c0b6c0c6959a61fbc2"),
        "linux-x64": ("5.3.1", "https://download.blender.org/release/Blender5.3/blender-5.3.1-linux-x64.tar.xz", 405880728,
                      "32949925325bb85ee4273ea4c05841aa7abad81c5549c1543409f6824bc182fe")}},
    "mpfb": {"name": "MPFB", "needs": "blender", "hosts": ("extensions.blender.org",), "builds": {
        "any": ("2.0.18", "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad"
                          "/add-on-mpfb-v2.0.18.zip", 45956992, "c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad")}},
}
_TOOLS_LOCK_847 = threading.RLock()
_TOOLS_GETS_847 = {}     # a tool being got: stage, pct, done, ok, why, and its stop
_TOOLS_RUNS_847 = {}     # a render: n, N, line, done, ok, out, why, and its process
_TOOLS_NAME_847 = []
# a quick look: half the size and at most 32 samples (16 in EEVEE); the final picture as the scene says; the current frame either way
_TOOLS_EXPR_847 = {
    "final": "import bpy; s = bpy.context.scene; s.frame_start = s.frame_end = s.frame_current",
    "look": "import bpy; s = bpy.context.scene; s.frame_start = s.frame_end = s.frame_current; "
            "s.render.resolution_percentage = max(10, s.render.resolution_percentage // 2); "
            "c = getattr(s, 'cycles', None); c and setattr(c, 'samples', min(c.samples, 32)); "
            "e = getattr(s, 'eevee', None); e and setattr(e, 'taa_render_samples', min(e.taa_render_samples, 16))"}


def _tools_plat_847():
    """Which of its makers' builds fits this computer. An Intel build of the app on Apple silicon (Rosetta) still gets Apple's."""
    import platform
    m = (platform.machine() or "").lower()
    if sys.platform == "darwin":
        arm = m == "arm64"
        if not arm:
            try:
                arm = subprocess.run(["/usr/sbin/sysctl", "-n", "hw.optional.arm64"], capture_output=True, text=True,
                                     timeout=5).stdout.strip() == "1"
            except Exception:
                arm = False
        return "mac-arm64" if arm else "mac-x64"
    if sys.platform.startswith("win"):
        return "win-arm64" if m == "arm64" else "win-x64"
    if sys.platform.startswith("linux") and m in ("x86_64", "amd64"):
        return "linux-x64"
    return ""


def _tools_dir_847():
    """The app's own folder for its tools, beside its other data and apart from the rest of the computer."""
    home = pathlib.Path.home()
    if sys.platform == "darwin":
        d = home / "Library" / "Application Support" / APP_FOLDER / "tools"
    elif sys.platform.startswith("win"):
        d = pathlib.Path(os.environ.get("APPDATA", str(home))) / APP_FOLDER / "tools"
    else:
        d = home / ".local" / "share" / APP_FOLDER.lower() / "tools"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _tools_read_847(name, empty):
    try:
        with open(str(_tools_dir_847() / name), encoding="utf-8") as fh:
            v = json.load(fh)
        return v if isinstance(v, type(empty)) else empty
    except Exception:
        return empty


def _tools_write_847(name, value):
    p = _tools_dir_847() / name
    tmp = p.with_name(p.name + ".tmp")
    with open(str(tmp), "w", encoding="utf-8") as fh:
        json.dump(value, fh, indent=1)
    os.replace(str(tmp), str(p))


def _tools_log_847(title, text):
    """What Opes got, kept, removed and rendered, newest first, on this computer only (the page's Lately)."""
    with _TOOLS_LOCK_847:
        log = _tools_read_847("opes_log.json", [])
        log.insert(0, {"title": str(title)[:120], "text": str(text)[:600], "at": int(time.time() * 1000)})
        try:
            _tools_write_847("opes_log.json", log[:40])
        except Exception:
            log_problem("opes: its log", sys.exc_info())


def _tools_kept_847():
    """What is kept here: only a record whose files are still where it says."""
    out = {}
    for tid, r in _tools_read_847("kept.json", {}).items():
        if tid in _TOOLS_847 and isinstance(r, dict) and r.get("check") and os.path.exists(str(r["check"])):
            out[tid] = r
    return out


def _tools_mb_847(n):
    return ("%.1f GB" % (n / 1e9)) if n >= 1e9 else ("%d MB" % round(n / 1e6))


def _tools_where_847(path):
    try:
        home = str(pathlib.Path.home())
        path = str(path or "")
        return "~" + path[len(home):] if path.startswith(home + os.sep) else path
    except Exception:
        return str(path or "")


def _tools_computer_847():
    if _TOOLS_NAME_847:
        return _TOOLS_NAME_847[0]
    name = ""
    try:
        if sys.platform == "darwin":
            name = subprocess.run(["/usr/sbin/scutil", "--get", "ComputerName"], capture_output=True, text=True, timeout=5).stdout.strip()
        elif sys.platform.startswith("win"):
            name = os.environ.get("COMPUTERNAME", "")
    except Exception:
        name = ""
    if not name:
        import platform
        name = (platform.node() or "").split(".")[0]
    _TOOLS_NAME_847.append(name or "this computer")
    return _TOOLS_NAME_847[0]


def _tools_quiet_847(low=False):
    """On Windows a program run in the background opens no window of its own (and a render runs below the app's own priority)."""
    if sys.platform.startswith("win"):
        return {"creationflags": 0x08000000 | (0x00004000 if low else 0)}
    return {}


def _tools_blender_env_847():
    """Every Blender the app starts keeps its settings and add-ons in the app's own folder (never those of a Blender she installed)."""
    env = dict(os.environ)
    user = _tools_dir_847() / "blender" / "user"
    user.mkdir(parents=True, exist_ok=True)
    env["BLENDER_USER_RESOURCES"] = str(user)
    for k in ("PYTHONHOME", "PYTHONPATH"):
        env.pop(k, None)
    for k in ("LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH"):   # the frozen app's own libraries are not Blender's
        if k + "_ORIG" in env:
            env[k] = env.pop(k + "_ORIG")
        else:
            env.pop(k, None)
    return env


def _tools_state_847():
    try:
        plat = _tools_plat_847()
        kept = _tools_kept_847()
        tools = {}
        for tid, t in _TOOLS_847.items():
            b = t["builds"].get(plat) or t["builds"].get("any")
            r = kept.get(tid)
            e = {"kept": bool(r), "offered": b[0] if b else "", "size": _tools_mb_847(b[2]) if b else "", "needs": t.get("needs", "")}
            if r:
                e.update({"version": r.get("version", ""), "sha": r.get("sha256", ""), "path": _tools_where_847(r.get("path", ""))})
            elif not b:
                e["why"] = "Its makers publish no copy for this computer."
            with _TOOLS_LOCK_847:
                g = _TOOLS_GETS_847.get(tid)
                if g and not g["done"]:
                    e["getting"] = {"stage": g["stage"], "pct": g["pct"]}
            tools[tid] = e
        return {"ok": True, "platform": plat, "computer": _tools_computer_847(), "tools": tools,
                "jobs": _tools_read_847("opes_log.json", [])[:12]}
    except Exception:
        log_problem("tools_state", sys.exc_info())
        return {"ok": False, "why": "the app's tools folder could not be read"}


def _tools_get_847(tid):
    tid = str(tid or "")
    t = _TOOLS_847.get(tid)
    if not t:
        return {"ok": False, "why": "Opes does not know that tool"}
    plat = _tools_plat_847()
    b = t["builds"].get(plat) or t["builds"].get("any")
    if not b:
        return {"ok": False, "why": "its makers publish no copy for this computer"}
    if t.get("needs") and t["needs"] not in _tools_kept_847():
        return {"ok": False, "why": "%s is needed first: get it, then this" % _TOOLS_847[t["needs"]]["name"]}
    with _TOOLS_LOCK_847:
        g = _TOOLS_GETS_847.get(tid)
        if g and not g["done"]:
            return {"ok": True, "already": True}
        g = {"stage": "Starting", "pct": 0, "done": False, "ok": False, "why": "", "stop": threading.Event()}
        _TOOLS_GETS_847[tid] = g
    threading.Thread(target=_tools_get_run_847, args=(tid, t, plat, b, g), name="opes-get-" + tid, daemon=True).start()
    return {"ok": True}


def _tools_progress_847(tid):
    with _TOOLS_LOCK_847:
        g = _TOOLS_GETS_847.get(str(tid or ""))
        if not g:
            return {"stage": "", "pct": 0, "done": True, "ok": False, "why": "nothing is being got"}
        return {k: g[k] for k in ("stage", "pct", "done", "ok", "why")}


def _tools_cancel_847(tid):
    with _TOOLS_LOCK_847:
        g = _TOOLS_GETS_847.get(str(tid or ""))
        if g and not g["done"]:
            g["stop"].set()
            return {"ok": True}
    return {"ok": False}


def _tools_get_run_847(tid, t, plat, b, g):
    version, url, size, sha = b

    def say(**kw):
        with _TOOLS_LOCK_847:
            g.update(kw)
    try:
        root = _tools_dir_847()
        dl = root / "downloads"
        dl.mkdir(parents=True, exist_ok=True)
        part = dl / (sha[:16] + ".part")
        say(stage="Reading its makers' list", pct=1)
        listed = _tools_listed_847(tid, b)
        have = part.stat().st_size if part.is_file() else 0
        need = (size - have) + size * (1 if tid == "mpfb" else 4) + (256 << 20)
        free = shutil.disk_usage(str(root)).free
        if free < need:
            raise RuntimeError("there is not enough free space on this computer (%.1f GB needed, %.1f GB free)" % (need / 1e9, free / 1e9))
        _tools_fetch_847(url, part, size, sha, t["hosts"], g, say)
        rec = _tools_unpack_847(tid, version, plat, part, root, say)
        rec.update({"version": version, "sha256": sha, "size": size, "build": plat, "listed": listed, "at": int(time.time() * 1000)})
        with _TOOLS_LOCK_847:
            kept = _tools_read_847("kept.json", {})
            kept[tid] = rec
            _tools_write_847("kept.json", kept)
        try:
            part.unlink()
        except OSError:
            pass
        _tools_log_847("Kept %s %s" % (t["name"], version),
                       "From %s. Its SHA-256 (%s) matched the one its makers publish%s. Kept in %s."
                       % (t["hosts"][0], sha, " (their list, read again now)" if listed == "list" else "", _tools_where_847(rec["path"])))
        say(stage="Kept", pct=100, done=True, ok=True)
    except _InstallStopped:
        say(stage="Stopped", done=True, ok=False, why="stopped")
    except Exception as e:
        log_problem("opes: getting %s" % tid, sys.exc_info())
        why = str(e) or e.__class__.__name__
        say(stage="Not kept", done=True, ok=False, why=why[:300])
        _tools_log_847("%s was not kept" % t["name"], why[:300])


def _tools_small_get_847(url, limit=8 << 20):
    ctx = ssl.create_default_context(cafile=_CERT_FILE) if _CERT_FILE else ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": APP_NAME})
    with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise IOError("the list is larger than expected")
    return data


def _tools_listed_847(tid, b):
    """Its makers' own list, read again now. A list that gives another fingerprint for the same file stops everything; a list that
    cannot be read now, or names a newer version, leaves the fingerprint written here (read from that list) to decide alone."""
    version, url, size, sha = b
    name = url.rsplit("/", 1)[1]
    try:
        if tid == "blender":
            text = _tools_small_get_847(url.rsplit("/", 1)[0] + "/blender-%s.sha256" % version).decode("utf-8", "replace")
            for line in text.splitlines():
                parts = line.split()
                if len(parts) == 2 and parts[1] == name:
                    if parts[0].lower() != sha:
                        raise ValueError("the list its makers publish gives another fingerprint for this file: nothing was got")
                    return "list"
        elif tid == "mpfb":
            j = json.loads(_tools_small_get_847("https://extensions.blender.org/api/v1/extensions/").decode("utf-8"))
            for e in (j.get("data") or []) if isinstance(j, dict) else []:
                if isinstance(e, dict) and e.get("id") == "mpfb" and e.get("version") == version:
                    if str(e.get("archive_hash", "")).lower() != "sha256:" + sha:
                        raise ValueError("the list its makers publish gives another fingerprint for this file: nothing was got")
                    return "list"
    except ValueError:
        raise
    except Exception:
        return "written"
    return "written"


def _tools_fetch_847(url, part, size, sha, hosts, g, say):
    """The download, carrying on from where a stopped one stopped; its size and SHA-256 must be the ones written here."""
    def pct(have):
        return 2 + int(78 * have / max(1, size))
    have = part.stat().st_size if part.is_file() else 0
    if have > size:
        part.unlink()
        have = 0
    h = hashlib.sha256()
    if have:
        say(stage="Reading what came before", pct=pct(have))
        with open(str(part), "rb") as fh:
            for chunk in iter(lambda: fh.read(4 << 20), b""):
                h.update(chunk)
                if g["stop"].is_set():
                    raise _InstallStopped()
    ctx = ssl.create_default_context(cafile=_CERT_FILE) if _CERT_FILE else ssl.create_default_context()
    last_err, cert_fail = "", False
    for attempt in range(1, 7):
        if have >= size:
            break
        if g["stop"].is_set():
            raise _InstallStopped()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": APP_NAME})
            if have:
                req.add_header("Range", "bytes=%d-" % have)
            with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
                if urllib.parse.urlsplit(r.geturl()).hostname not in hosts:
                    raise PermissionError("the download was sent on to another address (%s), which Opes refuses"
                                          % urllib.parse.urlsplit(r.geturl()).hostname)
                if r.status == 200 and have:
                    have, h = 0, hashlib.sha256()
                elif r.status == 206:
                    m = re.match(r"bytes (\d+)-", r.headers.get("Content-Range") or "")
                    if not m or int(m.group(1)) != have:
                        raise IOError("the server sent the wrong part of the file")
                with open(str(part), "r+b" if (have and part.is_file()) else "wb") as out:
                    out.seek(have)
                    out.truncate()
                    last = 0.0
                    while True:
                        chunk = r.read(1 << 20)
                        if not chunk:
                            break
                        if have + len(chunk) > size:
                            raise IOError("the file is larger than its makers say")
                        out.write(chunk)
                        h.update(chunk)
                        have += len(chunk)
                        if g["stop"].is_set():
                            raise _InstallStopped()
                        now = time.time()
                        if now - last > 0.3:
                            last = now
                            say(stage="Downloading", pct=pct(have))
        except (_InstallStopped, PermissionError):
            raise
        except urllib.error.HTTPError as e:
            last_err = "the server answered %d" % e.code
            if e.code in (401, 403, 404, 410):
                break
        except Exception as e:
            last_err = str(e)
            if _is_cert_error(e):
                cert_fail = True
                break
        if have < size and g["stop"].wait(min(16, 2 ** attempt)):
            raise _InstallStopped()
    if cert_fail and have < size and sys.platform == "darwin":
        log_problem("opes: Python refused the certificate of %s (%s); the Mac's own curl carries it" % (hosts[0], last_err))
        if _curl_fetch(url, part, g, lambda **kw: say(stage="Downloading", pct=pct(kw.get("received", 0)))):
            have = part.stat().st_size if part.is_file() else 0
            h = hashlib.sha256()
            with open(str(part), "rb") as fh:
                for chunk in iter(lambda: fh.read(4 << 20), b""):
                    h.update(chunk)
    if have != size:
        raise RuntimeError("the download stopped part way (%s). Press Get it again to carry on from where it stopped."
                           % (last_err or "no reason given"))
    say(stage="Checking its fingerprint", pct=81)
    if h.hexdigest() != sha:
        try:
            part.unlink()
        except OSError:
            pass
        raise RuntimeError("its fingerprint did not match the one its makers publish, so nothing was kept")


def _tools_unpack_847(tid, version, plat, part, root, say):
    """Blender unpacked into its own folder and tried; MPFB added to the Blender kept here."""
    if tid == "mpfb":
        return _tools_mpfb_847(part, root, say)
    dest = root / "blender" / version
    if dest.exists():
        shutil.rmtree(str(dest))
    dest.mkdir(parents=True)
    first = ""
    try:
        if plat.startswith("mac"):
            exe = _tools_dmg_847(part, dest, say)
        elif plat.startswith("win"):
            exe = _tools_unzip_847(part, dest, say)
        else:
            exe = _tools_untar_847(part, dest, say)
        say(stage="Trying it", pct=97)
        r = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=300, env=_tools_blender_env_847(),
                           **_tools_quiet_847())
        out = (r.stdout or "").strip().splitlines()
        first = out[0].strip() if out else ""
        if r.returncode != 0 or not first.startswith("Blender"):
            raise RuntimeError("it did not start on this computer (%s)" % (((r.stderr or "").strip()[-200:]) or r.returncode))
    except Exception:
        shutil.rmtree(str(dest), ignore_errors=True)
        raise
    return {"path": str(dest), "exe": str(exe), "check": str(exe), "says": first}


def _tools_dmg_847(dmg, dest, say):
    """A Mac: the disk image opened read-only where nobody sees it, Blender.app copied out with ditto, the image closed, and its
    makers' signature checked on the copy."""
    import tempfile
    say(stage="Opening the disk image", pct=83)
    mnt = tempfile.mkdtemp(prefix="opes-")
    r = subprocess.run(["/usr/bin/hdiutil", "attach", "-nobrowse", "-readonly", "-noautoopen", "-noverify", "-mountpoint", mnt, str(dmg)],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        raise RuntimeError("the disk image could not be opened (%s)" % (r.stderr or r.stdout or "").strip()[-200:])
    app = os.path.join(str(dest), "Blender.app")
    try:
        if not os.path.isdir(os.path.join(mnt, "Blender.app")):
            raise RuntimeError("the disk image holds no Blender.app")
        say(stage="Copying Blender", pct=86)
        r = subprocess.run(["/usr/bin/ditto", os.path.join(mnt, "Blender.app"), app], capture_output=True, text=True, timeout=3600)
        if r.returncode != 0:
            raise RuntimeError("Blender could not be copied (%s)" % (r.stderr or "").strip()[-200:])
    finally:
        subprocess.run(["/usr/bin/hdiutil", "detach", mnt, "-force"], capture_output=True, text=True, timeout=300)
        try:
            os.rmdir(mnt)
        except OSError:
            pass
    say(stage="Checking its makers' signature", pct=92)
    r = subprocess.run(["/usr/bin/codesign", "--verify", "--deep", "--strict", app], capture_output=True, text=True, timeout=1800)
    if r.returncode != 0:
        raise RuntimeError("its makers' signature did not check (%s)" % (r.stderr or "").strip()[-200:])
    return os.path.join(app, "Contents", "MacOS", "Blender")


def _tools_inside_847(root, name):
    out = os.path.realpath(os.path.join(root, name))
    if out != root and not out.startswith(root + os.sep):
        raise RuntimeError("the archive names a place outside its own folder, so nothing was kept")
    return out


def _tools_unzip_847(zpath, dest, say):
    """Windows: the zip unpacked, every name kept inside its folder; Blender is the blender.exe at its top."""
    import zipfile
    root = os.path.realpath(str(dest))
    with zipfile.ZipFile(str(zpath)) as z:
        items = z.infolist()
        total = float(sum(i.file_size for i in items) or 1)
        done, last = 0, 0.0
        for i in items:
            _tools_inside_847(root, i.filename)
            z.extract(i, root)
            done += i.file_size
            if time.time() - last > 0.3:
                last = time.time()
                say(stage="Unpacking", pct=83 + int(13 * done / total))
    for top in sorted(os.listdir(root)):
        exe = os.path.join(root, top, "blender.exe")
        if os.path.isfile(exe):
            return exe
    raise RuntimeError("the archive holds no blender.exe")


def _tools_untar_847(tpath, dest, say):
    """Linux: the tar.xz unpacked as it is read, every name and link kept inside its folder; Blender is the blender at its top."""
    import tarfile
    root = os.path.realpath(str(dest))
    size = float(os.path.getsize(str(tpath)) or 1)
    with open(str(tpath), "rb") as raw, tarfile.open(fileobj=raw, mode="r|xz") as t:
        last = 0.0
        for m in t:
            _tools_inside_847(root, m.name)
            if m.issym() or m.islnk():
                _tools_inside_847(root, os.path.join(os.path.dirname(m.name), m.linkname) if m.issym() else m.linkname)
            elif not (m.isfile() or m.isdir()):
                continue
            if hasattr(tarfile, "data_filter"):
                t.extract(m, root, filter="data")
            else:
                t.extract(m, root)
            if time.time() - last > 0.3:
                last = time.time()
                say(stage="Unpacking", pct=83 + int(13 * raw.tell() / size))
    for top in sorted(os.listdir(root)):
        exe = os.path.join(root, top, "blender")
        if os.path.isfile(exe) and os.access(exe, os.X_OK):
            return exe
    raise RuntimeError("the archive holds no blender")


def _tools_mpfb_847(part, root, say):
    """MPFB added to the Blender kept here, by Blender itself, into the app's own Blender settings."""
    b = _tools_kept_847().get("blender")
    if not b:
        raise RuntimeError("Blender is needed first")
    z = part.with_name("add-on-mpfb.zip")   # Blender reads what kind of file it is from its name
    os.replace(str(part), str(z))
    try:
        say(stage="Adding it to Blender", pct=85)
        r = subprocess.run([b["exe"], "--background", "--factory-startup", "--command", "extension", "install-file", "--repo",
                            "user_default", "--enable", str(z)], capture_output=True, text=True, timeout=900,
                           env=_tools_blender_env_847(), **_tools_quiet_847())
        ext = root / "blender" / "user" / "extensions" / "user_default" / "mpfb"
        if r.returncode != 0 or not ext.is_dir():
            raise RuntimeError("Blender did not take it (%s)" % (((r.stderr or "") + (r.stdout or "")).strip()[-240:] or r.returncode))
    finally:
        try:
            os.replace(str(z), str(part))   # back to its own name, so the caller tidies it away
        except OSError:
            pass
    return {"path": str(ext), "check": str(ext)}


def _tools_open_847(tid):
    tid = str(tid or "")
    if tid not in _TOOLS_847:
        return {"ok": False, "why": "Opes does not know that tool"}
    b = _tools_kept_847().get("blender")
    if not b:
        return {"ok": False, "why": "Blender is not kept on this computer yet"}
    try:
        exe = b["exe"]
        if sys.platform.startswith("win"):
            launcher = os.path.join(os.path.dirname(exe), "blender-launcher.exe")   # Blender's own, with no console window
            subprocess.Popen([launcher if os.path.isfile(launcher) else exe], env=_tools_blender_env_847(), close_fds=True,
                             creationflags=0x00000008 | 0x00000200)
        else:
            subprocess.Popen([exe], env=_tools_blender_env_847(), close_fds=True, start_new_session=True,
                             stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return {"ok": True}
    except Exception as e:
        log_problem("tools_open(%s)" % tid, sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}


def _tools_remove_847(tid):
    """Removing takes its folder with it (Blender takes MPFB, which lives in its settings, with it); the record goes only once the
    files have gone."""
    tid = str(tid or "")
    t = _TOOLS_847.get(tid)
    if not t:
        return {"ok": False, "why": "Opes does not know that tool"}
    _tools_cancel_847(tid)
    root = _tools_dir_847()
    folder = root / "blender" if tid == "blender" else root / "blender" / "user" / "extensions" / "user_default" / "mpfb"
    try:
        if folder.exists():
            shutil.rmtree(str(folder))
    except Exception:
        log_problem("tools_remove(%s)" % tid, sys.exc_info())
        return {"ok": False, "why": "some of its files are in use: close Blender, then remove it again"}
    with _TOOLS_LOCK_847:
        kept = _tools_read_847("kept.json", {})
        for k in (("blender", "mpfb") if tid == "blender" else (tid,)):
            kept.pop(k, None)
        _tools_write_847("kept.json", kept)
    _tools_log_847("Removed %s" % t["name"], "Its folder went with it%s." % (", and MPFB with it" if tid == "blender" else ""))
    return {"ok": True}


def _tools_ask_blend_847(win):
    """The computer's own file dialog, for one scene. Returns its path, None when she cancelled, or raises."""
    import webview
    if win is None and getattr(webview, "windows", None):
        win = webview.windows[0]
    if win is None:
        raise RuntimeError("no window")
    kinds = getattr(webview, "FileDialog", None)
    dialog = kinds.OPEN if kinds is not None else webview.OPEN_DIALOG
    got = win.create_file_dialog(dialog, allow_multiple=False) or ()   # no type filter: the dialogs read one differently
    if isinstance(got, str):
        got = (got,)
    return str(got[0]) if got else None


def _tools_render_847(win, opts):
    try:
        b = _tools_kept_847().get("blender")
        if not b:
            return {"ok": False, "why": "Blender is not kept on this computer yet"}
        q = "look" if isinstance(opts, dict) and opts.get("quality") == "look" else "final"
        with _TOOLS_LOCK_847:
            if any(not j["done"] for j in _TOOLS_RUNS_847.values()):
                return {"ok": False, "why": "a render is already at work: one at a time"}
        try:
            path = _tools_ask_blend_847(win)
        except Exception:
            log_problem("tools_render: the file dialog", sys.exc_info())
            return {"ok": False, "why": "the file dialog could not be opened"}
        if not path:
            return {"ok": False, "why": "cancelled"}
        if not path.lower().endswith(".blend") or not os.path.isfile(path):
            return {"ok": False, "why": "that is not a Blender scene (a .blend file)"}
        stem = os.path.splitext(os.path.basename(path))[0]
        out_dir = os.path.join(os.path.dirname(path), stem + " renders")
        os.makedirs(out_dir, exist_ok=True)
        cmd = [b["exe"], "-b", "-Y", path, "--python-expr", _TOOLS_EXPR_847[q],
               "-o", os.path.join(out_dir, stem + ("_look_" if q == "look" else "_") + "####"), "-F", "PNG", "-x", "1", "-a"]
        if not sys.platform.startswith("win") and os.path.isfile("/usr/bin/nice"):
            cmd = ["/usr/bin/nice", "-n", "8"] + cmd   # the app stays quick while Blender works
        jid = "r%d" % int(time.time() * 1000)
        j = {"n": 0, "N": 0, "line": "Opening the scene", "done": False, "ok": False, "out": "", "why": "", "proc": None,
             "name": stem, "q": q, "stopped": False}
        with _TOOLS_LOCK_847:
            _TOOLS_RUNS_847[jid] = j
        threading.Thread(target=_tools_render_run_847, args=(j, cmd), name="opes-render", daemon=True).start()
        return {"ok": True, "job": jid}
    except Exception as e:
        log_problem("tools_render", sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}


def _tools_render_run_847(j, cmd):
    def say(**kw):
        with _TOOLS_LOCK_847:
            j.update(kw)
    try:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                             env=_tools_blender_env_847(), **_tools_quiet_847(low=True))
        say(proc=p)
        tail = []
        for raw in p.stdout:
            line = raw.decode("utf-8", "replace").strip()
            if not line:
                continue
            tail = (tail + [line])[-12:]
            m = re.search(r"\bSample (\d+)/(\d+)", line)
            if m:
                say(n=int(m.group(1)), N=int(m.group(2)), line="Tracing the light: sample %s of %s" % (m.group(1), m.group(2)))
                continue
            m = re.search(r"Saved: '(.+)'", line)
            if m:
                say(out=m.group(1), line="Saving the picture")
                continue
            if "Synchroniz" in line or "Loading" in line or "Updating" in line or "Compil" in line:
                say(line="Getting the scene ready")
        rc = p.wait()
        if j["stopped"]:
            say(done=True, ok=False, why="stopped", line="Stopped")
        elif rc == 0 and j["out"] and os.path.isfile(j["out"]):
            say(done=True, ok=True, line="Done: " + os.path.basename(j["out"]))
            _tools_log_847("Rendered %s" % j["name"], "%s, kept beside the scene: %s"
                           % ("A quick look" if j["q"] == "look" else "The final picture", _tools_where_847(j["out"])))
        else:
            why = next((x for x in reversed(tail) if "rror" in x), "") or ("Blender stopped (%s)" % rc)
            say(done=True, ok=False, why=why[:300], line="Stopped")
            _tools_log_847("A render of %s stopped" % j["name"], why[:300])
    except Exception as e:
        log_problem("opes: a render", sys.exc_info())
        say(done=True, ok=False, why=str(e)[:300], line="Stopped")


def _tools_job_847(jid):
    with _TOOLS_LOCK_847:
        j = _TOOLS_RUNS_847.get(str(jid or ""))
        if not j:
            return {"done": True, "ok": False, "why": "no such render", "n": 0, "N": 0, "line": ""}
        return {k: j[k] for k in ("n", "N", "line", "done", "ok", "out", "why")}


def _tools_job_stop_847(jid):
    with _TOOLS_LOCK_847:
        j = _TOOLS_RUNS_847.get(str(jid or ""))
        if not j or j["done"] or not j["proc"]:
            return {"ok": False}
        j["stopped"] = True
        p = j["proc"]
    try:
        p.terminate()
    except Exception:
        pass
    return {"ok": True}


def _tools_show_847(path):
    """A finished picture shown where it is kept: only one a render here made."""
    path = str(path or "")
    with _TOOLS_LOCK_847:
        known = any(j["out"] == path for j in _TOOLS_RUNS_847.values())
    if not known or not os.path.isfile(path):
        return {"ok": False, "why": "that picture is not one Opes made"}
    try:
        if sys.platform == "darwin":
            subprocess.Popen(["/usr/bin/open", "-R", path])
        elif sys.platform.startswith("win"):
            subprocess.Popen(["explorer", "/select,", os.path.normpath(path)])
        else:
            subprocess.Popen(["xdg-open", os.path.dirname(path)])
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "why": str(e)[:200]}


def _load_state():'''

rep('''def _load_state():''', CODE)

open(p, "w", encoding="utf-8").write(s)
print("patched", p)
