#!/usr/bin/env python3
"""Ambient IT J1: guided monolith/microservices observation, Python standard library only.

This is a deliberately tiny teaching simulation, not an example production API.
Services bind to 127.0.0.1 and never expose ports on the network.
"""
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

PORTS = {"monolith": 18080, "catalogue": 18081, "reservations": 18082}
BASE = Path(tempfile.gettempdir()) / f"ambient-microservices-{os.getuid()}"
SCRIPT = str(Path(__file__).resolve())


def fetch(url):
    try:
        with urlopen(url, timeout=1.5) as response:
            return response.status, response.read().decode("utf-8")
    except HTTPError as exc:
        return exc.code, exc.read().decode("utf-8")
    except URLError as exc:
        return "unreachable", str(exc.reason)


def serve(name):
    class Handler(BaseHTTPRequestHandler):
        def respond(self, code, value):
            raw = json.dumps(value, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if self.path == "/health":
                return self.respond(200, {"process": name, "alive": True})
            if self.path == "/catalogue" and name in ("monolith", "catalogue"):
                return self.respond(200, {"items": ["formation", "coaching"]})
            if self.path == "/reservations" and name == "monolith":
                return self.respond(200, {"reference": "R-001", "item": "formation"})
            if self.path == "/reservations" and name == "reservations":
                code, _ = fetch("http://127.0.0.1:18081/catalogue")
                if code != 200:
                    return self.respond(503, {"error": "service catalogue indisponible"})
                return self.respond(200, {"reference": "R-001", "item": "formation"})
            self.respond(404, {"error": "unknown endpoint"})

        def log_message(self, fmt, *args):
            return  # Keep the terminal readable for the first lesson.

    ThreadingHTTPServer(("127.0.0.1", PORTS[name]), Handler).serve_forever()


def pid_path(name):
    return BASE / f"{name}.pid"


def alive_pid(name):
    path = pid_path(name)
    if not path.exists():
        return None
    try:
        pid = int(path.read_text())
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().replace(b"\0", b" ").decode()
        if SCRIPT in cmd and f"_serve {name}" in cmd:
            return pid
    except (OSError, ValueError):
        pass
    path.unlink(missing_ok=True)
    return None


def start(name):
    if alive_pid(name):
        print(f"{name}: déjà démarré (port {PORTS[name]})")
        return
    BASE.mkdir(mode=0o700, parents=True, exist_ok=True)
    log = BASE / f"{name}.log"
    with log.open("a") as handle:
        process = subprocess.Popen(
            [sys.executable, SCRIPT, "_serve", name],
            stdin=subprocess.DEVNULL,
            stdout=handle,
            stderr=handle,
            start_new_session=True,
        )
    pid_path(name).write_text(f"{process.pid}\n")
    for _ in range(30):
        code, _ = fetch(f"http://127.0.0.1:{PORTS[name]}/health")
        if code == 200:
            print(f"{name}: DÉMARRÉ, pid {process.pid}, localhost:{PORTS[name]}")
            return
        if process.poll() is not None:
            break
        time.sleep(0.1)
    print(f"Impossible de démarrer {name}; journal : {log}", file=sys.stderr)
    print(log.read_text()[-1200:], file=sys.stderr)
    raise SystemExit(1)


def stop(name):
    pid = alive_pid(name)
    if pid:
        os.kill(pid, signal.SIGTERM)
        print(f"{name}: ARRÊT demandé (pid {pid})")
    else:
        print(f"{name}: déjà arrêté")
    pid_path(name).unlink(missing_ok=True)


def show(url):
    code, response = fetch(url)
    print(f"GET {url} -> {code}  {response}")


def observe(name):
    if name == "monolith":
        show("http://127.0.0.1:18080/catalogue")
        show("http://127.0.0.1:18080/reservations")
    else:
        show("http://127.0.0.1:18081/catalogue")
        show("http://127.0.0.1:18082/health")
        show("http://127.0.0.1:18082/reservations")


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "_serve" and args[1] in PORTS:
        serve(args[1])
        return
    if args == ["start-monolith"]:
        start("monolith")
    elif args == ["start-microservices"]:
        start("catalogue")
        start("reservations")
    elif args == ["observe-monolith"]:
        observe("monolith")
    elif args == ["observe-microservices"]:
        observe("microservices")
    elif args == ["stop-catalogue"]:
        stop("catalogue")
    elif args == ["stop-monolith"]:
        stop("monolith")
    elif args == ["cleanup"]:
        for name in PORTS:
            stop(name)
    else:
        print(
            "Usage: python3 demo.py {start-monolith|observe-monolith|"
            "start-microservices|observe-microservices|stop-catalogue|"
            "stop-monolith|cleanup}"
        )
        sys.exit(2)


if __name__ == "__main__":
    main()
