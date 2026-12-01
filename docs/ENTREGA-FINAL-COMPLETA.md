# Contenido de la entrega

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

> Fecha: 1 de diciembre de 2026 · Omar & John · Competencia 4 integrada

## Productos obligatorios

| # | Producto | Entregable | Ubicación | Estado |
|---|---|---|---|---|
| 1 | **Sistema funcional** | Dashboard, API, motor, autenticación, bloqueo y módulo de red operativos | `index.html`, `backend/`, `engine/`, `serve.py` | Sí |
| 2 | **Dashboard** | Métricas, indicadores, historial, alertas, bloqueo y panel de red | `index.html`, `js/`, `css/` | Sí |
| 3 | **Topología de red** | Diagrama con VLAN, IP, VPN y controles | `docs/topologia-red.md`, `docs/evidencias/topologia.png` | Sí |
| 4 | **Seguridad en Redes** | 11 indicadores, reglas R1–R4, riesgos y medidas | `backend/network_security.py`, `docs/S13-seguridad-redes.md` | Sí |
| 5 | **Pruebas** | Cinco casos documentados + suite de 43 pruebas + benchmark | `docs/PRUEBAS-FINALES.md`, `tests/` | Sí |
| 6 | **Evidencias** | Capturas del dashboard, red, alertas, pruebas y diagramas | `docs/evidencias/` | Sí |
| 7 | **Código fuente** | Repositorio completo y organizado | GitHub: `Omarbautista-dev/phishing-detector-dashboard` | Sí |
| 8 | **Documentación** | Informe técnico final (15 pp.) y manual breve | `docs/INFORME-TECNICO-FINAL.pdf/.docx/.md`, `docs/MANUAL-EJECUCION.md` | Sí |

## Estructura del informe

| Sección | Archivo / evidencia |
|---|---|
| Portada | Informe, página 1 |
| Introducción | Informe, sección 1 |
| Objetivo general | Informe, sección 2 |
| Arquitectura | Informe, sección 3 + `evidencias/arquitectura.png` |
| Topología de red | Informe, sección 4 + `evidencias/topologia.png` |
| Módulo de Seguridad en Redes | Informe, sección 5 + `S13-seguridad-redes.md` |
| Dashboard | Informe, sección 6 + capturas 01–03, 07 |
| Pruebas y resultados | Informe, sección 7 + `PRUEBAS-FINALES.md` |
| Conclusiones | Informe, sección 8 |
| Referencias y anexos | Informe, secciones 9 y anexos |

## Evidencias incluidas

1. `01-dashboard-inicial.png` — estado inicial y API conectada.
2. `02-analisis-critico.png` — análisis crítico con 4 indicadores.
3. `03-alertas.png` — alertas generadas y pendientes.
4. `04-seguridad-redes.png` — riesgo alto por TLS, certificado y Wi-Fi.
5. `05-red-https-valido.png` — HTTPS válido con dominio de phishing.
6. `06-dashboard-completo.png` — vista integral.
7. `07-modo-local.png` — respaldo sin API.
8. `arquitectura.png` — componentes y flujo.
9. `topologia.png` — segmentación, DMZ y VPN.
10. `pruebas-consola.png` — salida real de pruebas y benchmark.

## Verificación rápida antes de entregar

```bash
python3 -m unittest discover -s tests   # 43/43 OK
python3 tests/demo_5_urls.py            # 5 casos
python3 serve.py                        # http://localhost:8000
```

- **Sí:** Portada completa: integrantes, matrículas y docente.
- **Pendiente:** Revisar que el PDF abra correctamente (15 páginas).
- **Pendiente:** Confirmar que el repositorio esté público o compartido con el docente.
- **Pendiente:** Tener a mano el guion de demo de 3 minutos (`docs/guion-demo-3min.md`).

## Archivos para subir a la plataforma

| Archivo | Uso |
|---|---|
| `docs/INFORME-TECNICO-FINAL.pdf` | Informe principal |
| `docs/INFORME-TECNICO-FINAL.docx` | Versión editable |
| `docs/PRUEBAS-FINALES.md` | Detalle de las cinco pruebas |
| `docs/MANUAL-EJECUCION.md` | Manual breve |
| `docs/evidencias/` | Capturas y diagramas |
| Repositorio GitHub | Código fuente y despliegue |

<!-- pagebreak -->

# Informe técnico final

# Resumen

El presente informe documenta el cierre del proyecto **Phishing Detector**, un sistema que analiza URLs sospechosas, calcula un nivel de riesgo explicable y complementa el resultado con una evaluación de la seguridad de la conexión. El sistema integra un motor de siete indicadores ponderados, una API REST en Python con autenticación y auditoría, un dashboard web con historial, métricas y alertas, y un módulo de bloqueo que exporta reglas para distintos entornos de red. Como cierre del semestre se incorpora la **Competencia 4**, materializada en el módulo de Seguridad en Redes: once indicadores de conexión, cuatro reglas de decisión y una topología de referencia con segmentación, VPN y controles.

