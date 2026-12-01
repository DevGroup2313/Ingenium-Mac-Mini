"""A quick page for looking at a change (never shipped): the last full build of Phaistos with its design sheet, its runtime, its 3D tripod
and its night sky taken again from the sources, as make_phaistos.py writes them (the design sheet's notes left out and its night made navy;
the runtime's logo, words, emblems and gold carried over from the build). Seconds, where a full build takes nine minutes.

    python3 quick_page.py <built phaistos.html> <out.html>"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_phaistos as MP  # noqa: E402  (its main() does not run on import)


def block(s, tag, ident):
    a = s.index('<%s id="%s">' % (tag, ident))
    b = s.index("</%s>" % tag, a)
    return a + len('<%s id="%s">' % (tag, ident)), b


def main():
    src, out = sys.argv[1], sys.argv[2]
    s = open(src, encoding="utf-8").read()
    # the runtime: the built one's carried values, the source's code
    a, b = block(s, "script", "phaistos-run")
    built = s[a:b]
    i = built.index("var LOGO = ")
    dec = json.JSONDecoder()
    vals = {}
    pos = i + len("var LOGO = ")
    for name in ("LOGO", "WORD", "LEDE", "EMB", "GOLD"):
        if name != "LOGO":
            pos = built.index(name + " = ", pos) + len(name + " = ")
        v, end = dec.raw_decode(built, pos)
        vals[name] = v
        pos = end
    run = open(os.path.join(HERE, "runtime.js"), encoding="utf-8").read()
    run = (run.replace("/*PHX_LOGO*/null", json.dumps(vals["LOGO"])).replace('/*PHX_WORD*/""', json.dumps(vals["WORD"]))
           .replace('/*PHX_LEDE*/""', json.dumps(vals["LEDE"])).replace("/*PHX_EMB*/null", json.dumps(vals["EMB"], separators=(",", ":")))
           .replace("/*PHX_GOLD*/null", json.dumps(vals["GOLD"], separators=(",", ":"))))
    s = s[:a] + run.replace("</script", "<\\/script") + s[b:]
    # the design sheet, as the builder writes it
    nocom = lambda c: re.sub(r"/\*(?!PHX_)[\s\S]*?\*/", "", c)
    design = MP.blush_night(MP.navy_deep(MP.navy_night(nocom(open(os.path.join(HERE, "design.css"), encoding="utf-8").read()))))
    a, b = block(s, "style", "phaistos-design")
    s = s[:a] + design + s[b:]
    # the tripod and the sky
    a, b = block(s, "script", "phaistos-tripod")
    s = s[:a] + open(os.path.join(HERE, "tripod3d.js"), encoding="utf-8").read().replace("</script", "<\\/script") + s[b:]
    a, b = block(s, "script", "phaistos-sky")
    built_sky = s[a:b]
    k = built_sky.index("window.PHX_NIGHT=")
    v, end = dec.raw_decode(built_sky, k + len("window.PHX_NIGHT="))
    import base64
    nd_ = os.path.join(HERE, "renders", "night")
    if os.path.exists(os.path.join(nd_, "night.json")):     # 3.11: the night's lands as they are now in renders/night
        v = {}
        for view, meta in json.load(open(os.path.join(nd_, "night.json"), encoding="utf-8")).items():
            v[view] = {p_: "data:image/webp;base64," + base64.b64encode(open(os.path.join(nd_, "%s_%s.webp" % (view, p_)), "rb").read()).decode("ascii") for p_ in ("far", "near")}
            v[view]["meta"] = meta
    sky = "window.PHX_NIGHT=" + json.dumps(v, separators=(",", ":")) + ";\n" + open(os.path.join(HERE, "sky.js"), encoding="utf-8").read()
    # 3.11: the Hearth's land by day, from renders/day, as the builder lays it
    import base64
    dd_ = os.path.join(HERE, "renders", "day")
    if os.path.exists(os.path.join(dd_, "day.json")):
        day = {}
        for view, meta in json.load(open(os.path.join(dd_, "day.json"), encoding="utf-8")).items():
            day[view] = {p_: "data:image/webp;base64," + base64.b64encode(open(os.path.join(dd_, "%s_%s.webp" % (view, p_)), "rb").read()).decode("ascii") for p_ in ("far", "near")}
            day[view]["meta"] = meta
        sky = "window.PHX_DAY=" + json.dumps(day, separators=(",", ":")) + ";\n" + sky
    s = s[:a] + sky.replace("</script", "<\\/script") + s[b:]
    open(out, "w", encoding="utf-8").write(s)
    print("quick page:", out, len(s))


if __name__ == "__main__":
    main()
