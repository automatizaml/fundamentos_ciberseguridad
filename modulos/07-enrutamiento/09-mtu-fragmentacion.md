# 7.9 — MTU, PMTU, fragmentación y encapsulación

[Índice](README.md) · [Anterior](08-icmp.md) · [Siguiente](10-ping-traceroute.md)

**Objetivos:** calcular presupuestos de tamaño y fragmentación IPv4, explicar IPv6/PMTUD, diagnosticar casos donde una conexión pequeña funciona y una transferencia grande se detiene.

## 1. MTU vs MSS vs tamaño de trama

MTU de interfaz IP es el mayor paquete IP que el enlace transporta sin fragmentación en condiciones de esa interfaz; no tamaño total de trama física. Ethernet habitual MTU IP1500; cabecera Ethernet14 + IP1500 + FCS4 =1518 bytes sin VLAN/preamble/IFG. VLAN añade 4 bytes a trama, no necesariamente reduce MTU IP en equipos compatibles. Túneles agregan overhead IP/UDP/seguridad y suelen reducir presupuesto de paquete interior. NIC offload GSO/TSO/GRO altera observaciones de tamaños y checksums en host, no confundir con cable.
MSS TCP es máximo de datos de segmento anunciado recibir según reglas; no MTU. Opciones, extensiones, encapsulación y PMTU afectan tamaño efectivo. TCP segmenta flujo, UDP conserva datagramas; tamaño excesivo puede fragmentar/perderse.

| MTU efectiva | IP base | Transporte base | Datos máximos elementales |
|---:|---:|---:|---:|
| 1500 | IPv4 20 | TCP 20 | 1460 |
| 1500 | IPv4 20 | UDP 8 | 1472 |
| 1500 | IPv6 40 | TCP 20 | 1440 |
| 1500 | IPv6 40 | UDP 8 | 1452 |
| 1400 | IPv4 20 | TCP 20 | 1360 |
| 1400 | IPv6 40 | UDP 8 | 1352 |

Cálculo 1500−20−20=1460, sin opciones. Túnel hipotético consume 60 bytes en PMTU1500, máximo IP interior1440, IPv4+TCP elemental1400. Overhead real depende protocolo/cifrado/alineación/stack y familia exterior; no copiar 60 como universal. MSS clamp puede ajustar anuncio TCP según diseño, no arregla UDP ni sustituye PMTUD. No cambiar MSS o MTU en producción a ciegas.

## 2. Fragmentación IPv4

Campos relevantes: Total Length (16 bits, cabecera + payload), Identification (16), flags (reservado, DF, MF), Fragment Offset (13 bits en unidades de **8 octetos**). DF=Don't Fragment; MF=More Fragments. Cada fragmento sin opciones tiene cabecera propia, Total Length ajustado, misma identificación y flujo base pertinente, offset relativo al comienzo de **payload IP original**, MF salvo último. Los fragmentos no últimos deben tener carga múltiplo de 8. Reensamblado en destino; faltar uno impide entregar datagrama completo. No transmitir fragmentos artificiales. Modelo solo calcula tamaños/offset, no reensamblaje ni overlaps/opciones.

Ejemplo payload3000, cabecera20, MTU1400. Presupuesto carga1380; no último floor(1380/8)*8=1376.
| Nº | Datos | Offset bytes | Campo offset/8 | Total IP | MF |
|---:|---:|---:|---:|---:|---:|
| 1 | 1376 | 0 | 0 | 1396 | 1 |
| 2 | 1376 | 1376 | 172 | 1396 | 1 |
| 3 | 248 | 2752 | 344 | 268 | 0 |

Suma 3000; total IP 3060, overhead extra40 respecto al original3020. Offset172 no es longitud172. Con DF=1 y enlace MTU1400, router descarta y, cuando procede, retorna ICMP tipo3 código4 con MTU siguiente. No todos dispositivos generan/entregan error según reglas y pérdida. 
Fragmentación añade complejidad: non-initial fragment no contiene header TCP/UDP; reensamblar requiere recursos y timers; filtros deben tratar fragmentación consistentemente; fragmentos perdidos elevan probabilidad de fallo total. Minimizar dependencia de fragmentación. No practicar fragmentación anómala o bypass de filtros.

## 3. IPv6

IPv6 cabecera base40, Payload Length no incluye cabecera base y puede abarcar extensiones. Routers IPv6 no fragmentan paquetes que reenvían; si muy grande, descartan y envían ICMPv6 Packet Too Big con MTU32 bits cuando corresponde. Origen puede usar Fragment Header bajo reglas IPv6 si necesita fragmentar; router no agrega en tránsito. MTU mínimo de enlace IPv6 1280; medios con límite inferior deben proporcionar adaptación específica. No interpretar “todo datagrama IPv6 debe ser 1280” ni “no hay fragmentación”. PMTU varía y reportes <1280 tienen reglas normativas especiales.

## 4. Path MTU Discovery

PMTU mínima MTU relevante del camino, puede diferir por sentido, familia, ECMP o cambio de ruta. PMTUD clásico IPv4 utiliza DF y errores ICMP Fragmentation Needed; origen reduce tamaño estimado. IPv6 utiliza Packet Too Big. No confundir Echo con mensajes de PMTU. Si error se filtra, emisor puede continuar enviando paquetes grandes perdidos; handshake/pequeños mensajes funcionan pero subida grande y TLS se atascan por retransmisiones/timeouts (black-hole PMTU). Otros fallos posibles: app, límite body proxy, DB, pérdida general; no diagnosticar por tamaño sin evidencia.

DPLPMTUD (Datagram Packetization Layer PMTU Discovery, RFC8899) usa sondeos/confirmaciones en capa packetization para determinar tamaños entregables bajo mecanismos del protocolo, evita dependencia exclusiva de ICMP. QUIC tiene requisitos de tamaño de datagrama y manejo PMTU según norma; no ajustar parámetros sin soporte. PLPMTUD y PMTUD clásico pueden complementarse. La práctica calcula MTU y error artificial, no realiza sondeos activos ni detecta PMTU real.

## 5. Diagnóstico por evidencia

Caso API de documentos: login JSON pequeño responde, carga PDF espera tras migración VPN. Hipótesis MTU de túnel menor, ICMP error filtrado o retorno asimétrico; también upload límite HTTP413, proxy timeout, I/O backend. Evidencia:
- Interfaz/namespace y MTU local en ambos extremos, overhead túnel según configuración autorizada.
- Captura autorizada futura acotada (aquí solo fixture) para IP DF, errores tamaño, retransmisiones y tamaños.
- Logs proxy/app (status413/504, tamaño permitido, operación), métricas TCP, plazo por fase.
- Política ICMP apropiada, no abrir todo ni bloquear indiscriminadamente.
- Pruebas no producción con tamaños y camino definidos, cambios reversibles. No enviar grandes volúmenes a terceros.

**Práctica:** [07-D](laboratorios/07D-reenvio.md), [07-I](laboratorios/07I-pcap.md), [07-J](laboratorios/07J-mtu.md). **Fuentes:** R47, R49, R86, R87.
