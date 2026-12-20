# Módulo 07 — Enrutamiento, NAT, puertos e ICMP

[Inicio del curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: protocolos de comunicación](../06-protocolos/README.md) · [Siguiente: módulo 08](../08-controles-red/README.md)

**Pregunta central:** ¿cómo llega un paquete de una aplicación a otra cuando atraviesa redes, gateways, traducciones, proxies, túneles y límites de tamaño, y qué evidencias permiten demostrar dónde falla?

Este módulo profundiza en el plano de red y su relación con transporte y seguridad. Permite razonar sobre VPS, Docker, redes privadas de aplicaciones y la exposición de servicios, sin modificar la infraestructura. Usa diagramas, cálculos, ejemplos originales y modelos reproducibles. Es puente hacia los controles del módulo 08.

**Dedicación orientativa:** 36–44 horas (teoría y cálculo 17–20; laboratorios 12–16; evaluación, lectura de referencias y repaso 7–8). Estimación no pilotada. Requisitos: módulos 04–06, Python 3.12, terminal; Wireshark opcional. No se requieren dependencias externas en el código, privilegios administrativos, Docker o acceso a redes externas.

## Objetivos

Al terminar podrás:
- Separar planos de datos/control/gestión, RIB y FIB; explicar next hop, encapsulación, resolución vecinal y TTL/Hop Limit.
- Resolver rutas IPv4/IPv6 por prefijo más específico, distinguir métricas, empate, rutas de descarte y reglas de política; modelar rutas alternativas y comprender OSPF/BGP.
- Seguir tuplas antes y después de SNAT, DNAT y NAPT, incluidos retorno, estado, agotamiento de pool, doble NAT y CGNAT.
- Diferenciar conectividad, publicación, filtrado, autenticación y autorización; razonar sobre rutas de ida y retorno en diferentes namespaces.
- Interpretar ICMPv4/ICMPv6, límites de ping/traceroute y tamaño de paquete; calcular fragmentación IPv4, MSS y presupuesto de encapsulación.
- Analizar un PCAP sintético a nivel de bytes y documentar un diagnóstico reproducible, con hipótesis y límites.

## Lecciones

| Lección | Núcleo técnico |
|---|---|
| [01 — Reenvío y planos](01-reenvio-y-planos.md) | RIB/FIB, resolución del siguiente salto, planos, TTL, tramas |
| [02 — Tablas de rutas](02-tablas-rutas.md) | LPM, rutas conectadas/directas/estáticas/default, métricas, descartes, IPv6 |
| [03 — Política y asimetría](03-politica-y-asimetria.md) | RPDB, reglas y tables, múltiples interfaces, retorno, rp_filter |
| [04 — Routing dinámico](04-routing-dinamico.md) | Grafos, Dijkstra, OSPF, BGP, convergencia, límites y confianza |
| [05 — Fundamentos NAT](05-nat-fundamentos.md) | SNAT, NAPT, tuplas, mapas, timeouts, puertos, checksum |
| [06 — DNAT y publicación](06-dnat-y-publicacion.md) | Redirección de destino, retorno, hooks y límites de autorización |
| [07 — CGNAT e IPv6](07-cgnat-ipv6.md) | Doble NAT, RFC6598, dual stack, NAT64/DNS64, alcance |
| [08 — ICMP](08-icmp.md) | Mensajes, códigos, checksum, pseudoheader, diagnóstico e IPv6 |
| [09 — MTU y fragmentación](09-mtu-fragmentacion.md) | DF, MF, offsets, PMTU, MSS, presupuesto túneles |
| [10 — Ping y traceroute](10-ping-traceroute.md) | RTT, saltos, ICMP, variantes de sondeo, límites de interpretación |
| [11 — PCAP de rutas](11-pcap-rutas.md) | Seis tramas sintéticas, errores ICMP, citas, tamaños y correlación |
| [12 — VPS y Docker](12-vps-docker-diagnostico.md) | Diseño SAD, publicación, redes privadas, retorno, diagnóstico por fase |

## Prácticas

