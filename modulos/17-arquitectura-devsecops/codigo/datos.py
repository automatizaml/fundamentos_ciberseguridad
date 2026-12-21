"""Flujo de datos: clasificación, finalidad y destinatario; sin datos reales."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Campo:
    nombre:str
    clase:str
    finalidades:frozenset
NIVELES={"publico":0,"interno":1,"confidencial":2,"restringido":3}
CAMPOS=(Campo("id","interno",frozenset({"vista","auditoria"})),
        Campo("estado","interno",frozenset({"vista","auditoria"})),
        Campo("titulo","confidencial",frozenset({"vista"})),
        Campo("cuerpo","restringido",frozenset({"lectura"})),
        Campo("referencia_clave","restringido",frozenset({"operacion"})))
def autorizar(campo,finalidad,techo,tenant_origen,tenant_destino):
    if campo.clase not in NIVELES or techo not in NIVELES:return False
    return (bool(tenant_origen) and tenant_origen==tenant_destino and
            finalidad in campo.finalidades and NIVELES[campo.clase]<=NIVELES[techo])
def seleccionar(campos,finalidad,techo,a,b):
    return tuple(c.nombre for c in campos if autorizar(c,finalidad,techo,a,b))
def ejemplo():
    return {"vista":seleccionar(CAMPOS,"vista","confidencial","A","A"),
            "audit":seleccionar(CAMPOS,"auditoria","interno","A","A"),
            "otro":seleccionar(CAMPOS,"vista","restringido","A","B")}
if __name__=="__main__":print(ejemplo())
