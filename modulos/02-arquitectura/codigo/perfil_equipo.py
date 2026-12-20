"""Metadatos mínimos del propio proceso; no accede a red ni otros procesos."""
import json
import os
import platform
import struct
import sys


def perfil() -> dict:
    return {
        "sistema_reportado": platform.system(),
        "arquitectura_reportada": platform.machine(),
        "bits_puntero_proceso": struct.calcsize("P") * 8,
        "orden_bytes": sys.byteorder,
        "version_python": platform.python_version(),
        "implementacion_python": platform.python_implementation(),
        "pid_propio": os.getpid(),
    }


if __name__ == "__main__":
    print(json.dumps(perfil(), indent=2, ensure_ascii=False))
