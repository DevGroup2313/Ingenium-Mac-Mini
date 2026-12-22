"""Ingenium 8.68 (22 December 2026): the newer engine also opens a model the proven engine refuses (patch for ingenium_app.py, Mac and
Windows; applied after app_engine2_6105.py and app_engine3_6106.py). Phaistos's launcher is made from this one (phaistos/refresh_apps.py).

Her words (21 December 2026): "Please build into the new engine that the LFM3 and MiniCPM5 15B models use into Ingenium, Phaistos and
Inkwell, basically I want the new engine added everywhere the new models will need it ot run, across all of my apps (where it applies)."
Her words (3 November 2026), which still decide the order: "I don't want to lose my reliable llama cpp engine, I want the option of a
newer engine where it tested and proven to work and work well but I still want the llama engine kept optional or in some cases as a
backup or default, depending on what works best."

Until now the automatic choice sent a model to the newer engine (llama.cpp b13581 from 8.68) only when its kind was one the proven
engine (b11321) does not list. Read on 22 December 2026, that is not enough: some files of a kind both engines list carry newer parts.
Qwen4 35B-A3B (kind qwen4exp, listed by both) is refused by the proven engine ("unknown pre-tokenizer type: 'qwen4'"; its files also
hold tensors b11321 does not know: attn_qkv_gate, hc_attn_down_inject, hc_ffn_down_inject, ssm_beta_alpha), and Muse Glimmer 1.5's
eyes are refused ("unknown projector type: muse-glimmer-1.5"); llama.cpp b13581 opens both (checked here on header-only copies of
the files, with no weights read).

So: the proven engine still opens every model first. When it refuses one for a reason the newer engine can answer (a design, tokenizer,
tensor, setting or eyes it does not know), and the newer engine lists that model's kind, and the Engine room is not set to the proven
engine only, the newer engine opens it at once, and that model goes to the newer engine for the rest of the session. A refusal for any
other reason (memory, the graphics chip, a damaged file) is left to the fallbacks that were there. If the newer engine then cannot
open it either, 6.10.5's fallback hands it back to the proven engine once, which reports its own reason.

    python3 build/desktop/app_engine4_867.py <repo>/ingenium_app.py"""
import sys

MARK = "_ENGINE_PROVEN_FAILED"

CODE = r'''
# ---- 8.68: the newer engine also opens a model the proven engine refuses (app_engine4_867.py) ----
_ENGINE_PROVEN_FAILED = set()                     # model files the proven engine refused for a reason the newer engine can answer
# what the proven engine says when a file is newer than it: a design, tokenizer, tensor, setting or eyes it does not know
_ENGINE_NEWER_CAN = re.compile(r"unknown model architecture|unknown pre-tokenizer|error loading model vocabulary|wrong number of tensors"
                               r"|missing tensor|tensor '[^']*' has wrong shape|key not found in model|unknown projector type"
                               r"|failed to load multimodal model|failed to load CLIP model", re.I)
# never for these: the newer engine would fail the same way
_ENGINE_NOT_NEWER = re.compile(r"out of memory|failed to allocate|unable to allocate|cannot allocate|bad_alloc|ErrorOutOfDeviceMemory"
                               r"|not within the file bounds|file is truncated|unexpectedly reached end of file|invalid magic|failed to read magic",
                               re.I)


def _engine_newer_lists(path):
    """Whether the newer engine is here, may be used, and lists this model's kind."""
    nd = _engine_next_dir()
    if not nd or _ENGINE_USE["forced"] or _engine_choice_get() == "proven":
        return False
    arch, nxt = _gguf_arch(path), _engine_archs(nd)
    return bool(arch and (not nxt or arch in nxt))


_engine_reader_867 = _engine_reader


def _engine_reader(proc):
    """As before; and the engine's process is marked when its last line has been read (the status waits for that)."""
    ev = threading.Event()
    try:
        proc._ing_read_done = ev
    except Exception:
        pass
    try:
        _engine_reader_867(proc)
    finally:
        ev.set()


_engine_pick_next_867 = _engine_pick_next


def _engine_pick_next(path):
    """As before; and a model the proven engine refused starts on the newer engine (unless that one has refused it too)."""
    if path in _ENGINE_PROVEN_FAILED and path not in _ENGINE_NEXT_FAILED and _engine_newer_lists(path):
        return True
    return _engine_pick_next_867(path)


_engine_status_867 = _engine_status


def _engine_status():
    """As before; and when the proven engine refuses a model only for being newer than it, the newer engine opens it at once."""
    try:
        with _ENGINE_LOCK:
            p, state, args, gpu, mid = _ENGINE["proc"], _ENGINE["state"], _ENGINE["args"], _ENGINE["gpu"], _ENGINE["model_id"]
        if p is not None and p.poll() is not None and state == "loading":
            # the engine has just stopped while loading: its last lines may still be on their way to the log, so wait (a second at
            # most) until its reader has read them all before reading why; the fallbacks after this one read the same, whole log
            ev = getattr(p, "_ing_read_done", None)
            if ev is not None:
                ev.wait(1.0)
            else:
                time.sleep(0.1)
        with _ENGINE_LOCK:
            whole = "\n".join(_ENGINE["log"])
        if (p is not None and p.poll() is not None and state == "loading" and _ENGINE_KIND[0] == "proven" and args
                and args[0] not in _ENGINE_PROVEN_FAILED and args[0] not in _ENGINE_NEXT_FAILED
                and _ENGINE_NEWER_CAN.search(whole) and not _ENGINE_NOT_NEWER.search(whole) and _engine_newer_lists(args[0])):
            _ENGINE_PROVEN_FAILED.add(args[0])
            log_problem("engine: the proven engine could not open %s; the newer engine opens it" % os.path.basename(args[0]))
            proc, port2, _a = _engine_launch(args[0], args[1], args[2], bool(gpu), args[3] if len(args) > 3 else None)
            note = "This model is newer than the proven engine, so the newer engine runs it."
            with _ENGINE_LOCK:
                if _ENGINE["proc"] is p:
                    _ENGINE.update(proc=proc, port=port2, state="loading", log=[], note=note, started=time.time())
            return {"state": "loading", "port": port2, "model_id": mid, "log": [], "seconds": 0.0, "note": note, "engine_kind": "newer"}
    except Exception:
        log_problem("engine: the move to the newer engine failed", sys.exc_info())
    return _engine_status_867()
'''

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("already patched", p)
        sys.exit(0)
    for need in ("_engine_next_dir", "_ENGINE_NEXT_FAILED", "_engine_status_one = _engine_status", "_engine_info_one = _engine_info",
                 "\ndef _engine_reader(proc):", "threading.Thread(target=_engine_reader, args=(proc,), daemon=True).start()"):
        if need not in s:
            sys.exit("%s: %s is not there (app_engine2_6105.py and app_engine3_6106.py come first)" % (p, need))
    # after every function it wraps (6.10.5's status and pick, 6.11's info), before the sharing section
    anchor = "\n# R74: sharing this computer's models with the person's other devices.\n"
    i = s.find(anchor)
    j = s.rfind("\n# ---", 0, i)
    if i < 0 or j < 0 or s.count(anchor) != 1 or s.rfind("def _engine_status():", 0, j) < s.find("_engine_status_one = _engine_status") \
            or s.find("def _engine_pick_next(", j) >= 0 or s.find("def _engine_status():", j) >= 0:
        sys.exit("%s: the place for the code was not found" % p)
    s = s[:j] + "\n" + CODE.strip("\n") + "\n\n" + s[j:]
    open(p, "w", encoding="utf-8").write(s)
    print("patched", p)
