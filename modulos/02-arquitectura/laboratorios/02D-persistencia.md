# Laboratorio 02-D — Actualizaciones de archivos y errores controlados

[Volver al módulo](../README.md) · [Teoría](../05-almacenamiento.md)

**Objetivo:** proteger un registro sintético contra entradas inválidas y distinguir la visibilidad de una actualización de la durabilidad tras una pérdida de energía. **Tiempo:** 60–90 minutos. **Alcance:** archivos temporales propios que se eliminan automáticamente. No usar archivos empresariales.

## 1. Ejecutar

```bash
python3 codigo/persistencia.py
```

Salida observada:

```text
Inicial: {'monto': 1000, 'version': 1}
Rechazo esperado: monto debe ser entero entre 0 y 1000000 en el modelo
Tras rechazo: {'monto': 1000, 'version': 1}
Actualizado: {'monto': 1250, 'version': 2}
```

El registro pertenece a la empresa ficticia, no representa un pago real. Los montos enteros y el rango son una regla inventada para el ejercicio.

## 2. Comprender el mecanismo

Abre [persistencia.py](../codigo/persistencia.py). `validar` comprueba estructura y tipos exactos antes de escribir; esto evita que True se acepte como entero. `NamedTemporaryFile` crea un archivo en el mismo directorio, `json.dump` serializa, `flush` vacía el búfer de Python, `fsync` solicita sincronizar el descriptor y `os.replace` reemplaza el nombre de destino. La limpieza en `finally` intenta eliminar archivos temporales sobrantes.

El temporal comparte el sistema de archivos con el destino bajo el supuesto de directorio local controlado. No se sincroniza expresamente el directorio después del reemplazo ni se comprueba el comportamiento del dispositivo bajo corte de energía. No es una base de datos transaccional, no impide conflictos de concurrentes, no autentica quien escribe y no es un patrón completo para un directorio no confiable.

## 3. Construir una prueba de conservación

Inicia Python dentro del módulo:

```python
import sys
sys.path.insert(0, "codigo")
from pathlib import Path
from tempfile import TemporaryDirectory
from persistencia import actualizar, leer

with TemporaryDirectory() as d:
    ruta = Path(d) / "registro.json"
    actualizar(ruta, {"version": 1, "monto": 1000})
    antes = ruta.read_bytes()
    try:
        actualizar(ruta, {"version": 2, "monto": True})
    except ValueError as error:
        print(error)
    assert ruta.read_bytes() == antes
    print(leer(ruta))
```

La igualdad de bytes comprueba que una entrada rechazada no alteró ese archivo. No prueba que toda interrupción posible preserve los datos.

## 4. Simular el fallo del reemplazo

```bash
python3 -m unittest discover -s tests -p test_laboratorios.py -k TestPersistencia -v
```

Abre [test_laboratorios.py](../tests/test_laboratorios.py) y busca `test_fallo_replace_conserva_original_y_limpia`. Sustituye temporalmente `os.replace` por una función que lanza OSError mediante `unittest.mock.patch`; comprueba que el registro previo permanece y no queda un temporal. No simula el fallo durante la escritura física ni un corte eléctrico.

## 5. Desafío y evidencia

Construye una prueba que intente los siguientes montos: 0, 1000000, 1000001, -1, 3.5 y True. En una copia del laboratorio, agrega comprobación de que la próxima versión supera la anterior bajo el supuesto de un solo escritor. ¿Por qué dos escritores aún podrían obtener conflictos aun validando antes de reemplazar? Explica dos controles adicionales adecuados (por ejemplo, transacciones o un mecanismo de bloqueo que todos los escritores respeten).

Registra los resultados, el ensayo del fallo simulado y los límites. Si aparece OSError, detén el ensayo y revisa ubicación y permisos de tu directorio temporal; no repitas sobre un archivo importante ni fuerces apagados. Referencias R08 y R13 en [fuentes](../../../docs/referencias.md).
