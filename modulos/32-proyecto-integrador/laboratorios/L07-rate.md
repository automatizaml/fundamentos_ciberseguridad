# L07-rate · Límite de intentos y ventana

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../16-identidad-y-passwords.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k login_limit -v
python3 -m unittest discover -s tests -k window_reset -v
python3 -m unittest discover -s tests -k session_cap -v
~~~

## Interpretar resultados

**Oráculo:** noveno intento 429; ventana nueva reinicia conteo; sexta sesión 429.

El intento se confirma incluso si login falla, bucket cerrado por catálogo; no es rate limit distribuido.

## Extensión de práctica
Simula avance del Clock; añade un caso de usuario diferente y comprueba independencia.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
