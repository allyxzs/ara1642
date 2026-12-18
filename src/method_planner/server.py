
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, DEMO_INPUT
from .web import PAGE
PORT = 16420
def make_server(port=PORT):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def send_body(self, code, ctype, body):
            b = body.encode(); self.send_response(code)
            self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b)))
            self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            if self.path == "/": self.send_body(200, "text/html; charset=utf-8", PAGE)
            elif self.path == "/api/health":
                self.send_body(200, "application/json", json.dumps({"ok":True,"agente":"ara1642","porta":port}))
            elif self.path == "/api/demo":
                self.send_body(200, "application/json", json.dumps({"input":DEMO_INPUT,"result":analyze(DEMO_INPUT)}))
            else: self.send_body(404, "application/json", '{"error":"not found"}')
        def do_POST(self):
            if self.path != "/api/plan":
                return self.send_body(404, "application/json", '{"error":"not found"}')
            try:
                data = json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
                self.send_body(200, "application/json", json.dumps(analyze(data)))
            except Exception as e:
                self.send_body(400, "application/json", json.dumps({"error":str(e)}))
    return HTTPServer(("127.0.0.1", port), H)
