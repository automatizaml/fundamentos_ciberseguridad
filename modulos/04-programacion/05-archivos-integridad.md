# 4.5 — Archivos, rutas y evidencia de integridad

[Índice](README.md) · [Anterior](04-csv-json.md) · [Siguiente](06-sockets.md)

**Objetivo:** construir un manifiesto de hashes de nombres permitidos y distinguir igual, distinto, ausente o no verificable.

## Rutas y recursos

Una ruta es un nombre que se resuelve a un objeto; no garantiza identidad persistente. pathlib.Path expresa rutas sin construir cadenas con separadores dependientes de plataforma. Path.open puede fallar por ruta inexistente, permisos, montaje o recursos. Una comprobación is_file seguida de open no es garantía contra cambios concurrentes; se usa aquí solamente en un directorio propio sin escritores externos. En producción es necesario considerar enlaces, carreras, permisos, descriptores y límites.

```python
from pathlib import Path
p = Path("datos") / "activos.csv"
print(p.name, p.suffix)
```

No uses entrada no confiable para elegir rutas fuera del alcance. La CLI solo admite los nombres fijo limpio y mixto; el programa mapea internamente a muestras. No ofrece --archivo arbitrario ni recorre discos. El manifiesto de 04-D considera dos nombres constantes del directorio temporal, sin seguir enlaces simbólicos deliberados.

## Hash incremental

SHA-256 produce una huella de 256 bits. Dos entradas exactas iguales producen la misma huella; encontrar colisiones deliberadas para el algoritmo bajo supuestos vigentes es computacionalmente difícil; no es una función inyectiva. Un hash no es cifrado ni firma. Si alguien modifica datos y también la referencia de huella, una comparación puede no descubrirlo.

Para archivos de tamaño variable es preferible leer fragmentos:
```python
import hashlib
h = hashlib.sha256()
h.update(b"reporte ")
h.update(b"inicial\n")
assert h.hexdigest() == hashlib.sha256(b"reporte inicial\n").hexdigest()
```

El estado interno se actualiza sobre la misma secuencia; el resultado no depende de cómo se dividen los bloques. En el código local, los bloques son de 512 bytes con máximo de 4096 en total. Esto ejemplifica límite y costo incremental; no pretende medir rendimiento de archivos grandes.

## Manifiesto y estados

Un manifiesto relaciona el recurso definido y su digest esperado. El ejercicio genera dos archivos propios y conserva hashes en memoria. Luego modifica uno y elimina el otro. El reporte distingue:

| Estado | Interpretación |
|---|---|
| igual | Hash observado coincide con la referencia en ese instante |
| distinto | Comparación detecta diferencia de bytes |
| ausente | Nombre no encontrado según observación |
| no_verificable | No pudo comprobarse con las condiciones del laboratorio |

No marca ausente como igual. Tampoco prueba quién realizó el cambio ni si era legítimo. Un hash de un archivo de respaldo no evidencia que la restauración sea funcional. En una operación real, protege la referencia de huellas, versiona autorización de cambios y verifica restauración de datos y servicios.

## Prueba defensiva

En un repositorio de despliegue se desea identificar cambios inesperados en un artefacto. Primero define fuente de referencia, artefactos exactos, estados de resultado y acción ante error. No automatices eliminación ni modificación de archivos al detectar diferencia. Produce evidencia, revisa cambio autorizado, y usa controles de proceso de despliegue (Git, artefactos firmados cuando correspondan, permisos).

El laboratorio usa TemporaryDirectory, por lo que el manifiesto desaparece al terminar: no es diseño de sistema de auditoría persistente. También ignora archivos adicionales deliberadamente, hashes solo de los dos nombres. Si el alcance exige detectar archivos extra, se necesita una política de inventario separada y segura.

**Práctica:** [04-D](laboratorios/04D-integridad.md), añade prueba de tamaño máximo; compara hash antes/después únicamente en carpeta de práctica. 

**Fuentes:** R05, R16, R22 y R36.
