# 7.8 — ICMPv4 e ICMPv6: cabeceras, errores y diagnóstico

[Índice](README.md) · [Anterior](07-cgnat-ipv6.md) · [Siguiente](09-mtu-fragmentacion.md)

**Objetivos:** leer mensajes Echo y errores, interpretar tipo/código, checksum y cita del paquete original; distinguir control de red de transporte y reconocer límites de ping.

## 1. ICMP no es TCP o UDP

ICMP (Internet Control Message Protocol) forma parte de IP, no un servicio de aplicación con puertos. ICMPv4 se identifica en IPv4 por número de protocolo 1; ICMPv6 por Next Header 58, según extensiones. Informa determinados errores/condiciones y provee mensajes informativos. No entrega confirmación fiable universal de errores: mensajes pueden perderse, filtrarse o limitarse; algunos paquetes no deben provocar otros errores ICMP para evitar cascadas (reglas de RFC, p. ej. errores a errores, multicast/broadcast con excepciones específicas, fragmentos en determinados casos). 

Formato base ICMP tipo/código/checksum, luego campos según tipo:
```text
offset 0 Type (8)
offset 1 Code (8)
offset 2 Checksum (16)
offset 4–7 campos específicos (Echo ID/Sequence, reservado, MTU, etc.)
offset 8 ... datos o cita según mensaje
```

Echo request/reply (v4 tipo8/0 código0, v6 tipo128/129 código0) transportan Identificador y número secuencia de 16 bits, datos de solicitud replicados según protocolo. Herramientas pueden comparar ID/sec, origen, contenido y tiempos. No es handshake ni socket TCP; ping puede usar raw sockets/ICMP datagram sockets u OS-specific API con permisos. No hace falta “abrir puerto ping”; política distingue tipo/código/alcance/dirección. 

| IPv4 tipo/código representativo | Significado |
|---|---|
| 0/0 | Echo Reply |
| 8/0 | Echo Request |
| 3/0 | Destination Unreachable, network unreachable |
| 3/1 | Host unreachable |
| 3/3 | Port unreachable (frecuente UDP sin receptor) |
| 3/4 | Fragmentation needed and DF set; next-hop MTU en campo |
| 3/13 | Administratively prohibited |
| 5/varios | Redirect (optimización de ruta en condiciones definidas) |
| 11/0 | TTL excedido en tránsito |
| 11/1 | Tiempo de reensamblado excedido |
| 12/varios | Parameter Problem |

IPv4 Source Quench (tipo4) obsoleto, no mecanismo recomendado de congestión; TCP tiene control propio y señales ECN. No generar Redirects ni alterar configuración, solo clasificación conceptual. 

| IPv6 tipo/código representativo | Significado |
|---|---|
| 1/0 | Destination Unreachable, no route |
| 1/1 | Comunicación administrativamente prohibida |
| 1/3 | Address unreachable |
| 1/4 | Port unreachable |
| 2/0 | Packet Too Big, MTU de 32 bits |
| 3/0 | Hop Limit exceeded in transit |
| 3/1 | Reassembly time exceeded |
| 4/varios | Parameter Problem |
| 128/0, 129/0 | Echo Request/Reply |
| 133,134 | Router Solicitation/Advertisement (ND) |
| 135,136 | Neighbor Solicitation/Advertisement (ND) |
| 137 | Redirect IPv6 |

ICMPv6 tipos 0–127 errores, 128–255 informativos (regla general de RFC4443). ND es conjunto de funciones ICMPv6, no ARP encapsulado. RA y ND son relevantes para descubrimiento, autoconfiguración y rutas; validar alcance y controles de red de forma específica.

## 2. Checksum

ICMPv4 checksum de complemento a uno cubre mensaje ICMP (no pseudoheader IP). Suma palabras de 16 bits big-endian, rellena byte cero para cálculo si largo impar, propaga carry, complementa. Validación al sumar mensaje con campo checksum debería dar complemento cero, si no se alteró. ICMPv6 sí recibe pseudoheader IPv6 (src 16 bytes, dst 16, longitud 32 bits, tres octetos cero, Next Header=58) más mensaje ICMPv6. Cambiar dirección IPv6 modifica validación. Checksum detecta ciertos errores accidentales, no firma/MAC criptográfico/identidad. En capturas NIC offload puede afectar observación de checksums en general.

Ejemplo offline packet ICMPv4:
```text
08 00 ce f4 00 07 00 01 53 41 44 2d 44 45 4d 4f
```
tipo 8, código 0, checksum 0xcef4, ID 0007, secuencia 0001, payload ASCII SAD-DEMO (8 bytes). Longitud ICMP 16; IP4 base +16=36; Ethernet 14+36=50, padding a 60 sin FCS en fixture. Cambiar un byte de payload en memoria altera checksum. ICMPv6 del ejemplo usa 2001:db8:7::1 y ::2 para calcular pseudoheader, bytes y checksum distintos. No enviar estos bytes a ninguna red. 

## 3. Mensajes de error citan causa

ICMPv4 tradicional cita cabecera IP y primeros 8 bytes de contenido del paquete original como mínimo clásico (extensiones/implementaciones pueden incluir más), permitiendo identificar flujo/protocolo en contextos. ICMPv6 incluye parte del paquete invocador tanto como sea posible sin exceder mínimo IPv6 de MTU conforme a RFC, reglas de excepción. No tratar cita como paquete completo: original total length puede ser mayor que bytes citados (normal). Header variable IHL IPv4 y extensiones IPv6 complican llegar al transporte, fragmentos pueden no incluir puertos. Un error ICMP no es declaración autenticada; validar asociación con flujo/estado y coherencia, especialmente PMTU y seguridad. No confiar en cualquier dirección/código sin contexto.

En fixture 07-I: Echo request de A a D (ejemplo otra red) TTL1; R envía ICMP Time Exceeded con cita de 28 bytes (20 IP +8 de ICMP original). A puede correlacionar ID7 sec2 si analiza cabecera citada. Otra trama UDP con IPv4 total1428, DF=1, MTU ficticia salida1400; R responde ICMPv4 tipo3 código4 con Next-Hop MTU1400 y cabecera+UDP citados. No equivale a medida PMTU real.

## 4. Qué permite y qué no permite ping

Ping mide intercambio Echo; estadísticas suelen incluir enviados, recibidos, pérdida observada y RTT ida+vuelta. RTT no es tiempo de ida independiente ni necesariamente RTT de TCP; latencia puede incluir colas y prioridad de ICMP. Pérdida Echo no prueba caída servicio: política de filtrado o rate limit puede descartarlo mientras TCP funciona. Reply no prueba puerto HTTP ni privilegios. Un ICMP Port Unreachable indica observación para datagrama citado, no prueba toda política de puerto y puede venir de firewall/gateway. No usar ping para inventario ni enviar paquetes a terceros. En este módulo, ping se documenta para **solo loopback propio** y opcional si instalado/permisos; los modelos offline no requieren raw privileges.

**Práctica:** [07-H](laboratorios/07H-icmp.md) y [07-I](laboratorios/07I-pcap.md). **Fuentes:** R77, R78, R86, R94.
