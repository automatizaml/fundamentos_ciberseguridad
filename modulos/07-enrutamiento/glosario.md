# Glosario del módulo 07

[Índice](README.md)

| Término | Definición contextual |
|---|---|
| AS | Sistema autónomo, conjunto de redes bajo una política de enrutamiento administrativa. |
| BGP | Protocolo de intercambio de alcanzabilidad y atributos entre speakers; base del routing interdominio. |
| Blackhole | Ruta o comportamiento de descarte; en el modelo es terminal. |
| CGN/CGNAT | NAT a escala del operador que comparte direcciones públicas entre abonados. |
| CIDR | Direccionamiento y agregación por prefijo sin clases. |
| Conntrack | Seguimiento de flujos/conexiones del subsistema Netfilter; no equivale a autenticación de usuario. |
| Convergencia | Proceso de alcanzar un estado de rutas estable tras cambio. |
| DF | Don't Fragment, bit de IPv4 que impide fragmentación. |
| DNAT | Traducción de dirección/puerto de destino. |
| DNS64 | Síntesis de AAAA a partir de A bajo condiciones definidas para acceso mediante NAT64. |
| ECMP | Múltiples rutas de costo equivalente, con selección dependiente de implementación. |
| FIB | Información instalada para decisión de forwarding. |
| Forwarding | Reenvío de paquetes hacia el siguiente salto. |
| Fragment offset | Posición del payload de fragmento IPv4 en unidades de 8 bytes. |
| Gateway | Siguiente salto o punto de salida de una red; no siempre único. |
| Hairpin NAT | Flujo interno que alcanza servicio interno usando una dirección/mapeo externo del traductor. |
| Hop Limit | Límite de saltos IPv6, decrementado por router. |
| ICMP | Protocolo de mensajes de control y error de IP, no TCP/UDP. |
| IGP | Protocolo de enrutamiento interior de dominio administrativo. |
| LPM | Longest Prefix Match, elección del prefijo coincidente más largo. |
| Masquerading | Modalidad de SNAT asociada a dirección de interfaz de salida, según implementación. |
| MF | More Fragments: en IPv4 señala fragmentos posteriores. |
| MSS | Máximo tamaño de datos TCP de segmento anunciado, no tamaño IP/trama. |
| MTU | Mayor tamaño de unidad de datos de la capa considerada (habitualmente IP al hablar de interfaz). |
| NAPT/PAT | Traducción de direcciones y puertos para distinguir flujos. |
| NAT44 | Traducción entre direcciones IPv4. |
| NAT64 | Traducción entre IPv6 e IPv4 con reglas y estados según mecanismo. |
| Next hop | Siguiente nodo al que se entrega paquete para alcanzabilidad del destino. |
| Namespace | Contexto independiente de recursos de red en Linux. |
| OSPF | IGP link-state que calcula caminos según costos y topología. |
| PMTU | MTU efectiva mínima de un camino. |
| PMTUD | Descubrimiento de la MTU del camino, con mecanismos IP/ICMP; PLPMTUD usa sondeos de la capa de paquetización. |
| Plano de control | Selección y distribución de rutas y estado de red. |
| Plano de datos | Procesamiento de cada paquete conforme a estado instalado. |
| Plano de gestión | Configuración, observabilidad y administración del sistema. |
| Port forwarding | Publicación mediante traducción o reenvío de destino; no garantiza autorización ni conectividad. |
| Pseudoheader | Información de IP usada en cálculo de checksum de ciertos protocolos (p. ej. ICMPv6). |
| RIB | Información de rutas candidatas/seleccionadas del control plane. |
| RPDB | Routing Policy Database de Linux: reglas que seleccionan comportamiento/tabla para lookup. |
| rp_filter | Validación IPv4 de ruta inversa en Linux, dependiente de configuración. |
| Ruta asimétrica | Ida y retorno transcurren por caminos distintos. |
| Ruta por defecto | Prefijo /0 para coincidencias cuando no hay otra más específica según reglas aplicables. |
| RTT | Tiempo ida y vuelta de un intercambio, no latencia exclusivamente unidireccional. |
| Shared space | 100.64.0.0/10 para direcciones compartidas del proveedor según RFC6598, no RFC1918. |
| SNAT | Traducción de dirección/puerto de origen. |
| Tabla vecinal | Estado que vincula IP de siguiente salto e identificadores de enlace, ARP/ND según familia. |
| Traceroute | Familia de métodos que infieren saltos con TTL/Hop Limit limitado y respuestas, no mapa completo garantizado. |
| TTL | Time to Live en IPv4, en forwarding normalmente límite de saltos. |
| Tupla 5 | Protocolo, IP y puerto de origen, IP y puerto de destino de flujo TCP/UDP. |
| ULA | IPv6 de ámbito local único (RFC4193), no equivalente a requisito de NAT. |
| Unreachable | Destino/ruta marcada inaccesible, semántica específica de protocolo o kernel. |

Consultar especificaciones [R77–R94](../../docs/referencias.md) para definiciones normativas y particularidades.
