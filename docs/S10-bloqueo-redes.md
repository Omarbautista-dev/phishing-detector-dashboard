# Módulo de Bloqueo / Redes (S10)
> S10 (09–13 Nov) · Admón. de Redes / Ciberseguridad · Omar · Completo (01-dic-2026)
> Código: `backend/blocking.py` + endpoints en `backend/api.py` + panel de alertas en el dashboard
> Pruebas: `tests/test_blocking.py` (11 casos) · `python3 backend/blocking.py` → `[S10] OK`

## 1. Reglas de simulación de bloqueo (US01)
- Tabla `blocklist` en SQLite: `dominio, motivo, nivel, origen, ts, activo`.
- **Regla de auto-bloqueo:** `reputación = malicioso` **o** `nivel = critica` con `score ≥ 90`.
- Simulación de filtrado: `GET /api/simulate?url=...` → `BLOQUEAR`/`PERMITIR` + regla sugerida.
- Exportación de reglas:
  - **nftables** (set + chain output drop),
  - **iptables** (OUTPUT -d … -j DROP),
  - **/etc/hosts** (`0.0.0.0 dominio`),
  - **pfSense** (alias de URL).

## 2. Alertas de seguridad (US02)
- Cada análisis `sospechosa`/`critica` crea una alerta (`id, dominio, nivel, score, mensaje, ts, atendida`).
- `GET /api/alerts` + `POST /api/alerts/<id>/ack`; contador de pendientes en `#alerts-count`.
- **Tiempo real:** `GET /api/alerts/stream` (SSE, `event: alerta`) y refresco por polling cada 10 s en el dashboard.
- Panel `#alerts-list` en el dashboard; clic para atender. Botón "Bloquear dominio" sobre el análisis activo.

## 3. Integración con infraestructura de red (US03)
| Entorno | Integración |
|---|---|
| Linux nftables | Aplicar `exportar("nft")` en el host/servidor DNS o gateway |
| Linux iptables | Resolver dominio (`dig +short`) y aplicar reglas OUTPUT/FORWARD |
| DNS/hosts | Bloqueo por `0.0.0.0` en resolver local (Pi-hole/Unbound) |
| pfSense/OPNsense | Alias URL + regla de firewall LAN/WAN |

**Diseño:** el API solo **simula y exporta** reglas; no ejecuta comandos privilegiados (principio de mínimo privilegio). En producción se aplicaría vía agente con permisos acotados y auditoría.

## 4. Pruebas
- CRUD de blocklist, regla de bloqueo, generación de alerta, ack, exportación en 4 formatos y simulación PERMITIR/BLOQUEAR.
- Endpoints probados con peticiones HTTP reales (11/11).
