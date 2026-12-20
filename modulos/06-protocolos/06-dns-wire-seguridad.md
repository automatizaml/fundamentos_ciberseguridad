# 6.6 — DNS binario, compresión, transporte y seguridad

[Índice](README.md) · [Anterior](05-dns-arquitectura.md) · [Siguiente](07-dhcp.md)

**Objetivos:** leer una cabecera DNS octeto a octeto, diferenciar protocolos de transporte y garantías DNSSEC vs DNS cifrado, razonar sobre evidencia de errores y limitar el parser.

## 1. Cabecera de 12 bytes

Formato clásico, enteros de red big-endian:

| Offset | Largo | Campo |
|---|---:|---|
| 0 | 2 | ID de transacción |
| 2 | 2 | Flags / opcode / RCODE |
| 4 | 2 | QDCOUNT (preguntas) |
| 6 | 2 | ANCOUNT (respuestas) |
| 8 | 2 | NSCOUNT (autoridad) |
| 10 | 2 | ARCOUNT (adicional) |

Después vienen preguntas y RR de las secciones anunciadas. Una pregunta contiene QNAME, QTYPE, QCLASS. Un RR contiene NAME, TYPE, CLASS, TTL 32 bits, RDLENGTH 16 bits y RDATA de largo RDLENGTH. Según tipo se interpreta estructura distinta (por ejemplo A 4 bytes, AAAA 16). El parser no debe confiar en los contadores ni en largos sin verificar primero contra bytes disponibles y límites de recursos. No interpretes todos RDATA como texto.

Flags:
- QR (bit 15): 0 consulta, 1 respuesta.
- Opcode (bits 14..11): operación habitual QUERY=0.
- AA (bit 10): autoridad en respuesta.
- TC (bit 9): truncado.
- RD (bit 8): recursión deseada.
- RA (bit 7): recursión disponible.
- bits históricos reservados: uno sigue designado Z; AD y CD usados por DNSSEC.
- RCODE bajo (4 bits): valor base; EDNS extiende códigos.

| RCODE base | Estado |
|---:|---|
| 0 NOERROR | Operación sin error; podría no responder ese tipo |
| 1 FORMERR | Error de formato |
| 2 SERVFAIL | No pudo procesar exitosamente |
| 3 NXDOMAIN | Nombre no existe en el contexto |
| 4 NOTIMP | Operación no implementada |
| 5 REFUSED | Rechazo de política |

No deducir autenticidad por ID de 16 bits. La correlación requiere varios atributos (pregunta, ID, origen/destino, estado de consulta, política); use bibliotecas/resolutores validados. DNSSEC aborda autenticidad de datos de zonas firmadas; no confiere autorización empresarial.

## 2. Nombre wire y punteros comprimidos

portal.sad.example. contiene etiquetas de 6,3,7 bytes:
```text
06 70 6f 72 74 61 6c
03 73 61 64
07 65 78 61 6d 70 6c 65
00
```
El byte inicial de cada etiqueta expresa su largo; cero termina el nombre absoluto. Dos bits altos 11 en un octeto introducen puntero de compresión de dos bytes: los otros 14 bits indican offset desde inicio del mensaje DNS. c0 0c → offset 12, donde comienza QNAME de nuestra captura. El cursor que continúa tras nombre comprimido avanza 2 bytes en referencia, no longitud expandida. Separar cursor físico del nombre y posición de expansión es fundamental; limitar saltos/largo/número de etiquetas, comprobar offsets y terminación. El lector de práctica solo acepta punteros hacia posiciones anteriores, etiquetas ASCII LDH y hasta 8 respuestas A/AAAA, una pregunta y sin secciones authority/additional. No es resolver general; no usar con mensajes de terceros. 

La respuesta artificial dns_binario.py contiene 0x1234 (4660), 0x8180 = QR/RD/RA, QD=1, AN=1, NS=AR=0, QTYPE=1, QCLASS=1, NAME=c00c, TYPE=A, CLASS=IN, TTL 0x0000012c=300, RDLENGTH=4, c0 00 02 0a=192.0.2.10. En el PCAP de 06-I se reutiliza el mensaje con RDATA 192.0.2.20 para coherencia con el destino web. Dos bytes 00 01 expresan entero 1 en big-endian. Modificar bytes en memoria de la copia, no enviar paquetes.

## 3. UDP, TCP, EDNS y truncamiento

