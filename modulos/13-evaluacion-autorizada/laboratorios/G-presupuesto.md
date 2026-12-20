# Laboratorio G — Cuotas y parada enclavada

[Índice](../README.md) · [Código](../codigo/presupuesto.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Comprobar control de recursos simbólico con reloj inyectado y lock. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Limites separa cuota, concurrencia, latencia y ventana. reservar decide en sección crítica, consume total antes de una hipotética acción; liberar decrementa activas. Condiciones de seguridad enclavan parada. No ejecuta acciones; no mide latencia real.

## 1. Reproducir

```bash
python3 -B codigo/presupuesto.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
[(True, 'reservada'), (False, 'latencia'), (False, 'latencia')]
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k PresupuestoTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from presupuesto import *
g=Guardia(Limites(2,1,100,0,10))
def r(t,lat=10):
    return g.reservar(t,alcance_ok=True,salud_ok=True,latencia_ms=lat)
assert r(1)[0]
assert r(1)==(False,"concurrencia")
g.liberar()
assert r(2,110)==(False,"latencia")
assert r(3)==(False,"latencia")
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Una primera reserva válida, luego latencia supera umbral y las reservas futuras se rechazan incluso con salud restablecida. Verifica ocho intentos concurrentes: uno reservado. Cierra reserva con liberar antes de reutilizar. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
