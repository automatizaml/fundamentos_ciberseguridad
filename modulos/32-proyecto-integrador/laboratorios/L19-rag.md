# L19-rag · Recuperación anterior al modelo

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../26-rag-y-permisos.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k retrieval_acl_first -v
python3 -m unittest discover -s tests -k retrieval_suppressed -v
python3 -m unittest discover -s tests -k list_filtered -v
~~~

## Interpretar resultados

**Oráculo:** A sólo resultado A autorizado; HR privado no; suprimido no aparece.

SQL reduce candidatos antes del descifrado lexical; no LLM ni red.

## Extensión de práctica
Inserta documento B con mismo texto y explica por qué no entra en scoring.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
