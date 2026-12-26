# E · Comprobaciones de staging pendientes

Todas NO_EJECUTADO. No hay acceso a servicios reales. Cada ensayo requiere propósito, autorización escrita, ambiente aislado propio, datos sintéticos, límites de costo/tiempo, plan de aborto/limpieza, dueño, evidencia con expected/observed y versión. Si requiere servicio externo, detenerse hasta contar con permisos y sandbox. No aplicar a producción.

| ID | Área | Verificación propuesta | Evidencia exigida | Estado |
|---|---|---|---|---|
| S01 | Alcance | Confirmar alcance autorizado y exclusiones con dueño de negocio | Matriz firmada/fecha; no interfaz crítica omitida | NO_EJECUTADO |
| S02 | Activos | Reconciliar inventario real de entorno aislado autorizado | Población y activos sin dueño resueltos | NO_EJECUTADO |
| S03 | Método | Revisar metodología y límites con dirección competente | Versión aprobada, reglas UNKNOWN, autoridad | NO_EJECUTADO |
| S04 | Datos | Validar completitud/detección y población de incidentes autorizados | Cobertura y sesgos medidos | NO_EJECUTADO |
| S05 | Modelo | Elicitar tasa/severidad con expertos y fuentes apropiadas | Rangos, razones, fecha, validación | NO_EJECUTADO |
| S06 | Modelo | Validar modelo con observaciones independientes si existen | Error y estabilidad reportados, límites | NO_EJECUTADO |
| S07 | Modelo | Revisar dependencia y costos compartidos | Sin duplicidad; causas comunes evaluadas | NO_EJECUTADO |
| S08 | Tratamiento | Verificar eficacia de control en entorno representativo | Contratos positivos/negativos, residual reevaluado | NO_EJECUTADO |
| S09 | Aceptación | Confirmar autoridad, vigencia y obligaciones aplicables | Acta real protegida, sin restricción vulnerada | NO_EJECUTADO |
| S10 | SGSI | Verificar edición y referencia licenciada de requisitos | Matriz de aplicabilidad completa | NO_EJECUTADO |
| S11 | SoA | Comparar controles necesarios con referencia oficial completa | Inclusiones/exclusiones justificadas y estado | NO_EJECUTADO |
| S12 | Política | Aprobar política y objetivos por autoridad real | Aprobación verificable, comunicación | NO_EJECUTADO |
| S13 | Documentos | Comprobar control de versión y acceso a procedimientos | Vigente identificable, copia de emergencia | NO_EJECUTADO |
| S14 | Competencia | Evaluar habilidad y suplencia de roles críticos | Tarea observada, formación y retest | NO_EJECUTADO |
| S15 | Cambios | Evaluar cambio representativo y rollback autorizado | Aprobación, pruebas, actualización riesgos | NO_EJECUTADO |
| S16 | BIA | Entrevistar dueños de procesos en calendario normal/crítico | Curvas, MTPD, RTO/RPO/MBCO aprobados | NO_EJECUTADO |
| S17 | Dependencia | Inventariar recursos y dependencias reales de staging | Grafo y capacidad de operadores verificados | NO_EJECUTADO |
| S18 | Restore | Restaurar copia PostgreSQL sintética propia en destino aislado | Integridad, punto y versión; módulo 27 | NO_EJECUTADO |
| S19 | Restore | Restaurar copia SQL Server sintética propia en destino aislado | Cadena y validación; módulo 27 | NO_EJECUTADO |
| S20 | Restore | Reconciliar DB y almacenamiento de objetos en staging | Ninguna referencia crítica faltante | NO_EJECUTADO |
| S21 | Restore | Probar autorización por tenant tras restauración | Pruebas de rutas y roles, positivo/negativo | NO_EJECUTADO |
| S22 | RAG | Reconstrucción/restauración de índice y permisos ficticios | Versiones y permisos reconciliados, lookup | NO_EJECUTADO |
| S23 | Correo | Probar flujo reanudable y cola idempotente sin destinatarios reales | Resultado y expiración, sin duplicados | NO_EJECUTADO |
| S24 | Identidad | Ensayar recuperación de acceso controlada de cuenta aula | Procedimiento, suplente, revocación | NO_EJECUTADO |
| S25 | RTO | Medir desde disrupción hasta servicio mínimo validado | Cronología y RTO medido | NO_EJECUTADO |
| S26 | RPO | Validar punto consistente común de todo servicio | RPO medido, reconciliación | NO_EJECUTADO |
| S27 | Capacidad | Carga sintética acotada propia y autorizada | MBCO y tiempo de vaciado observado | NO_EJECUTADO |
| S28 | Failback | Ensayar retorno/reconciliación en staging aislado | Sin duplicación y control de escritura | NO_EJECUTADO |
| S29 | BCP | Ejercicio de operación alternativa y cierre de proceso de aula | Actividades mínimas y aprobaciones | NO_EJECUTADO |
| S30 | Crisis | Ejercicio con suplente, comunicaciones sin terceros | Registro decisión, condiciones de retorno | NO_EJECUTADO |
| S31 | Terceros | Revisión de contrato/responsabilidad por rol competente | Requisitos, evidencias y salida | NO_EJECUTADO |
| S32 | Salida | Ensayar exportación y portabilidad de fixture en staging | Datos/formatos reconciliados, retención | NO_EJECUTADO |
| S33 | KRI | Conciliar denominadores, frescura y escalamiento | UNKNOWN/NA correctos; alertas críticas | NO_EJECUTADO |
| S34 | Auditoría | Auditoría interna autorizada de objetivos y criterios reales | Independencia, hallazgos y cobertura | NO_EJECUTADO |
| S35 | Mejora | Retest de acción correctiva en ambiente representativo | Causa y eficacia verificadas | NO_EJECUTADO |
| S36 | Dirección | Revisión de desempeño y riesgos real bajo autoridad | Acta, recursos, responsables y fechas | NO_EJECUTADO |
| S37 | BCMS | Verificar plan y programa de continuidad conforme criterios aplicables | Planes, ensayos, revisión y alcance | NO_EJECUTADO |
| S38 | Integridad | Verificar custodia, versión y clasificación de evidencias reales | Minimización, acceso, retención | NO_EJECUTADO |
