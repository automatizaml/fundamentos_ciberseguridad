# Laboratorio 11 — fim

[Índice](../README.md) · [Código](../codigo/fim.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [13](../13-fim.md), [34](../34-wazuh.md).

## Comprender el programa

Manifest fijo lee sólo 2 archivos privados; diferencias excluyen enlace y tamaño fuera perfil.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/fim.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Fim -q
~~~

Salida observada:

~~~text
{'cambiados': ['config.txt', 'policy.txt'], 'policy': 'MISSING'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
~~~

## Variación propia

Con prueba symlink verifica marcador SYMLINK sin seguirlo; describe TOCTOU que no modela.

Métodos ejecutados: test_change, test_missing, test_identical, test_symlink, test_size. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
