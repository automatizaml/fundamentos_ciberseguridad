"""Importa una muestra CSV acotada y publica un resumen JSON en stdout."""
from collections import Counter
import csv
import io
import json
from pathlib import Path
from inventario import validar

COLUMNAS = ["identificador", "tipo", "criticidad", "respaldo_verificado"]
MAX_BYTES = 8192
MAX_FILAS = 100


def convertir(texto: str) -> dict:
    if type(texto) is not str or len(texto.encode("utf-8")) > MAX_BYTES:
        raise ValueError("entrada demasiado grande o inválida")
    lector = csv.DictReader(io.StringIO(texto, newline=""), strict=True)
    try:
        cabecera = lector.fieldnames
    except csv.Error as e:
        raise ValueError("cabecera CSV incorrecta") from e
    if cabecera != COLUMNAS:
        raise ValueError("cabecera inesperada")
    tipos = Counter()
    vistos = set()
    rechazadas = []
    try:
        for n, fila in enumerate(lector, 1):
            if n > MAX_FILAS:
                raise ValueError("demasiadas filas")
            try:
                if set(fila) != set(COLUMNAS) or any(type(v) is not str for v in fila.values()):
                    raise ValueError("columnas incorrectas")
                if fila["criticidad"] not in {"1", "2", "3", "4", "5"}:
                    raise ValueError("criticidad inválida")
                if fila["respaldo_verificado"] not in {"true", "false"}:
                    raise ValueError("booleano inválido")
                d = dict(fila)
                d["criticidad"] = int(fila["criticidad"])
                d["respaldo_verificado"] = fila["respaldo_verificado"] == "true"
                a = validar(d)
                if a.identificador in vistos:
                    raise ValueError("duplicado")
            except ValueError:
                rechazadas.append(n)  # ordinal de registro, no necesariamente línea física
                continue
            vistos.add(a.identificador)
            tipos[a.tipo] += 1
    except csv.Error as e:
        raise ValueError("CSV sintácticamente incorrecto") from e
    return {"aceptados": len(vistos), "por_tipo": dict(sorted(tipos.items())), "rechazados": rechazadas}


def leer_fixture() -> str:
    ruta = Path(__file__).resolve().parents[1] / "datos" / "activos.csv"
    with ruta.open("rb") as f:
        datos = f.read(MAX_BYTES + 1)
    if len(datos) > MAX_BYTES:
        raise ValueError("archivo demasiado grande")
    return datos.decode("utf-8")


if __name__ == "__main__":
    print(json.dumps(convertir(leer_fixture()), ensure_ascii=False, indent=2))
