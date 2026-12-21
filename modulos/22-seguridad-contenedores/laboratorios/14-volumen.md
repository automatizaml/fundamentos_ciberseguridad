# Laboratorio 14 — Volumen

[Índice](../README.md) · Lecciones: [18](../18-almacenamiento.md), [19](../19-volumen-uid.md), [43](../43-firmatraza.md) · [Código](../codigo/volumen.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Cruza service, kind, source y mode con cuatro reglas de uso previstas. Lee la función demo y la clase de prueba Volumen en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/volumen.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Volumen -q
~~~

Salida real:

~~~text
{'lectura': True, 'escritura_api': False, 'bind_no_previsto': False}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Control negativo y variación

API con docs rw o bind de host se rechaza; worker sí escribe docs; no monta. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
