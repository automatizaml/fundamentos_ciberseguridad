# Laboratorio N — Política transparente de atención

[Volver al módulo](../README.md) · [Código](../codigo/prioridad.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

La regla de aula distingue afectación, KEV, EPSS, impacto, alcance y control verificado. No es SSVC oficial ni un cálculo probabilístico. La salida no autoriza cambios. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/prioridad.py
```

Salida de referencia obtenida localmente:

```text
{'LAB-0001': 'P1', 'LAB-0002': 'P1', 'LAB-0003': 'VALIDAR', 'LAB-0004': 'P3'}
```

## Experimento guiado

Elimina señales del caso P3, cambia impacto alto con alcance desconocido y compara. No rellenes None con cero.

```bash
PYTHONPATH=codigo python3 -B -c "import prioridad as m; from dataclasses import replace; c=m.ejemplo()[3]; assert m.decidir(c)=='P3'; assert m.decidir(replace(c,epss=None))=='P2'; assert m.decidir(replace(c,impacto='alto',alcance='desconocido'))=='P1'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k PrioridadTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 9 tests in 0.000s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
