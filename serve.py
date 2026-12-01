#!/usr/bin/env python3
"""Arranca el dashboard y la API en un solo puerto.

    python3 serve.py            ->  http://localhost:8000  (dashboard + API)

Rutas:
  /            dashboard (HTML/JS/CSS)
  /api/...     API REST (analyze, alerts, blocklist, network, ...)

Al usar un único origen (mismo puerto) el navegador no bloquea las llamadas
y el dashboard muestra "API conectada" sin configurar nada.

Uso: python3 serve.py [--port 8000]
"""
from __future__ import annotations

import functools
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import backend.api as api  # noqa: E402


class Handler(SimpleHTTPRequestHandler):
    """Sirve archivos estáticos y delega /api/* al handler de la API."""

    def _delegar_api(self, metodo: str) -> None:
        h = api.Handler.__new__(api.Handler)
        for attr in ("rfile", "wfile", "headers", "path", "command",
                     "request_version", "requestline", "client_address", "server"):
            setattr(h, attr, getattr(self, attr))
        h.close_connection = False
        getattr(h, metodo)()

    def _es_api(self) -> bool:
        return self.path.split("?")[0].startswith("/api")

    def do_GET(self):
        if self._es_api():
            return self._delegar_api("do_GET")
        return super().do_GET()

    def do_POST(self):
        if self._es_api():
            return self._delegar_api("do_POST")
        self.send_error(404, "no encontrado")

    def do_DELETE(self):
        if self._es_api():
            return self._delegar_api("do_DELETE")
        self.send_error(404, "no encontrado")

    def do_OPTIONS(self):
        if self._es_api():
            return self._delegar_api("do_OPTIONS")
        self.send_error(404, "no encontrado")

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stdout.write("[WEB] " + (fmt % args) + "\n")


def main() -> None:
    argv = sys.argv[1:]
    port = int(argv[argv.index("--port") + 1]) if "--port" in argv else 8000
    try:
        srv = ThreadingHTTPServer(
            ("0.0.0.0", port),
            functools.partial(Handler, directory=str(ROOT)),
        )
    except OSError as e:
        print(f"[serve] No se pudo abrir el puerto {port}: {e}")
        print(f"[serve] Si ya hay un servidor, ciérralo o usa: python3 serve.py --port {port + 1}")
        raise SystemExit(1)

    print("=" * 60)
    print(f"  Phishing Detector  ->  http://localhost:{port}")
    print(f"  API REST           ->  http://localhost:{port}/api/health")
    print("  Abre la primera URL en el navegador (Ctrl+C para salir).")
    print("=" * 60)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n[serve] detenido")


if __name__ == "__main__":
    main()
