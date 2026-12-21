# 18.17 — Auditoría, seguridad de logs, métricas y detección de deriva

[Índice](README.md) · [Laboratorio Q](laboratorios/Q-auditoria.md) · [Código](codigo/auditoria.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio Q.

Un sistema documental necesita responder quién intentó qué, cuándo y sobre qué ámbito, conforme a la finalidad. Registrar solamente lo necesario: identificador de actor, tenant validado, recurso o referencia no sensible, operación, resultado, timestamp de servidor, correlación con petición/transacción, revisión de aplicación y, cuando corresponda, causa categorizada. Evitar cuerpo de documento, tokens, URI, parámetros de consulta, credenciales y datos personales innecesarios. El evento de auditoría de éxito debe concordar con commit; fallos pueden requerir canal separado para no desaparecer por rollback. Un log que dice éxito antes de confirmar la transacción no prueba una firma.

El log de aplicación responde a la intención del actor; motor registra actividad de roles SQL y diagnósticos; proxy registra transporte. Un rol compartido por la API no identifica por sí solo al usuario final. Correlacionar de forma verificable y proteger integridad/acceso/retención. El administrador no debe modificar o eliminar evidencia a través del mismo flujo de aplicación; usar almacenamiento separado cuando corresponda, controles de retención y revisión. Un hash sin raíz de confianza no acredita autoría ni impide que un atacante reescriba todos los registros.

PostgreSQL dispone de parámetros de logging: log_connections, log_disconnections, log_min_duration_statement y otros. No habilitar log_statement=all por defecto sobre un servicio con datos sensibles; puede introducir datos privados, overhead y costos. log_parameter_max_length y log_parameter_max_length_on_error controlan aspectos de parámetros registrados, pero consultas literales y mensajes de error pueden igualmente revelar información. Verificar pipeline completo, redacción, muestras y acceso. pg_stat_activity muestra actividad, y pg_stat_statements agrega estadísticas de consultas normalizadas con límites; roles/permisos determinan visibilidad, extensión y configuración requieren preparación. Los textos de consulta no son datos apropiados para exponer a clientes ni subir a GitHub.

Métricas: conexiones activas/espera del pool, espera de locks, latencia p50/p95/p99, transacciones fallidas, duración de transacción, cancelaciones, tasa de errores, tamaños de tablas/índices, edad de autovacuum, replicas y atrasos, frescura de backups. No interpretar una métrica aislada; correlacionar con volumen y ventanas. Cambios de ACL y RLS merecen alertas/revisión por identidad de migración. Comprobar pg_policies, relrowsecurity, relforcerowsecurity y atributos de runtime. No usar un rol admin para probar acceso de usuario.

auditoria.py genera un evento JSON con una lista cerrada de cinco claves y correlación numérica. No almacena ni firma eventos, ni añade timestamp; se focaliza en minimización y validación de contrato. En producción, añade tiempo, recurso adecuado y protección conforme a requisitos y revisa el acceso al propio log. Para probar, comparar conjunto de claves y resultados esperados en lugar de buscar cadenas sensibles.

## Referencias

R319, R320, R321; consultar [fuentes primarias y versiones](../../docs/referencias.md).
