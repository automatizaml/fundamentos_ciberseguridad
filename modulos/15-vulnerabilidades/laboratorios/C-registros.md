# Laboratorio C — Ciclo de vida y reconciliación de avisos

[Volver al módulo](../README.md) · [Código](../codigo/registros.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El programa agrupa avisos ficticios LAB por ID, selecciona una revisión de ejemplo y conserva conflicto cuando discrepan estados al mismo instante. No valida esquema CVE ni autoridad real. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/registros.py
```

Salida de referencia obtenida localmente:

```text
{'LAB-0001': ('publicado', ('CNA-sim',)), 'LAB-0002': ('rechazado', ('CNA-sim',))}
```

## Experimento guiado

Agrega dos estados contradictorios en la misma fecha. Diferencia conflicto y rechazo posterior; registra la referencia de fuente.

```bash
PYTHONPATH=codigo python3 -B -c "import registros as m; a=m.Ficha('LAB-0001','publicado','A',m.T0); b=m.Ficha('LAB-0001','rechazado','B',m.T0); assert m.reconciliar([a,b],m.T0)[a.id][0]=='conflicto'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k RegistrosTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
