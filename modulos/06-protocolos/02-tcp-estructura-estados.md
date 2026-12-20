# 6.2 — TCP por dentro: cabecera, números de secuencia y estados

[Índice](README.md) · [Anterior](01-transporte-sockets.md) · [Siguiente](03-tcp-fiabilidad.md)

**Objetivos:** decodificar una cabecera, seguir handshake, datos y cierre mediante aritmética de secuencias; interpretar estados de un socket sin confundirlos con la seguridad de aplicación.

## 1. Contrato del protocolo

TCP (Transmission Control Protocol) proporciona un flujo de bytes bidireccional, fiable y ordenado mientras mantiene una conexión. Fiable significa que el protocolo intenta detectar pérdidas y retransmitir; no promete que una operación de negocio llegue a completarse ni que sea posible entregar información durante una falla permanente. No conserva fronteras de send: el receptor observa un flujo. El SO puede dividir, agrupar y retransmitir bytes en segmentos de tamaño variable. No cifra ni autentica por sí mismo. Un checksum cubre cabecera, datos y pseudoheader IP; detecta ciertos errores, no es MAC criptográfico.

## 2. Cabecera en bytes (orden de red, big-endian)

```text
bits      0              15 16             31
0         puerto origen   | puerto destino
4         número de secuencia (32 bits)
8         número de acuse (32 bits)
12        offset/reservado | flags | ventana (16)
16        checksum         | puntero urgente
20        opciones y relleno (si offset > 5)
4*offset  datos (longitud inferida de IP)
```

La posición a la izquierda es offset en bytes desde el inicio TCP. La cabecera base mide 20 bytes; el data offset es un campo de 4 bits en unidades de palabras de 32 bits. Valor 5 → 20; 8 → 32; 15 → 60. Restar largo de cabecera IP y TCP de la longitud IP permite calcular carga TCP en una trama sin fragmentación; captura truncada, opciones, IPv6 y extensiones requieren tratamiento particular. No hay campo de longitud total TCP equivalente al largo UDP.

| Campo | Tamaño | Interpretación |
|---|---:|---|
| Source/destination port | 16+16 bits | Demultiplexación |
| SEQ | 32 | Posición del primer byte (o ISN al SYN) |
| ACK | 32 | Próximo número esperado cuando ACK activo |
| Data offset | 4 | Largo en palabras de 4 bytes |
| Flags | bits de control | Ver tabla siguiente |
| Window | 16 | Ventana de recepción anunciada, escala negociada aparte |
| Checksum | 16 | Suma de complemento a uno de pseudoheader/segmento |
| Urgent pointer | 16 | Campo asociado a URG |
| Options | 0–40 bytes | MSS, SACK permitido, timestamps, window scale, etc. |

Flags más empleados, en el octeto de control base:

| Bit hexadecimal | Nombre | Significado |
|---:|---|---|
| 0x01 | FIN | No más datos en este sentido |
| 0x02 | SYN | Sincronizar secuencia, establecimiento |
| 0x04 | RST | Abortar/rechazar según estado y reglas |
| 0x08 | PSH | Solicitar entrega pronta; no delimita mensajes |
| 0x10 | ACK | Campo de acuse significativo |
| 0x20 | URG | Puntero urgente significativo |
| 0x40 | ECE | Señal ECN según fase |
| 0x80 | CWR | Indicación de reducción de ventana de congestión ECN |

No implementar una pila TCP casera a partir del lector: tratamiento de opciones, estados, secuencias, extensiones y validación requiere norma y código de kernel probado. El ejemplo offline acepta las opciones como bytes opacos y **no verifica checksum**; el generador PCAP sí lo calcula con pseudoheader.

## 3. Three-way handshake

Cada dirección del flujo posee espacio de secuencia independiente módulo 2^32. A tiene ISN 1000, B 5000; valores pequeños para enseñar, no valores de producción. SYN y FIN consumen una posición aunque no lleven carga; ACK puro no. La suma modular evita desbordamiento de 32 bits. Comparar orden relativo cerca de wrap requiere aritmética de ventanas, no simplemente mayor/menor entero. El ACK suele ser acumulativo: se han recibido bytes anteriores al número indicado, no todos los bytes que pudieron haber llegado fuera de orden.

