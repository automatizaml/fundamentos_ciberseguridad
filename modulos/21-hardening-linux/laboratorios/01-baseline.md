# Laboratorio 01 — Baseline

[Índice](../README.md) · Lecciones relacionadas: [01](../01-metodo.md), [03](../03-inventario.md), [50](../50-baseline-final.md) · [Código](../codigo/baseline.py)

**Modalidad:** Modelo de política sobre fixtures. Usuario sin privilegios, Linux de aula; nunca usar configuraciones, servicios, datos ni credenciales reales.

## 1. Leer el código y predecir

Lee el docstring, la función demo y las comprobaciones de la clase `Baseline` en [tests](../tests/test_linux21.py). Anota qué entrada se crea, qué operación o regla se ejecuta y qué campos serían un fallo. Diferencia observación local de estado esperado.

## 2. Ejecutar exactamente

Desde la raíz del módulo:

```bash
python3 -B codigo/baseline.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Baseline -q
```

Resultado de una ejecución verificada:

```text
{'ssh_root': 'COINCIDE', 'ssh_password': 'REVISAR', 'app_usuario': 'COINCIDE', 'backup_restore': 'COINCIDE', 'audit': 'NO_OBSERVADO'}
```

Resultado del conjunto de pruebas asociado:

```text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

## 3. Oráculo negativo y análisis

Revisa las aserciones de la clase indicada y localiza cómo se formula una condición de rechazo o una limitación; si solo observa una propiedad, formula el negativo de staging sin ejecutarlo. Reproduce las pruebas; registra la diferencia entre lo que devuelve el programa y el criterio que observa la prueba. Trabaja únicamente sobre una copia del fixture y evita cambios a funciones que reciben rutas o comandos. 

## 4. Evidencia

Completa fecha UTC, edición de herramienta, comando, resultado/retorno, alcance, control, limitación y siguiente paso. Un retorno 0 no prueba producción; un modelo no ejecuta la política Linux real. Ante dependencia ausente, marca NO_EJECUTADO, no PASS.
