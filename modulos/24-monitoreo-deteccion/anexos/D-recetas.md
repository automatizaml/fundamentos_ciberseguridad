# Anexo D — 74 recetas diagnósticas

[Índice](../README.md). Modelo local y criterios orientativos para recursos de aula autorizados. No modificar servicios, activar reglas o automatizar respuestas contra producción. Consulta [staging](E-staging.md) para criterios pendientes.

| N.º | Síntoma | Laboratorio | Razonamiento | Evidencia requerida |
|---:|---|---|---|---|
| 1 | JSON inválido | [evento](../codigo/evento.py) | Valida contrato y cuenta rechazo | Evento sintético rechazado |
| 2 | Campo inesperado | [evento](../codigo/evento.py) | No almacenar dato crudo, revisar versión schema | Negativo y contador |
| 3 | Log con newline | [evento](../codigo/evento.py) | Rechaza valor fuera dominio; serialización JSON | Prueba newline |
| 4 | Hora sin zona | [reloj](../codigo/reloj.py) | Exige UTC/offset y conserva origen | Caso negativo |
| 5 | Orden incierto | [reloj](../codigo/reloj.py) | Intervalos de error, secuencia y causalidad | Resultado indeterminado |
| 6 | Drift NTP | [reloj](../codigo/reloj.py) | Verifica tracking, offset y fuentes autorizadas | Observación staging |
| 7 | PRI inválido | [syslog](../codigo/syslog.py) | Comprueba rango y parser versión | Rechazo |
| 8 | SD no soportado | [syslog](../codigo/syslog.py) | Marca perfil no válido, no inventar parse | Fixture negativo |
| 9 | Secreto en propuesta log | [redaccion](../codigo/redaccion.py) | Allowlist antes de emisión | Campos minimizados |
| 10 | Actor cross-tenant | [redaccion](../codigo/redaccion.py) | HMAC con dominio tenant, no label crudo | Distinta ref |
| 11 | Cursor perdido | [rotacion](../codigo/rotacion.py) | Compara inode, generación y offset | Lectura fixture |
| 12 | Rotación con descriptor viejo | [rotacion](../codigo/rotacion.py) | Seguir hasta cierre y luego nuevo | evt-2, evt-3 |
| 13 | Disco único para app/logs | [capacidad](../codigo/capacidad.py) | Cuota y separación de volumen | Presupuesto/headroom |
| 14 | Cola llena | [spool](../codigo/spool.py) | Marca FULL explícito, evalúa prioridad | No aceptar sin persistir |
| 15 | ACK perdido | [spool](../codigo/spool.py) | Replay y dedup receptor | Durable reopen |
| 16 | Receptor demora | [spool](../codigo/spool.py) | Medir tasa producción y drenaje | Tiempo calculado |
| 17 | Evento repetido | [dedup](../codigo/dedup.py) | ID fuente+evento y hash | DUPLICATE |
| 18 | ID reutilizado | [dedup](../codigo/dedup.py) | No sobrescribir payload; conflicto | CONFLICT |
| 19 | Mismo ID otra fuente | [dedup](../codigo/dedup.py) | Escopo fuente/generación | NEW |
| 20 | Cadena truncada | [integridad](../codigo/integridad.py) | Compara checkpoint previo | Rechazo |
| 21 | Cadena recalculada | [integridad](../codigo/integridad.py) | Anclaje independiente | Rechazo reescritura |
| 22 | Archivo cambiado | [fim](../codigo/fim.py) | Contrasta release/ticket | Hash distinto |
| 23 | Archivo ausente | [fim](../codigo/fim.py) | Distingue missing vs borrado autorizado | MISSING |
| 24 | Symlink | [fim](../codigo/fim.py) | No seguir enlace en perfil | SYMLINK |
| 25 | Permiso sudo atípico | [auth](../codigo/auth.py) | Correlaciona actor, fuente y ticket | Caso de revisión no ataque |
| 26 | Proxy 504 | [nginx](../codigo/nginx.py) | Tiempos upstream y total, cola | Clase 5xx |
| 27 | Upstream ausente | [nginx](../codigo/nginx.py) | No equivale a 0ms, revisar código | None |
| 28 | Ruta no normalizada | [nginx](../codigo/nginx.py) | Dimensionar templates, no path personal | Rechazo |
| 29 | Pg media alta | [db](../codigo/db.py) | Delta ms/calls ponderado | Cálculo |
| 30 | Pg reset counters | [db](../codigo/db.py) | Marca RESET, no delta negativo | RESET |
| 31 | Windows ID homónimo | [windows](../codigo/windows.py) | Verifica proveedor, canal y registro | Rechazo provider |
| 32 | Security log limpiado | [windows](../codigo/windows.py) | Corrobora mantenimiento autorizado | Evento 1102 normalizado |
| 33 | Contenedor reinicia | [proc](../codigo/proc.py) | Exit, OOM, recursos y release | Staging sin acción |
| 34 | RSS alta | [proc](../codigo/proc.py) | Unidades y cgroup/host separados | kB→bytes |
| 35 | CPU idle ambiguo | [proc](../codigo/proc.py) | Diferencia tiempo CPU y elapsed | Monotónico |
| 36 | Counter baja | [counter](../codigo/counter.py) | Distingue reset y pérdida entre scrapes | Delta observado |
| 37 | Una muestra | [counter](../codigo/counter.py) | No inventar rate | Rechazo |
| 38 | Métricas no parsean | [exposicion](../codigo/exposicion.py) | Contrasta formato y campos | Muestra fixture |
| 39 | Counter error mayor total | [exposicion](../codigo/exposicion.py) | Contrato y tests | Rechazo |
| 40 | Series multiplicadas | [cardinalidad](../codigo/cardinalidad.py) | Elimina ID de request y revisa churn | 1 vs 100 |
| 41 | Histogram p95 cola | [histograma](../codigo/histograma.py) | Verifica buckets y volumen | None cola no acotada |
| 42 | Buckets desordenados | [histograma](../codigo/histograma.py) | No agregar, corregir contrato | Rechazo |
| 43 | Ratio error mal agregado | [slo](../codigo/slo.py) | Suma malas / suma total | Tasa global |
| 44 | Total cero | [slo](../codigo/slo.py) | SLI desconocido, alerta ausencia | None |
| 45 | Burn corto alto | [slo](../codigo/slo.py) | Comprueba ventana larga/volumen | No firing prematuro |
| 46 | For no dispara | [alerta](../codigo/alerta.py) | Revisa condición/timing y label estabilidad | Pending vs firing |
| 47 | Condición desaparece | [alerta](../codigo/alerta.py) | Desactiva y clasifica no-data aparte | NO_DATA |
| 48 | Notificaciones duplicadas | [agrupacion](../codigo/agrupacion.py) | Agrupa por env/service, mantiene evidencia | Grupos |
| 49 | Inhibición excesiva | [agrupacion](../codigo/agrupacion.py) | Igualdad env/service obligatoria | No suppress dev |
| 50 | Loki stream explosion | [cardinalidad](../codigo/cardinalidad.py) | Labels acotados; metadata protegida | Presupuesto cardinalidad |
| 51 | LogQL parser error | [consulta](../codigo/consulta.py) | Validar schema, contar inválidos aparte | Staging |
| 52 | Cruce tenant consulta | [consulta](../codigo/consulta.py) | Scope del principal, no variable panel | SQL param aula |
| 53 | Evento tardío | [ventana](../codigo/ventana.py) | Watermark y política de corrección | LATE |
| 54 | Ventana cerrada | [ventana](../codigo/ventana.py) | Revisa end y atraso permitido | Bins |
| 55 | Trace parent ausente | [trazas](../codigo/trazas.py) | Comprueba propagation y sampling | Rechazo grafo |
| 56 | Trace ciclo | [trazas](../codigo/trazas.py) | No calcular duración inválida | Rechazo |
| 57 | Duración hija solapada | [trazas](../codigo/trazas.py) | No sumar spans paralelos | 120ms end-to-end |
| 58 | Fallos seguidos éxito | [auth](../codigo/auth.py) | Revisión misma identidad/tenant/ventana | Alerta sintética |
| 59 | Fallos de tenant distinto | [auth](../codigo/auth.py) | No mezclar sujetos | Sin alerta |
| 60 | Sigma no coincide | [sigma](../codigo/sigma.py) | Verifica mapeo campo y condición | Negativo |
| 61 | Decoder Wazuh inválido | [sigma](../codigo/sigma.py) | Test fuente JSON de aula en logtest | Pendiente |
| 62 | Egreso fuera matriz | [flujo](../codigo/flujo.py) | Corrobora política y contexto autorizado | REVIEW |
| 63 | Flujo correcto pero datos indebidos | [flujo](../codigo/flujo.py) | Verificar política app, no inferir por puerto | Revisión |
| 64 | Canario ausente | [watchdog](../codigo/watchdog.py) | Salud colector vs entrega | PIPELINE_STALE |
| 65 | Colector sin heartbeat | [watchdog](../codigo/watchdog.py) | Escalar monitor independiente | COLLECTOR_STALE |
| 66 | Logs frescos incompletos | [calidad](../codigo/calidad.py) | Compara esperados vs únicos | Coverage .5 |
| 67 | Timestamp futuro | [calidad](../codigo/calidad.py) | Revisa reloj y negocia ingest | Rechazo futuro |
| 68 | EPS alto | [capacidad](../codigo/capacidad.py) | Estima bytes y compresión, no costo fijo | GB decimales |
| 69 | Retención corta | [capacidad](../codigo/capacidad.py) | Revisa obligaciones y storage independiente | Dimensionamiento |
| 70 | Regla muchos FP | [evaluacion](../codigo/evaluacion.py) | Matriz y prevalencia, revise umbral/triage | Precision/recall |
| 71 | Regla no detecta casos | [evaluacion](../codigo/evaluacion.py) | Analiza FN y fuente, añade pruebas | Recall |
| 72 | Pipeline evento conflictivo | [pipeline](../codigo/pipeline.py) | Minimiza, dedup, preserva estado de conflicto | CONFLICT |
| 73 | Pipeline inválido | [pipeline](../codigo/pipeline.py) | Rechaza schema, contabiliza | INVALID |
| 74 | Gate con pendientes | [gate](../codigo/gate.py) | No habilitar producción; responsable y evidencia | PENDIENTE |
