#!/usr/bin/env python3
"""S10 — Módulo de Bloqueo / Redes.

- Lista de bloqueo persistente (SQLite) con motivo, nivel y estado.
- Alertas de seguridad ante análisis de alto riesgo.
- Generación de reglas para nftables, iptables, /etc/hosts y pfSense (simulación).
- Simulación de tráfico: indica si una URL/dominio sería bloqueado.

No aplica reglas reales en el sistema operativo: todo es simulación
documentada para el proyecto (ver docs/S10-bloqueo-redes.md).
"""
from __future__ import annotations

import sqlite3
import time
from pathlib import Path
from urllib.parse import urlparse

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "phishing.db"
UMBRAL_BLOQUEO = 56  # nivel critica (E2/S06)


def _db() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS blocklist(
        dominio TEXT PRIMARY KEY, motivo TEXT, nivel TEXT NOT NULL,
        origen TEXT, ts REAL NOT NULL, activo INTEGER NOT NULL DEFAULT 1);
    CREATE TABLE IF NOT EXISTS alertas(
        id INTEGER PRIMARY KEY AUTOINCREMENT, dominio TEXT NOT NULL,
        nivel TEXT NOT NULL, score INTEGER NOT NULL, mensaje TEXT,
        ts REAL NOT NULL, atendida INTEGER NOT NULL DEFAULT 0);
    """)
    return conn


def dominio_de(url: str) -> str:
    p = urlparse(url if "//" in url else "http://" + url)
    return (p.hostname or "").lower()


def debe_bloquear(nivel: str, score: int, reputation: str = "unknown") -> bool:
    """Regla S10: bloquear si crítica + reputación maliciosa, o score >= 90."""
    if reputation == "malicioso":
        return True
    return nivel == "critica" and score >= 90


def agregar(dominio: str, motivo: str, nivel: str = "critica",
            origen: str = "manual") -> dict:
    dominio = dominio.lower().strip()
    if not dominio:
        raise ValueError("dominio vacío")
    with _db() as c:
        c.execute("""INSERT INTO blocklist(dominio,motivo,nivel,origen,ts,activo)
                     VALUES (?,?,?,?,?,1)
                     ON CONFLICT(dominio) DO UPDATE SET
                       motivo=excluded.motivo, nivel=excluded.nivel,
                       origen=excluded.origen, ts=excluded.ts, activo=1""",
                  (dominio, motivo, nivel, origen, time.time()))
    return {"dominio": dominio, "motivo": motivo, "nivel": nivel, "activo": True}


def quitar(dominio: str) -> bool:
    with _db() as c:
        cur = c.execute("DELETE FROM blocklist WHERE dominio=?", (dominio.lower(),))
        return cur.rowcount > 0


def listar(solo_activos: bool = True) -> list[dict]:
    sql = "SELECT dominio,motivo,nivel,origen,ts,activo FROM blocklist"
    if solo_activos:
        sql += " WHERE activo=1"
    sql += " ORDER BY ts DESC"
    with _db() as c:
        return [dict(f) for f in c.execute(sql).fetchall()]


def alerta(dominio: str, nivel: str, score: int, mensaje: str) -> dict:
    with _db() as c:
        cur = c.execute("""INSERT INTO alertas(dominio,nivel,score,mensaje,ts,atendida)
                           VALUES (?,?,?,?,?,0)""",
                        (dominio, nivel, score, mensaje, time.time()))
        return {"id": cur.lastrowid, "dominio": dominio, "nivel": nivel,
                "score": score, "mensaje": mensaje, "atendida": False}


def alertas(solo_pendientes: bool = False, limite: int = 50) -> list[dict]:
    sql = "SELECT id,dominio,nivel,score,mensaje,ts,atendida FROM alertas"
    if solo_pendientes:
        sql += " WHERE atendida=0"
    sql += " ORDER BY ts DESC LIMIT ?"
    with _db() as c:
        return [dict(f) for f in c.execute(sql, (limite,)).fetchall()]


def atender(alerta_id: int) -> bool:
    with _db() as c:
        cur = c.execute("UPDATE alertas SET atendida=1 WHERE id=?", (alerta_id,))
        return cur.rowcount > 0


def procesar(url: str, resultado: dict, reputation: str = "unknown") -> dict:
    """Se invoca tras cada análisis: genera alerta y bloqueo si aplica."""
    dom = dominio_de(url)
    out = {"dominio": dom, "bloqueado": False, "alerta_id": None}
    if resultado["nivel"] in ("critica", "sospechosa"):
        a = alerta(dom, resultado["nivel"], resultado["score"],
                   f"Análisis {resultado['nivel']} ({resultado['score']}%) en {dom}")
        out["alerta_id"] = a["id"]
    if debe_bloquear(resultado["nivel"], resultado["score"], reputation):
        agregar(dom, f"Auto-bloqueo: {resultado['score']}% riesgo", resultado["nivel"], "auto")
        out["bloqueado"] = True
    out["en_lista"] = dom in {r["dominio"] for r in listar()}
    return out


def simular(url: str) -> dict:
    """Simulación de filtrado: ¿el dominio está bloqueado?"""
    dom = dominio_de(url)
    with _db() as c:
        row = c.execute("SELECT * FROM blocklist WHERE dominio=? AND activo=1", (dom,)).fetchone()
    if row:
        return {"dominio": dom, "accion": "BLOQUEAR", "motivo": row["motivo"],
                "regla": f"nft add rule inet filter output ip daddr @bloqueados drop  # {dom}"}
    return {"dominio": dom, "accion": "PERMITIR", "motivo": "sin regla de bloqueo",
            "regla": None}


def exportar(formato: str = "nft") -> str:
    dominios = [r["dominio"] for r in listar()]
    if formato == "nft":
        set_ = ", ".join(f'"{d}"' for d in dominios)
        return (f"# S10 — nftables (simulación)\n"
                f"table inet filtro_phishing {{\n"
                f"  set bloqueados {{ type ipv4_addr; flags interval; elements = {{ }} }}\n"
                f"  chain salida {{ type filter hook output priority 0; policy accept;\n"
                f"    ip daddr @bloqueados drop\n  }}\n}}\n"
                f"# Dominios bloqueados ({len(dominios)}): {set_ or '(vacío)'}\n")
    if formato == "iptables":
        lineas = ["# S10 — iptables (simulación)"]
        lineas += [f"iptables -A OUTPUT -d $(dig +short {d} | head -n1) -j DROP  # {d}"
                   for d in dominios]
        return "\n".join(lineas) + "\n"
    if formato == "hosts":
        return "# S10 — /etc/hosts (simulación)\n" + "\n".join(
            f"0.0.0.0 {d}" for d in dominios) + "\n"
    if formato == "pfsense":
        return ("# S10 — pfSense / alias de URL (simulación)\n"
                "# Firewall > Aliases > URLs: crear alias tipo 'URL' con:\n"
                + "\n".join(f"#   {d}" for d in dominios) + "\n")
    raise ValueError(f"formato no soportado: {formato} (nft|iptables|hosts|pfsense)")


if __name__ == "__main__":
    # Auto-verificación
    d = "demo-s10.example"
    agregar(d, "prueba S10")
    assert any(r["dominio"] == d for r in listar())
    assert simular("http://" + d + "/login")["accion"] == "BLOQUEAR"
    a = alerta(d, "critica", 95, "prueba")
    assert alertas(solo_pendientes=True)
    assert atender(a["id"])
    assert "drop" in exportar("nft")
    assert "0.0.0.0 " + d in exportar("hosts")
    quitar(d)
    print("[S10] OK — blocklist, alertas, simulación y exportación verificados")
