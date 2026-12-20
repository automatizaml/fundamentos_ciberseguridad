# 6.3 — Fiabilidad, retransmisión, ventanas y rendimiento TCP

[Índice](README.md) · [Anterior](02-tcp-estructura-estados.md) · [Siguiente](04-udp.md)

**Objetivos:** razonar sobre pérdida, RTT, RTO, control de flujo y congestión; identificar evidencia sin deducir prematuramente causa; entender implicaciones para servicios de alto rendimiento.

## 1. Reensamblado y acuses

El receptor usa números de secuencia para colocar bytes de un segmento en el flujo. Supón que el emisor envía segmentos de 1000 bytes [1001,2001), [2001,3001), [3001,4001). El segundo se pierde, el tercero llega. El ACK acumulativo sigue en 2001 (falta el comienzo del intervalo), aunque el receptor pueda almacenar bytes posteriores. Si se negoció SACK (Selective Acknowledgment), se pueden informar los intervalos recibidos fuera de orden, ayudando a evitar retransmitir información innecesaria. Cuando el intervalo faltante llega, el ACK acumulativo puede saltar a 4001. La aplicación TCP no recibe bytes más allá de un hueco antes de que se complete el tramo anterior: head-of-line blocking.

| Segmento que llega | ACK acumulativo conceptual | SACK posible |
|---|---:|---|
| 1001–2000 | 2001 | — |
| 3001–4000 | 2001 | [3001,4001) |
| 2001–3000 | 4001 | — |

Un ACK duplicado puede indicar recepción fuera de orden o pérdida, pero también situaciones distintas. Un segmento visto dos veces por una herramienta no siempre es una retransmisión real: una captura puede duplicar observaciones de interfaces o perder registros. Zero window no es lo mismo que congestión. Analiza ambos sentidos del flujo y puntos de observación.

## 2. RTT y retransmission timeout

RTT (round-trip time) mide el viaje de ida y vuelta de una señal y su respuesta de transporte en el contexto de medición. Varía por cola, ruta, scheduling y delayed ACK. RTO (retransmission timeout) debe tolerar fluctuaciones, no ser un valor fijo igual a RTT. El modelo clásico RFC 6298 usa SRTT (promedio suavizado) y RTTVAR (variabilidad), con granularidad G:

```text
Primera muestra R: SRTT=R; RTTVAR=R/2
Siguientes muestras R':
RTTVAR = (1 - beta)*RTTVAR + beta*abs(SRTT - R')
SRTT   = (1 - alpha)*SRTT + alpha*R'
RTO calculado = SRTT + max(G, 4*RTTVAR)
alpha = 1/8; beta = 1/4
```

Actualizar RTTVAR usando SRTT anterior. Ejemplo didáctico: R=40 ms → SRTT 40, RTTVAR 20, RTO aritmético 120 ms (si G menor). Segunda muestra 60 ms: RTTVAR=0,75*20+0,25*20=20; SRTT=42,5; RTO aritmético 122,5 ms. **No es el RTO final de una pila**: el RFC incluye tratamientos iniciales, mínimos recomendados, backoff y reglas para mediciones ambiguas; los kernels pueden usar algoritmos modernos. Retransmitir produce ambigüedad de qué envío causó su ACK; la regla de Karn evita muestras ambiguas salvo mecanismos que resuelvan la identificación. Un RTO expirado provoca retransmisión y backoff, no necesariamente una ventana de negocio reintentable.

## 3. Control de flujo: rwnd

TCP receptor dispone de buffer. El campo window anuncia cuánto espacio más puede aceptar desde el punto de referencia del ACK; el mecanismo de Window Scale negociado al SYN permite anunciar ventanas mayores que 65535 bytes. La escala se aplica a ventanas posteriores, no a la de los SYN. Cuando el receptor anuncia cero, emisor restringe datos y puede usar mecanismos de persistencia según implementación; significa receptor sin espacio anunciado en ese momento. En aplicación, revisar si el proceso lector se bloqueó o está lento, memoria, colas, backpressure. 

Ejemplo: rwnd = 32 KiB, cwnd = 64 KiB, datos en vuelo 24 KiB. Ventana de envío simplificada min(rwnd,cwnd)=32 KiB; margen aproximado 8 KiB, ignorando dinámica y detalles de segmentos. Si receptor anuncia 128 KiB pero cwnd baja a 16 KiB, manda la congestión. Las ventanas no son permisos de seguridad.

