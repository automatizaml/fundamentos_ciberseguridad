# 8.3 — Stateful, seguimiento de conexiones y límites

[Índice](README.md) · [Anterior](02-firewall-reglas.md) · [Siguiente](04-netfilter.md)

**Objetivos:** describir tabla de estado, tráfico de retorno, expiración, asimetría y pérdida de capacidad.

Filtro sin estado mira cada paquete por separado. Una política restrictiva necesita retorno explícito o mecanismo equivalente. Puertos efímeros vuelven impráctico permitir cualquier tráfico de retorno por rango amplio. Un firewall stateful guarda metadatos de flujos y puede evaluar si un paquete encaja en uno existente. No equivale a la sesión del usuario.

## Tupla, dirección y estado

Clave conceptual TCP/UDP: protocolo, IP/puerto origen/destino; zona/namespace y contexto de traducción pueden ser necesarios. Cliente 10.8.2.10:51000 abre TCP a 10.8.3.20:5432. Respuesta invierte extremos. Una regla stateful puede reconocer retorno sin autorizar conexiones nuevas de DB→app.

```mermaid
sequenceDiagram
 participant A as App
 participant F as Control stateful
 participant D as DB
 A->>F: SYN (nuevo)
 F->>D: SYN admitido
 D->>F: SYNACK (retorno)
 F->>A: retorno reconocido
 A->>F: ACK
 F->>D: flujo observado
 D-->>A: datos según estado y política
```

Conntrack Linux clasifica flujos (NEW, ESTABLISHED, RELATED, INVALID, UNTRACKED); son clasificaciones del seguimiento, no estados de máquina TCP del proceso. New no significa necesariamente solo SYN, established no certifica finalización de handshake TLS ni aplicación. UDP carece de handshake; se relacionan datagramas por tupla y temporizadores. RELATED puede relacionar errores ICMP u otros flujos dependientes según protocolo/configuración. Invalid puede reflejar asimetría o paquetes fuera de contexto, no necesariamente ataque. No habilitar helpers indiscriminadamente.

Sistemas reales manejan retransmisiones, flags, secuencias, ventanas, fin, RST, timeouts separados, NAT, zonas y concurrencia. Dependen del camino observado. Retorno por otro router sin estado compartido puede no reconocerse. En alta disponibilidad, failover de IP no garantiza continuidad de estado, NAT o sesión.

## Modelo reproducible

[estado.py](codigo/estado.py) usa tabla indexada por Flujo, canónico y con zona. reverso() conserva zona y protocolo e intercambia extremos. Solo abre TCP con SYN y permitir_nuevo=True. Espera SYNACK reverso, ACK ida y luego acepta DATOS/ACK. CERRAR elimina de inmediato (no representa cierre TCP real). UDP usa DATAGRAMA en dos sentidos. Transición inválida no renueva estado; expiración ocurre cuando t≥vencimiento. Reloj entero inyectado, sin espera real.

| t | Evento | Resultado |
|---:|---|---|
| 0 | SYN permitido | nuevo, vence a 30 |
| 0 | SYNACK reverso | permitido_estado |
| 0 | ACK | permitido_estado |
| 0 | DATOS retorno | permitido_estado |
| 30 | DATOS retorno | denegado_sin_estado |

Timeout 30 s puramente didáctico. No es especificación normativa. Los timeouts del kernel y dispositivos cambian por protocolo/estado/configuración. Capacidad finita: nuevo flujo con tabla llena retorna denegado_capacidad, no elimina silenciosamente otro; no se pretende modelar recolección real. No llenar una tabla real para practicar.

Se puede observar una conexión expirar tras inactividad pero atribuir timeout exige comparar tiempos y registros de ambos lados: NAT, proxy, firewall, TCP o app pueden ocasionarlo. Keepalive no sustituye expiración de credenciales. Un acceso revocado puede usar una conexión TCP ya abierta; PEP de recurso debe rechazar la acción.

## Evidencia de estado

Conteo conntrack no mide usuarios: navegadores abren múltiples conexiones, HTTP/2 multiplexa solicitudes, QUIC emplea UDP y un proxy abre conexiones separadas. Cambiar reglas puede producir decisiones distintas para conexiones existentes y nuevas. Planificar qué se conserva y cómo invalidar de forma controlada; no borrar tablas de estado por un síntoma.

**Práctica:** [08-C](laboratorios/08C-estado.md). **Fuentes:** R57, R83, R84, R91, R97.
