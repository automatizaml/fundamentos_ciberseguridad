# 6.9 — HTTPS, TLS, HTTP/2 y reverse proxies

[Índice](README.md) · [Anterior](08-http-semantica.md) · [Siguiente](10-quic-http3.md)

**Objetivos:** separar establecimiento TCP, TLS y HTTP; comprender multiplexación HTTP/2, negociación ALPN, certificación y punto de terminación; identificar fallos típicos de arquitectura VPS.

## 1. Secuencia lógica HTTPS

En una conexión nueva HTTPS/TCP, cliente obtiene IP, establece TCP, negocia TLS y después intercambia HTTP. Puede reutilizar conexiones TLS, resolver con caché y reanudar sesiones. TLS 1.3 aporta autenticación del servidor con certificado en configuración usual, confidencialidad e integridad de registros; conexión mutua puede autenticar cliente con certificado. No presupone cifrado de los datos en reposo. Módulos 10–12 detallarán criptografía, PKI y certificados. 

```mermaid
sequenceDiagram
 participant C as Cliente
 participant S as Proxy HTTPS
 C->>S: SYN
 S-->>C: SYN ACK
 C->>S: ACK
 C->>S: TLS ClientHello
 S-->>C: ServerHello + mensajes TLS protegidos
 C->>S: Finished
 C->>S: solicitud HTTP protegida
 S-->>C: respuesta HTTP protegida
```

Esquema conceptual TLS1.3 handshake completo típico, sin HelloRetryRequest, reanudación, mTLS ni 0-RTT. ClientHello incluye capacidades, key share, extensiones como SNI/ALPN según configuración. ServerHello selecciona parámetros y, tras derivación de secretos, mensajes posteriores van protegidos. Certificado y CertificateVerify/Finished aportan autenticación/confirmación de transcript en el contexto de validación. El cliente valida cadena a ancla confiada, fechas, uso, nombre esperado SAN y políticas de revocación/validación aplicables. No desactivar comprobación de certificado para resolver error; revisa nombre, DNS, hora, intermediarios, cadena, CA confiable y proxy. SNI puede permitir selección de certificado virtual; su visibilidad depende de extensiones como ECH y despliegue. ALPN negocia protocolo de aplicación (p. ej., h2 o http/1.1; h3 con QUIC). No confundir SNI con Host/:authority: distintos niveles y objetivos.

| Capa | Evidencia | Significado parcial |
|---|---|---|
| DNS | Registro A/AAAA, TTL | Dirección esperada bajo resolver |
| TCP | CONNECT establecido | Transporte a extremo inmediato |
| TLS | Cadena + nombre + versión negociada | Canal con identidad validada según políticas |
| HTTP | 200, 401, 502, cabeceras | Respuesta de aplicación/intermediario |
| App/DB | Logs de petición/transacción | Operación autorizada/persistida según controles |

La capa más alta no arregla fallas de más baja; viceversa TCP funcionando no garantiza TLS. TLS terminado por proxy significa proxy puede leer HTTP; confidencialidad cliente→proxy no prueba proxy→backend cifrado. En un mismo host, loopback/Unix sockets y permisos pueden ser decisión de arquitectura; entre hosts o dominios de confianza, evaluar TLS autenticado y políticas. No usar TLS sin validación hacia upstream.

## 2. HTTP/2

HTTP/1.1 representa mensajes de forma textual (headers, cuerpo posiblemente binario). Con múltiples solicitudes secuenciales o pipelining existen restricciones; navegadores pueden abrir varias conexiones. HTTP/2 mantiene semántica pero usa frames binarios y streams multiplexados en conexión TCP. Una sola conexión puede avanzar varias solicitudes concurrentes; frames se asocian a stream ID, no equivalen a segmentos TCP. El formato base de frame tiene cabecera de 9 bytes: payload length (24 bits), tipo (8), flags (8), reservado (1) + stream ID (31). Stream 0 para control de conexión según tipo. HEADERS y CONTINUATION contienen bloques de campos codificados HPACK, DATA lleva contenido, SETTINGS parámetros, WINDOW_UPDATE control de flujo, PING, RST_STREAM, GOAWAY, otros. Interpretar según estado, tipo y flags; no implementar protocolo completo con solo lector de cabecera.

```text
Conexión TCP única
[HEADERS s1] [HEADERS s3] [DATA s1] [DATA s3] [DATA s1] ...
stream 1 -> solicitud /api/documentos
stream 3 -> solicitud /api/estado
```

