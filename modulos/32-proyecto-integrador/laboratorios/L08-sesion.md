# L08-sesion · Sesiones opacas y digest

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../17-sesiones-revocacion.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k auth_digest_only -v
python3 -m unittest discover -s tests -k auth_wrong_format -v
~~~

## Interpretar resultados

**Oráculo:** DB tiene digest no token; formato incorrecto 401.

El token aleatorio se prueba en servidor; no es JWT ni MAC de password.

## Extensión de práctica
Explica por qué hash de 256 bits aleatorios no necesita scrypt y no debe loguearse.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
