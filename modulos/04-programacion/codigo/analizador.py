"""CLI defensiva: solo procesa los dos archivos sintéticos del módulo."""
import argparse
import json
import sys
from lector_logs import leer_muestra, resumen


def umbral(s: str) -> int:
    if s not in {str(i) for i in range(1, 101)}:
        raise argparse.ArgumentTypeError("use un entero entre 1 y 100")
    return int(s)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--muestra", choices=["limpio", "mixto"], default="limpio")
    p.add_argument("--umbral", type=umbral, default=4,
                   help="alerta si los errores observados son al menos este número")
    args = p.parse_args(argv)
    try:
        r = resumen(leer_muestra(args.muestra))
    except (ValueError, OSError):
        print("No se pudo interpretar la muestra", file=sys.stderr)
        return 3
    total = sum(r["errores"].values())
    r["alerta"] = total >= args.umbral
    print(json.dumps(r, ensure_ascii=False, sort_keys=True))
    # Un dato inválido prima sobre la decisión por umbral. No silenciar rechazos.
    if r["rechazos"]:
        return 3
    return 1 if r["alerta"] else 0


if __name__ == "__main__":
    sys.exit(main())
