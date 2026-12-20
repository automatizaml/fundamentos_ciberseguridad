# 6.12 — Diagnóstico integrado y arquitectura segura de servicios

[Índice](README.md) · [Anterior](11-pcap-interpreta.md)

**Objetivos:** aplicar protocolos a un SaaS hipotético como portal de documentos, firma y RAG; distinguir tiempo de conexión, procesamiento y dependencias; definir evidencias sin realizar cambios en infraestructura real.

## 1. Arquitectura SAD

La organización ficticia SAD tiene aplicación web multiempresa, API y base de datos, motor de documentos RAG, proveedor de correo, endpoints administrativos y un VPS. Segmentar redes de cliente, proxy/ingreso, aplicación, datos, administración y backups. El proxy presenta certificado del nombre portal.sad.example (ficticio), HTTP/2 sobre TCP/TLS o HTTP/3 sobre QUIC (si validado), reenvía a app en red privada. Aplicación obtiene datos con credencial mínima y aislamiento tenant; comunica con DB y motor vectorial según reglas explícitas, no por exposición pública. No publicar puertos DB, Redis ni paneles por comodidad. DNS interno puede tener resolución de servicios de contenedores distinta al DNS de usuarios. DHCP se aplica típicamente a clientes LAN; VPS puede tener IP configurada por proveedor; confirmar mecanismo sin renovar/modificar. 
```mermaid
flowchart LR
 U["Usuarios"] --> E["Entrada: proxy"]
 E --> API["Aplicación / API"]
 API --> DB["Datos privados"]
 API --> RAG["Motor RAG privado"]
 ADM["Gestión autorizada"] --> E
 ADM --> API
 ADM --> DB
 DB --> BK["Respaldo controlado"]
```
Las flechas indican interacción funcional prevista, no ACL implementada ni acceso irrestricto. El diseño debe especificar origen/destino, protocolo, puerto, motivo, identidad, cifrado, dirección y propietario. No usar IP de documentación como destino real. 

| Flujo lógico | Transporte de referencia | Capa aplicación / control que falta |
|---|---|---|
| Cliente→proxy | TCP/TLS o QUIC/UDP según soporte | HTTP, sesión, autorización por tenant |
| Proxy→API | TCP interno/TLS según diseño | HTTP, autenticación de servicio y trust de proxy |
| API→DB | TCP interno | Protocolo DB, usuario mínimo, RLS, consultas parametrizadas |
| API→RAG | Transporte interno | Autorización documental y protección de contexto |
| Gestión→servicios | Canal de administración restringido | MFA, permisos, auditoría, no admin público |
| App→correo | API TLS o relay según proveedor | Credencial restringida, datos mínimos, auditoría |

Decidir política real en módulos 07–08, 17–24: VPN, firewall, hardening, contenedores, secretos y monitorización. Este módulo no aplica reglas a servidores productivos.

## 2. Árbol de hipótesis

```mermaid
flowchart TD
 S["Solicitud falla o es lenta"] --> N{"Resolución esperada?"}
 N -->|No| DNS["Resolutor, RR, TTL, familia IP"]
 N -->|Sí| T{"Transporte al endpoint correcto?"}
 T -->|No| RED["Ruta, bind, listener, firewall, pérdida"]
 T -->|Sí| V{"TLS válido / ALPN esperado?"}
 V -->|No| CERT["Nombre, cadena, fechas, compatibilidad"]
 V -->|Sí| H{"Respuesta HTTP?"}
 H -->|No| P["Timeout, proxy, backlog, upstream"]
 H -->|Sí| APP["Código, contrato, auth, dependencias"]
```

No es algoritmo infalible: caché, reutilización, transportes y proxy alteran fases; combinación de fallos y diferencias de clientes existen. Localiza punto de observación antes de atribuir. Un DNS correcto desde host no prueba desde contenedor. Listener IPv4 no prueba escucha IPv6; si cliente elige AAAA, revisar ruta/política y escucha. Conexión falla antes de TLS, no hay razón para renovar certificado todavía. Respuesta 403 puede ser proxy o aplicación; no cambiar permisos hasta saber motivo. Si TLS termina en proxy, la aplicación puede informar esquema HTTP interno; confianza de forwarding requiere proxy explícitamente controlado.

## 3. Cinco incidentes simulados

