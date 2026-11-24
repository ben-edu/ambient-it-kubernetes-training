import json
import os
import socket
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

VERSION = Path("/app/VERSION").read_text().strip() if Path("/app/VERSION").exists() else Path(__file__).with_name("VERSION").read_text().strip()
INSTANCE = socket.gethostname()

class BadRequest(Exception):
    pass

class Handler(BaseHTTPRequestHandler):
    server_version = "CloudShop"
    def log_message(self, *args):
        pass
    def send(self, status, payload, content_type="application/json"):
        data = json.dumps(payload, ensure_ascii=False).encode() if content_type == "application/json" else payload.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        print(json.dumps({"component": self.server.component, "version": VERSION, "instance": INSTANCE,
            "method": self.command, "path": self.route_path, "status": status,
            "duration_ms": round((time.monotonic()-self.started)*1000, 2)}, ensure_ascii=False), flush=True)
    def body(self):
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4096:
                raise ValueError()
            payload = json.loads(self.rfile.read(size))
            if not isinstance(payload, dict):
                raise ValueError()
            return payload
        except (ValueError, UnicodeError):
            raise BadRequest("Requête JSON invalide")
    def do_GET(self):
        self.dispatch()
    def do_POST(self):
        self.dispatch()
    def dispatch(self):
        self.started = time.monotonic()
        # Routing uses the path only, not optional query parameters.
        self.route_path = self.path.partition("?")[0]
        try:
            if self.command == "GET" and self.route_path == "/health":
                self.send(200, {"status":"ok", "component":self.server.component})
            elif self.command == "GET" and self.route_path == "/info":
                self.send(200, self.server.info)
            else:
                self.server.route(self)
        except BadRequest as exc:
            self.send(400, {"error":str(exc)})
        except (BrokenPipeError, ConnectionResetError):
            pass
        except Exception as exc:
            print(json.dumps({"component":self.server.component,"error_type":type(exc).__name__}), flush=True)
            self.send(500, {"error":"Erreur interne"})

def serve(component, route, **config):
    server = ThreadingHTTPServer(("0.0.0.0", 8080), Handler)
    server.component = component
    server.info = {"component":component,"version":VERSION,"instance":INSTANCE,**config}
    server.route = route
    print(json.dumps({"event":"startup",**server.info}, ensure_ascii=False), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
