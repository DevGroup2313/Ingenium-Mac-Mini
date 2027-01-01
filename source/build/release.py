"""Ingenium release helper (kept outside the repositories).
  python3 release.py bump 4.0 "15 October 2026"   -> version strings in every repo's build files
  python3 release.py desktop                       -> the desktop patches (desktop/) not applied yet, in the Mac and Windows repos
  python3 release.py page                          -> build the page, embed the kit store from the repos' HEADs, copy to all four repos,
                                                      after applying the desktop patches (desktop/) not applied yet (commit them first, then run it again),
                                                      and write each repo's BUILD_INFO.txt with the page's fingerprint. From 6.77 the demo edition is
                                                      built first (into ingenium_demo.html beside this file) and the master page carries its recipe
  python3 release.py info                          -> BUILD_INFO.txt alone, from the pages in the repos
  python3 release.py edition full|gift|demo OUT    -> that edition's release page (stamped, with the kit store), into OUT only
  python3 release.py editions                      -> the three other editions into the Mac mini repository's editions/, with their fingerprints
                                                      (from 6.77 the demo edition is the one "page" built, the very one the master page carries)
  python3 release.py main                          -> 8.96: after the release is pushed, each repository's main follows it (a merge holding the
                                                      release branch's files exactly, marked [skip ci]), as the owner asked: "Every release"
"""
import sys, os, re, json, gzip, base64, subprocess, datetime, shutil, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail  # 6.8.1 (tail.py)
import carried  # 8.34 (carried.py): the apps Ingenium carries, beside its page
import demo_recipe  # 6.77 (demo_recipe.py)
H = os.path.dirname(os.path.abspath(__file__))
R = {"mini": "/home/user/Ingenium-Mac-Mini", "intel": "/home/user/Ingenium-Mac-Intel",
     "win": "/home/user/Ingenium-HPWindows", "fire": "/home/user/Ingenium-Android-fire"}
# 6.9.2: a version may have two parts (6.9) or three (6.9.1): each pattern takes both, so a bump never leaves 6.9.2.1 behind
VER_FILES = [
    ("mini", "Build Mac App.command", r'BUILD_NO="\d+\.\d+(?:\.\d+)?\.', 'BUILD_NO="{v}.'),
    ("mini", ".github/workflows/build-mac.yml", r'V="\d+\.\d+(?:\.\d+)?\.\$', 'V="{v}.$'),
    ("mini", "ingenium.spec", r"'INGENIUM_VERSION', '\d+\.\d+(?:\.\d+)?'", "'INGENIUM_VERSION', '{v}'"),
    ("intel", "Build Mac App.command", r'BUILD_NO="\d+\.\d+(?:\.\d+)?\.', 'BUILD_NO="{v}.'),
    ("intel", ".github/workflows/build-mac.yml", r'V="\d+\.\d+(?:\.\d+)?\.\$', 'V="{v}.$'),
    ("intel", "ingenium.spec", r"'INGENIUM_VERSION', '\d+\.\d+(?:\.\d+)?'", "'INGENIUM_VERSION', '{v}'"),
    ("win", ".github/workflows/build-windows.yml", r'INGENIUM_VERSION=\d+\.\d+(?:\.\d+)?\.\$', 'INGENIUM_VERSION={v}.$'),
    ("win", "installer/Ingenium.iss", r'#define AppVersion "\d+\.\d+(?:\.\d+)?"', '#define AppVersion "{v}"'),
    ("win", "Build Ingenium (Windows).bat", r'set "BUILD_NO=\d+\.\d+(?:\.\d+)?\.', 'set "BUILD_NO={v}.'),
    ("fire", ".github/workflows/build-ios.yml", r'INGENIUM_BUILD=\d+\.\d+(?:\.\d+)?\.\$', 'INGENIUM_BUILD={v}.$'),
    ("fire", ".github/workflows/build-android.yml", r'INGENIUM_BUILD=\d+\.\d+(?:\.\d+)?\.\$', 'INGENIUM_BUILD={v}.$'),
    ("fire", "ingenium_android_project/app/build.gradle", r'\?: "\d+\.\d+(?:\.\d+)?\.\$\{buildDay\}', '?: "{v}.${{buildDay}}'),
]
def bump(v, date):
    for repo, path, pat, rep in VER_FILES:
        p = os.path.join(R[repo], path)
        s = open(p, encoding="utf-8", newline="").read()
        n = len(re.findall(pat, s))
        if n < 1:
            sys.exit("no version in %s:%s" % (repo, path))
        s = re.sub(pat, rep.format(v=v), s)
        open(p, "w", encoding="utf-8", newline="").write(s)
        print("bumped", repo, path, n)
    open(os.path.join(H, "version.json"), "w").write(json.dumps({"v": v, "date": date}))

def git(repo, *a):
    return subprocess.run(["git", "-C", repo] + list(a), check=True, capture_output=True).stdout

def committed(repo):
    out = {}
    for line in git(repo, "ls-tree", "-r", "HEAD").decode().splitlines():
        meta, path = line.split("\t", 1)
        mode, kind = meta.split()[0], meta.split()[1]
        if kind == "blob":
            out[path] = 0o755 if mode == "100755" else 0o644
    return out

REPO_CHECKS = (".github/workflows/studio-check.yml", ".github/workflows/studio-device.yml", ".github/workflows/key-rotation-check.yml",
               ".github/workflows/steps-probe.yml", ".github/workflows/windows-home-check.yml",
               ".github/workflows/kits-proof.yml")  # 7.12: the proof that other apps' kits build, on this repository's own kits_proof
KEYLIKE = re.compile(r"(^|/)signing/|\.(keystore|jks|p12|pfx|pem|key|mobileprovision)$|(^|/)(signing\.properties|SIGNING\.txt)$", re.I)


