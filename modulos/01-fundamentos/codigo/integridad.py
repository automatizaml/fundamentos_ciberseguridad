"""Verificación local de SHA-256 para archivos de un laboratorio educativo."""
from __future__ import annotations

import argparse
import hashlib
import hmac
import re
import sys
from pathlib import Path


def sha256_archivo(archivo: Path) -> str:
    """Calcula el resumen por bloques; no carga el archivo completo en memoria."""
    digest = hashlib.sha256()
    with archivo.open("rb") as entrada:
        while bloque := entrada.read(65536):
            digest.update(bloque)
    return digest.hexdigest()


def resumen_valido(valor: str) -> bool:
    return re.fullmatch(r"[0-9a-fA-F]{64}", valor) is not None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path, help="Ruta al archivo local")
    parser.add_argument("--esperado", help="SHA-256 obtenido de una referencia confiable")
    args = parser.parse_args(argv)
    if args.esperado is not None and not resumen_valido(args.esperado):
        parser.error("el resumen esperado debe contener exactamente 64 dígitos hexadecimales")
    try:
        actual = sha256_archivo(args.archivo)
    except OSError as exc:
        print(f"Error al leer el archivo: {exc}", file=sys.stderr)
        return 2
    print(actual)
    if args.esperado is None:
        return 0
    if hmac.compare_digest(actual, args.esperado.lower()):
        print("COINCIDE")
        return 0
    print("NO COINCIDE")
    return 1


if __name__ == "__main__":
    sys.exit(main())
