# 7.5 — NAT44, SNAT, NAPT/PAT y tabla de traducciones

[Índice](README.md) · [Anterior](04-routing-dinamico.md) · [Siguiente](06-dnat-y-publicacion.md)

**Objetivos:** distinguir traducción de dirección y puerto, seguir una tupla de ida y vuelta, comprender estado, capacidad y checksum; separar NAT de firewall y autorización.

## 1. El problema histórico de IPv4

IPv4 tiene espacio finito. RFC1918 reserva bloques 10.0.0.0/8, 172.16.0.0/12 (172.16–172.31) y 192.168.0.0/16 para redes privadas. No son globalmente encaminables en Internet por convención/políticas de routing; sí pueden enrutarse entre redes privadas por acuerdo. Diferentes organizaciones pueden reutilizarlos y sufrir solapamiento al interconectarse; NAT no elimina automáticamente todos conflictos. Los bloques 192.0.2.0/24, 198.51.100.0/24 y 203.0.113.0/24 del curso son documentación, no IP públicas asignadas para probar. 

NAT (Network Address Translation) modifica direcciones de paquetes al cruzar un límite. NAT44 traduce IPv4↔IPv4. Basic NAT de tradición RFC3022 traduce IP; NAPT (Network Address Port Translation, llamado PAT por múltiples productos) permite multiplexar muchos flujos internos a una IP externa usando puertos de transporte y estado. SNAT cambia dirección origen (y puede cambiar puerto), DNAT cambia destino (y puerto si procede). MASQUERADE es un mecanismo de SNAT en netfilter que selecciona dirección según interfaz en contexto de dirección variable; no es un protocolo nuevo. NAT estático uno a uno usa mapeo fijo; NAT dinámico puede asignar de pool; NAPT asigna puertos para distinguir intercambios. Las implementaciones varían en reglas y gestión de colisiones.

```mermaid
flowchart LR
 A["10.7.1.10:53000"] --> N["NAT 192.0.2.5"]
 B["10.7.1.11:53000"] --> N
 N -->|"192.0.2.5:40000"| S["203.0.113.20:443"]
 N -->|"192.0.2.5:40001"| S
```

Dos clientes internos eligen mismo sport, protocolo TCP y mismo destino. Gateway asigna diferentes puertos externos, conserva destino. Ejemplo modelo:
| Tupla original C→S | Tupla externa C'→S |
|---|---|
| TCP 10.7.1.10:53000 → 203.0.113.20:443 | 192.0.2.5:40000 → 203.0.113.20:443 |
| TCP 10.7.1.11:53000 → 203.0.113.20:443 | 192.0.2.5:40001 → 203.0.113.20:443 |

Paquete de retorno S:443→192.0.2.5:40000 debe encontrar mapeo y restaurar destino 10.7.1.10:53000; análogo para 40001. El servidor remoto observa IP/puerto externos, no sabe IP original por cabecera IP traducida. No confundir con proxy que termina conexión y crea otra. NAT altera metadatos de paquete, no por sí mismo termina TLS ni lee HTTP. 
Una red real puede tener más de una IP externa, mapeos con distintos grados de dependencia de destino, filtrado dinámico y protocolos adicionales. El modelo elige asignación por 5-tupla y retorno peer exacto de forma explícita; **no representa el comportamiento exigido por RFCs ni un NAT Linux real**. En estándares NAT, mapping behavior y filtering behavior son conceptos diferentes. Dependencia del endpoint: según implementación, la misma tupla interna puede reutilizar mapeo para diferentes destinos, o no. Que exista mapeo no implica que se permita retorno o solicitudes desde cualquier origen. No intentar atravesar NAT no autorizado.

## 2. Qué cambia en los bytes y checksums