Pseudocampos :method, :scheme, :authority, :path, :status según contexto; no hay línea textual HTTP/1.1 en wire. HPACK usa tablas estática/dinámica y codificación, reduce bytes repetidos; compresión de campos tiene consideraciones de seguridad y límites. HTTP/2 dispone control de flujo DATA por conexión/stream; TCP impone además su rwnd/cwnd. SETTINGS y límites de streams, tamaños de cabecera y memoria/tiempo de procesamiento afectan disponibilidad. Los servidores deben actualizar dependencias y configurar límites conforme a capacidad, no permitir concurrencia infinita. Monitorizar resets, GOAWAY, saturación y latencias, sin generar carga contra terceros.

HTTP/2 **no elimina** toda espera por pérdida. Se ejecuta sobre flujo TCP ordenado; si falta un intervalo de bytes, tráfico posterior perteneciente a cualquier stream puede esperar hasta recuperarlo. Esto motiva QUIC. Reusar conexión reduce handshakes pero comparte congestión y vida de conexión; levantar muchas conexiones no es solución automática.

## 3. Reverse proxy y capas de un despliegue

```mermaid
flowchart LR
 C["Navegador / cliente"] -->|"HTTPS (h1/h2/h3)"| P["Reverse proxy"]
 P -->|"HTTP/TLS interno autorizado"| A["FastAPI / aplicación"]
 A -->|"Servicio DB vía red privada"| D["PostgreSQL"]
 A --> V["Motor RAG / vector"]
 P --> L["Logs de acceso mínimos"]
 A --> M["Logs correlacionados / métricas"]
```

Forward proxy representa clientes hacia servicios; reverse proxy representa origin ante cliente. Nginx u otro proxy puede terminar TLS, seleccionar host/ruta, comprimir, balancear y aplicar límites; versión de HTTP aguas arriba puede diferir. Proxy HTTP/3 hacia cliente puede usar HTTP/1.1 o HTTP/2 hacia backend. Comprueba en cada salto, no deducir protocolo backend por ALPN exterior. Internet no necesita acceso directo al puerto DB. Diseñar reglas de entrada, permisos de red, secrets y monitorización en módulos posteriores. En contenedores, nombre de servicio resuelve internamente y puerto publicado puede mapear a otro. Proxy tiene su propio timeout de conexión/lectura/envío; backend, DB y agente tienen plazos distintos. Un 504 exterior puede ser plazos superpuestos, espera backend o fallo lento; no basta aumentar timeout. Presupuestos de tiempo deben dejar margen para respuesta controlada y cancelación; aumentar tiempos sin límites eleva estado concurrente.

### Headers reenviados y confianza
El backend observa a menudo la IP del proxy, no IP cliente. Forwarded o X-Forwarded-For, X-Forwarded-Proto, pueden preservar contexto, pero son datos de solicitud si vienen de cliente; **solo confiar en proxies específicos bajo configuración controlada** que saneen encabezados y no permitan rutas que los eludan. No implementar autenticación o autorización en un header libremente escribible. Evitar publicar valores completos de headers (Authorization, Cookie, identificadores, IP personales), preferir request ID controlado y sanitizado, tiempos y códigos. 
HSTS es política que navegadores compatibles aplican sobre HTTPS para futuras solicitudes; establecer cuidadosamente con certificados confiables y alcance de subdominios. No se ofrece como receta automática para dominios reales. Los controles de aplicación CORS, CSP, autorización por recurso, CSRF, tokens y cookies se estudiarán en 17–20. 

## 4. Ejemplo de presupuesto de latencia

Una medición sintética con marcas acumuladas desde inicio: DNS termina a 18 ms, TCP a 48, TLS a 78, primer byte a 158, descarga a 178. Fases incrementales: 18, 30, 30, 80, 20. TTFB que reporta herramienta suele ser acumulado desde inicio (158), incluye tiempos anteriores; el **intervalo** TLS→primer byte es 80, incluye envío y procesamiento/espera/red, no simplemente CPU backend. Con conexión reutilizada DNS/TCP/TLS podían no repetirse. Un browser obtiene muchas solicitudes y trabaja en paralelo, no puede sumar todas duraciones como tiempo de página. HTTP/3 y proxies cambian la interpretación.

**Práctica:** [06-J](laboratorios/06J-diagnostico.md); [06-G](laboratorios/06G-http.md). **Fuentes:** R69–R72, R74.
