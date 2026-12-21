"""Coincidencia conservadora de versiones de componentes de aula, no escáner."""
from dataclasses import dataclass
from versiones import en_rango
@dataclass(frozen=True)
class Componente:
    producto:str
    ecosistema:str
    version:str|None
    build:str|None
    fuente:str|None
@dataclass(frozen=True)
class Aviso:
    producto:str
    ecosistema:str
    desde:str
    hasta:str
    completo:bool
    configuracion_necesaria:bool
def evaluar(c,a,config=None):
    if (c.producto,c.ecosistema)!=(a.producto,a.ecosistema):return "identidad_no_coincide"
    if not c.version or not c.build or not c.fuente or c.ecosistema!="semver-lab":return "indeterminado"
    try: dentro=en_rango(c.version,a.desde,a.hasta)
    except ValueError:return "indeterminado"
    if not dentro:return "fuera_rango_declarado" if a.completo else "indeterminado"
    if a.configuracion_necesaria:
        if config is None:return "indeterminado"
        if config is False:return "condicion_ausente_observada"
        if config is not True:raise ValueError("config")
    return "aplicable_segun_modelo"
def ejemplo():
    return Componente("lib-lab","semver-lab","1.2.0","B1","E1"),Aviso("lib-lab","semver-lab","1.0.0","1.3.0",True,True)
def demo():
    c,a=ejemplo()
    return [evaluar(c,a,x) for x in (None,False,True)]
if __name__=="__main__":print(demo())