def wanted(path, kits, source, shared, generated):
    if path in ("ingenium.html", "BUILD_INFO.txt") or path in generated:  # 6.2: BUILD_INFO.txt holds the page's fingerprint
        return False
    # 8.34: nor the apps the page carries beside it (carried.py): they are the page's own, never a kit's
    if path.startswith(carried.PREFIX) and path.endswith(".txt") and "/" not in path:
        return False
    # 6.2: no signing key, and no note of one, ever goes into the page (build_page.py takes out any that is there too)
    if KEYLIKE.search(path):
        return False
    # the page's own sources and tests (source/) and the read-only lineup workflow's inputs stay out of every kit
    # and the images of The Offline Project (brand/), kept in the repositories for her, not installed with the app
    # and the workflow that builds the shells Fabrica fills (6.0), which builds from source/ only
    if path.startswith("source/") or path.startswith("brand/") or path.startswith(".github/lineup/") or path in (".github/workflows/lineup-sources.yml", ".github/workflows/build-shells.yml"):
        return False
    # 6.27: the other editions' pages (editions/, in the Mac mini repository) are hers to give, never part of a kit
    if path.startswith("editions/"):
        return False
    # 6.6: and the repositories' own checks, which run from source/ or probe these builds: in a kit they would start on
    # its first push and fail (the model studio's, the signing key change's, the Windows window's)
    if path.startswith(".github/diag/") or path in REPO_CHECKS:
        return False
    for kit in kits:
        if kit["source"] != source:
            continue
        if kit["paths"] is None:
            return True
        for p in kit["paths"] + (shared if kit.get("shared") else []):
            if path == p or (p.endswith("/") and path.startswith(p)):
                return True
    return False

SLOT = "ingenium-kit-bundle"
def old_bundle(page):
    m = re.search(r'<script id="%s" type="ingenium/kit-bundle-gz" data-bytes="\d+">([^<]*)</script>' % SLOT, page)
    return json.loads(gzip.decompress(base64.b64decode(m.group(1))))

# 6.2: the desktop apps' own side (ingenium_app.py) changes together with the page (desktop/README.md): each patch once, in
# this order, where it has not been applied yet (the mark is a function it adds). Refresh is the Mac's alone.
DESKTOP = [("app_lite_62", "_window_page", ("mini", "intel", "win")), ("app_refresh_62", "_restart_page_process", ("mini", "intel")),
           ("app_ctx_62", "_engine_kvq", ("mini", "intel", "win")), ("app_quick_62", "_quick_page", ("mini", "intel", "win")),
           ("app_guard_62", "_ing_host_ok", ("mini", "intel", "win")), ("app_ctx_63", "_ING_CTX_MAX", ("mini", "intel", "win")),
           ("app_win_64", "_another_copy_is_open", ("mini", "intel", "win")), ("app_train_65", "TRAIN_LR_MORE", ("mini", "intel", "win")),
           ("app_studio_65", "_gguf_to_f32", ("mini", "intel", "win")),
           ("app_frames_67", "_guard_bridge_frames", ("mini", "intel", "win")), ("app_relay_67", "_IngSafeRedirect", ("mini", "intel", "win")),
           ("app_care_671", "_care_attach", ("mini", "intel", "win")), ("app_id_68", "_own_taskbar_identity", ("mini", "intel", "win")),
           ("app_quick_681", "_quick_take_tails", ("mini", "intel", "win")),
           ("app_drives_682", "_models_store_dir", ("mini", "intel", "win")),
           ("app_open_691", "_open_url", ("mini", "intel", "win")),
           ("app_rag_692", "_rag_choose_folder", ("mini", "intel", "win")),
           ("app_rag_693", "_rag_real_steps_ok", ("mini", "intel", "win")),
           ("app_data_692", "_train_text_put", ("mini", "intel", "win")),
           ("app_lend_693", "_share_fit_ctx", ("mini", "intel", "win")),
           ("app_claude_610", "_claude_sessions", ("mini", "intel", "win")),
           ("app_device_6101", "_device_unlock_info", ("mini", "intel", "win")),
           ("app_parts_6102", "_gguf_parts_of", ("mini", "intel", "win")),
           ("app_engine2_6105", "_engine_next_dir", ("mini", "intel", "win")),
           ("app_engine3_6106", "_engine_info_one", ("mini", "intel", "win")), ("app_mcp_614", "X-Upstream-Mcp-Session-Id", ("mini", "intel", "win")),
           ("app_page_619", "_page_choose", ("mini", "intel", "win")), ("app_page_620", "_page_save", ("mini", "intel", "win")),
           ("app_port_655", "_ingenium_holds_port", ("mini", "intel", "win")),
           ("app_cloud_657", "_cloud_box_dir", ("mini", "intel", "win")),
           ("app_keep_666", "_model_later", ("mini", "intel", "win")),
           ("app_lend_681", "_share_pair", ("mini", "intel", "win")),
           ("app_hub_683", "_hub_bring", ("mini", "intel", "win")),
           ("app_disk_686", "_disk_repo", ("mini", "intel", "win")),
           ("app_disk2_687", "_disk_commit", ("mini", "intel", "win")),
           ("app_copy_688", "_copy_now", ("mini", "intel", "win")),
           ("app_refs_691", "# 6.91: sorted, so every start of the app gives the same order", ("mini", "intel", "win")),
           ("app_merge_692", "_disk_merge_begin", ("mini", "intel", "win")),
           ("app_runs_708", "_runs_new", ("mini", "intel", "win")), ("app_runs_710", "_runs_io", ("mini", "intel", "win")),
           ("app_setup_724", "_runs_install_setup", ("mini", "intel", "win")), ("app_runs_728", "_runs_dev_get", ("mini", "intel", "win")),
           ("app_apps_735", "_apps_serve", ("mini", "intel", "win")),
           ("app_seal_737", "_seal_serve", ("mini", "intel", "win")),
           ("app_seal2_738", "_seal_selftest", ("mini", "intel", "win")),
           ("app_ollama_738", "_ollama_chats_find", ("mini", "intel", "win")),
           ("app_speech_739", "_speech_dev_get", ("mini", "intel", "win")),
           ("app_logs_739", "_mac_logs_dir", ("mini", "intel", "win")),
           ("app_profiles_744", "_profile_use", ("mini", "intel", "win")),
           ("app_session_746", "_disk_commit_to", ("mini", "intel", "win")),  # Fabrica's stage 1 (modules/r333.js), approved 19 November 2026
           ("app_disk_749", "_disk_key_hold", ("mini", "intel", "win")),  # 7.49: sealed on the computer's disk (Security; her answer "All of them")
           ("app_disk_750", "_disk_more_750", ("mini", "intel", "win")),  # 7.50: their records too, and texts for training
           ("app_disk_fix_757", "_disk_seal_status", ("mini", "intel", "win")),  # 7.57: the seal's names its own; drive repositories work again
           ("app_pick_757", "_disk_pick_757", ("mini", "intel", "win")),  # 7.57: Fabrica's stage 3, part two, on a drive
           ("app_self_758", "_self_758", ("mini", "intel", "win")),  # 7.58: Ingenium itself, signed and checked (Security)
           ("app_self2_764", "_self2_764", ("mini", "intel", "win")),  # 7.64: part two, the copy her phones and tablets carry
           ("app_ask_770", "_ask_start", ("mini", "intel", "win")),  # 7.70: asking and offering with Accept, each device's use, the memory now
           ("app_zoom_775", "_display_zoom", ("mini", "intel", "win")),  # 7.75: the Mac window zooms its page, to fill a large screen (modules/r368.js)
           ("app_backup_793", "_backup_files_793", ("mini", "intel", "win")),  # 7.93: scheduled backups into a folder she chooses (modules/r395.js)
           ("app_awake_795", "_awake_set_795", ("mini", "intel", "win")),  # 7.95: the computer and its screen awake while Ingenium works or lends; out of App Nap
           ("app_quit_models_797", "_model_find_797", ("mini", "intel", "win")),  # 7.97: the app always quits; a model's file found again
           ("app_links_819", "_links_819", ("mini", "intel", "win")),  # 8.19: every link leaves the app again (the Mac dropped them)
           ("app_port_819", "_port_819", ("mini", "intel", "win")),  # 8.19: the app's address known by the name of the app that answers there
           ("app_tabs_822", "_tabs_822", ("mini", "intel", "win")),  # 8.22: the browser, each site in a web view of its own (ing_tabs.py; modules/r428.js)
           ("app_tools_847", "_tools_847", ("mini", "intel", "win")),  # 8.47: Opes, the tools kept on this computer (modules/r433.js)
           ("app_desk_850", "_desk_sealed_head", ("mini", "intel", "win")),  # 8.50: a sealed earlier desk told as one, with its sign-in (R850)
           ("app_sib_865", "_sib_desk", ("mini", "intel", "win")),  # 8.65: the other app of the family, its work read on this computer (r449)
           ("app_tools_866", "_tools_rec_866", ("mini", "intel", "win")),  # 8.66: Blender 4.5 LTS on Opes, its own copy beside Blender (r433)
           ("app_engine4_867", "_ENGINE_PROVEN_FAILED", ("mini", "intel", "win")),  # 8.68: the newer engine opens a model the proven one refuses
           ("app_usage_868", "_usage_limits_868", ("mini", "intel", "win")),  # 8.68: each answer's limits travel back to the Usage panel (r451)
           ("app_opes_903", "_opes_903", ("mini", "intel", "win")),  # 9.04: Opes, further: add-ons, scenes from recipes, the queue, Made in Opes (r433, r463)
           ("app_opes_904", "_opes_904", ("mini", "intel", "win")),  # 9.04: Opes, the programs beside Blender: Krita, Inkscape, FFmpeg, glTF Transform (r433)
           ("app_blenders_908", "_BL_OWN_908", ("mini", "intel", "win"))]  # 9.08: Blender 5.0, 5.1 and 5.2 beside the newest, each its own copy, on the Mac mini (Apple silicon) only (r433)


