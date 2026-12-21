# Laboratorio E — Comparador nativo de revisiones Debian

[Volver al módulo](../README.md) · [Código](../codigo/debian.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

Este instrumento invoca dpkg --compare-versions con seis pares fijos; no consulta paquetes instalados ni modifica el sistema. Si no existe dpkg retorna None, no se debe instalar por obligación. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/debian.py
```

Salida de referencia obtenida localmente:

```text
[-1, -1, 1, 0, -1, -1]
```

## Experimento guiado

Compara backport ficticio, epoch, pre-release y versiones iguales. Interpreta -1, 0, 1.

```bash
PYTHONPATH=codigo python3 -B -c "import debian as m; assert m.demo() in ([-1,-1,1,0,-1,-1],[None]*6)"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k DebianTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 7 tests in 0.016s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
