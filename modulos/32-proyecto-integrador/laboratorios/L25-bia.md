# L25-bia · RTO/RPO y funcionalidad

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../35-bia-rto-rpo.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k test_recovery -v
~~~

## Interpretar resultados

**Oráculo:** RTO 900s RPO 180s; fallo operativo => HOLD; hora naïve rechazada.

Fecha zonificada, tiempos de escenario, no cron estimado.

## Extensión de práctica
Cambia RPO objetivo a 120s; explica por qué candidato queda HOLD.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
