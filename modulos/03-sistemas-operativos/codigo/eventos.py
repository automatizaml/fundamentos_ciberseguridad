"""Analiza exclusivamente eventos ficticios en JSONL, sin acceso a registros del SO."""
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path

CAMPOS = {"utc", "servicio", "evento", "estado"}
SERVICIOS = {"portal-demo", "backup-demo"}
EVENTOS = {"inicio", "verificacion"}
ESTADOS = {"ok", "error"}


def parsear(linea: str) -> dict:
    d = json.loads(linea)
    if not isinstance(d, dict) or set(d) != CAMPOS:
        raise ValueError("campos inválidos")
    if any(type(v) is not str for v in d.values()):
        raise ValueError("valores deben ser cadenas")
    if d["servicio"] not in SERVICIOS or d["evento"] not in EVENTOS or d["estado"] not in ESTADOS:
        raise ValueError("valor fuera del conjunto didáctico")
    fecha = datetime.fromisoformat(d["utc"].replace("Z", "+00:00"))
    if fecha.tzinfo is None or fecha.utcoffset() != timezone.utc.utcoffset(fecha):
        raise ValueError("se exige fecha con zona UTC")
    return d


def resumir(lineas) -> dict:
    totales = Counter()
    errores = Counter()
    rechazados = []
    for numero, linea in enumerate(lineas, 1):
        try:
            d = parsear(linea)
        except ValueError:
            rechazados.append(numero)
            continue
        totales[d["servicio"]] += 1
        if d["estado"] == "error":
            errores[d["servicio"]] += 1
    return {"totales": dict(sorted(totales.items())),
            "errores": dict(sorted(errores.items())),
            "lineas_rechazadas": rechazados}


if __name__ == "__main__":
    ruta = Path(__file__).resolve().parents[1] / "datos" / "eventos.jsonl"
    with ruta.open(encoding="utf-8") as f:
        print(json.dumps(resumir(f), indent=2, ensure_ascii=False))
