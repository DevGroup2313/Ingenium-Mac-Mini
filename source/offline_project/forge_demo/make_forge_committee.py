"""The Forge's committee demo (31 December 2026), made from its demonstration (forge_demo_NNN.py's page).

The owner's words (31 December 2026), to "Should Ingenium and The Forge each get a committee demo of their own?": "Make committee
demos". It is the demonstration as it is (it makes no app; nothing of the owner's), still named Demo where the page is checked, with one
thing added before the page's end (forge_committee.html beside this file): the committee's terms, once, when the Forge's door has closed
(an evaluation copy, lent to a committee, its copy code; the owner's copyright line read from the page's own line), in a card that is the
DEMO card's own look, by Day and by Night; and a line in the DEMO card that names the copy and opens the terms again. No access code.
For The Offline Project, make the demonstration with Carpe Diem's committee demo and Ingenium's committee demo (--ingenium), then this.

usage: python3 -I make_forge_committee.py IN_DEMO.html OUT.html [--copy FG-XXXXXX]"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def copy_code():
    return "FG-" + "".join(random.SystemRandom().choice("ABCDEFGHJKLMNPQRSTUVWXYZ23456789") for _ in range(6))


def make(s, copy):
    if "window.FORGE_DEMO = true" not in s or not re.search(r'window\.CD_BUILD=\{[^}]*edition:"Demo"', s):
        raise SystemExit("give The Forge's demonstration (FORGE_DEMO, edition Demo)")
    if 'id="forge-committee-js"' in s:
        raise SystemExit("this page is a committee demo already")
    # the name alone: a line that goes on ("... Forest. All rights reserved.") is cut where its sentence ends
    owners = set(re.sub(r"[.\s]*(All rights reserved|Tous droits réservés)\.?\s*$", "", o).strip().rstrip(".").strip()
                 for o in re.findall(r"© 2026 ([A-Z][^<·\"\\]{2,60}?)\s*(?:<|·|\")", s[:3000000]))
    if len(owners) != 1:
        raise SystemExit("the page's copyright line names %d owners, not one: %r" % (len(owners), sorted(owners)[:3]))
    E = {"copy": copy, "owner": owners.pop().strip()}
    tag = open(os.path.join(HERE, "forge_committee.html"), encoding="utf-8").read().replace("/*FORGE_COMMITTEE*/{}", json.dumps(E, ensure_ascii=False).replace("</", "<\\/"))
    i = s.rfind("</body>")
    if i < 0 or s[i:].strip() not in ("</body>\n</html>", "</body></html>"):
        raise SystemExit("the page does not end with its own </body></html>")
    return s[:i] + tag + "\n" + s[i:], E


if __name__ == "__main__":
    a = sys.argv[1:]
    copy = ""
    if "--copy" in a:
        k = a.index("--copy"); copy = a[k + 1]; del a[k:k + 2]
    if len(a) != 2:
        sys.exit(__doc__)
    if copy and not re.match(r"^FG-[A-Z2-9]{6}$", copy):
        sys.exit("--copy is FG- and six letters or figures")
    out, E = make(open(a[0], encoding="utf-8").read(), copy or copy_code())
    open(a[1], "w", encoding="utf-8").write(out)
    print(json.dumps({"copy": E["copy"]}), len(out.encode("utf-8")))
