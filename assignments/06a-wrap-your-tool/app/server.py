"""Jung AI copy test: a small local web app around the Assignment 4 pipeline.

Usage:  python3 app/server.py            then open http://127.0.0.1:5707/
        JUNG_UI_PORT=5708 python3 app/server.py

Serves one page (index.html) and two JSON endpoints:
  GET  /api/config     the 12 archetypes, the copy types and the limits, read from the pipeline code
  POST /api/analyze    {copy, whose_brand, copy_type, intended_archetype, name} -> the result

Bound to 127.0.0.1 only. It answers only requests whose Host header is this machine, so another
site cannot reach it through the browser. One analysis runs at a time (three model calls at once
at most). Pasted copy is never written to disk: the log holds the time, the path, the status and
the seconds, nothing else. Python standard library only.
"""
import json
import os
import sys
import threading
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine  # noqa: E402

HOST = "127.0.0.1"
PORT = int(os.environ.get("JUNG_UI_PORT", "5707"))
LOG = os.path.normpath(os.path.join(HERE, "..", "runs", "server-log.jsonl"))
MAX_BODY = 100_000
BUSY = threading.Lock()
HTTP_FOR = {"ok": 200, "too_short": 422, "bad_field": 422, "no_copy": 422, "too_long": 422,
            "bad_request": 400, "model": 502}


def log(row):
    row = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), **row}
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")


class Handler(BaseHTTPRequestHandler):
    server_version = "JungAI-local/0.1"

    def log_message(self, *args):            # the default prints to stderr; we keep our own log
        pass

    def send_json(self, code, obj):
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def host_ok(self):
        host = (self.headers.get("Host") or "").lower()
        return host in (f"127.0.0.1:{PORT}", f"localhost:{PORT}")

    def do_GET(self):
        if not self.host_ok():
            return self.send_json(403, {"status": "error", "message": "This app only answers on this computer."})
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            data = open(os.path.join(HERE, "index.html"), "rb").read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy",
                             "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; "
                             "img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(data)
        elif path == "/api/config":
            self.send_json(200, engine.config())
        elif path == "/healthz":
            self.send_json(200, {"status": "ok"})
        else:
            self.send_json(404, {"status": "error", "message": "There is no page at this address."})

    def do_POST(self):
        t0 = time.time()
        if not self.host_ok():
            return self.send_json(403, {"status": "error", "message": "This app only answers on this computer."})
        if self.path.split("?", 1)[0] != "/api/analyze":
            return self.send_json(404, {"status": "error", "message": "There is no page at this address."})
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BODY:
            log({"path": "/api/analyze", "status": "bad_request", "http": 413 if n > MAX_BODY else 400})
            msg = ("That is more text than Jung AI can take in one go. Paste a shorter piece and try again."
                   if n > MAX_BODY else "The request was empty. Fill in the form and try again.")
            return self.send_json(413 if n > MAX_BODY else 400, {"status": "error", "kind": "bad_request", "message": msg})
        try:
            body = json.loads(self.rfile.read(n).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            log({"path": "/api/analyze", "status": "bad_request", "http": 400})
            return self.send_json(400, {"status": "error", "kind": "bad_request",
                                        "message": "The request could not be read. Reload the page and try again."})
        if not BUSY.acquire(blocking=False):
            log({"path": "/api/analyze", "status": "busy", "http": 503})
            return self.send_json(503, {"status": "error", "kind": "busy",
                                        "message": "Jung AI is reading another piece right now. Wait a moment and try again."})
        try:
            out = engine.analyze(body)
        except Exception:
            log({"path": "/api/analyze", "status": "crash", "http": 500,
                 "trace_last_line": traceback.format_exc().strip().splitlines()[-1][:200]})
            out = {"status": "error", "kind": "crash",
                   "message": "Something went wrong on our side. Your copy was not saved. Try again."}
            return self.send_json(500, out)
        finally:
            BUSY.release()
        code = 200 if out["status"] == "ok" else HTTP_FOR.get(out.get("kind"), 422)
        log({"path": "/api/analyze", "status": out["status"], "kind": out.get("kind"), "http": code,
             "run_id": out.get("run_id"), "seconds": round(time.time() - t0, 2),
             "readings_ok": out.get("readings_ok")})
        self.send_json(code, out)


if __name__ == "__main__":
    srv = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Jung AI copy test on http://{HOST}:{PORT}/  (this computer only). Ctrl+C to stop.", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
