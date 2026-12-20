# Módulo 06 — Protocolos de comunicación: TCP, UDP, DNS, DHCP, HTTP y QUIC

[Anterior: módulo 05](../05-redes/README.md) · [Programa](../../docs/programa.md) · [Siguiente: módulo 07](../07-enrutamiento/README.md)

**Nivel:** intermedio a avanzado (partiendo de los fundamentos previos). **Dedicación estimada:** 36–48 horas, sin pilotaje. Requisitos: módulos 01–05, Python 3.10+ (verificado 3.12.16), terminal y editor. Opcionales: curl, Wireshark, TShark o tcpdump para PCAP sintético. No se necesitan privilegios administrativos ni librerías Python adicionales.

Entender cómo se conectan procesos, cómo se representan mensajes, qué garantiza cada protocolo y dónde falla una solicitud es fundamental para operar VPS, Docker, APIs, proxies y bases de datos. El módulo distingue observación, inferencia y garantía: una regla de firewall, DNS que responde, handshake TCP, TLS validado y HTTP 200 no son evidencias equivalentes.

## Resultados de aprendizaje

- Interpretar 5-tupla, ports, namespaces, bind, listen, accept, connect y límites de una observación de socket.
- Decodificar cabecera TCP, hacer aritmética de SEQ/ACK, estados y half-close; diferenciar rwnd/cwnd, RTT/RTO, MSS, MTU y BDP.
- Implementar framing binario reproducible en TCP real propio; distinguir UDP y analizar desorden/duplicados ficticios.
- Seguir resolución DNS, tipos RR, TTL y caché; interpretar cabeceras, etiquetas y compresión de nombres; contrastar DNSSEC y DNS cifrado.
- Explicar DHCP DORA, campos, opciones, T1/T2/expiración, relay, DHCPv6 y SLAAC (RFC 9915 reemplazó RFC 8415).
- Analizar semántica HTTP, método, idempotencia, códigos, caché, framing y HTTPS; distinguir HTTP/2 y HTTP/3, TLS, QUIC, connection IDs, varints, streams y HOL.
- Generar PCAP sintético con conversación DNS/TCP/HTTP completa, calcular checksums y corroborar secuencias; diagnosticar latencia por etapas y arquitectura SaaS.

## Lecciones

| Lección | Tema |
|---|---|
| [6.1](01-transporte-sockets.md) | Transporte, puertos, sockets, contexto y exposición |
| [6.2](02-tcp-estructura-estados.md) | TCP: cabecera, SEQ/ACK, estados y cierre |
| [6.3](03-tcp-fiabilidad.md) | Retransmisión, RTT/RTO, MSS, ventanas y congestión |
| [6.4](04-udp.md) | UDP: campos, datagramas, pérdida y límites |
| [6.5](05-dns-arquitectura.md) | DNS: jerarquía, autoridades, RR, resolución y TTL |
| [6.6](06-dns-wire-seguridad.md) | DNS wire, compresión, EDNS, DNSSEC, DoT/DoH/DoQ |
| [6.7](07-dhcp.md) | DHCPv4, concesión, opciones, relay, DHCPv6 y SLAAC |
| [6.8](08-http-semantica.md) | HTTP: mensajes, framing, métodos, códigos y caché |
| [6.9](09-http-avanzado-tls.md) | HTTPS, TLS, ALPN, HTTP/2 y proxies |
| [6.10](10-quic-http3.md) | QUIC, HTTP/3, handshake, streams y migración |
| [6.11](11-pcap-interpreta.md) | PCAP: conversación DNS, TCP y HTTP por bytes |
| [6.12](12-diagnostico-arquitectura.md) | Diagnóstico por evidencia y arquitectura de servicios |

## Laboratorios y programación

