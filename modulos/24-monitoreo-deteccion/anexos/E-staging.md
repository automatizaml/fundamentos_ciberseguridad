# Anexo E — 32 controles de staging NO ejecutados

[Índice](../README.md). Todos NO_EJECUTADO; no es auditoría. Antes de validar, aprobar alcance, VM desechable propia, versiones disponibles, permisos/identidad, datos ficticios, red privada/egreso bloqueado, presupuesto y rollback. No probar ataques, capturar tráfico ajeno, usar credenciales/documentos reales ni enviar notificaciones a personas. Intentos de lectura negativos sobre recursos explícitamente creados para aula. Sin cambios globales ni fallas deliberadas a sistemas productivos. Detener ante contexto ambiguo, datos sensibles, costo inesperado o impacto. Los preflight son referencias; validar binario y sintaxis.

| N.º | ID gate | Criterio de aceptación | Evidencia | Estado |
|---:|---|---|---|---|
| 1 | clock_sync | Estado UTC/offset/incertidumbre de dos hosts aislados | Cronología consistente y fuente autorizada | NO_EJECUTADO |
| 2 | journald | Unidad propia con cursor, boot y rango | Evento sintético encontrado sin lectura de otros servicios | NO_EJECUTADO |
| 3 | rsyslog_tls | Identidad/entrega autenticada en canal aislado | Certificado válido, negativo autorizado, sin secretos | NO_EJECUTADO |
| 4 | auditd | Registro de evento inocuo definido en VM propia | Correlación serial y lost/backlog | NO_EJECUTADO |
| 5 | windows_events | Canal aula y provider/record/time correctos | Evento sintético, permisos mínimos | NO_EJECUTADO |
| 6 | docker_logs | Driver y rotate con contenedor descartable | Continuidad y drops contabilizados | NO_EJECUTADO |
| 7 | nginx_real | log_format seguro y normalización upstream | Evento sanitizado y caso inválido | NO_EJECUTADO |
| 8 | postgres_real | Agregados sin SQL ni identidades reales | Métricas query; reset diferenciado | NO_EJECUTADO |
| 9 | agent_buffer | Interrupción destino aula, retry/posiciones | Persistencia, límite y replay | NO_EJECUTADO |
| 10 | prometheus_scrape | Target propio privado, timeout, up y ausencia | Muestras y fallo aislado | NO_EJECUTADO |
| 11 | promql_engine | Expresiones de G con fixtures | Resultados esperados y no-data | NO_EJECUTADO |
| 12 | prometheus_rules | promtool check/test, negativos y for | Salida de motor | NO_EJECUTADO |
| 13 | exporter_node | Sólo host de VM propia, permisos mínimos | Métricas CPU/mem/fs y ausencia | NO_EJECUTADO |
| 14 | exporter_blackbox | Target cerrado de aula, no arbitrario | Sonda autorizada/no disponible | NO_EJECUTADO |
| 15 | alertmanager | Grouping/inhibición/silencio y receiver no real | Estado y aviso fixture sin red externa | NO_EJECUTADO |
| 16 | grafana | Datasource/dashboard y acceso lector autorizado | Consulta cruda vs panel, No Data | NO_EJECUTADO |
| 17 | loki | Ingest/query con labels mínimos | Filtro exacto y errores | NO_EJECUTADO |
| 18 | alloy | Validar config, posición y procesado | Canario y replay sin fuga | NO_EJECUTADO |
| 19 | otel | Context/spans y errores collector | Traza sintética sin payload | NO_EJECUTADO |
| 20 | tempo | Backend aislado y consulta por contexto | Traza y permisos | NO_EJECUTADO |
| 21 | wazuh | Agente, manager/logtest y FIM inocuo | Alerta fixture y regla versión | NO_EJECUTADO |
| 22 | sigma_backend | Conversión y campo/condition real | Positivo y negativo en backend | NO_EJECUTADO |
| 23 | ids_network | Sensor propio sin captura de terceros | Fixture sanitizado y salud | NO_EJECUTADO |
| 24 | multi_tenant_auth | Principal A permitido, B rechazado | Prueba por scope servidor, no variable | NO_EJECUTADO |
| 25 | retention | Retención expirada y hold en almacén de aula | Estado y política sin borrar evidencia real | NO_EJECUTADO |
| 26 | log_integrity | Checkpoint externo autenticado | Rechazo truncado/reconstruido | NO_EJECUTADO |
| 27 | backup_restore | Restauración de configs/evidencia sintética | Integridad, función y tiempos | NO_EJECUTADO |
| 28 | tls_delivery | mTLS/validación par y expiración | Eventos transporte sin clave/token | NO_EJECUTADO |
| 29 | notification | Destino de aula y expiración silencio | Aviso de prueba recibido sin cliente | NO_EJECUTADO |
| 30 | end_to_end | Emisión→ingesta→consulta→regla→destino | Canario confirmado | NO_EJECUTADO |
| 31 | cost_capacity | Cuota y métricas de consumo de sandbox | Presupuesto y headroom sin factura privada | NO_EJECUTADO |
| 32 | incident_drill | Simulacro tabletop y expediente | Timeline, decisiones y retest | NO_EJECUTADO |

Definir responsable, fecha, alcance, positivo/negativo, fuente, criterio de detención y retest. Las excepciones requieren motivación, duración y aprobador; no convertir NO_EJECUTADO en aprobado. Un gate pedagógico no autoriza producción.
