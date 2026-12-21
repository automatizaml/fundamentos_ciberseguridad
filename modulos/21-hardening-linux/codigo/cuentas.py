"""Inventario de cuentas declarado, no lee /etc/passwd ni shadow."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Cuenta:
    nombre:str;tipo:str;login:bool;responsable:str;activa:bool
def evaluar(c):
    razones=[]
    if not c.responsable:razones.append("SIN_DUENO")
    if c.tipo=="servicio" and c.login:razones.append("LOGIN_INTERACTIVO")
    if not c.activa and c.login:razones.append("BAJA_INCOMPLETA")
    return razones
def demo():
    return {"servicio":evaluar(Cuenta("worker","servicio",False,"equipo",True)),
            "cuenta":evaluar(Cuenta("job","servicio",True,"",False))}
if __name__=="__main__":print(demo())
