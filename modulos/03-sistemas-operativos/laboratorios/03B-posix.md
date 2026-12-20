# 03-B — Permisos Linux y verificación

[Índice](../README.md) · [Teoría](../04-permisos-linux.md) · [Código](../codigo/permisos_posix.py)

**Tiempo:** 60–90 min. **Alcance:** matriz de identidades inventadas y archivo temporal local. Linux/POSIX para modo real; modelo Python ejecutable también en Windows, sin pretender representar NTFS.

```bash
python3 codigo/permisos_posix.py
```

Predice r, w, x para modo 640. El programa compara tres sujetos y crea un archivo dentro de TemporaryDirectory. Usa Path.chmod solo sobre ese archivo, primero 640 y luego 600. stat.S_IMODE recupera bits de modo; el directorio fue observado 700.

| Sujeto | Clase | r | w | x |
|---|---|---|---|---|
| Propietario 1000 | u | sí | sí | no |
| Colega 1001, grupo 2000 | g | sí | no | no |
| Ajeno 1002, grupo 3000 | o | no | no | no |

No se crean usuarios del sistema. La matriz no comprueba ACL, montaje, controles MAC, privilegios, componentes de ruta ni acceso de root. Por ejemplo, 640 localizado dentro de un directorio 700 impide normalmente que un colega atraviese esa ruta, aun si el archivo permite lectura al grupo.

## Experimento de selección

```python
import sys
sys.path.insert(0, "codigo")
from permisos_posix import permite
assert not permite(0o047, 1000, 2000, 1000, {2000}, "r")
assert permite(0o047, 1000, 2000, 1001, {2000}, "r")
assert permite(0o047, 1000, 2000, 1002, {3000}, "w")
```

El propietario de modo 047 no adquiere bits de g u o solo por pertenecer también a esos grupos. No uses 047 como recomendación operativa: es un caso de demostración del algoritmo.

En el anexo Linux, ejecuta el bloque de preparación en una shell de trabajo, no en servidor real. Comprueba `stat -c '%a %s' -- "$f"`, cambia solo el archivo de ensayo a 640, vuelve a consultar, restaura 600. Cierra con la rutina de limpieza descrita. Si el FS no reproduce esos modos, registra sistema de archivos y limitación, sin modificar montajes.

## Desafío

Calcula y comprueba las matrices 600, 750 y 644 usando el modelo. Agrega prueba de rechazo de root y de operación no soportada. Explica qué cambia si hay ACL predeterminada del directorio y por qué modo no prueba acceso efectivo. Ejecuta suite. **Evidencia:** matrices, versión, modo observado, una prueba negativa y una limitación. No use accesos de otras cuentas reales.
