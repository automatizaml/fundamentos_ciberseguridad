# 6.10 — QUIC y HTTP/3: transporte moderno sobre UDP

[Índice](README.md) · [Anterior](09-http-avanzado-tls.md) · [Siguiente](11-pcap-interpreta.md)

**Objetivos:** comprender QUIC como transporte orientado a conexión, la integración TLS, números de paquete y streams, control de pérdida y migración; distinguir QUIC y HTTP/3 e interpretar limits de observabilidad.

## 1. Por qué QUIC no es "UDP sin fiabilidad"

QUIC (nombre propio) utiliza UDP como sustrato desplegable, pero añade conexiones con estado, TLS 1.3, cifrado, recuperación de pérdida, control de flujo y congestión. HTTP/3 mapea semántica HTTP a streams QUIC; QUIC puede servir otros protocolos. UDP no tiene handshake, QUIC sí. La pila conceptual es HTTP/3 → QUIC (transporte y seguridad) → UDP → IP → enlace. HTTP/2 es HTTP → TLS (habitualmente en web) → TCP → IP; HTTP/1.1 puede usar TCP sin TLS en laboratorio o HTTPS TLS. Activar HTTP/3 en servidor no significa todo cliente usa QUIC. Necesita soporte cliente, servidor, UDP 443 en política cuando corresponde, ALPN h3, anuncio/descubrimiento adecuado y certificados válidos. Comprobar versiones/implementación. Degradar o fallback a h2/h1 puede ser legítimo cuando UDP está indisponible; no asumir que siempre ocurra.

## 2. Unidades y cabeceras QUIC v1

Un datagrama UDP transporta uno o más paquetes QUIC compatible con reglas de coalescencia. Un paquete contiene frames, no son los mismos frames Ethernet ni HTTP/2. Forma de cabecera larga se usa en etapas como Initial, 0-RTT, Handshake, Retry; campos dependen del tipo (incluyen version, longitudes/connection IDs, en casos especiales token y packet number protegido). Version Negotiation tiene formato y reglas propios. Cabecera corta se usa típicamente para 1-RTT con connection ID de destino de longitud contextual y packet number protegido. No decodificar datos cifrados como texto; no asumir que todos campos están visibles o que se conoce longitud CID sin estado. Retry y Version Negotiation no son paquetes de datos normales.

QUIC v1 permite integer variable-length (varint) con dos bits altos del primer byte que indican largo en bytes 1,2,4,8. Resto de bits representable 6,14,30,62. Orden de red. Ejemplos:
| Valor | Hex | Bytes |
|---:|---|---:|
| 0 | 00 | 1 |
| 63 | 3f | 1 |
| 64 | 4040 | 2 |
| 16383 | 7fff | 2 |
| 16384 | 80004000 | 4 |
| 1073741824 (2^30) | c000000040000000 | 8 |
| 2^62−1 | ffffffffffffffff | 8 |

Los QUIC varint no son el mecanismo de packet number truncado; este último tiene codificación/protección específica y se reconstruye en contexto. Un frame STREAM puede incluir stream ID, offset, longitud y FIN con reglas de presencia; ACK informa rangos y delay; CRYPTO lleva handshake TLS; MAX_DATA, MAX_STREAM_DATA y MAX_STREAMS controlan crédito; CONNECTION_CLOSE termina. Interpretar frames exige versión, desprotección, descifrado apropiado y estado. El ejemplo quic_modelo.py se limita a codificación varint y modelo lógico offline; **no implementa transporte ni criptografía QUIC**.

## 3. Seguridad de conexión

QUIC integra TLS1.3 para negociar claves y autenticar, pero no usa capa de registros TLS sobre TCP. Los mensajes TLS se transportan en frames CRYPTO, se derivan claves para packet protection a distintos niveles (Initial, Handshake, 0-RTT, 1-RTT según etapa). Protección de paquete usa AEAD para datos y header protection para determinados bits/número de paquete. Initial en QUIC v1 tiene claves derivables de datos públicos específicos del handshake; no asumir confidencialidad equivalente a tráfico de aplicación autenticado. Certificados y nombre deben validarse. 
Primera conexión típica permite completar establecimiento seguro de forma eficiente, en condiciones favorables ~1 RTT de protocolo QUIC hasta cliente preparado para enviar datos 1-RTT; medición completa incorpora DNS, red, servidor, Retry y pérdida. Para reanudación, 0-RTT puede permitir datos tempranos bajo condiciones; no todos servidores lo aceptan, puede haber replay de early data. Una operación de firma o pago no debería depender de 0-RTT inseguro para efectos irreversibles; política de aplicación, protección replay y diseño transaccional. HTTPS no implica 0-RTT seguro. Retry permite validación de dirección (según política) para controlar estado/volumen; QUIC limita amplitud de envío a direcciones no validadas según RFC. No reproducir tráfico de prueba externo.

