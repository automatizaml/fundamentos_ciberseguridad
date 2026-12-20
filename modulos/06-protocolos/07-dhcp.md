# 6.7 — DHCPv4, DHCPv6 y el ciclo de configuración de red

[Índice](README.md) · [Anterior](06-dns-wire-seguridad.md) · [Siguiente](08-http-semantica.md)

**Objetivos:** explicar el problema de bootstrap, estructura BOOTP/DHCP y opciones; analizar estados, concesiones y relay; diferenciar autoconfiguración IPv6 y DHCPv6. No se ejecuta servidor ni cliente DHCP real.

## 1. ¿Cómo obtiene una máquina IP antes de tener IP?

El cliente de una LAN puede no conocer dirección propia, máscara, gateway o DNS. Una configuración manual exige inventario, evita dependencia DHCP pero con riesgo de errores y colisiones. DHCPv4 (Dynamic Host Configuration Protocol) permite entregar parámetros y, frecuentemente, arrendar IP por un intervalo. Se basa en formato BOOTP, utiliza UDP 67 servidor, UDP 68 cliente. En bootstrap inicial, cliente puede usar IP origen 0.0.0.0 y destino 255.255.255.255 (broadcast local), con entrega de enlace apropiada. No todos mensajes DHCP son broadcast: renovación puede ser unicast, opciones y estado del cliente influyen. Un relay administrado reenvía mensajes entre segmentos donde broadcast normal no cruza router; servidor puede identificar red mediante giaddr y políticas/opciones pertinentes. 

```mermaid
sequenceDiagram
 participant C as Cliente sin configuración
 participant S as Servidor autorizado
 C->>S: DISCOVER (busca configuración)
 S-->>C: OFFER (oferta)
 C->>S: REQUEST (selección/solicitud)
 S-->>C: ACK (concesión y parámetros)
 Note over C: Verifica parámetros y aplica según política
```

DORA es el recordatorio Discover–Offer–Request–ACK del caso inicial común. Puede haber varias ofertas y solo se selecciona una; no todo REQUEST es selección inicial. NAK indica rechazo/invalidación en contexto; cliente vuelve a obtener configuración según estado. DECLINE puede informar conflicto detectado, RELEASE renuncia y DHCPINFORM solicita parámetros para cliente que ya posee dirección. No realizar pruebas DORA en red doméstica o corporativa: un servidor no autorizado afecta a otros. La práctica solo lee opciones artificiales en memoria.

## 2. Estructura de mensaje DHCPv4

El encabezado BOOTP fijo tiene 236 bytes. Después sigue cookie DHCP (4 bytes 63 82 53 63) y opciones de largo variable. 

| Campo | Bytes | Función |
|---|---:|---|
| op, htype, hlen, hops | 1 cada uno | Tipo, enlace, longitud HW, saltos de relay |
| xid | 4 | Identificador de transacción |
| secs, flags | 2 cada uno | Tiempo y flags, broadcast relevante |
| ciaddr | 4 | IP cliente si ya conocida en estado pertinente |
| yiaddr | 4 | Dirección asignada/ofrecida al cliente |
| siaddr | 4 | Dirección next server en contexto de arranque |
| giaddr | 4 | Dirección relay/gateway de DHCP |
| chaddr | 16 | Dirección hardware más relleno |
| sname | 64 | Campo legado del nombre server |
| file | 128 | Campo legado de archivo de arranque |
| cookie | 4 | Identifica formato opciones DHCP |
| options | variable | Código, largo y valor; excepciones PAD/END |

xid correlaciona transacción, no autentica emisor. chaddr puede no ser identificador de cliente suficiente; opción Client Identifier puede intervenir. siaddr no es idéntico a identificador de servidor opción 54. Campo fijo y opciones pueden tener semánticas extendidas; no tratar bytes como C-string sin límite.

| Opción | Función |
|---:|---|
| 0 | PAD (sin largo ni valor) |
| 1 | Subnet mask, 4 octetos |
| 3 | Router(s), lista de IPv4 |
| 6 | DNS server(s), lista |
| 15 | Nombre de dominio |
| 50 | Requested IP address |
| 51 | Lease time, segundos |
| 53 | DHCP message type, 1 byte |
| 54 | Server identifier |
| 55 | Parameter request list |
| 58 | T1 renewal |
| 59 | T2 rebinding |
| 61 | Client identifier |
| 82 | Relay agent information en entornos gestionados |
| 255 | END (sin largo) |

