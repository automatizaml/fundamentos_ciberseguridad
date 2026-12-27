# L05-host · Cabeceras, origen y seguridad de respuesta

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../10-proxy-y-headers.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k untrusted_host -v
python3 -m unittest discover -s tests -k security_headers -v
python3 -m unittest discover -s tests -k duplicate_auth -v
~~~

## Interpretar resultados

**Oráculo:** Host no confiable 400; headers no-store/nosniff; Authorization duplicado 401.

El proxy candidato fija Host y elimina forwarding; el test directo no valida nginx. Positivo /live local.

## Extensión de práctica
Explica qué ocurre con headers de origen si hay otro proxy intermedio. Diseña caso de staging.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
