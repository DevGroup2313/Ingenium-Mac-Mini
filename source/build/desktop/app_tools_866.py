"""Ingenium 8.66 (Phaistos 3.60): Blender 4.5 LTS on Opes, beside Blender 5.3 (the page is modules/r433.js).

Her words (21 December 2026): "Please build the official Blender 4.5 LTS (the version the Citadelle was made with) into both Ingenium's
and Phaistos's Opes page as well as any additional tools and ressources that were used."

So Opes can get, check, keep, open and render with Blender 4.5 LTS as well as Blender 5.3, each its own copy, from its makers' own
address (download.blender.org/release/Blender4.5/), with the size and the SHA-256 they publish (read on 21 December 2026 from
blender-4.5.18.sha256; 4.5.18, of 15 December 2026, is the newest 4.5 release there that day, and the folder's own list gives the
sizes). Which 4.5 release the Citadelle was rendered with is not written down anywhere in its folder (its notes say "Blender 4.5 LTS"
only), so the page says "4.5 LTS" and the version it would get, never a patch number for the Citadelle.

  Blender 4.5 LTS  kept in tools/blender45/<version>, its own settings and add-ons in tools/blender45/user (BLENDER_USER_RESOURCES:
                   Blender reads one folder for all its user files when it is set, whatever its version, so the two Blenders never
                   share settings written by the other). Removing it takes only its own folder; removing Blender 5.3 never touches it.
  An Intel Mac     Blender publishes no build after 4.5 for an Intel Mac, so there the Blender above is already 4.5 LTS: one copy
                   serves both, and the 4.5 LTS row says so and points to it (tools_state gives "same": "blender").

Every function keeps its name and its answer; only these change:
  tools_state()            each tool as before, and for blender45 on an Intel Mac: same
  tools_get("blender45")   its own copy (refused on an Intel Mac, with the reason)
  tools_open("blender45")  opens Blender 4.5 LTS, with its own settings
  tools_remove("blender45")  removes its folder only
  tools_render({tool, quality})  tool "blender45" renders with Blender 4.5 LTS; anything else with Blender as before

    python3 build/desktop/app_tools_866.py <repo>/ingenium_app.py      (after app_tools_847.py)
Test: python3 -I rig/t_866_tools.py <ingenium_app.py patched by this> [--real]   (--real: Blender 4.5 LTS got for real, on Linux)"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_tools_rec_866" in s:
    print("already patched", p)
    sys.exit(0)
if "_tools_847" not in s:
    sys.exit("%s: Opes's tools (app_tools_847.py) are not in it yet" % p)

# the tool itself: its makers' own builds for each computer, with their size and fingerprint
rep('''    "mpfb": {"name": "MPFB", "needs": "blender"''', '''    # 8.66: Blender 4.5 LTS, its own copy beside Blender 5.3 (her words, 21 December 2026: "the version the Citadelle was made
    # with"); its newest release, 4.5.18 (15 December 2026), read on 21 December 2026 from
    # download.blender.org/release/Blender4.5/blender-4.5.18.sha256, the sizes from the list of that folder
    "blender45": {"name": "Blender 4.5 LTS", "hosts": ("download.blender.org",), "builds": {
        "mac-arm64": ("4.5.18", "https://download.blender.org/release/Blender4.5/blender-4.5.18-macos-arm64.dmg", 311549057,
                      "b3d17097e7ae8550183897d4a7455cabb96cfb4dfe9c377d7a9085d23c6cf507"),
        "mac-x64": ("4.5.18", "https://download.blender.org/release/Blender4.5/blender-4.5.18-macos-x64.dmg", 339781312,
                    "3a63826aa6611f00cfbd1dd6d5861af3c59559a45a7c233c53777b10924dee35"),
        "win-x64": ("4.5.18", "https://download.blender.org/release/Blender4.5/blender-4.5.18-windows-x64.zip", 398359975,
                    "a30713554b8fe83e92114d7792a75cbc5204333b6edd886852c82195572a6c34"),
        "win-arm64": ("4.5.18", "https://download.blender.org/release/Blender4.5/blender-4.5.18-windows-arm64.zip", 254451863,
                      "a714ee15dfb68b67a7bbec837229e00952a562a2e1446bfd153b09673db273d9"),
        "linux-x64": ("4.5.18", "https://download.blender.org/release/Blender4.5/blender-4.5.18-linux-x64.tar.xz", 377791068,
                      "1109ac2261edee8d1074283ddefc6f150a7590e1d6c73ac00144ce64cc81ffad")}},
    "mpfb": {"name": "MPFB", "needs": "blender"''')

# on an Intel Mac the Blender above is Blender 4.5 LTS itself (Blender's lists of 5.0 to 5.3 hold Apple silicon Mac builds only, read
# again on 21 December 2026), so it moves to the same newest 4.5 release; a 4.5 copy already kept there stays kept, and serves both rows
rep('''        "mac-x64": ("4.5.9", "https://download.blender.org/release/Blender4.5/blender-4.5.9-macos-x64.dmg", 335828094,
                    "00c8a433504291374bfa045c0c2d708a779f8abc8400b4718fdd11c117486fa4"),''', '''        "mac-x64": ("4.5.18", "https://download.blender.org/release/Blender4.5/blender-4.5.18-macos-x64.dmg", 339781312,
                    "3a63826aa6611f00cfbd1dd6d5861af3c59559a45a7c233c53777b10924dee35"),  # 8.66: 4.5.18, as Blender 4.5 LTS''')

# its own settings folder, and the Blender a key means
rep('''def _tools_blender_env_847():
    """Every Blender the app starts keeps its settings and add-ons in the app's own folder (never those of a Blender she installed)."""
    env = dict(os.environ)
    user = _tools_dir_847() / "blender" / "user"''', '''def _tools_rec_866(tid):
    """8.66: the Blender a key means, as (the tool whose copy it is, its record). Blender 4.5 LTS is its own copy, except on an Intel
    Mac, where the Blender above is already 4.5 LTS (Blender makes no newer build for one): there both keys mean that one copy."""
    kept = _tools_kept_847()
    if tid == "blender45" and "blender45" not in kept and _tools_plat_847() == "mac-x64":
        b = kept.get("blender")
        if b and str(b.get("version", "")).startswith("4.5"):
            return "blender", b
    return tid, kept.get(tid)