La evaluación sobre un corpus de 69 URLs etiquetadas obtuvo una exactitud de 97.1 %, precisión de 100 % (cero falsos positivos), exhaustividad de 93.1 % y F1 de 96.4 %. La suite automatizada suma 43 pruebas en verde y la latencia del motor se mantiene por debajo de 0.03 ms en el percentil 95. La conclusión central del módulo de red es que **HTTPS cifra el canal, pero no garantiza que el sitio sea legítimo**; por ello el sistema combina la evidencia de la URL con la evidencia de la conexión.

# 1. Introducción

El phishing es una de las amenazas con mayor impacto para usuarios y organizaciones porque explota el factor humano en lugar de una vulnerabilidad técnica concreta. Un atacante puede registrar un dominio parecido al legítimo, obtener un certificado válido y construir un sitio visualmente idéntico al original. En ese escenario, el candado del navegador ya no es una señal suficiente de confianza: indica que el canal está cifrado, pero no que la empresa detrás del sitio sea real.

El proyecto parte de una pregunta práctica: **¿cómo determinar en segundos si una URL es riesgosa, explicar por qué y sugerir una acción concreta?** Para responderla se construyó un sistema con cuatro capas: un motor lógico de reglas ponderadas, una API que expone el análisis y la persistencia, un dashboard que presenta los resultados y un módulo de red que evalúa las condiciones de la conexión. El sistema se desarrolló con tecnologías disponibles en el entorno académico, sin depender de servicios pagos ni de infraestructura especializada.

El alcance del proyecto es académico y de laboratorio. El análisis se realiza sobre URLs y contextos simulados; no se interceptan comunicaciones reales ni se ejecutan comandos privilegiados sobre la red. Las reglas de bloqueo se generan y se exportan, pero su aplicación queda bajo responsabilidad de un administrador autorizado. Esta delimitación es deliberada: permite demostrar el funcionamiento y, al mismo tiempo, respeta los principios de mínimo privilegio y de uso ético de las herramientas de seguridad.

La entrega final integra la **Competencia 4**, orientada a evaluar riesgos de seguridad en redes y proponer controles. Esa competencia se concreta en el módulo `network_security.py`, en el panel “Seguridad en Redes” del dashboard, en la topología de red documentada y en la prueba de cinco URLs de laboratorio que contrasta la evaluación de phishing con la evaluación de la conexión.

# 2. Objetivo general

Diseñar, implementar y documentar un sistema funcional de detección y análisis de phishing que permita clasificar URLs, explicar los indicadores de riesgo, evaluar la seguridad de la conexión y proponer medidas de protección, demostrando su funcionamiento mediante un dashboard, pruebas reproducibles y documentación técnica.

## 2.1 Objetivos específicos

1. Construir un motor de reglas ponderadas que clasifique una URL como segura, sospechosa o crítica y que explique cada indicador detectado.
2. Desarrollar una API REST que exponga el análisis, el historial, las alertas y la lista de bloqueo, con autenticación por roles y auditoría.
3. Implementar un dashboard que muestre métricas, indicadores, historial, alertas y recomendaciones, con funcionamiento conectado a la API y con respaldo local.
4. Incorporar un módulo de seguridad en redes que evalúe HTTP/HTTPS, TLS, certificados, DNS, redirecciones y tipo de Wi-Fi.
5. Diseñar una topología de red con segmentación por VLAN, direccionamiento, VPN y controles aplicables.
6. Documentar al menos cinco pruebas con resultados esperados y obtenidos, además de la suite automatizada y el benchmark de rendimiento.
7. Publicar el código fuente, las evidencias y el manual de ejecución en un repositorio accesible.

# 3. Arquitectura del sistema

El sistema se organiza en un frontend estático y un backend de servicios, comunicados por HTTP/JSON. Esta separación permite que el dashboard funcione publicado en GitHub Pages y que la API se ejecute en un equipo local o en la DMZ de una red institucional.

## 3.1 Componentes

| Componente | Archivo principal | Función |
|---|---|---|
| Dashboard | `index.html`, `css/`, `js/app.js` | Presenta el análisis, métricas, historial y recomendaciones |
| Cliente HTTP | `js/api.js`, `js/config.js` | Consume la API con timeout y fallback local |
| Panel de red | `js/network.js` | Evalúa el riesgo de la conexión y muestra hallazgos |
| API REST | `backend/api.py` | Expone `/api/analyze`, alertas, bloqueo e historial |
| Motor lógico | `engine/motor.py`, `engine/phishing_rules.pl` | Aplica los siete indicadores y calcula el score |
| Seguridad | `backend/auth.py` | bcrypt, RBAC, cifrado AES-256-GCM y auditoría |
| Bloqueo | `backend/blocking.py` | Lista de bloqueo, alertas y exportación de reglas |
| Redes | `backend/network_security.py` | Indicadores de conexión, reglas R1–R4 y recomendaciones |
| Persistencia | SQLite (`data/`) | Historial cifrado, auditoría, alertas y blocklist |
| Calidad | `tests/` | 43 pruebas, benchmark y demo de cinco URLs |

