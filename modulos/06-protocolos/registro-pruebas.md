# Registro de pruebas y limitaciones — módulo 06

**Fecha local:** 20-12-2026 (Chile). Entorno Debian GNU/Linux 13, Python 3.12.16, curl 8.14.1. Los programas se ejecutaron individualmente desde el directorio del módulo, y se repitió la suite tras correcciones. No se enviaron consultas a DNS/DHCP externos, no se escaneó, no se modificó red ni se capturó tráfico en vivo. Conexiones reales solo loopback propio.

| Programa | Evidencia |
|---|---|
| tcp_secuencias.py | 9 pasos sintéticos con seq/ack 1000/5000; 120 bytes→1121, FIN→1122; cabecera 20 bytes |
| tcp_loopback.py | Dos mensajes SAD-uno/SAD-dos, half-close verdadero, respuesta OK, sockets 127.0.0.1 |
| udp_datagramas.py | Dos datagramas de cinco bytes, origen local correcto; IDs sintéticos detectan falta 3, duplicado 2 y desorden |
| dns_binario.py | Mensaje 52 bytes, ID4660, QR/RD/RA, puntero c00c, A .10, TTL300; entradas inválidas rechazadas |
| dns_cache.py | TTL restante 300,180,1; expira a 300 |
| dhcp_concesion.py | Opciones de ACK, lease 3600, T1 1800, T2 3150; estados comprobados |
| http_local.py | GET 200 37 B, HEAD 200 0 B cuerpo y Content-Length37, GET ausente 404 25 B, POST 405 18 B, Allow correcto |
| quic_modelo.py | Varint límites, 64→4040; piezas B entregables independiente de A en modelo |
| pcap_protocolos.py | Fixture 1206 bytes, 13 tramas, DNSpregunta/respuesta, TCP y HTTP, checksum y longitudes; regeneración exacta por función |
| latencia.py | [18,30,30,80,20] total178 ms sintéticos, reutilizada total100 |
| curl con --manual | GET propio 200, Content-Length37, no-store, JSON correcto; servidor terminó exit0; tiempo observado local 0.001244 s no generalizable |
| suite unittest | **77 pruebas aprobadas**, exit 0 |

Reproducir `python3 -B -m unittest discover -s tests -v`. TCP18; UDP7; DNS15; DHCP11; HTTP5; QUIC9; latencia4; PCAP8. En PCAP se comprobaron longitud global/por registro, IP/TCP/UDP checksum mediante función generadora (más vector de referencia independiente 0x220d), DNS, solicitudes/respuestas y ACKs seleccionados. No se afirma validación mediante disector externo. Se corrigió aceptación de doble punto final en codificación DNS, se agregó regresión; test UDP verifica mensajes recibidos sin afirmar que el protocolo garantice orden. Los resultados binarios se regeneran, no se versiona PCAP.

## Limitaciones explícitas

- Consultas Linux con ss intentadas, el entorno reportó "Cannot open netlink socket: Operation not permitted" aunque retornó 0. No se elevó privilegios ni se consideró una observación válida del host. Salida global de sockets no se publicó.
- Wireshark/TShark/tcpdump y PowerShell no disponibles; Windows y macOS no ejecutados. Catálogos de comandos no ejecutados exhaustivamente; predicciones filtros se basan en bytes de fixture y documentación de campos. Los resultados pueden depender de disector/preferencias/versión. 
- Los tres laboratorios de comunicación real TCP, UDP y HTTP usaron loopback dentro del propio proceso; no demostrar ruta, firewall externo ni rendimiento. curl hizo una consulta al modo manual propio. HTTPServer de stdlib no es servidor de producción, timeout por operación no presupuesto total, sin TLS ni autenticación. 
- DNS parser es subconjunto de una pregunta/A/AAAA, sin validación DNSSEC, EDNS, autoridad/additional, IDNA completo o verificación de que puntero inicia etiqueta válida en mensaje arbitrario; no usar con entrada hostil. Cache simple con reloj monótono asumido y datos sintéticos, no negative caching real. DHCP lee opciones solamente, no BOOTP completo, no implementa cliente/servidor ni relay. No se desplegó DNS real; comandos condicionales son de referencia.
- TCP secuencias es modelo aritmético/lector base, no pila TCP. UDP observación IDs es simulado. QUIC varint/HOL es offline, sin cifrado, tráfico, control congestión o implementación HTTP/3 real. TLS y h2 son explicaciones, no negociaciones efectivas. Los tiempos PCAP son ficticios y latencia modelada no mide servicio productivo.
- Sin revisión independiente ni pilotaje; dedicación estimada. Módulo publicado para revisión editorial.
