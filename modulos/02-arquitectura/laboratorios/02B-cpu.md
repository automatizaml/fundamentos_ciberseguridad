# Laboratorio 02-B — Construir y comprender una CPU didáctica

[Volver al módulo](../README.md) · [Teoría](../03-cpu-ejecucion.md)

**Objetivo:** seguir el estado de registros y RAM, comprender la semántica de instrucciones y establecer límites explícitos. **Tiempo:** 75–100 minutos. **Alcance:** simulación en memoria del programa propio, no ejecución de código máquina.

## 1. Ejecutar

Desde el directorio del módulo, Python 3.10+ sin dependencias:

```bash
python3 codigo/cpu_simulada.py
```

El estado inicial contiene A=0, B=0, ocho posiciones RAM en cero y PC=0. En el archivo [cpu_simulada.py](../codigo/cpu_simulada.py), el programa es una lista de tuplas. La simulación no interpreta bytes de ejecutables reales. Su conjunto de instrucciones es:

| Instrucción | Operación |
|---|---|
| MOV, registro, valor | Copia un inmediato de 0–255 |
| ADD, destino, fuente | Suma y reduce el resultado a 8 bits |
| STORE, posición, registro | Copia un registro a RAM |
| LOAD, registro, posición | Recupera un dato de RAM |
| JMP, índice | Cambia el contador de programa |
| HALT | Detiene la ejecución |

La traza muestra el PC **anterior** a la instrucción (índice ejecutado), y los registros y RAM **posteriores**. Completa la tabla por adelantado y compárala:

| PC ejecutado | Operación | A posterior | B posterior | RAM[0] |
|---:|---|---:|---:|---:|
| 0 | MOV A, 5 | 5 | 0 | 0 |
| 1 | MOV B, 7 | 5 | 7 | 0 |
| 2 | ADD A, B | 12 | 7 | 0 |
| 3 | STORE 0, A | 12 | 7 | 12 |
| 4 | HALT | 12 | 7 | 12 |

## 2. Relacionar cada parte del código con su mecanismo

La función `paso` comprueba PC, obtiene la tupla, interpreta operador y operandos, modifica el estado pertinente y actualiza PC. `direccion` rechaza posiciones negativas o mayores que 7; sin esa comprobación, una lista Python aceptaría algunos índices negativos. `ejecutar` realiza hasta un máximo de instrucciones y obtiene copias del estado (evita que las modificaciones posteriores reescriban la historia de la traza).

La CPU real usa instrucciones codificadas, decodificación hardware, direcciones y muchos más mecanismos: nuestra lista de tuplas no representa una ISA comercial ni permite inferir tiempos reales.

## 3. Programar nuevas secuencias

En una sesión Python iniciada en el módulo:

```python
import sys
sys.path.insert(0, "codigo")
from cpu_simulada import CPU

cpu = CPU()
programa = [
    ("MOV", "A", 250),
    ("MOV", "B", 10),
    ("ADD", "A", "B"),
    ("STORE", 2, "A"),
    ("LOAD", "B", 2),
    ("HALT",),
]
for estado in cpu.ejecutar(programa):
    print(estado)
assert cpu.memoria[2] == 4
assert cpu.registros["B"] == 4
```

Predice primero el resultado: 260 mod 256 = 4. ¿En qué momento cambian A, B y RAM[2]? Usa una nueva instancia para cada secuencia.

## 4. Probar límites

```python
try:
    CPU().ejecutar([("STORE", 8, "A")])
except ValueError as error:
    print("Dirección rechazada:", error)

try:
    CPU().ejecutar([("JMP", 0)], max_pasos=3)
except RuntimeError as error:
    print("Presupuesto agotado:", error)
```

Un acceso fuera del modelo se rechaza antes de indexar RAM; el salto a sí mismo se detiene tras tres pasos. En una CPU real, el sistema operativo y los mecanismos hardware permiten interrupciones y planificación, pero no existe necesariamente este presupuesto de instrucciones.

## 5. Ampliación

Diseña una instrucción didáctica `SUB` con la misma reducción modular que ADD. Antes de implementarla, especifica: operandos, cambio de estado, comportamiento del registro inválido y PC. Agrega pruebas para 7−3 y 0−1 (resultados 4 y 255). Mantén intacto el código original y haz tu variante en una copia local. Ejecuta la suite base:

```bash
python3 -m unittest discover -s tests -v
```

**Evidencia:** traza explicada, pruebas de límites y variante SUB con resultado esperado y observado. Si tu variante falla, regresa a la original y compara el cambio mínimo. Ninguna instrucción altera el host. Referencias R08–R10 en [fuentes](../../../docs/referencias.md).
