# Laboratorio G — Interpretación conservadora de avisos

[Volver al módulo](../README.md) · [Código](../codigo/aplicabilidad.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

Una banda SemVer acotada requiere build, fuente y configuración necesaria; no convierte un candidato en explotación confirmada. Condición ausente no equivale a parche. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/aplicabilidad.py
```

Salida de referencia obtenida localmente:

```text
['indeterminado', 'condicion_ausente_observada', 'aplicable_segun_modelo']
```

## Experimento guiado

Evalúa configuración None, False y True. Coloca versión en extremo final y cambia completitud del aviso.

```bash
PYTHONPATH=codigo python3 -B -c "import aplicabilidad as m; from dataclasses import replace; c,a=m.ejemplo(); assert m.evaluar(c,a,None)=='indeterminado'; assert m.evaluar(replace(c,version='1.3.0'),a)=='fuera_rango_declarado'; assert m.evaluar(replace(c,version='1.3.0'),replace(a,completo=False))=='indeterminado'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k AplicabilidadTest -v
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