![Figura 1. Arquitectura general: frontend, API, motor, persistencia y respaldo local.](evidencias/arquitectura.png)

## 3.2 Tecnologías

| Capa | Tecnología | Motivo de selección |
|---|---|---|
| Frontend | HTML5, CSS3, JavaScript vanilla | Sin build, portable y fácil de publicar en Pages |
| API | Python 3 y `http.server` | Disponible en el entorno, sin dependencias de framework |
| Motor | Reglas ponderadas (espejo de Prolog) | Explicable, reproducible y sin entrenamiento |
| Seguridad | `bcrypt`, `cryptography` (AES-GCM) | Estándares reconocidos para credenciales y cifrado |
| Datos | SQLite | Persistencia local sin servidor de base de datos |
| Pruebas | `unittest`, `requests` | Suite estándar y verificación HTTP real |
| Despliegue | GitHub Pages + Actions | Publicación automática del dashboard |

## 3.3 Flujo de funcionamiento

1. El usuario ingresa una URL en el dashboard.
2. El cliente envía `POST /api/analyze` a la API; si no hay respuesta en 2.5 segundos, usa el motor local.
3. La API normaliza la URL, ejecuta el motor de siete indicadores y calcula el score sobre 23 puntos.
4. El resultado se clasifica en segura (menos de 25), sospechosa (25 a 55) o crítica (56 o más).
5. Si el nivel es sospechoso o crítico, se registra una alerta; si además la reputación es maliciosa o el score es muy alto, se agrega el dominio a la lista de bloqueo.
6. El dashboard actualiza métricas, historial, alertas y recomendaciones, y permite exportar el reporte o las reglas de red.

## 3.4 Decisiones de diseño y seguridad

- **Degradación elegante:** el dashboard conserva su utilidad sin API mediante un espejo en JavaScript con los mismos pesos y umbrales. Esto evita que una caída del backend bloquee la demostración.
- **Mínimo privilegio:** la API simula y exporta reglas de firewall, pero no ejecuta comandos privilegiados. La aplicación real corresponde a un agente autorizado.
- **Defensa en profundidad:** el análisis de la URL y el análisis de la conexión son independientes y complementarios; un sitio puede tener HTTPS válido y seguir siendo phishing.
- **Trazabilidad:** las acciones relevantes se registran en una bitácora y el historial se almacena cifrado con AES-256-GCM.

# 4. Topología de red

La topología propuesta ubica el sistema en una red segmentada. El objetivo es que la API no quede expuesta directamente a Internet y que el tráfico de usuarios, invitados, servicios y administración remota quede aislado.

![Figura 2. Topología propuesta: VLAN de usuarios, Wi-Fi, DMZ y VPN, con firewall perimetral.](evidencias/topologia.png)

## 4.1 Segmentación y direccionamiento

| Segmento | VLAN | Red | Gateway | Elementos |
|---|---:|---|---|---|
| Usuarios cable | 10 | 192.168.10.0/24 | 192.168.10.1 | PC analista .20, PC usuario .21 |
| Wi-Fi corporativa | 20 | 192.168.20.0/24 | 192.168.20.1 | AP .2, clientes DHCP .50–.200 |
| DMZ de servicios | 30 | 192.168.30.0/24 | 192.168.30.1 | Reverse proxy .5, API .10, DNS .53 |
| VPN remota | 40 | 192.168.40.0/24 | 192.168.40.1 | Clientes VPN .100–.150 |
| WAN | — | Asignada por el ISP | — | Interfaz exterior del firewall |

La DMZ concentra el proxy TLS y la API. El proxy termina la conexión segura y reenvía el tráfico a la API por la red interna; el puerto 8000 no se publica al exterior. El DNS interno utiliza DoH/DoT hacia resolutores confiables y el servicio NTP mantiene la consistencia de horarios para los registros.

## 4.2 Controles aplicables

| Control | Implementación | Riesgo que mitiga |
|---|---|---|
| Firewall perimetral | NAT, ACL e IDS/IPS | Acceso no autorizado y tráfico malicioso |
| Publicación mínima | Solo TCP 443 al reverse proxy | Exposición directa de la API |
| Aislamiento de VLAN | Reglas entre VLAN 10, 20, 30 y 40 | Movimiento lateral |
| Aislamiento Wi-Fi | Client isolation y VLAN separada | Ataques entre clientes inalámbricos |
| VPN con MFA | Gateway en VLAN 40 | Robo de credenciales y acceso remoto |
| DNS confiable | DoH/DoT y validación | Spoofing y manipulación de resoluciones |
| Registro y alertas | Bitácora y alertas del sistema | Falta de trazabilidad |

## 4.3 Acceso remoto y Wi-Fi

