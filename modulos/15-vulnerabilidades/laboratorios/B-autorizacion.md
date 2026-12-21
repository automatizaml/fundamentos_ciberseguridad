# Laboratorio B — Matriz de autorización multitenant

[Volver al módulo](../README.md) · [Código](../codigo/autorizacion.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

La política de lectura exige contexto de tenant consistente incluso cuando existe rol lector_equipo; los identificadores no corresponden a cuentas reales. El oráculo es la tabla de decisiones. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/autorizacion.py
```

Salida de referencia obtenida localmente:

```text
[True, False, False]
```

## Experimento guiado

Compara documento propio y mismo dueño en otro tenant, luego habilita lector_equipo solo dentro del mismo tenant.

```bash
PYTHONPATH=codigo python3 -B -c "import autorizacion as m; c=m.Contexto('U1','T1',frozenset({'lector_equipo'})); assert m.permite(c,m.Registro('D2','T1','U2')); assert not m.permite(c,m.Registro('D3','T2','U1'))"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k AutorizacionTest -v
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
