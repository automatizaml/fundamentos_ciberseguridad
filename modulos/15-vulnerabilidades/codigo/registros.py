"""Normalización de registros didácticos LAB-*, no implementación del esquema CVE."""
from dataclasses import dataclass
import re
from datetime import datetime,timezone
T0=datetime(2026,12,20,12,tzinfo=timezone.utc)
@dataclass(frozen=True)
class Ficha:
    id:str
    estado:str
    fuente:str
    modificado:datetime
    cwe:tuple[str,...]=()
def validar(f):
    if not re.fullmatch(r"LAB-[0-9]{4}",f.id) or f.estado not in {"publicado","reservado","rechazado"}: raise ValueError("id/estado")
    if not f.fuente or f.modificado.utcoffset() is None: raise ValueError("proveniencia")
    if any(not re.fullmatch(r"CWE-[1-9][0-9]*",x) for x in f.cwe): raise ValueError("CWE formato")
    return f
def reconciliar(fichas,corte):
    if corte.utcoffset() is None: raise ValueError("corte")
    groups={}
    for f in fichas:
        validar(f)
        if f.modificado>corte: raise ValueError("futuro")
        groups.setdefault(f.id,[]).append(f)
    out={}
    for k,fs in groups.items():
        latest=max(f.modificado for f in fs)
        current=[f for f in fs if f.modificado==latest]
        out[k]=(current[0].estado if len({f.estado for f in current})==1 else "conflicto",tuple(sorted({f.fuente for f in current})))
    return out
def demo():
    return reconciliar([Ficha("LAB-0001","publicado","CNA-sim",T0,("CWE-125",)),Ficha("LAB-0002","rechazado","CNA-sim",T0)],T0)
if __name__=="__main__": print(demo())
