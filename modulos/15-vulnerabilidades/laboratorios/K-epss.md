# Laboratorio K — Probabilidades y calibración sintéticas

[Volver al módulo](../README.md) · [Código](../codigo/epss.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

Ocho pares predicción/etiqueta inventados permiten medir TP, FP, TN, FN, precisión, esfuerzo, Brier y conteo esperado. No son resultados EPSS actuales ni entrenamiento del modelo oficial. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/epss.py
```

Salida de referencia obtenida localmente:

```text
{'tp': 2, 'fp': 1, 'tn': 4, 'fn': 1, 'cobertura': Decimal('0.6666666666666666666666666667'), 'precision': Decimal('0.6666666666666666666666666667'), 'esfuerzo': Decimal('0.375'), 'brier': Decimal('0.214125'), 'esperados': Decimal('2.18')}
```

## Experimento guiado

Calcula umbral .4 y 1; distingue precisión no definida de cero. Agrupa probabilidades en dos intervalos y conserva denominadores.

```bash
PYTHONPATH=codigo python3 -B -c "import epss as m; from decimal import Decimal as D; a=m.evaluar(m.ejemplo(),D('.4')); assert (a['tp'],a['fp'],a['tn'],a['fn'])==(2,1,4,1); assert m.evaluar(m.ejemplo(),D(1))['precision'] is None"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k EPSSTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 12 tests in 0.001s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
