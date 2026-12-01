// S09 — Dashboard interactivo: API S07 con fallback local, métricas e historial.
const INDICATORS = [
  { id: "ip", key: "ip", label: "IP explícita", weight: 5,
    test: (u) => /https?:\/\/\d{1,3}(\.\d{1,3}){3}/i.test(u),
    fix: "No ingreses credenciales: navega al dominio oficial escribiéndolo a mano." },
  { id: "length", key: "larga", label: "Longitud > 75", weight: 2,
    test: (u) => u.length > 75,
    fix: "URL anormalmente larga: verifica el destino real antes de abrirla." },
  { id: "subdomains", key: "multisub", label: "+3 subdominios", weight: 2,
    test: (u) => { try { return new URL(u).hostname.split(".").length > 4; } catch { return (u.match(/\./g) || []).length > 4; } },
    fix: "Subdominios excesivos (típico engaño): revisa el dominio base." },
  { id: "keywords", key: "keywords", label: "Palabras clave", weight: 3,
    test: (u) => /(login|verify|secure|update|bank|free|bonus)/i.test(u),
    fix: "Palabra señuelo (login/verify): confirma por canal oficial." },
  { id: "https", key: "sin_https", label: "Sin HTTPS", weight: 3,
    test: (u) => !/^https:\/\//i.test(u),
    fix: "Sin HTTPS: no envíes datos sensibles en esta conexión." },
  { id: "at", key: "arroba", label: "Arroba (@)", weight: 5,
    test: (u) => u.includes("@"),
    fix: "Contiene @ (destino oculto): copia la URL y analiza el dominio real." },
  { id: "dash", key: "guion", label: "Guion en dominio", weight: 3,
    test: (u) => { try { return new URL(u).hostname.includes("-"); } catch { return false; } },
    fix: "Guion tipo banco-seguro.com (typosquatting): valida el dominio." },
];

// El backend usa claves distintas (larga, multisub, sin_https, arroba, guion).
const API_HIT_A_UI = {
  ip: "ip", larga: "length", multisub: "subdomains", keywords: "keywords",
  sin_https: "https", arroba: "at", guion: "dash",
};
const MAXIMO = 23;
const STORAGE_KEY = "phishing_historial_v1";
const MAX_ITEMS = 200;

const state = {
  items: cargarHistorial(),
  filter: "todos",
  apiOnline: false,
  token: sessionStorage.getItem("phishing_token") || null,
  actual: null,
};

const $ = (s) => document.querySelector(s);
const $$ = (s) => document.querySelectorAll(s);

// ---------------- Motor local (espejo de engine/motor.py) ----------------
function analizarLocal(url) {
  const hits = INDICATORS.filter((i) => { try { return i.test(url); } catch { return false; } });
  const suma = hits.reduce((a, i) => a + i.weight, 0);
  const score = Math.round((suma / MAXIMO) * 100);
  let nivel = score >= 56 ? "critica" : score >= 25 ? "sospechosa" : "segura";
  const alerta = hits.some((h) => h.id === "ip" || h.id === "at");
  if (nivel === "segura" && alerta) nivel = "sospechosa";
  return {
    url, nivel, score, suma,
    hits: hits.map((h) => h.id),
    razones: hits.map((h) => h.fix),
    origen: "local",
  };
}

function normalizarApi(r) {
  return {
    url: r.url,
    nivel: r.nivel,
    score: r.score,
    hits: (r.hits || []).map((h) => API_HIT_A_UI[h] || h),
    razones: r.razones || [],
    origen: "api",
  };
}

// ---------------- Historial persistente ----------------
function cargarHistorial() {
  try {
    const raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
    return Array.isArray(raw) ? raw : [];
  } catch {
    return [];
  }
}

function guardarHistorial() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state.items.slice(0, MAX_ITEMS)));
}

// ---------------- Render ----------------
function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

function renderMetricas() {
  const c = { segura: 0, sospechosa: 0, critica: 0 };
  state.items.forEach((i) => { c[i.nivel] = (c[i.nivel] || 0) + 1; });
  const vals = {
    "metric-total": state.items.length,
    "metric-segura": c.segura,
    "metric-sospechosa": c.sospechosa,
    "metric-critica": c.critica,
  };
  Object.entries(vals).forEach(([id, v]) => { const el = document.getElementById(id); if (el) el.textContent = v; });
  const total = state.items.length || 1;
  const bar = $("#metrics-bar");
  if (bar) {
    bar.style.background = `linear-gradient(90deg,
      #2f6b1e 0 ${(c.segura / total) * 100}%,
      #ba8651 ${(c.segura / total) * 100}% ${((c.segura + c.sospechosa) / total) * 100}%,
      #9d1b4c ${((c.segura + c.sospechosa) / total) * 100}% 100%)`;
  }
}

