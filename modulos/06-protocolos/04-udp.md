# 6.4 — UDP: datagramas, pérdidas y diseño responsable

[Índice](README.md) · [Anterior](03-tcp-fiabilidad.md) · [Siguiente](05-dns-arquitectura.md)

**Objetivos:** interpretar la cabecera UDP, contrastar fronteras con TCP, razonar acerca de pérdidas, órdenes, tamaños, comprobaciones y controles de aplicación.

UDP no establece un flujo ordenado entre pares. Transporta datagramas independientes, entregados si es posible. No tiene ACK, retransmisión, control de congestión o reordenación incorporados como TCP. Los protocolos superiores pueden añadirlos (QUIC es un ejemplo), o elegir no recuperar datos que perderían utilidad, como cierta telemetría periódica. UDP no es sinónimo de baja latencia garantizada: puede haber pérdida, fragmentación, congestión, buffers agotados y retransmisión en aplicación.

## 1. Cabecera exacta

```text
offset 0: puerto origen   (16 bits)
offset 2: puerto destino  (16)
offset 4: longitud        (16; cabecera 8 + datos)
offset 6: checksum        (16)
offset 8: datos
```

Por ejemplo, 8 bytes de carga → largo=16, 0x0010. Campo máximo ordinario 65535, sujeto a restricciones IP; máximo IPv4 clásico sin opciones 65507 de carga (65535−20−8), mucho mayor que lo aconsejable en una red normal con MTU 1500. Para ese MTU y cabeceras mínimas, IPv4 payload UDP 1472, IPv6 1452; encapsulación reduce, y PMTU real puede ser distinta. Fragmentación aumenta riesgo de pérdida: si falta un fragmento se pierde datagrama completo para el receptor. IPv6 routers no fragmentan; el origen maneja restricción de MTU y posibles extensiones. Jumbogramas IPv6 son caso fuera del curso.

Checksum UDP usa pseudoheader IP, cabecera UDP y carga (padding de cálculo si impar, no parte de carga). En IPv4, cero indica checksum omitido; un resultado calculado cero se representa como 0xffff. En IPv6 ordinario checksum es obligatorio salvo excepciones específicamente definidas. Incluso con checksum válido no hay autenticidad, confidencialidad o protección contra replay. El módulo anterior calcula sumas en un PCAP; este módulo distingue longitud UDP de fronteras de mensajes TCP.

## 2. Comunicación en sockets reales

Dos sendto, de cinco bytes cada uno, producen dos datagramas en el transporte, no una única corriente de diez bytes. Dos recvfrom con buffer suficiente entregan un datagrama por operación cuando llegan. El emisor puede conocer éxito de llamada local sin saber si receptor obtuvo datos. No confiar en orden o entrega del experimento loopback: el resultado depende de un entorno pequeño sin pérdida inducida. Si un datagrama recibido mide cero, es un datagrama vacío, no FIN de TCP. 
Un socket UDP ligado a puerto puede recibir desde muchos orígenes; comprobar dirección/puerto esperado en aplicación no ofrece identidad criptográfica. Un socket "conectado" con connect fija peer por defecto y comportamiento de errores según OS; no ejecuta tres vías.

| Propiedad | TCP | UDP |
|---|---|---|
| Unidad expuesta | Flujo bytes | Mensaje/datagrama |
| Establecimiento básico | Handshake | No |
| Orden y recuperación | Incorporados mientras conexión opera | No |
| Límites de mensaje | Los define aplicación | Transporte conserva datagrama recibido |
| Flujo/congestión | Mecanismos incorporados | Responsabilidad de protocolo superior |
| Cifrado | No inherente | No inherente |

## 3. Pérdida, duplicación, desorden

Datos de práctica: enviados IDs 1,2,3,4; observados 2,1,2,4. Faltante 3, duplicado 2, desorden (2 antes que 1). En una red real un hueco observado todavía podría llegar tarde; declarar pérdida definitiva requiere ventana temporal definida y evidencia. Un sistema de telemetría puede preferir medidas recientes en lugar de retransmitir todas; un protocolo confiable necesita numeración, validación, ACK/recuperación, control de plazos y congestión, control de replay, seguridad y límites de estado. No inventar un protocolo de producción cuando existen estándares probados.

## 4. Aplicaciones y controles

DNS convencional usa UDP y TCP; DHCP utiliza UDP por el problema de inicialización; QUIC usa UDP como sustrato y añade conexión, flujos seguros y recuperación. No bloquear UDP indiscriminadamente sin identificar servicios y necesidades. Una política que autoriza TCP 443 no autoriza automáticamente UDP 443. UDP necesita límites de respuesta y control de origen/estado; servicios no autenticados que contestan más datos que reciben elevan riesgo de abuso de reflexión/amplificación. Defensa: restringir recursión a redes autorizadas, validar fuentes en redes, limitar servicio y tasa según diseño, monitorizar volumen/errores. Nunca probar ese abuso en redes reales.

En VPS, observar sockets UDP no da una lista de conexiones establecidas como TCP. Una aplicación puede recibir en una dirección local pero no lograr comunicarse por política/NAT/timeout intermedio. Observa logs de ambos extremos propios; no infieras apertura de puerto por silencio.

**Práctica:** [06-C](laboratorios/06C-udp.md). **Fuentes:** R52, R58.
