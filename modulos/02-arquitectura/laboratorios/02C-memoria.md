# Laboratorio 02-C — Traducción y aislamiento de memoria

[Volver al módulo](../README.md) · [Teoría](../04-memoria-y-aislamiento.md)

**Objetivo:** comprobar que una misma dirección virtual no implica la misma ubicación física y distinguir aislamiento de compartición autorizada. **Tiempo:** 75–100 minutos. **Alcance:** arreglos de bytes y diccionarios dentro de Python. No se inspecciona memoria de otros procesos.

## 1. Ejecutar y calcular

Desde el módulo:

```bash
python3 codigo/memoria_virtual.py
```

El [modelo](../codigo/memoria_virtual.py) utiliza páginas de 16 bytes y por defecto ocho marcos físicos. Una dirección virtual 37 es página 2, offset 5, pues 37 = 2×16+5. Espacio A mapea la página a marco 1, espacio B al marco 3.

Salida observada:

```text
A VA 37 PA 21 valor 17
B VA 37 PA 53 valor 99
Rechazo esperado: operación no permitida
```

Calcula las direcciones físicas 1×16+5 y 3×16+5. Son índices del arreglo, no direcciones físicas reales del host.

## 2. Examinar el control

`mapear` asocia espacio, número de página, marco y permisos de forma explícita. `divmod(va, TAM_PAGINA)` obtiene página y desplazamiento. `traducir` comprueba que la página esté mapeada y los permisos permitan la operación; entonces calcula el índice físico. La clase nunca ejecuta los bytes: la operación x solo modela una comprobación de permiso.

La política didáctica prohíbe un mapeo con w y x a la vez; no equivale a una garantía W^X global por marco cuando existen alias ni a la política de un SO real. No hay TLB, caché, swapping, gestión automática, tabla multinivel, seguridad entre usuarios o protección frente al propio código Python.

## 3. Experimentar

En Python, desde el módulo:

```python
import sys
sys.path.insert(0, "codigo")
from memoria_virtual import Memoria

m = Memoria()
m.mapear("A", 0, 0, "rw")
m.mapear("B", 0, 1, "r")
m.escribir("A", 5, 42)
print(m.leer("A", 5), m.leer("B", 5))
assert m.leer("B", 5) == 0
try:
    m.escribir("B", 5, 7)
except PermissionError as error:
    print("Escritura rechazada:", error)
```

A tiene su propio marco con 42; B lee otro marco inicialmente en cero. Su permiso r no habilita escrituras.

Ahora, modela compartición explícita utilizando el marco 0 de A:

```python
m.mapear("B", 1, 0, "r")
assert m.leer("B", 16 + 5) == 42
m.escribir("A", 5, 80)
assert m.leer("B", 21) == 80
```

Diferentes direcciones virtuales ahora representan el mismo byte compartido. Un mecanismo de compartición debe estar autorizado por el sistema real; aquí lo configura el propio programa. El hecho de que B no pueda escribir no implica que su dato sea inmutable.

## 4. Validar una matriz de permisos

Usa una instancia nueva y mapea un marco con r, otro con rw, otro con rx. Construye una tabla de predicción y de resultado para cada operación r/w/x con `traducir`. Atrapa `PermissionError` solo al probar un caso que deba fallar. Intenta también una página ausente y confirma `MemoryError`. No desactives controles para que la prueba “pase”.

Ejecuta además:

```bash
python3 -m unittest discover -s tests -v
```

**Evidencia:** cálculos de traducción, demostración de aislamiento y compartición, tabla de nueve verificaciones y explicación de los límites. Si una comprobación difiere, revisa el mapeo, el desplazamiento y la expectativa; reinicia Python para descartar estados residuales. Referencias R08–R10 en [fuentes](../../../docs/referencias.md).
