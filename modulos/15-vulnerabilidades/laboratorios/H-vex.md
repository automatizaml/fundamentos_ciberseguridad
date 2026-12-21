# Laboratorio H — Vigencia y ámbito de VEX simbólico

[Volver al módulo](../README.md) · [Código](../codigo/vex.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

La decisión VEX del emisor ficticio indica no afectado con justificación. No es un documento firmado y la declaración de B1 no implica estado de otro build. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/vex.py
```

Salida de referencia obtenida localmente:

```text
['no_afectado', 'no_aplica_a_identidad']
```

## Experimento guiado

Comprueba B1/B2 y revisión a 8 días en ventana de 7; observa resultado sin emisor aceptado.

```bash
PYTHONPATH=codigo python3 -B -c "import vex as m; from datetime import timedelta; v=m.ejemplo(); assert m.revisar(v,v.id,'B1',m.T0,timedelta(days=7),{'proveedor-lab'})=='no_afectado'; assert m.revisar(v,v.id,'B1',m.T0+timedelta(days=8),timedelta(days=7),{'proveedor-lab'})=='indeterminado'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k VexTest -v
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
