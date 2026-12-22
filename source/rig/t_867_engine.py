#!/usr/bin/env python3
"""The newer engine also opens a model the proven engine refuses (Ingenium 8.68, build/desktop/app_engine4_867.py): the app's side,
run here with 6.10.5's CODE and this patch's CODE against stand-in engines (folders holding a file named as the engine, its version and
the kinds of model it lists) and invented model files (the first bytes of a GGUF file, naming a kind), so nothing real is started. The
refusals are the proven engine's own words (llama.cpp b11321, read on 22 December 2026 from header-only copies of the real files).

    python3 -I rig/t_867_engine.py

Her words (21 December 2026): "I want the new engine added everywhere the new models will need it ot run". Her words (3 November 2026):
"I still want the llama engine kept optional or in some cases as a backup or default". Checks: Qwen4 35B (a kind both engines list)
starts on the proven engine; its refusal moves it to the newer engine at once, the page is told, and it stays there this session; Muse
Glimmer 1.5's eyes the same; a refusal for memory or a damaged file is left to the fallbacks that were there; "proven" never moves; a
kind the newer engine does not list never moves; the self-test never moves; if the newer engine refuses it too, the proven one has it
back once and nothing loops; the engine's last lines are waited for; and the patch applies once to the three apps, after what it wraps,
and they compile."""
import os, sys, re, json, struct, shutil, tempfile, threading, time, importlib.util, subprocess, py_compile

HERE = os.path.dirname(os.path.abspath(__file__))
DESK = os.path.normpath(os.path.join(HERE, "..", "build", "desktop"))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
passed = failed = 0

# the proven engine's own words when it refuses these files (llama.cpp b11321, 22 December 2026)
QWEN4_NO = """0.00.347.471 E llama_model_load: error loading model: error loading model vocabulary: unknown pre-tokenizer type: 'qwen4'
0.00.347.499 E llama_model_load_from_file_impl: failed to load model
0.00.347.511 E cmn  common_init_: failed to load model 'Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf'
0.00.347.522 E srv    load_model: failed to load model, 'Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf'
0.00.348.450 E srv  llama_server: exiting due to model loading error""".split("\n")
EYES_NO = """0.04.362.618 E clip_init: failed to load model 'mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf': load_hparams: unknown projector type: muse-glimmer-1.5
0.04.362.768 E mtmd_init_from_file: error: Failed to load CLIP model from mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf
0.04.362.781 E srv    load_model: failed to load multimodal model, 'mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf'
0.04.363.605 E srv  llama_server: exiting due to model loading error""".split("\n")
OOM = ["ggml_backend_cpu_buffer_type_alloc_buffer: failed to allocate buffer of size 19246235712",
       "E llama_model_load: error loading model: unable to allocate CPU buffer", "E srv  llama_server: exiting due to model loading error"]
TRUNC = ["E llama_model_load: error loading model: tensor 'blk.3.ffn_down.weight' data is not within the file bounds, model is corrupted or incomplete"]


def ok(c, m, d=None):
    global passed, failed
    print(("PASS " if c else "FAIL ") + m + ("" if c or d is None else "  " + json.dumps(d, default=str)[:600]))
    passed, failed = (passed + 1, failed) if c else (passed, failed + 1)


