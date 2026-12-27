# L04-limites · Validación y presupuesto de cuerpo

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../15-validacion-entrada.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k body_limit -v
python3 -m unittest discover -s tests -k content_encoding -v
python3 -m unittest discover -s tests -k content_type -v
python3 -m unittest discover -s tests -k validation_redacted -v
~~~

## Interpretar resultados

**Oráculo:** 413 tamaño excesivo; 415 tipo/codificación; 422 sin reflejar entrada.

JSON pasa por Boundary antes de DTO; la cota de bytes de dominio es posterior. No hay HTTP parser adversarial externo.

## Extensión de práctica
Añade un campo extra ficticio a login y verifica que no aparece en error.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
