# Laboratorio L — Fuentes KEV y EPSS con fecha de corte

[Volver al módulo](../README.md) · [Código](../codigo/senales.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El modelo conserva probabilidad y percentil por separado; KEV negativa requiere snapshot completo. El envejecimiento hace que señal sea indeterminada. Ninguna fuente se descarga. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/senales.py
```

Salida de referencia obtenida localmente:

```text
{'epss': Decimal('0.08'), 'percentil': Decimal('0.94'), 'kev': True}
```

## Experimento guiado

Cambia completitud del catálogo y busca únicamente el ID ficticio LAB-0002. Avanza corte 3 días.

```bash
PYTHONPATH=codigo python3 -B -c "import senales as m; from datetime import timedelta; from dataclasses import replace; e,k=m.ejemplo(); assert m.evaluar('LAB-0002',e,replace(k,completo=False),m.T0,timedelta(days=2))['kev'] is None; assert m.evaluar('LAB-0001',e,k,m.T0+timedelta(days=3),timedelta(days=2))['epss'] is None"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k SenalesTest -v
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
