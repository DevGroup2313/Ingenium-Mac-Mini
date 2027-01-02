# 9.19 (2 January 2027): The Forge, carried in the master edition's library at its newest released build, lean (a page cannot hold a
# full copy of an app that holds a full copy of it back; the owner chose lean copies, 18 October 2026), by the working rule "Carried
# apps are always at their newest build" (CLAUDE.md): each release reads the newest released build of every app it carries and brings
# in each newer one, checked by its size and its SHA-256 as it goes in. This is that step for The Forge; it is never part of the build.
# The owner's words (1 January 2027): "I want all of the apps to also be updated to their latest versions inside of Ingenium as well,
# that should be made the standard practice."
# Usage:  python3 -I forge_bring.py path/to/the/Forge-Mac/repository   (checked out at the commit its release was built from)
# It reads, in Mac project/: the quick page (the_forge.html) and its parts (the_forge_parts/parts.json and the part forge-bi-self).
# The Forge keeps its own lean page as the part forge-bi-self: gzip, then base64, with the blocks of its places emptied (they are in
# the quick page itself, named in the part's record as "host"). This remakes the lean page from them and checks it against the record
# The Forge writes in its page (forge-bi-meta: its size and SHA-256), every piece against parts.json first.
# Writes, beside this file:
#   builtin/forge.html.gz     the lean page, compressed;
#   builtin/builtin.json      its record: its pass as its version, its stamp as its build, its date, size, SHA-256 and file name.
import base64, gzip, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) != 2:
    sys.exit("usage: python3 -I forge_bring.py path/to/the/Forge-Mac/repository")
proj = os.path.join(sys.argv[1], "Mac project")
quick = open(os.path.join(proj, "the_forge.html"), encoding="utf-8").read()
parts = json.load(open(os.path.join(proj, "the_forge_parts", "parts.json"), encoding="utf-8"))
if parts.get("format") != "forge-parts":
    sys.exit("the_forge_parts/parts.json is not The Forge's list of parts")
qb = quick.encode("utf-8")
if parts["quick"]["size"] != len(qb) or parts["quick"]["sha256"] != hashlib.sha256(qb).hexdigest():
    sys.exit("the quick page is not the one parts.json names")
m = re.search(r'<script type="application/json" id="forge-bi-meta">(.*?)</script>', quick, re.S)
if not m:
    sys.exit("the quick page names no apps it carries (forge-bi-meta)")
meta = json.loads(m.group(1).replace("<\\/", "</"))
own = [a for a in meta["apps"] if a.get("self")]
if len(own) != 1 or own[0].get("id") != "forge-bi-self":
    sys.exit("the quick page does not name its own copy once")
own = own[0]
b = re.search(r'window\.CD_BUILD=\{date:"(\d{4}-\d{2}-\d{2})",pass:"(\d+)",stamp:"([^"]*)"\}', quick)
if not b or b.group(2) != own["version"] or b.group(3) != own["build"]:
    sys.exit("the page's own build line and its own copy's record disagree")
part = [p for p in parts["parts"] if p["id"] == "forge-bi-self"]
if len(part) != 1:
    sys.exit("parts.json does not name the part forge-bi-self once")
part = part[0]
text = b""
for pc in part["pieces"]:
    raw = open(os.path.join(proj, "the_forge_parts", pc["name"]), "rb").read()
    if len(raw) != pc["size"] or ("sha256" in pc and hashlib.sha256(raw).hexdigest() != pc["sha256"]):
        sys.exit("the piece %s is not as parts.json names it" % pc["name"])
    text += raw
if len(text) != part["size"] or hashlib.sha256(text).hexdigest() != part["sha256"]:
    sys.exit("the part forge-bi-self is not as parts.json names it")
bare = gzip.decompress(base64.b64decode(text)).decode("utf-8")
lean = bare
for hid in own.get("host", []):
    t = re.search(r'<script type="application/json" id="%s">([^<]*)</script>' % re.escape(hid), quick)
    empty = '<script type="application/json" id="%s" data-from-host="1"></script>' % hid
    if not t or lean.count(empty) != 1:
        sys.exit("the place %s is not where it should be" % hid)
    lean = lean.replace(empty, '<script type="application/json" id="%s">%s</script>' % (hid, t.group(1)), 1)
lb = lean.encode("utf-8")
if len(lb) != own["size"] or hashlib.sha256(lb).hexdigest() != own["sha256"]:
    sys.exit("the lean page made again is not the one The Forge names (size %d, not %d)" % (len(lb), own["size"]))
if 'id="forge-bi-meta"' in lean or 'id="room-fabrica"' not in lean:
    sys.exit("the lean page is not right")
open(os.path.join(HERE, "builtin", "forge.html.gz"), "wb").write(gzip.compress(lb, 9, mtime=0))
bp = os.path.join(HERE, "builtin", "builtin.json")
bi = json.load(open(bp, encoding="utf-8"))
bi["forge"] = {"key": "forge", "title": "The Forge", "version": own["version"], "build": own["build"], "date": b.group(1),
               "size": len(lb), "sha256": hashlib.sha256(lb).hexdigest(), "name": "the_forge_%s_lean.html" % own["version"]}
open(bp, "w", encoding="utf-8").write(json.dumps(bi, indent=1, ensure_ascii=False) + "\n")   # as the file is kept
print("The Forge %s (%s, %s) lean: %d bytes, sha256 %s, brought in from its released page" % (
    own["version"], own["build"], b.group(1), len(lb), hashlib.sha256(lb).hexdigest()[:16]))