| Laboratorio | Artefacto |
|---|---|
| [07-A — Selección de rutas](laboratorios/07A-rutas.md) | [rutas.py](codigo/rutas.py) |
| [07-B — Política de rutas](laboratorios/07B-politica.md) | [politica_rutas.py](codigo/politica_rutas.py) |
| [07-C — Costo y caminos alternativos](laboratorios/07C-grafo.md) | [grafo_rutas.py](codigo/grafo_rutas.py) |
| [07-D — Reenvío, TTL y MTU](laboratorios/07D-reenvio.md) | [reenvio.py](codigo/reenvio.py) |
| [07-E — NAPT y expiración](laboratorios/07E-nat.md) | [nat_estado.py](codigo/nat_estado.py) |
| [07-F — Traducción y política separadas](laboratorios/07F-dnat.md) | [dnat_modelo.py](codigo/dnat_modelo.py) |
| [07-G — CGNAT y arquitectura](laboratorios/07G-arquitectura.md) | Diagrama, matriz de flujos y código breve ipaddress |
| [07-H — ICMP binario](laboratorios/07H-icmp.md) | [icmp_binario.py](codigo/icmp_binario.py) |
| [07-I — Análisis de PCAP](laboratorios/07I-pcap.md) | [pcap_ruta.py](codigo/pcap_ruta.py) |
| [07-J — Cálculo MTU](laboratorios/07J-mtu.md) | [mtu.py](codigo/mtu.py) |
| [07-K — Diagnóstico y regresión](laboratorios/07K-diagnostico.md) | [diagnostico.py](codigo/diagnostico.py), pruebas |

Desde esta carpeta (en Windows usar el ejecutable Python correspondiente):

```bash
python3 -B codigo/rutas.py
python3 -B codigo/politica_rutas.py
python3 -B codigo/grafo_rutas.py
python3 -B codigo/reenvio.py
python3 -B codigo/nat_estado.py
python3 -B codigo/dnat_modelo.py
python3 -B codigo/icmp_binario.py
python3 -B codigo/pcap_ruta.py
python3 -B codigo/mtu.py
python3 -B codigo/diagnostico.py
python3 -B -m unittest discover -s tests -v
```

El generador PCAP escribe exclusivamente un nuevo archivo `resultados/rutas.pcap` (no sobrescribe); no lo transmite. Si ya existe, usar una copia limpia del módulo. Los diez programas son offline; se añade una práctica de diseño y cálculo con fragmento de código. Los comandos de catálogos son de consulta local propia autorizada, análisis offline o referencia condicionada. No aplicar configuraciones de rutas, forwarding, NAT, firewall, namespaces o túneles en esta unidad.

## Anexos y catálogos

474 ejemplos de consulta, filtros, cálculos y expresiones; diez recetas adicionales.

- [A — Linux: rutas, reglas, vecinos y diagnóstico](anexos/A-rutas-linux.md): 104.
- [B — Windows y macOS: diagnóstico y equivalencias](anexos/B-plataformas-diagnostico.md): 101.
- [C — Wireshark/TShark/tcpdump: filtros offline](anexos/C-pcap-filtros.md): 111.
- [D — Consultas NAT, conntrack y contenedores](anexos/D-nat-contenedores.md): 82.
- [E — Python y fórmulas](anexos/E-python-formulas.md): 76.
- [F — Recetas por evidencia](anexos/F-recetas.md): 10.

## Evaluación y verificación

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R77–R94](../../docs/referencias.md).

Los diez programas originales y sus 84 pruebas se ejecutaron con Python 3.12.16. La captura artificial se valida con Python (seis tramas). No se verificó un router, NAT real, Docker, topología OSPF/BGP, filtros de Wireshark/TShark/tcpdump ni comandos de Windows/macOS. La consulta de ruta Linux de prueba fue denegada por el entorno. Los modelos no representan todos los comportamientos normativos o de un kernel específico. Revisar las referencias y manuales de las versiones instaladas.

Siguiente: [08 — Firewalls, VPN, proxies, segmentación y Zero Trust](../08-controles-red/README.md).
