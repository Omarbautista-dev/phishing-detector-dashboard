# Módulo Seguridad en Redes — Documentación técnica
> Cierre complementario · Admón. de Redes / Ciberseguridad · Omar + John · 01-dic-2026
> Código: `backend/network_security.py` · UI: `js/network.js` + panel en el dashboard
> Pruebas: `tests/test_network.py` (14) · Demo: `tests/demo_5_urls.py`

## 1. DNS, HTTP y HTTPS: funcionamiento y debilidades

### 1.1 DNS
Resolución jerárquica: resolver local → root → TLD → autoritativo. Usa UDP/53 (TCP para respuestas grandes y transferencias de zona). **No cifrado por defecto**; DoH/DoT añaden cifrado.

| Debilidad | Efecto | Mitigación |
|---|---|---|
| DNS spoofing / cache poisoning | Respuesta falsa → IP del atacante | DNSSEC, resolutores confiables, DoH/DoT |
| DNS hijacking (router/DOM) | Cambio de resolución sin tocar el dominio | Controles de router, HSTS, monitoreo |
| Typosquatting / homógrafos | Dominio parecido al legítimo | Reputación, punycode, listas de bloqueo |
| Dominios recién registrados | Infraestructura efímera de phishing | WHOIS/edad del dominio, reputación |
| Sin DNSSEC | Sin autenticidad ni integridad del registro | Firmar zonas, validar cadena |

