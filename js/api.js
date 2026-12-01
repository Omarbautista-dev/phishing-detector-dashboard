// S09 — Cliente HTTP del backend S07 con fallback local.
(function () {
  const cfg = window.PHISHING_CONFIG || { API_BASE: "http://localhost:8000", TIMEOUT_MS: 2500 };
  const base = () => (cfg.API_BASE || "").replace(/\/$/, "");

  async function request(path, opts = {}) {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), cfg.TIMEOUT_MS || 2500);
    try {
      const r = await fetch(base() + path, { ...opts, signal: ctrl.signal });
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return await r.json();
    } finally {
      clearTimeout(t);
    }
  }

  async function salud() {
    try {
      const h = await request("/api/health");
      return h.status === "ok";
    } catch {
      return false;
    }
  }

  async function analizar(url, token) {
    const headers = { "Content-Type": "application/json" };
    if (token) headers.Authorization = `Bearer ${token}`;
    const data = await request("/api/analyze", {
      method: "POST",
      headers,
      body: JSON.stringify({ url }),
    });
    return { ...data, origen: "api" };
  }

  async function login(usuario, password) {
    return request("/api/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ usuario, password }),
    });
  }

  async function alertas() {
    return request("/api/alerts");
  }

  async function atenderAlerta(id) {
    return request(`/api/alerts/${id}/ack`, { method: "POST" });
  }

    async function bloquear(dominio, motivo = "manual") {
    return request("/api/blocklist", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ dominio, motivo }),
    });
  }

  async function redAnalizar(payload) {
    return request("/api/network/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  }

  window.PhishingAPI = { salud, analizar, login, alertas, atenderAlerta, bloquear, redAnalizar, base };
})();
