# 5.4 — ARP y vecinos del siguiente salto

[Índice](README.md) · [Anterior](03-ethernet.md) · [Siguiente](05-ipv4-cidr.md)

**Objetivo:** explicar cómo el host resuelve una dirección IPv4 asociada al siguiente salto y cómo interpretar una discrepancia sin confundirla con una intrusión demostrada.

## Por qué existe ARP

IPv4 usa direcciones lógicas. En un enlace Ethernet, para entregar un paquete IP a otro extremo se requiere una dirección de enlace. ARP relaciona direcciones de protocolo IPv4 con direcciones MAC de vecinos en el enlace. El sistema decide primero qué ruta utilizar y qué siguiente salto corresponde. Si la ruta indica destino directamente conectado, busca MAC del destino; si se usa gateway, busca MAC del gateway, no la del destino remoto. La tabla de rutas se abordará en módulo 07.

Ejemplo ficticio: origen 192.0.2.10, destino 192.0.2.11, ambos dentro de prefijo 192.0.2.0/24 y dominio de enlace común. Si no hay resolución existente, el host normalmente emite pregunta ARP de difusión para la IP objetivo; el propietario puede contestar con asociación. El host conserva información en caché temporal según implementación.

```mermaid
sequenceDiagram
    participant A as Host demo .10
    participant LAN as Dominio de enlace
    participant B as Host demo .11
    A->>LAN: Pregunta ARP por 192.0.2.11
    LAN->>B: Difusión dentro del enlace
    B-->>A: Respuesta: MAC de .11
    A->>B: Paquete IP en una trama Ethernet
```

El intercambio en diagrama es lógico; pueden aparecer anuncios, resolución previa, proxy ARP, estados de vecinos y otras variantes. ARP viaja directamente sobre enlace (EtherType 0x0806), no dentro de un datagrama IPv4; el destino MAC de una solicitud Ethernet convencional es broadcast, pero el campo de hardware objetivo del ARP puede ser ceros si se desconoce.

## Campos de ARP Ethernet/IPv4

| Campo | Tamaño bytes | Ejemplo |
|---|---:|---|
| HTYPE, PTYPE | 2 + 2 | 1 y 0x0800 |
| HLEN, PLEN | 1 + 1 | 6 y 4 |
| OPER | 2 | 1 solicitud; 2 respuesta |
| SHA, SPA | 6 + 4 | MAC e IPv4 remitente |
| THA, TPA | 6 + 4 | MAC e IPv4 objetivo |

Total 28 bytes para ese caso. La cabecera Ethernet tiene sus propios MAC origen/destino, distintos conceptualmente de campos ARP.

## Caché no es inventario

Una salida ip neigh, arp -a o Get-NetNeighbor muestra vecinos visibles desde ese entorno e instante. Puede faltar un vecino porque no se ha comunicado, la entrada expiró, hay restricciones o se observa otra interfaz. No prueba ausencia de un equipo. Los estados de cache pueden indicar resolución incompleta, vieja o fallida. En IPv6 se usa Neighbor Discovery (módulo 5.6), no ARP.

ARP no autentica inherentemente la asociación. Cambios inesperados podrían deberse a reemplazo de NIC, HA, movilidad, configuración incorrecta o actividad no autorizada. Comparar con una referencia aprobada produce alertas de revisión, no diagnóstico definitivo de ataque. Para investigar se necesitan contexto de VLAN/interfaz/horario, configuración aprobada, inventario y evidencia adicional. No se enseña generación de asociaciones engañosas ni inyección. El programa vecinos.py solo compara listas fijas de datos ficticios y usa VLAN+IP como clave. El mismo número IPv4 en redes aisladas puede tener distintas asociaciones; no implica que un prefijo solapado sea deseable en una red que debe enrutar entre zonas.

## Consolidación

En [05-D](laboratorios/05D-vecinos.md) compara referencia y observaciones. Clasifica coincide, revisar_cambio y sin_referencia. En [05-F](laboratorios/05F-pcap.md) lee solicitud/respuesta normal sintética; describe por qué no permite inferir tráfico real del host.

**Fuentes:** R46, R50 y R56.
