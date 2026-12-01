# Pruebas finales — Phishing Detector
> Entrega final · 1 de diciembre de 2026 · Omar & John
> Resultados crudos: `docs/pruebas_5_urls.json`, `docs/benchmark_resultados.json`
> Evidencia visual: `docs/evidencias/pruebas-consola.png`

## 1. Metodología

Se aplicaron tres niveles de verificación:

1. **Pruebas automatizadas** con `unittest` sobre motor, API, autenticación, bloqueo y red.
2. **Benchmark** sobre el corpus etiquetado de 69 URLs (40 legítimas, 29 phishing).
3. **Cinco casos funcionales de laboratorio** ejecutados con `tests/demo_5_urls.py`, contrastando la clasificación de phishing con la evaluación de seguridad en redes.

Comando de reproducción:

```bash
python3 -m unittest discover -s tests   # suite
python3 tests/benchmark.py              # métricas
python3 tests/demo_5_urls.py            # cinco casos
```

## 2. Caso 1 — Sitio legítimo con HTTPS correcto

| Campo | Detalle |
|---|---|
| URL | `https://www.banco.com.mx` |
| Objetivo | Verificar que un sitio legítimo no genere falsos positivos |
| Procedimiento | Analizar la URL en el dashboard conectado a la API |
| Resultado esperado | Nivel seguro, sin indicadores; red sin hallazgos |
| Resultado obtenido | **Segura 0 %**, 0 indicadores; **red bajo 0/100** |
| Evidencia | `docs/evidencias/01-dashboard-inicial.png` (entorno), `pruebas_5_urls.json` |
| Estado | ✅ Cumple |

## 3. Caso 2 — URL con IP, arroba y HTTP

| Campo | Detalle |
|---|---|
| URL | `http://192.168.0.1/banco-seguro-login@fake.com/verify` |
| Objetivo | Comprobar la detección de indicadores clásicos de phishing |
| Procedimiento | Analizar en el dashboard y revisar indicadores y medidas |
| Resultado esperado | Crítica, con IP explícita, arroba, HTTP y palabras clave |
| Resultado obtenido | **Crítica 70 %**; indicadores `ip`, `arroba`, `sin_https`, `keywords`; **red medio 35/100** |
| Evidencia | `docs/evidencias/02-analisis-critico.png`, `docs/evidencias/03-alertas.png` |
| Estado | ✅ Cumple |

**Observación:** la alerta se crea automáticamente y aparece en el panel sin recargar la página.

## 4. Caso 3 — HTTPS válido con dominio de phishing

| Campo | Detalle |
|---|---|
| URL | `https://banco-seguro-login.verify-account-update.com.mx/update` |
| Objetivo | Demostrar que HTTPS no garantiza legitimidad (Competencia 4) |
| Procedimiento | Evaluar la conexión con Wi-Fi WPA3, TLS 1.3, certificado válido, HSTS y DNS consistente |
| Resultado esperado | Red sin hallazgos y URL sospechosa por dominio y palabras clave |
| Resultado obtenido | **Red bajo 0/100**; **phishing sospechosa 26 %** |
| Evidencia | `docs/evidencias/05-red-https-valido.png` |
| Estado | ✅ Cumple (caso central de la conclusión) |

## 5. Caso 4 — Acortador de URL

| Campo | Detalle |
|---|---|
| URL | `https://bit.ly/3xK9fQm` |
| Objetivo | Verificar el comportamiento ante destinos ocultos |
| Procedimiento | Analizar la URL sin expandir el enlace |
| Resultado esperado | Falso negativo documentado: el motor no ve el destino final |
| Resultado obtenido | **Segura 0 %**; **red bajo 0/100** |
| Evidencia | `docs/pruebas_5_urls.json` |
| Estado | ⚠️ Limitación conocida (requiere reputación externa) |

## 6. Caso 5 — HTTP, puerto no estándar y Wi-Fi abierta

| Campo | Detalle |
|---|---|
| URL | `http://10.0.0.5:8080/sat/login` |
| Objetivo | Verificar las reglas R1 y R2 del módulo de red |
| Procedimiento | Evaluar con Wi-Fi abierta, TLS 1.0, certificado inválido y HTTP |
| Resultado esperado | Red crítica; URL sospechosa |
| Resultado obtenido | **Red crítico 85/100** (R1 y R2); **phishing sospechosa 48 %** |
| Evidencia | `docs/evidencias/04-seguridad-redes.png` |
| Estado | ✅ Cumple |

## 7. Suite automatizada

| Grupo | Pruebas | Estado |
|---|---:|---|
| Motor, API, autenticación y bloqueo | 29 | ✅ |
| Seguridad en Redes (indicadores y R1–R4) | 14 | ✅ |
| **Total** | **43** | ✅ **OK** |

Salida real:

```text
Ran 43 tests in 3.603s
OK
```

## 8. Benchmark del corpus

| Métrica | Valor |
|---|---:|
| URLs | 69 |
| TP / FP / TN / FN | 27 / 0 / 40 / 2 |
| Exactitud | 97.1 % |
| Precisión | 100 % |
| Exhaustividad | 93.1 % |
| F1 | 96.4 % |
| Motor p95 | 0.026 ms |
| API p95 | 41.3 ms |
| Throughput API | ~28 req/s |

## 9. Conclusión de las pruebas

Los cinco casos confirman el comportamiento esperado y hacen explícitos los límites. La combinación de análisis de URL y de conexión permite explicar por qué un sitio con HTTPS puede seguir siendo phishing. Los dos falsos negativos (acortador y typosquatting sin guion) quedan registrados como trabajo futuro y no como fallos ocultos.
