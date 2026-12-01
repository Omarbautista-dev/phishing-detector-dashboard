# E8 · Hoja de Impacto y Cierre (S12)
> S12 (23–27 Nov) · Integración de las 7 materias · Omar + John · Cierre (01-dic-2026)
> Demo: https://omarbautista-dev.github.io/phishing-detector-dashboard/ · Código: repo `phishing-detector-dashboard`

## 1. Resumen ejecutivo
**Phishing Detector** es un sistema de análisis de URLs que combina un motor de reglas ponderado (7 indicadores), una API REST con autenticación/RBAC y auditoría, un dashboard web y un módulo de bloqueo con alertas. El sistema clasifica cada URL en **segura / sospechosa / crítica**, explica las razones y permite exportar reportes y reglas de red.

**Resultado:** accuracy **97.1 %**, precisión **100 %** (0 falsos positivos), recall **93.1 %** y F1 **96.4 %** sobre 69 URLs etiquetadas; 29 pruebas automatizadas en verde; API con p99 &lt; 50 ms.

## 2. Consolidación de las 8 evidencias
| # | Evidencia | Semana | Entregable | Ubicación |
|---|---|---|---|---|
| E1 | Ficha del Problema | S01 | 7 indicadores + arquitectura | `docs/` / nota S01 |
| E2 | Marco de Investigación | S03 | patrones + APIs + pesos /23 | `docs/E2-marco-investigacion.md` |
| E3 | Dataset / Stream | S04 | 69 URLs + normalización | `dataset/` · `docs/E3-dataset.md` |
| E4 | Dashboard Maquetado | S08 | UI + Pages | `index.html` · `docs/E4-dashboard-maquetado.md` |
| E5 | Módulo Ciberseguridad | S05 | bcrypt + RBAC + AES + auditoría | `backend/auth.py` · `docs/E5-ciberseguridad.md` |
| E6 | Script Lógico | S06 | motor Prolog + espejo | `engine/` · `docs/E6-script-logico.md` |
| E7 | Reporte de Pruebas | S11 | benchmark + bitácora | `docs/E7-reporte-pruebas.md` |
| E8 | Hoja de Impacto y Cierre | S12 | este documento | `docs/E8-hoja-impacto-cierre.md` |

Extras: S07 (`docs/S07-integracion-backend.md`), S09 (`docs/S09-dashboard-interactivo.md`), S10 (`docs/S10-bloqueo-redes.md`).

## 3. Impacto técnico
| Dimensión | Antes (manual) | Con el sistema |
|---|---|---|
| Tiempo de análisis por URL | 1–3 min (revisión visual) | **0.026 ms motor / ~36 ms API** |
| Criterio | Subjetivo | 7 indicadores ponderados y explicables |
| Falsos positivos | N/D | **0/40** en corpus legítimo |
| Respuesta ante riesgo | Manual | Alerta + regla de bloqueo exportable (nft/iptables/hosts/pfSense) |
| Trazabilidad | Ninguna | Historial cifrado + auditoría (quién/qué/cuándo/resultado) |

**Impacto en mitigación:** el análisis objetivo y sub-100 ms permite filtrar enlaces antes del clic; el módulo de bloqueo convierte una detección en una regla aplicable en gateway/DNS, reduciendo la ventana de exposición.

## 4. Limitaciones y trabajo futuro
- **Reputación externa pendiente:** Safe Browsing/VirusTotal (E2) mejorarían acortadores y typosquatting/homógrafos (los 2 FN actuales).
- **Motor Prolog:** el servidor sin SWI-Prolog usa el espejo Python; el `.pl` es la especificación canónica y puede ejecutarse donde haya swipl.
- **Despliegue:** dashboard en GitHub Pages; API local (el navegador en HTTPS requiere API con TLS para modo conectado).
- **Autenticación de producción:** tokens opacos en memoria (demo); se recomienda JWT con rotación + HTTPS.

## 5. Demostración funcional (guion)
1. Abrir el dashboard (Pages) → estado "Modo local" sin API.
2. Analizar `https://google.com` → **segura 0 %**.
3. Analizar `http://192.168.0.1/banco-seguro-login@fake.com/verify` → **crítica 70 %**, 4 indicadores y medidas.
4. Levantar `python3 backend/api.py --port 8000` → recargar: "API conectada"; analizar de nuevo y ver alerta en el panel.
5. Pulsar **Bloquear dominio** y exportar reglas: `GET /api/blocklist/export?formato=nft` (o `hosts`/`iptables`/`pfsense`).
6. Exportar reporte CSV/JSON del historial.

## 6. Conclusión
Se completan las 12 semanas y las 8 evidencias del cronograma. El proyecto integra investigación, datos, lógica, ciberseguridad, backend, frontend, redes y pruebas en un producto demostrable, con métricas reproducibles (`tests/benchmark.py`) y trazabilidad completa.
