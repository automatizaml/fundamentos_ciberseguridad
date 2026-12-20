# 7.4 — Rutas estáticas, routing dinámico, OSPF y BGP

[Índice](README.md) · [Anterior](03-politica-y-asimetria.md) · [Siguiente](05-nat-fundamentos.md)

**Objetivos:** comprender el origen de rutas, calcular shortest path, distinguir OSPF y BGP, reconocer convergencia y errores de anuncio. Esta lección no ejecuta daemons de routing ni anuncia prefijos.

## 1. Fuentes y límites de una ruta estática

Rutas conectadas aparecen al configurar IP/prefijo conforme a OS; locales representan IP del propio host. Rutas estáticas son entradas administradas por política explícita; son útiles para diseños pequeños o excepciones controladas, pero no descubren por sí mismas cambio de topología. Un destino remoto puede dejar de ser alcanzable aunque interfaz continúe UP. Se pueden asociar tracking/monitoreo según equipo, no asumir. Rutas aprendidas por DHCP/RA, orquestadores y proveedores también pueden aparecer dinámicamente sin ejecutar protocolo de routing interno sobre VM. 

En un sitio con dos routers, ruta estática de cada subred al vecino puede ser sencilla; si hay decenas de redes y caminos redundantes, mantener consistencia manual cuesta y aumenta riesgo de blackholes/bucles. Protocolos dinámicos intercambian información de alcanzabilidad/topología y políticas. No garantizan convergencia instantánea ni autenticidad de todo anuncio sin controles.

## 2. Familias de protocolos

| Familia/protocolo | Idea | Uso conceptual |
|---|---|---|
| Distance vector (p. ej. RIP) | Aprecia distancia a destinos anunciada por vecinos | Redes simples/históricas; límites de escala |
| Link-state (OSPF, IS-IS) | Información de enlaces/topología, cálculo SPF local | Enrutamiento interno (IGP) |
| Path-vector (BGP) | Anuncia prefijos y atributos de trayectoria/política | Entre AS y dentro de AS para distribución BGP |

IGP = Interior Gateway Protocol dentro de dominio administrativo; EGP = protocolo entre dominios (BGP es de facto el principal de Internet). AS (Autonomous System) tiene política de routing administrada y ASN. Un servidor VPS normalmente no ejecuta BGP público sin necesidades particulares y acuerdo proveedor. Un router en cloud puede aprender ruta gestionada por proveedor; usuario de VM solo ve next hop. 

## 3. Grafo y Dijkstra

Un grafo G=(V,E) modela routers y enlaces, cada enlace con peso no negativo. El script simple pide pesos enteros positivos. El costo de un camino es suma de pesos. Topología ficticia simétrica:
```mermaid
graph LR
 R1 ---|10| R2
 R2 ---|10| R3
 R1 ---|35| R3
 R3 ---|5| R4
```
Paso a paso desde R1:
- dist(R1)=0, inicializa R2=10, R3=35, R4=∞.
- Extrae R2 con costo10, relaja R3: min(35,10+10)=20.
- Extrae R3 costo20, relaja R4=25.
- Extrae R4 costo25. Camino R1-R2-R3-R4.
- Si falla R2-R3, camino alternativo R1-R3-R4 costo40, no 35 porque hay último enlace5. 

Dijkstra busca mínimo sobre grafo dado, no descubre topología ni intercambia LSAs. En OSPF, routers intercambian información de estado de enlaces, construyen LSDB pertinente al área y ejecutan cálculo SPF; áreas y routers de borde reducen alcance de detalles, área backbone en OSPF típico. Hello/adyacencia, versiones, timers, autenticación/configuración, tipo de red y estado afectan. OSPFv2 IPv4, OSPFv3 evolucionó para IPv6 y extensiones/familias; no asumir intercambiables. OSPF utiliza número de protocolo IP 89, no un puerto TCP/UDP. Enlaces tienen costos configurados/calculados por implementación; no confundir con tiempo real en ms. ECMP si costos iguales bajo criterios válidos.

Durante convergencia, routers pueden instalar rutas en tiempos diferentes. Un loop temporal consume TTL, paquetes se pierden, flujos pueden cambiar camino; observar estado de protocolo, LSDB/FIB, cambios de enlace, retardo y recuperación. Cambiar métricas para “mejorar” requiere prever impacto en toda red, no solo origen.

## 4. BGP: alcanzabilidad y política, no mínimo RTT

BGP4 mantiene sesiones TCP (puerto 179 convencional de BGP), intercambia prefijos y atributos. eBGP entre AS diferentes, iBGP dentro de AS. A diferencia de SPF puro, selección depende de políticas y atributos (LOCAL_PREF interno, AS_PATH para detección de bucles/selección, MED bajo condiciones, next hop, otros criterios y configuración). El AS de origen aparece normalmente al final de AS_PATH convencional; no toda ruta más corta en número de AS es preferida ni de menor latencia. FIB finalmente usa LPM para paquetes. El anuncio de prefijo /24 y uno más específico puede influir en LPM si ambos instalados; aceptación depende de filtros y políticas. 

Distingue:
- route advertisement: un vecino anuncia alcanzabilidad, no prueba que servicio/máquina esté disponible.
- next hop: debe ser alcanzable conforme a tabla/recursividad del router.
- withdrawal: se retira anuncio, convergencia.
- route leak/hijack: problemas de política/anuncio legítimo fuera de alcance u origen no esperado, respectivamente; pueden afectar tráfico. Mitigaciones operativas: políticas estrictas de prefijos y AS, protección de sesiones, monitoreo, límites de prefijos, coordinación con proveedor, RPKI origin validation (ROA/origen autorizado según recursos; no valida toda trayectoria ni garantiza entregabilidad). No realizar anuncios de prueba en Internet; los ejemplos son exclusivamente grafo.

## 5. Rutas por proveedor, túneles y disponibilidad

Cloud/VPS puede ofrecer redes privadas, gateways, routing gestionado, IP flotantes, balanceadores; alcance/configuración depende de proveedor. En casa, router del ISP puede usar CGNAT. Una VPN/overlay crea interfaz y puede instalar rutas más específicas o default hacia túnel, bajo configuración. Esto cambia ruta y PMTU (encapsulación), puede afectar retorno/MTU; no instalar rutas de prueba en host con acceso remoto. El módulo 08 profundizará en VPN/políticas.

Plan de continuidad de red: inventario de rutas esperadas, redundancia, dependencia de DNS, gateways y traducciones stateful; define condición de failover/rollback y evidencia. Probar grafo no verifica hardware, OSPF/BGP real, proveedor, tiempo de convergencia ni rutas de producción. 

**Práctica:** [07-C](laboratorios/07C-grafo.md). **Fuentes:** R77–R78, R80–R81.