def gguf(path, arch):
    kv = []
    def s(key, val):
        k, v = key.encode(), val.encode()
        return struct.pack("<Q", len(k)) + k + struct.pack("<I", 8) + struct.pack("<Q", len(v)) + v
    kv.append(s("general.type", "model"))
    kv.append(s("general.architecture", arch))
    head = b"GGUF" + struct.pack("<I", 3) + struct.pack("<Q", 0) + struct.pack("<Q", len(kv))
    open(path, "wb").write(head + b"".join(kv) + b"\0" * 64)


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(DESK, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


m6105, m867 = load("app_engine2_6105"), load("app_engine4_867")
tmp = tempfile.mkdtemp(prefix="ing867-")
try:
    plat = "macos-arm64"
    proven = os.path.join(tmp, "app", "engine", plat)
    newer = os.path.join(tmp, "app", "engine-next", plat)
    data = os.path.join(tmp, "data")
    for d, ver, kinds in ((proven, "llama.cpp b11321", "llama qwen35 gemma4 qwen4exp muse-glimmer (unknown)"),
                          (newer, "llama.cpp b13581", "llama qwen35 gemma4 qwen4exp muse-glimmer lfm3 minicpm5_moe deepseek41 (unknown)")):
        os.makedirs(d)
        open(os.path.join(d, "llama-server"), "w").write("#!/bin/sh\n")
        open(os.path.join(d, "VERSION.txt"), "w").write(ver + "\n")
        open(os.path.join(d, "ARCHS.txt"), "w").write(kinds + "\n")
    models = {}
    for name, arch in (("qwen4", "qwen4exp"), ("muse", "muse-glimmer"), ("big", "gemma4"), ("broken", "qwen35"), ("odd", "somethingnew"),
                       ("again", "qwen4exp"), ("chip", "qwen4exp"), ("late", "qwen4exp")):
        models[name] = os.path.join(tmp, name + ".gguf")
        gguf(models[name], arch)
    launched, problems = [], []

    class Proc:
        def __init__(self, code=None):
            self.code = code
        def poll(self):
            return self.code

    ns = {"os": os, "sys": sys, "re": re, "json": json, "time": time, "threading": threading,
          "log_problem": lambda w, i=None: problems.append(w),
          "_ENGINE_EXE": "llama-server", "_engine_platform": lambda: plat, "_app_roots": lambda: [os.path.join(tmp, "app")],
          "_engine_unpack": lambda z, p: None, "_rag_app_dir": lambda: data, "_ENGINE_LOCK": threading.RLock(),
          "_ENGINE": {"proc": None, "port": None, "key": None, "model_id": None, "args": None, "state": "off", "error": "", "note": "",
                      "log": [], "started": 0.0, "gpu": ""}}
    base_calls = []

    def _engine_dir():
        return proven

    def _engine_launch(path, n_ctx, mmp, use_gpu, drafter=None):
        d = ns["_engine_dir"]()          # the app's own launch reads the engine folder this way
        launched.append((os.path.basename(path), "newer" if d == newer else "proven", bool(use_gpu)))
        return Proc(), 1234, [d]

    def _engine_status():               # the app's own status: here it only says it was asked, and the state
        base_calls.append(ns["_ENGINE"]["state"])
        E = ns["_ENGINE"]
        if E["proc"] is not None and E["proc"].poll() is not None:
            E.update(proc=None, state="error", error="refused")
            return {"state": "error", "error": "refused"}
        return {"state": E["state"]}
    read_by = []

    def _engine_reader(proc):            # the app's own reader: here it reads the stand-in's lines into the log
        read_by.append(proc)
        time.sleep(getattr(proc, "slow", 0))
        for line in getattr(proc, "lines", []):
            with ns["_ENGINE_LOCK"]:
                ns["_ENGINE"]["log"].append(line)
    ns.update(_engine_dir=_engine_dir, _engine_launch=_engine_launch, _engine_status=_engine_status, _engine_reader=_engine_reader)
    exec(m6105.CODE, ns)
    exec(m867.CODE, ns)
    E = ns["_ENGINE"]

    def start(name, gpu="Apple M6"):
        """a start as the app makes it: launched (on the engine the choice gives), then the engine's state while it loads"""
        ns["_engine_launch"](models[name], 8192, None, bool(gpu))
        E.update(proc=Proc(), state="loading", args=(models[name], 8192, None, None), gpu=gpu, model_id="m-" + name, log=[], note="")
        return launched[-1][1]

    def refuse(lines):
        """the engine stops while loading, having said these lines"""
        E["proc"].code = 1
        E["log"] = list(lines)
        return ns["_engine_status"]()

    # 1. Qwen4 35B: a kind both engines list, refused by the proven one for its tokenizer
    first = start("qwen4")
    r = refuse(QWEN4_NO)
    ok(first == "proven", "Qwen4 35B starts on the proven engine (both engines list its kind), so the proven engine stays the default")
    ok(r.get("state") == "loading" and r.get("engine_kind") == "newer" and launched[-1] == ("qwen4.gguf", "newer", True)
       and "newer engine runs it" in r.get("note", "") and E["note"] == r.get("note") and E["state"] == "loading",
       "the proven engine's refusal (an unknown tokenizer) moves it to the newer engine at once, on the graphics chip still, and the page is told",
       {"r": r, "last": launched[-1:]})
    ok(start("qwen4") == "newer", "that model starts on the newer engine for the rest of the session")
    E.update(state="ready", proc=Proc()); r2 = ns["_engine_status"]()
    ok(r2.get("engine_kind") == "newer", "the status says the newer engine runs it", r2)

    # 2. Muse Glimmer 1.5: the proven engine opens the model but not its eyes
    start("muse"); r = refuse(EYES_NO)
    ok(r.get("engine_kind") == "newer" and launched[-1][:2] == ("muse.gguf", "newer"), "a model whose eyes the proven engine does not know moves to the newer engine too", r)

    # 3. refusals the newer engine would give as well are left to the fallbacks that were there
    n = len(launched); start("big"); r = refuse(OOM)
    ok(r.get("state") == "error" and len(launched) == n + 1 and base_calls[-1] == "loading", "not enough memory: no move (the app's own fallbacks decide)", r)
    n = len(launched); start("broken"); r = refuse(TRUNC)
    ok(r.get("state") == "error" and len(launched) == n + 1, "an incomplete file: no move", r)

    # 4. the choice "proven", a kind the newer engine does not list, and the self-test never move
    ns["_engine_choice_set"]("proven")
    n = len(launched); start("again"); r = refuse(QWEN4_NO)
    ok(r.get("state") == "error" and len(launched) == n + 1 and launched[-1][1] == "proven", "with the Engine room set to the proven engine only, nothing moves", r)
    ns["_engine_choice_set"]("auto")
    n = len(launched); start("odd"); r = refuse(QWEN4_NO)
    ok(r.get("state") == "error" and len(launched) == n + 1, "a kind the newer engine does not list stays with the proven engine's own reason", r)
    ns["_ENGINE_USE"]["forced"] = "proven"
    n = len(launched); start("chip"); r = refuse(QWEN4_NO)
    ns["_ENGINE_USE"]["forced"] = None
    ok(r.get("state") == "error" and len(launched) == n + 1, "the self-test on the proven engine (--selftest-engine proven) never moves", r)

    # 5. the newer engine refuses it too: the proven engine has it back once (6.10.5), and nothing loops
    ns["_ENGINE_PROVEN_FAILED"].discard(models["again"]); ns["_ENGINE_NEXT_FAILED"].discard(models["again"])
    start("again"); r = refuse(QWEN4_NO)
    ok(r.get("engine_kind") == "newer", "a second model of that kind moves to the newer engine", r)
    r = refuse(["E llama_model_load: error loading model: missing tensor 'blk.0.attn_qkv_gate.weight'"])
    ok(r.get("engine_kind") == "proven" and launched[-1][:2] == ("again.gguf", "proven"), "the newer engine refuses it too: 6.10.5 hands it back to the proven engine", r)
    n = len(launched); r = refuse(QWEN4_NO)
    ok(r.get("state") == "error" and len(launched) == n, "the proven engine refuses it again: the error is shown, and no engine is started again", r)
    ok(start("again") == "proven", "that model then stays on the proven engine, which gives its own reason")

    # 6. the engine's last lines reach the log a moment after it stops: the status waits until its reader has read them all
    start("late"); dead = E["proc"]; dead.code = 1; dead.lines = QWEN4_NO; dead.slow = 0.3; E["log"] = []
    th = threading.Thread(target=ns["_engine_reader"], args=(dead,)); th.start()   # started with the engine, as the app starts it
    time.sleep(0.05)                     # the reader has marked the process, and has read nothing yet
    t0 = time.time(); r = ns["_engine_status"](); took = time.time() - t0; th.join()
    ok(read_by[-1:] == [dead] and r.get("engine_kind") == "newer" and 0.15 < took < 1.0,
       "lines that reach the log after the engine stops are waited for, until its reader has read them all (%.2f s)" % took, r)
    nolines = Proc(code=1)
    t0 = time.time(); ns["_engine_reader"](nolines); E.update(proc=nolines, state="loading", log=[], args=None); ns["_engine_status"](); took2 = time.time() - t0
    ok(nolines._ing_read_done.is_set() and took2 < 0.1, "a reader that has finished is not waited for (%.3f s)" % took2)
    t0 = time.time(); E.update(state="ready", proc=Proc()); ns["_engine_status"](); quick = time.time() - t0
    ok(quick < 0.02, "a running engine's status is not slowed (%.3f s)" % quick)

    # 7. the patch: once, in the three apps, after what it wraps; they compile
    for repo in ("Ingenium-Mac-Mini", "Ingenium-Mac-Intel", "Ingenium-HPWindows"):
        src = os.path.join(ROOT, repo, "ingenium_app.py")
        dst = os.path.join(tmp, repo + ".py")
        shutil.copyfile(src, dst)
        out = subprocess.run([sys.executable, os.path.join(DESK, "app_engine4_867.py"), dst], capture_output=True, text=True)
        again = subprocess.run([sys.executable, os.path.join(DESK, "app_engine4_867.py"), dst], capture_output=True, text=True)
        s = open(dst, encoding="utf-8").read()
        order = [s.find(x) for x in ("_engine_status_one = _engine_status", "_engine_info_one = _engine_info", "_ENGINE_PROVEN_FAILED = set()",
                                     "_engine_status_867 = _engine_status", "# R74: sharing this computer's models")]
        try:
            py_compile.compile(dst, doraise=True, cfile=dst + "c"); comp = True
        except Exception as e:
            comp = str(e)[:300]
        ok(out.returncode == 0 and "already patched" in again.stdout and order == sorted(order) and min(order) > 0 and s.count("_ENGINE_PROVEN_FAILED = set()") == 1
           and comp is True, repo + ": the patch applies once, after what it wraps, and it compiles", {"out": out.stdout + out.stderr, "order": order, "comp": comp})
    ok(problems == ["engine: the proven engine could not open qwen4.gguf; the newer engine opens it",
                    "engine: the proven engine could not open muse.gguf; the newer engine opens it",
                    "engine: the proven engine could not open again.gguf; the newer engine opens it",
                    "engine: the newer engine could not load again.gguf; the proven engine loads it",
                    "engine: the proven engine could not open late.gguf; the newer engine opens it"],
       "the only problems logged are the moves themselves", problems)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("%d passed, %d failed" % (passed, failed))
sys.exit(1 if failed else 0)
