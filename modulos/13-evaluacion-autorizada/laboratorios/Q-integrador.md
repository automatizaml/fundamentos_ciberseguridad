# Laboratorio Q — Evaluación completa de configuración y retest

[Índice](../README.md) · [Código](../codigo/integrador.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Ejecutar el proceso extremo a extremo offline a partir de fixtures B1/B2. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

ejecutar conecta módulos de alcance, examen, matriz, evidencia, prioridad, flujo y reporte; no ejecuta HTTP ni SQLite. Genera 4 evidencias en memoria y un hallazgo histórico de B1; retest sobre B2. Los diccionarios representan versiones de aula, no cambios reales.

## 1. Reproducir

```bash
python3 -B codigo/integrador.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
{'antes': {'estados': {'falla': 1, 'pasa': 1}, 'aplicables': 2, 'concluyentes': 2, 'cobertura': 1.0, 'ponderada': 1.0, 'tasa_pasa': 0.5}, 'despues': {'estados': {'pasa': 2}, 'aplicables': 2, 'concluyentes': 2, 'cobertura': 1.0, 'ponderada': 1.0, 'tasa_pasa': 1.0}, 'cierre': 'cerrado', 'objetos': 4, 'informe_json': '[{"build":"B1","caso":"T1","estado":"falla","evidencia":"E-B1-T1","id":"H1","prioridad":"P1"}]', 'informe_csv': 'id,caso,build,estado,evidencia,prioridad\nH1,T1,B1,falla,E-B1-T1,P1\n'}
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k IntegradorTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from integrador import ejecutar
r=ejecutar()
assert r["antes"]["cobertura"]==r["despues"]["cobertura"]==1
assert r["antes"]["tasa_pasa"]==.5 and r["despues"]["tasa_pasa"]==1
assert r["cierre"]=="cerrado" and r["objetos"]==4
assert ejecutar()==r
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

B1 dos casos concluyentes, aprobación .5; B2 dos concluyentes, aprobación 1; cuatro objetos, cierre para B2. Repite y comprueba determinismo; interpreta resultados limitados, no aprobación de plataforma. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
