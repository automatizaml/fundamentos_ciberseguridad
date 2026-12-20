# 6.11 — Interpretación de una conversación completa en PCAP

[Índice](README.md) · [Anterior](10-quic-http3.md) · [Siguiente](12-diagnostico-arquitectura.md)

**Objetivos:** correlacionar nombre, flujo TCP, HTTP y cierre de conexión, seguir longitudes y ACK, interpretar evidencia limitada. No se captura tráfico real. El archivo se genera localmente con bytes artificiales y marcas temporales ficticias.

## 1. Escenario de muestra

Cliente de documentación 192.0.2.10, servidor 192.0.2.20, MACs administradas localmente 02:00:00:00:00:10/20. Resolver y servicio HTTP comparten IP para simplificar este ejercicio; no es diseño recomendado. Cliente pregunta por A portal.sad.example., UDP origen 53000→53; respuesta indica 192.0.2.20 TTL300. Cliente usa TCP 49152→80 y realiza GET /health HTTP/1.1. Se devuelve 200 OK con contenido de dos bytes. Cierre normal iniciado por servidor. No TLS en esta muestra; precisamente para poder inspeccionar mensajes artificiales sin claves ni datos reales.

```mermaid
sequenceDiagram
 participant C as Cliente .10
 participant S as Servidor .20
 C->>S: 1 DNS Q A
 S-->>C: 2 DNS A .20 TTL300
 C->>S: 3 SYN seq1000
 S-->>C: 4 SYN ACK seq5000 ack1001
 C->>S: 5 ACK ack5001
 C->>S: 6 GET /health (69 B)
 S-->>C: 7 ACK 1070
 S-->>C: 8 HTTP 200 (85 B)
 C->>S: 9 ACK 5086
 S-->>C: 10 FIN ACK
 C->>S: 11 ACK 5087
 C->>S: 12 FIN ACK
 S-->>C: 13 ACK 1071
```

| Registro | Protocolo | Bytes de trama (sin FCS) | SEQ | ACK | Carga TCP |
|---:|---|---:|---:|---:|---:|
| 1 | DNS UDP consulta | 78 | — | — | — |
| 2 | DNS UDP respuesta | 94 | — | — | — |
| 3 | TCP SYN | 60 | 1000 | — | 0 |
| 4 | TCP SYN ACK | 60 | 5000 | 1001 | 0 |
| 5 | TCP ACK | 60 | 1001 | 5001 | 0 |
| 6 | TCP PSH ACK, GET | 123 | 1001 | 5001 | 69 |
| 7 | TCP ACK | 60 | 5001 | 1070 | 0 |
| 8 | TCP PSH ACK, respuesta | 139 | 5001 | 1070 | 85 |
| 9 | TCP ACK | 60 | 1070 | 5086 | 0 |
| 10 | TCP FIN ACK | 60 | 5086 | 1070 | 0 |
| 11 | TCP ACK | 60 | 1070 | 5087 | 0 |
| 12 | TCP FIN ACK | 60 | 1070 | 5087 | 0 |
| 13 | TCP ACK | 60 | 5087 | 1071 | 0 |

Cada trama tiene Ethernet II 14 bytes, IPv4 base 20; TCP base 20 o UDP 8. SYN/ACK puro: 14+20+20=54, padding hasta 60 sin FCS. GET: 14+20+20+69=123. Respuesta: 139. IP total length de esos dos =109/125. PCAP global 24 bytes, registro 16 bytes cada uno, total tramas 974 bytes; 24+13×16+974=1206. Los checksums de IPv4, TCP y UDP se verifican en tests, en el contexto de pseudoheader. El PCAP no transmite nada. 

## 2. Secuencias absolutas y relativas de herramientas

Wireshark acostumbra mostrar secuencias relativas a ISN. Por eso el SYN puede verse seq=0 y primer byte=1, aunque los bytes de cabecera sean 1000/5000. Para comprobar aritmética absoluta, usa campos tcp.seq_raw y tcp.ack_raw (ver versión), o revisa bytes en cabecera. Los ACK relevantes: 1001+69=1070, 5001+85=5086, FIN añade uno. El timestamp sintético avanza 10 ms por registro. Diferencias entre registros **no son medición de latencia, rendimiento ni RTT de red real**. Tampoco el PCAP simula retransmisión o pérdida. Herramienta puede clasificar por puertos, heurística y estado de decodificador; verifica bytes originales y tipo enlace; no declares que se probó Wireshark si no está instalado.

## 3. Verificación por capas

1. Abrir PCAP de propia generación, no archivo externo. Deshabilitar resolución de nombres de la herramienta; confirmar 13 registros.
2. Filtrar dns: registros 1–2; pregunta A vs respuesta; id 0x1234, QR, TTL300; comparar RDATA con destino de TCP. Esto prueba coherencia de ejemplo, no resolver real.
3. Filtrar tcp: registros 3–13; tcp.flags.syn == 1 (3,4), tcp.flags.fin == 1 (10,12). 
4. Seguir TCP stream (solo fixture): texto GET /health, Host, respuesta OK. Cuerpo HTTP "OK" mide 2 bytes, mientras carga TCP tiene 85 bytes (línea/headers/línea vacía/cuerpo). 
5. Comparar frames vs IP/segmento: TCP len 69/85, IP.len 109/125, frame.len 123/139. Los 60 bytes de ACK incluyen padding Ethernet.
6. Recalcular suma IP/transportes con tests. No desactivar verificación de seguridad ni editar configuración de host.

## 4. Captura, privacidad y valor probatorio

PCAP registra lo observado en un punto y periodo bajo filtro/snaplen/permisos; no afirma completitud. TLS y QUIC protegen datos; no intentar ver contenido de producción sin autorización explícita. TShark/tcpdump se usan aquí offline. Si PCAP contiene datos reales, IP, nombres, cookies, usuario o contenido, pueden ser sensibles incluso si parece pequeño. Limitar alcance, duración, interfaces y permisos; retirar material sensible, custodiar evidencia y no subir capturas reales al repo. La interpretación de "TCP Retransmission" de herramienta es inferencia según vista; no prueba intención. El análisis de capa de aplicación TLS depende de endpoint/instrumentación autorizada; en módulo 06 el fixture es deliberadamente HTTP sin credenciales. 
Los tests comprueban estructura global (magic, versión, link type), tamaños, checksums, DNS, payload HTTP y ACK seleccionados; no son un validador general de PCAP ni de estados TCP. 

**Práctica:** [06-I](laboratorios/06I-pcap.md) y [anexo C](anexos/C-pcap-filtros.md). **Fuentes:** R53–R54, R57, R62, R69–R70.
