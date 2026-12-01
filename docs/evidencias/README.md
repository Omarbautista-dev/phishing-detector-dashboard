# Evidencias — Phishing Detector
> Capturas y diagramas generados el 1 de diciembre de 2026.
> Todas las capturas corresponden al sistema real ejecutándose con `serve.py` (excepto la de modo local).

## 1. Estado inicial del dashboard
![Dashboard inicial](01-dashboard-inicial.png)
API conectada, métricas en cero e historial vacío.

## 2. Análisis de una URL crítica
![Análisis crítico](02-analisis-critico.png)
URL con IP, arroba, HTTP y palabras clave: 70 %, cuatro indicadores y medidas recomendadas.

## 3. Alertas de seguridad
![Alertas](03-alertas.png)
Dos alertas generadas por los análisis (crítica y sospechosa), con contador de pendientes.

## 4. Seguridad en redes con riesgo alto
![Seguridad en redes](04-seguridad-redes.png)
TLS 1.0, certificado inválido y Wi-Fi abierta: 65/100, reglas R3 y R4.

## 5. HTTPS válido en un dominio de phishing
![HTTPS válido](05-red-https-valido.png)
Red 0/100 (sin hallazgos) y URL sospechosa: el cifrado no valida la legitimidad.

## 6. Vista integral del dashboard
![Dashboard completo](06-dashboard-completo.png)
Métricas, historial, alertas y panel de red en una sola vista.

## 7. Modo local (sin API)
![Modo local](07-modo-local.png)
Dashboard publicado en GitHub Pages usando el motor de respaldo.

## 8. Arquitectura
![Arquitectura](arquitectura.png)

## 9. Topología de red
![Topología](topologia.png)

## 10. Salida de pruebas
![Pruebas](pruebas-consola.png)
Suite de 43 pruebas, benchmark y demo de cinco URLs.

## Reproducción

```bash
python3 serve.py           # capturas 1–6 y 8–9
python3 -m unittest discover -s tests
python3 tests/benchmark.py
python3 tests/demo_5_urls.py
```

Las capturas se tomaron con un navegador Chromium en modo headless y una base de datos limpia; la base local (`data/`) no se versiona.
