# L20-supresion · Restricción lógica

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../28-privacidad-minimizacion.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k suppression_roles -v
~~~

## Interpretar resultados

**Oráculo:** editor falla 403; B falla 404; manager A 204; lectura después 404.

Indicador deleted + ledger; versiones persistentes, no borrado físico ni derecho validado.

## Extensión de práctica
Escribe qué derivados habría que eliminar o restringir en arquitectura RAG.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
