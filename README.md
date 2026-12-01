🌐 Live Demo: https://omarbautista-dev.github.io/phishing-detector-dashboard/

# 🎣 Phishing Detector Dashboard

Dashboard web para detectar intentos de phishing con 7 heurísticas en frontend. Analiza una URL, calcula nivel de riesgo y recomienda medidas.

Stack: HTML + CSS + JS vanilla + API Python (biblioteca estándar). Sin build.

> Autores: Omar & John

---

## ✨ Funciones

- Analizar URL desde barra de búsqueda (`js/app.js:analyze()`)
- 7 indicadores:
  1. IP explícita `http://192.168...`
  2. Longitud > 75
  3. +3 subdominios
  4. Palabras clave: login, verify, secure, update, bank, free, bonus
  5. Sin HTTPS
  6. Arroba `@`
  7. Guion en dominio `banco-seguro.com`
- Score: `hits / 7 * 100`
  - `>=57%` → critica
  - `>=29%` → sospechosa
  - else → segura
- Historial de URLs analizadas con badge y filtro: Todos / Seguras / Sospechosas / Críticas
- Gráfico de riesgo (conic-gradient) + panel de Medidas Recomendadas
- Investigación en `docs/E2-marco-*.md`

## 🛠️ Stack

- `index.html` — layout dashboard
- `css/styles.css` + `css/variables.css` — estilos
- `js/app.js` — detector local provisional
- FontAwesome 6.4 CDN para iconos
- GitHub Pages + Actions para deploy (` .github/workflows/pages.yml`)

> Nota: el detector actual es provisional S08 maquetado. S06/S07 lo reemplaza por motor Prolog + API.

## ✅ Requisitos

- Python **3.9+** (para el dashboard con API)
- `pip install -r requirements.txt` (bcrypt y cryptography; `requests` solo para pruebas)
- Navegador moderno (Chrome / Edge / Firefox)
- No necesitas Node, npm, ni base de datos

## 🚀 Uso

### Opción 1: Demo online (si tienes Pages activo)

```text
https://omarbautista-dev.github.io/phishing-detector-dashboard/
```

Se despliega solo con push a `master` por `.github/workflows/pages.yml`.

> En Pages (HTTPS) el navegador bloquea `http://localhost`, así que el dashboard funciona en **modo local**
> (motor espejo en JavaScript). Para el **modo API** usa la Opción 2.

### Opción 2: Dashboard + API (recomendado)

```bash
git clone git@github.com:Omarbautista-dev/phishing-detector-dashboard.git
cd phishing-detector-dashboard
pip install -r requirements.txt
python3 serve.py
# abre http://localhost:8000  →  "API conectada"
```

`serve.py` levanta **todo en un solo puerto**:

- `http://localhost:8000/` → dashboard
- `http://localhost:8000/api/...` → API REST

En Windows usa `python serve.py`. Si el puerto 8000 está ocupado: `python3 serve.py --port 8001`.

### Opción 3: Solo el dashboard (modo local, sin API)

```bash
python3 -m http.server 8080
# abre http://localhost:8080
```

O abre `index.html` directamente. El análisis funciona con el motor local (mismas reglas), pero sin alertas,
bloqueo ni historial cifrado del servidor.

## 🧪 Prueba rápida

1. Ingresa: `http://login-banco-seguro-gratis.com.verify-update.com/login?user=1`
2. Debe marcar `critica` con varios indicadores.
3. Ingresa: `https://www.google.com`
4. Debe marcar `segura`.
5. Usa los filtros `Seguras / Sospechosas / Criticas` a la izquierda.
6. Clic en una URL del historial para ver detalle y medidas.

## 📁 Estructura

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
├── tests/                      # pruebas + benchmark + demo 5 URLs
├── docs/                       # evidencias y documentación
└── .github/workflows/pages.yml # Deploy a Pages
```

## 🔧 Cómo funciona

`js/app.js`:

```js
const score = Math.round((suma / 23) * 100); // pesos: IP 5, @ 5, HTTPS 3, keywords 3, guion 3, larga 2, subdominios 2
// >= 56 crítica · >= 25 sospechosa · resto segura
```

Cada indicador es un `{id, label, weight, test(url), fix}` con regex / `URL()`. No hay IA, son reglas ponderadas.
El backend (`engine/motor.py`) aplica exactamente los mismos pesos y umbrales.

Para agregar un indicador nuevo, agrega un objeto a `INDICATORS` y su `.legend-item` en `index.html`.

## 📚 Docs

Entrega final:

- `docs/ENTREGA-FINAL-COMPLETA.pdf` (documento único: informe + manual + pruebas + evidencias + código)
- `docs/INFORME-TECNICO-FINAL.pdf` · `docs/INFORME-TECNICO-FINAL.docx` · `docs/INFORME-TECNICO-FINAL.md`
- `docs/MANUAL-EJECUCION.md`
- `docs/PRUEBAS-FINALES.md`
- `docs/CHECKLIST-ENTREGABLES.md`
- `docs/evidencias/` (capturas, arquitectura, topología y salida de pruebas)
- `docs/ENTREGABLES.md` (índice de los 8 productos)

Documentación de investigación:

- `docs/E2-marco-investigacion.md`
- `docs/E2-marco-US01-patrones.md`
- `docs/E2-marco-US02-apis.md`
- `docs/E2-marco-US03-pesos.md`

## 🗺️ Roadmap

- [x] Conectar motor Prolog + API real (S06/S07)
- [x] Guardar historial en localStorage
- [x] Exportar reporte CSV/JSON
- [x] Tests de URLs (43 pruebas)
- [ ] Reputación externa (Safe Browsing / VirusTotal)

## 👨‍💻 Autores

Omar Bautista - Instituto Tecnológico de Comitán
