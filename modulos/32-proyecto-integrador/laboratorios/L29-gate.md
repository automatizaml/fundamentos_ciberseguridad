# L29-gate · Gate basado en evidencia

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../41-auditoria-y-gate.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k test_gate -v
~~~

## Interpretar resultados

**Oráculo:** HOLD ante falta, vencimiento, scope y estado; todo favorable HUMAN_REVIEW_REQUIRED.

Digest fixture no evidencia real; gate no aprueba automáticamente.

## Extensión de práctica
Marca native-rls NOT_RUN y fecha inválida y comprueba pendientes.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
