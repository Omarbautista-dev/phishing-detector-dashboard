// Seguridad en Redes — evaluación de riesgo de conexión.
// Espejo del backend/network_security.py para modo local (sin API).
const NET_INDICADORES = {
  http_plano: { peso: 25, nombre: "HTTP sin cifrado",
    detalle: "El tráfico viaja en texto plano: credenciales y cookies pueden ser leídas o modificadas (MITM)." },
  ip_directa: { peso: 10, nombre: "IP directa en la URL",
    detalle: "Evita DNS y reputación de dominio; dificulta validar el destino real." },
  puerto_no_estandar: { peso: 10, nombre: "Puerto no estándar",
    detalle: "Puertos distintos de 80/443 pueden indicar servicios internos expuestos o proxies." },
  sin_hsts: { peso: 10, nombre: "Sin HSTS",
    detalle: "Sin Strict-Transport-Security el navegador puede degradar a HTTP y ser interceptado." },
  tls_obsoleto: { peso: 15, nombre: "TLS obsoleto (1.0/1.1)",
    detalle: "Versiones con vulnerabilidades conocidas (BEAST/POODLE); usar TLS 1.2+." },
  certificado_invalido: { peso: 20, nombre: "Certificado inválido",
    detalle: "Certificado vencido, autofirmado o de otro dominio: no garantiza identidad." },
  redirecciones_excesivas: { peso: 10, nombre: "Redirecciones excesivas",
    detalle: "Cadena de redirecciones que puede ocultar el destino final." },
  dns_inconsistente: { peso: 15, nombre: "DNS inconsistente",
    detalle: "La resolución no coincide con el dominio esperado (posible DNS spoofing)." },
  wifi_abierta: { peso: 30, nombre: "Wi-Fi abierta",
    detalle: "Red sin cifrado: cualquier cliente puede interceptar el tráfico (evil twin)." },
  wifi_wep: { peso: 30, nombre: "Wi-Fi WEP",
    detalle: "WEP está roto: la clave se recupera en minutos; equivale a red abierta." },
  wifi_wpa: { peso: 15, nombre: "Wi-Fi WPA (TKIP)",
    detalle: "WPA con TKIP es obsoleto y vulnerable; migrar a WPA2/WPA3." },
};
const NET_NIVELES = ["bajo", "medio", "alto", "critico"];

