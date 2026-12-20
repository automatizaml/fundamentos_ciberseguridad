# Laboratorio C — Mapa de flujos y requerimientos de control

[Índice](../README.md) · [Código](../codigo/amenazas.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Transformar fronteras y clasificación de datos en requisitos de control. No reconstruye rutas de ataque ni valida red. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Cada Nodo tiene zona, cada Flujo tiene extremos, clase y controles declarados. revisar valida identidades y extremos, calcula diferencia de conjuntos. Los controles faltantes son observaciones documentales de perfil.

## 1. Reproducir

```bash
python3 -B codigo/amenazas.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
{'F1': {'cruza': True, 'faltan': ['integridad']}, 'F2': {'cruza': True, 'faltan': []}}
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k AmenazasTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from amenazas import *
r = ejemplo()
assert r["F1"] == {"cruza":True,"faltan":["integridad"]}
assert not r["F2"]["faltan"]
n = [Nodo("A","Z1"),Nodo("B","Z2")]
f = Flujo("F","A","B","publico",frozenset())
assert revisar(n,[f])["F"]["faltan"] == ["autorizacion","registro"]
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

F1 cruza zonas y carece de integridad; F2 no tiene faltantes de ese perfil. Agrega integridad a F1 y predice lista vacía; esto no comprueba implementación. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
