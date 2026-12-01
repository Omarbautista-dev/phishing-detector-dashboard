# Topología de red — Phishing Detector
> Dónde funciona el sistema, direccionamiento IP, VLAN y acceso remoto VPN.
> Prácticas en entorno simulado/laboratorio.

## 1. Diagrama lógico

```mermaid
flowchart TB
    WAN((Internet))

    subgraph FWZ["Perímetro"]
        FW["Firewall / Router<br/>NAT · ACL · IDS/IPS"]
    end

    subgraph V10["VLAN 10 · Usuarios cable · 192.168.10.0/24"]
        PC1["PC analista<br/>192.168.10.20"]
        PC2["PC usuario<br/>192.168.10.21"]
    end

    subgraph V20["VLAN 20 · Wi-Fi corporativa · 192.168.20.0/24"]
        AP["AP WPA2/WPA3-Enterprise"]
        MOV["Laptop / móvil<br/>192.168.20.50"]
    end

    subgraph V30["VLAN 30 · DMZ · 192.168.30.0/24"]
        RP["Reverse proxy TLS<br/>192.168.30.5:443"]
        API["API Phishing Detector<br/>192.168.30.10:8000"]
        DB[("SQLite<br/>historial cifrado")]
    end

    subgraph V40["VLAN 40 · VPN · 192.168.40.0/24"]
        VPN["Gateway VPN + MFA<br/>192.168.40.1"]
        REM["Usuario remoto"]
    end

    WAN --> FW
    FW --> RP
    FW --> PC1
    FW --> PC2
    FW --> AP --> MOV
    FW --> VPN --> REM
    RP --> API --> DB
    PC1 -. "HTTPS 443" .-> RP
    MOV -. "HTTPS 443" .-> RP
    REM -. "VPN + HTTPS" .-> RP
    FW -->|"salida limitada"| WAN
```

## 2. Direccionamiento IP

| Segmento | VLAN | Red | Gateway | Equipos |
|---|---:|---|---|---|
| Usuarios cable | 10 | 192.168.10.0/24 | 192.168.10.1 | PC analista .20, PC usuario .21 |
| Wi-Fi corporativa | 20 | 192.168.20.0/24 | 192.168.20.1 | AP .2, clientes DHCP .50–.200 |
| DMZ servicios | 30 | 192.168.30.0/24 | 192.168.30.1 | Reverse proxy .5, API .10 |
| VPN remota | 40 | 192.168.40.0/24 | 192.168.40.1 | Clientes VPN .100–.150 |
| WAN | — | DHCP del ISP | — | Interfaz exterior del firewall |

DNS interno: 192.168.30.53 (resolver con DoH/DoT hacia upstream). NTP: 192.168.30.123.

## 3. Segmentación y reglas de firewall
1. VLAN 10/20 → DMZ: solo **TCP 443** al reverse proxy; prohibido acceso directo al puerto 8000.
2. DMZ → Internet: solo salida necesaria (actualizaciones/reputación); sin acceso a VLAN 10/20.
3. VLAN 20 (Wi-Fi) aislada de VLAN 10 (client isolation) y con rate limiting.
4. VLAN 40 (VPN): MFA obligatorio; acceso solo a 443 del proxy y a recursos autorizados.
5. Registro/auditoría de flujos y alertas ante tráfico a dominios bloqueados (S10).

## 4. Flujo de una consulta
1. El analista abre el dashboard (Pages o host en VLAN 10).
2. El navegador envía `POST /api/analyze` por **HTTPS/443** al reverse proxy.
3. El proxy termina TLS y reenvía a la API en DMZ (`192.168.30.10:8000`).
4. La API evalúa phishing + red, guarda historial cifrado y devuelve el resultado.
5. Si el nivel es alto/crítico, se crea alerta y se sugiere regla de bloqueo (S10).

## 5. Acceso remoto VPN
- Gateway VPN en VLAN 40 con **MFA** y túneles cifrados (WireGuard/IPsec).
- Split tunneling deshabilitado para el tráfico hacia la DMZ.
- Registro de accesos y expiración de sesiones.
- En laboratorio se documenta el diseño; no se configura infraestructura real.

## 6. Wi-Fi
- WPA2-Enterprise (RADIUS) o WPA3-SAE; WEP/WPA prohibidos.
- SSID corporativo separado del SSID de invitados (VLAN distinta, solo Internet).
- PMF y deshabilitar WPS; monitoreo de AP no autorizados (evil twin).
