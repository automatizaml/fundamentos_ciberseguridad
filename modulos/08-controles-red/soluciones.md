# Soluciones y rúbrica

[Índice](README.md) · [Evaluación](evaluacion.md)

Puntuar razonamiento, precisión de evidencia y límites; no exigir mismo diseño si satisface contrato.

| Ítem | Criterio | Pts |
|---:|---|---:|
| 1 | TCP443 input web4 allow; UDP443 default deny; IPv6 TCP443 web6 allow; TCP5432 forward app-db allow; input default deny. 5 decisiones, 3 razón (proto/familia/cadena, no identidad/recurso). | 8 |
| 2 | A contiene por cadena, proto, CIDR, dport; conflicto, B inalcanzable. Invertir admite subconjunto B. Detector cobertura por una anterior, no unión/solapes/semánticas de otras plataformas. | 5 |
| 3 | ACK inicial denegado_sin_estado, SYN nuevo, SYNACK y ACK permitido_estado, dato t29 renueva vencimiento59, t30 permitido y vence60, t60 denegado. 4 secuencia, 3 explicación retorno/zona, capacidad y simplificación. | 7 |
| 4 | Ruta típica bridge: entrada→prerouting DNAT→lookup→forward→postrouting→contenedor según topología; port externo 443 puede verse 8443. nftables usa base/hooks/prioridades; UFW gestor, Docker reglas backend; iptables -S solo filter v4 del frontend por defecto. | 5 |
| 5 | Underlay lleva encapsulado, overlay IP interior. 10.8.2.7 sede, 10.8.4.7 gestión, origen desde sede false, no autoriza SSH. MTU 1420, MSS v4 1380/v6 1360. IPsec SPD/SAD/ESP e IKE, WireGuard peers/prefijos UDP, app TLS independiente. | 8 |
| 6 | Externo se conserva 198.51.100.4, proxy previo por contrato toma 198.51.100.4; host distinto 421, POST 405. Contrato de metadata y TLS por tramo (backend validado); no identidad derivada de IP. | 8 |
| 7 | Ejecución (200, b'backend-sintetico') y (404, b'fuera-de-contrato'); dos servers locales fijos, regeneración cabecera, sin TLS/auth/concurrencia; si no habilitado, error registrado más modelo lógico. | 4 |
| 8 | Tokens 3→2→1→0→0, tres sí, cuarta no. t2 tokens2→0 sí. Dos instancias independientes pueden multiplicar presupuesto, CGN/IP compartida, usar identidad y costo. | 6 |
| 9 | Falta backup-datos, prohibido proxy-datos, extra proxy-gestión. No implica transitive reachability ni permiso de app. Publicación, hook/backend y CNI enforcement/selección + direcciones. | 7 |
| 10 | firma propia permitida; otro tenant deny tenant; t120 sesion; mfa=false mfa; lector permiso; desconocido riesgo_o_desconocido. PDP decide, PEP impone; entradas supuestamente verificadas, sin propietario individual dentro de tenant ni token real. | 8 |
| 11 | L4 metadatos, proxy enruta/termina TLS según caso, WAF HTTP visible, cuota/concurrencia; autorización objeto/tenant en app/DB conforme arquitectura. No seguridad absoluta ni inspección HTTP cifrado no terminado. | 4 |
| 12 | 4 diagrama y redes, 4 matriz requerida/prohibida por familia/retorno, 3 capas/identidad/egress, 4 OT, impacto y límites de prueba. | 15 |
| 13 | s1 permite borde/proxy y PDP deniega tenant; s2 deniega host observado. 504: backend/proxy, DB o recursos, estado/idempotencia; 429 cuota vs saturación. Cambio reversible, minimizar datos. | 7 |
| 14 | 3 registro pruebas/versión, 4 tests (2 cada), 1 límites reales. | 8 |

## Diseño orientativo (12)

| Origen | Destino | Servicio | Familia y política |
|---|---|---|---|
| Cliente | Proxy ingreso | TCP443 | v4/v6 prevista, TLS, no gestión pública |
| Proxy | App | TCP8443 | red privada, identidad workload y TLS validado |
| App | DB | TCP5432 | privada, cuenta DB mínima/tenant |
| Gestión VPN/ZTNA | Administración | SSH u operación específica | identidad fuerte, red separada y acceso por recurso |
| Backup | DB | servicio de respaldo definido | copia verificada, mínimo permiso, red propia |
| DB/proxy | Egress no definido | cualquiera | denegar; autorizar solo dependencias justificadas |
| Internet | DB/gestión/backend directo | cualquiera | denegar nuevas conexiones |

El retorno de flujos válidos tiene política stateful o equivalente y rutas, no autorizar conexiones nuevas por reverse port. No publicar DB. Proxy y app son fronteras: aunque un workload participa en dos redes, no tiene permiso automático a todo. Identificar roles, propietario, disponibilidad, registro y vigencia. En OT, zona IT y zona industrial conectadas por DMZ e intermediarios aprobados, no acceso directo de oficina a control; evaluar consecuencias físicas, coordinación de ingeniería y control local. No escaneo activo.

## Ejemplo de pruebas de aceptación (documentales)

| Prueba | Esperado | Evidencia simulada o futura |
|---|---|---|
| HTTPS frontend cliente autorizado | allow TCP / recurso permitido cuando identidad válida | Motor reglas + proxy de aula; TLS real no probado |
| Acceso directo DB desde proxy | deny | Matriz sintética |
| Retorno de sesión admitida | estado reconocido | Modelo estado.py |
| Destino gestión peer sede | peer gestión; otro origen rechazado | wg_prefijos.py |
| Lectura cross-tenant pese a red permitida | PDP deny | zero_trust.py |
| Cuota agotada | denegación, no consumo extra | limite.py |

No inferir que las simulaciones acreditan un despliegue. Una futura prueba en infraestructura propia aislada exige autorización, inventario, ventana, versión, protección de datos y recuperación.
