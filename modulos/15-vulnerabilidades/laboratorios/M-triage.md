# Laboratorio M — Agrupar observaciones sin borrar conflicto

[Volver al módulo](../README.md) · [Código](../codigo/triage.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

La clave es activo/build/componente/aviso; un duplicado exacto no agrega evidencia. Afirmaciones incompatibles quedan como conflicto. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/triage.py
```

Salida de referencia obtenida localmente:

```text
{('VM1', 'B1', 'lib', 'LAB-0001'): {'estado': 'conflicto', 'observaciones': (('fuente-a', 'candidato', 'E1'), ('fuente-b', 'afectado', 'E2'), ('fuente-c', 'no_afectado', 'E3'))}}
```

## Experimento guiado

Remueve una fuente y compara con agregar un nuevo build. Justifica por qué no es una sola afectación universal.

```bash
PYTHONPATH=codigo python3 -B -c "import triage as m; from dataclasses import replace; a=m.ejemplo(); assert len(m.agrupar(a))==1; assert next(iter(m.agrupar(a).values()))['estado']=='conflicto'; assert len(m.agrupar(a+[replace(a[0],build='B2')]))==2"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k TriageTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
