# 7.1 — Enrutamiento y reenvío: del host al siguiente salto

[Índice](README.md) · [Siguiente](02-tablas-rutas.md)

**Objetivos:** distinguir routing de forwarding, entender el proceso de decisión y la encapsulación por saltos, interpretar la perspectiva del host y del router, separar conectividad de autorización.

## 1. El destino IP no es el destino Ethernet

En el módulo 05 aprendimos que una trama Ethernet contiene direcciones de enlace y un paquete IP puede viajar dentro de ella. Cuando un host desea enviar datos a otro, primero necesita determinar **cómo llegar al destino IP**. Si está directamente conectado (“on-link” según la configuración y reglas de la familia), el host puede resolver la dirección de enlace del destino por ARP (IPv4) o ND (IPv6) y enviar a ese vecino. Si el destino requiere pasar un router, la dirección IP de destino permanece siendo la del destino final en un camino ordinario sin NAT; la MAC destino de la primera trama es la del siguiente salto. El router no necesita saber la MAC de una máquina que está a varias redes: necesita una decisión de reenvío y un medio para alcanzar el vecino siguiente.

Caso ficticio: A 192.0.2.10/24, gateway 192.0.2.1, destino B 203.0.113.20/24. Todos son bloques de documentación; nunca configurarlos como redes productivas ni contactar destinos por estos valores. A consulta su tabla; el prefijo 203.0.113.0/24 no es su enlace local; una ruta por defecto indica gateway 192.0.2.1. A resuelve la MAC gateway y construye Ethernet para R1 con IP destino B. R1 retira/valida capa de enlace, comprueba destinatario local vs reenvío, consulta política y ruta, decrementa TTL, recalcula checksum IPv4 pertinente, y genera otra trama para el siguiente salto. En IPv6 se decrementa Hop Limit, no hay checksum de cabecera base. En cada enlace puede haber medio o encapsulación diferente; no hay garantía de Ethernet extremo a extremo.

```mermaid
flowchart LR
 A["A 192.0.2.10"] -->|"MAC A→R1; IP A→B"| R1["R1"]
 R1 -->|"MAC R1→R2; IP A→B"| R2["R2"]
 R2 -->|"MAC R2→B; IP A→B"| B["B 203.0.113.20"]
```

Las MAC cambiarán conforme a los enlaces, y TTL/Hop Limit cambia (el router reduce). Protocolo superior, puertos y contenido normalmente permanecen sin traducción, excepto dispositivos y mecanismos que los modifican según diseño: NAT, proxies, túneles, etc. Un switch ordinario examina información de capa 2 y su FDB; un router consulta dirección/prefijo de capa 3 y contexto de política. Switches multicapa y Linux integrado pueden desempeñar ambas funciones; el rol importa más que el nombre del equipo.

## 2. Tres planos funcionales

| Plano | Responsabilidad | Ejemplos | Evidencia |
|---|---|---|---|
| Datos (forwarding) | Tratar y reenviar paquetes | lookup FIB, vecino/adyacencia, TTL, encapsulación | contadores, tramas propias, resultado de lookup |
| Control (routing) | Construir y mantener información para rutas | estática, OSPF, BGP, cálculo y convergencia | RIB, vecinos de protocolo, cambios |
| Gestión | Administrar configuración, identidades, acceso, estado y logs | consola, SSH, API de gestión | auditoría, versión, permisos |

RIB (Routing Information Base) representa información de rutas conocidas en control plane; según producto puede haber varias por protocolo/VRF y una RIB principal seleccionada. FIB (Forwarding Information Base) contiene información efectiva para reenvío optimizado; puede incluir referencias a next hops, adyacencias y grupos. No son necesariamente dos estructuras visibles literalmente en todo equipo. FDB (Forwarding Database de capa 2) es distinta. RPDB en Linux (Routing Policy Database) selecciona tablas/decisiones conforme a reglas. El kernel puede tener rutas estáticas, conectadas, locales y rutas instaladas por un daemon; un administrador no tiene que ejecutar BGP para reenviar una LAN.

