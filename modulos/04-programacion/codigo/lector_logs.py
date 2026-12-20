"""Analiza registros ficticios acotados. No lee logs del anfitrión."""
from collections import Counter
from datetime import datetime
from pathlib import Path
import json
import re

MAX_ARCHIVO = 16_384
MAX_LINEA = 160
MAX_LINEAS = 100
PATRON = re.compile(
    r"(?P<utc>[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z) "
    r"servicio=(?P<servicio>portal-demo|backup-demo) "
    r"estado=(?P<estado>OK|ERROR) ms=(?P<ms>[0-9]{1,5})", re.ASCII
)


def registro(linea: str) -> dict:
    if type(linea) is not str or len(linea) > MAX_LINEA:
        raise ValueError("línea inválida o demasiado larga")
    m = PATRON.fullmatch(linea)
    if m is None:
        raise ValueError("formato incorrecto")
    d = m.groupdict()
    datetime.strptime(d["utc"], "%Y-%m-%dT%H:%M:%SZ")
    ms = int(d["ms"])
    if ms > 60_000:
        raise ValueError("latencia fuera de rango")
    d["ms"] = ms
    return d


def resumen(texto: str) -> dict:
    if type(texto) is not str or len(texto.encode("utf-8")) > MAX_ARCHIVO:
        raise ValueError("entrada inválida o demasiado grande")
    lineas = texto.splitlines()
    if len(lineas) > MAX_LINEAS:
        raise ValueError("demasiadas líneas")
    observados = Counter()
    errores = Counter()
    rechazos = []
    for n, linea in enumerate(lineas, 1):
        try:
            d = registro(linea)
        except ValueError:
            rechazos.append(n)
            continue
        observados[d["servicio"]] += 1
        if d["estado"] == "ERROR":
            errores[d["servicio"]] += 1
    return {"observados": dict(sorted(observados.items())),
            "errores": dict(sorted(errores.items())),
            "rechazos": rechazos}


def leer_muestra(nombre: str) -> str:
    if nombre not in {"limpio", "mixto"}:
        raise ValueError("muestra desconocida")
    ruta = Path(__file__).resolve().parents[1] / "datos" / f"eventos-{nombre}.log"
    with ruta.open("rb") as f:
        datos = f.read(MAX_ARCHIVO + 1)
    if len(datos) > MAX_ARCHIVO:
        raise ValueError("muestra demasiado grande")
    return datos.decode("utf-8", errors="strict")


if __name__ == "__main__":
    print(json.dumps(resumen(leer_muestra("mixto")), ensure_ascii=False, indent=2))
