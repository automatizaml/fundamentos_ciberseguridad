"""Crea y compara un manifiesto en memoria de dos archivos temporales propios."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

NOMBRES = ("reporte.txt", "inventario.txt")
MAX_BYTES = 4096


def huella(ruta: Path) -> str:
    # Directorio controlado, sin escritores concurrentes. No usar con rutas no confiables.
    if ruta.is_symlink() or not ruta.is_file():
        raise ValueError("se exige archivo regular, sin enlace simbólico")
    h = hashlib.sha256()
    total = 0
    with ruta.open("rb") as f:
        while bloque := f.read(512):
            total += len(bloque)
            if total > MAX_BYTES:
                raise ValueError("archivo de laboratorio demasiado grande")
            h.update(bloque)
    return h.hexdigest()


def manifiesto(d: Path) -> dict:
    return {n: huella(d / n) for n in NOMBRES}


def comparar(d: Path, esperado: dict) -> dict:
    if set(esperado) != set(NOMBRES):
        raise ValueError("manifiesto no corresponde al laboratorio")
    r = {}
    for n in NOMBRES:
        p = d / n
        if p.is_symlink():
            r[n] = "no_verificable"
        elif not p.exists():
            r[n] = "ausente"
        else:
            try:
                r[n] = "igual" if huella(p) == esperado[n] else "distinto"
            except (ValueError, OSError):
                r[n] = "no_verificable"
    return r


if __name__ == "__main__":
    with TemporaryDirectory(prefix="sad-m04-") as t:
        d = Path(t)
        (d / "reporte.txt").write_bytes(b"reporte inicial\n")
        (d / "inventario.txt").write_bytes(b"AS-001\n")
        esperado = manifiesto(d)
        print("Inicial:", json.dumps(comparar(d, esperado), ensure_ascii=False))
        (d / "reporte.txt").write_bytes(b"reporte revisado\n")
        print("Tras cambio:", json.dumps(comparar(d, esperado), ensure_ascii=False))
        (d / "inventario.txt").unlink()
        print("Tras ausencia:", json.dumps(comparar(d, esperado), ensure_ascii=False))
