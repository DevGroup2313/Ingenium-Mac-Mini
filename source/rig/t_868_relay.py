"""The relay's new helper, on a real urllib answer from a stand-in service (no key, nothing leaves this machine)."""
import http.server, json, re, sys, threading, urllib.request, urllib.error
src = open(sys.argv[1], encoding="utf-8").read()
code = src[src.index("# ---- 8.68: the limits"):src.index("\ndef _relay_stream(h):")]
g = {"re": re, "json": json}; exec(code, g); lim = g["_usage_limits_868"]
H = {"anthropic-ratelimit-requests-limit": "50", "anthropic-ratelimit-requests-remaining": "49", "anthropic-ratelimit-requests-reset": "2026-12-22T10:01:00Z",
     "anthropic-ratelimit-input-tokens-limit": "30000", "anthropic-ratelimit-input-tokens-remaining": "29000", "x-ratelimit-reset-tokens": "6m0s",
     "retry-after": "12", "x-secret-thing": "no", "set-cookie": "a=b", "anthropic-ratelimit-bad": "caf\u00e9"}
class S(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        code = 429 if self.path == "/429" else 200
        self.send_response(code)
        for k, v in H.items():
            try: self.send_header(k, v)
            except Exception: pass
        self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b"{}")
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
ok = 0; bad = 0
def check(name, cond):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name); ok += bool(cond); bad += (not cond)
r = urllib.request.urlopen("http://127.0.0.1:%d/" % port, timeout=5)
out = lim(r); d = json.loads(out)
check("the limit headers are carried", d.get("anthropic-ratelimit-requests-limit") == "50" and d.get("anthropic-ratelimit-input-tokens-remaining") == "29000")
check("OpenAI's names are carried", d.get("x-ratelimit-reset-tokens") == "6m0s")
check("retry-after is carried", d.get("retry-after") == "12")
check("no other header is carried", "x-secret-thing" not in d and "set-cookie" not in d and "content-type" not in d)
check("a value that is not plain ASCII is left out", "anthropic-ratelimit-bad" not in d)
check("the text is ASCII, one line", out.isascii() and "\n" not in out and "\r" not in out)
try:
    urllib.request.urlopen("http://127.0.0.1:%d/429" % port, timeout=5); e = None
except urllib.error.HTTPError as he:
    e = he
check("a refusal (429) carries its limits too", e is not None and json.loads(lim(e)).get("anthropic-ratelimit-requests-remaining") == "49")
class N: headers = None
check("no headers: nothing", lim(N()) == "")
class M:
    class headers:
        @staticmethod
        def items(): return [("anthropic-ratelimit-requests-limit", "5")] + [("x-ratelimit-limit-x%d" % i, "1") for i in range(60)]
check("never more than forty", len(json.loads(lim(M()))) == 40)
srv.shutdown(); print("%d of %d" % (ok, ok + bad)); sys.exit(1 if bad else 0)
