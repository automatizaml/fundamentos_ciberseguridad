# Soluciones orientativas y rúbrica — módulo 06

[Evaluación](evaluacion.md). Resolver antes de consultar. Los valores de ejemplo se refieren al modelo ficticio. 

## A (25)

**1 (5):** 5-tupla protocolo, IP/puerto origen e IP/puerto destino en contexto. Listener espera conexión local; accept entrega socket conectado. Bind loopback solo del namespace; UDP/TCP son protocolos distintos aunque mismo puerto. No prueba firewall, ruta o permiso.

**2 (7):** SYN consume uno. A SYN seq1000, B SYN ACK seq5000 ack1001, A ACK seq1001 ack5001. A envía 140 → seq siguiente1141; ACK B1141. B envía 80 desde5001→5081; ACK A5081. A FIN seq1141→1142, B ACK1142; B FIN seq5081→5082, A ACK5082. ACK puro no consume secuencia. Los datos podrían viajar en otra secuencia temporal válida; exigir consistencia en ambos espacios. ACK prueba acuse transporte, no DB.

**3 (7):** 0x80>>4=8, header32; 0x18=PSH/ACK; escala factor 2^3=8, ventana 32768 bytes (no para SYN); MSS elemental 1460; BDP 50.000.000*0,08/8=500.000 bytes. rwnd capacidad receptor, cwnd congestión, send limitado por ambos, RTO usa RTT suavizado/variación, no igual RTT. Nota options/PMTU/algoritmos.

**4 (6):** 06-B recibe SAD-uno y SAD-dos, ACK de aplicación OK, EOF tras shutdown write; puertos variables. Prefijo 4 bytes y lectura exacta, límite 1024; sendall no garantiza recepción aplicación. Añadir test de `codificar(b"a") == bytes.fromhex("0000000161")`, o tamaño 1024. No demuestra acceso desde Internet, TLS ni autorización. 

## B (25)
**1 (5):** datagrama UDP vs flujo TCP; largo 8+120=128; límite elemental 1500-40-8=1452. Faltante3, duplicado2, extra5, desorden True (llegaron 2 y 1). No afirmar pérdida definitiva sin ventana temporal.
**2 (6):** stub solicita al recursivo, éste consulta autoridades/delegación usando caché. A IPv4, AAAA IPv6, CNAME alias, NS servidores, SOA metadatos zona, MX mail exchanger; NXDOMAIN nombre inexistente, NODATA NOERROR sin tipo pertinente, SERVFAIL fallo. Recibido t30 TTL120 → vence t150 en modelo; t100 queda50. 
**3 (7):** ID 0x1234=4660, flags 0x8180 QR/RD/RA, pregunta A IN 1,1, un RR, c00c apunta a 12, TTL 0x12c=300, RDATA c000020a .10 (PCAP .20); EDNS permite anunciar carga UDP, TC conduce a TCP en caso habitual, TCP usa prefijo largo. DNSSEC valida datos firmados/cadena; DoH canal TLS hacia resolver. Test truncado `leer(muestra()[:-1])` ValueError.
**4 (7):** DISCOVER/OFFER/REQUEST/ACK, UDP67/68, relay entrega entre redes; 53 tipo, 1 máscara, 3 routers, 6 DNS, 51 lease, 58/59 timers. 7200*0,5=3600; 7200*0,875=6300. BOUND, RENEWING, REBINDING, EXPIRADA. DHCPv6 UDP546/547, DUID/IA, RA para gateway, SLAAC autoconfigura; RFC9915 obsoleta 8415. 

## C (25)
**1 (7):** método + target + versión CRLF, campos + CRLF, línea vacía; respuesta status y campos, Content-Length=2 para OK. HEAD declara largo posible GET sin cuerpo. 404 no encontrado/no divulgado, 405 método no admitido y Allow, 502 respuesta upstream inválida/fallo según proxy, 504 espera upstream. 
**2 (6):** safe lectura prevista, idempotente efecto repetido estable; POST firma no repetir sin clave/estado transaccional y autorización. ETag y If-None-Match pueden producir 304 (no contenido), no-cache exige revalidar, no-store instruye no almacenar, no garantía de limpieza de logs. Aislar tenant y recursos. 
**3 (6):** DNS → TCP → TLS → HTTP en conexión nueva típica. TLS autentica servidor según validación, protege confidencialidad/integridad en tramo, SAN nombre, SNI indica nombre de servidor, ALPN protocolo. Si TLS termina en proxy, upstream es salto independiente; observar 401 = respuesta HTTP con autenticación requerida/fallida, no certifica permiso. No deshabilitar validación. 
**4 (6):** h2 frames multiplexados sobre TCP, h3 sobre streams QUIC/UDP con TLS integrado. Packet number identifica paquete en su espacio, stream offset posición de bytes. 64 varint 4040. HOL falta A0 bloquea bytes TCP siguientes, B puede avanzar en QUIC si recibidos y dependencias disponibles. No elimina pérdidas/congestión; 0-RTT replay riesgo, no asegurar firma/replay. UDP 443 por sí solo no verifica h3.

## D (25)
**1 (9):** 24+208+974=1206, 13; DNS RDATA 192.0.2.20, TTL300; 6 seq1001, 69 bytes→1070; 8 seq5001, 85→5086; FIN B5086→5087, A1070→1071. ACKs bruto; puerto DNS UDP53, HTTP TCP80. IPv4 TCP UDP sumas válidas según tests. Predicciones `dns` 1/2, `tcp.flags.syn == 1` 3/4, `tcp.len > 0` 6/8, `http.response.code == 200` 8 con disector correcto. No afirmar rendimiento por timestamp ficticio.
**2 (7):** diferencias 8,30,40,200,20; total298, TTFB acumulado278 ms. Después TLS 200 incluye red, espera/proceso/dependencias; validar métricas proxy y app. Arquitectura ejemplo: usuario→proxy autorizado HTTPS TCP443/QUIC UDP443 según diseño; proxy→API canal interno según política; API→DB/RAG con identidad y permisos mínimos/red privada; gestión separada; DNS de contexto. No asignar reglas reales.
**3 (5):** hipótesis backend espera DB, pool saturado, red interna lenta/timeout proxy desalineados; evidencia tiempos upstream, logs con correlación de mismo ID, métricas DB/estado operación. No abrir DB ni retry POST a ciegas; consultar estado por procedimiento autorizado. 
**4 (4):** suite exit0 y conteo, versión, nueva prueba de frontera (ej. QUIC valor 16383→2 bytes, 16384→4; DHCP lease t1−1 vs t1; latencia no finita), limitación. No penalizar no disponer de disector.

**Rúbrica general:** puntaje completo cuando responde concepto, cálculo/evidencia y límite exigidos; parcial si concepto correcto sin demostración suficiente; cero si no responde o inventa resultado. Corrige antes de avanzar confusiones críticas como DNS cifrado = DNSSEC, UDP sin estado = QUIC sin estado, ACK TCP = commit, puerto = autorización, HEAD cuerpo igual a GET o TTL = propagación instantánea.
