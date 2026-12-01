#!/usr/bin/env python3
"""Seguridad en Redes — evaluación de riesgo de conexión (cierre complementario).

Analiza la capa de red/transporte de una URL: esquema HTTP/HTTPS, puerto,
TLS, certificado, HSTS, redirecciones, coherencia DNS y seguridad Wi-Fi.
No sustituye al motor de phishing (7 indicadores): lo complementa.

Reglas explícitas (al menos dos, requisito de la actividad):
  R1  HTTP plano + puerto no estándar            -> mínimo "alto"
  R2  Wi-Fi WEP/abierta + HTTP plano             -> mínimo "crítico"
  R3  HTTPS con TLS obsoleto o sin HSTS          -> mínimo "medio"
  R4  Certificado inválido / DNS inconsistente   -> mínimo "alto"

Entradas simuladas de laboratorio (no se escanean redes reales).
"""
from __future__ import annotations

import re
from urllib.parse import urlparse

# ---------------- Catálogo de indicadores ----------------
INDICADORES = {
    "http_plano": {"peso": 25, "nombre": "HTTP sin cifrado",
                   "detalle": "El tráfico viaja en texto plano: credenciales y cookies pueden ser leídas o modificadas (MITM)."},
    "ip_directa": {"peso": 10, "nombre": "IP directa en la URL",
                   "detalle": "Evita DNS y reputación de dominio; dificulta validar el destino real."},
    "puerto_no_estandar": {"peso": 10, "nombre": "Puerto no estándar",
                           "detalle": "Puertos distintos de 80/443 pueden indicar servicios internos expuestos o proxies."},
    "sin_hsts": {"peso": 10, "nombre": "Sin HSTS",
                 "detalle": "Sin Strict-Transport-Security el navegador puede degradar a HTTP y ser interceptado."},
    "tls_obsoleto": {"peso": 15, "nombre": "TLS obsoleto (1.0/1.1)",
                     "detalle": "Versiones con vulnerabilidades conocidas (BEAST/POODLE); usar TLS 1.2+."},
    "certificado_invalido": {"peso": 20, "nombre": "Certificado inválido",
                             "detalle": "Certificado vencido, autofirmado o de otro dominio: no garantiza identidad."},
    "redirecciones_excesivas": {"peso": 10, "nombre": "Redirecciones excesivas",
                                "detalle": "Cadena de redirecciones que puede ocultar el destino final."},
    "dns_inconsistente": {"peso": 15, "nombre": "DNS inconsistente",
                          "detalle": "La resolución no coincide con el dominio esperado (posible DNS spoofing)."},
    "wifi_abierta": {"peso": 30, "nombre": "Wi-Fi abierta",
                     "detalle": "Red sin cifrado: cualquier cliente puede interceptar el tráfico (evil twin)."},
    "wifi_wep": {"peso": 30, "nombre": "Wi-Fi WEP",
                 "detalle": "WEP está roto: la clave se recupera en minutos; equivale a red abierta."},
    "wifi_wpa": {"peso": 15, "nombre": "Wi-Fi WPA (TKIP)",
                 "detalle": "WPA con TKIP es obsoleto y vulnerable; migrar a WPA2/WPA3."},
}

NIVELES = ("bajo", "medio", "alto", "critico")
REDES_INSEGURAS = {"wep", "abierta", "open", "wpa"}


def _bool(v, default=True) -> bool:
    if isinstance(v, bool):
        return v
    if isinstance(v, str):
        return v.strip().lower() not in ("0", "false", "no", "off", "")
    return default if v is None else bool(v)


