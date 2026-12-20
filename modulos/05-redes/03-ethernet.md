# 5.3 — Ethernet II y direcciones MAC

[Índice](README.md) · [Anterior](02-medios-topologias.md) · [Siguiente](04-arp-y-vecinos.md)

**Objetivo:** leer los primeros bytes de una trama artificial y explicar cómo un switch selecciona puertos.

## Direcciones de enlace

La dirección MAC Ethernet de 48 bits suele mostrarse en seis octetos hexadecimales. El bit menos significativo del primer octeto distingue individual/grupo. El siguiente bit distingue administración universal/local. En los ejemplos, 02:00:00:00:00:01 tiene primer octeto 0x02: individual, administrado localmente. Es un identificador sintético, no una huella de hardware real. ff:ff:ff:ff:ff:ff es difusión Ethernet. Una MAC puede ser asignada por software/virtualización; no autentica una persona o un dispositivo fiable por sí sola.

## Trama Ethernet II

El siguiente esquema representa bytes de una captura Ethernet sin FCS, preámbulo ni intervalo entre tramas. Se conserva padding si el capturador lo entrega:

```text
Offset   0        6        12     14
        [dst:6] [src:6] [tipo:2] [carga ...] [padding]
```

EtherType de dos bytes expresa protocolo superior (p. ej., 0x0800 IPv4, 0x0806 ARP, 0x86DD IPv6). No todos los valores de ese campo representan EtherType: valores de longitud pertenecen a otro formato del estándar; el parser del módulo solo admite Ethernet II con tipo >=0x0600, y no implementa LLC/SNAP.

Con etiqueta de una VLAN:
```text
Offset   0        6        12     14      16       18
        [dst:6] [src:6] [8100:2] [TCI:2] [tipo:2] [carga ...]
```

TCI consta de PCP 3 bits, DEI 1 bit, VID 12 bits. Ejemplo 0x0014: PCP=0, DEI=0, VID=20. La función cabecera de [ethernet.py](codigo/ethernet.py) comprueba al menos 14 bytes y, para tag 0x8100, al menos 18. Devuelve offset: es un parser de cabecera, no validador exhaustivo de trama ni FCS. Excluye etiquetas apiladas, jumbo y formatos no estudiados.

## Reenvío de switch

En un modelo sencillo, el switch aprende MAC de origen y puerto en el dominio VLAN. Para un destino unicast conocido, intenta reenviar por puerto correspondiente (sujeto a configuración). Si destino desconocido, puede replicar por puertos elegibles dentro de ese dominio. Broadcast se replica en dominio de enlace. El aprendizaje está sujeto a expiración, movilidad y políticas; no es una lista de autorizaciones de aplicación.

```mermaid
flowchart TD
    A[Trama recibida] --> B[Clasificar VLAN y puerto]
    B --> C[Aprender origen si política lo permite]
    C --> D{Destino unicast conocido}
    D -->|Sí| E[Puerto elegible correspondiente]
    D -->|No / broadcast| F[Replicar dentro de dominio elegible]
```

La tabla de un switch informa asociaciones observadas, no identidad criptográfica. Un cambio legítimo de VM o equipo puede modificarla. Controles como autenticación de acceso al enlace y segmentación son complementarios; no se configurarán aquí.

## Checksum frente a FCS

Ethernet utiliza FCS (CRC) para detectar ciertos errores de transmisión a nivel de trama; no es mecanismo de autenticación. Muchos controladores descartan tramas erróneas y omiten FCS en captura. Nuestro PCAP offline define tramas sin FCS. No deduzcas error solo porque no aparece el campo.

**Práctica:** [05-B](laboratorios/05B-ethernet.md): desglosa bytes y cambia solo el valor TCI de una muestra en memoria. No se construyen ni transmiten tramas en una interfaz real.

**Fuentes:** R45, R51 y R53.