| Laboratorio | Código original | Evidencia |
|---|---|---|
| [06-A](laboratorios/06A-tcp-secuencias.md) | [tcp_secuencias.py](codigo/tcp_secuencias.py) | Cabecera y SEQ/ACK, wrap de 32 bits |
| [06-B](laboratorios/06B-tcp-local.md) | [tcp_loopback.py](codigo/tcp_loopback.py) | TCP real local, mensajes y half-close |
| [06-C](laboratorios/06C-udp.md) | [udp_datagramas.py](codigo/udp_datagramas.py) | UDP real propio y pérdida/desorden sintético |
| [06-D](laboratorios/06D-dns-binario.md) | [dns_binario.py](codigo/dns_binario.py) | RR, QNAME, punteros de compresión y bytes truncados |
| [06-E](laboratorios/06E-cache.md) | [dns_cache.py](codigo/dns_cache.py) | Caché con reloj inyectado, TTL y expiración |
| [06-F](laboratorios/06F-dhcp.md) | [dhcp_concesion.py](codigo/dhcp_concesion.py) | Opciones TLV y estados temporales de lease |
| [06-G](laboratorios/06G-http.md) | [http_local.py](codigo/http_local.py) | HTTP real local GET, HEAD, 404, 405; curl opcional |
| [06-H](laboratorios/06H-quic.md) | [quic_modelo.py](codigo/quic_modelo.py) | Varint, comparación HOL offline |
| [06-I](laboratorios/06I-pcap.md) | [pcap_protocolos.py](codigo/pcap_protocolos.py) | PCAP 13 tramas 1206 bytes, DNS/TCP/HTTP válido en el modelo |
| [06-J](laboratorios/06J-diagnostico.md) | [latencia.py](codigo/latencia.py) | Descomposición temporal y diseño/documentación |

### Comenzar práctica

Desde esta carpeta del módulo:
```bash
python3 -B codigo/tcp_secuencias.py
python3 -B codigo/tcp_loopback.py
python3 -B codigo/udp_datagramas.py
python3 -B codigo/dns_binario.py
python3 -B codigo/dns_cache.py
python3 -B codigo/dhcp_concesion.py
python3 -B codigo/http_local.py
python3 -B codigo/quic_modelo.py
python3 -B codigo/pcap_protocolos.py
python3 -B codigo/latencia.py
python3 -B -m unittest discover -s tests -v
```
**Alcance:** código TCP, UDP y HTTP usa solo dos endpoints propios o cliente/servidor propio ligados a 127.0.0.1, puertos seleccionados por SO, vida acotada. Los modelos DNS, DHCP, QUIC, latencia y PCAP son offline. PCAP no transmite ni reproduce tramas; no se ejecutan DNS/DHCP/QUIC reales ni TLS activo. Los nombres/IP son documentación. El servidor local HTTP no es apto para producción. No se usa credencial, datos de RRHH, documentos o red de terceros.

## Catálogos

444 ejemplos de consulta, filtros y expresiones, más 10 recetas:
- [A — Sockets TCP/UDP en Linux, Windows, macOS](anexos/A-transporte-sockets.md): 101.
- [B — HTTP/curl y medición](anexos/B-http-curl.md): 66.
- [C — Wireshark, TShark y tcpdump offline](anexos/C-pcap-filtros.md): 128.
- [D — DNS/DHCP, consultas de configuración y sintaxis](anexos/D-dns-dhcp.md): 81.
- [E — Python, cabeceras, fórmulas, puertos](anexos/E-python-formulas.md): 68.
- [F — Recetas de diagnóstico por capa](anexos/F-recetas.md): 10.

Los ejemplos DNS activos del anexo D son referencia condicionada a un servidor DNS propio aislado específico, no desplegado en esta unidad. No utilizarlos con resolutores externos. Todos los ejemplos de analizadores son offline.

## Evaluación y calidad

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R57–R76](../../docs/referencias.md).

Se verificaron los diez programas, TCP/UDP/HTTP reales locales, una solicitud curl propia, estructura y checksums de PCAP con Python y suite de tests. Los comandos de catálogos no se ejecutaron exhaustivamente; Wireshark/TShark/tcpdump, Windows/macOS y QUIC real no se probaron. Las prácticas TLS/DNS/DHCP reales se dejan para entorno posterior autorizado. Las estimaciones de dedicación no han sido pilotadas.
