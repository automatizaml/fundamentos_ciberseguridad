# Laboratorio 03 — Oci

[Índice](../README.md) · Lecciones: [04](../04-oci.md), [05](../05-digests.md) · [Código](../codigo/oci.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Sigue descriptor → read → verify; inspecciona las tres clases de blob, bytes y diff_id. Lee la función demo y la clase de prueba OCI en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/oci.py
python3 -B -m unittest discover -s tests -p test_container22.py -k OCI -q
~~~

Salida real:

~~~text
{'manifest': 'sha256:f855a99a999b1dcef392880b2ea3ac9368a2cd5af7faad8318a2964c1caea0d3', 'diff_id': 'sha256:25589ed4fa978cec25515069608138ec669964347a9b7c9e809f69bd9dfa0ed1', 'user': '10001:10001', 'blobs': 3, 'reproducible': True, 'layout': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 10 tests in 0.005s

OK
~~~

## Control negativo y variación

Corrompe tamaño/digest en el objeto en memoria; la prueba test_corrupt rechaza y test_wrong_platform detecta metadata distinta. Repite build y compara bytes. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
