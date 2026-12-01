# Índice de entregables — Phishing Detector
> Carpeta digital de las 8 evidencias + módulos complementarios. Actualizado: 01-dic-2026.

## Entrega final — 8 productos obligatorios

| # | Producto | Entregable | Ubicación |
|---|---|---|---|
| 1 | Sistema funcional | Dashboard, API, motor, autenticación, bloqueo y red | `../index.html`, `../backend/`, `../engine/`, `../serve.py` |
| 2 | Dashboard | Métricas, historial, alertas, bloqueo y panel de red | `../index.html`, `../js/`, `../css/` |
| 3 | Topología de red | Diagrama VLAN, IP, DMZ, VPN y controles | [topologia-red.md](topologia-red.md) · [topologia.png](evidencias/topologia.png) |
| 4 | Seguridad en Redes | 11 indicadores, reglas R1–R4 y medidas | [S13-seguridad-redes.md](S13-seguridad-redes.md) · `../backend/network_security.py` |
| 5 | Pruebas | 5 casos + suite 43/43 + benchmark | [PRUEBAS-FINALES.md](PRUEBAS-FINALES.md) · [E7](E7-reporte-pruebas.md) |
| 6 | Evidencias | Capturas, diagramas y salida de pruebas | [evidencias/](evidencias/README.md) |
| 7 | Código fuente | Repositorio completo y organizado | GitHub: `Omarbautista-dev/phishing-detector-dashboard` |
| 8 | Documentación | Informe técnico final (15 pp.) + manual breve | [INFORME-TECNICO-FINAL.pdf](INFORME-TECNICO-FINAL.pdf) · [MANUAL-EJECUCION.md](MANUAL-EJECUCION.md) |

Checklist de entrega y verificación previa: [CHECKLIST-ENTREGABLES.md](CHECKLIST-ENTREGABLES.md).

### Documento único para subir

[ENTREGA-FINAL-COMPLETA.pdf](ENTREGA-FINAL-COMPLETA.pdf) reúne en un solo archivo la ficha, el checklist, el informe técnico, el manual, las pruebas, las evidencias y la organización del código.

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
python3 serve.py                             # dashboard + API en http://localhost:8000
python3 backend/api.py --port 8000           # solo API
```

> Abre el dashboard en **http://localhost:8000** (no en GitHub Pages) para el modo conectado.
> En Pages (HTTPS) el navegador bloquea `http://localhost` y el dashboard usa el motor local.
