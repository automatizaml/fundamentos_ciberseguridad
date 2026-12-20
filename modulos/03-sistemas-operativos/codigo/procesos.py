"""Observa exclusivamente un proceso hijo propio y su resultado."""
import json
import os
from pathlib import Path
import subprocess
import sys

# El programa hijo es constante; no se interpreta texto suministrado externamente.
HIJO = """
import json, os, sys
print(json.dumps({"pid": os.getpid(), "ppid": os.getppid()}, sort_keys=True))
sys.exit(int(sys.argv[1]))
"""


def hijo(codigo: int) -> dict:
    if type(codigo) is not int or codigo not in (0, 7):
        raise ValueError("código didáctico debe ser 0 o 7")
    p = subprocess.run(
        [sys.executable, "-c", HIJO, str(codigo)],
        capture_output=True, text=True, timeout=5, check=False,
    )
    datos = json.loads(p.stdout)
    return {"padre": os.getpid(), "hijo": datos["pid"],
            "ppid_hijo": datos["ppid"], "salida": p.returncode}


def limite() -> bool:
    """El hijo creado solo espera; subprocess.run lo termina si vence el plazo."""
    try:
        subprocess.run([sys.executable, "-c", "import time; time.sleep(2)"],
                       timeout=0.2, check=True, capture_output=True)
    except subprocess.TimeoutExpired:
        return True
    return False


def estado_propio() -> dict:
    """Campos explícitamente permitidos de procfs, si está disponible."""
    if not sys.platform.startswith("linux"):
        return {"disponible": False}
    campos = {"State", "Threads", "NoNewPrivs", "Seccomp"}
    try:
        contenido = Path("/proc/self/status").read_text(encoding="utf-8")
    except OSError:
        return {"disponible": False}
    resultado = {"disponible": True}
    for linea in contenido.splitlines():
        clave, sep, valor = linea.partition(":")
        if sep and clave in campos:
            resultado[clave] = valor.strip()
    return resultado


if __name__ == "__main__":
    for codigo in (0, 7):
        print(json.dumps(hijo(codigo), ensure_ascii=False))
    print("Timeout controlado:", limite())
    print("Estado propio:", estado_propio())
