# Índice de entregables — Phishing Detector
> Carpeta digital de las 8 evidencias + módulos complementarios. Actualizado: 01-dic-2026.

## Evidencias oficiales
| # | Evidencia | Documento |
|---|---|---|
| E1 | Ficha del Problema | nota Obsidian S01 |
| E2 | Marco de Investigación | [E2-marco-investigacion.md](E2-marco-investigacion.md) (+ US01/US02/US03) |
| E3 | Dataset / Stream | [E3-dataset.md](E3-dataset.md) · `../dataset/` |
| E4 | Dashboard Maquetado | [E4-dashboard-maquetado.md](E4-dashboard-maquetado.md) |
| E5 | Módulo de Ciberseguridad | [E5-ciberseguridad.md](E5-ciberseguridad.md) |
| E6 | Script Lógico | [E6-script-logico.md](E6-script-logico.md) |
| E7 | Reporte de Pruebas | [E7-reporte-pruebas.md](E7-reporte-pruebas.md) · [benchmark_resultados.json](benchmark_resultados.json) |
| E8 | Hoja de Impacto y Cierre | [E8-hoja-impacto-cierre.md](E8-hoja-impacto-cierre.md) |

## Módulos complementarios
- [S07 — Integración Backend](S07-integracion-backend.md)
- [S09 — Dashboard Interactivo](S09-dashboard-interactivo.md)
- [S10 — Bloqueo / Redes](S10-bloqueo-redes.md)

## Cierre complementario — Seguridad en Redes
- [S13 — Seguridad en Redes](S13-seguridad-redes.md) (DNS/HTTP/HTTPS, TCP/IP, WEP/WPA/WPA2, reglas R1–R4 y prueba de 5 URLs)
- [Topología de red](topologia-red.md) (VLAN, direccionamiento IP y VPN)
- Código: `../backend/network_security.py` · UI: `../js/network.js`
- Pruebas: `../tests/test_network.py` · Demo: `../tests/demo_5_urls.py` · [resultados](pruebas_5_urls.json)

## Código
- Frontend: `../index.html`, `../css/`, `../js/`
- Backend/API: `../backend/api.py`, `../backend/auth.py`, `../backend/blocking.py`
- Motor lógico: `../engine/phishing_rules.pl`, `../engine/motor.py`
- Datos: `../dataset/dataset.csv`, `../dataset/dataset_normalizado.csv`
- Pruebas: `../tests/test_motor.py`, `test_api.py`, `test_blocking.py`, `benchmark.py`

## Ejecución
```bash
python3 dataset/extract_features.py          # E3
python3 backend/auth.py                      # E5
python3 backend/blocking.py                  # S10
python3 backend/network_security.py          # Seguridad en Redes
python3 -m unittest discover -s tests        # 43 pruebas
python3 tests/benchmark.py                   # E7 (regenera métricas)
python3 tests/demo_5_urls.py                 # Prueba final 5 URLs
python3 serve.py                             # dashboard :8080 + API :8000 (modo conectado)
python3 backend/api.py --port 8000           # solo API
```

> Abre el dashboard en **http://localhost:8080** para el modo conectado. En GitHub Pages (HTTPS) el
> navegador bloquea `http://localhost` y el dashboard usa el motor local (comportamiento esperado).
