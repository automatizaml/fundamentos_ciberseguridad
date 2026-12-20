"""Inventario mínimo de software y dependencia directa de un SBOM de aula."""
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Componente:
    ref:str
    ecosistema:str
    nombre:str
    version:str|None
    directo:bool


def revisar(componentes, aristas):
    ids={c.ref:c for c in componentes}
    if len(ids)!=len(componentes) or any(not c.ref or not c.ecosistema or not c.nombre for c in componentes):
        raise ValueError("identidad de componente")
    if len(set(aristas))!=len(aristas) or any(a not in ids or b not in ids for a,b in aristas):
        raise ValueError("dependencia duplicada o referencia ajena")
    return {"componentes":len(ids),"version_conocida":sum(bool(c.version) for c in componentes),
            "sin_version":sorted(c.ref for c in componentes if not c.version),
            "directos":sum(c.directo for c in componentes),"aristas":len(aristas)}


def referencia_imagen(ref):
    # Solo diferencia referencia de digest explícito y etiqueta/ausencia.
    if re.fullmatch(r"[a-z0-9./_-]+@sha256:[a-f0-9]{64}",ref):return "digest_explicito"
    return "sin_digest_explicito"


def ejemplo():
    return [Componente("C1","pypi","app-ficticia","1.0",True),
            Componente("C2","pypi","lib-ficticia",None,False)], [("C1","C2")]


def demo():
    return revisar(*ejemplo()),referencia_imagen("lab/app:1.0")


if __name__=="__main__":
    print(demo())
