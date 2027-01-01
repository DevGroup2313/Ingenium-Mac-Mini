"""pack_sets.py GOLD_DIR SILVER_DIR OLD.json OUT_DIR : the instruments' pictures in two sets, one gold and one silver (Ingenium 9.18).

Her words (1 January 2027): "All of the instruments need to match and have the same gold colour and be changeable from gold to silver
on the 3D header card. Right now only some are in gold and the rest are in silver and that is no okay."

Until 9.16 the pictures (instruments/ing_inst_img.json, OLD here) held Lector's seven in the fuller gold she approved (27 December 2026:
"The gold however, looks much improved and I approve of them, please build them into the app"), Mentes's turret and the movement in the
paler gold of 9.10, and the seventeen others in silver. Now:
  ing_inst_img.json         every instrument in the fuller gold: the nineteen rendered anew in it (GOLD_DIR: ing_common.py's silver()
                            with ING_METAL=gold, the recipe Lector's seven were rendered with) and Lector's seven as they were;
  ing_inst_img_silver.json  every instrument in silver: the seventeen as they were, and Lector's seven, the turret and the movement
                            rendered anew in the same silver as the seventeen (SILVER_DIR: ING_METAL unset).
Each folder holds <name>/layers.json with day/ and night/ (ing_layers.py), packed by pack_img.py as before."""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
gold_dir, silver_dir, old_p, out_dir = sys.argv[1:5]
LECTOR = ["lens", "lectern", "quill", "cipher", "binding", "rdial", "rscroll"]      # in the fuller gold since 27 December 2026
GOLD910 = ["turret", "movement"]                                                  # in the paler gold of 9.10
SILVER = ["alembic", "book", "bookwheel", "cloches", "dial", "forks", "globe", "gyro", "harmonograph", "orrery", "panel", "starchart",
          "valves", "watch", "hcradle", "hcrown", "hhalo"]                        # in silver
old = json.load(open(old_p, encoding="utf-8"))
order = list(old.keys())
assert sorted(order) == sorted(LECTOR + GOLD910 + SILVER), ("the old pictures are not the 26 expected", order)


def pack(src, names):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "set.json")
        subprocess.run([sys.executable, os.path.join(HERE, "pack_img.py"), src, p] + names, check=True, stdout=subprocess.DEVNULL)
        return json.load(open(p, encoding="utf-8"))


g = pack(gold_dir, SILVER + GOLD910)
s = pack(silver_dir, LECTOR + GOLD910)
gold = {n: (g[n] if n in g else old[n]) for n in order}
silver = {n: (s[n] if n in s else old[n]) for n in order}
for name, S in (("gold", gold), ("silver", silver)):
    for n in order:
        assert set(S[n]) == {"day", "night"}, (name, n)
for n in LECTOR:
    assert gold[n] is old[n] and silver[n] is s[n]
for n in SILVER:
    assert gold[n] is g[n] and silver[n] is old[n]
for n in GOLD910:
    assert gold[n] is g[n] and silver[n] is s[n]
os.makedirs(out_dir, exist_ok=True)
for fn, S in (("ing_inst_img.json", gold), ("ing_inst_img_silver.json", silver)):
    t = json.dumps(S, separators=(",", ":"))
    assert "</" not in t
    open(os.path.join(out_dir, fn), "w", encoding="utf-8").write(t)
    print("pack_sets.py: %s, %d instruments, %d bytes" % (fn, len(S), len(t)))
