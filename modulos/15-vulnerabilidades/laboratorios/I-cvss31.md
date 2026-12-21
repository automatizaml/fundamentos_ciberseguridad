# Laboratorio I — CVSS 3.1: cálculo base, temporal y ambiental

[Volver al módulo](../README.md) · [Código](../codigo/cvss31.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El script convierte valores a Decimal, calcula ISS, impacto y término de explotabilidad, usa redondeo superior y factores temporales/ambientales. El vector representa una hipótesis, no una condición de infraestructura. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/cvss31.py
```

Salida de referencia obtenida localmente:

```text
{'ISS': '0.9148', 'impacto': '5.8731', 'explotabilidad': '3.8870', 'base': '9.8000', 'temporal': '9.1000', 'MISS': '0.9150', 'impacto_mod': '5.8743', 'explotabilidad_mod': '2.5151', 'ambiental': '7.8000'}
```

## Experimento guiado

Calcula la traza base y temporal/ambiental; comprueba 9.8, 9.1 y 7.8. Cambia CIA a ninguna y comprueba cero. Los tests incluyen dos valores de ejemplo publicados por FIRST y espacio base completo.

```bash
PYTHONPATH=codigo python3 -B -c "import cvss31 as m; from decimal import Decimal as D; r=m.trace(m.V+'/E:F/RL:O/RC:C/CR:H/MAV:L'); assert (r['base'],r['temporal'],r['ambiental'])==(D('9.8'),D('9.1'),D('7.8')); assert m.trace(m.V.replace('C:H/I:H/A:H','C:N/I:N/A:N'))['base']==0"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k CVSS31Test -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 19 tests in 0.044s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
