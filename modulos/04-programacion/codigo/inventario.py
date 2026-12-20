"""Modelo de inventario de activos ficticios; valida antes de clasificar."""
from dataclasses import dataclass
import json
import re

ID = re.compile(r"AS-[0-9]{3}", re.ASCII)
TIPOS = {"servidor", "estacion", "servicio"}


@dataclass(frozen=True)
class Activo:
    identificador: str
    tipo: str
    criticidad: int
    respaldo_verificado: bool


def validar(d: dict) -> Activo:
    if not isinstance(d, dict) or set(d) != {"identificador", "tipo", "criticidad", "respaldo_verificado"}:
        raise ValueError("estructura de activo incorrecta")
    if type(d["identificador"]) is not str or not ID.fullmatch(d["identificador"]):
        raise ValueError("identificador inválido")
    if type(d["tipo"]) is not str or d["tipo"] not in TIPOS:
        raise ValueError("tipo inválido")
    if type(d["criticidad"]) is not int or not 1 <= d["criticidad"] <= 5:
        raise ValueError("criticidad debe ser entero 1–5")
    if type(d["respaldo_verificado"]) is not bool:
        raise ValueError("respaldo_verificado debe ser booleano")
    return Activo(**d)


def evaluar(registros: list[dict]) -> dict:
    if not isinstance(registros, list) or len(registros) > 100:
        raise ValueError("inventario debe ser lista de hasta 100 elementos")
    vistos = set()
    revisar = []
    for d in registros:
        activo = validar(d)
        if activo.identificador in vistos:
            raise ValueError("identificador duplicado")
        vistos.add(activo.identificador)
        # Regla didáctica, no puntuación oficial ni estimación de probabilidad.
        if activo.criticidad >= 4 and not activo.respaldo_verificado:
            revisar.append(activo.identificador)
    return {"total": len(vistos), "revisar": sorted(revisar)}


EJEMPLO = [
    {"identificador": "AS-001", "tipo": "servidor", "criticidad": 5, "respaldo_verificado": False},
    {"identificador": "AS-002", "tipo": "estacion", "criticidad": 2, "respaldo_verificado": False},
    {"identificador": "AS-003", "tipo": "servicio", "criticidad": 4, "respaldo_verificado": True},
]

if __name__ == "__main__":
    print(json.dumps(evaluar(EJEMPLO), ensure_ascii=False))