El acceso remoto se realiza por VPN con autenticación multifactor y túneles cifrados. El tráfico hacia la DMZ no utiliza split tunneling, de modo que las sesiones de administración quedan bajo las políticas del gateway. En la red inalámbrica se recomienda WPA3 o WPA2-Enterprise con RADIUS; WEP y WPA con TKIP se consideran obsoletos y se tratan como redes inseguras. También se desactiva WPS y se monitorea la aparición de puntos de acceso no autorizados, práctica conocida como *evil twin*.

# 5. Módulo de Seguridad en Redes

El módulo evalúa la capa de red y transporte de una URL. No sustituye al motor de phishing: lo complementa con evidencia sobre cómo se transporta la conexión y con qué garantías.

## 5.1 Vulnerabilidades analizadas

| Capa | Debilidad | Efecto | Mitigación |
|---|---|---|---|
| DNS | Spoofing o envenenamiento de caché | Resolución hacia una IP falsa | DNSSEC, DoH/DoT, resolutores confiables |
| DNS | Dominios recién registrados | Infraestructura efímera de phishing | Reputación y edad del dominio |
| HTTP | Tráfico en texto plano | Lectura o modificación de credenciales | HTTPS obligatorio |
| HTTPS | Certificado válido en dominio falso | Falsa sensación de seguridad | Verificar dominio y reputación |
| TLS | Versiones 1.0 y 1.1 | Vulnerabilidades conocidas | TLS 1.2 o superior |
| HTTPS | Ausencia de HSTS | Degradación a HTTP | Cabecera Strict-Transport-Security |
| TCP/IP | ARP o IP spoofing | Intercepción local o suplantación | Segmentación y filtrado |
| Wi-Fi | WEP, WPA/TKIP o red abierta | Intercepción del tráfico | WPA3 o WPA2-Enterprise, VPN |

## 5.2 Indicadores de riesgo de conexión

El módulo suma un máximo de 100 puntos a partir de once indicadores. Los niveles resultantes son bajo (menos de 25), medio (25 a 49), alto (50 a 74) y crítico (75 o más).

| Indicador | Peso | Detección |
|---|---:|---|
| HTTP sin cifrado | 25 | Esquema `http://` |
| IP directa | 10 | El host es una dirección IP |
| Puerto no estándar | 10 | Puerto distinto de 80 y 443 |
| Sin HSTS | 10 | HTTPS sin cabecera HSTS |
| TLS obsoleto | 15 | TLS 1.0 o 1.1 |
| Certificado inválido | 20 | Vencido, autofirmado o de otro dominio |
| Redirecciones excesivas | 10 | Tres o más redirecciones |
| DNS inconsistente | 15 | Resolución que no coincide |
| Wi-Fi abierta | 30 | Red sin cifrado |
| Wi-Fi WEP | 30 | Cifrado roto |
| Wi-Fi WPA/TKIP | 15 | Protocolo obsoleto |

![Figura 3. Panel de Seguridad en Redes con un contexto de riesgo alto: TLS 1.0, certificado inválido y Wi-Fi abierta.](evidencias/04-seguridad-redes.png)

## 5.3 Reglas de decisión y alertas

Además de la suma ponderada, el módulo aplica cuatro reglas que elevan el nivel mínimo cuando se combinan condiciones peligrosas:

| Regla | Condición | Efecto |
|---|---|---|
| R1 | HTTP plano y puerto no estándar | Nivel mínimo alto |
| R2 | Wi-Fi WEP o abierta y HTTP plano | Nivel crítico |
| R3 | HTTPS sin HSTS o con TLS obsoleto | Nivel mínimo medio |
| R4 | Certificado inválido o DNS inconsistente | Nivel mínimo alto |

Cuando el resultado es alto o crítico, el dashboard muestra los indicadores activados, la regla aplicada y una lista de recomendaciones. Las alertas del sistema de phishing y las del módulo de red se presentan por separado para evitar confundir el riesgo del contenido con el riesgo de la conexión.

## 5.4 Medidas de protección

Para los usuarios se recomienda verificar el dominio antes de autenticarse, no confiar únicamente en el candado, utilizar autenticación multifactor, evitar redes abiertas o usar VPN, desconfiar de acortadores y reportar mensajes sospechosos. Para las organizaciones se recomienda segmentar la red, publicar solo servicios necesarios, aplicar TLS 1.2 o superior con HSTS, gestionar certificados, usar WPA3 o WPA2-Enterprise, mantener DNS confiable y monitorear alertas.

## 5.5 Resultado clave: HTTPS no garantiza legitimidad

La prueba más importante del módulo utiliza una URL con HTTPS válido, TLS 1.3, certificado correcto y HSTS: la evaluación de red devuelve **bajo, 0/100**. Sin embargo, el dominio imita a una entidad bancaria y el motor de phishing la clasifica como **sospechosa, 26 %**. Este contraste demuestra que las dos capas miden cosas distintas y que la ausencia de hallazgos de red no equivale a un sitio confiable.

![Figura 4. El mismo dominio de phishing con conexión limpia: 0/100 en red y sospechosa en el análisis de URL.](evidencias/05-red-https-valido.png)

