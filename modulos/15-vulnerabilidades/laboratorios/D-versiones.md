# Laboratorio D — Comparación de versiones y rangos

[Volver al módulo](../README.md) · [Código](../codigo/versiones.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El comparador separa núcleo numérico, prerelease y metadata de build. Tiene límite de tamaño de entrada; no acepta versiones Debian ni PEP440. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/versiones.py
```

Salida de referencia obtenida localmente:

```text
['1.9.0', '1.10.0-rc.1', '1.10.0', '1.10.0+build']
```

## Experimento guiado

Compara 1.9.0 y 1.10.0; verifica inicio inclusivo y final exclusivo; muestra precedencia igual de metadata distinta.

```bash
PYTHONPATH=codigo python3 -B -c "import versiones as m; assert m.cmp('1.9.0','1.10.0')==-1; assert m.en_rango('1.0.0','1.0.0','1.3.0'); assert not m.en_rango('1.3.0','1.0.0','1.3.0')"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k VersionesTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 12 tests in 0.000s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
