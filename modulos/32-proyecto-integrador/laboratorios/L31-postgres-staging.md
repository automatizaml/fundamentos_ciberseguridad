# L31-postgres-staging · PostgreSQL y RLS nativas

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../21-postgres-rls.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
**Estado:** NO_EJECUTADO. Requisitos de staging, no comandos de producción. Ver [runbooks](../README.md#runbooks).

## Interpretar resultados

**Oráculo:** rol runtime no owner/BYPASSRLS, fixture A/B y sin contexto, rollback, contrato API.

Seguir runbook 03. SQL y adaptador preparados no ejecutados aquí. Confirmar contexto transaccional con pool y concurrencia.

## Extensión de práctica
Probar rollback y reutilización A→B→sin contexto; documentar cualquier diferencia.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