def _tools_blender_env_847(tid="blender"):
    """Every Blender the app starts keeps its settings and add-ons in the app's own folder (never those of a Blender she installed);
    8.66: Blender 4.5 LTS in a folder of its own (blender45/user), so the two Blenders never read each other's settings."""
    env = dict(os.environ)
    user = _tools_dir_847() / ("blender45" if tid == "blender45" else "blender") / "user"''')

# what is offered: on an Intel Mac, the 4.5 LTS row points to the Blender above
rep('''            tools[tid] = e
''', '''            if tid == "blender45" and plat == "mac-x64":
                e["same"] = "blender"   # 8.66: Blender above is 4.5 LTS on an Intel Mac; one copy serves both
            tools[tid] = e
''')
rep('''        return {"ok": False, "why": "its makers publish no copy for this computer"}
''', '''        return {"ok": False, "why": "its makers publish no copy for this computer"}
    if tid == "blender45" and plat == "mac-x64":
        return {"ok": False, "why": "on this Mac, Blender above is already 4.5 LTS (Blender makes no newer build for an Intel Mac), "
                                    "so one copy serves both: get Blender above"}
''')

# its makers' list read again, its folder, and its first start with its own settings
rep('''        if tid == "blender":
            text = _tools_small_get_847(''', '''        if tid in ("blender", "blender45"):
            text = _tools_small_get_847(''')
rep('''    dest = root / "blender" / version''', '''    dest = root / ("blender45" if tid == "blender45" else "blender") / version''')
rep('''r = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=300, env=_tools_blender_env_847(),''',
    '''r = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=300, env=_tools_blender_env_847(tid),''')

# opening: the Blender the key names
rep('''    b = _tools_kept_847().get("blender")
    if not b:
        return {"ok": False, "why": "Blender is not kept on this computer yet"}
    try:
        exe = b["exe"]''', '''    use, b = _tools_rec_866("blender45" if tid == "blender45" else "blender")
    if not b:
        return {"ok": False, "why": ("Blender 4.5 LTS" if tid == "blender45" else "Blender") + " is not kept on this computer yet"}
    try:
        exe = b["exe"]''')
rep('''subprocess.Popen([launcher if os.path.isfile(launcher) else exe], env=_tools_blender_env_847(), close_fds=True,''',
    '''subprocess.Popen([launcher if os.path.isfile(launcher) else exe], env=_tools_blender_env_847(use), close_fds=True,''')
rep('''subprocess.Popen([exe], env=_tools_blender_env_847(), close_fds=True, start_new_session=True,''',
    '''subprocess.Popen([exe], env=_tools_blender_env_847(use), close_fds=True, start_new_session=True,''')

# removing: its own folder only
rep('''folder = root / "blender" if tid == "blender" else''', '''folder = root / "blender45" if tid == "blender45" else root / "blender" if tid == "blender" else''')

# rendering: with the Blender she chose
rep('''        b = _tools_kept_847().get("blender")
        if not b:
            return {"ok": False, "why": "Blender is not kept on this computer yet"}''', '''        want = "blender45" if isinstance(opts, dict) and opts.get("tool") == "blender45" else "blender"
        use, b = _tools_rec_866(want)
        if not b:
            return {"ok": False, "why": ("Blender 4.5 LTS" if want == "blender45" else "Blender") + " is not kept on this computer yet"}''')
rep('''"name": stem, "q": q, "stopped": False}''', '''"name": stem, "q": q, "stopped": False, "use": use, "ver": str(b.get("version", ""))}''')
rep('''env=_tools_blender_env_847(), **_tools_quiet_847(low=True))''', '''env=_tools_blender_env_847(j.get("use", "blender")), **_tools_quiet_847(low=True))''')
rep('''_tools_log_847("Rendered %s" % j["name"]''', '''_tools_log_847("Rendered %s" % j["name"] + (" with Blender %s" % j["ver"] if j.get("ver") else "")''')

open(p, "w", encoding="utf-8").write(s)
print("patched", p)
