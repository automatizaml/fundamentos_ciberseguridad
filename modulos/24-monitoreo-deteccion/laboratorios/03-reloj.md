# Laboratorio 03 — reloj

[Índice](../README.md) · [Código](../codigo/reloj.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [04](../04-tiempo.md).

## Comprender el programa

utc normaliza zonas; interval corrige offset y añade incertidumbre; relation sólo orden seguro sin solape.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/reloj.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Reloj -q
~~~

Salida observada:

~~~text
{'utc': '2026-12-22T10:00:00+00:00', 'orden': 'INDETERMINADO'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Varía offset y error hasta que los intervalos no se intersecten; dibújalos y justifica el cambio.

Métodos ejecutados: test_utc, test_no_tz, test_before, test_reverse, test_overlap, test_uncertainty. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
