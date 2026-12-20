# 4.1 — Python, tipos y contratos de entrada

[Índice](README.md) · [Siguiente](02-flujo-funciones-errores.md)

**Objetivos:** distinguir programa, intérprete y entorno; transformar datos en una estructura tipada; definir invariantes antes de programar.

## Qué significa programar en seguridad

Un inventario de activos de SAD tiene identificadores, tipo, criticidad y si existe evidencia de restauración verificada. Una persona puede revisar tres filas; cuando existan miles conviene automatizar. Pero una columna mal interpretada puede generar decisiones incorrectas. «false» como cadena no es el booleano False; si una condición trata cualquier cadena no vacía como verdadera, puede indicar respaldo verificado cuando la fuente dice lo contrario.

Python es un lenguaje de propósito general y el intérprete ejecuta código. La biblioteca estándar proporciona módulos para archivos, datos, procesos, redes y pruebas. Un entorno virtual separa paquetes instalados para un proyecto, no aísla el proceso del SO ni constituye sandbox. No se necesitan pip ni dependencias externas para estas prácticas; confirma la versión con `python3 --version` (en Windows puede ser `py -3 --version`).

Para inspeccionar el entorno propio:
```python
import sys
print(sys.version_info[:3])
print(sys.executable)
```
La ruta del intérprete ayuda a explicar diferencias entre instalaciones; no la publiques si contiene nombres de usuario.

## Valores y tipos

| Tipo | Ejemplo | Uso en el curso |
|---|---|---|
| str | "AS-001" | Identificador, etiqueta, texto |
| int | 5 | Conteo entero, criticidad |
| float | 0.5 | Magnitud aproximada; no siempre exacta en decimal |
| bool | False | Indicador lógico |
| None | None | Ausencia de valor deliberada |
| bytes | b"OK" | Secuencia binaria |
| list | ["AS-001", "AS-002"] | Colección ordenada y mutable |
| tuple | ("portal-demo", "OK") | Agrupación ordenada inmutable (referencias contenidas pueden ser mutables) |
| set | {"AS-001"} | Unicidad y pertenencia |
| dict | {"criticidad": 5} | Asociación clave–valor |

Una cadena representa Unicode; bytes representa unidades de datos binarias. `len("á")` devuelve 1 y `len("á".encode("utf-8"))` devuelve 2. Las operaciones de archivos y sockets requieren distinguir texto de bytes. En Python, bool es subclase de int: `isinstance(True, int)` devuelve True. Si un contrato exige un entero que excluya booleanos, comprobar `type(x) is int` es razonable en ese contrato.

```python
print(bool("false"))  # True: cadena no vacía, no interpreta significado
print(int("5"))      # 5, si la cadena cumple el formato
print(type(5) is int, type(True) is int)
```

No conviertas valores desconocidos mediante evaluadores de código. Define explícitamente qué textos representan estados true/false. Si el dato es inválido, recházalo o conserva su estado como desconocido según el contrato; no lo conviertas silenciosamente en un éxito.

## Estructuras e invariantes

Supongamos que el activo es un diccionario. Antes de clasificar, necesitamos asegurar: claves exactas, identificador del formato AS-NNN, tipo en conjunto autorizado, criticidad de 1 a 5, booleano real. Son reglas didácticas propias. Toda entrada tiene un dominio: por ejemplo, criticidad 5 no es un 5% de riesgo. Un ID duplicado viola el contrato del inventario.

```python
registro = {"identificador": "AS-001", "tipo": "servidor",
            "criticidad": 5, "respaldo_verificado": False}
if registro["criticidad"] >= 4 and not registro["respaldo_verificado"]:
    print("Revisar")
```

Esto funciona con un diccionario confiable, pero no con entradas arbitrarias. Preceder la condición con validación protege la interpretación. En el programa [inventario.py](codigo/inventario.py), una dataclass congelada expresa estructura y evita reasignar atributos ordinariamente. Las anotaciones de tipo ayudan a lectura y herramientas, no garantizan por sí solas que construir la clase valide datos. Por ello hay una función validar.

## Diseño del algoritmo

```mermaid
flowchart TD
    A[Lista sintética] --> B[Validar estructura y valores]
    B --> C{Identificador único}
    C -->|No| D[Rechazar inventario]
    C -->|Sí| E[Evaluar regla]
    E --> F[Registrar identificador de revisión]
    F --> G[Reporte ordenado]
```

El conjunto vistos permite comprobar pertenencia, y la lista revisar conserva resultados de la regla. Al ordenar la salida, dos ejecuciones sobre mismos valores pero diferente orden de entrada presentan evidencia comparable. El programa limita el tamaño a 100 registros porque es un ejemplo didáctico; no pretende modelar un inventario industrial.

## Preguntas de consolidación

- ¿Qué diferencia hay entre None, False, 0 y la cadena vacía? ¿Por qué no debes colapsar esos valores en un significado único?
- ¿Qué prueba agregarías para un campo de criticidad True?
- En un inventario con 3 activos y uno sin evidencia de respaldo, ¿por qué la proporción 1/3 no prueba probabilidad de ransomware?

Ejecuta [04-A](laboratorios/04A-inventario.md). Primero predice, luego compara. 

**Fuentes:** R33, R40 y R22 en [referencias](../../docs/referencias.md).
