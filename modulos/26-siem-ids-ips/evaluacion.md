# Evaluación integradora — 100 puntos

[Índice](README.md). Escenario ficticio de tres servicios SaaS. No requiere instalación real; los ensayos de plataforma sólo puntúan como ejecutados si se observan en VM aislada propia. Completar solución y evidencia antes de leer respuestas.

| Parte | Entregable | Puntos |
|---|---|---:|
| A | Arquitectura con inventario, cinco hipótesis observables, puertos versionados, roles y dimensiones | 15 |
| B | Contrato JSONL, normalización/binding, dedup y conflicto, tiempo UTC/ventana, manejo de rechazo | 20 |
| C | Regla Wazuh atómica y frecuencia, fases de logtest de referencia, FIM y negativos | 15 |
| D | PCAP propio, regla Suricata de marcador, EVE/flow_id, cobertura y métricas de pérdida | 15 |
| E | Consulta e índices, pruebas de aislamiento, retención, privacidad y backup separado | 20 |
| F | Integración, diagnóstico, métricas y gate de adopción con responsables/rollback | 15 |

Por parte: 40% precisión conceptual, 40% evidencia reproducible, 20% interpretación/límites. Recomendación 80/100, además corregir cualquier falla crítica de tenant/privacidad/alcance. No marcar aprobación por texto sin prueba. NO_EJECUTADO no es FAIL ni PASA; si falta motor, demostrar mecanismo local y justificar plan/faltante.

## Preguntas de razonamiento y soluciones orientativas

1. **SIEM vs IDS:** manager puede seguir detectando mientras indexer falla; dashboard historial puede aparentar normal. Medir canario por etapas y health independiente. IDS observa red, no sabe autorización de documento; HIDS y auditoría app complementan.
2. **Sizing:** 50 EPS×1000B×86400×30 = 129,6GB; factor1,2 y una réplica =311,04; reserva20% =388,8GB. No incluye otros consumos. Wazuh sizing por agentes no equivale a EVE raw.
3. **Identidad:** mismo ID/hash reintento; mismo ID/distinto hash conflicto; distinto tenant/binding no se fusiona. Rechazar afirmación tenant incompatible. SQLite prueba parámetros, no DLS/RLS.
4. **Tiempo:** dos eventos segundos 59/60 pueden caer en buckets diferentes; sliding20 incluye frontera t=20,19 no. Diferenciar received y event; un atraso no prueba pico de hechos.
5. **Wazuh:** JSON syntactically valid ≠ decoder; phase2 debe mostrar names; 100260 expected denies; allowed no 100260; frequency3 requiere misma sesión/actor y ventana en 4.14. Logtest no prueba índice ni transporte. 5.x canal/agentes diferente.
6. **Suricata:** PCAP hex propia contiene dos datagramas, ningún socket. SID1000260 de regla propia esperado sólo marcador. Parser Python no motor, -T no prueba semantics, EVE actual sólo si motor offline ejecutado. allowed no equivale app allowed. No instalar ni ejecutar inline.
7. **Flow:** tuple simétrica y namespace sensor/epoch/flow_id exacto. NAT/proxy/tiempo pueden cambiar; asociación por binding y ventana, no causalidad. 9007199254740993 no convertir a float.
8. **Seguridad:** roles por ámbito y DLS/FLS según versión, no filtro UI. Usuario a no ve b aun sin filtro y tampoco en agregaciones/export. No guardar PII los logs. FIM no actor, CVE no explotación.
9. **Continuidad:** hold prevalece, snapshot independiente, restaurar a destino nuevo; medir RPO/RTO y query. Backup OK no certifica restore.
10. **Métricas:** desconocido no TN, denominador cero indefinido. Pérdida por delta con reset, no % sobre contadores ambiguos. Gate 33/71 local, 38 pendientes; no autoriza producción.

## Proyecto

Usar [plantillas](plantillas/README.md) y [taller 8](anexos/F-talleres.md). Entregar resultados de demo e integración, una variación propia por grupo de lecciones, benchmark de modelo claramente separado de medición real, matriz nativa si existe, acta de riesgo. Nombrar tres datos que no se pueden conocer con evidencia disponible y cómo obtenerlos legítimamente.
