# 7.11 — Interpretar ICMP y reenvío con PCAP sintético

[Índice](README.md) · [Anterior](10-ping-traceroute.md) · [Siguiente](12-vps-docker-diagnostico.md)

**Objetivos:** distinguir MAC destino e IP final, interpretar TTL/DF, Echo, Time Exceeded y Fragmentation Needed, correlacionar cita de error.

## 1. Escenario

PCAP clásico generado por pcap_ruta.py: seis tramas artificiales de tres intercambios vistos desde LAN ficticio (A .10, B .20, gateway R .1 en 192.0.2.0/24). Otro destino D=203.0.113.20. MACs administradas localmente 02:00:00:00:00:10 para A, :20 B, :01 R. No red configurada ni tráfico transmitido. Timestamps avanzan 10 ms inventados.

```mermaid
sequenceDiagram
 participant A as A .10
 participant B as B .20 (LAN)
 participant R as R .1
 A->>B: 1 Echo Request id7 seq1
 B-->>A: 2 Echo Reply
 A->>R: 3 Echo destino D, TTL=1
 R-->>A: 4 ICMP Time Exceeded (cita)
 A->>R: 5 UDP destino D, DF=1, IP1428
 R-->>A: 6 ICMP Frag Needed, MTU1400 (cita)
```

| Nº | IP origen → destino | MAC destino | TTL exterior | Protocolo y campos | Trama bytes sin FCS |
|---:|---|---|---:|---|---:|
| 1 | .10→.20 LAN | B | 64 | ICMP 8/0 id7 seq1 | 60 |
| 2 | .20→.10 LAN | A | 64 | ICMP 0/0 id7 seq1 | 60 |
| 3 | .10→203.0.113.20 | R | 1 | ICMP 8/0 id7 seq2 | 60 |
| 4 | .1→.10 LAN | A | 64 | ICMP 11/0, cita28 B | 70 |
| 5 | .10→203.0.113.20 | R | 64 | UDP 53000→53001, DF1 | 1442 |
| 6 | .1→.10 LAN | A | 64 | ICMP 3/4 MTU1400, cita28 B | 70 |

Tamaños IP: 36,36,36,56,1428,56. Echo carga8+cabecera ICMP8=16, IP20+16=36, Ethernet14+36=50, padding a60. Error ICMP base8+cita28=36; IP20+36=56, Ethernet14+56=70. UDP largo1408 (8+1400), IP1428, Ethernet1442; UDP checksum cero **omitido** válido en IPv4, no suma validada. Checksums IPv4 e ICMP verificados en Python. Total tramas1762; PCAP global24 + 6×16=120 overhead; total1882. No preámbulo, FCS ni gaps.

## 2. Cita original

Error4 IP exterior R→A proto1, ICMP11/0; desde byte42 (14+20+8), 28 bytes citados: IP A→D TTL1 proto1 id3 y primeros 8 bytes ICMP original id7 sec2. Fixture cita original exactamente; router real puede modificar campos conforme a reglas antes de citar, no asumir igualdad de todos bytes. Cita permite asociar error con flujo, no identificar proceso sin contexto.
En 6 ICMP3/4, campo 4..7 contiene dos bytes sin usar y MTU16 bits1400=0x0578; cita DF y puertos UDP. Total Length citado1428 supera28 bytes citados, normal (cita parcial, no captura truncada). Disector puede mostrar campos IP exteriores/interiores en mismo registro; filtro ip.ttl == 1 podría coincidir 3 **y 4**; udp y udp.port == 53001 pueden coincidir 5/6 según decodificación. Usar frame.number para separar. BPF sobre bytes exteriores distinto de filtro de campos disecados; BPF udp suele seleccionar 5, no cita UDP de6.

## 3. Analizar

- MAC next hop R en 3/5 no MAC destino D. 
- TTL exterior3 y error4 procedente de R, no prueba D alcanzado.
- DF5, MTU6: IP1428 cabe en entrada ficticia1500 no salida1400.
- Correlaciona Echo ID/seq/payload/checksums y dirección.
- Filtros icmp.type == 11, icmp.type == 3 && icmp.code == 4, frame.number == 5. Herramienta externa no instalada; tests Python confirman bytes y sumas. Timestamps no RTT real.

## 4. Valor probatorio

Captura es observación parcial con punto/ventana/snaplen/permisos/filtro. Puede haber duplicación, pérdida de registros y offload. Payload/citas pueden contener direcciones y datos sensibles. No capturar en vivo, inyectar o reproducir tramas en unidad. PCAP generado no se versiona; parsers didácticos no aptos para capturas de terceros. No afirmar ICMP real por fixture aritméticamente válido. Evidencia = código, tests, longitudes y checksums.

**Práctica:** [07-I](laboratorios/07I-pcap.md) · [anexo C](anexos/C-pcap-filtros.md). **Fuentes:** R53–R54, R77, R86–R87.