# 6. Dashboard

El dashboard es la interfaz de operación del sistema. Presenta el estado del análisis, las métricas acumuladas, el historial y las alertas, y permite ejecutar acciones sobre los resultados.

## 6.1 Funciones

- Analizar una URL y mostrar nivel, score, indicadores y recomendaciones.
- Acumular métricas de URLs analizadas, seguras, sospechosas y críticas.
- Mantener un historial persistente con filtros por nivel y detalle al hacer clic.
- Exportar el historial a CSV y JSON.
- Mostrar alertas de seguridad y permitir marcarlas como atendidas.
- Bloquear un dominio y exportar reglas para nftables, iptables, hosts o pfSense.
- Evaluar la seguridad de la conexión con contexto configurable.

![Figura 5. Dashboard en estado inicial, conectado a la API, con métricas e historial vacíos.](evidencias/01-dashboard-inicial.png)

## 6.2 Indicadores y métricas

El motor de phishing utiliza siete indicadores: IP explícita, longitud mayor a 75 caracteres, más de tres subdominios, palabras clave, ausencia de HTTPS, arroba y guion en el dominio. Los pesos suman 23 puntos y el score se expresa en porcentaje. La interfaz muestra el gráfico de riesgo, la leyenda de indicadores y las medidas recomendadas para cada hallazgo.

![Figura 6. Análisis de una URL crítica: 70 %, cuatro indicadores y medidas recomendadas.](evidencias/02-analisis-critico.png)

## 6.3 Modos de operación

El dashboard funciona en dos modos. En **modo conectado**, consume la API y habilita alertas, bloqueo, historial cifrado y auditoría. En **modo local**, si la API no responde o la página se sirve por HTTPS con la API en `http://localhost`, utiliza un espejo en JavaScript con los mismos pesos y umbrales. El modo local no es un fallo: garantiza la demostración y el análisis aun sin backend, aunque no genera alertas ni bloqueos persistentes.

![Figura 7. Modo local en GitHub Pages: el navegador bloquea la API HTTP y el sistema usa el motor de respaldo.](evidencias/07-modo-local.png)

## 6.4 Alertas y bloqueo

Cada análisis sospechoso o crítico genera una alerta con dominio, nivel, score, mensaje, hora y estado. Las alertas se consultan por API, se actualizan en el dashboard y pueden marcarse como atendidas. El bloqueo agrega el dominio a una lista persistente y la exportación genera reglas para distintos entornos.

![Figura 8. Panel de alertas con dos eventos generados por los análisis de la demostración.](evidencias/03-alertas.png)

# 7. Pruebas y resultados

## 7.1 Metodología y entorno

Las pruebas se ejecutaron en Linux con Python 3.14, SQLite y un navegador Chromium en modo headless para las capturas. Se combinaron tres niveles: pruebas unitarias y de integración con `unittest`, un benchmark sobre el corpus de 69 URLs y una demostración funcional de cinco URLs de laboratorio. Los resultados crudos se conservan en `docs/benchmark_resultados.json` y `docs/pruebas_5_urls.json`.

## 7.2 Cinco casos documentados

| # | URL | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|
| 1 | `https://www.banco.com.mx` | Segura, sin indicadores | Segura 0 %; red bajo 0/100 | Cumple |
| 2 | `http://192.168.0.1/banco-seguro-login@fake.com/verify` | Crítica por IP, arroba y HTTP | Crítica 70 %; red medio 35/100 | Cumple |
| 3 | `https://banco-seguro-login.verify-account-update.com.mx/update` | Sospechosa pese a HTTPS válido | Sospechosa 26 %; red bajo 0/100 | Cumple |
| 4 | `https://bit.ly/3xK9fQm` | Falso negativo conocido (acortador) | Segura 0 %; red bajo 0/100 | Limitación documentada |
| 5 | `http://10.0.0.5:8080/sat/login` con Wi-Fi abierta | Red crítica y URL sospechosa | Red crítico 85/100; phishing 48 % | Cumple |

El caso 3 es la evidencia central de la Competencia 4: la conexión es criptográficamente correcta y aun así el destino es engañoso. El caso 4 se documenta como limitación: el motor de reglas no puede inspeccionar el destino final de un acortador sin una fuente de reputación externa. El caso 5 activa las reglas R1 y R2 por HTTP, puerto no estándar y Wi-Fi abierta.

## 7.3 Suite automatizada

La suite cubre el motor, la API, la autenticación, el bloqueo y el módulo de red. El desglose es el siguiente:

| Grupo | Pruebas | Cobertura principal |
|---|---:|---|
| Motor y API base | 29 | Indicadores, umbrales, endpoints, autenticación, bloqueo |
| Seguridad en Redes | 14 | Indicadores, reglas R1–R4, Wi-Fi y endpoints de red |
| **Total** | **43** | **Suite completa en verde** |

![Figura 9. Salida real de la suite (43 pruebas), del benchmark y de la demo de cinco URLs.](evidencias/pruebas-consola.png)

