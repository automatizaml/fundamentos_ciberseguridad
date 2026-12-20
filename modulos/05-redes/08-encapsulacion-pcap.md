# 5.8 — Encapsulación, checksums y archivos PCAP

[Índice](README.md) · [Anterior](07-vlan-segmentacion.md) · [Siguiente](09-diseno-y-diagnostico.md)

**Objetivo:** seguir offsets de cabeceras, interpretar longitud/captura y comprobar integridad accidental con checksum sin confundirlo con autenticidad.

## Contar bytes

Para mensaje ficticio SAD-IPv4 (8 bytes), UDP tiene 8 bytes de cabecera, longitud UDP 16. IPv4 sin opciones 20 bytes, total IP 36. Ethernet II con 802.1Q tiene 18 bytes de cabecera: 54 bytes antes de padding, sin FCS. El generador añade padding para una trama etiquetada de captura de 64 bytes; el padding no forma parte de UDP ni del total IPv4. Para SAD-IPv6: cabecera IPv6 40 y UDP 16, Ethernet sin tag 14: 70 bytes capturados.

```text
IPv4 etiquetado, offsets de muestra:
0       18     38     46     54       64
[Ether] [ IPv4 ] [UDP] [ datos ] [padding]
IPv6 sin tag:
0       14     54     62     70
[Ether] [ IPv6 ] [UDP] [ datos ]
```

Las marcas son posiciones a partir del inicio de trama, no tamaños en bits. La cabecera UDP define puerto de origen/destino, longitud de UDP y checksum. Se usa aquí para enseñar estructura; comportamiento TCP, UDP, DNS y HTTP se estudiará profundamente en 06.

MTU corresponde al tamaño máximo de unidad de red conforme a interfaz/protocolo; cabeceras de enlace adicionales no deben confundirse con carga IP. Ethernet común tiene MTU IP 1500 en muchos contextos, túneles y otros enlaces pueden reducirla o usar tamaños mayores. IPv4 puede fragmentarse si las condiciones permiten; IPv6 no permite fragmentación por routers. Si un diseño tiene MTU incompatibles, paquetes pequeños podrían funcionar y grandes no. Path MTU tiene mecanismos específicos. No modificar MTU ni enviar cargas de prueba a redes ajenas; comprender por capas.

## Internet checksum

Checksum de cabecera IPv4 cubre cabecera IP, no la carga completa. UDP incluye cabecera, datos y pseudoheader derivada de IP (direcciones, protocolo y longitud con formato correspondiente). La suma Internet de 16 bits en complemento a uno agrupa palabras de 16 bits; si longitud impar, agrega byte cero para cálculo; acarreo se suma al resultado de 16 bits; complemento final. Si un checksum calculado UDP es cero, se transmite todos unos según RFC 768. En IPv4, un checksum UDP transmitido como cero indica omitido. IPv6 exige UDP checksum en caso ordinario; existen excepciones especializadas que no forman parte del ejemplo.

En la muestra artificial ambos UDP son válidos; modificar un byte de carga en memoria sin recalcular muestra checksum UDP inválido pero cabecera IPv4 válida. Este es chequeo de errores, no autenticación ni defensa criptográfica. Capturas reales pueden mostrar checksums aparentes inválidos debido a offloading del controlador: el mecanismo puede completar checksum luego del punto de captura. No asumir corrupción o ataque solo por ese valor.

## PCAP clásico, no pcapng

El archivo generado es PCAP clásico little-endian con microsegundos y versión 2.4. Tiene cabecera global de 24 bytes (magic, versión, campos reservados, snaplen, link type); cada registro usa 16 bytes (segundos, microsegundos, tamaño capturado, tamaño original) seguido de sus bytes. LINKTYPE_ETHERNET=1 indica cabecera Ethernet. Un archivo PCAP real puede tener variedad de endianidad, resolución, link type, truncamiento y flags. PCAPNG usa estructura distinta.

El lector didáctico exige exactamente el subconjunto generado, limita archivo a 16384 bytes y máximo 64 registros; rechaza tamaños inconsistentes y formatos no soportados. No es sustituto de Wireshark ni un parser de archivos no confiables general. No interpreta opciones IPv4, extensiones IPv6, fragmentos, VLAN apiladas ni otros protocolos. No valida cronología/semántica de todas las capas; devuelve campos suficientes para la muestra. Las dos primeras tramas ARP son un ejemplo sin tag, la tercera es ejemplo etiquetado independiente, la cuarta IPv6 sin tag; no representan una única sesión coherente de switch.

## Captura real versus sintética

Un archivo de captura artificial demuestra que se serializaron bytes y el analizador los interpretó. No prueba que hubieran pasado por una interfaz. En [05-G](laboratorios/05G-loopback.md), un datagrama sí circula entre sockets loopback propios; existe captura opcional con autorización y filtro del puerto aleatorio, pero no fue realizada en entorno técnico. Wireshark disponible solo como referencia de lectura offline; nunca capturar redes ajenas ni abrir archivos de procedencia desconocida.

**Fuentes:** R47, R49, R52, R53, R54 y R39.
