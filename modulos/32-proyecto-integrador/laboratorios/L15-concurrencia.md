# L15-concurrencia · Carrera de actualizaciones

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../20-transacciones-y-concurrencia.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k cas_threaded -v
~~~

## Interpretar resultados

**Oráculo:** una versión 2 y un 409; dos filas de versión total.

Dos threads reales actualizan desde misma versión en SQLite; cada operación transaccional.

## Extensión de práctica
Repite varias veces en copia de fixture, no inferir rendimiento PG de SQLite.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
