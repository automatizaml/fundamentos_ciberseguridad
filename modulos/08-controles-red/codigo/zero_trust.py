"""PDP/PEP conceptual; entradas verificadas se SUPONEN, no verifica tokens ni MFA.
Cada decisión evalúa recurso, acción, tenant, identidad, dispositivo y tiempo.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Contexto:
    sujeto: str
    tenant: str
    rol: str
    identidad_verificada: bool
    mfa: bool
    dispositivo_gestionado: bool
    revocado: bool
    expira: int
    riesgo: str

@dataclass(frozen=True)
class Recurso:
    id: str
    tenant: str
    clase: str

PERMISOS={
    "lector":{("documento","leer")},
    "firmante":{("documento","leer"),("documento","firmar")},
    "admin":{("documento","leer"),("configuracion","administrar")},
}


def decidir(c,r,accion,ahora):
    if type(ahora) is not int or type(c.expira) is not int or ahora<0 or c.expira<0:
        raise ValueError("tiempo")
    if any(type(x) is not bool for x in (c.identidad_verificada,c.mfa,c.dispositivo_gestionado,c.revocado)):
        raise ValueError("señales")
    if not all(isinstance(x,str) and x for x in (c.sujeto,c.tenant,c.rol,r.id,r.tenant,r.clase,accion)):
        raise ValueError("atributos")
    if not c.identidad_verificada: return False,"identidad"
    if c.revocado or ahora>=c.expira: return False,"sesion"
    if c.tenant!=r.tenant: return False,"tenant"
    if c.riesgo!="bajo": return False,"riesgo_o_desconocido"
    if not c.dispositivo_gestionado: return False,"postura"
    if (r.clase,accion) not in PERMISOS.get(c.rol,set()): return False,"permiso"
    if accion in {"firmar","administrar"} and not c.mfa: return False,"mfa"
    return True,"permitido"


if __name__=="__main__":
    c=Contexto("u-7","empresa-a","firmante",True,True,True,False,120,"bajo")
    for r,a,t in [(Recurso("d-1","empresa-a","documento"),"firmar",50),
                  (Recurso("d-2","empresa-b","documento"),"leer",50),
                  (Recurso("d-1","empresa-a","documento"),"firmar",120)]:
        print(decidir(c,r,a,t))