En IPv4, IP header checksum protege campos de cabecera: cambiar IP requiere actualizarlo; igualmente TTL en routing. TCP y UDP incluyen pseudoheader de IP origen/destino y protocolo/longitud. Cambiar IP o puertos altera su checksum calculado, por lo que NAT debe mantener coherencia (recomputar o ajustar incrementalmente según aritmética de complemento a uno). Para UDP IPv4 sin checksum (campo cero), semántica de omisión especial (R52). TCP sequence/ACK no cambian por simple NAPT; algunos mecanismos que modifican payload/protocolos tienen otros desafíos, no los simulamos. NAT no recalcula checksum de archivo/application criptográfica salvo otras capas; si protocolo autentica información que se traduce, puede haber incompatibilidad. IPsec AH y NAT clásico presentan problemas al proteger cabeceras modificadas; NAT traversal específico pertenece a módulos posteriores.

ICMP no tiene puertos TCP/UDP. Echo incluye identificador y secuencia; NAT puede traducir identificador y validar/correlacionar. Mensajes ICMP de error citan paquete desencadenante; para una traducción funcional, NAT puede necesitar traducir coherentemente cabecera externa y cabeceras citadas (según versión, tipos y normas). Si no entrega señal de MTU al origen, PMTUD puede fallar. No asumir que simple reescritura IP de estos mensajes basta. Fragmentos posteriores pueden no contener cabecera transporte: NAT debe tratar estado/reensamblaje según implementación, más complejo que clave de 5-tupla.

## 3. Estado y capacidad

Una tabla de seguimiento de flujos (conntrack) y tabla NAT están relacionadas, no son lo mismo. El estado facilita asociar paquete de ida/vuelta y evaluar políticas; una regla puede crear bindings NAT, y paquetes siguientes usan la asociación. TCP posee estados de transporte; los estados reportados por firewall/conntrack son inferencias propias (NEW, ESTABLISHED, RELATED, INVALID u otros), no equivalentes a ESTABLISHED del socket. UDP no tiene conexión TCP pero puede crear pseudoestado temporal. Timeouts varían por protocolo, fase y tipo de tráfico, políticas, límites y sistema; el demo usa 30 segundos inventados y reloj inyectado exclusivamente para enseñar expiración, **no recomendación productiva**.

Ejemplo t0 mapeo 40000; t29 tráfico aceptado puede refrescar hasta t59 en nuestro modelo; t30 sin refresco en otro caso expira. Paquete tardío no encuentra traducción; consecuencia depende protocolo/app. En un firewall real la recarga de reglas no implica necesariamente eliminación de entradas existentes; no vaciar tabla de seguimiento en producción. Un failover sin sincronización de estado puede interrumpir sesiones, aunque IP flotante y rutas se mantengan. 

Puertos son finitos. Un pool de 3 puertos TCP asignados exclusivamente por flujo limita a 3 simultáneos en el modelo; UDP tiene espacio distinto. El NAT real puede reutilizar puertos según origen/destino/protocolo/política, reservar rangos, múltiples IP, asignación por usuario, límites/timeouts. No extrapolar 65535 "conexiones máximas universales"; importan memoria, tamaño tabla, algoritmo, uso real y control de clientes. Efectos: timeouts, falta de nuevas conexiones, latencia por retries. Métricas autorizadas: uso de tabla conntrack, fallos asignación, tasas de nuevas conexiones, sesiones por fuente, expiración y puertos; no generar carga para agotar tabla.

## 4. NAT no es firewall

La ausencia de mapeo entrante puede impedir comunicaciones no solicitadas según diseño NAT, pero eso no autentica, no autoriza aplicaciones ni garantiza segmentación. Una regla DNAT puede publicar servicio, NAT travesía/protocolo puede abrir canales según políticas, IPv6 puede no usar NAT; un proceso local en LAN puede acceder datos sin cruzar NAT. Firewall debe expresar qué flujos permite y registrar/validar políticas; aplicación valida identidad y permisos, DB aislada y cifrado. 
NAT también dificulta trazabilidad: varios clientes pueden compartir IP externa, y puerto/tiempo/contexto necesitan correlación con registros internos autorizados. No atribuir una IP pública compartida a persona. Logs NAT pueden contener datos sensibles; minimización, reloj sincronizado, retención y acceso conforme a política. 

**Práctica:** [07-E](laboratorios/07E-nat.md); [07-F](laboratorios/07F-dnat.md). **Fuentes:** R82–R84.