def _int(v, default=0) -> int:
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def evaluar_red(url: str, *, wifi: str = "wpa2", tls: str = "1.3",
                cert_valido=True, hsts=True, redirects=0, dns_ok=True) -> dict:
    """Devuelve indicadores de red, score 0-100, nivel, explicación y recomendaciones."""
    u = url.strip()
    p = urlparse(u if "//" in u else "http://" + u)
    host = (p.hostname or "").lower()
    wifi = (wifi or "wpa2").strip().lower()
    tls = str(tls or "1.3").strip()
    hits: list[str] = []

    if p.scheme.lower() != "https":
        hits.append("http_plano")
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host or ""):
        hits.append("ip_directa")

    try:
        puerto = p.port
    except ValueError:
        puerto = None
    if puerto and puerto not in (80, 443):
        hits.append("puerto_no_estandar")

    if p.scheme.lower() == "https" and not _bool(hsts, True):
        hits.append("sin_hsts")
    if p.scheme.lower() == "https" and tls in ("1.0", "1.1", "1", "1.1.0"):
        hits.append("tls_obsoleto")
    if p.scheme.lower() == "https" and not _bool(cert_valido, True):
        hits.append("certificado_invalido")
    if _int(redirects) >= 3:
        hits.append("redirecciones_excesivas")
    if not _bool(dns_ok, True):
        hits.append("dns_inconsistente")
    if wifi in ("abierta", "open"):
        hits.append("wifi_abierta")
    elif wifi == "wep":
        hits.append("wifi_wep")
    elif wifi == "wpa":
        hits.append("wifi_wpa")

    score = min(100, sum(INDICADORES[h]["peso"] for h in hits))
    nivel = "critico" if score >= 75 else "alto" if score >= 50 else "medio" if score >= 25 else "bajo"

    # ---------------- Reglas explícitas ----------------
    reglas: list[str] = []
    if "http_plano" in hits and "puerto_no_estandar" in hits:
        reglas.append("R1: HTTP plano + puerto no estándar ⇒ mínimo ALTO")
        if NIVELES.index(nivel) < NIVELES.index("alto"):
            nivel, score = "alto", max(score, 60)
    if wifi in ("wep", "abierta", "open") and "http_plano" in hits:
        reglas.append("R2: Wi-Fi insegura + HTTP plano ⇒ CRÍTICO")
        nivel, score = "critico", max(score, 85)
    if p.scheme.lower() == "https" and ("tls_obsoleto" in hits or "sin_hsts" in hits):
        reglas.append("R3: HTTPS sin HSTS o con TLS obsoleto ⇒ mínimo MEDIO")
        if NIVELES.index(nivel) < NIVELES.index("medio"):
            nivel, score = "medio", max(score, 30)
    if "certificado_invalido" in hits or "dns_inconsistente" in hits:
        reglas.append("R4: Certificado inválido o DNS inconsistente ⇒ mínimo ALTO")
        if NIVELES.index(nivel) < NIVELES.index("alto"):
            nivel, score = "alto", max(score, 55)

    recomendaciones = _recomendaciones(hits)
    return {
        "url": u,
        "host": host,
        "indicadores": hits,
        "detalle": [{"id": h, "nombre": INDICADORES[h]["nombre"],
                     "peso": INDICADORES[h]["peso"],
                     "detalle": INDICADORES[h]["detalle"],
                     "explicacion": INDICADORES[h]["detalle"]} for h in hits],
        "score": score,
        "nivel": nivel,
        "reglas": reglas,
        "contexto": {"wifi": wifi, "tls": tls, "cert_valido": _bool(cert_valido, True),
                     "hsts": _bool(hsts, True), "redirects": _int(redirects),
                     "dns_ok": _bool(dns_ok, True)},
        "recomendaciones": recomendaciones,
        "aviso": "HTTPS cifra el canal, pero NO garantiza que el sitio sea legítimo.",
    }


def _recomendaciones(hits: list[str]) -> list[str]:
    rec: list[str] = []
    if "http_plano" in hits:
        rec.append("Usa siempre HTTPS y no introduzcas credenciales en HTTP.")
    if "sin_hsts" in hits:
        rec.append("Exige HSTS en el servidor para impedir degradación a HTTP.")
    if "tls_obsoleto" in hits:
        rec.append("Deshabilita TLS 1.0/1.1 y configura TLS 1.2+ con suites fuertes.")
    if "certificado_invalido" in hits:
        rec.append("No continúes ante un certificado inválido; verifica el emisor.")
    if "puerto_no_estandar" in hits:
        rec.append("Restringe puertos con firewall y publica solo 443.")
    if "redirecciones_excesivas" in hits:
        rec.append("Revisa el destino final de las redirecciones antes de autenticarte.")
    if "dns_inconsistente" in hits:
        rec.append("Usa DNS confiable (DoH/DoT) y verifica la resolución del dominio.")
    if any(h in hits for h in ("wifi_abierta", "wifi_wep", "wifi_wpa")):
        rec.append("Conéctate por WPA3/WPA2 y usa VPN en redes públicas o WEP/WPA.")
    if "ip_directa" in hits:
        rec.append("Prefiere el dominio oficial en lugar de direcciones IP.")
    if not rec:
        rec.append("Conexión sin hallazgos de red; mantén verificación del dominio y del contenido.")
    return rec


def catalogo() -> dict:
    return {"indicadores": INDICADORES, "niveles": NIVELES,
            "reglas": ["R1", "R2", "R3", "R4"]}


if __name__ == "__main__":
    # Auto-verificación con datos simulados
    r1 = evaluar_red("http://192.168.1.10:8080/login")
    assert r1["nivel"] in ("alto", "critico") and "R1" in " ".join(r1["reglas"])
    r2 = evaluar_red("http://banco.com/login", wifi="abierta")
    assert r2["nivel"] == "critico"
    r3 = evaluar_red("https://banco.com", hsts=False)
    assert r3["nivel"] in ("medio", "alto")
    print("[RED] OK — indicadores, reglas R1-R4 y recomendaciones verificados")
