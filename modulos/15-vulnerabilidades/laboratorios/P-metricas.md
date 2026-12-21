# Laboratorio P — Cartera y cumplimiento con denominador fijo

[Volver al módulo](../README.md) · [Código](../codigo/metricas.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El código cuenta casos abiertos, cerrados con evidencia, vencidos, excepción vigente y sin ficha. La excepción no reduce los vencidos. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/metricas.py
```

Salida de referencia obtenida localmente:

```text
{'universo': 4, 'sin_ficha': 1, 'abiertos': 2, 'vencidos': 2, 'cerrados': 1, 'cerrados_en_plazo': 1, 'excepcion_vigente': 1, 'cumplimiento_cerrados': 1.0}
```

## Experimento guiado

Verifica 4 casos esperados, 1 sin ficha, 2 abiertos vencidos y 1 cierre a tiempo. Interpreta 100% de cierres en plazo.

```bash
PYTHONPATH=codigo python3 -B -c "import metricas as m; r=m.demo(); assert (r['universo'],r['sin_ficha'],r['vencidos'])==(4,1,2); assert r['cumplimiento_cerrados']==1.0"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k MetricasTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
