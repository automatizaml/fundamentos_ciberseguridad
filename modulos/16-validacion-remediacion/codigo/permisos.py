"""Política por identidad, tenant, rol, recurso y operación."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Sujeto:
    id:str
    tenant:str
    rol:str
    activo:bool=True
@dataclass(frozen=True)
class Recurso:
    id:str
    tenant:str
    propietario:str
    estado:str
ROLES={"autor","revisor","lector"}
ESTADOS={"borrador","revision","aprobado","archivado"}
def permitido(s,r,accion):
    if not s.activo or not s.id or not s.tenant or s.tenant!=r.tenant or s.rol not in ROLES or r.estado not in ESTADOS:
        return False
    if accion=="leer":
        return r.estado=="aprobado" or s.id==r.propietario or (s.rol=="revisor" and r.estado=="revision")
    if accion=="enviar":
        return s.rol=="autor" and s.id==r.propietario and r.estado=="borrador"
    if accion=="aprobar":
        return s.rol=="revisor" and s.id!=r.propietario and r.estado=="revision"
    if accion=="archivar":
        return s.rol=="revisor" and s.id!=r.propietario and r.estado=="aprobado"
    return False
def sujetos():
    return {"ANA":Sujeto("ANA","A","autor"),"BETO":Sujeto("BETO","A","revisor"),
            "CLARA":Sujeto("CLARA","A","lector"),"DANI":Sujeto("DANI","B","autor"),
            "ELI":Sujeto("ELI","A","revisor",False)}
def ejemplo():
    ss=sujetos();r=Recurso("D-1","A","ANA","revision")
    return {k:permitido(v,r,"aprobar") for k,v in ss.items()}
if __name__=="__main__":print(ejemplo())
