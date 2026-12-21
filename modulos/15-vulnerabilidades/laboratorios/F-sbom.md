# Laboratorio F — Conciliar build y metadatos de ejecución

[Volver al módulo](../README.md) · [Código](../codigo/sbom.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

Los dos conjuntos comparten B1, pero versión y digest simbólico de lib-a difieren. El conjunto de runtime es parcial, así que ausencia de lib-b no puede probarse. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/sbom.py
```

Salida de referencia obtenida localmente:

```text
{'estado': 'comparable', 'version_distinta': ('lib-a',), 'digests_distintos': ('lib-a',), 'sin_metadato': (), 'ausente_runtime': None, 'adicional_runtime': ()}
```

## Experimento guiado

Cambia únicamente la bandera de completitud y luego la identidad del build. Explica los límites de la comparación.

```bash
PYTHONPATH=codigo python3 -B -c "import sbom as m; from dataclasses import replace; a,b=m.ejemplo(); assert m.comparar(a,b)['ausente_runtime'] is None; assert m.comparar(a,replace(b,completa=True))['ausente_runtime']==('lib-b',); assert m.comparar(a,replace(b,build='B2'))['estado']=='no_comparable'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k SBOMTest -v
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