def desktop():
    for name, mark, repos in DESKTOP:
        for k in repos:
            p = os.path.join(R[k], "ingenium_app.py")
            if mark in open(p, encoding="utf-8").read():
                if name == "app_tabs_822":   # 8.22: the browser's engine is laid again, so a newer one reaches the apps
                    shutil.copy2(os.path.join(H, "desktop", "ing_tabs.py"), os.path.join(R[k], "ing_tabs.py"))
                continue
            subprocess.run([sys.executable, os.path.join(H, "desktop", name + ".py"), p], check=True)
    self_stamp()


def self_stamp():
    """7.58 (desktop/app_self_758.py): each computer app carries its own release (version.json) and the owner's public keys
    (security/owner_keys.json, checked as the page's are: public halves only, each its own fingerprint), written in at every release."""
    sys.path.insert(0, os.path.normpath(os.path.join(H, "..", "security")))
    import permits
    v = json.load(open(os.path.join(H, "version.json")))["v"]
    keys = json.dumps([{"kid": k["kid"], "x": k["jwk"]["x"], "y": k["jwk"]["y"]} for k in permits.keys()])
    for k in ("mini", "intel", "win"):
        p = os.path.join(R[k], "ingenium_app.py")
        s = open(p, encoding="utf-8").read()
        if "_self_758" not in s:
            continue
        t, n1 = re.subn(r'^_SELF_RELEASE = "[0-9.]*"  # ING-SELF-RELEASE$', lambda m: '_SELF_RELEASE = "%s"  # ING-SELF-RELEASE' % v, s, flags=re.M)
        t, n2 = re.subn(r'^_SELF_KEYS = \[.*\]  # ING-SELF-KEYS$', lambda m: "_SELF_KEYS = %s  # ING-SELF-KEYS" % keys, t, flags=re.M)
        if n1 != 1 or n2 != 1:
            sys.exit("%s: its release or its keys were not found once (%d, %d)" % (p, n1, n2))
        if t != s:
            open(p, "w", encoding="utf-8").write(t)
            print("the computer app's release and keys written in:", k, v)
    # 7.64 (part two): the iPhone, iPad and Fire apps carry the same, as self.json beside their copy of the page (SelfCore reads it)
    phone = json.dumps({"release": v, "keys": json.loads(keys)}, indent=1) + "\n"
    for rel in (("ingenium_android_project", "app", "src", "main", "assets", "self.json"), ("ingenium_ios_project", "Ingenium", "self.json")):
        p = os.path.join(R["fire"], *rel)
        if not os.path.isdir(os.path.dirname(p)):
            sys.exit("%s: no folder for the phones' release and keys" % p)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != phone:
            open(p, "w", encoding="utf-8").write(phone)
            print("the phones' and tablets' release and keys written in:", "/".join(rel), v)


