"""whatsnew_919_forge.py : What is new for 9.19, the library line (2 January 2027), in English and the seven languages.
The working rule "Carried apps are always at their newest build" (CLAUDE.md): The Forge 679 comes into the library (apps/forge_bring.py).
Each translation follows the wording of 9.18's library line in that language. The translations were made by Claude; a native reader
should check them, Kreyòl above all. Run once; a second run changes nothing."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "modules", "r222.js")
L4 = "Your apps in the library are brought up to their newest builds: The Forge 679."
T4 = {"fr": "Vos apps de la bibliothèque passent à leurs dernières versions : La Forge 679.",
      "ht": "App ou yo nan bibliyotèk la monte nan dènye vèsyon yo: Fòj la vèsyon 679.",
      "es": "Tus apps de la biblioteca pasan a sus versiones más recientes: The Forge 679.",
      "pt": "Seus apps da biblioteca passam às versões mais recentes: The Forge 679.",
      "it": "Le tue app nella libreria passano alle versioni più recenti: The Forge 679.",
      "nl": "Je apps in de bibliotheek zijn bijgewerkt naar hun nieuwste versies: The Forge 679.",
      "de": "Deine Apps in der Bibliothek sind auf dem neuesten Stand: The Forge 679."}
s = open(MOD, encoding="utf-8").read()
line = '  ["9.19", %s, "master"],\n' % json.dumps(L4, ensure_ascii=False)
if line not in s:
    first18 = s.index('  ["9.18", ', s.index("var NEW=["))
    s = s[:first18] + line + s[first18:]
    open(MOD, "w", encoding="utf-8").write(s)
for l, t in T4.items():
    p = os.path.join(HERE, l + ".json"); d = json.load(open(p, encoding="utf-8"))
    if d["x"].get(L4) != t:
        d["x"][L4] = t
        open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=0))
print("9.19: the library line, in English and", len(T4), "languages")
