# Laboratorio 09 — Cgroup

[Índice](../README.md) · Lecciones: [11](../11-cgroups.md) · [Código](../codigo/cgroup.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Calcula 150000/100000=1,5 CPU y reserva 512 MiB; identifica presión de memoria. Lee la función demo y la clase de prueba Cgroup en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/cgroup.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Cgroup -q
~~~

Salida real:

~~~text
{'cpu_equivalente': 1.5, 'memoria': 'PRESION', 'reserva_restante_mib': 512}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
~~~

## Control negativo y variación

Prueba período cero, presupuesto negativo y corriente superior a máximo. No cambies cgroups. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
