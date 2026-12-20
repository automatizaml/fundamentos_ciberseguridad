# Evaluación integradora — 100 puntos

[Índice](README.md) · [Soluciones y rúbrica](soluciones.md)

**Duración orientativa:** 3–4 horas. Consultar lecciones y programas, no soluciones hasta terminar. Entregar razonamiento y evidencias de ejecución offline (salidas, código, pruebas y diagramas), sin datos reales ni consultas de red externas. Cada supuesto debe declararse. Las preguntas evalúan comprensión, no memoria de sintaxis.

## A. Selección, política y forwarding (20 puntos)

1. (8) Escribe una tabla con ruta default vía 192.0.2.1 métrica 10; 198.51.100.0/24 vía 192.0.2.2 métrica 20; 198.51.100.64/26 vía 192.0.2.3 métrica 90; ruta blackhole 198.51.100.70/32. Decide 198.51.100.70, .71, .13 y 203.0.113.8. Justifica cada elección. ¿Por qué el default de métrica 10 no gana?
2. (6) Ejecuta resolver() con los tres ejemplos de 07-B. Explica orden de prioridad, continuación tras ausencia de coincidencia en tabla especial y descarte terminal por marca. Dibuja una ida por WAN2 y retorno por WAN1: ¿qué estados podrían faltar?
3. (6) Describe qué ocurre en dos routers con TTL inicial 3; qué sucede con MTU insuficiente y DF=1. Separa IP destino de MAC destino de cada enlace. Explica qué observa el nodo emisor si llega un ICMP de error.

## B. Plano de control (10 puntos)

4. (6) Dibuja el grafo G del laboratorio C. Calcula costo mínimo R1→R4 antes y después de eliminar ambas direcciones de R2–R3, comprueba con Python. ¿Qué faltaría para usar el resultado en una red real?
5. (4) Contrasta OSPF y BGP: alcance, información intercambiada, política, riesgo de prefijos incorrectos. Explica por qué BGP no es simplemente Dijkstra entre AS.

## C. Traducción y publicación (20 puntos)

6. (10) Dibuja una traducción NAPT para dos clientes 10.7.1.8 y 10.7.1.9 que usan el mismo puerto TCP 51000 hacia 198.51.100.10:443; pública 192.0.2.5 y pool 40000/40001. Identifica las cuatro tuplas ida/retorno por cliente. Predice tercero TCP y expiración exacta al segundo 30 en modelo. ¿Qué diferencia hay con una implementación real?
7. (6) Reglas de 07-F: cliente 198.51.100.10 vs 203.0.113.10 hacia TCP/443, y cliente permitido hacia 5432. Distingue traducción, resultado de política y acceso a recursos. Dibuja cinco condiciones adicionales para que servicio HTTPS funcione.
8. (4) Dirección WAN ficticia 100.72.1.1: clasifica, explica doble NAT/CGN y por qué DDNS no resuelve publicación. ¿Con IPv6 global se necesita política? ¿Qué resuelve DNS64 y qué resuelve NAT64?

## D. ICMP, captura y MTU (25 puntos)

9. (9) Genera seis tramas del PCAP. Presenta tabla con número, IP origen/destino, TTL externo, protocolo, tipo/código ICMP externo, tamaños y significado. Identifica en 4 y 6 la cita y puerto/protocolo originales. Explica la diferencia entre filtros de protocolo externos y campos decodificados dentro de una cita.
10. (6) Calcula fragmentación de payload IP de 3000 bytes en MTU 1400, IHL=5, DF=0: bytes de datos, offsets de 8 bytes, MF, tamaño total. Repite DF=1. Verifica con código.
11. (5) Calcula MSS teórico IPv4 y IPv6 en MTU 1400, sin opciones; máximo payload UDP IPv6. Un túnel añade 60 B y enlace exterior MTU 1500: calcula presupuesto IP interior. No confundir MSS, MTU y tamaño de trama.
12. (5) Explica por qué ping no garantiza HTTPS, traceroute puede mostrar asteriscos y sus tiempos no prueban dónde se congestiona un enlace; qué mensaje ICMPv4 y ICMPv6 son esenciales para PMTUD.

## E. Proyecto del caso SAD (25 puntos)

13. (15) Diseña un esquema ficticio con gateway/proxy, app Python, DB PostgreSQL, respaldo y gestión. Usa prefijos separados, política de entrada y flujos explícitos por familia; publica solo servicio previsto, justifica rutas y retorno. Presenta matriz origen/destino/proto/puerto/familia/política/justificación. Diagnostica un 504 al firmar y una carga grande que se interrumpe, sin proponer cambios inmediatos ni retry ciego.
14. (10) Ejecuta la suite, registra versión, total y salida. Añade al menos dos tests no redundantes (p. ej. empate, regla sin coincidencia, expiración o frontera de fragmento). Explica resultados y qué no prueba el modelo. Si herramientas de catálogo no están presentes, regístralo; no inventes evidencia.

Umbral didáctico sugerido: 80/100 y al menos la mitad de cada bloque. Una configuración real, exposición externa o prueba no autorizada no cuenta como evidencia de aprendizaje.
