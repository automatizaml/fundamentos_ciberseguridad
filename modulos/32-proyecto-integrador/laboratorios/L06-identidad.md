# L06-identidad · KDF y errores de credenciales

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../16-identidad-y-passwords.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k scrypt -v
python3 -m unittest discover -s tests -k password_not_plain -v
python3 -m unittest discover -s tests -k unknown_wrong_same -v
~~~

## Interpretar resultados

**Oráculo:** hashes salteados distintos; ningún password plano en DB; mismo error para desconocido y equivocado.

Observa KDF real, sal y comparación; diferencia contraseña de token aleatorio.

## Extensión de práctica
Compara costear KDF por número de workers sin elevar parámetros indiscriminadamente.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
