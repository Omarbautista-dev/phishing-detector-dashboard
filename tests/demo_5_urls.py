#!/usr/bin/env python3
"""Prueba final de laboratorio — 5 URLs.

Analiza 5 URLs con el motor de phishing (7 indicadores) y el módulo de
Seguridad en Redes, y genera docs/pruebas_5_urls.json + tabla Markdown.

Uso: python3 tests/demo_5_urls.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import backend.network_security as netsec  # noqa: E402
from engine.motor import evaluar  # noqa: E402

SALIDA = ROOT / "docs" / "pruebas_5_urls.json"

# Contexto de laboratorio por URL: (url, wifi, tls, cert, hsts, redirects, dns_ok, nota)
CASOS = [
    ("https://www.banco.com.mx", "wpa2", "1.3", True, True, 0, True,
     "Sitio legítimo por HTTPS con TLS/certificado válidos."),
    ("http://192.168.0.1/banco-seguro-login@fake.com/verify", "wpa2", "1.3", True, True, 0, True,
     "HTTP, IP explícita y @ que oculta el destino real."),
    ("https://banco-seguro-login.verify-account-update.com.mx/update", "wpa2", "1.3", True, True, 0, True,
     "HTTPS válido pero dominio y palabras clave de phishing: el cifrado no valida la legitimidad."),
    ("https://bit.ly/3xK9fQm", "wpa2", "1.3", True, True, 2, True,
     "Acortador: el motor de reglas no ve el destino final (límite documentado)."),
    ("http://10.0.0.5:8080/sat/login", "abierta", "1.0", False, False, 0, True,
     "HTTP, puerto no estándar, IP, Wi-Fi abierta y certificado inválido."),
]


def main() -> None:
    filas = []
    for url, wifi, tls, cert, hsts, redirs, dns, nota in CASOS:
        phish = evaluar(url)
        red = netsec.evaluar_red(url, wifi=wifi, tls=tls, cert_valido=cert,
                                 hsts=hsts, redirects=redirs, dns_ok=dns)
        filas.append({
            "url": url,
            "phishing": {"nivel": phish["nivel"], "score": phish["score"],
                         "indicadores": phish["hits"]},
            "red": {"nivel": red["nivel"], "score": red["score"],
                    "indicadores": red["indicadores"], "reglas": red["reglas"],
                    "contexto": red["contexto"]},
            "explicacion": nota,
        })
    SALIDA.write_text(json.dumps(filas, indent=2, ensure_ascii=False), encoding="utf-8")

    print("| # | URL | Phishing | Red | Explicación |")
    print("|:-:|:----|:---------|:----|:------------|")
    for i, f in enumerate(filas, 1):
        print(f"| {i} | `{f['url']}` | {f['phishing']['nivel']} {f['phishing']['score']}% | "
              f"{f['red']['nivel']} {f['red']['score']}/100 | {f['explicacion']} |")
    print(f"\n[DEMO] Resultados guardados en {SALIDA.relative_to(ROOT)}")
    print("[DEMO] HTTPS cifra el canal, pero NO garantiza que el sitio sea legítimo.")


if __name__ == "__main__":
    main()
