#!/usr/bin/env python3
"""Arranca el dashboard y la API en local (modo conectado).

- Sirve el dashboard en  http://localhost:8080
- Sirve la API en       http://localhost:8000

Abre el dashboard en http://localhost:8080 (NO en GitHub Pages) para que el
navegador permita las llamadas a http://localhost:8000.

Uso: python3 serve.py [--web 8080] [--api 8000]
"""
from __future__ import annotations

import functools
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import backend.api as api  # noqa: E402


class Handler(SimpleHTTPRequestHandler):
    # Cache desactivada para ver los cambios al recargar
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stdout.write("[WEB] " + (fmt % args) + "\n")


def main() -> None:
    argv = sys.argv[1:]

    def arg(name: str, default: int) -> int:
        return int(argv[argv.index(name) + 1]) if name in argv else default

    web_port = arg("--web", 8080)
    api_port = arg("--api", 8000)

    api.main(api_port)
    web = ThreadingHTTPServer(
        ("0.0.0.0", web_port),
        functools.partial(Handler, directory=str(ROOT)),
    )
    threading.Thread(target=web.serve_forever, daemon=True).start()

    print(f"[DASH] Dashboard: http://localhost:{web_port}")
    print(f"[API ] Backend:   http://localhost:{api_port}")
    print("       Abre la URL del dashboard en el navegador. Ctrl+C para salir.")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        print("\n[serve] detenido")


if __name__ == "__main__":
    main()
