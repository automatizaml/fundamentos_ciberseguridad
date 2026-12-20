"""Paquete de evidencia sintética; integridad, no autenticidad."""
import hashlib
import json
import re
from dataclasses import dataclass

ID = re.compile(r"[A-Z][A-Z0-9_-]{0,31}\Z")
CAMPOS = frozenset({"caso", "build", "estado", "duracion_ms", "codigo"})
ESTADOS = {"pasa", "falla", "indeterminado", "bloqueado"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sintetizar(datos):
    # Allowlist estricta con tipos; no copiar cuerpos, headers o usuario real.
    if set(datos) - CAMPOS or not {"caso", "build", "estado"} <= set(datos):
        raise ValueError("campos no permitidos o ausentes")
    r = {}
    for k, v in datos.items():
        if k in ("caso", "build") and (not isinstance(v, str) or not ID.fullmatch(v)):
            raise ValueError("ID inválido")
        if k == "estado" and (not isinstance(v, str) or v not in ESTADOS):
            raise ValueError("estado inválido")
        if k == "duracion_ms" and (type(v) is not int or not 0 <= v <= 1_000_000):
            raise ValueError("duración inválida")
        if k == "codigo" and (type(v) is not int or not 100 <= v <= 599):
            raise ValueError("código inválido")
        r[k] = v
    return json.dumps(r, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode("ascii")


@dataclass(frozen=True)
class Entrada:
    id: str
    tamaño: int
    digest: str


def manifiesto(objetos):
    if any(not isinstance(k, str) or not ID.fullmatch(k) or not isinstance(b, bytes)
           for k, b in objetos.items()):
        raise ValueError("objeto no permitido")
    return tuple(Entrada(k, len(b), sha(b)) for k, b in sorted(objetos.items()))


def verificar(objetos, esperado):
    try:
        return manifiesto(objetos) == esperado
    except ValueError:
        return False


def demo():
    b = sintetizar({"caso": "T1", "build": "B1", "estado": "pasa", "codigo": 403})
    m = manifiesto({"E1": b})
    return verificar({"E1": b}, m), verificar({"E1": b+b"!"}, m), m[0].tamaño


if __name__ == "__main__":
    print(demo())
