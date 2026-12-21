# Laboratorio 24 — Sbom

[Índice](../README.md) · Lecciones: [32](../32-sbom.md) · [Código](../codigo/sbom.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Distingue bom-ref, version y aristas; calcula delta de componentes. Lee la función demo y la clase de prueba SBOM en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/sbom.py
python3 -B -m unittest discover -s tests -p test_container22.py -k SBOM -q
~~~

Salida real:

~~~text
{'validos': 3, 'agregados': ['json'], 'quitados': [], 'cambiados': ['api']}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Control negativo y variación

Componente sin versión, duplicado o arista sin nodo se rechaza. No atribuir cobertura real. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
