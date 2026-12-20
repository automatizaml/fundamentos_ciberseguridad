"""Actualización validada de un registro JSON exclusivamente de prueba."""
import json
import os
from pathlib import Path
import tempfile


def validar(registro: dict) -> None:
    if not isinstance(registro, dict) or set(registro) != {"version", "monto"}:
        raise ValueError("estructura incorrecta")
    if type(registro["version"]) is not int or registro["version"] < 1:
        raise ValueError("versión debe ser entero positivo")
    if type(registro["monto"]) is not int or not 0 <= registro["monto"] <= 1_000_000:
        raise ValueError("monto debe ser entero entre 0 y 1000000 en el modelo")


def actualizar(ruta: Path, registro: dict) -> None:
    # El llamador controla ruta y directorio de laboratorio. No usar como API de rutas no confiables.
    validar(registro)
    temporal = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=ruta.parent, delete=False
        ) as f:
            temporal = Path(f.name)
            json.dump(registro, f, ensure_ascii=False, sort_keys=True)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(temporal, ruta)
    finally:
        if temporal is not None:
            temporal.unlink(missing_ok=True)


def leer(ruta: Path) -> dict:
    registro = json.loads(ruta.read_text(encoding="utf-8"))
    validar(registro)
    return registro


def main():
    # Se elimina el directorio al terminar; nunca modifica el disco fuera de su temporal.
    with tempfile.TemporaryDirectory(prefix="sad-lab-") as d:
        ruta = Path(d) / "registro.json"
        actualizar(ruta, {"version": 1, "monto": 1000})
        print("Inicial:", leer(ruta))
        try:
            actualizar(ruta, {"version": 2, "monto": -10})
        except ValueError as e:
            print("Rechazo esperado:", e)
        print("Tras rechazo:", leer(ruta))
        actualizar(ruta, {"version": 2, "monto": 1250})
        print("Actualizado:", leer(ruta))


if __name__ == "__main__":
    main()
