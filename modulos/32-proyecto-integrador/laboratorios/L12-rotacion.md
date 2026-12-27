# L12-rotacion · Rotación de data key

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../12-secretos-y-llaves.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k key_rotation -v
python3 -m unittest discover -s tests -k key_separation -v
python3 -m unittest discover -s tests -k nonce_fresh -v
~~~

## Interpretar resultados

**Oráculo:** documento anterior con k1 accesible; nuevo k2; claves repetidas rechazadas; distintos nonces.

Prueba uso de keyring en memoria; no cambia configuración productiva ni borra clave.

## Extensión de práctica
Diseña test con k1 ausente y explica impacto en recuperación de documento y backup.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
