"""Políticas cloud simbólicas de origen por zona, no APIs ni reglas reales."""
from dataclasses import dataclass
from enum import Enum


class Decision(str,Enum):
    PERMITE="permite"
    DENIEGA="deniega"
    DESCONOCIDO="desconocido"


@dataclass(frozen=True)
class Regla:
    id:str
    zona:str
    protocolo:str
    desde:int
    hasta:int
    permite:bool=True
    orden:int=100

    def __post_init__(self):
        if self.zona not in {"publica-sim","app","gestion","datos","cualquiera-sim"} or self.protocolo not in {"tcp","udp"} or not 1<=self.desde<=self.hasta<=65535:
            raise ValueError("regla inválida")
        if type(self.orden) is not int or self.orden<1:raise ValueError("orden")


def coincide(r,zona,proto,puerto):
    return r.zona in (zona,"cualquiera-sim") and r.protocolo==proto and r.desde<=puerto<=r.hasta


def validar_consulta(zona,proto,puerto):
    if zona not in {"publica-sim","app","gestion","datos"} or proto not in {"tcp","udp"} or type(puerto) is not int or not 1<=puerto<=65535:
        raise ValueError("consulta exclusiva del perfil de aula")

def sg(reglas,zona,proto,puerto,completo=True):
    """Unión de reglas de permiso del perfil SG; no evalúa retorno."""
    validar_consulta(zona,proto,puerto)
    if any(not r.permite for r in reglas):raise ValueError("SG aula solo permite")
    if any(coincide(r,zona,proto,puerto) for r in reglas):return Decision.PERMITE
    return Decision.DENIEGA if completo else Decision.DESCONOCIDO


def acl(reglas,zona,proto,puerto,completo=True):
    """Primera regla por orden. Si snapshot incompleto, no inferir."""
    validar_consulta(zona,proto,puerto)
    if len({r.orden for r in reglas})!=len(reglas):raise ValueError("orden duplicado")
    if not completo:return Decision.DESCONOCIDO
    for r in sorted(reglas,key=lambda r:r.orden):
        if coincide(r,zona,proto,puerto):return Decision.PERMITE if r.permite else Decision.DENIEGA
    return Decision.DENIEGA


def demo():
    rs=[Regla("R1","gestion","tcp",22,22)]
    return sg(rs,"gestion","tcp",22).value,sg(rs,"publica-sim","tcp",22).value,sg([],"app","tcp",443,False).value


if __name__=="__main__":
    print(demo())
