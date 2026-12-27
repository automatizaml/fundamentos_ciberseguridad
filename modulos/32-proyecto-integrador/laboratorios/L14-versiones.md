# L14-versiones · Crear, leer y versionar

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../24-documentos-y-versiones.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k create_read_roundtrip -v
python3 -m unittest discover -s tests -k strict_version -v
python3 -m unittest discover -s tests -k cas_stale -v
~~~

## Interpretar resultados

**Oráculo:** create/read devuelve texto exacto, digest; bool/string 422; CAS obsoleto 409.

La versión es contador, no identificador secreto. PUT exige expected_version.

## Extensión de práctica
Agrega utf8 sintético y compara digest sobre bytes, no caracteres.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