function render() {
  const list = $("#url-list");
  list.innerHTML = "";
  const visibles = state.items.filter((it) => state.filter === "todos" || it.nivel === state.filter);
  if (!visibles.length) {
    list.innerHTML = `<li class="empty">Sin URLs ${state.filter === "todos" ? "analizadas" : "en este filtro"}.</li>`;
  }
  visibles.forEach((it) => {
    const li = document.createElement("li");
    li.innerHTML = `<span class="url">${esc(it.url)}</span>
      <span class="badge ${it.nivel}">${it.nivel} ${it.score}%</span>`;
    li.title = `${it.hits.join(", ") || "sin indicadores"} · ${it.origen || ""} · ${new Date(it.ts || Date.now()).toLocaleString()}`;
    li.onclick = () => showDetail(it);
    list.appendChild(li);
  });
  renderMetricas();
}

function showDetail(it) {
  state.actual = it;
  window.__lastUrl = it.url;
  const btn = $("#block-current");
  if (btn) btn.hidden = it.nivel === "segura";
  const chart = $("#risk-chart");
  const color = it.nivel === "critica" ? "#9d1b4c" : it.nivel === "sospechosa" ? "#ba8651" : "#2f6b1e";
  chart.style.background = `conic-gradient(${color} 0 ${it.score}%, #e3e6be ${it.score}% 100%)`;
  $("#risk-score").textContent = `${it.nivel.toUpperCase()} — riesgo ${it.score}% (${it.hits.length}/7)`;
  $$(".legend-item").forEach((el) => el.classList.toggle("hit", it.hits.includes(el.dataset.ind)));
  const box = $("#measures-list");
  box.innerHTML = "";
  if (!it.hits.length) {
    box.innerHTML = `<div class="measure-row">Sin indicadores: URL aparentemente segura. Mantén verificación habitual.</div>`;
    return;
  }
  INDICATORS.filter((i) => it.hits.includes(i.id)).forEach((i) => {
    const d = document.createElement("div");
    d.className = "measure-row";
    d.textContent = `${i.label}: ${i.fix}`;
    box.appendChild(d);
  });
}

function estadoApi() {
  const el = $("#api-status");
  if (!el) return;
  el.classList.toggle("online", state.apiOnline);
  el.classList.toggle("offline", !state.apiOnline);
  if (state.apiOnline) {
    el.innerHTML = `<i class="fa-solid fa-circle-check"></i> API conectada`;
    el.title = window.PhishingAPI?.base?.() || "";
    return;
  }
  // Pista util: en GitHub Pages (HTTPS) el navegador bloquea http://localhost.
  const apiBase = window.PhishingAPI?.base?.() || "";
  const httpsPage = location.protocol === "https:";
  if (httpsPage && /^http:\/\/(localhost|127\.0\.0\.1)/.test(apiBase)) {
    el.innerHTML = `<i class="fa-solid fa-circle-exclamation"></i> Modo local — usa http://localhost:8000`;
    el.title =
      "Esta pagina es HTTPS y el navegador bloquea llamadas a http://localhost. " +
      "Ejecuta 'python3 serve.py' y abre http://localhost:8000 (dashboard + API en un solo puerto).";
  } else {
    el.innerHTML = `<i class="fa-solid fa-circle-exclamation"></i> Modo local (API sin conexión)`;
    el.title = `Inicia la API: python3 backend/api.py --port 8000 (${apiBase})`;
  }
}

// ---------------- Análisis ----------------
async function analizar(url) {
  if (state.apiOnline && window.PhishingAPI) {
    try {
      const r = await window.PhishingAPI.analizar(url, state.token);
      const out = normalizarApi(r);
      cargarAlertas(); // refleja la alerta recién creada sin esperar el polling
      return out;
    } catch {
      state.apiOnline = false;
      estadoApi();
    }
  }
  return analizarLocal(url);
}

$("#analyze-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  let url = $("#url-input").value.trim();
  if (!url) return;
  if (!/^https?:\/\//i.test(url)) url = "http://" + url;
  const it = await analizar(url);
  it.ts = Date.now();
  state.items.unshift(it);
  guardarHistorial();
  $("#url-input").value = "";
  render();
  showDetail(it);
});

