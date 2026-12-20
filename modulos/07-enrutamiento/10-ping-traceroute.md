# 7.10 — Ping, traceroute, mtr y límites de evidencia

[Índice](README.md) · [Anterior](09-mtu-fragmentacion.md) · [Siguiente](11-pcap-rutas.md)

**Objetivos:** distinguir mecanismos de medición, interpretar resultados sin deducir mapas falsos ni confundir pérdida de respuestas con pérdida de tránsito.

## 1. Ping y tiempos

Ping intenta enviar Echo Request y espera Echo Reply, según permisos y OS. TTL/Hop Limit informado es **restante de la respuesta**, no distancia exacta sin conocer valor inicial y comportamiento; retorno puede ser distinto. RTT total incorpora procesamiento, cola, ruta de ambos sentidos, scheduling y timestamp. 4 respuestas hipotéticas 20,25,22,33 ms: min20, max33, promedio25, pérdida0/4; no estimar p99 estable con cuatro muestras. Si 3/4, pérdida de respuestas observada25%; no sabes dónde se perdió request/reply o si hubo rate limit. No multiplicar ping por carga, no usar broadcast/flood ni contactar destinos públicos. 

OS y versiones difieren: Linux iputils usa `ping -c 1 127.0.0.1` para una solicitud loopback IPv4; macOS opciones BSD, Windows `ping -n 1 127.0.0.1`. No equivalentes todas banderas (timeout, DF, tamaño). Loopback no atraviesa gateway; ping solo demuestra procesamiento local si disponible. Herramienta ausente o permiso insuficiente: no observado. No instalar/elevar privilegios para hacer pasar test. En entorno de verificación ping no instalado.

## 2. Traceroute: idea fundamental

TTL IPv4/Hop Limit IPv6 limita saltos. Router donde TTL se agota descarta y puede devolver ICMP Time Exceeded; emisor razona sobre saltos con sondas de límites crecientes. Variantes con UDP, ICMP Echo o TCP según herramienta. Respuesta final puede ser ICMP port unreachable (UDP habitual), Echo Reply o respuesta TCP según técnica. No hay garantía de que todos routers respondan, ni que todas sondas sigan camino de app. Aquí **no ejecutamos traceroute de red ni generamos sondas externas**; interpretamos traza ficticia y el Time Exceeded del PCAP.

```text
destino ficticio
1  R1  1 ms  1 ms  2 ms
2  *   *     *
3  R3  8 ms  9 ms  8 ms
4  destino 20 ms 21 ms 19 ms
```
Segundo salto no contestó; destino respondió. No es correcto afirmar “tráfico se corta en salto 2”. Asterisco = sin respuesta en plazo. Router puede priorizar reenvío, limitar generación de ICMP, o existir pérdida de vuelta. Dirección que responde puede pertenecer a interfaz distinta. RTT de salto desde origen y vuelta, no latencia exclusiva del enlace previo; restas de RTT no son medidas directas. Si R2 80 ms y destino20 ms, no inferir que R2 agrega80 ms al tráfico: respuesta control lenta, forwarding rápido o retorno diferente.

## 3. ECMP, túneles, MPLS y asimetría

ECMP puede distribuir sondas a distintos enlaces si cambian atributos usados por hash, observando IP distintas en mismo límite; no significa necesariamente bucle. Túnel puede ocultar saltos físicos, MPLS cambia TTL/visibilidad según configuración. ICMP generado puede retornar por ruta distinta. Algunas plataformas restringen topología. No usar traceroute como mapa exacto ni para buscar infraestructura ajena. mtr y pathping suelen enviar múltiples sondas a saltos; aumentan impacto y requieren ámbito. Solo ayuda y loopback propio opcional con límites (no se ejecutaron). Modelo reenvio simula dos routers.

## 4. Diagnóstico por combinación de capas

| Evidencia | Hipótesis próximas (no causa única) |
|---|---|
| DNS falla pero ping loopback responde | Resolver, nombre/cache, no prueba exterior |
| Ping no responde pero HTTP sí | Echo filtrado/limitado; servicio devuelve respuesta |
| Ping funciona, TCP refused | No listener, rechazo activo/política |
| Ping funciona, TCP timeout | Filtrado, retorno, pérdida, familia/dirección |
| TCP conecta y TLS falla | SAN/cadena/certificado/ALPN |
| HTTP 502/504 | Proxy/upstream, TLS interno, DB/pool, ruta/timeout |
| Solo datos grandes se atascan | PMTU/DF, app límite, congestión o plazo |
| Asteriscos y destino responde | Falta de respuestas de control, no interrupción demostrada |

Definir prueba por objetivo/alcance, no siempre ping primero. No probar puertos al azar; ver configuración/sockets propios. El modelo diagnóstico recibe booleanos o None para solicitud HTTPS nueva de contexto definido (DNS→ruta→TCP→TLS→HTTP); no obtiene observaciones. False = fallo observado, no causa; None = sin evidencia. TCP False y HTTP True en mismo flujo es incoherente bajo modelo: quizá evidencia de otra hora/endpoint/proxy/reutilización; revisar. No aplicar a QUIC o conexión reutilizada sin adaptar. 

## 5. Seguridad y evidencia

No usar ping/traceroute para detectar máquinas ajenas ni evaluar redes de terceros. Coordinar con proveedor, permiso, punto, datos mínimos, duración y finalidad. En producción recopilar mínimas evidencias autorizadas, no publicar IP/MAC/rutas/tokens/PCAPs, asegurar fecha/correlación. Este módulo no requiere acceso administrador a VPS. Si herramienta falla por permiso, documentarlo. PCAP sintético presenta evidencia repetible offline.

**Práctica:** [07-H](laboratorios/07H-icmp.md), [07-I](laboratorios/07I-pcap.md), [07-K](laboratorios/07K-diagnostico.md). **Fuentes:** R77, R86, R88–R89.
