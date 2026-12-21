"""Diagrama de flujo de datos declarativo de un SaaS ficticio."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Nodo:
    id:str
    zona:str
    tipo:str
@dataclass(frozen=True)
class Flujo:
    id:str
    origen:str
    destino:str
    dato:str
    canal:str
NODOS=(
    Nodo("browser","externa","actor"),Nodo("edge","borde","proceso"),
    Nodo("web","app","proceso"),Nodo("api","app","proceso"),
    Nodo("db","datos","almacen"),Nodo("cola","datos","almacen"),
    Nodo("worker","app","proceso"),Nodo("repo","desarrollo","almacen"),
    Nodo("ci","build","proceso"),Nodo("registry","artefactos","almacen"),
    Nodo("release","operacion","proceso"),
)
FLUJOS=(
    Flujo("F01","browser","edge","solicitud","https"),
    Flujo("F02","edge","web","solicitud","https"),
    Flujo("F03","web","api","contexto","https"),
    Flujo("F04","api","db","documento","sql-tls"),
    Flujo("F05","api","cola","tarea","tls"),
    Flujo("F06","cola","worker","tarea","tls"),
    Flujo("F07","worker","db","documento","sql-tls"),
    Flujo("F08","repo","ci","fuente","https"),
    Flujo("F09","ci","registry","artefacto","https"),
    Flujo("F10","registry","release","artefacto","https"),
)
def validar(nodos,flujos):
    ns={n.id:n for n in nodos};fs={f.id:f for f in flujos}
    errores=[]
    if len(ns)!=len(nodos):errores.append("nodo duplicado")
    if len(fs)!=len(flujos):errores.append("flujo duplicado")
    for n in nodos:
        if not n.id or not n.zona or n.tipo not in {"actor","proceso","almacen"}:errores.append("nodo:"+n.id)
    for f in flujos:
        if f.origen==f.destino or f.origen not in ns or f.destino not in ns or not f.dato or not f.canal:
            errores.append("flujo:"+f.id)
    return errores
def cruces(nodos,flujos):
    if validar(nodos,flujos):raise ValueError("DFD inválido")
    ns={n.id:n for n in nodos}
    return tuple(f.id for f in flujos if ns[f.origen].zona!=ns[f.destino].zona)
def ejemplo():return {"nodos":len(NODOS),"flujos":len(FLUJOS),"cruces":cruces(NODOS,FLUJOS)}
if __name__=="__main__":print(ejemplo())
