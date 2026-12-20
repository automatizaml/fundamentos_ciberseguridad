# 7.2 — Tablas de rutas, CIDR y algoritmo longest prefix match

[Índice](README.md) · [Anterior](01-reenvio-y-planos.md) · [Siguiente](03-politica-y-asimetria.md)

**Objetivos:** interpretar columnas de una tabla real, resolver a mano la coincidencia más específica, separar métrica/preferencia y next hop; reconocer rutas por default, locales, blackhole y ECMP.

## 1. Componentes de la ruta

| Atributo | Significado |
|---|---|
| Prefijo destino | Conjunto de IP sobre el que aplica la entrada |
| Next hop / via | Dirección del siguiente router en red pertinente, si aplica |
| Interfaz / dev | Enlace lógico/físico de salida |
| Métrica | Preferencia/costo relativo en contexto, dependiente de OS/protocolo |
| Protocolo | Fuente/origen de ruta (kernel, static, daemon, etc.) |
| Scope | Alcance/condiciones de visibilidad de ruta en Linux |
| Source (src) | Dirección origen preferida en contexto, no necesariamente obligatoria |
| Tipo | unicast, local, blackhole, unreachable, prohibit, throw y otros según OS |
| Tabla | Identificador lógico de espacio de rutas |

Ejemplo **ficticio**, inspirado en formato Linux:
```text
default via 192.0.2.1 dev wan metric 100
192.0.2.0/24 dev wan proto kernel scope link src 192.0.2.10
198.51.100.0/24 via 192.0.2.2 dev wan metric 5
198.51.100.64/26 via 192.0.2.3 dev wan metric 99
blackhole 198.51.100.70/32
```
Los nombres wan y direcciones son ilustrativos, no se aplican. Rutas con via necesitan resolver next hop y tener enlace/ruta pertinente, posiblemente resolución recursiva según plataforma. Una ruta conectada significa que prefijo se considera alcanzable por enlace; no confirma que todo IP tenga equipo vivo. Una ruta local dirige a pila local (loopback o direcciones asignadas), no a otro host. Unicast ordinaria encamina a destino. Blackhole descarta silenciosamente en reenvío ordinario, unreachable puede producir error de red/host según contexto, prohibit indica política administrativa, throw termina lookup de tabla y permite evaluar siguiente regla si procede. No asumir mismos códigos/error para local y tránsito, verificar manual.

## 2. Longest prefix match (LPM)

Una red CIDR (/n) fija n bits de peso alto. Un destino pertenece si esos bits coinciden. Entre prefijos candidatos en una tabla, el más largo es más específico; antes de comparar métricas entre rutas equivalentes, se elige longitud máxima. La ruta 0.0.0.0/0 o ::/0 tiene 0 bits exigidos, coincide con cualquier dirección de su familia, **solo gana si no existe una más específica aplicable**. /32 (IPv4) y /128 (IPv6) representan una dirección.

Casos de la tabla anterior:
- 198.51.100.70 coincide con /0, /24, /26 y /32. /32 gana y descarta.
- 198.51.100.71 coincide con /0, /24 y /26. /26 gana a /24 aunque métrica 99 sea mayor que 5.
- 198.51.100.10 no está en .64/26; gana /24.
- 203.0.113.8 solo coincide /0.

Cálculo manual: último octeto destino 71 = 01000111; .64 = 01000000; /26 usa primeros 2 bits del último octeto (010... → bits 01); máscara 255.255.255.192, AND 71 & 192 = 64. /26 cubre .64–.127. Una /27 .64 cubriría .64–.95 y ganaría si instalada. El algoritmo funciona sobre 128 bits IPv6 de forma análoga; no aplicar máscara IPv4 al IPv6.

| Destino | Candidatos | Selección |
|---|---|---|
| .70 | /0 /24 /26 /32 | /32 blackhole |
| .71 | /0 /24 /26 | /26 vía .3 |
| .10 | /0 /24 | /24 vía .2 |
| 203.0.113.8 | /0 | default vía .1 |

Una implementación eficiente puede usar trie de prefijos, estructuras especializadas/hardware; el programa de este curso recorre linearmente una lista, claro y verificable. No garantiza escalabilidad de Internet.

## 3. Preferencia de protocolos, métricas y ECMP

Importante separar **instalación de una ruta en FIB** de la búsqueda de paquete. En control plane, si OSPF, BGP y estática proponen el mismo prefijo, el sistema aplica preferencias administrativas, políticas y métricas con significado específico a protocolo. No comparar costo OSPF con atributo AS_PATH como si fueran misma unidad. Linux kernel recibe rutas de gestores/daemons, compara métricas y atributos según mecanismo. Windows combina RouteMetric con InterfaceMetric en determinadas decisiones. Productos de routing distintos manejan “distancia administrativa” de forma diferente. El modelo usa una única tabla ordenada por LPM y métrica menor del mismo prefijo, sin simular todas las decisiones.

ECMP (equal-cost multipath) puede usar varios siguientes saltos de costo equivalente; selección por hash de flujo u otro algoritmo evita, en muchos diseños, reordenamiento innecesario. Puede haber pesos y cambios cuando un miembro falla. No asumir que una consulta individual representa todos flujos ni que el número de enlaces multiplica throughput de una conexión única. El programa devuelve “empate” con candidatos: no elige hash ni declara cuál usa kernel.

## 4. Agregación y excepciones

Prefijos contiguos correctamente alineados pueden agregarse: 198.51.100.0/25 y 198.51.100.128/25 → 198.51.100.0/24. No agregar redes separadas arbitrariamente: anunciar un agregado implica responsabilidad de entrega/descartar correctamente destinos cubiertos. Es habitual disponer ruta agregada y excepciones más específicas. Una ruta agregada sin rutas internas correspondientes podría conducir a blackhole o bucle si reenvía por default a router que la anunció. En redes reales, rutas de descarte asociadas a agregados pueden ser necesarias según diseño; no configurarlas aquí. 

IPv6 link-local fe80::/10 tiene alcance de enlace; para usar link-local de router como next hop el contexto de interfaz identifica enlace, no basta dirección sin zona/interfaz. Ruta IPv6 ::/0 puede llegar por RA o configuración/routing. Que IPv4 default exista no acredita default IPv6; servicios dual stack pueden tener diferentes caminos y fallos.

## 5. Lectura vs cambio

`ip route show` consulta tabla, `ip route get` consulta decisión del kernel para destino/contexto sin enviar paquete de prueba; no equivale a ping. En Linux los detalles de selector, reglas, source, mark, oif/iif y VRF influyen. Usa únicamente destino propio o loopback para consultas guiadas, y no divulgar direcciones reales. Las herramientas de Windows y macOS tienen sintaxis distinta. Nunca usar `ip route replace`, `ip route flush`, cambios de default o persistencia en sesión remota sin autorización y plan rollback. No aplicar comandos de cambio en esta unidad.

**Práctica:** [07-A](laboratorios/07A-rutas.md), [07-B](laboratorios/07B-politica.md); [anexo A](anexos/A-rutas-linux.md). **Fuentes:** R77, R78, R88–R89.