Un cambio de ruta anunciado no implica reenvío instantáneo en todos los routers: control plane aprende/selecciona, instala FIB y converge con vecinos; tráfico en vuelo puede seguir rutas anteriores. Un router puede tener FIB operativa mientras control plane está degradado; un reinicio puede dejar FIB diferente según arquitectura. Distinguir CPU de control, capacidad de forwarding y colas. La política y el hardware de offload pueden cambiar puntos de observación, no confundir lo que ve tcpdump del host con toda actividad del dispositivo.

## 3. Qué ocurre al recibir un paquete

Esquema conceptual, no secuencia universal de hooks del kernel:

1. Interfaz recibe trama, valida formato y aspecto del enlace.
2. Capa IP valida cabecera/longitud según contexto. Identifica si es para el propio nodo o requiere forwarding.
3. Aplica reglas de búsqueda de ruta/política y procesamiento de seguridad/traducción dependiente de implementación y dirección. Si no hay ruta apropiada, se descarta o informa error cuando corresponda.
4. Si es tránsito, limita TTL/Hop Limit; si se agota, descarta e informa Time Exceeded cuando proceda.
5. Comprueba MTU y requisitos de fragmentación/envío; IPv4 y IPv6 difieren.
6. Resuelve siguiente salto/adyacencia según enlace, construye trama de salida.
7. Aplica colas/transmisión; no garantiza recepción ni respuesta de aplicación.

En un router real puede haber procesamiento acelerado o reglas especiales, egress y ingress, VRF y NAT; el orden depende del dispositivo. No atribuir a un packet trace completo una conclusión sin saber dónde fue tomado. El laboratorio modela decisión de ruta, TTL y MTU; no implementa kernel completo, colas o ARP real.

## 4. Retorno, simetría y estado

Conectividad no es un camino unidireccional. Si A llega a B pero B no tiene ruta de retorno a A, TCP no completa normalmente su establecimiento. Un gateway de ida distinto al de vuelta puede funcionar bajo IP puro; dispositivos con estado (NAT, firewall, balanceador), validación de origen o políticas pueden necesitar ver ambos sentidos o estado sincronizado. Asimetría no es sinónimo de fallo o ataque; hay arquitecturas multihomed deliberadas.

Ejemplo: cliente 10.7.1.10 requiere acceso a API 10.7.2.20. Una ruta de ida por R1 a red 10.7.2.0/24 y retorno por R2 pueden producir un caso válido, o si R1 hizo SNAT y R2 no sabe de esa traducción, causar pérdida de respuesta. Analizar ambas tablas, política por dirección, traducción y namespace. No añadir ruta default por ensayo en servidor que administras por SSH: podrías cortar sesión y no recuperar. Las prácticas son completamente offline y solo contemplan observación local.

## 5. Error de categoría: ruta ≠ acceso

Una ruta dice cómo intentar enviar a destino; no indica que el servicio escucha, que ACL o firewall permiten, que TLS valida, ni que aplicación concede autorización. Una red privada no garantiza confidencialidad ni control de identidad. Un equipo sin default route puede alcanzar redes conectadas. Un router con default route puede seleccionar una ruta más específica que descarta. Un ping que responde informa capacidad de ida/vuelta de Echo en cierto instante, no disponibilidad de TCP/443, puerto DB o sesión de firma.

| Observación | Demuestra parcialmente | No prueba |
|---|---|---|
| FIB contiene ruta | Decisión prevista en contexto | Siguiente salto alcanzado |
| Vecino REACHABLE | Estado de caché según protocolo | Aplicación funciona |
| Echo reply | Intercambio ICMP particular | Servicio HTTP autorizado |
| TCP conectado | Transporte a endpoint | TLS o contrato de datos |
| HTTP 200 | Respuesta HTTP del endpoint/proxy | Persistencia y permiso por recurso |

**Práctica:** [07-A](laboratorios/07A-rutas.md) y [07-D](laboratorios/07D-reenvio.md). **Fuentes:** R77–R79.
