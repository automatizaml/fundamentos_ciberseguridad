# L11-roles · Objeto, role y finalidad

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../18-autorizacion.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k reader_cannot_create -v
python3 -m unittest discover -s tests -k hr_private_reader -v
python3 -m unittest discover -s tests -k readonly_mutation -v
python3 -m unittest discover -s tests -k nonowner_editor -v
python3 -m unittest discover -s tests -k list_hr_private -v
~~~

## Interpretar resultados

**Oráculo:** reader crea/edita 403; HR de otro 404; manager propio 200; lista HR vacía.

No basta rol; comprobar objeto/owner y propósito; manager sólo su tenant.

## Extensión de práctica
Cambia un fixture de operations a hr y predice listado y lectura.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
