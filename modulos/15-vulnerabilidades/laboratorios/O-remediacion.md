# Laboratorio O — Cambio y retest documentados

[Volver al módulo](../README.md) · [Código](../codigo/remediacion.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El oráculo del modelo requiere build corregido y runtime verificado, cambio autorizado, reversión documentada, evidencia y regresión comparable. Cierre es propuesta, no estado administrativo. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/remediacion.py
```

Salida de referencia obtenida localmente:

```text
cierre_propuesto
```

## Experimento guiado

Retira evidencia de runtime y cambia build de retest. Diferencia pendiente de no comparable.

```bash
PYTHONPATH=codigo python3 -B -c "import remediacion as m; from dataclasses import replace; c,r=m.ejemplo(); assert m.cerrar(c,replace(r,runtime_verificado=False),m.T0)=='pendiente'; assert m.cerrar(c,replace(r,build='B1'),m.T0)=='retest_no_comparable'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k RemediacionTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
