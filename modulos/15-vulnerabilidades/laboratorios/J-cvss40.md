# Laboratorio J — CVSS 4.0: parser y clases de equivalencia

[Volver al módulo](../README.md) · [Código](../codigo/cvss40.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El programa valida orden y conjuntos de métricas, aplica herencias/defaults, determina nomenclatura y seis EQ. No implementa la tabla ni el score/interpolación; None es deliberado. Para la puntuación numérica con datos fijados, continúa con [laboratorio R](R-puntuacion.md). Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/cvss40.py
```

Salida de referencia obtenida localmente:

```text
{'tipo': 'CVSS-BTE', 'macro': '001211', 'sin_impactos': False, 'score': None}
```

## Experimento guiado

Compara E omitida, E:P y E:U. Añade una métrica ambiental y luego supplemental; comprueba que supplemental no cambia MacroVector.

```bash
PYTHONPATH=codigo python3 -B -c "import cvss40 as m; a=m.analizar(m.V); b=m.analizar(m.V+'/S:P'); assert a['macro']==b['macro'] and b['score'] is None; assert m.analizar(m.V+'/E:P/CR:M')['macro']=='001211'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k CVSS40Test -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 14 tests in 0.000s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
