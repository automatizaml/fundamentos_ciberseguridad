"""Métricas de cobertura y frescura, excepciones con fecha (no score de seguridad)."""
from dataclasses import dataclass
from datetime import datetime,timedelta
from observaciones import T0


@dataclass(frozen=True)
class Ficha:
    id:str
    ultima:datetime|None
    dueño:str|None
    evidencia:str|None


def resumen(universo,fichas,corte,edad_max):
    if len(set(universo))!=len(universo) or len({f.id for f in fichas})!=len(fichas) or corte.utcoffset() is None or edad_max<timedelta(0):
        raise ValueError("marco inválido")
    ids=set(universo); d={f.id:f for f in fichas}
    if not set(d)<=ids:raise ValueError("ficha ajena")
    estados={"vigente":0,"vencida":0,"desconocida":0}
    sin_dueño=0
    for i in ids:
        f=d.get(i)
        sin_dueño+=not f or not f.dueño
        if f and f.ultima is not None and (f.ultima.utcoffset() is None or f.ultima>corte):
            raise ValueError("fecha inválida")
        if not f or not f.evidencia or f.ultima is None:estado="desconocida"
        elif corte-f.ultima>edad_max:estado="vencida"
        else:estado="vigente"
        estados[estado]+=1
    n=len(ids)
    return {"universo":n,**estados,"sin_dueño":sin_dueño,
            "cobertura_fresca":estados["vigente"]/n if n else None}


@dataclass(frozen=True)
class Excepcion:
    id:str
    responsable:str
    vence:datetime
    evidencia:str


def estado_excepcion(e,corte):
    if corte.utcoffset() is None or e.vence.utcoffset() is None:raise ValueError("hora")
    if not e.responsable or not e.evidencia:return "sin_aprobacion_documentada"
    return "vigente_documental" if corte<e.vence else "vencida"


def demo():
    f=[Ficha("A1",T0,"equipo","E1"),Ficha("A2",T0-timedelta(days=8),"equipo","E2")]
    return resumen(["A1","A2","A3"],f,T0,timedelta(days=7))


if __name__=="__main__":
    print(demo())
