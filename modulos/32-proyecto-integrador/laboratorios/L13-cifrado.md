# L13-cifrado · AEAD, AAD y manipulación

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../23-cifrado-documentos.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k aad_binding -v
python3 -m unittest discover -s tests -k aead_tamper -v
python3 -m unittest discover -s tests -k ciphertext_at_rest -v
python3 -m unittest discover -s tests -k seal_context -v
~~~

## Interpretar resultados

**Oráculo:** descifra positivo; cambios tenant/doc/v o CT fallan; marcador no existe en ct; propósito incorrecto falla.

Ver AES-GCM y AAD canónico; no probar datos reales ni claves fijas.

## Extensión de práctica
Agrega caso de kid incorrecto; no imprimir ciphertext o clave en reportes.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
