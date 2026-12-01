# Guion de demo — 3 minutos (2 personas)
> Proyecto: Phishing Detector · Omar & John
> Duración objetivo: **3:00** · Formato: exposición + demo en vivo
> Reparto: **Omar** (problema, demo del dashboard) · **John** (arquitectura, módulo de red, cierre)

## Antes de empezar (checklist)
1. `python3 serve.py` y abrir `http://localhost:8000` (debe decir **“API conectada”**).
2. Pestañas listas: dashboard, `docs/topologia-red.md` (diagrama) y una terminal.
3. Tener a mano estas URLs:
   - `http://192.168.0.1/banco-seguro-login@fake.com/verify` (crítica)
   - `https://banco-seguro-login.verify-account-update.com.mx/update` (HTTPS válido, pero phishing)
   - `http://10.0.0.5:8080/sat/login` (red crítica)
4. Si falla la API: seguir en **modo local** (mismas reglas) y decirlo con naturalidad.

---

## 0:00 – 0:25 · Apertura y problema — **Omar**
**En pantalla:** título del proyecto.

> “Buenos días. Somos Omar y John, y presentamos **Phishing Detector**.
> El phishing no siempre se ve sospechoso: un enlace puede tener candado HTTPS y aun así ser falso.
> Nuestro objetivo fue responder una pregunta: **¿cómo saber, en segundos, si una URL es riesgosa y qué hacer al respecto?**”

## 0:25 – 0:55 · Qué construimos — **John**
**En pantalla:** arquitectura del repo (`index.html`, `backend/`, `engine/`, `tests/`).

> “Construimos un sistema completo. Un **motor de 7 indicadores ponderados** que analiza la URL y calcula un score de 0 a 100, con tres niveles: segura, sospechosa y crítica.
> Una **API en Python** con autenticación, auditoría e historial cifrado; un **dashboard** que funciona con API o con un motor local de respaldo; y un **módulo de bloqueo** que convierte una detección en reglas para firewall.
> En pruebas: **97.1 % de exactitud, cero falsos positivos y 43 pruebas automatizadas** en verde.”

## 0:55 – 1:25 · Demo del dashboard — **Omar**
**En pantalla:** analizar la URL crítica.

> “Veamos. Ingreso esta URL: HTTP, una IP, un arroba que oculta el destino real y palabras como *login* y *verify*.
> El sistema la marca **crítica, 70 %**, y explica **qué indicador** se activó y **qué medida** tomar.
> Cada análisis genera una **alerta** y permite **bloquear el dominio**; desde la API se exportan reglas para **nftables, iptables, hosts o pfSense**.
> El historial queda registrado y se puede exportar a CSV o JSON.”

## 1:25 – 2:20 · Módulo de Seguridad en Redes — **John**
**En pantalla:** panel “Seguridad en Redes”; cambiar Wi-Fi a *Abierta* y TLS a *1.0*.

> “Aquí está el complemento de esta entrega: el **módulo de seguridad en redes**.
> Investigamos **DNS, HTTP y HTTPS**. La conclusión clave: **HTTPS cifra el canal, pero no demuestra que el sitio sea legítimo**. Por eso agregamos **11 indicadores de conexión**: HTTP sin cifrado, IP directa, puerto no estándar, HSTS, TLS obsoleto, certificado inválido, redirecciones, DNS inconsistente y el tipo de Wi-Fi.
> Con eso calculamos un score de red de 0 a 100 y aplicamos **cuatro reglas**:
> **R1**, HTTP con puerto no estándar → mínimo alto; **R2**, Wi-Fi abierta o WEP con HTTP → crítico; **R3**, HTTPS sin HSTS o con TLS viejo → mínimo medio; y **R4**, certificado o DNS inválido → mínimo alto.
> Miren: con Wi-Fi abierta y TLS 1.0, el mismo sitio sube a **crítico**.
> Y este caso es el más importante: esta URL tiene **HTTPS válido**, pero el dominio imita a un banco. La red está “limpia”, la detección de phishing la marca **sospechosa**. **Dos capas que se complementan.**”

## 2:20 – 2:45 · Topología y controles — **Omar**
**En pantalla:** `docs/topologia-red.md` (diagrama Mermaid).

> “El sistema vive en una red segmentada: **VLAN de usuarios, Wi-Fi corporativa, DMZ para la API y VPN con MFA**. Solo se publica **443** a través de un proxy; la API no queda expuesta.
> En Wi-Fi recomendamos **WPA3 o WPA2-Enterprise** y prohibimos WEP.
> Para el usuario: verificar el dominio, usar MFA, evitar redes abiertas y desconfiar de acortadores. Para la organización: DNS confiable, HSTS, TLS 1.2+ y monitoreo con alertas.”

## 2:45 – 3:00 · Cierre — **John**
**En pantalla:** demo en GitHub Pages y repo.

> “En resumen: un detector **explicable**, con métricas reproducibles y un módulo de red que evita la falsa confianza del candado.
> Todo está documentado y disponible en el repositorio y en la demo pública. Gracias.”

---

## Apéndice · Preguntas probables (fuera de los 3 minutos)
| Pregunta | Respuesta corta |
|---|---|
| ¿Usan inteligencia artificial? | No: son reglas ponderadas y explicables. La IA sería trabajo futuro. |
| ¿Por qué HTTPS no basta? | El certificado solo prueba identidad del dominio; un atacante puede obtener uno gratis. |
| ¿Qué pasa si no hay API? | El dashboard usa un motor local con los mismos pesos y umbrales. |
| ¿Cómo bloquean en la red real? | Se exportan reglas (nft/iptables/hosts/pfSense); la aplicación la hace un agente autorizado, no el API. |
| ¿Qué falsos negativos tienen? | Dos documentados: un acortador y un typosquatting sin guion; requieren reputación externa. |
| ¿Wi-Fi WEP sigue existiendo? | Sí, en equipos antiguos; por eso lo tratamos como red abierta. |

## Reparto rápido
- **Omar:** apertura, demo del dashboard, topología.
- **John:** arquitectura, módulo de red, cierre.