| Situación | Posibles causas | Evidencia siguiente |
|---|---|---|
| Portal devuelve NXDOMAIN en un cliente | Nombre erróneo, split DNS, caché negativa, zona | Resolutor efectivo, tipo y código, configuración autorizada |
| DNS correcto, conexión rechazada | Listener no está, bind errado, rechazo de política | Vista de socket local en host/namespace, logs proxy/política |
| 502 de proxy | Upstream caída, mala resolución, respuesta inválida, error TLS upstream | Logs ambos saltos, salud interna, config de proxy redacted |
| 504 tardío | Backend/DB lento, pool agotado, timeout desalineado, red | Timestamps correlacionados, duración upstream, métricas |
| h3 no negociado, h2 funciona | UDP política, anuncio/ALPN, client/server soporte, PMTU | Métricas y configuración, pruebas autorizadas propias posteriores |

En el caso de 502, no hacer pública la API; definir conexión interna que debería existir y comprobar en laboratorio. En 504, no aumentar todos timeout; un cliente puede abandonar antes de que transacción termine. Para documentos firmados, consulta estado de operación mediante ID y lógica transaccional, no duplicar firma por retry automático.

## 4. Descomponer tiempo de solicitud

Las marcas acumuladas t0, tDNS, tTCP, tTLS, tFirst, tEnd son diferentes de intervalos. Para conexión nueva TCP/TLS:
```text
DNS (ms)        = tDNS - t0
TCP (ms)        = tTCP - tDNS
TLS (ms)        = tTLS - tTCP
post-TLS→1er B  = tFirst - tTLS
transferencia   = tEnd - tFirst
total           = tEnd - t0
```
Ejemplo [0,18,48,78,158,178], incremental = [18,30,30,80,20]. En conexión reutilizada el modelo pone las tres primeras fases en cero. En curl time_namelookup, time_connect, time_appconnect, time_starttransfer, time_total suelen ser tiempos acumulados desde inicio en segundos; pueden ser cero/no aplicables, incluir proxy, resolución, redirects, cola o reutilización según caso; no aplicar resta mecánica a h3, proxies o varias conexiones. HTTP local sin TLS time_appconnect puede ser cero; no restar como si TLS hubiera ocurrido. TTFB es acumulado según definición de la herramienta; el intervalo post-TLS no prueba tiempo exclusivo de servidor. Una muestra es anécdota; para métricas reales usar percentiles (p50/p95/p99) sobre suficientes solicitudes autorizadas, tasas de error y segmentación por ruta/protocolo; no realizar carga en este curso. Asignar presupuestos de latencia antes de cambiar recursos.

## 5. Evidencia y manejo de datos

Registro recomendado (simulado):
```json
{
 "caso": "SAD-006",
 "hora_utc": "2026-12-20T12:00:00Z",
 "entorno": "laboratorio-ficticio",
 "protocolo": "HTTP/1.1",
 "codigo": 504,
 "tiempos_ms": {"dns":18,"tcp":30,"tls":30,"tras_tls":80,"descarga":20},
 "hipotesis": ["dependencia temporalmente lenta", "timeout de proxy"],
 "limitacion": "datos sintéticos; no existe conexión real del caso",
 "siguiente_paso": "correlacionar métricas upstream del entorno autorizado"
}
```
No guardar cabeceras Authorization/Cookie, cuerpos reales, credenciales, registros de RRHH ni direcciones de clientes en GitHub. Un ID de correlación no debe contener RUT/teléfono; no copiar datos sin política de retención. Documentar herramienta, versión, punto de observación, hora/intervalo, expectativa, resultado y lo que NO se puede concluir. Si falla un ejercicio por falta de permisos, reportar no observado en vez de elevar privilegios. 
## 6. Qué aprendemos y qué sigue
TCP y UDP dan bases de transporte; DNS resuelve datos, DHCP configura, HTTP semántica y QUIC transporte moderno. Ninguno aislado constituye una arquitectura segura. Módulo 07 estudiará enrutamiento, NAT, puertos e ICMP; 08 reglas, VPN, proxies y segmentación. La capacidad de distinguir estado, formato, plazos y controles es base para no resolver indisponibilidad abriendo servicios innecesariamente. 

**Práctica:** [06-J](laboratorios/06J-diagnostico.md). **Fuentes:** R57–R75.
