#!/usr/bin/env python3
"""E7 · S07 + S10 — API REST del Phishing Detector.

POST /api/analyze    {url}            -> nivel, score, hits, razones, bloqueo
POST /api/login      {usuario,pass}   -> token, rol, permisos
GET  /api/historial                   -> historial cifrado (auth)
GET  /api/auditoria                   -> bitácora (admin)
GET  /api/alerts                      -> alertas de seguridad (S10)
POST /api/alerts/<id>/ack             -> marcar alerta atendida (S10)
GET  /api/alerts/stream               -> SSE de alertas en tiempo real (S10)
GET  /api/blocklist                   -> dominios bloqueados (S10)
POST /api/blocklist {dominio,...}     -> agregar a lista de bloqueo (S10)
DELETE /api/blocklist?dominio=...     -> quitar de la lista (S10)
GET  /api/blocklist/export?formato=   -> reglas nft|iptables|hosts|pfsense (S10)
GET  /api/simulate?url=...            -> simulación de filtrado (S10)
GET  /api/health                      -> estado del motor

Uso: python3 backend/api.py [--port 8000]
"""
from __future__ import annotations

import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import backend.auth as auth  # noqa: E402
import backend.blocking as blocking  # noqa: E402
import backend.network_security as netsec  # noqa: E402
from engine.motor import evaluar  # noqa: E402

SESIONES: dict[str, dict] = {}

RAZONES = {
    "ip": "Dirección IP explícita en lugar de dominio",
    "larga": "Longitud excesiva (>75 caracteres)",
    "multisub": "Más de 3 niveles de subdominio",
    "keywords": "Palabras clave sospechosas (login/verify/secure/update)",
    "sin_https": "Sin HTTPS",
    "arroba": "Arroba (@): destino real oculto",
    "guion": "Guion en dominio (typosquatting)",
}


