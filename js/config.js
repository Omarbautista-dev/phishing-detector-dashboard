// S09 — Configuración del dashboard.
// API_BASE: URL del backend S07. Se puede sobreescribir sin recompilar con:
//   localStorage.setItem("phishing_api_base", "https://mi-api.ejemplo.com")
// Si la API no responde, el dashboard usa el motor local (modo offline).
window.PHISHING_CONFIG = {
  API_BASE: localStorage.getItem("phishing_api_base") || "http://localhost:8000",
  TIMEOUT_MS: 2500,
};