function netEvaluarLocal(url, ctx) {
  let u = url.trim();
  if (!/^[a-z]+:\/\//i.test(u)) u = "http://" + u;
  let p;
  try { p = new URL(u); } catch { p = null; }
  const host = p ? p.hostname.toLowerCase() : "";
  const scheme = p ? p.protocol.replace(":", "").toLowerCase() : "http";
  const port = p && p.port ? Number(p.port) : null;
  const hits = [];

  if (scheme !== "https") hits.push("http_plano");
  if (/^\d{1,3}(\.\d{1,3}){3}$/.test(host)) hits.push("ip_directa");
  if (port && ![80, 443].includes(port)) hits.push("puerto_no_estandar");
  if (scheme === "https" && !ctx.hsts) hits.push("sin_hsts");
  if (scheme === "https" && ["1.0", "1.1"].includes(ctx.tls)) hits.push("tls_obsoleto");
  if (scheme === "https" && !ctx.cert) hits.push("certificado_invalido");
  if (Number(ctx.redirects) >= 3) hits.push("redirecciones_excesivas");
  if (!ctx.dns) hits.push("dns_inconsistente");
  if (ctx.wifi === "abierta") hits.push("wifi_abierta");
  else if (ctx.wifi === "wep") hits.push("wifi_wep");
  else if (ctx.wifi === "wpa") hits.push("wifi_wpa");

  let score = Math.min(100, hits.reduce((a, h) => a + NET_INDICADORES[h].peso, 0));
  let nivel = score >= 75 ? "critico" : score >= 50 ? "alto" : score >= 25 ? "medio" : "bajo";
  const reglas = [];

  if (hits.includes("http_plano") && hits.includes("puerto_no_estandar")) {
    reglas.push("R1: HTTP plano + puerto no estándar ⇒ mínimo ALTO");
    if (NET_NIVELES.indexOf(nivel) < NET_NIVELES.indexOf("alto")) { nivel = "alto"; score = Math.max(score, 60); }
  }
  if (["wep", "abierta"].includes(ctx.wifi) && hits.includes("http_plano")) {
    reglas.push("R2: Wi-Fi insegura + HTTP plano ⇒ CRÍTICO");
    nivel = "critico"; score = Math.max(score, 85);
  }
  if (scheme === "https" && (hits.includes("tls_obsoleto") || hits.includes("sin_hsts"))) {
    reglas.push("R3: HTTPS sin HSTS o con TLS obsoleto ⇒ mínimo MEDIO");
    if (NET_NIVELES.indexOf(nivel) < NET_NIVELES.indexOf("medio")) { nivel = "medio"; score = Math.max(score, 30); }
  }
  if (hits.includes("certificado_invalido") || hits.includes("dns_inconsistente")) {
    reglas.push("R4: Certificado inválido o DNS inconsistente ⇒ mínimo ALTO");
    if (NET_NIVELES.indexOf(nivel) < NET_NIVELES.indexOf("alto")) { nivel = "alto"; score = Math.max(score, 55); }
  }

  return {
    url: u, host, indicadores: hits, score, nivel, reglas,
    detalle: hits.map((h) => ({ id: h, ...NET_INDICADORES[h] })),
    recomendaciones: netRecomendaciones(hits),
    aviso: "HTTPS cifra el canal, pero NO garantiza que el sitio sea legítimo.",
  };
}

function netRecomendaciones(hits) {
  const rec = [];
  if (hits.includes("http_plano")) rec.push("Usa siempre HTTPS y no introduzcas credenciales en HTTP.");
  if (hits.includes("sin_hsts")) rec.push("Exige HSTS en el servidor para impedir degradación a HTTP.");
  if (hits.includes("tls_obsoleto")) rec.push("Deshabilita TLS 1.0/1.1 y configura TLS 1.2+ con suites fuertes.");
  if (hits.includes("certificado_invalido")) rec.push("No continúes ante un certificado inválido; verifica el emisor.");
  if (hits.includes("puerto_no_estandar")) rec.push("Restringe puertos con firewall y publica solo 443.");
  if (hits.includes("redirecciones_excesivas")) rec.push("Revisa el destino final de las redirecciones antes de autenticarte.");
  if (hits.includes("dns_inconsistente")) rec.push("Usa DNS confiable (DoH/DoT) y verifica la resolución del dominio.");
  if (["wifi_abierta", "wifi_wep", "wifi_wpa"].some((h) => hits.includes(h))) {
    rec.push("Conéctate por WPA3/WPA2 y usa VPN en redes públicas o WEP/WPA.");
  }
  if (hits.includes("ip_directa")) rec.push("Prefiere el dominio oficial en lugar de direcciones IP.");
  if (!rec.length) rec.push("Conexión sin hallazgos de red; mantén verificación del dominio y del contenido.");
  return rec;
}

function netRender(r, origen) {
  const nivelEl = document.querySelector("#net-level");
  const scoreEl = document.querySelector("#net-score");
  const bar = document.querySelector("#net-bar-fill");
  const colores = { bajo: "#2f6b1e", medio: "#ba8651", alto: "#d9822b", critico: "#9d1b4c" };
  nivelEl.textContent = r.nivel.toUpperCase();
  nivelEl.style.background = colores[r.nivel];
  scoreEl.textContent = `${r.score}/100`;
  bar.style.width = `${r.score}%`;
  bar.style.background = colores[r.nivel];
  document.querySelector("#net-source").textContent = origen === "api" ? "API" : "local";

  const f = document.querySelector("#net-findings");
  f.innerHTML = r.detalle.length
    ? r.detalle.map((d) => `<div class="net-finding"><strong>${d.nombre}</strong> (+${d.peso})<br><span>${d.detalle || d.explicacion || ""}</span></div>`).join("")
    : "<div class='net-finding ok'><strong>Sin hallazgos de red</strong><br><span>La conexión no presenta riesgos de red detectables con el contexto indicado.</span></div>";

  document.querySelector("#net-rules").innerHTML = r.reglas.map((x) => `<div class="net-rule">${x}</div>`).join("");
  document.querySelector("#net-recs").innerHTML =
    `<div class="net-recs-title">Recomendaciones</div>` +
    r.recomendaciones.map((x) => `<div class="net-rec">• ${x}</div>`).join("") +
    `<div class="net-aviso">⚠ ${r.aviso}</div>`;
}

async function netEvaluar() {
  const url = (document.querySelector("#url-input").value.trim() || window.__lastUrl || "");
  if (!url) {
    alert("Ingresa o analiza una URL primero.");
    return;
  }
  const ctx = {
    wifi: document.querySelector("#net-wifi").value,
    tls: document.querySelector("#net-tls").value,
    cert: document.querySelector("#net-cert").checked,
    hsts: document.querySelector("#net-hsts").checked,
    dns: document.querySelector("#net-dns").checked,
    redirects: Number(document.querySelector("#net-redirects").value || 0),
  };
  let resultado = null;
  let origen = "local";
  try {
    if (window.PhishingAPI) {
      resultado = await window.PhishingAPI.redAnalizar({
        url, wifi: ctx.wifi, tls: ctx.tls,
        cert_valido: ctx.cert, hsts: ctx.hsts,
        dns_ok: ctx.dns, redirects: ctx.redirects,
      });
      origen = "api";
    }
  } catch {
    resultado = null;
  }
  if (!resultado) resultado = netEvaluarLocal(url, ctx);
  netRender(resultado, origen);
}

document.querySelector("#net-eval")?.addEventListener("click", netEvaluar);
