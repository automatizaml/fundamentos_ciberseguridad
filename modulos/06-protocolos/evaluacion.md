# Evaluación del módulo 06 — 100 puntos

Dedicación sugerida 4–6 horas tras las prácticas. Entrega informe con diagramas, tablas de bytes y tiempos, código y evidencias, hipótesis y límites. No se exige instalar herramientas ni usar VPS real; toda práctica debe ser propia y acotada al alcance del módulo, sin tráfico externo, capturas reales o datos privados.

| Parte | Puntos |
|---|---:|
| A. Transporte y TCP | 25 |
| B. UDP, DNS y DHCP | 25 |
| C. HTTP, TLS y QUIC | 25 |
| D. PCAP, código y diagnóstico integrador | 25 |

## A (25)
1. Define 5-tupla, listener, conexión, bind y namespace. Explica por qué listener 127.0.0.1 no prueba acceso desde otro contenedor; discrimina TCP/UDP 443. (5)
2. Traza handshake ISN A=1000 B=5000: A envía 140 bytes, B 80; calcula ACKs y FIN de ambos. Ubica SYN/ACK/FIN y explica que ACK no es confirmación persistente. (7)
3. Interpreta offset=0x80, flags=0x18, ventana campo=4096; si escala 3 negociada, ventana post-SYN en bytes. Calcula MSS elemental IP4 MTU1500 y BDP 50 Mbit/s RTT80 ms. Contrasta rwnd/cwnd y RTO. (7)
4. Ejecuta 06-B y agrega caso de prueba de framing; explica EOF, sendall, mensajes TCP y half-close, y qué no comprueba el experimento. (6)

## B (25)
1. Contrasta unidad UDP/TCP, calcula largo UDP carga 120 y límite elemental IPv6 MTU1500. Interpreta IDs esperados [1,2,3,4] y recibidos [2,1,2,4,5]. (5)
2. Diagrama stub, recursivo, autoridad; compara A, AAAA, CNAME, NS, SOA, MX, NXDOMAIN vs NODATA vs SERVFAIL. Calcula vencimiento t=30, TTL120. (6)
3. Decodifica DNS fixture: ID, flags, qtype, puntero c00c, TTL, RDATA; explica EDNS, truncamiento TCP, DNSSEC vs DoH. Añade prueba negativa de truncamiento. (7)
4. Dibuja DORA, puertos y roles; interpreta opciones 53,1,3,6,51,58,59. Lease 7200, T1/T2 default en modelo; estados en 3599,3600,6300,7200. Distingue DHCPv6 y SLAAC (referencia 2026). (7)

## C (25)
1. Desglosa un GET HTTP/1.1 y respuesta 200 con cuerpo OK; describe línea vacía, octetos de Content-Length, diferencia HEAD, 404, 405, 502, 504. (7)
2. Distingue idempotencia, safe, retry y caché: POST de firma timeout, GET con If-None-Match, 304, no-cache vs no-store. Propón control de autorización de recurso. (6)
3. Explica fases HTTPS/TCP, TLS, identidad SAN, SNI y ALPN, terminación proxy y privacidad de datos. ¿Qué significa 401 después de TLS? (6)
4. Compara h2/h3, frame/stream, QUIC sobre UDP, Packet Number vs offset, varint 64, HOL en ejemplo, 0-RTT y replay. ¿Apertura UDP garantiza h3? (6)

## D (25)
1. Genera PCAP de 13 registros, comprueba tamaño 1206, DNS RDATA, SEQ/ACK absoluto, carga GET/RESP, checksums, cierre. Predice 4 filtros; ejecutar disector es opcional. (9)
2. Descompón marcas [0,8,38,78,278,298]; interpreta fase costosa, TTFB acumulado y límites. Dibuja arquitectura SAD con DNS, proxy, API, DB y RAG y matriz de flujo. (7)
3. Caso: DNS correcto, proxy devuelve 504 a POST de firma; propone 3 hipótesis y evidencia siguiente, evita duplicación y exposición. Diferencia host/namespace y plazos. (5)
4. Ejecuta suite, agrega una prueba adicional de frontera a código propio y registra versión, resultado, alcance y limitaciones. (4)

Meta sugerida al menos 80/100 más corrección de errores críticos. No acreditar actividad fuera de alcance. No se exige probar comandos no disponibles. 