Ejemplo sintético del script: 35 01 05 (0x35=53 tipo DHCP, n=1, valor 5 ACK); 01 04 ff ff ff c0 máscara /26; 03 04 c0 00 02 01 router .1; 06 04 c0 00 02 02 DNS .2; 33 04 00 00 0e 10 lease 3600 s; 3a 04 00 00 07 08 T1 1800; 3b 04 00 00 0c 4e T2 3150; ff END. El script recibe **únicamente opciones** y no construye un paquete BOOTP ni lo transmite. Verifica que no se sobrepase buffer, tipos, tamaños y fin; rechaza duplicados como decisión del modelo, no soporte de concatenación/option overload.

## 3. Concesión y tiempos

DHCP no garantiza que la IP otorgada será para siempre. En un lease de 3600 s desde ACK (t=0 simplificado):

| Tiempo t | Estado | Significado |
|---:|---|---|
| 0–1799 | BOUND | Concesión utilizable dentro de condiciones |
| 1800–3149 | RENEWING | Busca renovar con servidor de concesión |
| 3150–3599 | REBINDING | Busca renovación con servidor disponible según protocolo |
| ≥ 3600 | EXPIRADA | Debe dejar de usar dirección expirada |

T1 por defecto aproximadamente 0,5 de duración, T2 ≈0,875; servidor puede especificar, y existen variaciones/algoritmos de retransmisión, persistencia y reinicios. Un ACK válido puede renovar lease y establecer nuevos timers. INIT/SELECTING/REQUESTING ocurren antes de BOUND en adquisición inicial; INIT-REBOOT verifica dirección conocida tras reinicio. El modelo temporal solo representa lease confirmado sin nuevas respuestas, no implementa máquina cliente completa. Dirección estática fuera de pool o reserva administrada no es lo mismo que lease dinámico; documentar inventario, confidencialidad de identificadores y conflictos.

## 4. DHCPv6 frente a SLAAC

IPv6 link-local suele permitir comunicación local inicial; ND y Router Advertisement (RA) participan en descubrimiento de router y prefijos. SLAAC construye direcciones según anuncios y reglas. DHCPv6 es mecanismo distinto: puertos UDP 546 cliente, 547 servidor/relay; puede usar Solicit, Advertise, Request, Reply (Rapid Commit puede reducir mensajes), Renew/Rebind/Release/Information-request. Utiliza transaction ID de 24 bits, opciones con código y longitud de 16 bits, DUID y asociaciones de identidad IA; IA_NA para direcciones, IA_PD para prefijos delegados. Relay-forward/reply tienen estructura distinta. DHCPv6 no es DHCPv4 con direcciones más largas; normalmente gateway por RA, no por DHCPv6 estándar. RA indica condiciones, incluyendo bits M/O relacionados con configuración gestionada/otros parámetros; hosts y políticas pueden interpretar de manera distinta. DNS puede anunciarse por mecanismos pertinentes (RDNSS en RA o DHCPv6). 
**Actualización normativa importante:** RFC 9915, enero de 2026, reemplazó RFC 8415 y aclaró/actualizó funciones de DHCPv6; para diseño actual consultar texto y erratas, no seguir tutoriales que solo referencian 8415.

## 5. Seguridad y diagnóstico defensivo

DHCP requiere confianza operativa en red local: ofertas inesperadas, router/DNS incorrectos o pool agotado pueden causar interrupción. Controla quién sirve DHCP, relay autorizado, DHCP snooping con puertos confiables según diseño y tecnología, segmentación, protección RA/ND cuando sea compatible, inventario de concesiones y alertas (sin recoger identificadores de más). Un fallo puede ser simplemente pool lleno, relay ausente, VLAN incorrecta, enlace caído o expiración. 
- IP autoasignada link-local IPv4 (169.254/16) puede indicar incapacidad de obtener DHCP bajo ciertos clientes y configuración; no es prueba exclusiva.
- Si IP/máscara parecen correctas pero DNS falla, revisa parámetros de lease y resolutor efectivo.
- Si una máquina no puede llegar gateway, separa problema de VLAN/enlace, dirección, rutas, caché y política.
- Un host con IP válida no está autenticado para aplicación; validar identidad/autorización por capa.
- No renovar/liberar leases de una máquina de producción como primera acción, podría cortar acceso (especialmente SSH/RDP). En este módulo solo consultar configuración y simular.
 
**Práctica:** [06-F](laboratorios/06F-dhcp.md). **Fuentes:** R50, R67, R68.