DEMO_PAGE = os.path.join(H, "ingenium_demo.html")  # 6.77: the demo edition of this release, built by page() before the master page
# 8.11: the Full and Gift editions too, built by page() from the same commits, so the master page carries every edition as a recipe
# (demo_recipe.SLOTS) and editions() publishes these very pages. Her words (28 November 2026): "I want all of the editions of all of
# my apps built into the master edition for all of my devices, not just the master edition."
ED_PAGES = {"demo": DEMO_PAGE, "full": os.path.join(H, "ingenium_full.html"), "gift": os.path.join(H, "ingenium_gift.html")}


def whats_new_check(v):
    """8.19: the Guide's What is new (modules/r222.js, NEW) must speak of the version being made, and of no later one, or nothing is
    made. Her words (29 November 2026): "The "What's new" pill on Ingenium's Guide has not been updated since Build 8.07 ... ensure
    that this never happens again since this is really important." It had stopped at 8.10, with 8.07 written first."""
    t = open(os.path.join(H, "modules", "r222.js"), encoding="utf-8").read()
    i = t.find("var NEW=[")
    j = t.find("]];", i)
    if i < 0 or j < 0:
        sys.exit("modules/r222.js: What is new (var NEW=[...]) was not found")
    vs = re.findall(r'\["([0-9]+(?:\.[0-9]+)+)",', t[i:j + 2])
    key = lambda x: tuple(int(n) for n in x.split("."))
    if v not in vs:
        sys.exit("What is new (modules/r222.js) has no line for %s: write what this version changes there first" % v)
    later = sorted({x for x in vs if key(x) > key(v)}, key=key)
    if later:
        sys.exit("What is new (modules/r222.js) speaks of %s, later than this version (%s)" % (", ".join(later), v))
    print("What is new: %d lines for %s, %d lines in all" % (vs.count(v), v, len(vs)))


