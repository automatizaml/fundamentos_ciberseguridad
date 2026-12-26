# Anexo E — 38 verificaciones de staging pendientes

[Índice](../README.md). Todos NO_EJECUTADO. Sólo entorno aislado de aula propio autorizado, fixtures, versiones confirmadas, sin cuentas externas, notificaciones, datos cliente ni captura/red activa; IPS y cambios disruptivos sólo tabletop. Preparación de plataforma requiere revisión separada y snapshot. Anotar owner, versión, hora, positivo/negativo, resultado y evidencia; detener ante fuga tenant, pérdida inesperada o alcance dudoso. No autoriza producción.

| N.º | ID gate | Criterio | Evidencia esperada | Estado |
|---:|---|---|---|---|
| 1 | version | Versión mantenida, OS/arch compatible | Inventario de paquetes y referencias | NO_EJECUTADO |
| 2 | sizing | CPU/RAM/disco reservados, EPS estimado y medido | Base inicial y presupuesto | NO_EJECUTADO |
| 3 | private_network | Matriz real de alcance y conexiones autorizadas | Revisión ACL y listeners de aula | NO_EJECUTADO |
| 4 | tls | CA, identidad, reloj y cert válido | Positivo y rechazo de identidad incorrecta en aula | NO_EJECUTADO |
| 5 | manager | Servidor Wazuh versión elegida operativo | Estado más evidencia de canario | NO_EJECUTADO |
| 6 | indexer | Indexer sandbox operativo | Health, shards y consulta | NO_EJECUTADO |
| 7 | dashboard | Dashboard de aula autenticado | Acceso usuario nominal | NO_EJECUTADO |
| 8 | agent_enroll | Agente desechable inscrito | ID y configuración efectiva | NO_EJECUTADO |
| 9 | agent_retire | Baja de agente de aula autorizada | Acta de retiro y estado | NO_EJECUTADO |
| 10 | groups | Perfil grupo aplicado a un agente | Configuración efectiva | NO_EJECUTADO |
| 11 | logcollector | Canario JSONL en archivo propio | Evento recibido y positivo | NO_EJECUTADO |
| 12 | rotation | Rotación de archivo propio | Conteo antes/después y duplicados | NO_EJECUTADO |
| 13 | json_decoder | Campos dinámicos esperados | Phase 2 logtest | NO_EJECUTADO |
| 14 | atomic_rule | 100260 positivo y allowed negativo | Phase 3 logtest | NO_EJECUTADO |
| 15 | frequency | 100261 sesión y actor/ventana | Secuencia positiva, negativa, borde | NO_EJECUTADO |
| 16 | host_fim | Alta/modificación/baja de archivo aula | Metadata/hash sin contenido | NO_EJECUTADO |
| 17 | sca | Política de versión sobre VM | PASS/FAIL/UNKNOWN y evidencia | NO_EJECUTADO |
| 18 | vuln | Inventario y hallazgo de VM propia | Fecha/versión/aplicabilidad | NO_EJECUTADO |
| 19 | transport | Alerta llega a índice | Canario y lag por etapas | NO_EJECUTADO |
| 20 | mapping_real | Índice lab26 strict | Positivo y tipo inválido | NO_EJECUTADO |
| 21 | bulk_native | Respuesta parcial a documentos propios | Estados por item, retry acotado | NO_EJECUTADO |
| 22 | query | Query DSL exacta con dataset | Conteo y ventana controlados | NO_EJECUTADO |
| 23 | dashboard_filter | Filtro temporal y tenant | Positivo/negativo | NO_EJECUTADO |
| 24 | dls | Analistas a/b y roles | Consulta/agg/export no cruza tenant | NO_EJECUTADO |
| 25 | writer_scope | Identidad escritora mínima | Escritura autorizada y rechazo de lectura | NO_EJECUTADO |
| 26 | health | Monitor inventario, heartbeat y lag | Canario y desconocido separados | NO_EJECUTADO |
| 27 | opensearch_restore | Snapshot del índice de aula y restore aislado | Count, mapping, tests ACL | NO_EJECUTADO |
| 28 | manager_restore | Config/reglas/estado de agentes en copia autorizada | Retest canario, RPO/RTO | NO_EJECUTADO |
| 29 | suricata_install | Versión, config completa y salida limitada | Build-info y alcance | NO_EJECUTADO |
| 30 | suricata_test | Test -T de regla propia | Resultado real del motor | NO_EJECUTADO |
| 31 | pcap_offline | Replay PCAP inocuo sin red | SID positivo y negativo | NO_EJECUTADO |
| 32 | eve_native | Salida EVE del replay | Tipos y flow_id con parser exacto | NO_EJECUTADO |
| 33 | eve_wazuh | EVE a logtest y agente aislado | 100262 esperado y negativo | NO_EJECUTADO |
| 34 | suricata_tuning | Calidad de captura y recursos a partir de fixture/tabla | Checklist y medidas autorizadas, sin captura real aquí | NO_EJECUTADO |
| 35 | ips_tabletop | Política fail-open/closed y rollback | Tabletop, ningún inline real | NO_EJECUTADO |
| 36 | ruleset_change | Revisión/versión y rollback de regla en aula | Diff y retest | NO_EJECUTADO |
| 37 | retention_review | Ciclo de vida y hold revisado | Tabletop y aprobación sin borrado | NO_EJECUTADO |
| 38 | saaS_go_no_go | Riesgos, operación, privacidad y propietario | Acta de piloto, no rollout real | NO_EJECUTADO |
