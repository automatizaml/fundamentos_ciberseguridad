# 5.1 — Modelos OSI y TCP/IP

[Índice](README.md) · [Siguiente](02-medios-topologias.md)

**Objetivo:** explicar qué problema resuelve cada capa, seguir un mensaje desde aplicación hasta enlace y evitar atribuir seguridad a una sola capa.

## De dos aplicaciones a una red

SAD tiene un portal de usuarios y un servicio de archivos. Un mensaje que sale del proceso Python se convierte en datos que el sistema operativo entrega a interfaces y protocolos. El receptor debe interpretar tanto esos datos como información de entrega (direcciones, identificadores, longitudes). El módulo 04 trabajó un protocolo de mensajes entre sockets conectados localmente. Una red agrega varias responsabilidades: transportar señales en medios, entregar una trama en enlace, identificar destino lógico, ofrecer comunicación extremo a extremo y expresar operaciones de aplicación.

Un modelo por capas permite razonar sobre esas responsabilidades, no exige que todo protocolo se ajuste a siete componentes independientes. OSI (ITU-T X.200) es un modelo de referencia de siete capas; la arquitectura de Internet usa capas relacionadas pero no una equivalencia exacta.

| OSI | Responsabilidad simplificada | Ejemplo |
|---|---|---|
| 7 Aplicación | Semántica del servicio | HTTP, DNS |
| 6 Presentación | Representación y transformación | Codificación, formatos, parte de funciones TLS |
| 5 Sesión | Organización del diálogo | Mecanismos de sesión y negociación según aplicación |
| 4 Transporte | Comunicación extremo a extremo | TCP, UDP |
| 3 Red | Direccionamiento y entrega entre redes | IPv4, IPv6 |
| 2 Enlace | Entrega dentro de enlace/dominio lógico | Ethernet, VLAN |
| 1 Física | Señales y medio | Cable, fibra, radio |

La arquitectura TCP/IP descrita en RFC 1122 distingue responsabilidades de enlace, Internet y transporte, con aplicación descrita por la arquitectura general. Se suele enseñar 4 capas, o 5 si se separa física de enlace.

```mermaid
flowchart LR
  subgraph OSI["OSI: 7 capas"]
    O7[Aplicación]
    O6[Presentación]
    O5[Sesión]
    O4[Transporte]
    O3[Red]
    O2[Enlace]
    O1[Física]
  end
  subgraph TCP["Internet: esquema didáctico"]
    A[Aplicación]
    T[Transporte]
    I[Internet]
    E[Enlace y medio]
  end
  O7 --> A
  O6 --> A
  O5 --> A
  O4 --> T
  O3 --> I
  O2 --> E
  O1 --> E
```

Las líneas representan aproximaciones de funciones, no equivalencia normativa. TLS protege flujos según protocolo y configuración; no es correcto asignar todos sus componentes de manera exclusiva a una sola capa OSI. QUIC integra transporte con mecanismos criptográficos sobre UDP; se estudia luego.

## Encapsular y desencapsular

Una aplicación puede generar bytes "SAD-IPv4". UDP añade cabecera (puertos, longitud, checksum). IPv4 añade origen/destino, TTL, identificador de protocolo y otros campos. Ethernet transmite una trama que identifica el tipo de carga y direcciones del enlace. El receptor interpreta la secuencia en orden conforme al tipo de cabecera.

| Dato conceptual | Nombre habitual | Identificadores relevantes |
|---|---|---|
| Datos aplicación | Mensaje | formato y operación |
| Transporte | Datagramas UDP/segmentos TCP | puertos |
| IP | Paquete/datagrama IP | IP, protocolo/siguiente cabecera |
| Enlace | Trama | MAC, EtherType, tag VLAN |
| Medio | Señales | temporización, codificación física |

No toda captura incluye todas las cabeceras. El preámbulo y FCS Ethernet pueden no aparecer en capturas de host. Una captura de loopback puede usar otro link type; no exijas siempre MAC.

## Seguridad por capas

Confidencialidad de aplicación no equivale a invisibilidad de metadatos de red. Aunque HTTPS proteja contenido, determinados metadatos y volumen pueden seguir observables según contexto. Una VLAN separa dominios de enlace, no autentica solicitudes de API. Un firewall controla tráfico conforme a reglas, no valida automáticamente quién puede consultar un documento. Los controles deben corresponder al riesgo y su eficacia comprobarse en límites definidos.

Ejemplo: un proceso de portal puede abrir una conexión hacia base de datos dentro de una zona autorizada; si el usuario web solicita datos de otro tenant, la autorización del registro debe controlarse en la aplicación/DB. La red limita comunicación, no conoce necesariamente el significado de ese dato.

## Consolidar

En [05-A](laboratorios/05A-topologia.md) dibuja origen y destino; identifica qué campos cambian al atravesar un router y qué no necesariamente cambia. Justifica por qué ping funcional no es prueba de salud HTTP ni acceso legítimo.

**Fuentes:** R44, R47 y R49 en [referencias](../../docs/referencias.md).
