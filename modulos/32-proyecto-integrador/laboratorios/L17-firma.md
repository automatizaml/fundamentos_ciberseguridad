# L17-firma · Versión, digest e intención

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../25-intencion-firma.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k intent_stale -v
python3 -m unittest discover -s tests -k intent_confirmation -v
python3 -m unittest discover -s tests -k intent_wrong_digest -v
~~~

## Interpretar resultados

**Oráculo:** versión anterior 409; confirm false 422; digest erróneo 409.

La intención se guarda sólo si actor autorizado y bytes/version coinciden; no es firma real.

## Extensión de práctica
Diseña acto con versión vigente y explica ausencia de identidad civil acreditada.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
