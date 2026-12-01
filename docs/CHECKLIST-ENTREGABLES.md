# Checklist de la entrega final — Phishing Detector
> Fecha: 1 de diciembre de 2026 · Omar & John · Competencia 4 integrada

## Productos obligatorios

| # | Producto | Entregable | Ubicación | Estado |
|---|---|---|---|---|
| 1 | **Sistema funcional** | Dashboard, API, motor, autenticación, bloqueo y módulo de red operativos | `index.html`, `backend/`, `engine/`, `serve.py` | ✅ |
| 2 | **Dashboard** | Métricas, indicadores, historial, alertas, bloqueo y panel de red | `index.html`, `js/`, `css/` | ✅ |
| 3 | **Topología de red** | Diagrama con VLAN, IP, VPN y controles | `docs/topologia-red.md`, `docs/evidencias/topologia.png` | ✅ |
| 4 | **Seguridad en Redes** | 11 indicadores, reglas R1–R4, riesgos y medidas | `backend/network_security.py`, `docs/S13-seguridad-redes.md` | ✅ |
| 5 | **Pruebas** | Cinco casos documentados + suite de 43 pruebas + benchmark | `docs/PRUEBAS-FINALES.md`, `tests/` | ✅ |
| 6 | **Evidencias** | Capturas del dashboard, red, alertas, pruebas y diagramas | `docs/evidencias/` | ✅ |
| 7 | **Código fuente** | Repositorio completo y organizado | GitHub: `Omarbautista-dev/phishing-detector-dashboard` | ✅ |
| 8 | **Documentación** | Informe técnico final (15 pp.) y manual breve | `docs/INFORME-TECNICO-FINAL.pdf/.docx/.md`, `docs/MANUAL-EJECUCION.md` | ✅ |

## Estructura del informe

| Sección | Archivo / evidencia |
|---|---|
| Portada | Informe, página 1 |
| Introducción | Informe, sección 1 |
| Objetivo general | Informe, sección 2 |
| Arquitectura | Informe, sección 3 + `evidencias/arquitectura.png` |
| Topología de red | Informe, sección 4 + `evidencias/topologia.png` |
| Módulo de Seguridad en Redes | Informe, sección 5 + `S13-seguridad-redes.md` |
| Dashboard | Informe, sección 6 + capturas 01–03, 07 |
| Pruebas y resultados | Informe, sección 7 + `PRUEBAS-FINALES.md` |
| Conclusiones | Informe, sección 8 |
| Referencias y anexos | Informe, secciones 9 y anexos |

## Evidencias incluidas

1. `01-dashboard-inicial.png` — estado inicial y API conectada.
2. `02-analisis-critico.png` — análisis crítico con 4 indicadores.
3. `03-alertas.png` — alertas generadas y pendientes.
4. `04-seguridad-redes.png` — riesgo alto por TLS, certificado y Wi-Fi.
5. `05-red-https-valido.png` — HTTPS válido con dominio de phishing.
6. `06-dashboard-completo.png` — vista integral.
7. `07-modo-local.png` — respaldo sin API.
8. `arquitectura.png` — componentes y flujo.
9. `topologia.png` — segmentación, DMZ y VPN.
10. `pruebas-consola.png` — salida real de pruebas y benchmark.

## Verificación rápida antes de entregar

```bash
python3 -m unittest discover -s tests   # 43/43 OK
python3 tests/demo_5_urls.py            # 5 casos
python3 serve.py                        # http://localhost:8000
```

- [ ] Completar en la portada: matrículas, apellidos de John y nombre del docente.
- [ ] Revisar que el PDF abra correctamente (15 páginas).
- [ ] Confirmar que el repositorio esté público o compartido con el docente.
- [ ] Tener a mano el guion de demo de 3 minutos (`docs/guion-demo-3min.md`).

## Archivos para subir a la plataforma

| Archivo | Uso |
|---|---|
| `docs/INFORME-TECNICO-FINAL.pdf` | Informe principal |
| `docs/INFORME-TECNICO-FINAL.docx` | Versión editable |
| `docs/PRUEBAS-FINALES.md` | Detalle de las cinco pruebas |
| `docs/MANUAL-EJECUCION.md` | Manual breve |
| `docs/evidencias/` | Capturas y diagramas |
| Repositorio GitHub | Código fuente y despliegue |