## 4. Control de congestión: cwnd

La red compartida tiene capacidad finita. TCP estima cuánto puede mantener en vuelo sin saturarla. En el modelo clásico Reno (RFC 5681), slow start incrementa cwnd en respuesta a ACKs desde un inicio limitado, crecimiento aproximadamente exponencial por RTT en condiciones ideales; congestion avoidance crece con más cautela aproximadamente lineal por RTT; fast retransmit/fast recovery responden a señales de pérdida como varios ACK duplicados según el algoritmo. Tras expiración RTO, el comportamiento es más conservador. ECN permite marcar congestión en vez de descartar en condiciones de negociación y soporte. Implementaciones como CUBIC o BBR usan dinámicas diferentes; no presupongas un algoritmo por ver TCP. 

No confundir:
- rwnd protege capacidad de receptor (flujo).
- cwnd regula carga sobre camino (congestión).
- MSS (Maximum Segment Size): tamaño máximo de carga TCP que un extremo anuncia recibir en determinado contexto; se apoya en restricciones MTU, y puede resultar menor por opciones/ruta.
- MTU: capacidad de unidad IP sobre enlace; con MTU 1500, IPv4 base 20 + TCP base 20 → límite elemental 1460; IPv6 base 40 + TCP base 20 → 1440. Opciones, extensiones, encapsulación y PMTU reducen presupuesto. No convertir cálculo en configuración automática.
- BDP (bandwidth-delay product): capacidad * RTT en unidades coherentes. Un enlace ideal 100 Mbit/s y RTT 40 ms: 100.000.000*0,04/8=500.000 bytes; para aprovecharlo establemente se necesita ventana efectiva comparable al volumen en vuelo (más consideraciones). Con ventana limitada a 64 KiB, techo ideal 65536/0,04=1.638.400 bytes/s ≈13,1 Mbit/s, ignorando overhead/pérdidas.

## 5. Nagle, delayed ACK, offload, buffers y observabilidad

Pequeñas escrituras pueden combinarse por Nagle; delayed ACK pospone algunos ACK para reducir overhead. TCP_NODELAY puede ser útil para aplicaciones interactivas, pero no es cura universal. No ajustar sysctls por receta: medir latencia, throughput, tamaños, backlog, CPU y recursos primero. TSO/GSO/GRO y offloads cambian lo que observa una captura del host: el SO/NIC puede agrupar o dividir, checksum puede calcularse más tarde. Wireshark puede marcar checksum inválido en ciertos puntos de captura sin que haya corrupción real.

Cola de listen, capacidad de workers, pool DB, memoria de socket, tiempo de aplicación, limitaciones de proveedor y rate limits son distintos. Un proceso puede aceptar y luego estar detenido esperando dependencia; el RTT TCP permanece bueno, TTFB HTTP alto. De forma inversa, pérdida y retransmisiones pueden aumentar tiempo de aplicación aunque su CPU sea baja.

## 6. Seguridad y diagnóstico

Una conexión consume estado en endpoints y dispositivos intermedios. Preservar disponibilidad implica cuotas, control de concurrencia, límites de cola y timeout, autenticación cuando corresponda, monitorización y políticas de red; diseñar y ensayar bajo autorización. Indicadores: retransmisiones, SYN pendientes, resets, tiempos de conexión, backlog, memoria, errores de aplicación. No generar carga de prueba contra redes reales en este módulo. 
- ECONNREFUSED inmediato vs espera hasta timeout: distinguir observando extenso contexto, logs de endpoint, ruta y política.
- RST durante sesión: investigar política, aplicación, proxy, reinicio, plazos.
- TLS timeout tras TCP conectado: no asumir problema de handshake TCP.
- Tiempo de espera en pool de DB: endpoint responde lento por dependencia; no deducir a partir de puerto.

Cada retry de una solicitud puede duplicar efectos si el servidor ya procesó acción y perdió respuesta. La fiabilidad TCP no reemplaza idempotencia, registros transaccionales o confirmación duradera.

**Ejercicio:** calcular BDP a 20 Mbit/s y 80 ms (200.000 bytes), estimar techo con 32 KiB, explicar limitaciones; seguir ACK en PCAP 06-I. **Fuentes:** R57, R59–R61.
