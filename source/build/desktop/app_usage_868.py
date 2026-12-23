"""Ingenium 8.68 (22 December 2026): the limits a service sends with each answer travel back to the page (patch for ingenium_app.py,
Mac and Windows). Phaistos's launcher is made from this one (phaistos/refresh_apps.py).

Her words (21 December 2026): "I want to see my weekly and hourly limits from Claude, Ollama, ChatGPT and every other providers inside
of Ingenium and Phaistos, the same way I can view them on their own apps and websites. I want that system wired into the apps so that I
can keep track of my usage via API calls inside of all of my apps and without constantly having to leave the app to go see it."

Claude (the Anthropic API) and OpenAI say a key's limits per minute in the headers of every answer (anthropic-ratelimit-*,
anthropic-priority-*, x-ratelimit-*, retry-after; read in their documentation on 22 December 2026). The app's relay gave the page only
the status and the kind of an answer, so the page could not see them. Now the relay also sends those headers, and only those, as one
header of its own (X-Upstream-Limits: a small JSON object, ASCII only, at most 40 names of at most 60 letters and values of at most 120),
and the page's Usage panel (modules/r451.js) shows them. No key and nothing else of the answer is added.

    python3 build/desktop/app_usage_868.py <repo>/ingenium_app.py"""
import sys

MARK = "_usage_limits_868"

CODE = r'''
# ---- 8.68: the limits a service sends with each answer travel back to the page (app_usage_868.py) ----
_USAGE_LIM_868 = re.compile(r"^(?:anthropic-ratelimit-|anthropic-priority-|x-ratelimit-)[a-z0-9-]{1,60}$|^retry-after$")


def _usage_limits_868(resp):
    """The headers that say a key's limits (Anthropic's and OpenAI's own names), as one small JSON text; "" when there are none."""
    hs = getattr(resp, "headers", None)
    if hs is None:
        return ""
    out = {}
    try:
        items = list(hs.items())
    except Exception:
        return ""
    for k, v in items:
        k = str(k).strip().lower()
        if len(out) >= 40 or not _USAGE_LIM_868.match(k):
            continue
        v = str(v).strip()
        if v and len(v) <= 120 and all(32 <= ord(c) < 127 for c in v):
            out[k] = v
    if not out:
        return ""
    return json.dumps(out, separators=(",", ":"), ensure_ascii=True)

'''

HOOK = r'''        # 8.68 (app_usage_868.py): the limits a service sends with each answer travel back to the page (X-Upstream-Limits)
        try:
            _lim = _usage_limits_868(resp)
            if _lim:
                h.send_header("X-Upstream-Limits", _lim)
        except Exception:
            pass
'''

ANCHOR = '''        h.send_header("Cache-Control", "no-store")
        h.send_header("Connection", "close")
        h.end_headers()
        read = getattr(resp, "read1", None) or resp.read'''

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("already patched", p)
        sys.exit(0)
    fn = "\ndef _relay_stream(h):\n"
    if s.count(fn) != 1 or s.count(ANCHOR) != 1 or s.find(ANCHOR) < s.find(fn) or "\nimport json" not in s or "\nimport re" not in s:
        sys.exit("%s: the place for the code was not found" % p)
    # the hook, inside _relay_stream, just before its last headers
    s = s.replace(ANCHOR, HOOK + ANCHOR, 1)
    # the helper, just before _relay_stream
    i = s.find(fn)
    s = s[:i] + "\n" + CODE.strip("\n") + "\n\n" + s[i:]
    open(p, "w", encoding="utf-8").write(s)
    print("patched", p)
