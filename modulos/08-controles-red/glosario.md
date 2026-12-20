# Glosario del módulo 08

[Índice](README.md)

| Término | Definición contextual |
|---|---|
| ACL | Lista de control de acceso; semántica de orden/acción depende de implementación. |
| Accept | Veredicto de aceptación en contexto; otros puntos de control pueden denegar. |
| AllowedIPs | Prefijos asociados a un peer WireGuard para selección de salida/origen de entrada. |
| Anti-replay | Protección contra aceptación repetida de mensajes protegidos antiguos según protocolo. |
| Backend de firewall | Implementación de las reglas efectivas, no solo frontend visible. |
| Base chain | Cadena nft ligada a hook con tipo/prioridad/política. |
| CNI | Interfaz/ecosistema de networking de contenedores, política depende de plugin. |
| Conntrack | Seguimiento de flujos del kernel Netfilter. |
| Conducto OT | Vía de comunicación controlada entre zonas con requisitos de seguridad. |
| Default deny | Denegar si no se satisface política explícita de permiso. |
| DMZ | Zona intermedia que reduce exposición entre redes. |
| DNAT | Traducción destino, antes de ruta en ciertos hooks. |
| Drop | Descartar paquete sin respuesta de rechazo explícita en dicho control. |
| Egress | Tráfico de salida del contexto sujeto a política. |
| East-west | Tráfico lateral entre servicios/workloads. |
| Encapsulación | Incorporar datagrama/protocolo dentro de otro. |
| ESP | Encapsulating Security Payload de IPsec. |
| Fail closed | Fallo produce denegación en lugar de permitir sin decisión; considerar continuidad/seguridad física. |
| Fail open | Fallo permite continuar según diseño; riesgo y aprobación específicos. |
| Firewalld | Gestor Linux con zonas/políticas y runtime/permanent. |
| Forward proxy | Intermediario que gestiona salida de clientes a destinos. |
| Forwarding | Reenvío de paquete hacia otro destino; no implica permiso. |
| Full tunnel | Encaminar tráfico general por túnel según familia/política. |
| Graceful degradation | Continuidad controlada con capacidades limitadas, no bypass de autorización. |
| Hook | Punto de intervención de Netfilter. |
| IKEv2 | Protocolo de negociación/gestión de asociaciones IPsec. |
| Ingress | Tráfico de entrada; en Kubernetes también tipo API para acceso HTTP/HTTPS. |
| IPsec | Arquitectura de protección a nivel IP con políticas y asociaciones. |
| Least privilege | Mínimo permiso necesario para operación concreta. |
| Listener | Socket preparado según protocolo/dirección/puerto, no confirma accesibilidad externa. |
| mTLS | TLS con autenticación mutua según configuración PKI. |
| Microsegmentación | Política granular entre workloads/recursos. |
| MSS | Límite de payload TCP anunciado; distinto de MTU. |
| MTU | Tamaño máximo de unidad de datos de capa considerada. |
| Namespace de red | Contexto de recursos de red (Linux). |
| Netfilter | Subsistema de procesamiento/filtrado de paquetes Linux. |
| nftables | Framework de reglas y objetos de Netfilter. |
| NetworkPolicy | API Kubernetes de política de red L3/L4 según plugin. |
| OT | Tecnología operacional que monitoriza/controla procesos físicos. |
| Overlay | Red lógica sobre red de transporte. |
| PDP | Función de decisión de política (PE/PA en modelo NIST). |
| PEP | Punto de aplicación de decisión de política. |
| Policy Administrator | Componente que ejecuta decisiones sobre camino de acceso según ZTA. |
| Policy Engine | Componente que decide acceso conforme evidencia/política. |
| Postura | Señales sobre estado de dispositivo/workload. |
| Prerouting | Hook previo a decisión de ruta en recorrido típico. |
| Publicación de puerto | Reenvío/traducción o binding para exponer servicio según topología. |
| Rate limiting | Limitar tasa/costo de solicitudes según contrato. |
| Reject | Denegar con respuesta de rechazo según protocolo/control. |
| Reverse proxy | Intermediario que representa backends a clientes. |
| RLS | Row-level security: control de filas por políticas de DB. |
| SA | Asociación de seguridad IPsec; unidireccional. |
| SAD | Security Association Database IPsec (también nombre del caso ficticio en curso; distinguir por contexto). |
| SPD | Security Policy Database IPsec. |
| Split tunnel | Solo destinos seleccionados circulan por VPN. |
| Stateful | Control dependiente del estado observado del flujo. |
| Stateless | Decide por paquete/metadatos sin tabla de estado. |
| Tenant | Organización/cliente lógico aislado en sistema multitenant. |
| TLS termination | Endpoint TLS que descifra y procesa tráfico, otro tramo puede cifrarse aparte. |
| Token bucket | Límite por saldo de tokens con reposición y capacidad finita. |
| Underlay | Red de transporte subyacente. |
| UFW | Gestor de firewall Linux de alto nivel. |
| Vencimiento | Frontera de tiempo tras la cual una decisión/estado deja de valer. |
| VPN | Red privada virtual por túnel (protección depende de mecanismo/configuración). |
| WAF | Firewall de aplicaciones web que inspecciona semántica HTTP visible. |
| Wildcard bind | Escucha en direcciones de una familia según SO/socket; no equivale a accesibilidad. |
| WireGuard | Protocolo/interfaz VPN con cryptokey routing. |
| Zero Trust | Arquitectura sin confianza implícita por ubicación; acceso específico evaluado por identidad/contexto. |
| ZTNA | Acceso a aplicaciones/recursos según política Zero Trust. |

Ver [referencias](../../docs/referencias.md) para matices normativos.