// ---------------- Filtros ----------------
$$(".pill").forEach((p) =>
  p.addEventListener("click", () => {
    $$(".pill").forEach((x) => x.classList.remove("active"));
    p.classList.add("active");
    state.filter = p.dataset.filter;
    render();
  }));

// ---------------- Reportes ----------------
function descargar(nombre, contenido, tipo) {
  const blob = new Blob([contenido], { type: tipo });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = nombre;
  a.click();
  URL.revokeObjectURL(a.href);
}

$("#export-csv")?.addEventListener("click", () => {
  const rows = [["url", "nivel", "score", "indicadores", "origen", "fecha"]];
  state.items.forEach((i) => rows.push([
    `"${i.url.replace(/"/g, '""')}"`, i.nivel, i.score,
    `"${i.hits.join("|")}"`, i.origen || "local",
    new Date(i.ts || Date.now()).toISOString(),
  ]));
  descargar("reporte_phishing.csv", rows.map((r) => r.join(",")).join("\n"), "text/csv;charset=utf-8");
});

$("#export-json")?.addEventListener("click", () => {
  descargar("reporte_phishing.json", JSON.stringify(state.items, null, 2), "application/json");
});

$("#clear-history")?.addEventListener("click", () => {
  if (!confirm("¿Borrar el historial local de análisis?")) return;
  state.items = [];
  guardarHistorial();
  render();
  $("#risk-chart").style.background = "#e3e6be";
  $("#risk-score").textContent = "Sin análisis";
});

// ---------------- S10: bloqueo y alertas ----------------
function dominioDe(url) {
  try {
    return new URL(url).hostname;
  } catch {
    return url.replace(/^https?:\/\//, "").split("/")[0];
  }
}

function renderAlertas(lista) {
  const box = $("#alerts-list");
  const count = $("#alerts-count");
  if (!box) return;
  const pendientes = lista.filter((a) => !a.atendida);
  if (count) count.textContent = pendientes.length;
  if (!lista.length) {
    box.innerHTML = `<div class="measure-row">Sin alertas registradas.</div>`;
    return;
  }
  box.innerHTML = "";
  lista.slice(0, 20).forEach((a) => {
    const d = document.createElement("div");
    d.className = `alert-item ${a.nivel} ${a.atendida ? "atendida" : ""}`;
    d.innerHTML = `<span>${esc(a.mensaje)}</span>
      <span class="alert-meta">${new Date(a.ts * 1000).toLocaleTimeString()}</span>`;
    d.title = a.atendida ? "Atendida" : "Clic para marcar como atendida";
    d.onclick = async () => {
      if (a.atendida || !window.PhishingAPI) return;
      try {
        await window.PhishingAPI.atenderAlerta(a.id);
        a.atendida = true;
        renderAlertas(lista);
      } catch { /* sin conexión */ }
    };
    box.appendChild(d);
  });
}

async function cargarAlertas() {
  if (!state.apiOnline || !window.PhishingAPI) return;
  try {
    const r = await window.PhishingAPI.alertas();
    renderAlertas(r.alerts || []);
  } catch { /* se reintenta en el siguiente ciclo */ }
}

$("#block-current")?.addEventListener("click", async () => {
  if (!state.actual) return;
  const dom = dominioDe(state.actual.url);
  if (!window.PhishingAPI || !state.apiOnline) {
    alert(`API sin conexión. Regla sugerida para ${dom}:\n0.0.0.0 ${dom}`);
    return;
  }
  try {
    await window.PhishingAPI.bloquear(dom, `Bloqueo manual (${state.actual.nivel} ${state.actual.score}%)`);
    cargarAlertas();
    const btn = $("#block-current");
    btn.innerHTML = '<i class="fa-solid fa-check"></i> Dominio bloqueado';
    setTimeout(() => { btn.innerHTML = '<i class="fa-solid fa-ban"></i> Bloquear dominio'; }, 2000);
  } catch (e) {
    alert("No se pudo bloquear: " + e.message);
  }
});

// ---------------- Inicio ----------------
render();
if (state.items.length) showDetail(state.items[0]);
window.PhishingAPI?.salud().then((ok) => {
  state.apiOnline = ok;
  estadoApi();
  if (ok) {
    cargarAlertas();
    setInterval(cargarAlertas, 10000); // refresco de alertas (S10)
  }
});
