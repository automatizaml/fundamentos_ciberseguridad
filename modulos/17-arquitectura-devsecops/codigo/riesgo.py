"""Matriz ordinal didáctica; incertidumbre no se transforma en probabilidad."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Valor:
    impacto:int|None
    plausibilidad:int|None
def nivel(v):
    for x in (v.impacto,v.plausibilidad):
        if x is not None and (type(x) is not int or x not in (1,2,3)):raise ValueError("escala")
    if v.impacto is None or v.plausibilidad is None:return "INCIERTO"
    return [["BAJO","BAJO","MEDIO"],["BAJO","MEDIO","ALTO"],["MEDIO","ALTO","CRITICO"]][v.impacto-1][v.plausibilidad-1]
def residual(inicial,posterior,evidencia):
    if evidencia!="PASA":return {"inicial":nivel(inicial),"residual":"NO_VERIFICADO"}
    return {"inicial":nivel(inicial),"residual":nivel(posterior)}
def ejemplo():return [residual(Valor(3,3),Valor(3,1),s) for s in ("PASA","BLOQUEADO")]
if __name__=="__main__":print(ejemplo())
