# 03-A — Ciclo de vida de un proceso

[Índice](../README.md) · [Teoría](../02-procesos-hilos.md) · [Código](../codigo/procesos.py)

**Tiempo:** 45–60 min. **Alcance:** únicamente hijos propios de Python y procfs del propio proceso. No requiere privilegios ni red. Desde la raíz, entra a `modulos/03-sistemas-operativos`. Python 3.10+; Windows puede usar `py -3` si dispone del lanzador.

```bash
python3 codigo/procesos.py
```

Salida de ejemplo observada (PID dinámicos):

```text
{"padre": 21, "hijo": 22, "ppid_hijo": 21, "salida": 0}
{"padre": 21, "hijo": 23, "ppid_hijo": 21, "salida": 7}
Timeout controlado: True
Estado propio: {'disponible': True, 'State': 'R (running)', 'Threads': '1', 'NoNewPrivs': '1', 'Seccomp': '2'}
```

No esperes esos PID concretos ni los mismos flags. En Windows el código no lee procfs y marca disponible falso. `HIJO` es un programa constante: informa PID/PPID y termina. La lista de argumentos no pasa por un shell. subprocess.run espera, recoge salida y estado. timeout termina y espera al hijo según su contrato si se supera el plazo. `check=False` permite examinar el código 7 sin lanzar excepción.

## Experimentar

Abre Python dentro del módulo:
```python
import sys
sys.path.insert(0, "codigo")
from procesos import hijo, limite
for estado in (0, 7):
    r = hijo(estado)
    assert r["padre"] == r["ppid_hijo"]
    assert r["hijo"] != r["padre"]
    assert r["salida"] == estado
print(limite())
try:
    hijo(1)
except ValueError as error:
    print(error)
else:
    raise AssertionError("Entrada fuera del modelo")
```

El modelo acepta 0 y 7 como códigos didácticos, no como regla universal. No acepta instrucciones del usuario. La comprobación del límite crea un hijo que solo espera dos segundos. No identifica ni toca otros procesos.

## Desafío

En una copia local, modifica la descripción del hijo para emitir una segunda propiedad constante `"tipo": "prueba"` y prueba que se interpreta correctamente. Agrega comparación entre resultado previsto y observado y mide el tiempo del límite (no exijas precisión arbitraria del planificador). Explica por qué código 0 y PID no garantizan éxito de respaldo. Si el entorno no permite procesos hijos, informa esa limitación; no intentes cambiar políticas.

Ejecuta `python3 -m unittest discover -s tests -v`. **Evidencia:** traza de los dos retornos, rechazo, timeout y explicación de identidad/tiempo.
