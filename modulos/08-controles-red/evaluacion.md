# Evaluación integradora — 100 puntos

[Índice](README.md) · [Soluciones](soluciones.md)

**Tiempo orientativo:** 3–4 horas. Todos los casos son ficticios. Puedes usar lecciones y programas, no soluciones hasta terminar. Entrega cálculo, evidencia offline, decisiones justificadas, diagramas y límites. No modificar hosts, redes de producción, VPN, reglas, contenedores o sistemas OT.

## A. Firewall, estado y plataformas (25 pts)

1. (8) Para cada uno, decide acción, regla y razón en REGLAS de politica.py: Internet IPv4→192.0.2.10 TCP443 input; mismo UDP443; IPv6 2001:db8:9::7→2001:db8:8::10 TCP443 input; 10.8.2.7→10.8.3.20 TCP5432 forward, luego input. Explica por qué no se obtiene autorización a documento de un allow.
2. (5) Regla A deny, forward TCP5432 desde 10.8.0.0/16 a 10.8.3.0/24; B allow desde 10.8.2.0/24 a 10.8.3.20/32. ¿B oculta? Obtén el resultado de auditar_reglas.py. ¿Qué si cambia el orden? ¿Qué limitación tiene detección de cobertura?
3. (7) Simula flujo TCP del laboratorio C, ACK inicial, SYN autorizado, SYNACK reverso, ACK, DATOS a t=29, DATOS a t=30, DATOS a t=60 si última actividad fue t=30 y TTL=30. Explica límites del modelo, retorno y capacidad.
4. (5) Dibuja camino de cliente a contenedor publicado 443→8443. Identifica DNAT, decisión de ruta, forward y postrouting. Contrasta nftables, UFW y backend Docker; explica por qué iptables -S sola no resuelve política efectiva. No efectuar cambios.

## B. VPN y proxy (20 pts)

5. (8) Dibuja underlay/overlay. Dados peers sede(/16), gestión(/24), decide 10.8.2.7 y 10.8.4.7; ¿se recibe este último como origen desde sede autenticada? ¿AllowedIPs equivale a autorización SSH? Si MTU exterior 1500, overhead estimado 80 B, calcula IP interior y MSS IPv4/IPv6 sin opciones. Contrasta IPsec, WireGuard y TLS app.
6. (8) Modelo de proxy: peer externo 198.51.100.4 y cabecera 10.8.4.7; otro peer 10.8.1.10 y cabecera 198.51.100.4. ¿Cliente efectivo? ¿Qué pasa con host distinto y POST? Explica por qué confianza depende de contrato de borde y no de header. Dibuja conexiones TLS independientes.
7. (4) Ejecuta proxy_local.py en host de desarrollo autorizado. Interpreta 200 y 404, y la IP regenerada. Explica por qué no es proxy productivo. Si no se permiten sockets, documenta bloqueo y prueba lógica 08-F.

## C. WAF, segmentación, Zero Trust (25 pts)

8. (6) Token bucket capacidad 3, tasa1, cuatro pedidos costo1 t=0, a t=2 costo2. Calcula tokens y decisión. ¿Dos instancias independientes ofrecen cuota global? ¿Por qué IP no siempre buena clave?
9. (7) Con matriz SAD, falta backup→datos; se agrega proxy→datos y proxy→gestión SSH. Ejecuta verificar() y separa faltantes, prohibidos y extras. Explica diferencia entre segmentación red y autoridad de app; cómo Docker y NetworkPolicy dependen de enforcement.
10. (8) Contexto firmante empresa-a, autenticada, MFA=true, dispositivo gestionado, riesgo bajo, expira=120. Decide firma propia t=50, lectura otro tenant, firma t=120, firma propia sin MFA, firma como lector, lectura con riesgo desconocido. En cada caso identifica motivo. Explica PDP/PEP y una limitación de zero_trust.py.
11. (4) Distingue firewall L4, WAF, proxy, protección recursos. ¿Qué control aplica a operación de lectura de documento de otro tenant con solicitud HTTP válida? ¿Qué falla si tráfico TLS no es visible? ¿Puede WAF garantizar ausencia de vulnerabilidades?

## D. Arquitectura, operación y evidencia (30 pts)

12. (15) Proyecto SAD: diseña zonas ingreso/app/datos/gestión/backup, política por familia, lista de flujos requeridos y negativos, proxy y VPN de gestión, baseline de identidad, egress y retorno; documenta control proveedor/host/contenedor/app. Dibuja arquitectura y matriz con dueño, razón y prueba. Incluye escenario OT documental con DMZ y flujo oficina→control no justificado; explica riesgo físico y coordinación.
13. (7) Fixture eventos s1 y s2: interpreta decisiones sin atribuir causalidad indebida. Caso 504 firma, expresa dos hipótesis y consulta de estado/idempotencia; caso 429, distingue cuota del tenant de saturación global. Propuesta de revisión reversible y minimización de logs.
14. (8) Ejecuta suite, aporta log/versión/conteo. Añade dos tests no redundantes: frontera y negativo; explica modelo vs evidencia real y limita alcance.

Umbral orientativo 80/100 y mitad de cada bloque. Una prueba sin autorización o modificación real no es evidencia aceptable.
