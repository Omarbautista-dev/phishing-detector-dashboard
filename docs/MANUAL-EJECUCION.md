# Manual breve de ejecución — Phishing Detector
> Versión 1.1.5 · Entorno de laboratorio · Omar & John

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
