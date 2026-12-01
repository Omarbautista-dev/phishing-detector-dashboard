#!/usr/bin/env python3
"""Construye el PDF único de la entrega final.

Reúne en un solo documento:
- portada y ficha de entrega;
- checklist de los 8 productos;
- informe técnico final;
- manual de ejecución;
- pruebas finales;
- evidencias;
- organización del código fuente y enlaces.
"""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

MD = DOCS / "ENTREGA-FINAL-COMPLETA.md"
DOCX = DOCS / "ENTREGA-FINAL-COMPLETA.docx"
PDF = DOCS / "ENTREGA-FINAL-COMPLETA.pdf"


def leer(nombre: str) -> str:
    return (DOCS / nombre).read_text(encoding="utf-8")


def limpiar_emoji(texto: str) -> str:
    return (texto.replace("✅", "Sí")
                 .replace("⚠️", "Limitación")
                 .replace("⚠", "Limitación")
                 .replace("- [x] ", "- **Sí:** ")
                 .replace("- [ ] ", "- **Pendiente:** "))


def sin_primer_titulo(texto: str) -> str:
    lineas = texto.splitlines()
    for i, linea in enumerate(lineas):
        if linea.startswith("# "):
            return "\n".join(lineas[i + 1:]).lstrip()
    return texto