## 4. Connection ID y migración

TCP está atado a extremos de conexión en su contexto. NAT o cambio Wi-Fi a otra red puede alterar IP/puerto, interrumpiendo un TCP normal. QUIC usa Connection IDs opacos seleccionados por endpoints para asociar paquetes a conexión, con rotación y reglas para path validation. En condiciones permitidas de handshake y configuración, migración/ NAT rebinding pueden mantener sesión verificando nuevo camino. No es túnel mágico ni bypass de políticas: firewall/NAT, límites, soporte servidor, validación de camino, congestión, anti-amplificación y disponibilidad importan. Identificador no autentica por sí mismo; validación criptográfica del paquete sigue requerida. CID puede ser longitud cero según condiciones; no tratar como identificador estable universal del usuario, minimiza exposición y retención.

## 5. Pérdida y streams: la razón del diseño

Los packet numbers se asignan por espacios definidos (Initial, Handshake, Application Data) y no se reutilizan en su espacio. ACK comunica rangos de números de paquetes recibidos; datos retransmitidos se transportan en nuevos paquetes/números (no clonar paquete antiguo). Cada stream fiable tiene offsets y entrega ordenada propia; MAX_STREAM_DATA, MAX_DATA, número de streams dan control de flujo y crédito, y congestión aplica sobre camino/conexión. RFC9002 describe detección de pérdida por umbrales temporal/número de paquetes y probe timeout (PTO), estimación RTT, control congestión. PTO no equivale idénticamente a TCP RTO. Puede existir un datagrama QUIC perdido que contiene frames de más de un stream, entonces esos streams pueden esperar sus propios huecos; congestion control y recursos son compartidos. 

Ejemplo lógico: orden en conexión TCP A0 B0 A1 B1. Pierde A0; B0/B1 llegan después, pero un flujo TCP no entrega posteriores bytes antes de A0. En QUIC, si B0 y B1 llegan completos, stream B puede avanzar aunque A espere A0. 

```mermaid
flowchart TB
 P["Llegan B0, B1, A1; A0 pendiente"] --> T["TCP: espera el hueco A0 antes de entregar posteriores bytes"]
 P --> Q["QUIC: stream B entrega B0/B1; stream A espera A0"]
 T --> R["Cuando A0 llega, ambos pueden completar"]
 Q --> R
```

Este modelo no calcula RTT, retransmisión real, scheduler, cifrado ni congestión. QUIC reduce head-of-line **entre streams por entrega de transporte**, no elimina bloqueo dentro de stream o dependencias de aplicación. HTTP/3 usa QPACK (compresión de campos adaptada a streams; encoder/decoder streams y límites de bloqueados); puede haber esperas por entradas dinámicas, no prometer cero bloqueo. HTTP/3 tiene frames HTTP (HEADERS, DATA y control), framing sobre streams y configuración propias, no reproduce la cabecera 9 bytes h2. Un stream bidireccional de petición transporta intercambio de HTTP, otros streams control y QPACK.

## 6. Despliegue, diagnóstico y comparación

| Concepto | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---|---|---|---|
| Transporte web típico | TCP/TLS en HTTPS | TCP/TLS | QUIC/UDP con TLS integrado |
| Framing | Línea/campos + reglas cuerpo | Frames binarios | Frames en streams QUIC |
| Multiplexación por conexión | Limitada/ordenada | Streams HTTP | Streams QUIC |
| Pérdida | Bloqueo flujo TCP | Puede bloquear múltiples streams | Bloqueo por stream afectado y recursos compartidos |
| Compresión campos | No mecanismo binario obligatorio | HPACK | QPACK |
| Estado de transporte | TCP | TCP | QUIC |
| Migración del camino | No general | No general (TCP) | Bajo reglas QUIC |

Cuidado con balanceadores, reglas UDP, timeouts de NAT, PMTU, tamaño inicial y recursos; observar métricas h3 negotiated, handshake failure, RTT, pérdida, streams, versión, fallback, errores proxy. El QUIC cifrado limita observación de aplicación en PCAP; instrumentación de endpoint autorizada aporta información de protocolo y métricas. No exportar claves de sesiones reales o TLS key logs al repositorio. Una captura externa puede mostrar UDP pero no confirmar HTTP/3 exitoso sin suficiente contexto. 
En el módulo no se abre listener QUIC, no se utiliza biblioteca QUIC ni se realiza HTTP/3 real; demostrar varint y HOL offline protege reproducibilidad. Prueba interoperabilidad real requiere infraestructura propia, versiones y biblioteca probada, no construir pila improvisada.

**Práctica:** [06-H](laboratorios/06H-quic.md). **Fuentes:** R73–R75.
