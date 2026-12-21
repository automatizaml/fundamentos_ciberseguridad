"""Catálogo STRIDE de hipótesis defensivas, no simulación de ataque."""
from dataclasses import dataclass
from dfd import NODOS,FLUJOS,validar
CATEGORIAS={"S":"suplantacion","T":"alteracion","R":"repudio",
            "I":"divulgacion","D":"denegacion","E":"elevacion"}
@dataclass(frozen=True)
class Amenaza:
    id:str
    objetivo:str
    categoria:str
    propiedad:str
    requisito:str
AMENAZAS=(
 Amenaza("T01","F01","S","identidad fiable","R01"),
 Amenaza("T02","F03","T","contexto verificable","R02"),
 Amenaza("T03","api","R","evento mínimo de decisión","R03"),
 Amenaza("T04","F04","I","separación por tenant","R04"),
 Amenaza("T05","F05","D","presupuesto por ámbito","R05"),
 Amenaza("T06","worker","E","alcance de tarea limitado","R06"),
 Amenaza("T07","F09","T","identidad de artefacto","R07"),
 Amenaza("T08","ci","E","mínimo privilegio de job","R08"),
 Amenaza("T09","web","I","proyección mínima de datos","R09"),
 Amenaza("T10","F10","R","procedencia verificable","R10"),
)
def revisar(amenazas,nodos=NODOS,flujos=FLUJOS):
    if validar(nodos,flujos):raise ValueError("DFD")
    objetivos={n.id for n in nodos}|{f.id for f in flujos}
    ids=set();faltas=[]
    for a in amenazas:
        if a.id in ids or a.objetivo not in objetivos or a.categoria not in CATEGORIAS or not a.propiedad or not a.requisito:
            faltas.append(a.id)
        ids.add(a.id)
    return faltas
def resumen(amenazas):
    if revisar(amenazas):raise ValueError("amenazas")
    return {k:sum(a.categoria==k for a in amenazas) for k in CATEGORIAS}
def ejemplo():return resumen(AMENAZAS)
if __name__=="__main__":print(ejemplo())
