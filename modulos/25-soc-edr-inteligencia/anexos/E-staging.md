# Anexo E — 33 verificaciones de staging NO ejecutadas

[Índice](../README.md). Todas NO_EJECUTADO. Entorno aislado propio autorizado, versiones disponibles, datos ficticios, mínimos permisos, sin egress ni notificaciones a terceros. No ejecutar respuestas disruptivas, aislamiento, cuarentena, Live Response, Active Response, captura ni acciones en producción. Cada prueba requiere alcance, responsable, recursos, positivo/negativo, evidencia, stop, rollback y cierre; controles de plataforma que impliquen cambios se dejan como tabletop hasta autorización separada. No convertir pendiente en aprobado.

| N.º | ID gate | Criterio | Evidencia esperada | Estado |
|---:|---|---|---|---|
| 1 | soc_oncall | Dueños y horario, contacto alternativo | Tabletop de turno y reconocimiento | NO_EJECUTADO |
| 2 | escalation | P1 y caso unknown, canal supervisado | Acta de escalamiento | NO_EJECUTADO |
| 3 | dr_case | Restauración de expediente de prueba | Estado/versiones e integridad | NO_EJECUTADO |
| 4 | channel_delivery | Aviso de aula al receptor de prueba | Ack y pérdida observada sin enviar a personas | NO_EJECUTADO |
| 5 | policy_access | Roles nominativos y separación owner/aprobador | Positivo/negativo autorización | NO_EJECUTADO |
| 6 | inventory_real | Inventario de VM de aula reconciliado | Scope, owner y fuente | NO_EJECUTADO |
| 7 | edr_agent | Agente propio compatible y enrolamiento | Heartbeat y version (no producción) | NO_EJECUTADO |
| 8 | process_telemetry | Proceso inocuo de aula observado | ID estable, campos mínimos | NO_EJECUTADO |
| 9 | network_telemetry | Flujo permitido de aula sin captura ajena | Agregado, canario y scope | NO_EJECUTADO |
| 10 | tamper_protection | Política de protección y auditoría | Revisión de configuración, no desactivar | NO_EJECUTADO |
| 11 | platform_isolation | Capacidad y dependencias de aislamiento | Sólo simulación tabletop; cualquier ensayo real requiere autorización nueva | NO_EJECUTADO |
| 12 | policy_rollback | Versión anterior y recuperación de política de prueba | Retest controlado y evidencia | NO_EJECUTADO |
| 13 | xdr_incident | Caso sintético multifuente | Correlación y no cruce tenant | NO_EJECUTADO |
| 14 | hunting_kql | Consulta lectura agregada en sandbox | Comparación con fixture | NO_EJECUTADO |
| 15 | osquery | Binario disponible y consulta de archivo propio | Resultado limitado y scope | NO_EJECUTADO |
| 16 | sysmon | Provider/channel en VM propia autorizada | Evento inocuo redactado | NO_EJECUTADO |
| 17 | wazuh_sensor | Agente y manager de aula, FIM inocuo | Logtest y cobertura | NO_EJECUTADO |
| 18 | yara_engine | Regla de marcador y dos textos propios | Positivo/negativo | NO_EJECUTADO |
| 19 | sigma_backend | Mapper y conversión a backend de aula | Regla testeada | NO_EJECUTADO |
| 20 | stix_validator | Versión y validador oficial disponibles | Indicador válido y fallo controlado | NO_EJECUTADO |
| 21 | taxii_endpoint | Servicio de aula con páginas sintéticas sin egress | Cursor, retry y auth aprobados | NO_EJECUTADO |
| 22 | misp | Colección de fixtures, distribución restringida | Permisos y marking | NO_EJECUTADO |
| 23 | opencti | Conector offline/fixture, no envío tercero | Enriquecimiento y permisos | NO_EJECUTADO |
| 24 | feed_kev | Advisory autorizado y matriz de afectación | Fuente/fecha y alcance, sin descarga aquí | NO_EJECUTADO |
| 25 | feed_epss | Datos versionados oficiales o fixture | Fecha, modelo, no probabilidad host | NO_EJECUTADO |
| 26 | tlp_real | Aprobación distribución y scope | Acta de revisión, no transferencia real | NO_EJECUTADO |
| 27 | sharing_contract | Condiciones de proveedor/uso y privacidad | Revisión responsable, no asesoría legal | NO_EJECUTADO |
| 28 | endpoint_evidence | Colección mínima de fixture en VM | Custodia y origen, no memoria/datos reales | NO_EJECUTADO |
| 29 | evidence_chain | Hash, checkpoint y rol independiente | Prueba modificación | NO_EJECUTADO |
| 30 | tenant_scope | Dos identidades ficticias, scope server-side | Negativo cross-tenant | NO_EJECUTADO |
| 31 | response_approval | Workflow supervisor distinto y expiry | Solicitudes aceptadas/rechazadas, no acción | NO_EJECUTADO |
| 32 | soar_engine | Playbook dry-run sin acciones externas | Idempotencia y error handling | NO_EJECUTADO |
| 33 | restore_test | Restore de reglas/casos/telemetría de aula | Integridad, funcionalidad y tiempo | NO_EJECUTADO |

Si contexto ambiguo, permiso insuficiente, datos reales, efecto no esperado o costo/impacto, detener. Gate es didáctico, no habilita producción.
