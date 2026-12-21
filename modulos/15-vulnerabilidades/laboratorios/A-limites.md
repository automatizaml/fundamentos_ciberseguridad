# Laboratorio A — Validación de límites de una trama

[Volver al módulo](../README.md) · [Código](../codigo/limites.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

La cabecera de dos bytes big-endian representa un tamaño de contenido. La función verifica frontera algebraica antes de interpretar. Se prueban mensajes pequeños y válidos o rechazados en memoria, sin ejecutar códigos vulnerables. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/limites.py
```

Salida de referencia obtenida localmente:

```text
{'valido': True, 'incompleto': False, 'fuera': False}
```

## Experimento guiado

Comprueba contenido vacío, longitud exacta y tamaño declarado superior al restante. Explica por qué una resta protegida es preferible en enteros acotados.

```bash
PYTHONPATH=codigo python3 -B -c "import limites as m; assert m.decodificar(b'\x00\x00')==b''; assert m.longitud_valida(5,2,3); assert not m.longitud_valida(4,2,3)"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k LimitesTest -v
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
