"""GET /jobs?city=Pune&q=analyst[&fresher_only=false]  ->  JSON, newest first. Stdlib only.
Run: python server.py   (PORT env var, default 8000)"""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from jobfeed.feed import load, search

JOBS = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json"))

def handle(path):
    u = urlparse(path)
    if u.path.rstrip("/") not in ("/jobs", ""):
        return 404, {"error": "not found"}
    a = parse_qs(u.query)
    one = lambda k: (a.get(k) or [None])[0]
    fresher = (one("fresher_only") or "true").lower() not in ("false", "0", "no")
    res = search(JOBS, city=one("city"), role_contains=one("q"), fresher_only=fresher)
    return 200, {"count": len(res), "jobs": res}

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        code, body = handle(self.path)
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    ThreadingHTTPServer(("", port), H).serve_forever()
