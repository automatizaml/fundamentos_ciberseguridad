"""Autorización de ensayos sobre fixtures: no descubre ni toca activos."""
from dataclasses import dataclass
from datetime import datetime, timezone

UTC=timezone.utc
LAB="portal-documental-lab"
OPERACIONES=frozenset({"leer","transicion","validar","restaurar","retest"})
@dataclass(frozen=True)
class Alcance:
    destino:str
    desde:datetime
    hasta:datetime
    operaciones:frozenset
    aprobado:bool
    revision:str

def verificar(a, destino, operacion, ahora, revision):
    fechas=(ahora,a.desde,a.hasta)
    if any(x.tzinfo is None or x.utcoffset() is None for x in fechas):
        return False
    return (a.aprobado is True and a.destino==destino==LAB and
            bool(a.revision) and a.revision==revision and
            a.desde<=ahora<a.hasta and operacion in a.operaciones<=OPERACIONES)

def ejemplo():
    inicio=datetime(2026,12,20,12,tzinfo=UTC)
    fin=datetime(2026,12,20,13,tzinfo=UTC)
    a=Alcance(LAB,inicio,fin,frozenset({"leer","retest"}),True,"lab-v2")
    return {"en_ventana":verificar(a,LAB,"leer",inicio,"lab-v2"),
            "fin_exclusivo":verificar(a,LAB,"leer",fin,"lab-v2"),
            "revision_distinta":verificar(a,LAB,"leer",inicio,"lab-v1")}
if __name__=="__main__":print(ejemplo())