## 7.4 Resultados del benchmark

| Métrica | Valor |
|---|---:|
| URLs evaluadas | 69 (40 legítimas, 29 phishing) |
| Verdaderos positivos | 27 |
| Falsos positivos | 0 |
| Verdaderos negativos | 40 |
| Falsos negativos | 2 |
| Exactitud | 97.1 % |
| Precisión | 100 % |
| Exhaustividad | 93.1 % |
| F1 | 96.4 % |

| Prueba | n | Media | p95 | p99 |
|---|---:|---:|---:|---:|
| Motor local | 2 000 | 0.018 ms | 0.026 ms | 0.034 ms |
| API `/api/analyze` | 200 | 34.9 ms | 41.3 ms | 49.8 ms |

La API sostuvo aproximadamente 28 solicitudes por segundo en el entorno de laboratorio. El cuello de botella es la entrada/salida HTTP y la escritura en SQLite, no el motor lógico, que se mantiene en el orden de microsegundos.

## 7.5 Limitaciones

- Los dos falsos negativos corresponden a un acortador y a un typosquatting sin guion; ambos requieren reputación externa o expansión de enlaces.
- El motor Prolog es la especificación canónica, pero el servidor de despliegue no dispone de SWI-Prolog y utiliza el espejo en Python.
- La autenticación usa tokens en memoria, adecuada para demostración; en producción se recomienda JWT con rotación y HTTPS obligatorio.
- La API no aplica reglas de firewall por sí misma; solo las genera y exporta.

# 8. Conclusiones

## 8.1 Logros

Se completó un sistema funcional con ocho productos verificables: sistema operativo, dashboard, topología, módulo de seguridad en redes, pruebas, evidencias, código fuente y documentación. El dashboard integra análisis, métricas, historial, alertas y bloqueo; la API incorpora autenticación, cifrado y auditoría; el módulo de red añade once indicadores y cuatro reglas que cubren la Competencia 4.

Los resultados son reproducibles: 43 pruebas automatizadas, exactitud de 97.1 %, precisión de 100 % y latencia de motor inferior a 0.03 ms en el percentil 95. La demostración de cinco URLs evidencia tanto los aciertos como los límites del enfoque.

## 8.2 Dificultades

Las principales dificultades fueron la ausencia de SWI-Prolog y de un framework web en el entorno, resueltas con un espejo en Python y la biblioteca estándar; la diferencia entre el modo local y el conectado en páginas HTTPS, resuelta con un servidor unificado y documentación; y la necesidad de mantener explicabilidad sin sacrificar precisión, resuelta con reglas ponderadas y pruebas sobre un corpus etiquetado.

## 8.3 Mejoras futuras

- Integrar reputación externa (Safe Browsing, VirusTotal) para acortadores y dominios recién registrados.
- Añadir análisis del contenido HTML y del formulario, no solo de la URL.
- Implementar JWT con rotación, HTTPS y gestión de secretos para producción.
- Aplicar las reglas exportadas mediante un agente con permisos acotados y auditoría.
- Ampliar el corpus y automatizar la evaluación continua en el flujo de integración.

# 9. Referencias

1. OWASP Foundation. *OWASP Top 10:2021*. https://owasp.org/Top10/
2. IETF. *RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3*. https://www.rfc-editor.org/rfc/rfc8446
3. IETF. *RFC 6797: HTTP Strict Transport Security (HSTS)*. https://www.rfc-editor.org/rfc/rfc6797
4. IETF. *RFC 1035: Domain Names — Implementation and Specification*. https://www.rfc-editor.org/rfc/rfc1035
5. NIST. *SP 800-63B: Digital Identity Guidelines — Authentication and Lifecycle Management*. https://pages.nist.gov/800-63-3/sp800-63b.html
6. IEEE. *802.11i: Medium Access Control Security Enhancements*. https://standards.ieee.org/
7. SWI-Prolog. *Documentation*. https://www.swi-prolog.org/
8. Python Software Foundation. *http.server — HTTP servers*. https://docs.python.org/3/library/http.server.html
9. GitHub. *GitHub Pages documentation*. https://docs.github.com/pages
10. Proyecto Phishing Detector. *Repositorio y evidencias*. https://github.com/Omarbautista-dev/phishing-detector-dashboard

<!-- pagebreak -->

# Anexo A — Manual breve de ejecución

> Versión 1.2.2 · Entorno de laboratorio · Omar & John

## 1. Requisitos

- Python 3.9 o superior (probado con Python 3.14).
- Navegador moderno.
- Opcional: Git para clonar el repositorio.

No se requiere Node, npm, servidor web externo ni base de datos independiente.

## 2. Instalación

```bash
git clone git@github.com:Omarbautista-dev/phishing-detector-dashboard.git
cd phishing-detector-dashboard
pip install -r requirements.txt
```

Dependencias: `bcrypt` y `cryptography` para autenticación y cifrado; `requests` solo para pruebas y benchmark.

## 3. Ejecución recomendada (dashboard + API)