### 1.2 HTTP y HTTPS
- **HTTP (80):** texto plano, sin confidencialidad, integridad ni autenticación. Vulnerable a sniffing y MITM.
- **HTTPS (443):** HTTP sobre TLS. Aporta confidencialidad, integridad y autenticación del **servidor** mediante certificado. No autentica la intención del sitio ni la legitimidad de la empresa.
- **Debilidades frecuentes:** certificados gratuitos (Let's Encrypt) que permiten phishing con candado; certificados inválidos/autofirmados; TLS 1.0/1.1; ausencia de HSTS y downgrade a HTTP; contenido mixto; errores de validación en el cliente.

> **Clave:** el candado HTTPS solo indica que el canal está cifrado con un certificado válido para ese dominio. Un dominio de phishing puede tener HTTPS perfecto.

## 2. Vulnerabilidades TCP/IP y comunicaciones
- **ARP spoofing:** envenena la tabla ARP de la LAN → MITM local. Mitigación: DHCP snooping, ARP inspection, segmentación.
- **IP spoofing:** origen falsificado; limita con filtrado anti-spoofing (BCP38) y firewalls.
- **Secuestro de sesión TCP / SYN flood:** robo de sesión o agotamiento de recursos; mitigar con TLS, timeouts, rate limiting y SYN cookies.
- **ICMP redirect / rogue DHCP:** redirigen tráfico o configuran DNS malicioso; bloquear en switches.
- **Puertos expuestos:** servicios internos accesibles; minimizar superficie y filtrar por VLAN.

## 3. Riesgos inalámbricos WEP, WPA y WPA2
| Protocolo | Cifrado | Estado | Riesgo |
|---|---|---|---|
| **WEP** | RC4 + IV corto | Obsoleto | Clave recuperable en minutos; equivale a red abierta |
| **WPA** | TKIP | Obsoleto | Ataques a TKIP/Michael; diccionario offline |
| **WPA2** | AES-CCMP | Aceptable | KRACK (parcheado), handshake capturable para diccionario, WPS y evil twin |
| **WPA3** | SAE + PMF | Recomendado | Resistente a diccionario offline; requiere soporte |

Riesgos adicionales: **evil twin** (AP falso con mismo SSID), **cautive portal** fraudulento, WPS PIN, y redes abiertas donde cualquiera puede capturar tráfico.

## 4. Indicadores de riesgo incorporados
El módulo evalúa la **capa de red** y suma 0–100 puntos:

| Indicador | Peso | Detección |
|---|---:|:---|
| `http_plano` | 25 | esquema HTTP |
| `ip_directa` | 10 | host es IP |
| `puerto_no_estandar` | 10 | puerto ∉ {80, 443} |
| `sin_hsts` | 10 | HTTPS sin HSTS (simulado) |
| `tls_obsoleto` | 15 | TLS 1.0/1.1 (simulado) |
| `certificado_invalido` | 20 | certificado vencido/autofirmado (simulado) |
| `redirecciones_excesivas` | 10 | ≥ 3 redirecciones |
| `dns_inconsistente` | 15 | resolución no coincide (simulado) |
| `wifi_abierta` / `wifi_wep` | 30 | contexto Wi-Fi |
| `wifi_wpa` | 15 | WPA/TKIP |

**Niveles:** bajo <25 · medio 25–49 · alto 50–74 · crítico ≥75.

### Reglas explícitas (requisito: al menos dos)
- **R1** HTTP plano + puerto no estándar ⇒ mínimo **ALTO**.
- **R2** Wi-Fi WEP/abierta + HTTP plano ⇒ **CRÍTICO**.
- **R3** HTTPS con TLS obsoleto o sin HSTS ⇒ mínimo **MEDIO**.
- **R4** Certificado inválido o DNS inconsistente ⇒ mínimo **ALTO**.

## 5. Modo conectado (dashboard ↔ API)

El dashboard en GitHub Pages se abre por **HTTPS**, y el navegador bloquea las llamadas a `http://localhost`
(mixed content / Private Network Access). Por eso aparece **“Modo local (API sin conexión)”** aunque la API
esté levantada: el front cae correctamente al motor local.

Para usar el **modo conectado** hay que abrir el dashboard por HTTP local:

```bash
python3 serve.py            # un solo puerto: dashboard + API
# abrir http://localhost:8000  →  "API conectada"
```

`serve.py` sirve el dashboard en `/` y la API en `/api/*` desde el **mismo origen**, así que no hay
problemas de CORS ni de puertos cruzados.

Alternativas:
- `python3 backend/api.py --port 8000` y servir el front con `python3 -m http.server 8080` (dos puertos).
- Publicar la API con **HTTPS** (reverse proxy TLS) y configurar
  `localStorage.setItem("phishing_api_base", "https://api.ejemplo.com")`.
- La API ya responde al preflight con `Access-Control-Allow-Private-Network: true` para Chrome.

El modo local **no es un error**: el motor espejo usa los mismos pesos y umbrales, por lo que el análisis
sigue siendo válido sin backend.

---

## 6. Topología de red
Ver documento dedicado: [topologia-red.md](topologia-red.md) (VLAN, direccionamiento IP y VPN).

Resumen: usuarios cable (VLAN 10) y Wi-Fi (VLAN 20) → firewall/router → DMZ (VLAN 30) con la API → Internet; acceso remoto por VPN (VLAN 40) con MFA. El dashboard puede alojarse en DMZ o en Pages, consumiendo la API por 443.

## 7. Controles preventivos
**Usuarios:** verificar dominio (no solo el candado), no reutilizar contraseñas, MFA, actualizar navegador/SO, evitar Wi-Fi abiertas o usar VPN, desconfiar de URLs con IP/@/guiones y de acortadores, reportar correos sospechosos.
**Organizaciones:** segmentación VLAN y DMZ, firewall de salida, DNS confiable con DoH/DoT y DNSSEC, TLS 1.2+ y HSTS, certificados gestionados, WPA3/WPA2-Enterprise, monitoreo/alertas, bloqueo por reputación y capacitación anti-phishing.

## 8. Prueba final — 5 URLs de laboratorio
Ejecutada con `python3 tests/demo_5_urls.py` (resultados en `docs/pruebas_5_urls.json`):

| # | URL | Phishing (7 ind.) | Red (conexión) | Explicación |
|:-:|:----|:------------------|:---------------|:------------|
| 1 | `https://www.banco.com.mx` | segura 0 % | bajo 0/100 | HTTPS con TLS/certificado válidos. |
| 2 | `http://192.168.0.1/banco-seguro-login@fake.com/verify` | crítica 70 % | medio 35/100 | HTTP + IP + `@`; el phishing lo detecta por contenido/URL, la red por falta de cifrado. |
| 3 | `https://banco-seguro-login.verify-account-update.com.mx/update` | sospechosa 26 % | bajo 0/100 | **HTTPS válido no garantiza legitimidad**: la red está “limpia” y el dominio es de phishing. |
| 4 | `https://bit.ly/3xK9fQm` | segura 0 % | bajo 0/100 | Acortador: el destino real está oculto (límite conocido, requiere expansión/reputación). |
| 5 | `http://10.0.0.5:8080/sat/login` | sospechosa 48 % | crítico 85/100 | HTTP + puerto 8080 + IP + Wi-Fi abierta + certificado inválido (R1/R2). |

**Conclusión de la prueba:** los dos análisis son complementarios. El motor de phishing evalúa señales de la URL; el módulo de red evalúa cómo se transporta la conexión. Un sitio puede ser **HTTPS y aun así phishing** (caso 3), y una conexión puede ser **criptográficamente válida pero apuntar a un dominio engañoso**. El uso de HTTPS, por sí solo, **no garantiza** que un sitio sea legítimo.
