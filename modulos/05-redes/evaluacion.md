# Evaluación del módulo 05 — 100 puntos

Duración sugerida: 3–4 h, además de las prácticas. Entrega un Markdown con cálculos, diagramas, resultados de código, interpretación, limitaciones y fuentes. Solo datos de documentación, archivos sintéticos y loopback propio. No se exige captura real ni herramientas adicionales; tampoco usar equipos de terceros.

| Parte | Puntos |
|---|---:|
| A. Modelos y encapsulación | 15 |
| B. Direccionamiento y segmentación | 25 |
| C. Ethernet, ARP y modelo VLAN | 20 |
| D. PCAP y comprobaciones | 25 |
| E. Diagnóstico y evidencia | 15 |
| Total | 100 |

## A. Modelos y encapsulación (15)
1. Describe el camino aplicación–UDP–IPv4–Ethernet en un ejemplo dentro del mismo enlace. Ubica cada función en ambos modelos. (5)
2. Explica qué cambia al cruzar un router en el supuesto sin NAT, y qué ocurre si TTL llega a cero. Diferencia IP final y MAC siguiente salto. (5)
3. Distingue integridad accidental (checksum), autenticidad y confidencialidad. ¿Puede una cabecera con checksum válido probar que el emisor es genuino? (5)

## B. Direccionamiento y segmentación (25)
1. Divide 192.0.2.0/24 en cuatro /26 y calcula red, primer y último host convencional, broadcast, máscara y cantidad. (8)
2. Determina si .77/26 y .126 están en el mismo prefijo; repite con .128. Explica por qué esto no demuestra alcanzabilidad. (4)
3. Verifica si 192.0.2.0/25 y 192.0.2.64/26 se solapan; escribe una prueba que falle para configuración solapada y otra que pase para prefijos adyacentes. (5)
4. Diseña cuatro zonas IPv4/IPv6 no solapadas para usuarios, app, datos y gestión, con puertas de enlace ficticias, justificación de tamaños y matriz de flujos esperados. Incluye análisis de /31, /32 e IPv6 /64. (8)

## C. Ethernet, ARP y modelo VLAN (20)
1. Genera una tabla de offsets para Ethernet II con y sin tag; decodifica TCI 0xA00A. (5)
2. Observa las tres filas sintéticas de vecinos, propone significado y alternativas de revisión sin concluir “ataque”. (5)
3. Ejecuta vlan_modelo.py: explica p1→portal, difusión de p1, difusión de p3 y entrada p4 VID30. Escribe una prueba negativa adicional que respete el contrato del modelo. (7)
4. Distingue segmentación lógica, autenticación y firewall. (3)

## D. PCAP y comprobaciones (25)
1. Genera el PCAP en entorno nuevo. Demuestra el tamaño global, suma de longitudes de registros y tamaños capturados. (6)
2. Construye tabla de tramas con número, EtherType exterior/interior si aplica, VLAN, tipo, TTL/Hop Limit, IP origen/destino y puertos donde correspondan. Usa lector propio. (8)
3. Explica pseudoheader UDP y padding Ethernet, y demuestra qué resultado da alterar un byte de payload en memoria y recortar el archivo en memoria (ver 05-F). No transmitas los bytes. (7)
4. Elige cuatro filtros del anexo C, predice registros y, si tienes Wireshark, comprueba. Describe diferencia entre filtro BPF y filtro de visualización. (4)

## E. Diagnóstico y evidencia (15)
1. Ejecuta loopback_udp.py y documenta datos exactos recibidos, dirección y puertos. Explica qué prueba y qué no. (5)
2. Define hipótesis alternativas para un vecino ausente e interfaz DOWN; tres consultas locales adecuadas y sus límites. (5)
3. Ejecuta suite y agrega prueba propia. Documenta versión, salida, retorno, alcance y diferencias con producción. (5)

Se recomienda lograr al menos 80/100 y cumplir todas las condiciones de seguridad antes de avanzar. Resultados de práctica no equivalen a una certificación. No se otorga puntaje por actividad fuera de alcance; repetir en laboratorio autorizado.