```bash
python3 serve.py
```

Abrir: **http://localhost:8000**

`serve.py` publica en un mismo origen:

- `/` → dashboard.
- `/api/...` → API REST.

El dashboard debe mostrar **“API conectada”**. Si el puerto está ocupado:

```bash
python3 serve.py --port 8001
```

En Windows: `python serve.py`.

## 4. Modo local (solo dashboard)

Sin backend, el análisis funciona con el motor de respaldo en JavaScript (mismos pesos y umbrales):

```bash
python3 -m http.server 8080
# abrir http://localhost:8080
```

Alternativa: abrir `index.html` o la demo publicada en GitHub Pages. En este modo no hay alertas persistentes, bloqueo ni historial cifrado del servidor.

> En GitHub Pages (HTTPS) el navegador bloquea `http://localhost`; es el comportamiento esperado y el dashboard lo indica.

## 5. Verificación

```bash
python3 -m unittest discover -s tests   # 43 pruebas
python3 tests/benchmark.py              # métricas del corpus
python3 tests/demo_5_urls.py            # cinco casos de laboratorio
python3 backend/blocking.py             # autoverificación de bloqueo
python3 backend/network_security.py     # autoverificación de red
```

Resultados esperados: `OK` en la suite, exactitud cercana al 97 % y cinco casos con resultados consistentes.

## 6. Uso del dashboard

1. Escribir una URL y pulsar buscar.
2. Revisar nivel, score, indicadores y medidas recomendadas.
3. Consultar el historial y filtrar por nivel.
4. Exportar el reporte en CSV o JSON.
5. En el panel de alertas, hacer clic en una alerta para marcarla como atendida.
6. Pulsar **Bloquear dominio** para agregarlo a la lista.
7. En **Seguridad en Redes**, elegir Wi-Fi, TLS, certificado, HSTS, DNS y redirecciones, y pulsar **Evaluar conexión**.

## 7. API principal

| Método | Ruta | Función |
|---|---|---|
| GET | `/api/health` | Estado del servicio |
| POST | `/api/analyze` | Analizar URL (`{"url": "..."}`) |
| GET | `/api/alerts` | Alertas registradas |
| POST | `/api/alerts/<id>/ack` | Marcar alerta atendida |
| GET/POST/DELETE | `/api/blocklist` | Gestionar dominios bloqueados |
| GET | `/api/blocklist/export?formato=nft` | Exportar reglas (nft, iptables, hosts, pfsense) |
| GET | `/api/simulate?url=...` | Simular filtrado |
| POST | `/api/network/analyze` | Evaluar seguridad de la conexión |
| GET | `/api/network/indicators` | Catálogo de indicadores |
| POST | `/api/login` | Iniciar sesión (RBAC) |
| GET | `/api/historial` | Historial del usuario autenticado |
| GET | `/api/auditoria` | Bitácora (solo admin) |

## 8. Estructura del proyecto

```text
phishing-detector-dashboard/
├── index.html              # Dashboard
├── serve.py                # Dashboard + API en un puerto
├── requirements.txt
├── css/                    # Estilos
├── js/                     # app.js, api.js, config.js, network.js
├── backend/                # api.py, auth.py, blocking.py, network_security.py
├── engine/                 # motor.py + phishing_rules.pl
├── dataset/                # corpus y extracción
├── tests/                  # suite, benchmark y demo
├── docs/                   # informe, manual, evidencias
└── tools/                  # generación del informe
```

## 9. Solución de problemas

| Síntoma | Causa probable | Solución |
|---|---|---|
| “Modo local” en Pages | Página HTTPS contra API HTTP | Ejecutar `serve.py` y abrir `http://localhost:8000` |
| `No se pudo abrir el puerto` | Puerto ocupado | `python3 serve.py --port 8001` |
| `ModuleNotFoundError: bcrypt` | Dependencias sin instalar | `pip install -r requirements.txt` |
| Alerta no aparece | API caída o análisis seguro | Verificar `/api/health`; las alertas se crean para sospechosa/crítica |
| Datos de prueba mezclados | Base local con registros previos | Respaldar y eliminar `data/phishing.db` (se recrea) |

## 10. Nota de seguridad

El sistema es académico y funciona con datos simulados. No intercepta tráfico real ni aplica reglas de firewall por sí mismo: solo las genera para que un administrador autorizado las revise y aplique.

<!-- pagebreak -->

# Anexo B — Pruebas finales documentadas

> Entrega final · 1 de diciembre de 2026 · Omar & John
> Resultados crudos: `docs/pruebas_5_urls.json`, `docs/benchmark_resultados.json`
> Evidencia visual: `docs/evidencias/pruebas-consola.png`

## 1. Metodología

Se aplicaron tres niveles de verificación:

1. **Pruebas automatizadas** con `unittest` sobre motor, API, autenticación, bloqueo y red.
2. **Benchmark** sobre el corpus etiquetado de 69 URLs (40 legítimas, 29 phishing).
3. **Cinco casos funcionales de laboratorio** ejecutados con `tests/demo_5_urls.py`, contrastando la clasificación de phishing con la evaluación de seguridad en redes.

