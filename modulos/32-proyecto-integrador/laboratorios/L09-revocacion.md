# L09-revocacion · Revocación, expiración y baja

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../17-sesiones-revocacion.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k logout -v
python3 -m unittest discover -s tests -k expiry -v
python3 -m unittest discover -s tests -k disabled_user -v
~~~

## Interpretar resultados

**Oráculo:** logout 204 y siguiente 401; expiración exacta y deshabilitado 401.

El test inyecta reloj determinista y cambia enabled de usuario ficticio, sin tocar usuarios reales.

## Extensión de práctica
Verifica caso de token ya revocado y diseño de revocación distribuida.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