```mermaid
sequenceDiagram
 participant A as Cliente A
 participant B as Servidor B
 A->>B: SYN SEQ 1000
 B->>A: SYN ACK SEQ 5000 ACK 1001
 A->>B: ACK SEQ 1001 ACK 5001
 A->>B: 120 bytes SEQ 1001 ACK 5001
 B->>A: ACK SEQ 5001 ACK 1121
```

A inicia con SYN anunciando su secuencia. B responde con su SYN y ACK a 1001. A acusa 5001. B recibe el ACK final, conexión establecida bajo las condiciones pertinentes. El cliente puede incluir datos con el ACK final en casos reales, y algunas extensiones permiten flujos distintos; este es el caso elemental. El handshake negocia parámetros/mantiene estado, no comprueba identidad criptográfica.

Si A envía 120 bytes comenzando en 1001, ocupa secuencias 1001...1120, próximo 1121. B, sin carga, sigue con SEQ 5001. ACK 1121 no asegura que B haya escrito esos datos en disco ni completado transacción: es confirmación de transporte. Una operación de firma digital requiere respuesta de aplicación validada, persistencia y reglas de negocio.

## 4. Cierre normal, half-close, reset

```mermaid
sequenceDiagram
 participant A as Cliente A
 participant B as Servidor B
 A->>B: FIN ACK SEQ 1121 ACK 5001
 B->>A: ACK SEQ 5001 ACK 1122
 Note over A,B: B puede aún enviar datos
 B->>A: FIN ACK SEQ 5001 ACK 1122
 A->>B: ACK SEQ 1122 ACK 5002
```

TCP cierra cada sentido de forma independiente. El FIN marca fin de flujo; el receptor puede enviar información pendiente. FIN y ACK pueden combinarse; cierre simultáneo también es posible. RST indica terminación abrupta bajo reglas de validación del protocolo; no es equivalente al cierre ordenado. La aplicación que necesita terminar una solicitud y esperar una respuesta puede cerrar escritura con shutdown y seguir leyendo. Liberar descriptor no garantiza entrega durable.

| Estado | Perspectiva típica |
|---|---|
| CLOSED | No existe conexión activa; estado conceptual |
| LISTEN | Espera conexiones |
| SYN-SENT | Inició establecimiento |
| SYN-RECEIVED | Ha recibido SYN, espera completar |
| ESTABLISHED | Ambos sentidos establecidos |
| FIN-WAIT-1 | Envío FIN, espera ACK/FIN |
| FIN-WAIT-2 | FIN confirmado, espera FIN remoto |
| CLOSE-WAIT | FIN recibido; aplicación local aún debe cerrar |
| LAST-ACK | FIN local enviado después de recibir FIN remoto; espera ACK |
| CLOSING | Cierre simultáneo; espera ACK propio |
| TIME-WAIT | Espera tras cierre activo, permite gestionar duplicados y retransmitir último ACK |

TIME-WAIT no es por sí mismo fuga de memoria. Muchos CLOSE-WAIT persistentes justifican investigar cierre de descriptores/application lifecycle, no matar procesos indiscriminadamente. SYN-RECEIVED alto puede corresponder a carga, problemas de retorno o abuso; confirmar con historial y métricas sin atribuir automáticamente una causa. Los nombres mostrados por herramientas varían.

## 5. Ejercicio de cabecera

El script tcp_secuencias.py construye una cabecera artificial con source=49152, dest=8080, SEQ=1001, ACK=5001, offset=0x50, flags=0x18, ventana=4096 y 4 bytes de datos. Descompón 0x50 >> 4 = 5 → 20 bytes; 0x18 = ACK + PSH. El checksum queda en 0 en ese ejemplo porque no se incluyó contexto IP; no afirma validez. Usa el PCAP del laboratorio 06-I para ver sumas calculadas.

**Práctica:** [06-A](laboratorios/06A-tcp-secuencias.md) y [06-B](laboratorios/06B-tcp-local.md). **Fuentes:** R57, R59, R61.