Comando de reproducción:

```bash
python3 -m unittest discover -s tests   # suite
python3 tests/benchmark.py              # métricas
python3 tests/demo_5_urls.py            # cinco casos
```

## 2. Caso 1 — Sitio legítimo con HTTPS correcto

| Campo | Detalle |
|---|---|
| URL | `https://www.banco.com.mx` |
| Objetivo | Verificar que un sitio legítimo no genere falsos positivos |
| Procedimiento | Analizar la URL en el dashboard conectado a la API |
| Resultado esperado | Nivel seguro, sin indicadores; red sin hallazgos |
| Resultado obtenido | **Segura 0 %**, 0 indicadores; **red bajo 0/100** |
| Evidencia | `docs/evidencias/01-dashboard-inicial.png` (entorno), `pruebas_5_urls.json` |
| Estado | Sí Cumple |

## 3. Caso 2 — URL con IP, arroba y HTTP

| Campo | Detalle |
|---|---|
| URL | `http://192.168.0.1/banco-seguro-login@fake.com/verify` |
| Objetivo | Comprobar la detección de indicadores clásicos de phishing |
| Procedimiento | Analizar en el dashboard y revisar indicadores y medidas |
| Resultado esperado | Crítica, con IP explícita, arroba, HTTP y palabras clave |
| Resultado obtenido | **Crítica 70 %**; indicadores `ip`, `arroba`, `sin_https`, `keywords`; **red medio 35/100** |
| Evidencia | `docs/evidencias/02-analisis-critico.png`, `docs/evidencias/03-alertas.png` |
| Estado | Sí Cumple |

**Observación:** la alerta se crea automáticamente y aparece en el panel sin recargar la página.

## 4. Caso 3 — HTTPS válido con dominio de phishing

| Campo | Detalle |
|---|---|
| URL | `https://banco-seguro-login.verify-account-update.com.mx/update` |
| Objetivo | Demostrar que HTTPS no garantiza legitimidad (Competencia 4) |
| Procedimiento | Evaluar la conexión con Wi-Fi WPA3, TLS 1.3, certificado válido, HSTS y DNS consistente |
| Resultado esperado | Red sin hallazgos y URL sospechosa por dominio y palabras clave |
| Resultado obtenido | **Red bajo 0/100**; **phishing sospechosa 26 %** |
| Evidencia | `docs/evidencias/05-red-https-valido.png` |
| Estado | Sí Cumple (caso central de la conclusión) |

## 5. Caso 4 — Acortador de URL

| Campo | Detalle |
|---|---|
| URL | `https://bit.ly/3xK9fQm` |
| Objetivo | Verificar el comportamiento ante destinos ocultos |
| Procedimiento | Analizar la URL sin expandir el enlace |
| Resultado esperado | Falso negativo documentado: el motor no ve el destino final |
| Resultado obtenido | **Segura 0 %**; **red bajo 0/100** |
| Evidencia | `docs/pruebas_5_urls.json` |
| Estado | Limitación Limitación conocida (requiere reputación externa) |

## 6. Caso 5 — HTTP, puerto no estándar y Wi-Fi abierta

| Campo | Detalle |
|---|---|
| URL | `http://10.0.0.5:8080/sat/login` |
| Objetivo | Verificar las reglas R1 y R2 del módulo de red |
| Procedimiento | Evaluar con Wi-Fi abierta, TLS 1.0, certificado inválido y HTTP |
| Resultado esperado | Red crítica; URL sospechosa |
| Resultado obtenido | **Red crítico 85/100** (R1 y R2); **phishing sospechosa 48 %** |
| Evidencia | `docs/evidencias/04-seguridad-redes.png` |
| Estado | Sí Cumple |

## 7. Suite automatizada

| Grupo | Pruebas | Estado |
|---|---:|---|
| Motor, API, autenticación y bloqueo | 29 | Sí |
| Seguridad en Redes (indicadores y R1–R4) | 14 | Sí |
| **Total** | **43** | Sí **OK** |

Salida real:

```text
Ran 43 tests in 3.603s
OK
```

## 8. Benchmark del corpus

| Métrica | Valor |
|---|---:|
| URLs | 69 |
| TP / FP / TN / FN | 27 / 0 / 40 / 2 |
| Exactitud | 97.1 % |
| Precisión | 100 % |
| Exhaustividad | 93.1 % |
| F1 | 96.4 % |
| Motor p95 | 0.026 ms |
| API p95 | 41.3 ms |
| Throughput API | ~28 req/s |

## 9. Conclusión de las pruebas

Los cinco casos confirman el comportamiento esperado y hacen explícitos los límites. La combinación de análisis de URL y de conexión permite explicar por qué un sitio con HTTPS puede seguir siendo phishing. Los dos falsos negativos (acortador y typosquatting sin guion) quedan registrados como trabajo futuro y no como fallos ocultos.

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
