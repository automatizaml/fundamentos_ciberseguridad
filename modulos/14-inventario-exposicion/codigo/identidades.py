"""Comparar permisos declarados y observados de identidades ficticias."""
from dataclasses import dataclass


@dataclass(frozen=True,order=True)
class Permiso:
    identidad:str
    recurso:str
    accion:str


def comparar(permitidos,observados,completo):
    a,b=set(permitidos),set(observados)
    if len(a)!=len(permitidos) or len(b)!=len(observados):
        raise ValueError("permiso duplicado")
    if any(not all((p.identidad,p.recurso,p.accion)) for p in a|b):
        raise ValueError("permiso incompleto")
    return {"adicionales":tuple(sorted(b-a)),"ausentes":tuple(sorted(a-b)) if completo else None,
            "coinciden":tuple(sorted(a&b)),"completo":bool(completo)}


def demo():
    p=[Permiso("svc-api","bd-lab","leer")]
    r=p+[Permiso("svc-api","archivo-lab","borrar")]
    return comparar(p,r,True)


if __name__=="__main__":
    print(demo())