def construir_markdown() -> str:
    informe = leer("INFORME-TECNICO-FINAL.md")
    # El informe original ya trae anexos; aquí se sustituyen por los completos.
    informe = informe.split("\n# Anexos")[0].rstrip()

    manual = sin_primer_titulo(leer("MANUAL-EJECUCION.md")).strip()
    pruebas = sin_primer_titulo(leer("PRUEBAS-FINALES.md")).strip()
    checklist = sin_primer_titulo(leer("CHECKLIST-ENTREGABLES.md")).strip()

    intro = """# Contenido de la entrega

Este documento reúne, en un solo archivo, los **ocho productos obligatorios** de la entrega final del proyecto **Phishing Detector**. Incluye el informe técnico, el manual de ejecución, las cinco pruebas documentadas, las evidencias visuales, la organización del código fuente y el checklist de entrega.

## Ficha de la entrega

| Campo | Detalle |
|---|---|
| Proyecto | Phishing Detector — sistema de detección y análisis de phishing |
| Materia | Ciberseguridad |
| Integrantes | Omar de Jesús Bautista Ramírez · 23700126 · John Villar · 23700194 |
| Docente | José Flavio Guillén Vera |
| Fecha | 1 de diciembre de 2026 |
| Competencia | Competencia 4 — Seguridad en Redes |
| Repositorio | https://github.com/Omarbautista-dev/phishing-detector-dashboard |

## Los ocho productos

| # | Producto | Dónde se encuentra en este documento |
|---|---|---|
| 1 | Sistema funcional | Informe, secciones 3 y 6; manual de ejecución |
| 2 | Dashboard | Informe, sección 6; evidencias 1–7 |
| 3 | Topología de red | Informe, sección 4; evidencia de topología |
| 4 | Seguridad en Redes | Informe, sección 5; pruebas y evidencias 4–5 |
| 5 | Pruebas | Anexo B; cinco casos, suite 43/43 y benchmark |
| 6 | Evidencias | Anexo C; diez capturas y diagramas |
| 7 | Código fuente | Anexo D; estructura, archivos y repositorio |
| 8 | Documentación | Este documento; informe + manual |

## Resultados principales

- **43/43 pruebas automatizadas** en verde.
- **Accuracy 97.1 %**, precisión **100 %**, recall **93.1 %** y F1 **96.4 %** sobre 69 URLs.
- Motor lógico con p95 de **0.026 ms**; API con p95 de **41.3 ms**.
- Caso central de la Competencia 4: un sitio con **HTTPS válido** obtiene **0/100** en red, pero **26 %** de riesgo de phishing por su dominio y palabras clave.

## Cómo leer este documento

1. Esta primera parte presenta la ficha y el checklist de productos.
2. Después aparece el **informe técnico final** completo.
3. A continuación se incluyen el **manual de ejecución** y las **pruebas finales**.
4. Al final se encuentran las **evidencias**, la **organización del código** y el **checklist de entrega**.

> El sistema es académico y de laboratorio. No intercepta tráfico real ni aplica reglas de firewall: genera las reglas para que un administrador autorizado las revise y aplique.

# Checklist de los ocho productos

""" + checklist + """

<!-- pagebreak -->

# Informe técnico final

""" + informe + """

<!-- pagebreak -->

# Anexo A — Manual breve de ejecución

""" + manual + """

<!-- pagebreak -->

# Anexo B — Pruebas finales documentadas

""" + pruebas + """

<!-- pagebreak -->

# Anexo C — Evidencias

Las siguientes capturas corresponden al sistema real ejecutándose con `serve.py`, salvo la evidencia de modo local, tomada desde GitHub Pages.

![Evidencia 1. Dashboard inicial con la API conectada.](evidencias/01-dashboard-inicial.png)

![Evidencia 2. Análisis de una URL crítica: 70 %, cuatro indicadores y medidas recomendadas.](evidencias/02-analisis-critico.png)

![Evidencia 3. Alertas generadas por los análisis de la demostración.](evidencias/03-alertas.png)

![Evidencia 4. Panel de Seguridad en Redes con TLS 1.0, certificado inválido y Wi-Fi abierta: 65/100, reglas R3 y R4.](evidencias/04-seguridad-redes.png)

![Evidencia 5. HTTPS válido en un dominio de phishing: red 0/100 y URL sospechosa 26 %.](evidencias/05-red-https-valido.png)

![Evidencia 6. Vista integral del dashboard con métricas, historial, alertas y panel de red.](evidencias/06-dashboard-completo.png)

![Evidencia 7. Modo local en GitHub Pages, con el motor de respaldo en JavaScript.](evidencias/07-modo-local.png)

![Evidencia 8. Arquitectura general del sistema.](evidencias/arquitectura.png)

![Evidencia 9. Topología de red propuesta con VLAN, DMZ, VPN y controles.](evidencias/topologia.png)

![Evidencia 10. Salida real de la suite de pruebas, el benchmark y la demo de cinco URLs.](evidencias/pruebas-consola.png)

<!-- pagebreak -->

# Anexo D — Código fuente y organización

El código completo, ejecutable y versionado está en el repositorio público:

**https://github.com/Omarbautista-dev/phishing-detector-dashboard**

Release final: consultar la sección de releases del repositorio. El repositorio incluye el dashboard, la API, el motor lógico, el módulo de Seguridad en Redes, las pruebas, las evidencias y la documentación.

## Estructura del proyecto

```text
phishing-detector-dashboard/
├── index.html                  # Dashboard
├── serve.py                    # Dashboard + API en un solo puerto
├── requirements.txt            # bcrypt, cryptography, requests
├── css/                        # Estilos
├── js/                         # app.js, api.js, config.js, network.js
├── backend/                    # api.py, auth.py, blocking.py, network_security.py
├── engine/                     # phishing_rules.pl + motor.py
├── dataset/                    # corpus y extracción de características
├── tests/                      # suite, benchmark y demo de 5 URLs
├── docs/                       # informe, manual, pruebas y evidencias
└── .github/workflows/pages.yml # despliegue en GitHub Pages
```

## Archivos principales

| Componente | Archivos | Función |
|---|---|---|
| Dashboard | `index.html`, `css/`, `js/app.js` | Interfaz, métricas, historial, alertas y recomendaciones |
| Cliente HTTP | `js/api.js`, `js/config.js` | Consumo de la API con timeout y respaldo local |
| Panel de red | `js/network.js` | Evaluación de la conexión y hallazgos |
| API REST | `backend/api.py` | Endpoints de análisis, alertas, bloqueo e historial |
| Motor lógico | `engine/motor.py`, `engine/phishing_rules.pl` | Siete indicadores ponderados y score |
| Seguridad | `backend/auth.py` | bcrypt, RBAC, AES-256-GCM y auditoría |
| Bloqueo | `backend/blocking.py` | Lista de bloqueo, alertas y exportación de reglas |
| Redes | `backend/network_security.py` | Once indicadores, reglas R1–R4 y recomendaciones |
| Persistencia | SQLite en `data/` | Historial cifrado, auditoría, alertas y blocklist |
| Calidad | `tests/` | 43 pruebas, benchmark y demo de cinco URLs |

## Ejecución

```bash
git clone git@github.com:Omarbautista-dev/phishing-detector-dashboard.git
cd phishing-detector-dashboard
pip install -r requirements.txt
python3 serve.py
# abrir http://localhost:8000
```

Verificación:

```bash
python3 -m unittest discover -s tests   # 43/43 OK
python3 tests/benchmark.py              # métricas del corpus
python3 tests/demo_5_urls.py            # cinco casos de laboratorio
```

<!-- pagebreak -->

# Cierre de la entrega

La entrega reúne los ocho productos solicitados y demuestra el funcionamiento del sistema con pruebas reproducibles y evidencias verificables. El módulo de Seguridad en Redes cubre la Competencia 4 y deja explícita la conclusión principal: **HTTPS cifra el canal, pero no garantiza que el sitio sea legítimo**.

| Integrante | Matrícula |
|---|---|
| Omar de Jesús Bautista Ramírez | 23700126 |
| John Villar | 23700194 |

**Docente:** José Flavio Guillén Vera

Comitán de Domínguez, Chiapas · 1 de diciembre de 2026
"""

    return limpiar_emoji(intro).replace("\n\n\n", "\n\n")


def cargar_conversor():
    ruta = Path(__file__).with_name("md_a_docx.py")
    spec = importlib.util.spec_from_file_location("md_a_docx", ruta)
    modulo = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(modulo)
    return modulo


def main() -> None:
    MD.write_text(construir_markdown(), encoding="utf-8")
    print("Markdown generado:", MD)

    conversor = cargar_conversor()
    conversor.MD = MD
    conversor.DOCX = DOCX
    conversor.PIE_TEXTO = "Phishing Detector · Entrega final · "
    conversor.PORTADA.update({
        "titulo": "Entrega Final",
        "subtitulo": "Phishing Detector · Sistema de detección y análisis de phishing",
        "documento": "Informe técnico, manual, pruebas, evidencias y código · 8 productos",
    })
    conversor.render()

    subprocess.run(
        ["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(DOCS), str(DOCX)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print("PDF generado:", PDF)

    try:
        from pypdf import PdfReader
        print("Páginas:", len(PdfReader(str(PDF)).pages))
    except Exception as exc:  # pragma: no cover
        print("No se pudo contar páginas:", exc, file=sys.stderr)


if __name__ == "__main__":
    main()
