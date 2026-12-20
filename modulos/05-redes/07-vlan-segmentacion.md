# 5.7 — VLAN y segmentación de enlace

[Índice](README.md) · [Anterior](06-ipv6.md) · [Siguiente](08-encapsulacion-pcap.md)

**Objetivo:** explicar dominios VLAN, tratamiento de etiquetas y relación con políticas interred; comprobar aislamiento de reenvío en una simulación.

## VLAN como dominio lógico

IEEE 802.1Q describe mecanismos de puentes y redes VLAN. Un switch puede mantener dominios de enlace separados, de manera que estaciones en VLAN diferentes no compartan directamente difusión de ese dominio, aunque estén en el mismo hardware. El identificador VID es de 12 bits; 1–4094 representan identificadores utilizables según configuración/estándar; 0 indica etiqueta de prioridad sin VID de VLAN asignado por ese campo, 4095 reservado. El VID no es dirección IP ni determina automáticamente un prefijo. Se puede diseñar más de un prefijo en una VLAN, pero una práctica habitual simple es un prefijo IP por segmento de capa 3.

## Access y trunk

Un puerto denominado access suele pertenecer a una VLAN para tráfico de extremo, y presentar tramas sin etiqueta a ese extremo según configuración. Un trunk transporta más de una VLAN y emplea etiquetado 802.1Q según política. Algunos entornos usan VLAN nativa/PVID para tráfico sin tag. Comportamiento exacto de aceptación, etiquetado, prioridad y nativa dependiente de equipo/perfil. No supongas que todos los switches manejan igual puertos tagged/untagged. 

En el modelo didáctico se define explícitamente:
- P1 y P2 son access VLAN 10, P3 access VLAN 20.
- P4 troncal solo 10 y 20, sin tráfico untagged.
- El modelo rechaza tag en access y VLAN no incluida en troncal; no reproduce todas las alternativas IEEE o fabricante.
- Destinos simbólicos de tabla estática: portal en P2/VLAN10, datos en P3/VLAN20.

```mermaid
flowchart LR
    A[P1 acceso VLAN 10] --- S[Switch]
    B[P2 acceso VLAN 10] --- S
    C[P3 acceso VLAN 20] --- S
    S --- T[P4 troncal etiquetas 10 y 20]
```

Si A genera broadcast, el modelo replica a P2 sin tag y P4 con VID 10; P3 queda excluido. Una trama unicast conocida de VLAN 10 dirigida a portal solo va a P2. Si se desconoce destino, se replica dentro de VLAN elegible, no a VLAN20. El modelo no aprende MAC reales, no gestiona loops/STP, no configura interfaces ni transmite paquetes.

## Segmentación y firewall

Una VLAN no cifra ni autentica. Para que VLAN10 se comunique con VLAN20 normalmente se necesita función de capa 3 (router, interfaz virtual de switch, firewall). Establece política explícita. Ejemplo:
| Origen | Destino | Operación esperada | Política conceptual |
|---|---|---|---|
| Usuarios | Portal | solicitud web autorizada | permitir ámbito definido |
| Portal | DB | conexión de aplicación aprobada | permitir mínimo |
| Usuarios | DB | conexión directa | denegar por defecto |
| Admin | Gestión | operaciones administrativas autorizadas | restringir y auditar |
| Backup | Datos | lectura/recuperación según diseño | permitir flujo necesario |

Esta matriz no implementa firewall; se verifica con pruebas concretas en entorno autorizado posteriormente. La seguridad requiere políticas de enrutamiento y filtrado, identidad, autorización y monitoreo. Un trunk configurado con lista incorrecta, endpoint colocado en segmento equivocado o cruce interred permisivo puede invalidar diseño. Antes de cambios, conserva diagrama, configuración revisada, acceso alternativo y rollback; no ejecutes configuración VLAN en producción con instrucciones de referencia.

## Entornos virtuales

Un VPS compartido puede tener redes virtuales/segmentos gestionados por proveedor. Un contenedor usa bridge e interfaces virtuales según red configurada; no siempre expresa un tag VLAN visible dentro del contenedor. La frontera de tenant depende también de proveedor, hipervisor y políticas. No asumas que Docker bridge equivale a una VLAN física o una red de seguridad aislada.

**Práctica:** [05-E](laboratorios/05E-vlan.md). Predice puertos de salida y etiquetas. Añade una prueba negativa de VLAN 30; verifica que ningún puerto fuera de VLAN sea elegible. No se configura un switch real.

**Fuentes:** R51, R45, R44 y R56.
