"""Modelo de identidad; las cuentas son exclusivamente fixtures."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Principal:
    sid: str
    tenant: str
    roles: frozenset[str]
    activo: bool = True
    version: int = 1
    tipo: str = "humano"

A = Principal("u1", "A", frozenset({"lector", "editor"}))
B = Principal("u2", "B", frozenset({"lector"}))
BOT = Principal("s1", "A", frozenset({"buscador"}), tipo="servicio")

def contexto(principal, tenant_solicitado):
    """El tenant proviene de la identidad confiable, no de un parámetro."""
    return principal if principal.activo and principal.tenant == tenant_solicitado else None

def baja(principal):
    return replace(principal, activo=False, version=principal.version+1)

def demo():
    return {"A": contexto(A,"A") is not None, "otro":contexto(A,"B") is None,
            "baja":contexto(baja(A),"A") is None,"bot":BOT.tipo}

if __name__=="__main__": print(demo())
