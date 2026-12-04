"""Writes TERMS.txt and PRIVACY.txt, the plain-text copies of Ingenium's Terms of use and Privacy notice, from the card
itself (source/build/modules/r320.js: VERSION, TERMS and PRIV), so that the two can never differ.

8.33: until now the two files were converted once by hand (7.37, again in 7.38), and that conversion ran the paragraph
after the list of section 4 into the list's last item ("fetched once.Each service handles", her words, 4 December 2026:
"Fix the two paragraphs that run together on Ingenium's privacy text"). Here a paragraph (<p>) is always its own
paragraph, a list (<ul>) its own block of items, each block apart from the next by one empty line.

The layout is the files' own: the name and the title in capitals, the version, a rule, each section's number and title
in capitals, lines of at most 76 characters, a list item as "- " with its next lines indented by four spaces. The
contact, which the card shows from Settings, is named as the place it is set.

    python3 -I source/licence/terms_txt.py          writes both files beside ingenium.html
    python3 -I source/licence/terms_txt.py check    fails if either file differs from what the card says
"""
import html
import json
import os
import re
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CARD = os.path.join(ROOT, "source", "build", "modules", "r320.js")
WIDTH = 76
CONTACT = "the contact shown in Settings, Ownership, Terms and privacy"
MAKER = "Made by Yannie D. Forest."


def js_string(s):
    return json.loads('"' + s + '"')


def sections(src, name):
    """The card's list `var NAME=[[...]];` as (title, html) pairs; a section made by a function names the contact."""
    m = re.search(r"var " + name + r"=\[(.*?)\]\];\n", src, re.S)
    if not m:
        raise SystemExit("terms_txt: " + name + " not found in " + CARD)
    body = m.group(1) + "]"
    out = []
    for e in re.finditer(r'\["((?:[^"\\]|\\.)*)",(?:"((?:[^"\\]|\\.)*)"|function\(\)\{return (.*?);\}\])', body, re.S):
        title = js_string(e.group(1))
        if e.group(2) is not None:
            text = js_string(e.group(2))
        else:
            expr = e.group(3).replace("+ct()+", '+"\\u0000"+')
            text = "".join(js_string(x) for x in re.findall(r'"((?:[^"\\]|\\.)*)"', expr)).replace("\u0000", CONTACT)
        out.append((title, text))
    return out


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def blocks(h):
    """A section's HTML as its blocks: ("p", text) for a paragraph, ("ul", [items]) for a list, in order."""
    out = []
    for b in re.finditer(r"<p>(.*?)</p>|<ul>(.*?)</ul>", h, re.S):
        if b.group(1) is not None:
            out.append(("p", plain(b.group(1))))
        else:
            out.append(("ul", [plain(i) for i in re.findall(r"<li>(.*?)</li>", b.group(2), re.S)]))
    rest = re.sub(r"<p>.*?</p>|<ul>.*?</ul>", "", h, flags=re.S).strip()
    if rest:
        out.append(("p", plain(rest)))
    return out


def wrap(text, first="", rest=""):
    return textwrap.fill(text, WIDTH, initial_indent=first, subsequent_indent=rest, break_long_words=False, break_on_hyphens=False)


def document(app, title, version, secs):
    lines = [app.upper(), title.upper(), version + ". " + MAKER, "", "=" * WIDTH, ""]
    for t, h in secs:
        lines += [t.upper(), ""]
        bs = blocks(h)
        for n, (kind, b) in enumerate(bs):
            if kind == "p":
                # a line that leads into a list (it ends with a colon) stands right above it, as the files always had it
                leads = b.endswith(":") and n + 1 < len(bs) and bs[n + 1][0] == "ul"
                lines += [wrap(b)] + ([] if leads else [""])
            else:
                lines += [wrap(i, "- ", "    ") for i in b] + [""]
    return "\n".join(lines).rstrip("\n") + "\n"


def made():
    src = open(CARD, encoding="utf-8").read()
    version = re.search(r'var VERSION="([^"]+)"', src).group(1)
    return {"TERMS.txt": document("Ingenium", "Terms of use", version, sections(src, "TERMS")),
            "PRIVACY.txt": document("Ingenium", "Privacy notice", version, sections(src, "PRIV"))}


def main():
    check = sys.argv[1:] == ["check"]
    bad = 0
    for name, text in made().items():
        path = os.path.join(ROOT, name)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old == text:
            print(name, "up to date")
        elif check:
            print(name, "differs from the card (run python3 -I source/licence/terms_txt.py)")
            bad += 1
        else:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            print(name, "written", "(" + str(len(text)) + " characters)")
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