DNS clásico en UDP/53 suele funcionar para respuestas pequeñas. Tamaño original de mensajes UDP sin EDNS 512 bytes. EDNS(0) permite anunciar tamaño de carga UDP aceptada y opciones usando pseudo-RR OPT; no aumenta MTU del camino. Diseñar tamaños para no depender de fragmentación. Si TC=1 en una respuesta DNS tradicional, cliente puede repetir por TCP; TCP/53 es parte de soporte DNS ordinario, no solo transferencias de zona; consultar RFC7766. DNS sobre TCP antepone longitud de 2 octetos al mensaje para delimitar en flujo. Un timeout UDP no es prueba de bloqueo TCP, ni TC significa ataque. Reservar límites de conexiones/timeouts. Transferencias de zona tienen roles autorizados; no realizarlas contra terceros. 

## 4. Autenticidad, privacidad y límites

| Tecnología | Qué protege | Qué no garantiza |
|---|---|---|
| DNS clásico | Resuelve datos; integridad transporte limitada | Autenticidad criptográfica/confidencialidad |
| DNSSEC | Firmas de RRsets y cadena desde anclas confiables; prueba de no existencia autenticada según tipo | Confidencialidad ni disponibilidad; zonas no firmadas no se vuelven firmadas |
| DoT | TLS entre cliente y resolutor, usualmente TCP/853 | Veracidad de todos datos más allá del resolutor |
| DoH | DNS en HTTP protegido por TLS, usualmente HTTPS/443 | Ocultar consultas al propio resolutor o eliminar registros/logs |
| DoQ | DNS sobre QUIC, por defecto UDP/853 | Autenticidad de registros si no se valida DNSSEC |

DNSSEC valida firma de RRset y relación DS con DNSKEY a través de delegaciones desde anclas; conceptualmente seguro, inseguro/no firmado, bogus o indeterminado según validación. AD puede indicar validación realizada por resolver confiado, pero un bit en canal sin confianza no es prueba para cliente. Cifrado de transporte protege tramo de cliente al resolver; resolver sigue viendo preguntas y puede aplicar políticas. DoH y DoT no reemplazan DNSSEC; elección se integra con política corporativa, privacidad y DNS interno. Cifrar una consulta no oculta necesariamente todo metadato de red, identidad de origen al resolver, destino posterior o temporización.

## 5. Riesgos y defensas verificables

- Integridad: respuestas inconsistentes, registros alterados o cachés incorrectos impactan entornos. Validar configuración autoritativa y DNSSEC donde pertinente, control de acceso a gestión DNS, MFA, auditoría de actualizaciones, registrar cambios.
- Disponibilidad: saturación o fallas de resolutores, expiración de delegaciones, DNS TCP bloqueado. Redundancia y límites adecuados, monitorización de latencia y códigos, capacidad, política de recursión según usuarios autorizados.
- Confidencialidad: nombres, consultas, datos internos pueden revelar arquitectura o clientes; minimizar logging y retención, controlar acceso a resolución interna; no incluir identificadores de personas en nombres públicos.
- Detección: aumento NXDOMAIN, SERVFAIL o respuestas divergentes puede ser typo, aplicación mal configurada, migración o señal de incidente. Correlacionar entorno y tendencia; no concluir malware por un solo indicador.
- Split DNS/VPN: un nombre correcto desde terminal puede fallar dentro de contenedor. Identifica namespace y resolver efectivo. No enviar nombres internos a servicios externos por comodidad.

## 6. Método de interpretación

1. ¿Consulta llegó a resolutor? ¿Se obtuvo respuesta o hubo timeout? 2. ¿Cuál código? NXDOMAIN vs NODATA vs SERVFAIL. 3. ¿Pregunta tipo A o AAAA? ¿Resulta alias? 4. ¿TTL y autoridad corresponden? 5. ¿Se requiere TCP por truncamiento? 6. ¿Se validó DNSSEC por canal confiable? 7. ¿La aplicación usa misma caché/resolutor? 8. ¿El destino y TLS corresponden a nombre solicitado?
No cambiar globalmente resolutor, limpiar caché o desactivar validación para "solucionar" sin hipótesis y autorización. La práctica implementa análisis de bytes y caché offline.

**Práctica:** [06-D](laboratorios/06D-dns-binario.md), [06-E](laboratorios/06E-cache.md), [06-I](laboratorios/06I-pcap.md). **Fuentes:** R62–R66.
