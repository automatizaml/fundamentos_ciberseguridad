# 30. Segmentación, socket binding, redes administrativas y firewall

[Índice](README.md) · [Anterior](29-timers.md) · [Siguiente](31-firewall.md)

### Capas que se complementan

Un VPS tiene interfaces/rutas, firewall del proveedor, firewall Linux, proxy, procesos que escuchan y redes virtuales. Política deseable parte de flujos permitidos: público HTTPS al proxy, acceso admin SSH sólo desde red de gestión/VPN si arquitectura lo admite, proxy→API privada, API→DB privada, worker con egreso mínimo, DNS/NTP/actualizaciones según dependencias. Un servicio puede escuchar en IPv4/IPv6 y Docker publicar puertos con reglas propias; revisar ambas familias y namespaces. Binding local reduce exposición pero no sustituye auth y permiso (procesos locales/SSRF). Firewall estatal distingue conntrack y flujo de respuesta, no sólo puerto de destino. No cambiar políticas host o proveedor desde laboratorio.

| Origen | Destino | Puerto de ejemplo | Razón |
|---|---|---|---|
| vpn-admin | ssh | 22 | Gestión |
| público | proxy | 443 | TLS web |
| proxy | API | 8000 | App privada |
| API | DB | 5432 | Datos internos |
| público | DB | — | Denegar |

Red_modelo.py declara conjunto de cuatro tuplas exactas, 64 subcasos (4 orígenes x 4 destinos x 4 puertos). No es firewall ni implementa conntrack, egress DNS, IPv6, Docker o rutas. No escanea ni usa sockets. Permite flujo admin/https/api_db y deniega público ssh/db. En un caso real, puerto no define identidad del protocolo y TLS/auth siguen necesarios. No bloquear todo egreso sin inventario de actualizaciones y correo/API autorizada. Para VPS remoto, verificar consola y camino de gestión alternativo antes de cambio.

### Diagnóstico de problemas de entrada

Si falla SSH/Tailscale desde oficina, separar cliente, DNS, conectividad VPN, ruta, firewall perimetral, host y sshd. No eludir controles corporativos; coordinar autorización TI para conexión permitida, usar caminos aprobados. Para servidor propio, revisar estado de servicio, bind y reglas autorizadas con consultas limitadas, no escanear terceros. Tailscale puede proveer alcance de red y ACL, pero no sustituye llaves SSH/política de usuario ni retest. Reverse proxy transmite sólo a upstream esperado; no publicar DB/Redis. Revisa cuentas, credenciales y puertos de proveedor separados.

**Pregunta:** ¿una IP privada garantiza recurso sólo accesible a un actor? No, otros procesos y rutas pueden llegar. Definir firewall y autenticar cada servicio.

## Práctica y comprobación

Realiza el [laboratorio 27](laboratorios/27-red_modelo.md) con [código original](codigo/red_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R488, R489, R490 en [referencias](../../docs/referencias.md).
