#!/usr/bin/env python3
"""A stand-in for the other app of the family lending its models on this computer (Ingenium 8.65, modules/r449.js), for
rig/t_865_sib.js. Not shipped. Invented computer and models only.

It answers as the real lender does (ingenium_app.py, _share_handler): HTTP/1.0, the same CORS headers, /ingenium/hello without a code
(with "app": "Ingenium", the family's protocol, and "name": the app that lends, Ingenium or Phaistos), /v1/models and
/v1/chat/completions with the pairing code as a Bearer token, and a stream in the common chat format. It pairs with the code alone
(no "pair", "seal" or "ask" in its hello), as a lender of 6.80 did, so the test needs no second screen.
Every request is appended to the log file as one JSON line (the Authorization value is not kept).
Usage: sib865_mock_lender.py <port> <logfile> <name: Ingenium|Phaistos> <id: 12 hex> [code]
"""
import http.server
import json
import socketserver
import sys
import threading
import time

PORT, LOG, NAME, LID = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
CODE = sys.argv[5] if len(sys.argv) > 5 else "K7QM-4HXP"
NORM = lambda c: "".join(ch for ch in str(c or "").upper() if ch.isalnum())
MODELS = [{"id": "m1", "name": "Qwen3.5 4B", "file": "Qwen3.5-4B-Q4_K_M.gguf", "size": 2740000000, "lineup": "qwen3.5-4b", "context_length": 32768,
           "max_tokens": 32512, "advice": "quick"},
          {"id": "m2", "name": "LFM2.5 1.2B Instruct", "file": "LFM2.5-1.2B-Instruct-Q4_K_M.gguf", "size": 730000000, "lineup": "lfm2.5-1.2b-instruct",
           "context_length": 32768, "max_tokens": 32512, "advice": "quick"}]
REPLY = "This reply comes from %s, lent on this computer. " % NAME
LOCK = threading.Lock()


def log(rec):
    with LOCK:
        with open(LOG, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec) + "\n")


class H(http.server.BaseHTTPRequestHandler):
    server_version = "Ingenium"
    protocol_version = "HTTP/1.0"

    def log_message(self, *a):
        pass

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type, X-Ingenium-Device")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def _json(self, code, obj):
        data = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self._cors()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _err(self, code, msg):
        self._json(code, {"error": {"message": msg, "code": code}})

    def _allowed(self):
        got = (self.headers.get("Authorization") or "").replace("Bearer ", "", 1).strip()
        if NORM(got) != NORM(CODE):
            self._err(401, "The pairing code is not right. It is shown on the sharing computer, in Settings.")
            return False
        return True

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        path = self.path.split("?", 1)[0].rstrip("/")
        log({"t": time.time(), "m": "GET", "path": path, "device": bool(self.headers.get("X-Ingenium-Device"))})
        if path == "/ingenium/hello":
            return self._json(200, {"app": "Ingenium", "name": NAME, "computer": "Mac-mini", "needs_code": True, "lends": True,
                                    "models": len(MODELS), "callins": True, "api": 2, "id": LID, "kind": "box",
                                    "addresses": ["127.0.0.1:%d" % PORT]})
        if not self._allowed():
            return
        if path in ("/v1/models", "/models"):
            return self._json(200, {"object": "list", "data": [dict(m, object="model", owned_by="Mac-mini") for m in MODELS]})
        if path == "/ingenium/info":
            return self._json(200, {"app": "Ingenium", "computer": "Mac-mini", "models": len(MODELS), "busy": 0, "queued": 0, "version": 2})
        return self._err(404, "not found")

    def _sse(self, obj):
        self.wfile.write(("data: " + json.dumps(obj) + "\n\n").encode("utf-8"))
        self.wfile.flush()

    def do_POST(self):
        path = self.path.split("?", 1)[0].rstrip("/")
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n) if n else b""
        try:
            body = json.loads(raw.decode("utf-8") or "{}")
        except Exception:
            body = {}
        if not self._allowed():
            return
        if path not in ("/v1/chat/completions", "/chat/completions"):
            return self._err(404, "not found")
        log({"t": time.time(), "m": "POST", "path": path, "model": body.get("model"), "n_messages": len(body.get("messages") or [])})
        self.send_response(200)
        self._cors()
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()

        def chunk(delta, fin=None):
            self._sse({"id": "chatcmpl-1", "object": "chat.completion.chunk", "model": body.get("model"),
                       "choices": [{"index": 0, "delta": delta, "finish_reason": fin}]})
        chunk({"role": "assistant", "content": None})
        for w in REPLY.split(" "):
            chunk({"content": w + " "})
            time.sleep(0.02)
        chunk({}, "stop")
        self.wfile.write(b"data: [DONE]\n\n")
        self.wfile.flush()


class S(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == "__main__":
    open(LOG, "w").close()
    print("mock %s lender on %d" % (NAME, PORT), flush=True)
    S(("127.0.0.1", PORT), H).serve_forever()
