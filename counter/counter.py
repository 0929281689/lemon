import json, re, os, datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
LOG = os.path.expanduser("~/calc-counter/uses.jsonl")
VID_RE = re.compile(r"^[A-Za-z0-9-]{8,64}$")
class H(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/api/calc-use":
            self.send_response(404); self.end_headers(); return
        try:
            n = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(min(n, 1024)).decode("utf-8"))
            vid = str(data.get("vid", ""))
        except Exception:
            vid = ""
        if VID_RE.match(vid):
            os.makedirs(os.path.dirname(LOG), exist_ok=True)
            with open(LOG, "a") as f:
                f.write(json.dumps({"ts": datetime.datetime.utcnow().isoformat() + "Z", "vid": vid}) + "\n")
        self.send_response(204); self.end_headers()
    def log_message(self, *a):
        pass
HTTPServer(("127.0.0.1", 8765), H).serve_forever()
