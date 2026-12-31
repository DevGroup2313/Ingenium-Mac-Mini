"""Ingenium's committee demo (31 December 2026), made from its demo edition.

The owner's words (31 December 2026), to "Should Ingenium and The Forge each get a committee demo of their own?": "Make committee
demos". And (30 December 2026): "update the Committee demo for Carpe Diem since that is the demo that is supposed to be featured on the
Offline Project app and website, that goes for all of the other apps, their committee demos should be featured on the Offline Project
app and website."

It is the demo edition as it is (editions/ingenium_demo.html: the public edition, nothing of the owner's), with one thing added before
the page's end (committee.html beside this file): after Ingenium's own terms, the committee's terms, once, as Carpe Diem's committee
demo shows them (an evaluation copy, lent to a committee, its copy code; the owner's copyright line, read from the page's own line), and
a mark at the foot that names the copy and opens the terms again. Its look is the terms door's own, by Day and by Night. A committee keeps
its visit with Memoria's backup (Back up and move), which the demo edition already has. No access code.

usage: python3 -I make_committee.py IN_DEMO.html OUT.html [--copy IN-XXXXXX]"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def copy_code():
    return "IN-" + "".join(random.SystemRandom().choice("ABCDEFGHJKLMNPQRSTUVWXYZ23456789") for _ in range(6))


def make(s, copy):
    if 'var ING_EDITION="demo";' not in s:
        raise SystemExit("give Ingenium's demo edition (its page says ING_EDITION=\"demo\")")
    if 'id="ing-committee-js"' in s:
        raise SystemExit("this page is a committee demo already")
    # the name alone: a line that goes on ("... Forest. All rights reserved.") is cut where its sentence ends
    owners = set(re.sub(r"[.\s]*(All rights reserved|Tous droits réservés)\.?\s*$", "", o).strip().rstrip(".").strip()
                 for o in re.findall(r"© 2026 ([A-Z][^<·\"\\]{2,60}?)\s*(?:<|·|\")", s))
    if len(owners) != 1:
        raise SystemExit("the page's copyright line names %d owners, not one" % len(owners))
    owner = owners.pop().strip()
    E = {"copy": copy, "owner": owner}
    tag = open(os.path.join(HERE, "committee.html"), encoding="utf-8").read().replace("/*ING_COMMITTEE*/{}", json.dumps(E, ensure_ascii=False).replace("</", "<\\/"))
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
    if copy and not re.match(r"^IN-[A-Z2-9]{6}$", copy):
        sys.exit("--copy is IN- and six letters or figures")
    out, E = make(open(a[0], encoding="utf-8").read(), copy or copy_code())
    open(a[1], "w", encoding="utf-8").write(out)
    print(json.dumps({"copy": E["copy"]}), len(out.encode("utf-8")))
