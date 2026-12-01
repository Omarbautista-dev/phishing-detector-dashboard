# Dashboard Interactivo & Métricas (S09)
> S09 (02–06 Nov) · Front End / Ciberseguridad · John · Completo (01-dic-2026)
> Código: `js/app.js`, `js/api.js`, `js/config.js`, `index.html`, `css/styles.css`

## 1. Front-End vinculado al backend (US01)
- `js/config.js` define `API_BASE` (por defecto `http://localhost:8000`, sobreescribible con `localStorage.phishing_api_base`).
- `js/api.js` es el cliente HTTP: `salud()`, `analizar()`, `login()`, `alertas()`, `atenderAlerta()`, `bloquear()` con `AbortController` (timeout 2.5 s).
- `js/app.js` intenta `POST /api/analyze`; si la API no responde cae al **motor local espejo** (mismos pesos /23 y umbrales 25/56). El estado se muestra en `#api-status` ("API conectada" / "Modo local").
- Refresco de alertas cada 10 s y endpoint SSE `/api/alerts/stream` disponible.

## 2. Módulos de estadísticas (US02)
`#metrics-grid` con tarjetas **URLs analizadas / Seguras / Sospechosas / Críticas**, calculadas en vivo y barra proporcional `#metrics-bar`. Persisten con el historial.

## 3. Historial interactivo y reportes (US03)
- Historial en `localStorage` (`phishing_historial_v1`, máx. 200), con filtros por nivel, detalle al clic (gráfico, leyenda y medidas).
- Exportación de reportes **CSV** y **JSON** (`#export-csv`, `#export-json`) y borrado seguro del historial.
- Historial de servidor cifrado (E5) disponible vía `GET /api/historial` con token.

## 4. Verificación
- Sintaxis JS validada (`node --check`) y todos los IDs del DOM presentes.
- Modo local: casos 0 % / 70 % / 57 % idénticos al backend (pesos compartidos).
- Probado con API en `:8000` (modo conectado) y sin API (modo local).