class Handler(BaseHTTPRequestHandler):
    server_version = "PhishingAPI/1.1"

    # ---------- helpers ----------
    def _json(self, data, code=200):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        # CORS (S09: dashboard en GitHub Pages)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        # Chrome Private Network Access: permite que una pagina HTTPS (GitHub Pages)
        # llame a la API en localhost. El navegador envia este header en el preflight.
        if self.headers.get("Access-Control-Request-Private-Network", "").lower() == "true":
            self.send_header("Access-Control-Allow-Private-Network", "true")
        self.end_headers()
        self.wfile.write(body)

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(n) or b"{}")
        except json.JSONDecodeError:
            return {}

    def _sesion(self):
        auth_h = self.headers.get("Authorization", "")
        return SESIONES.get(auth_h.replace("Bearer ", "").strip())

    def _ruta(self):
        p = urlparse(self.path)
        return p.path.rstrip("/") or "/", parse_qs(p.query)

    def log_message(self, fmt, *args):  # log limpio
        sys.stdout.write("[API] " + (fmt % args) + "\n")

    # ---------- rutas ----------
    def do_OPTIONS(self):
        self._json({})

    def do_GET(self):
        ruta, q = self._ruta()

        if ruta == "/":
            return self._json({
                "servicio": "Phishing Detector API",
                "estado": "ok",
                "dashboard": "python3 serve.py → http://localhost:8000",
                "endpoints": ["/api/health", "/api/analyze", "/api/alerts",
                              "/api/blocklist", "/api/network/analyze",
                              "/api/historial", "/api/auditoria"],
            })
        if ruta == "/api/health":
            return self._json({"status": "ok", "motor": "engine/motor.py",
                               "reglas": "engine/phishing_rules.pl",
                               "bloqueo": "backend/blocking.py"})
        if ruta == "/api/historial":
            s = self._sesion()
            if not auth.requiere_rol(s, "ver_historial"):
                return self._json({"error": "no autorizado"}, 401)
            return self._json({"historial": auth.historial(s["usuario"])})
        if ruta == "/api/auditoria":
            s = self._sesion()
            if not auth.requiere_rol(s, "ver_auditoria"):
                return self._json({"error": "no autorizado (requiere admin)"}, 403)
            return self._json({"auditoria": auth.auditoria()})

        # ---- S10 bloqueo / redes ----
        if ruta == "/api/alerts":
            pendientes = q.get("pendientes", ["0"])[0] == "1"
            return self._json({"alerts": blocking.alertas(solo_pendientes=pendientes)})
        if ruta == "/api/alerts/stream":
            return self._stream_alertas()
        if ruta == "/api/blocklist":
            return self._json({"blocklist": blocking.listar()})
        if ruta == "/api/blocklist/export":
            formato = q.get("formato", ["nft"])[0]
            try:
                reglas = blocking.exportar(formato)
            except ValueError as e:
                return self._json({"error": str(e)}, 400)
            return self._json({"formato": formato, "reglas": reglas})
        if ruta == "/api/simulate":
            url = q.get("url", [""])[0]
            if not url:
                return self._json({"error": "parámetro 'url' requerido"}, 400)
            return self._json(blocking.simular(url))

        # ---- Seguridad en Redes (cierre complementario) ----
        if ruta == "/api/network/indicators":
            return self._json(netsec.catalogo())

        self._json({"error": "no encontrado"}, 404)

    def do_POST(self):
        ruta, _ = self._ruta()

        if ruta == "/api/analyze":
            data = self._body()
            url = (data.get("url") or "").strip()
            if not url:
                return self._json({"error": "campo 'url' requerido"}, 400)
            if not url.startswith("http"):
                url = "http://" + url
            r = evaluar(url)
            reputation = data.get("reputation") or "unknown"
            bloqueo = blocking.procesar(url, r, reputation)
            s = self._sesion()
            usuario = s["usuario"] if s else "anon"
            auth.guardar_historial(usuario, url, r["nivel"], r["score"])
            return self._json({
                "url": r["url"], "nivel": r["nivel"], "score": r["score"],
                "hits": r["hits"],
                "razones": [RAZONES[h] for h in r["hits"]],
                "reputation": reputation,
                "bloqueo": bloqueo,
            })
        if ruta == "/api/login":
            data = self._body()
            sesion = auth.login(data.get("usuario", ""), data.get("password", ""))
            if not sesion:
                return self._json({"error": "credenciales inválidas"}, 401)
            SESIONES[sesion["token"]] = sesion
            return self._json(sesion)
        if ruta == "/api/blocklist":
            data = self._body()
            if not data.get("dominio"):
                return self._json({"error": "campo 'dominio' requerido"}, 400)
            try:
                reg = blocking.agregar(data["dominio"], data.get("motivo", "manual"),
                                       data.get("nivel", "critica"))
            except ValueError as e:
                return self._json({"error": str(e)}, 400)
            return self._json({"ok": True, "regla": reg})

        if ruta == "/api/network/analyze":
            data = self._body()
            url = (data.get("url") or "").strip()
            if not url:
                return self._json({"error": "campo 'url' requerido"}, 400)
            return self._json(netsec.evaluar_red(
                url,
                wifi=data.get("wifi", "wpa2"),
                tls=data.get("tls", "1.3"),
                cert_valido=data.get("cert_valido", True),
                hsts=data.get("hsts", True),
                redirects=data.get("redirects", 0),
                dns_ok=data.get("dns_ok", True),
            ))

        if ruta.startswith("/api/alerts/") and ruta.endswith("/ack"):
            try:
                alerta_id = int(ruta.split("/")[3])
            except (IndexError, ValueError):
                return self._json({"error": "id inválido"}, 400)
            if not blocking.atender(alerta_id):
                return self._json({"error": "alerta no encontrada"}, 404)
            return self._json({"ok": True, "id": alerta_id, "atendida": True})

        self._json({"error": "no encontrado"}, 404)

    def do_DELETE(self):
        ruta, q = self._ruta()
        if ruta == "/api/blocklist":
            dominio = q.get("dominio", [""])[0]
            if not dominio:
                return self._json({"error": "parámetro 'dominio' requerido"}, 400)
            if not blocking.quitar(dominio):
                return self._json({"error": "dominio no encontrado"}, 404)
            return self._json({"ok": True, "dominio": dominio, "eliminado": True})
        self._json({"error": "no encontrado"}, 404)

    # ---------- S10: SSE de alertas ----------
    def _stream_alertas(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "keep-alive")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        ultimo = time.time()
        try:
            self.wfile.write(b": conectado al stream de alertas\n\n")
            self.wfile.flush()
            while True:
                nuevas = [a for a in blocking.alertas(limite=50) if a["ts"] > ultimo]
                for a in reversed(nuevas):
                    payload = json.dumps(a, ensure_ascii=False)
                    self.wfile.write(f"event: alerta\ndata: {payload}\n\n".encode())
                ultimo = max([ultimo] + [a["ts"] for a in nuevas])
                self.wfile.write(b": ping\n\n")
                self.wfile.flush()
                time.sleep(2)
        except (BrokenPipeError, ConnectionResetError):
            return


def main(port: int = 8000) -> ThreadingHTTPServer:
    srv = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


if __name__ == "__main__":
    port = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 8000
    print(f"[S07/S10] API en http://localhost:{port}  (Ctrl+C para salir)")
    try:
        main(port).serve_forever()
    except KeyboardInterrupt:
        print("\n[API] detenido")
