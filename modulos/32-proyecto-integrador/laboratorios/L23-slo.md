# L23-slo · Presupuesto de error

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../31-slo-error-budget.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k test_slo -v
python3 -m app.ops
~~~

## Interpretar resultados

**Oráculo:** 20 fallos vs 10 permitidos, burn 2, BREACH; 0 requests NO_DATA.

Cálculo por fixture no medición de rendimiento. Diferencia scrape disponible de éxito funcional.

## Extensión de práctica
Prueba total 10000 bueno 9995 y justifica estado/burn.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
