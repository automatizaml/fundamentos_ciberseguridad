# L02-contratos · Contrato HTTP y readiness

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../14-capas-y-contratos-api.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k readiness -v
python3 -m unittest discover -s tests -k auth_missing -v
python3 -m unittest discover -s tests -k openapi_disabled -v
~~~

## Interpretar resultados

**Oráculo:** live y ready 200; /me sin token 401; documentación automática no expuesta.

Observa diferencia liveness/readiness. Un servicio en restore debe estar vivo pero no listo; no confundir ambos.

## Extensión de práctica
Agrega caso /docs sin purpose con identidad válida; comprueba error cerrado.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
