# L18-reintento · Idempotencia

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../25-intencion-firma.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k intent_idempotency -v
python3 -m unittest discover -s tests -k intent_conflict -v
~~~

## Interpretar resultados

**Oráculo:** misma clave+payload devuelve id y replay true; payload cambiado 409.

Se consulta registro antes de grabar nuevo; actor+tenant+idem delimitan.

## Extensión de práctica
Agrega caso de dos actores usando misma clave y analiza unicidad por actor.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
