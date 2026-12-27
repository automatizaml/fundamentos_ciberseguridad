# L16-rollback · Fallo intermedio y rollback

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../20-transacciones-y-concurrencia.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k multibyte_limit_rolls_back -v
python3 -m unittest discover -s tests -k rollback_version_fault -v
~~~

## Interpretar resultados

**Oráculo:** texto de bytes >65536 422 sin doc; error tras UPDATE deja versión 1 y una fila.

El fallo falla a propósito en memoria con monkeypatch; verifica estado y no sólo status.

## Extensión de práctica
Diseña un fallo en escritura del evento y oráculo de ausencia de modificación.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
