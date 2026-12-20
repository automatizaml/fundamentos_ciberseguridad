# Laboratorio 02-E — Observar el propio entorno de ejecución

[Volver al módulo](../README.md) · [Teoría](../01-arquitectura.md) · [Privilegios](../06-privilegios-y-arranque.md)

**Objetivo:** distinguir propiedades observables del proceso de afirmaciones sobre la arquitectura física, el hipervisor o los privilegios. **Tiempo:** 30–45 minutos. **Alcance:** proceso Python propio y sus metadatos básicos; ningún escaneo, enumeración de usuarios ni conexión de red.

## 1. Ejecutar

```bash
python3 codigo/perfil_equipo.py
```

El [programa](../codigo/perfil_equipo.py) devuelve JSON. Ejemplo observado en el entorno de prueba:

```json
{
  "sistema_reportado": "Linux",
  "arquitectura_reportada": "x86_64",
  "bits_puntero_proceso": 64,
  "orden_bytes": "little",
  "version_python": "3.12.16",
  "implementacion_python": "CPython",
  "pid_propio": 14
}
```

El PID es dinámico. Una VM, un contenedor o una capa de traducción puede influir en la información reportada. No se puede deducir de estos campos número de núcleos físicos, aislamiento de tenants, activación de Secure Boot, protección de claves, parches del kernel ni derechos del proceso.

## 2. Examinar código y contrastar

- `platform.machine()` reporta la arquitectura identificada por el entorno.
- `struct.calcsize("P")` devuelve el tamaño nativo del puntero del proceso; se convierte a bits multiplicando por 8.
- `sys.byteorder` indica el orden nativo declarado por Python.
- `os.getpid()` identifica el proceso que ejecuta esa instrucción, no un usuario.

Ejecuta este segundo experimento (no usa red ni abre archivos):

```python
import struct
import sys
import os

n = 0x12345678
nativo = struct.pack("=I", n)
print(nativo.hex())
assert nativo == n.to_bytes(4, sys.byteorder)
print("PID de esta sesión:", os.getpid())
```

`=I` usa orden nativo y tamaño estándar sin relleno. Compara con el laboratorio 02-A y, si compilaste C, con ese programa. Abre otra sesión y explica por qué el PID puede diferir incluso en el mismo equipo.

## 3. Desafío

Añade un campo `bytes_puntero_proceso` a una copia del programa y una comprobación de coherencia. Si tienes dos entornos propios (p. ej., macOS ARM64 y una VM Linux), ejecuta ambos sin alterar configuraciones. Registra diferencias y declarativas: dos entornos pueden compartir orden de bytes a pesar de tener ISA distintas. No es necesario obtener un segundo dispositivo.

Ejecuta `python3 -m unittest discover -s tests -v`. Si Python no está disponible, sigue la guía del estudiante y no descargues binarios no confiables. Guarda solo los campos necesarios; no publiques datos de inventario operativo o identidad de un entorno real.

**Evidencia:** tabla de comparaciones, versión, interpretación de bits del puntero y tres propiedades que no se pueden inferir del JSON. Fuentes R09–R11, R13 y R14 en [referencias](../../../docs/referencias.md).
