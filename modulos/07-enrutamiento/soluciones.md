# Soluciones orientativas y rúbrica

[Índice](README.md) · [Evaluación](evaluacion.md)

No exigir coincidencia literal de diagramas o interfaces. Puntuar cálculo correcto, explicación y evidencia; descontar si se confunden resultados simulados con garantías de producción. Ver pruebas unitarias para casos límite.

| Ítem | Pauta de corrección | Puntos |
|---|---|---:|
| 1 | .70→blackhole /32; .71→/26 vía .3; .13→/24 vía .2; 203.0.113.8→default .1. LPM precede métrica (en el modelo). Un descarte no es ruta fallida a sustituir por default. 1 pt cada resultado + 4 por justificación. | 8 |
| 2 | Prioridades 50,100,1000: origen 10.7.2.8 a 203.0.113.3, tabla especial; a 198.51.100.5 aplica especial pero sin ruta y sigue principal; marca 7 toma restricción con unreachable. Retorno puede cruzar otra interfaz/router sin estado NAT/filtrado, o fallar validación de origen. 3 selección, 3 explicación. | 6 |
| 3 | TTL 3→2→1 en dos reenvíos; si tercer router necesita reenviar, expira. DF=1 y tamaño supera MTU: no fragmentar, posible ICMPv4 3/4 al origen. IP final no cambia salvo traducción; MAC cambia por enlace. ICMP cita paquete para correlación, no prueba autenticidad. | 6 |
| 4 | R1→R2→R3→R4, 10+10+5=25; link R2–R3 eliminado, R1→R3→R4 35+5=40. Resultados 4 pt; falta detectar eventos, distribuir estado, instalar ruta válida, tiempo y validación, 2 pt. | 6 |
| 5 | OSPF IGP link-state, SPF y áreas; BGP inter-AS política/path vector, atributos y filtros; rutas no necesariamente menor costo. Riesgos de anuncios incorrectos, validar procedencia/prefijos y políticas. | 4 |
| 6 | Cada ida interna→remota, externa→remota; retorno remoto→pública:40000/40001, remoto→privada:51000. Tercero TCP nuevo agota pool didáctico si no expiró; t=30 vence si t=0 última renovación. Peer exacto, pool y timeout simplificados; no son reglas generales. 6 tuplas, 4 explicación. | 10 |
| 7 | 198.51.100.10 TCP443→10.7.2.20:8443 permitido_modelo; 203.0.113.10 mismo destino traducido pero denegado_modelo; 5432 sin publicación. Rutas ida/vuelta, listener/namespace, filtro, TLS, autorización de app o salud del backend. 3 decisión, 3 condiciones. | 6 |
| 8 | 100.72.1.1 ∈ 100.64/10, espacio compartido, no RFC1918. DDNS no crea mapeo ni control aguas arriba. IPv6 global exige política, DNS64 sintetiza AAAA para traducción NAT64, no abre acceso. | 4 |
| 9 | Ver tabla inferior; 5 pt datos, 2 citas, 2 diferencia filtros y límite de observación. | 9 |
| 10 | 1376, 1376, 248 B; offsets 0,172,344; MF 1,1,0; total 1396,1396,268. Suman 3000 B de datos, 3 cabeceras; DF=1 devuelve None en modelo. | 6 |
| 11 | MSS IPv4 1360; IPv6 1340; UDPv6 1352; máximo IP interior 1440 con sobrecarga total 60 B. MSS payload TCP, MTU límite L3, trama incluye L2. | 5 |
| 12 | Echo no prueba listener ni TLS/app; asterisco no prueba equipo caído; respuesta puede estar limitada/filtrada y RTT mide ida y vuelta; IPv4 type3 code4 y IPv6 Packet Too Big type2. | 5 |
| 13 | 5 pt límites y redes, 5 matriz completa y retorno, 5 diagnóstico por evidencia y tratamiento seguro/idempotente. Ejemplo inferior. | 15 |
| 14 | 3 log y versión, 4 pruebas relevantes (2 cada una), 3 límites e interpretación. No penalizar ausencia de herramienta opcional si se documenta. | 10 |

## PCAP (ítem 9)

| Nº | IP externa origen→destino | TTL | IP proto; ICMP tipo/código | trama / IP total (B) |
|---:|---|---:|---|---|
| 1 | 192.0.2.10→192.0.2.20 | 64 | 1; 8/0 | 60/36 |
| 2 | 192.0.2.20→192.0.2.10 | 64 | 1; 0/0 | 60/36 |
| 3 | 192.0.2.10→203.0.113.20 | 1 | 1; 8/0 | 60/36 |
| 4 | 192.0.2.1→192.0.2.10 | 64 | 1; 11/0 | 70/56 |
| 5 | 192.0.2.10→203.0.113.20 | 64 | 17; no aplica | 1442/1428 |
| 6 | 192.0.2.1→192.0.2.10 | 64 | 1; 3/4 | 70/56 |

4 cita IP+ICMP Echo secuencia 2; 6 cita IP+UDP 53000→53001, MTU 1400. Los filtros de visualización pueden ver campos interiores, mientras filtros BPF de capa externa se aplican al protocolo de cabecera externa. No confundir timestamp ficticio con RTT.

## Diseño SAD (ítem 13)

Un posible diseño separa 10.7.1.0/24 ingreso, 10.7.2.0/24 app, 10.7.3.0/24 datos, 10.7.4.0/24 gestión, 10.7.5.0/24 backup. Direccionamiento IPv6 de documentación en diseño paralelo cuando corresponda. No asignarlo a producción. Matriz conceptual, no configuración.

| Origen | Destino | Proto/puerto | Familia | Decisión justificada |
|---|---|---|---|---|
| Clientes autorizados | Proxy ingreso | TCP443 | v4/v6 previstas | Admitir; TLS y autenticación independientes |
| Clientes | Proxy | UDP443 | v4/v6 previstas | Solo si se implementa HTTP/3 explícito |
| Proxy | App | TCP8443 (ejemplo) | v4 privada | Admitir origen concreto y verificar TLS si definido |
| App | DB | TCP5432 | v4 privada | Admitir origen/identidad necesarios; DB no pública |
| Gestión autorizada | Hosts gestionados | TCP22 (ejemplo) | red gestión | Solo canal y origen aprobado; no todo Internet |
| Servicio backup | Destino autorizado | servicio definido en diseño | familia prevista | Mínimo alcance, verificar cifrado/retención |
| Otros | Datos/gestión | cualquiera | ambas | Denegar según política |

Las respuestas de conexiones admitidas requieren rutas inversas y política/estado correspondiente; las celdas no configuran un firewall. En un 504 diagnosticar tramo proxy→app, app→DB, recursos/tiempos y estado de operación. Consultar estado e idempotencia antes de repetir firma. En cargas grandes, contrastar PMTU y errores ICMP con límites de proxy/app, tiempo y almacenamiento. Documentar hipótesis, evidencia y límites antes de cambios.

Se admite otra matriz si justifica acceso mínimo, separa familias y reconoce que segmentación y NAT no reemplazan autenticación/autorización.