def build(out, edition="master", demo=None, others=None):
    """The release page of one edition (editions.py: master, full, gift, demo) into out: built, stamped with the version,
    and given the kit store read from the repositories' last commits. Returns the page.
    6.77: demo names the demo edition built just before (the same commits, the same day): the master page is given its recipe
    (demo_recipe.py), so The Offline Project it makes holds Ingenium's demo edition, never the master edition itself."""
    vj = json.load(open(os.path.join(H, "version.json")))
    whats_new_check(vj["v"])  # 8.19: never a version without its lines in What is new
    desktop()
    subprocess.run([sys.executable, os.path.join(H, "build_page.py"), out], check=True,
                   env=dict(os.environ, ING_RELEASE="1", ING_EDITION=edition))  # 6.1: modules held.json names stay out of a release
    pg = tail.untail(open(out, encoding="utf-8").read())  # 6.8.1: the blocks carried for later back in their places
    pg, n = re.subn(r'var ING_VERSION="[0-9.]+",ING_PAGE_DATE="[^"]*";', 'var ING_VERSION="%s",ING_PAGE_DATE="%s";' % (vj["v"], vj["date"]), pg)
    assert n == 1, "ING_VERSION"
    ob = old_bundle(pg)
    kitdef = ob["kits"]
    if os.path.exists(os.path.join(H, "kits", "kits.json")):  # 6.2: kept in the sources (kits/)
        kitdef = json.load(open(os.path.join(H, "kits", "kits.json"), encoding="utf-8"))
    sources = {"fire": R["fire"], "mac": R["mini"], "windows": R["win"]}
    # 6.2: the kit store is read from each repository's last commit, so a change not committed yet (a version bumped, a
    # desktop patch just applied) would be missing from the kits: commit it first
    for source, repo in sources.items():
        loose = [l[3:] for l in git(repo, "status", "--porcelain").decode().splitlines()
                 if wanted(l[3:].strip('"'), kitdef["kits"], source, kitdef["shared_mobile"], kitdef["generated"])]
        if loose:
            sys.exit("%s: commit these first, or the kits would not carry them: %s" % (repo, ", ".join(loose)))
    files, commits, total = [], {}, 0
    for source, repo in sources.items():
        commits[source] = git(repo, "rev-parse", "--short=7", "HEAD").decode().strip()
        for path, mode in sorted(committed(repo).items()):
            if not wanted(path, kitdef["kits"], source, kitdef["shared_mobile"], kitdef["generated"]):
                continue
            data = git(repo, "show", "HEAD:" + path)
            total += len(data)
            e = {"s": source, "p": path, "m": mode}
            try:
                t = data.decode("utf-8")
                if "\x00" in t:
                    raise UnicodeDecodeError("utf-8", data, 0, 1, "binary")
                e["t"] = t
            except UnicodeDecodeError:
                e["b"] = base64.b64encode(data).decode("ascii")
            files.append(e)
    tested = ob["tested"]
    tj = os.path.join(H, "tested.json")
    if os.path.exists(tj):
        tested = json.load(open(tj))
    # 6.2: the kits' guides and definitions are kept in the sources (kits/), where they are read and changed
    guides = ob["guides"]
    kd = os.path.join(H, "kits")
    if os.path.isdir(os.path.join(kd, "guides")):
        guides = {g: open(os.path.join(kd, "guides", g), encoding="utf-8").read() for g in sorted(os.listdir(os.path.join(kd, "guides"))) if g.endswith(".md")}
    if os.path.exists(os.path.join(kd, "tested.json")) and not os.path.exists(tj):
        tested = json.load(open(os.path.join(kd, "tested.json"), encoding="utf-8"))
    # 8.19: the kit store is dated by the release (version.json), never by the clock. The editions are built one after another; when
    # midnight fell between them, the date at the head of the store differed, the compressed stores shared no bytes, and the master page
    # carried each edition's store whole in its recipe (112 MB, more than GitHub keeps in one file). The same commits now give the same store.
    bundle = {"v": 1, "made": vj["date"], "commits": commits,
              "kits": kitdef, "guides": guides, "tested": tested, "files": files}
    raw = json.dumps(bundle, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    b64 = base64.b64encode(gzip.compress(raw, compresslevel=9, mtime=0)).decode("ascii")
    block = '<script id="%s" type="ingenium/kit-bundle-gz" data-bytes="%d">%s</script>' % (SLOT, len(raw), b64)
    pg, n = re.subn(r'<script id="%s"[^>]*>[^<]*</script>' % SLOT, lambda m: block, pg, count=1)
    assert n == 1 and pg.rstrip().endswith("</html>")
    if demo:  # 6.77: the demo edition's recipe, proved to give it back whole before it travels (demo_recipe.embed)
        assert edition == "master", "only the master edition carries the demo edition"
        pg, rec = demo_recipe.embed(pg, open(demo, encoding="utf-8").read())
        if rec["version"] != vj["v"]:
            sys.exit("the demo edition given is version %s, not %s" % (rec["version"], vj["v"]))
        if not any(s.get("id") == SLOT for s in rec["srcs"]):
            print("NOTE: the demo edition's kit store differs from this page's, so it is carried whole (were both built from the same commits?)")
    for ek, ep in sorted((others or {}).items()):  # 8.11: the Full and Gift editions' recipes, proved the same way
        assert edition == "master", "only the master edition carries the other editions"
        pg, rec = demo_recipe.embed(pg, open(ep, encoding="utf-8").read(), ek)
        if rec["version"] != vj["v"]:
            sys.exit("the %s edition given is version %s, not %s" % (ek, rec["version"], vj["v"]))
        if not any(s.get("id") == SLOT for s in rec["srcs"]):
            print("NOTE: the %s edition's kit store differs from this page's, so it is carried whole (were both built from the same commits?)" % ek)
    pg = tail.tail(pg)  # 6.8.1: and at the end of the page again, after its last part
    open(out, "w", encoding="utf-8").write(pg)
    # 7.66: the page's size in bytes as written (UTF-8); len(pg) is the length of its text, a little shorter (7.65's notes gave that)
    print("%s edition: page %d bytes; kit store %d files (%.0f KB) from %s" % (edition, len(pg.encode("utf-8")), len(files), total / 1024, commits))
    return pg


def page():
    """The master edition into the four repositories (the owner's own apps are built from it).
    6.77: the demo edition is built first, from the same commits, and the master page carries it as a recipe.
    8.11: the full and gift editions too: the master page carries all three, and editions() publishes these very pages."""
    # 8.21: the kit store is read from each repository's last commit for each edition and again for the master; a commit made to one of
    # them while the page is built gives the editions and the master different stores, and the master then carries every edition's store
    # whole (8.21's first build: 111 MB). The commits are taken at the start and checked before each part: nothing is committed meanwhile.
    heads = {k: git(repo, "rev-parse", "HEAD").decode().strip() for k, repo in R.items()}

    def still():
        moved = [k for k, repo in R.items() if git(repo, "rev-parse", "HEAD").decode().strip() != heads[k]]
        if moved:
            sys.exit("a repository moved while the page was being built (%s): commit nothing to the four repositories during "
                     "\"release.py page\", then run it again" % ", ".join(moved))
    for ek in ("demo", "full", "gift"):
        still()
        build(ED_PAGES[ek], ek)
    still()
    pg = build(os.path.join(H, "ingenium.html"), demo=DEMO_PAGE, others={k: ED_PAGES[k] for k in ("full", "gift")})
    still()
    # 8.34: her apps and the Offline Project's demonstrations go beside the page, each in a file of its own (carried.py), so the page has
    # room to grow and a new app is a new file. Her words: "I want more space added to Ingenium's page, there should be no limits."
    built = pg
    pg, side = carried.split(pg, os.path.join(H, "apps", "builtin"))
    # and back again before anything is written, as every app's build does (its spec, tools/app_page.py): each text checked by its length
    # and fingerprint, and the page put together again must be the very page built. An app made from its compressed page
    # (data-carried-from) had no text in the page built, so whole() checks it alone.
    back = carried.whole(pg, dict(side))
    if "data-carried-from=" not in built and back != built:
        sys.exit("carried: the page put together again is not the page built; nothing was written")
    built = back = None
    # GitHub keeps no file over 100 MiB: say so here, before anything is committed, rather than at the push
    if len(pg.encode("utf-8")) > 100 * 1024 * 1024:
        sys.exit("the master page is %d bytes, more than GitHub keeps in one file (100 MiB)" % len(pg.encode("utf-8")))
    for nm, text in side:
        if len(text) > 100 * 1024 * 1024:
            sys.exit("%s is %d bytes, more than GitHub keeps in one file (100 MiB)" % (nm, len(text)))
    for k, repo in R.items():
        open(os.path.join(repo, "ingenium.html"), "w", encoding="utf-8").write(pg)
        carried.write(repo, side)
        # the tool that puts the page together again travels with it: every app's build runs it
        shutil.copy2(os.path.join(H, "carried.py"), os.path.join(repo, "tools", "carried.py"))
    print("the master page: %d bytes, and %d files beside it (%d bytes): %s" % (len(pg.encode("utf-8")), len(side), sum(len(t) for _, t in side),
          ", ".join("%s %.1f MB" % (nm, len(t) / 1e6) for nm, t in side)))
    ship_rag()
    papers()
    info()
    sync_sources()


# 8.33: the papers stand alike in all four repositories. Until now they were copied by hand, and the privacy notice mended in the Mac
# mini repository (its section 4 had run a paragraph into the list above it) stayed joined in the other three. TERMS.txt and
# PRIVACY.txt are written from the card itself (source/licence/terms_txt.py) and THIRD_PARTY_NOTICES.txt is the Mac mini's; then
# all three are copied, with Clavis's licence and its own notices (Ingenium's notices, number 19) in each licences/ folder.
PAPERS = ("TERMS.txt", "PRIVACY.txt", "THIRD_PARTY_NOTICES.txt")


def papers():
    tt = os.path.join(R["mini"], "source", "licence", "terms_txt.py")
    subprocess.run([sys.executable, "-I", tt], check=True)
    clavis = {"Clavis-LICENCE.txt": os.path.join(R["mini"], "source", "licence", "LICENCE_clavis.txt"),
              "Clavis-THIRD_PARTY_NOTICES.txt": os.path.join(H, "apps", "builtin", "clavis_notices.txt")}
    for f, src in clavis.items():
        if not os.path.exists(src):
            sys.exit("papers: %s is missing (run apps/clavis_bring.py with Clavis's repository)" % src)
    for k, repo in R.items():
        if k != "mini":
            for f in PAPERS:
                shutil.copy2(os.path.join(R["mini"], f), os.path.join(repo, f))
        os.makedirs(os.path.join(repo, "licences"), exist_ok=True)
        for f, src in clavis.items():
            shutil.copy2(src, os.path.join(repo, "licences", f))
    print("papers: TERMS.txt, PRIVACY.txt and THIRD_PARTY_NOTICES.txt alike in the four repositories, with Clavis's licence and notices")


# 6.59: the folder search travels beside the page in the Mac and Windows apps (source/rag/README.md, "How it is built and shipped"):
# its own files into each desktop repository's rag/ (the build workflows add rag/vendor/ from Mini's release "rag-vendor", checked
# against tools/rag_vendor.sha256, and the specs carry rag/ into the app). Not the Fire and iPhone repository: desktop only.
RAG_FILES = ("main.js", "folders.js", "indexer.js", "parse.worker.js", "chunker.js", "embedder.js", "embedder.worker.js",
             "store.js", "store.worker.js", "retriever.js", "ftsquery.js", "prompt.js", "scheduler.js", "scheduler.worker.js",
             "reranker.js", "reranker.worker.js", "vendor.json",
             "seal.js")   # 7.59: the index sealed with each profile's key
# 7.59: the zip the workflow rag-vendor.yml made from 7.59's vendor.json (21 November 2026, 03:28 UTC, run 44861236709): the same
# 28 files as 6.63's (57db28f7...), compared file by file, and @noble/ciphers 2.4.0's five in noble/ (each identical to the files
# fetch_vendor.py took from the registry's tarball after its sha512 check); only VENDOR.txt differs otherwise
RAG_VENDOR_SHA256 = "2210500fdf5f60f47f6e0bceba1e4acda1a8e7c2d08a44d2ce70d0c9a01c0055"   # rag-vendor.zip, release rag-vendor


def ship_rag():
    import shutil
    src = os.path.join(H, "..", "rag")
    for k in ("mini", "intel", "win"):
        dst = os.path.join(R[k], "rag")
        os.makedirs(dst, exist_ok=True)
        for f in os.listdir(dst):
            if f not in RAG_FILES and os.path.isfile(os.path.join(dst, f)):
                os.remove(os.path.join(dst, f))
        for f in RAG_FILES:
            shutil.copy2(os.path.join(src, f), os.path.join(dst, f))
        os.makedirs(os.path.join(R[k], "tools"), exist_ok=True)
        open(os.path.join(R[k], "tools", "rag_vendor.sha256"), "w", encoding="utf-8", newline="\n").write(
            RAG_VENDOR_SHA256 + "  rag-vendor.zip\n")
        # 6.62: the optional reranker, fetched by the build workflows from its pinned Hugging Face revision, each file checked
        rr = [e for e in json.load(open(os.path.join(src, "vendor.json"), encoding="utf-8"))["hf"] if "reranker" in e.get("role", "")][0]
        lines = ["# model " + rr["repo"], "# revision " + rr["revision"]] + [sha + "  " + f for f, sha in sorted(rr["files"].items())]
        open(os.path.join(R[k], "tools", "rag_reranker.sha256"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("rag/ copied to the Mac and Windows repositories")


def info():
    """6.2: each release names its build and lists its fingerprint (SHA-256) in BUILD_INFO.txt, as the licence says
    (LICENCE.txt, version 3 from 6.7), in each of the four repositories (../security/fingerprint.py)."""
    sys.path.insert(0, os.path.join(H, "..", "security"))
    import fingerprint
    vj = json.load(open(os.path.join(H, "version.json")))
    ed = os.environ.get("ING_EDITION", "master")
    for k, repo in R.items():
        pg = os.path.join(repo, "ingenium.html")
        t = open(pg, encoding="utf-8").read()
        m = re.search(r'var ING_VERSION="([0-9.]+)",ING_PAGE_DATE="([^"]*)";', t)
        if not m or m.group(1) != vj["v"]:
            sys.exit("%s: the page is not version %s" % (pg, vj["v"]))
        head = ["Ingenium", "Version: %s (%s)" % (vj["v"], vj["date"]), "Edition: %s" % ed,
                "Copyright (c) 2026 Yannie D. Forest. All rights reserved. See LICENCE.txt.",
                "The page below, with the files it names beside it (carried-*.txt), is the app itself. The %s apps built from"
                " this repository carry it whole again (tools/carried.py puts each file back in its place, checked by its length and"
                " fingerprint), with their build number stamped in%s, so each build's summary on GitHub lists the fingerprint of the"
                " copy inside it too."
                % ({"fire": "Fire, Android, iPhone and iPad", "win": "Windows"}.get(k, "Mac"),
                   " and without its WebAssembly engine (tools/app_page.py)" if k == "fire" else " (tools/stamp_build.py)")]
        p = os.path.join(repo, "BUILD_INFO.txt")
        open(p, "w", encoding="utf-8", newline="").write("\n".join(head) + "\n")
        # 8.34: and the files the page carries beside it, each with its own fingerprint (carried.py)
        fingerprint.write(p, ["ingenium.html"] + carried.names(t))
        # and the page whole again, as the computer apps carry it before their build number is stamped in: the fingerprint Security
        # reads in the app (desktop/app_self_758.py leaves the build number out)
        w = carried.whole(t, repo) if carried.names(t) else t
        wb = w.encode("utf-8")
        with open(p, "a", encoding="utf-8", newline="") as f:
            f.write("  %s  ingenium.html made whole again (%d bytes): the page inside the apps, before their build number is stamped in\n"
                    % (hashlib.sha256(wb).hexdigest(), len(wb)))
        w = wb = None
        print("BUILD_INFO.txt:", repo, fingerprint.sha(pg)[:16])

def editions():
    """6.65: the three other editions (full, gift, demo) into the Mac mini repository's editions/, and editions/README.txt brought
    up to date: its first line names the version, its last lines the fingerprints (until 6.64 this was done by hand)."""
    sys.path.insert(0, os.path.join(H, "..", "security"))
    import fingerprint
    vj = json.load(open(os.path.join(H, "version.json")))
    d = os.path.join(R["mini"], "editions")
    names = ["ingenium_%s.html" % e for e in ("full", "gift", "demo")]
    # 6.77: the demo edition is the very one page() built and the master page carries (its fingerprint is in the page's slot);
    # 8.11: so are the full and gift editions, each in its own slot. An edition the master page does not carry is built here.
    mp = open(os.path.join(R["mini"], "ingenium.html"), encoding="utf-8").read()
    whole_rows, side = [], {}
    for e, n in zip(("full", "gift", "demo"), names):
        slot = re.search(r'<script id="(?:ing-tail:)?%s"[^>]*\bdata-sha256="([0-9a-f]{64})"' % demo_recipe.SLOTS[e], mp)
        if slot:
            if not os.path.exists(ED_PAGES[e]) or fingerprint.sha(ED_PAGES[e]) != slot.group(1):
                sys.exit("the %s edition the master page carries is not beside release.py: run release.py page again" % e)
            import shutil
            shutil.copyfile(ED_PAGES[e], os.path.join(d, n))
            print("%s edition: the one the master page carries (%s)" % (e, slot.group(1)[:16]))
        else:
            build(os.path.join(d, n), e)
        t = open(os.path.join(d, n), encoding="utf-8").read()
        m = re.search(r'var ING_VERSION="([0-9.]+)"', t)
        assert m and m.group(1) == vj["v"], n
        # 9.17 (1 January 2027): each edition in the repositories' form, as the master page is (carried.py): its largest blocks (Clavis
        # in the full edition's browser, the street of Babylon, the instruments' pictures, the Quiet Screen's visits) in files beside it.
        # Every edition now carries what the master's heads carry (her word of full parity), and the full edition, whole, is more than
        # GitHub keeps in one file (100 MiB). The apps put each file back in its place when they build (tools/get_editions.py); a page
        # served with its files fetches each the first time it is wanted, checked against the length and fingerprint the page names.
        whole_rows.append("  %s  whole:%s (%d bytes)" % (hashlib.sha256(t.encode("utf-8")).hexdigest(), n, len(t.encode("utf-8"))))
        sp, files = carried.split(t, base=os.path.join(H, "apps", "builtin"), also=("wb-clavis-page",))
        for nm, text in files:
            if nm in side and side[nm] != text:
                sys.exit("editions: %s would hold two different texts (two editions carry different blocks of that name)" % nm)
            side[nm] = text
        back = carried.whole(sp, dict(files))   # (as page() checks the master: the very page built, unless a block was made from a file)
        if "data-carried-from=" not in t and back != t:
            sys.exit("editions: %s does not come back whole from its files" % n)
        back = None
        if len(sp.encode("utf-8")) > 100 * 1024 * 1024:
            sys.exit("editions: %s is %d bytes, more than GitHub keeps in one file (100 MiB)" % (n, len(sp.encode("utf-8"))))
        for nm, text in files:
            if len(text) > 100 * 1024 * 1024:
                sys.exit("editions: %s is %d bytes, more than GitHub keeps in one file (100 MiB)" % (nm, len(text)))
        open(os.path.join(d, n), "w", encoding="utf-8", newline="").write(sp)
        print("%s: %d bytes in the repositories' form, %d beside it in %d files" % (n, len(sp.encode("utf-8")), sum(len(x) for _, x in files), len(files)))
        t = sp = files = None
    kept = carried.write(d, sorted(side.items()))   # (any carried file of an earlier release that no edition names is taken away)
    p = os.path.join(d, "README.txt")
    s = open(p, encoding="utf-8").read()
    title = "Ingenium %s (%s): the other editions" % (vj["v"], vj["date"])
    lines = s.split("\n")
    assert lines[0].startswith("Ingenium ") and set(lines[1]) == {"="}, "editions/README.txt: its first two lines"
    lines[0], lines[1] = title, "=" * len(title)
    s = "\n".join(lines)
    head = "Fingerprints (SHA-256). A copy whose fingerprint differs is not the owner's release:"
    k = s.find(head)
    assert k > 0, "editions/README.txt: its fingerprints"
    rows = ["  %s  %s (%d bytes)" % (fingerprint.sha(os.path.join(d, n)), n, os.path.getsize(os.path.join(d, n))) for n in names]
    rows += ["  %s  %s (%d bytes)" % (fingerprint.sha(os.path.join(d, nm)), nm, os.path.getsize(os.path.join(d, nm))) for nm in kept]
    rows += ["", "Each page whole, once the files beside it are back in their places (tools/get_editions.py does so):"] + whole_rows
    open(p, "w", encoding="utf-8", newline="").write(s[:k] + head + "\n" + "\n".join(rows) + "\n")
    print("\n".join(rows))
    print("next, once the editions are committed and pushed: release.py main (main follows every release)")


def sync_sources():
    """The page's sources travel with it: the Mac mini repository keeps them under source/ (no build starts from it)."""
    import shutil, glob as _g
    dst = os.path.join(R["mini"], "source", "build")
    if not os.path.isdir(dst) or os.path.realpath(dst) == os.path.realpath(H):
        return
    for f in ("build_page.py", "release.py", "demo_recipe.py", "version.json", "held.json", "master_seal.json", "lx_layers.json", "pdf_widths.json", "lx_fonts.json"):
        shutil.copy2(os.path.join(H, f), os.path.join(dst, f))
    md = os.path.join(dst, "modules")
    os.makedirs(md, exist_ok=True)
    have = set(os.path.basename(m) for m in _g.glob(os.path.join(H, "modules", "*.js")))
    for m in _g.glob(os.path.join(md, "*.js")):
        if os.path.basename(m) not in have:
            os.remove(m)
    for m in have:
        shutil.copy2(os.path.join(H, "modules", m), os.path.join(md, m))
    # R126: Lector's recipe (her rules, the verified sources, her kinds of document), which build_page.py writes in
    os.makedirs(os.path.join(dst, "recipe"), exist_ok=True)
    shutil.copy2(os.path.join(H, "recipe", "recipe.json"), os.path.join(dst, "recipe", "recipe.json"))
    print("sources copied to", os.path.dirname(dst))

def to_main():
    """8.96 (28 December 2026): each repository's main follows every release. GitHub shows a repository's main on its front page, and
    main had stood at 14 November while every release since was made on another branch. The owner's words: "the Ingenium new builds are
    still not on GitHub"; asked to merge into main, "Merge into main"; asked whether to do so at every release, "Every release".
    After a release is pushed, main becomes a merge of the release branch (the branch each repository here stands on): its two parents
    are main and the branch, and its files are the branch's exactly. It is marked [skip ci], so no build starts from it. If main has a
    change of its own since the last such merge, nothing is merged in that repository: the change is shown, to be kept by hand.
    RELEASE_TRAILERS, if set, ends the merge's message (the lines a session adds to its commits)."""
    v = json.load(open(os.path.join(H, "version.json")))["v"]
    run = lambda repo, *a: subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True)
    for k, repo in R.items():
        br = git(repo, "rev-parse", "--abbrev-ref", "HEAD").decode().strip()
        mine = "+refs/heads/%s:refs/remotes/origin/%s" % (br, br)
        if git(repo, "rev-parse", "--is-shallow-repository").decode().strip() == "true":
            # 9.03: a copy holding little history (a shallow one) fetches main's last two commits alone, without their files: the
            # whole history (several gigabytes) filled this computer's disk on 29 December 2026. The merge needs only main's commit and
            # its parents' (their trees are named inside them), and the branch's files, which are here.
            git(repo, "config", "extensions.partialClone", "origin")
            git(repo, "config", "remote.origin.promisor", "true")
            git(repo, "fetch", "-q", "--depth=2", "--filter=tree:0", "origin", "+refs/heads/main:refs/remotes/origin/main")
            git(repo, "fetch", "-q", "origin", mine)
        else:
            git(repo, "fetch", "-q", "origin", "+refs/heads/main:refs/remotes/origin/main", mine)
        b = git(repo, "rev-parse", "origin/" + br).decode().strip()
        m = git(repo, "rev-parse", "origin/main").decode().strip()
        if git(repo, "rev-parse", "HEAD").decode().strip() != b:
            sys.exit("%s: %s here is not the branch as it stands on GitHub: push it (or bring it up to date) first" % (k, br))
        parents = git(repo, "rev-list", "--parents", "-n", "1", m).decode().split()[1:]
        if b == m or b in parents or run(repo, "merge-base", "--is-ancestor", b, m).returncode == 0:
            print("%s: main already holds %s" % (k, b[:7]))
            continue
        last = run(repo, "rev-parse", "-q", "--verify", "origin/main^2").stdout.strip()
        tree = lambda c: git(repo, "rev-parse", c + "^{tree}").decode().strip()
        if not last or tree(m) != tree(last):
            own = run(repo, "log", "--oneline", "--no-merges", "-n", "5", "origin/main", "^" + (last or b)).stdout.strip()
            sys.exit("%s: main has changes of its own since the last merge from %s, so nothing was merged:\n%s" % (k, br, own or "(see main)"))
        msg = ("Ingenium %s: main follows the release [skip ci]\n\nThe owner's word (28 December 2026), asked whether main should follow "
               "every release: \"Every release\". Its files are those of %s at %s, exactly; release.py main made this merge.\n" % (v, br, b[:7]))
        if os.environ.get("RELEASE_TRAILERS"):
            msg += "\n" + os.environ["RELEASE_TRAILERS"].strip() + "\n"
        c = subprocess.run(["git", "-C", repo, "commit-tree", tree(b), "-p", m, "-p", b], input=msg, capture_output=True, text=True, check=True).stdout.strip()
        if run(repo, "diff", "--quiet", b, c).returncode != 0:
            sys.exit("%s: the merge's files differ from the branch's; nothing was pushed" % k)
        for i in range(3):
            if run(repo, "push", "-q", "origin", "%s:refs/heads/main" % c).returncode == 0:
                break
        else:
            sys.exit("%s: main could not be pushed (GitHub refused it three times); nothing else changed" % k)
        print("%s: main follows the release: %s, the files of %s at %s" % (k, c[:7], br, b[:7]))


if __name__ == "__main__":
    if sys.argv[1] == "bump":
        bump(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "desktop":
        desktop()
    elif sys.argv[1] == "page":
        page()
    elif sys.argv[1] == "info":
        info()
    elif sys.argv[1] == "rag":
        ship_rag()
    elif sys.argv[1] == "editions":
        editions()
    elif sys.argv[1] == "main":
        to_main()
    elif sys.argv[1] == "edition":
        build(sys.argv[3], sys.argv[2])
