# 37. Acciones auditables, idempotencia y autorización

[Índice](README.md) · [Código relacionado](codigo/acciones.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Si un operador propone y otro confirma, la acción necesita identidad, tenant, target, timestamp, estado, versión, aprobador, expiración, rollback y resultado (M25 SOAR). Duplicación de aprobaciones o retry puede aplicar intervención dos veces. Compare-and-swap usa condición WHERE id,tenant,version,state; sólo una fila cambia si esperada coincide. SQLite ledger real con PROPOSED→APPROVED→DRY_RUN_REVIEW→CLOSED; no estado EXECUTED, sin conector. INVALID si salto, STALE_OR_SCOPE si versión incorrecta/tenant. No proporciona auth real ni auditoría completa, es mecanismo educativo.

En real, separar solicitud, aprobación y ejecución; un estado APPROVED puede caducar o quedar inválido si target cambió. Comprobar identidad y versión justo antes del cambio, no confiar en snapshot antiguo. Persistir resultado idempotente y motivo; si API devuelve timeout, no repetir sin reconciliar. Registrar quién autorizó, qué evidencia, alcance, dependencias, rollback y efecto observado. No usar servicio admin general en SOAR para ejecutar cualquier cosa. El riesgo más serio es equivocarse de tenant/servidor y causar indisponibilidad; require fail closed ante ambigüedad.

Ejercicio: actualización a1 tenant a version0 success; repetir stale; tenant b no cambia; salto CLOSED invalid. Revisar evidencia del estado y no confundir "APPROVED" con ejecutado realmente.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con acciones.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
